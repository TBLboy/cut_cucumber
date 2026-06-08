#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY_SCRIPT="${SCRIPT_DIR}/calibrate_prepare_target_offset.py"
DEFAULT_IP="${DEXBOT_ROBOT_IP:-192.168.2.161}"

print_usage() {
  cat <<EOF
prepare target_offset_m 标定命令脚本

用途:
  这个脚本用于说明并启动 ${PY_SCRIPT##*/}

前置条件:
  1. 已启动 /tofu_prepare/execute 对应的 prepare server
  2. 视觉链路正常，prepare 能成功执行
  3. 你自己的 GUI 已准备好，能手动拖动机械臂

内部映射:
  step1 -> first_cut
  step2 -> after_rotation_1

用法:
  bash ${0##*/} help
  bash ${0##*/} step1
  bash ${0##*/} step2
  bash ${0##*/} step1 --ip 192.168.2.161
  bash ${0##*/} step2 --skip-enable-arm

现场操作步骤:
  1. 运行本脚本并指定 step1 或 step2
  2. 终端提示“按回车开始执行 prepare...”时，按回车
  3. 脚本自动触发一次 prepare，让机械臂按当前参数到位
  4. 脚本自动采集拖动前法兰位姿 before
  5. 你用自己的 GUI 手动拖动机械臂，把刀刃中心拖到理想目标点
  6. 回到终端，提示“完成后按回车采集 after...”时，再按回车
  7. 脚本输出:
     - initial target_offset_m
     - delta_m
     - recommended target_offset_m
  8. 把 recommended target_offset_m 写回 tofu_prepare_params.yaml 对应 profile

默认参数:
  robot ip: ${DEFAULT_IP}

说明:
  - step1 标定 first_cut 的 target_offset_m
  - step2 标定 after_rotation_1 的 target_offset_m
  - 如果等待输入时想退出，输入 q 再回车
EOF
}

if [[ ! -f "${PY_SCRIPT}" ]]; then
  echo "未找到标定脚本: ${PY_SCRIPT}" >&2
  exit 1
fi

MODE="${1:-help}"
case "${MODE}" in
  help|-h|--help)
    print_usage
    exit 0
    ;;
  step1|step2)
    shift
    ;;
  *)
    echo "未知参数: ${MODE}" >&2
    echo >&2
    print_usage >&2
    exit 2
    ;;
esac

echo "启动标定: ${MODE}"
echo "命令: python3 ${PY_SCRIPT} --step ${MODE} $*"
exec python3 "${PY_SCRIPT}" --step "${MODE}" "$@"
