#!/usr/bin/env bash
set -eo pipefail
WS_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)"
CUTTOFO="src/dexbot_middle_layer/CutTofo"
SKILLS="$CUTTOFO/cuttofu_skills"
cd "$WS_ROOT"
set +u
source /opt/ros/humble/setup.bash
set -u
colcon build --paths \
  "$SKILLS/cuttofo_skill_interfaces" \
  "$SKILLS/cuttofo_skill_common" \
  "$SKILLS/cuttofo_skill_tofu_prepare" \
  "$SKILLS/cuttofo_skill_tofu_cut_round" \
  "$SKILLS/cuttofo_skill_tofu_second_cross_cut" \
  "$SKILLS/cuttofo_skill_tofu_vertical_cut" \
  "$SKILLS/cuttofo_skill_handle_approach" \
  "$SKILLS/cuttofo_skill_cucumber_hold" \
  "$SKILLS/cuttofo_skill_pick_place" \
  "$SKILLS/cuttofo_skill_sauce_pour" \
  "$SKILLS/cuttofo_skill_scene_visualization" \
  "$CUTTOFO/cuttofo_orchestrator" \
  "$CUTTOFO/cuttofu_vision" \
  "$CUTTOFO/toolbox/cuttofo_calibration" \
  --symlink-install "$@"
