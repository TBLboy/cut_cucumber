# Phase Refactor Plan

## Scope

This document defines the refactor plan for the Phase 2 perception and execution pipeline, plus the future multi-phase demo flow.

Goals:
- Keep tofu detection running continuously as a long-lived perception service.
- Separate perception health from detection execution.
- Introduce a top-level phase manager that can run the whole demo end-to-end.
- Keep each phase's action logic isolated and easy to extend.
- Preserve a manual testing path for jumping directly into any phase.

Non-goals:
- No behavior changes outside the phase pipeline unless needed to support the new flow.
- No UI redesign in this phase.
- No changes to low-level controller APIs unless a blocking issue is found.

---

## Current Problems

1. `tofu_state_node` is treated too much like a one-shot detector.
   - When data becomes temporarily unavailable, the downstream visualization and control path lose the tofu marker too aggressively.
   - The node needs to keep running and keep publishing health/state updates even when tofu is not currently visible.

2. Phase orchestration is too ad hoc.
   - Phase 2 can be launched and tested, but the full demo needs a single top-level flow with clear phase transitions.
   - Each phase should have its own action logic, but phase switching should be owned by a single state machine.

3. The current launch structure mixes orchestration with execution.
   - Launch files should bring up services and parameters.
   - Phase transition decisions should live in a coordinator/state machine node.

---

## Target Architecture

### Layers

1. Perception layer
- `sam3_detector_node`
- `pose_estimator_node`
- `tofu_state_node`
- `tofu_visualizer_node`

2. Action layer
- `knife_prepare_action_server`
- Future phase-specific action servers for cut, rotate, retract, etc.

3. Coordination layer
- A new phase manager node that owns the demo state machine.
- This node decides when to start the next phase and which action to call.

### Key principle

Perception must be continuous.
- Detection health can change.
- Detection execution must not stop because the current state is unhealthy.
- The node continues to subscribe, compute, and publish until it is manually stopped.

---

## Part 1: Make `tofu_state_node` a persistent perception service

### Required behavior

- Keep the subscription active at all times.
- Keep the publish timer active at all times.
- Never stop detecting just because the current tofu state is invalid.
- Continue processing new object messages after transient loss.
- Automatically recover when tofu reappears.

### Proposed state model

Replace the implicit valid/invalid-only thinking with explicit health states.

Suggested states:
- `TRACKING`: tofu is currently tracked and the output is reliable.
- `STALE`: tofu was recently seen, but the last update is old.
- `LOST`: no usable tofu state is available right now.

Optional diagnostic fields:
- `last_update_age`
- `stable_frames`
- `lost_reason`
- `source_status`

### Behavior rules

- The node keeps running regardless of current state.
- `is_valid` means the current output is usable right now, not that the node is alive.
- Temporary occlusion should not permanently clear state.
- If tofu is removed and later placed back, the node should resume tracking without restart.

### Internal buffering rules

- Keep the sliding window buffer.
- If the current detection is missing or poor, do not shut down the node.
- Keep the last good state around for a short grace period.
- Only transition to `LOST` after the configured timeout logic says so.
- When fresh detections return, rebuild confidence from a small number of stable frames before declaring `TRACKING` again.

### Implementation notes

- `tofu_state_node` should remain the single publisher of `/tofu_state`.
- The node should publish at a fixed rate even if no fresh perception arrived.
- The publish timer should emit a message that reflects the current health state.
- The internal detection callback should keep working independently of the current published health status.

### Files likely affected

- `src/cuttofo_xcore/cuttofo_xcore/tofu_state_node.py`
- `src/cuttofo_lbot_interfaces/msg/TofuState.msg` if new fields are needed
- `src/cuttofo_xcore/launch/cuttofu_phase2.launch.py`
- `src/cuttofo_xcore/launch/viz_display.launch.py`

---

## Part 2: Make visualization degrade gracefully

### Current issue

The visualizer clears markers too aggressively when `is_valid` becomes false.

### Desired behavior

- When tracking is healthy, show the full marker set normally.
- When tracking is stale, keep the last good markers visible for a short grace period or gray them out.
- When tracking is lost for long enough, then clear the markers.
- Do not treat a brief occlusion as a permanent disappearance.

### Proposed behavior options

Option A, minimal:
- Keep current marker logic, but introduce a longer grace period before `DELETEALL`.

Option B, better:
- Use health-state-aware marker styling.
- `TRACKING`: normal colors.
- `STALE`: dimmed markers.
- `LOST`: clear after timeout.

### Files likely affected

- `src/cuttofo_xcore/cuttofo_xcore/tofu_visualizer_node.py`

---

## Part 3: Introduce a real phase manager

### Goal

Run the full demo as one launchable system with a single phase controller.

### Responsibilities

The phase manager should:
- Track the current demo phase.
- Decide when to advance to the next phase.
- Call the right phase action/server.
- Handle manual overrides for testing.
- Stop or enter error state on unrecoverable failures.

### Suggested phase model

- `PHASE1_GRAB_KNIFE`
- `PHASE2_MOVE_TO_PREPARE`
- `PHASE3_FIRST_CUT`
- `PHASE4_ROTATE_TOFU`
- `PHASE5_SECOND_CUT`
- `DONE`
- `ERROR`

