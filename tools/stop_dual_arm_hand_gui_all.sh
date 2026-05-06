#!/usr/bin/env bash
# 一键停止双臂 + 双 GUI 启动链路。
# 默认停止：
# - dual_xcore_controllers.launch.py
# - dexbot_bottom_layer/xcore_controller_node
# - dexbot_toolbox/arm_hand_gui（left/right）
#
# 可选：
# - --down-can: 停止后关闭 CAN 接口
# - --can-l/--can-r: 指定 CAN 名称（默认 can1/can0，与当前双臂脚本默认一致）
# - --dry-run: 仅打印将执行内容

set -euo pipefail

CAN_L="can1"
CAN_R="can0"
DOWN_CAN=0
DRY_RUN=0

usage() {
  cat <<'EOF'
Usage:
  stop_dual_arm_hand_gui_all.sh [options]

Options:
  --down-can          停止后执行 CAN down
  --can-l <iface>     左臂 CAN（默认 can1）
  --can-r <iface>     右臂 CAN（默认 can0）
  --dry-run           仅打印，不执行
  -h, --help          显示帮助
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --down-can) DOWN_CAN=1; shift ;;
    --can-l) CAN_L="$2"; shift 2 ;;
    --can-r) CAN_R="$2"; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "[ERROR] 未知参数: $1" >&2; usage; exit 2 ;;
  esac
done

PATS=(
  "dual_xcore_controllers.launch.py"
  "dexbot_bottom_layer/xcore_controller_node"
  "ros2 run dexbot_toolbox arm_hand_gui"
  "dexbot_toolbox/arm_hand_gui"
  "arm_hand_gui_left"
  "arm_hand_gui_right"
)

stop_pat() {
  local pat="$1"
  if pgrep -af "$pat" >/dev/null 2>&1; then
    echo "[INFO] 停止模式命中: $pat"
    pgrep -af "$pat" || true
    if [[ "$DRY_RUN" -eq 0 ]]; then
      pkill -TERM -f "$pat" || true
    fi
  fi
}

kill_pat() {
  local pat="$1"
  if pgrep -af "$pat" >/dev/null 2>&1; then
    echo "[WARN] 仍残留，强杀: $pat"
    pgrep -af "$pat" || true
    if [[ "$DRY_RUN" -eq 0 ]]; then
      pkill -KILL -f "$pat" || true
    fi
  fi
}

echo "[INFO] 停止双臂 GUI/控制链路..."
for pat in "${PATS[@]}"; do
  stop_pat "$pat"
done

if [[ "$DRY_RUN" -eq 0 ]]; then
  sleep 1.0
fi

for pat in "${PATS[@]}"; do
  kill_pat "$pat"
done

if [[ "$DOWN_CAN" -eq 1 ]]; then
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[DRY-RUN] sudo ip link set \"$CAN_L\" down"
    echo "[DRY-RUN] sudo ip link set \"$CAN_R\" down"
  else
    echo "[INFO] 关闭 CAN: $CAN_L, $CAN_R"
    sudo ip link set "$CAN_L" down || true
    sudo ip link set "$CAN_R" down || true
  fi
fi

echo "[INFO] 停止完成。"
