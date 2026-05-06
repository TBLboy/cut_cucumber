#!/usr/bin/env bash
# 一键启动双臂 + 双 GUI（分控）：
# 1) 初始化 can0/can1
# 2) 启动 dual_xcore_controllers
# 3) 启动左臂 GUI（映射到 /arm_l）
# 4) 启动右臂 GUI（映射到 /arm_r）

set -euo pipefail

WS_DIR="${WS_DIR:-$HOME/Project/dexbot_ros2_ws}"
CAN_L="can1"
CAN_R="can0"
BITRATE="1000000"
TXQLEN="1000"
ARM_L_IP="192.168.2.83"
ARM_R_IP="192.168.2.84"
SKIP_CAN_INIT=0
DRY_RUN=0
KILL_OLD=1
TMUX_MODE=0
TMUX_SESSION="${TMUX_SESSION:-dexbot_dual}"

usage() {
  cat <<'EOF'
Usage:
  start_dual_arm_hand_gui_all.sh [options]

Options:
  --ws <path>            工作空间路径（默认 ~/Project/dexbot_ros2_ws）
  --can-l <iface>        左臂 CAN 接口（默认 can1）
  --can-r <iface>        右臂 CAN 接口（默认 can0）
  --bitrate <num>        CAN 波特率（默认 1000000）
  --txqlen <num>         CAN txqueuelen（默认 1000）
  --arm-l-ip <ip>        左臂机器人 IP（默认 192.168.2.83）
  --arm-r-ip <ip>        右臂机器人 IP（默认 192.168.2.84）
  --skip-can-init        跳过 CAN 初始化
  --no-kill-old          不清理旧的 dual/controller/gui 进程
  --tmux                 不开 3 个独立终端窗口，全部塞进同一个 tmux 会话的
                         3 个 pane（左：controller，右上：左 GUI，右下：右 GUI）
  --tmux-session <name>  自定义 tmux 会话名（默认 dexbot_dual）
  --dry-run              仅打印，不执行
  -h, --help             显示帮助
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --ws) WS_DIR="$2"; shift 2 ;;
    --can-l) CAN_L="$2"; shift 2 ;;
    --can-r) CAN_R="$2"; shift 2 ;;
    --bitrate) BITRATE="$2"; shift 2 ;;
    --txqlen) TXQLEN="$2"; shift 2 ;;
    --arm-l-ip) ARM_L_IP="$2"; shift 2 ;;
    --arm-r-ip) ARM_R_IP="$2"; shift 2 ;;
    --skip-can-init) SKIP_CAN_INIT=1; shift ;;
    --no-kill-old) KILL_OLD=0; shift ;;
    --tmux) TMUX_MODE=1; shift ;;
    --tmux-session) TMUX_SESSION="$2"; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "[ERROR] 未知参数: $1" >&2; usage; exit 2 ;;
  esac
done

if [[ ! -d "$WS_DIR" ]]; then
  echo "[ERROR] 工作空间不存在: $WS_DIR" >&2
  exit 1
fi

if [[ ! -f "$WS_DIR/install/setup.bash" ]]; then
  echo "[ERROR] 未找到 $WS_DIR/install/setup.bash，请先 colcon build" >&2
  exit 1
fi

pick_terminal() {
  if command -v gnome-terminal >/dev/null 2>&1; then
    echo "gnome-terminal"; return 0
  fi
  if command -v konsole >/dev/null 2>&1; then
    echo "konsole"; return 0
  fi
  if command -v x-terminal-emulator >/dev/null 2>&1; then
    echo "x-terminal-emulator"; return 0
  fi
  return 1
}

launch_in_terminal() {
  local title="$1"
  local cmd="$2"
  local term="$3"
  case "$term" in
    gnome-terminal)
      gnome-terminal --title="$title" -- bash -lc "$cmd"
      ;;
    konsole)
      konsole --new-tab -p tabtitle="$title" -e bash -lc "$cmd"
      ;;
    x-terminal-emulator)
      x-terminal-emulator -e bash -lc "$cmd"
      ;;
    *)
      echo "[ERROR] 不支持终端: $term" >&2
      return 1
      ;;
  esac
}