### Transition examples

- Phase 1 to Phase 2:
  - knife grabbed signal received.
- Phase 2 to Phase 3:
  - prepare pose action succeeded.
  - tofu state is currently usable.
- Phase 3 to Phase 4:
  - first cut action succeeded.
- Phase 4 to Phase 5:
  - tofu rotation finished and fresh tofu state is stable again.

### Manual override requirements

The phase manager must allow:
- start directly from a chosen phase for testing.
- jump to a specific phase manually.
- run only a subset of the demo.

### Implementation shape

Recommended design:
- One coordinator node owns the state machine.
- Each phase is represented by a handler object or a clearly separated method.
- The coordinator should not contain low-level IK or perception math.

### Files likely affected

- New file: `src/cuttofo_xcore/cuttofo_xcore/phase_manager_node.py` or similar
- `src/cuttofo_xcore/launch/cuttofu_phase2.launch.py`
- Future phase launch or action files

---

## Part 4: Keep phase action logic isolated

### Rules

- Each phase should own its own action logic.
- The phase manager should call actions, not implement the motion math itself.
- Each phase should be independently testable.

### Suggested split

- Phase 1: knife grab / hand control logic.
- Phase 2: prepare pose selection and motion.
- Phase 3: first cut execution.
- Phase 4: tofu rotation logic.
- Phase 5: second cut execution.

### Why this matters

This keeps the demo extensible.
Adding a new phase should mean:
- add a new handler/action,
- register it in the phase manager,
- add config/transition rules.

It should not require rewriting the whole pipeline.

---

## Part 5: Preserve testing entry points

### Required test paths

The system must support both:
- full demo execution from a single launch.
- direct phase-specific testing.

### Suggested testing controls

- `start_phase`
- `manual_phase_override`
- `phase_jump_target`
- per-phase timeout overrides

### Testing goals

- Test Phase 2 in isolation.
- Test perception recovery separately.
- Test the whole demo end-to-end.
- Re-run only one phase without rebooting the entire system.

---

## Part 6: Config strategy

### Single source of truth

Keep shared demo parameters in `cuttofo_config.yaml`.

### Current config groups

- `vision`
  - detection timeout
  - buffer size
  - jump threshold
  - minimum stable frames
- `cutting.phase2_prepare`
  - Phase2 prepare-pose plane angle, edge alignment, tofu offsets
  - Phase2 IK sampling and cut-preview scoring parameters
  - Phase2 joint movement speed and arrival tolerances
- `cutting.phase3_first_cut`
  - Phase3 first-cut RT Cartesian execution parameters
  - RT impedance preference, stiffness, and RT position fallback switch
  - cut cycles, direction, press/cut/retract/step timing and distances
- `cutting.phase5_second_cut`
  - Phase5 second-cut RT Cartesian execution parameters
  - same field names as Phase3, tuned independently after tofu rotation
- `phases`
  - per-phase timeouts
  - enable/disable flags
  - manual start phase

### Rule

If a parameter affects phase orchestration or demo behavior, it should live in config first, then be passed into launch/node parameters.

Phase-specific parameters must be labeled by phase in `cuttofo_config.yaml`. Avoid adding ambiguous top-level `cutting` keys when a value only applies to one phase.

### Phase3/Phase5 RT execution decision

Phase3 and Phase5 should execute cuts through `/arm_*/robot/move_rt_cartesian_path`.

Execution order:
- Build the same Cartesian waypoint path from the current flange pose and phase config.
- First request: `use_impedance=true`, with `stiffness` from the phase config.
- If the service call fails, times out, or returns `success=false`, retry once with the same waypoints and `use_impedance=false`.
- If the fallback also fails, report the phase action as failed and let `phase_manager_node` enter `ERROR`.

This uses RT mode in both attempts. The fallback changes only the RT controller mode from Cartesian impedance to Cartesian position.

---

## Part 7: Suggested file-by-file implementation order

### Step 1
- Update `TofuState` semantics and `tofu_state_node` health model.

### Step 2
- Update visualizer to tolerate temporary loss gracefully.

### Step 3
- Add or extend the top-level phase manager.

### Step 4
- Split phase actions into clear per-phase handlers.

### Step 5
- Update launch files to start the full pipeline at once.

### Step 6
- Add manual test overrides and phase jump controls.

### Step 7
- Run syntax checks and end-to-end phase tests.

---

## Acceptance Criteria

The refactor is complete when:

- `tofu_state_node` keeps running continuously even after temporary detection loss.
- Reintroducing tofu does not require restarting the perception pipeline.
- The visualizer no longer disappears aggressively on brief occlusion.
- A single launch can start the full demo flow.
- The system can advance through phases automatically.
- The system can also start from a manually selected phase for testing.
- Phase 2 still works standalone, but now as one phase in a larger state machine.

---

## Notes for Execution

- Prefer minimal changes first, then expand.
- Keep the perception loop separate from health reporting.
- Keep orchestration separate from motion math.
- Reuse the current Phase 2 math and preview logic instead of rewriting it.
- Add new phase handlers incrementally so the demo stays runnable during refactor.
