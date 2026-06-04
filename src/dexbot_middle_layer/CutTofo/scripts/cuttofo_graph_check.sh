#!/usr/bin/env bash
# Quick graph sanity check after launching CutTofo workflow.
set -euo pipefail
source /opt/ros/humble/setup.bash 2>/dev/null || true
if [[ -f "${HOME}/projects/dexbot_ros2_ws_525/dexbot_ros2_ws/install/setup.bash" ]]; then
  # shellcheck disable=SC1091
  source "${HOME}/projects/dexbot_ros2_ws_525/dexbot_ros2_ws/install/setup.bash"
fi

prepare_procs="$(pgrep -afc tofu_prepare_node 2>/dev/null || echo 0)"
prepare_nodes="$(ros2 node list 2>/dev/null | grep -c tofu_prepare_node || true)"
servers="$(ros2 action info /tofu_prepare/execute 2>/dev/null | grep -c 'Action servers:' || true)"

echo "tofu_prepare_node OS processes: ${prepare_procs} (want 1)"
echo "tofu_prepare_node in ros2 node list: ${prepare_nodes} (want 1)"
ros2 action info /tofu_prepare/execute 2>/dev/null || true

ok=1
if [[ "${prepare_procs}" != "1" ]]; then
  echo "FAIL: expected exactly 1 tofu_prepare_node process"
  ok=0
fi
if [[ "${prepare_nodes}" != "1" ]]; then
  echo "FAIL: expected exactly 1 /tofu_prepare_node in graph"
  ok=0
fi
if ! ros2 action info /tofu_prepare/execute 2>/dev/null | grep -q "Action servers: 1"; then
  echo "FAIL: expected Action servers: 1 on /tofu_prepare/execute"
  ok=0
fi
exit "${ok}"