if [[ "$TMUX_MODE" -eq 1 ]]; then
  if ! command -v tmux >/dev/null 2>&1; then
    echo "[ERROR] --tmux 模式需要 tmux：sudo apt install tmux" >&2
    exit 1
  fi
  TERMINAL_BIN="tmux"
else
  TERMINAL_BIN="$(pick_terminal || true)"
  if [[ -z "$TERMINAL_BIN" ]]; then
    echo "[ERROR] 未找到图形终端（gnome-terminal/konsole/x-terminal-emulator）；" >&2
    echo "       或者用 --tmux 在当前终端窗口里分屏" >&2
    exit 1
  fi
fi

SETUP_ROS="source /opt/ros/humble/setup.bash"
SETUP_WS="source \"$WS_DIR/config/robot_defaults.env\" 2>/dev/null || true; source \"$WS_DIR/install/setup.bash\""

if [[ "$SKIP_CAN_INIT" -eq 0 ]]; then
  CAN_INIT_CMD=$(cat <<EOF
cd "$WS_DIR"
$SETUP_ROS
$SETUP_WS
echo "[INFO] 初始化 $CAN_L / $CAN_R @ $BITRATE"
sudo -v
init_can_iface() {
  local iface="\$1"
  local bitrate="\$2"
  local txqlen="\$3"
  sudo ip link set "\$iface" down || true
  if sudo ip link set "\$iface" type can bitrate "\$bitrate" restart-ms 100 berr-reporting on loopback off listen-only off one-shot off; then
    echo "[INFO] \$iface 使用高级参数配置成功"
  else
    echo "[WARN] \$iface 高级参数不支持，回退最小兼容参数"
    sudo ip link set "\$iface" down || true
    sudo ip link set "\$iface" type can bitrate "\$bitrate"
  fi
  sudo ip link set "\$iface" txqueuelen "\$txqlen" || true
  sudo ip link set "\$iface" up
}
init_can_iface "$CAN_L" "$BITRATE" "$TXQLEN"
init_can_iface "$CAN_R" "$BITRATE" "$TXQLEN"
ip -details link show "$CAN_L"
ip -details link show "$CAN_R"
echo "[INFO] CAN 初始化完成。"
EOF
)
else
  CAN_INIT_CMD="echo \"[INFO] 跳过 CAN 初始化（--skip-can-init）\""
fi

CTRL_CMD=$(cat <<EOF
cd "$WS_DIR"
$SETUP_ROS
$SETUP_WS
echo "[INFO] 启动 dual_xcore_controllers..."
ros2 launch dexbot_bringup dual_xcore_controllers.launch.py \
  arm_l_robot_ip:=$ARM_L_IP \
  arm_r_robot_ip:=$ARM_R_IP \
  arm_l_hand_can_interface:=$CAN_L \
  arm_r_hand_can_interface:=$CAN_R
EOF
)

GUI_LEFT_CMD=$(cat <<'EOF'
cd "__WS_DIR__"
source /opt/ros/humble/setup.bash
source "__WS_DIR__/install/setup.bash"
export DEXBOT_ROBOT_IP="__ARM_L_IP__"
export DEXBOT_HAND_IFACE="__CAN_L__"
export DEXBOT_HAND_SIDE="left"
echo "[INFO] 启动左臂 GUI..."
ros2 run dexbot_toolbox arm_hand_gui --ros-args \
  -r __node:=arm_hand_gui_left \
  -r /robot/get_state:=/arm_l/robot/get_state \
  -r /robot/move_joints:=/arm_l/robot/move_joints \
  -r /robot/move_cartesian:=/arm_l/robot/move_cartesian \
  -r /robot/enable_arm:=/arm_l/robot/enable_arm \
  -r /robot/emergency_stop:=/arm_l/robot/emergency_stop \
  -r /robot/stop_motion:=/arm_l/robot/stop_motion \
  -r /robot/clear_errors:=/arm_l/robot/clear_errors \
  -r /robot/set_collision_detection:=/arm_l/robot/set_collision_detection \
  -r /robot/start_cartesian_jog:=/arm_l/robot/start_cartesian_jog \
  -r /robot/stop_cartesian_jog:=/arm_l/robot/stop_cartesian_jog \
  -r /robot/start_rt_follow:=/arm_l/robot/start_rt_follow \
  -r /robot/stop_rt_follow:=/arm_l/robot/stop_rt_follow \
  -r /robot/start_rt_cartesian_stream:=/arm_l/robot/start_rt_cartesian_stream \
  -r /robot/stop_rt_cartesian_stream:=/arm_l/robot/stop_rt_cartesian_stream \
  -r /robot/move_rt_cartesian_segment:=/arm_l/robot/move_rt_cartesian_segment \
  -r /robot/move_rt_cartesian_path:=/arm_l/robot/move_rt_cartesian_path \
  -r /robot/optimize_joint_comfort:=/arm_l/robot/optimize_joint_comfort \
  -r /robot/rt_cartesian_stream/target_pose:=/arm_l/robot/rt_cartesian_stream/target_pose \
  -r /robot/cartesian_pose:=/arm_l/robot/cartesian_pose \
  -r /robot/rt_cartesian_stream/status:=/arm_l/robot/rt_cartesian_stream/status \
  -r /joint_states:=/arm_l/joint_states
EOF
)
GUI_LEFT_CMD="${GUI_LEFT_CMD//__WS_DIR__/$WS_DIR}"
GUI_LEFT_CMD="${GUI_LEFT_CMD//__ARM_L_IP__/$ARM_L_IP}"
GUI_LEFT_CMD="${GUI_LEFT_CMD//__CAN_L__/$CAN_L}"

