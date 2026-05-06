#!/usr/bin/env bash
# 一键停止 arm_hand_gui 启动链路相关进程。
#
# 默认停止：
# - ros2 run dexbot_toolbox arm_hand_gui
# - dexbot_toolbox/arm_hand_gui 可执行进程
# - ros2 run dexbot_bottom_layer xcore_controller_node
# - dexbot_bottom_layer/xcore_controller_node 可执行进程
#
# 可选：
# - --down-can: 关闭 CAN 接口（默认不动）
# - --iface can1: 指定要 down 的接口
# - --dry-run: 仅打印不执行

set -euo pipefail

IFACE="can0"
DOWN_CAN=0
DRY_RUN=0

usage() {
  cat <<'EOF'
Usage:
  stop_arm_hand_gui_all.sh [options]

Options:
  --down-can         停止进程后执行 sudo ip link set <iface> down
  --iface <name>     CAN 接口名（默认 can0）
  --dry-run          只打印将执行的动作，不真正停止
  -h, --help         显示帮助
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --down-can)
      DOWN_CAN=1
      shift
      ;;
    --iface)
      IFACE="$2"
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

PATS=(
  "ros2 run dexbot_toolbox arm_hand_gui"
  "/dexbot_toolbox/arm_hand_gui"
  "ros2 run dexbot_bottom_layer xcore_controller_node"
  "/dexbot_bottom_layer/xcore_controller_node"
)

echo "[INFO] 准备停止相关进程..."

for pat in "${PATS[@]}"; do
  if pgrep -af "$pat" >/dev/null 2>&1; then
    echo "[INFO] 命中进程模式: $pat"
    pgrep -af "$pat" || true
    if [[ "$DRY_RUN" -eq 0 ]]; then
      pkill -TERM -f "$pat" || true
    fi
  fi
done

if [[ "$DRY_RUN" -eq 0 ]]; then
  sleep 1.0
fi

for pat in "${PATS[@]}"; do
  if pgrep -af "$pat" >/dev/null 2>&1; then
    echo "[WARN] 仍有残留，强制结束: $pat"
    pgrep -af "$pat" || true
    if [[ "$DRY_RUN" -eq 0 ]]; then
      pkill -KILL -f "$pat" || true
    fi
  fi
done

if [[ "$DOWN_CAN" -eq 1 ]]; then
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[DRY-RUN] sudo ip link set \"$IFACE\" down"
  else
    echo "[INFO] 关闭 CAN 接口: $IFACE"
    sudo ip link set "$IFACE" down || true
  fi
fi

echo "[INFO] 已执行停止流程。"
