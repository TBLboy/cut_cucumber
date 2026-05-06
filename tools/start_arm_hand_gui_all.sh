#!/usr/bin/env bash
# 一键启动 arm_hand_gui 所需 3 终端：
# 1) CAN 初始化终端（执行后保留）
# 2) xcore_controller_node 终端
# 3) arm_hand_gui 终端
#
# 用法：
#   bash tools/start_arm_hand_gui_all.sh
#   bash tools/start_arm_hand_gui_all.sh --iface can1 --bitrate 1000000
#   bash tools/start_arm_hand_gui_all.sh --dry-run

set -euo pipefail

WS_DIR="${WS_DIR:-$HOME/Project/dexbot_ros2_ws}"
IFACE="can0"
BITRATE="1000000"
TXQLEN="1000"
DRY_RUN=0

usage() {
  cat <<'EOF'
Usage:
  start_arm_hand_gui_all.sh [options]

Options:
  --ws <path>         工作空间路径（默认：~/Project/dexbot_ros2_ws）
  --iface <name>      CAN 接口名（默认：can0）
  --bitrate <num>     CAN 波特率（默认：1000000）
  --txqlen <num>      can txqueuelen（默认：1000）
  --dry-run           只打印将执行的命令，不真正启动
  -h, --help          显示帮助
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --ws)
      WS_DIR="$2"
      shift 2
      ;;
    --iface)
      IFACE="$2"
      shift 2
      ;;
    --bitrate)
      BITRATE="$2"
      shift 2
      ;;
    --txqlen)
      TXQLEN="$2"
      shift 2
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "[ERROR] 未知参数: $1" >&2
      usage
      exit 2
      ;;
  esac
done

if [[ ! -d "$WS_DIR" ]]; then
  echo "[ERROR] 工作空间不存在: $WS_DIR" >&2
  exit 1
fi

SETUP_ROS="source /opt/ros/humble/setup.bash"
SETUP_WS="source \"$WS_DIR/config/robot_defaults.env\" 2>/dev/null || true; source \"$WS_DIR/install/setup.bash\""

CAN_CMD=$(cat <<EOF
cd "$WS_DIR"
$SETUP_ROS
$SETUP_WS
echo "[INFO] 初始化 $IFACE @ $BITRATE"
sudo ip link set "$IFACE" down || true
if sudo ip link set "$IFACE" type can bitrate "$BITRATE" restart-ms 100 berr-reporting on loopback off listen-only off one-shot off; then
  echo "[INFO] $IFACE 使用高级参数配置成功"
else
  echo "[WARN] $IFACE 高级参数不支持，回退最小兼容参数"
  sudo ip link set "$IFACE" down || true
  sudo ip link set "$IFACE" type can bitrate "$BITRATE"
fi
sudo ip link set "$IFACE" txqueuelen "$TXQLEN" || true
sudo ip link set "$IFACE" up
ip -details link show "$IFACE"
echo "[INFO] CAN 初始化完成，按回车关闭本终端..."
read -r _
EOF
)

CTRL_CMD=$(cat <<EOF
cd "$WS_DIR"
$SETUP_ROS
$SETUP_WS
echo "[INFO] 启动 xcore_controller_node..."
ros2 run dexbot_bottom_layer xcore_controller_node
EOF
)

GUI_CMD=$(cat <<EOF
cd "$WS_DIR"
$SETUP_ROS
$SETUP_WS
echo "[INFO] 启动 arm_hand_gui..."
ros2 run dexbot_toolbox arm_hand_gui
EOF
)

pick_terminal() {
  if command -v gnome-terminal >/dev/null 2>&1; then
    echo "gnome-terminal"
    return 0
  fi
  if command -v konsole >/dev/null 2>&1; then
    echo "konsole"
    return 0
  fi
  if command -v x-terminal-emulator >/dev/null 2>&1; then
    echo "x-terminal-emulator"
    return 0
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
      echo "[ERROR] 不支持的终端: $term" >&2
      return 1
      ;;
  esac
}

TERMINAL_BIN="$(pick_terminal || true)"
if [[ -z "$TERMINAL_BIN" ]]; then
  echo "[ERROR] 未找到可用图形终端（gnome-terminal/konsole/x-terminal-emulator）" >&2
  exit 1
fi

echo "[INFO] 使用终端程序: $TERMINAL_BIN"
echo "[INFO] 工作空间: $WS_DIR"
echo "[INFO] CAN: iface=$IFACE bitrate=$BITRATE txqlen=$TXQLEN"

if [[ "$DRY_RUN" -eq 1 ]]; then
  echo
  echo "===== [DRY-RUN] Terminal 1: CAN ====="
  echo "$CAN_CMD"
  echo
  echo "===== [DRY-RUN] Terminal 2: Controller ====="
  echo "$CTRL_CMD"
  echo
  echo "===== [DRY-RUN] Terminal 3: GUI ====="
  echo "$GUI_CMD"
  exit 0
fi

launch_in_terminal "DEXBOT-CAN-INIT" "$CAN_CMD" "$TERMINAL_BIN"
sleep 0.5
launch_in_terminal "DEXBOT-XCORE-CONTROLLER" "$CTRL_CMD" "$TERMINAL_BIN"
sleep 0.5
launch_in_terminal "DEXBOT-ARM-HAND-GUI" "$GUI_CMD" "$TERMINAL_BIN"

echo "[INFO] 已尝试拉起 3 个终端。"
echo "[INFO] 若 CAN 初始化终端卡在 sudo 密码输入，请先在该终端完成认证。"