GUI_RIGHT_CMD=$(cat <<'EOF'
cd "__WS_DIR__"
source /opt/ros/humble/setup.bash
source "__WS_DIR__/install/setup.bash"
export DEXBOT_ROBOT_IP="__ARM_R_IP__"
export DEXBOT_HAND_IFACE="__CAN_R__"
export DEXBOT_HAND_SIDE="right"
echo "[INFO] 启动右臂 GUI..."
ros2 run dexbot_toolbox arm_hand_gui --ros-args \
  -r __node:=arm_hand_gui_right \
  -r /robot/get_state:=/arm_r/robot/get_state \
  -r /robot/move_joints:=/arm_r/robot/move_joints \
  -r /robot/move_cartesian:=/arm_r/robot/move_cartesian \
  -r /robot/enable_arm:=/arm_r/robot/enable_arm \
  -r /robot/emergency_stop:=/arm_r/robot/emergency_stop \
  -r /robot/stop_motion:=/arm_r/robot/stop_motion \
  -r /robot/clear_errors:=/arm_r/robot/clear_errors \
  -r /robot/set_collision_detection:=/arm_r/robot/set_collision_detection \
  -r /robot/start_cartesian_jog:=/arm_r/robot/start_cartesian_jog \
  -r /robot/stop_cartesian_jog:=/arm_r/robot/stop_cartesian_jog \
  -r /robot/start_rt_follow:=/arm_r/robot/start_rt_follow \
  -r /robot/stop_rt_follow:=/arm_r/robot/stop_rt_follow \
  -r /robot/start_rt_cartesian_stream:=/arm_r/robot/start_rt_cartesian_stream \
  -r /robot/stop_rt_cartesian_stream:=/arm_r/robot/stop_rt_cartesian_stream \
  -r /robot/move_rt_cartesian_segment:=/arm_r/robot/move_rt_cartesian_segment \
  -r /robot/move_rt_cartesian_path:=/arm_r/robot/move_rt_cartesian_path \
  -r /robot/optimize_joint_comfort:=/arm_r/robot/optimize_joint_comfort \
  -r /robot/rt_cartesian_stream/target_pose:=/arm_r/robot/rt_cartesian_stream/target_pose \
  -r /robot/cartesian_pose:=/arm_r/robot/cartesian_pose \
  -r /robot/rt_cartesian_stream/status:=/arm_r/robot/rt_cartesian_stream/status \
  -r /joint_states:=/arm_r/joint_states
EOF
)
GUI_RIGHT_CMD="${GUI_RIGHT_CMD//__WS_DIR__/$WS_DIR}"
GUI_RIGHT_CMD="${GUI_RIGHT_CMD//__ARM_R_IP__/$ARM_R_IP}"
GUI_RIGHT_CMD="${GUI_RIGHT_CMD//__CAN_R__/$CAN_R}"

echo "[INFO] terminal=$TERMINAL_BIN ws=$WS_DIR can_l=$CAN_L can_r=$CAN_R bitrate=$BITRATE arm_l_ip=$ARM_L_IP arm_r_ip=$ARM_R_IP tmux=$TMUX_MODE"
if [[ "$DRY_RUN" -eq 1 ]]; then
  echo "===== CAN INIT ====="
  echo "$CAN_INIT_CMD"
  echo "===== CONTROLLER ====="
  echo "$CTRL_CMD"
  echo "===== GUI LEFT ====="
  echo "$GUI_LEFT_CMD"
  echo "===== GUI RIGHT ====="
  echo "$GUI_RIGHT_CMD"
  exit 0
fi

if [[ "$KILL_OLD" -eq 1 ]]; then
  echo "[INFO] 清理旧进程（dual/controller/gui）..."
  pkill -f "dual_xcore_controllers.launch.py" || true
  pkill -f "dexbot_bottom_layer/xcore_controller_node" || true
  pkill -f "dexbot_toolbox/arm_hand_gui" || true
  pkill -f "ros2 run dexbot_toolbox arm_hand_gui" || true
  sleep 1.0
fi

if [[ "$SKIP_CAN_INIT" -eq 0 ]]; then
  # 先在当前终端执行 CAN 初始化，确保看到 sudo 错误和网口状态。
  bash -lc "$CAN_INIT_CMD"
fi

if [[ "$TMUX_MODE" -eq 1 ]]; then
  # 把三段命令分别写到临时脚本，避免 send-keys 时换行/引号被二次解释。
  TMP_DIR="$(mktemp -d -t dexbot_dual_XXXX)"
  printf '%s\n' "$CTRL_CMD" >"$TMP_DIR/ctrl.sh"
  printf '%s\n' "$GUI_LEFT_CMD" >"$TMP_DIR/gui_left.sh"
  printf '%s\n' "$GUI_RIGHT_CMD" >"$TMP_DIR/gui_right.sh"
  chmod +x "$TMP_DIR"/*.sh

  if tmux has-session -t "$TMUX_SESSION" 2>/dev/null; then
    echo "[INFO] tmux 旧会话 $TMUX_SESSION 存在，kill 后重建"
    tmux kill-session -t "$TMUX_SESSION" || true
  fi
  # pane 0：controller（左半窗口）
  tmux new-session -d -s "$TMUX_SESSION" -n dual \
    "bash -lc 'echo [pane:CTRL]; \"$TMP_DIR/ctrl.sh\"; echo [exited]; exec bash'"
  # pane 1：左 GUI（右上）
  tmux split-window -h -t "$TMUX_SESSION:dual.0" \
    "bash -lc 'echo [pane:GUI_L]; \"$TMP_DIR/gui_left.sh\"; echo [exited]; exec bash'"
  # pane 2：右 GUI（右下）
  tmux split-window -v -t "$TMUX_SESSION:dual.1" \
    "bash -lc 'echo [pane:GUI_R]; \"$TMP_DIR/gui_right.sh\"; echo [exited]; exec bash'"
  tmux select-pane -t "$TMUX_SESSION:dual.0"
  # 让 pane 标题一直可见
  tmux set -t "$TMUX_SESSION" -g pane-border-status top || true
  tmux set -t "$TMUX_SESSION" -g pane-border-format ' #{pane_index}: #{pane_current_command} ' || true

  echo "[INFO] tmux session: $TMUX_SESSION"
  echo "[INFO] detach: Ctrl-b d   |   重新 attach: tmux attach -t $TMUX_SESSION"
  echo "[INFO] 关闭全部:   tmux kill-session -t $TMUX_SESSION"
  echo "[INFO] 切 pane:    Ctrl-b 方向键"
  exec tmux attach -t "$TMUX_SESSION"
fi

launch_in_terminal "DEXBOT-DUAL-CONTROLLER" "$CTRL_CMD" "$TERMINAL_BIN"
sleep 1.0
launch_in_terminal "DEXBOT-GUI-LEFT" "$GUI_LEFT_CMD" "$TERMINAL_BIN"
sleep 0.6
launch_in_terminal "DEXBOT-GUI-RIGHT" "$GUI_RIGHT_CMD" "$TERMINAL_BIN"

echo "[INFO] 已启动：dual controller + left GUI + right GUI"
echo "[INFO] 录制文件请左右分开配置，避免互相覆盖。"
