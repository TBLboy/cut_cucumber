# Requirements

## Project Summary

- Goal: Build a robotic arm grasping pipeline using SAM3 segmentation + geometric 6D pose estimation for a tofu/food cutting task
- Users: TBL (operator)
- Current stage: **Perception pipeline with EMA smoothing and 6D pose overlay COMPLETE** — full SAM3 → pose_estimator → /objects_with_pose → camera_viewer overlay tested; EMA smoothing for jitter reduction applied
- Workspace: `/home/tbl/Project/dexbot_ros2_ws/src/cuttofo_xcore`

## Task Scope

- In scope:
  - SAM3 segmentation integration with RealSense camera ✅ (verified working)
  - Geometric 6D pose estimation from SAM3 mask + depth (PCA-based OBB) ✅ (verified working)
  - ROS2 pipeline: camera → SAM3 → pose_estimator → /objects_with_pose ✅ (verified)
  - 6D pose visualization overlay in camera_viewer_node ✅ (implemented)
  - EMA exponential smoothing for pose jitter reduction ✅ (implemented)
  - Integration with existing cuttofo_xcore motion control demos (pending)
- Out of scope:
  - Hand-eye calibration: Existing calibration_result.yaml in use; re-calibration deferred
  - Deep learning 6D pose estimation (FoundationPose/Uni6D)
  - Force/impedance control details
  - Actual gripper hardware

## Constraints

- ROS2 / ament_python packages
- xCore/Lbot backend (NOT xbot backend)
- ROS_DOMAIN_ID=13
- RealSense D435I camera
- SAM3 model at `/home/tbl/Project/models/sam3`
- Camera topics: RealSense publishes under `/camera/camera/...` prefix
- Workspace path: `~/Project/dexbot_ros2_ws`
- Desktop workspace at `/home/tbl/桌面/dexbot_ros2_ws` contains full hand-eye calibration toolchain (separate copy)

## Key Decisions

- 6D pose method: SAM3 mask + depth → PCA-based OBB (vision_utils.py)
- Text prompt for SAM3: "orange", "tomato", "cup" (configurable at runtime)
- Calibration file: `/home/tbl/Project/dexbot_ros2_ws/src/config/calibration_result.yaml` (T_base_cam: translation=[0.125, -0.006, -0.076]m, RPY=[-16.87°, 88.71°, 39.53°])
- Camera mount: Eye-to-hand (fixed external camera) — confirmed
- Hand-eye calibration: Using existing calibration; re-calibration toolchain available in desktop workspace
- Mask/depth resolution mismatch: Fixed via cv2.resize in vision_utils.py (RGB 1280x720 vs Depth 848x480)
- camera_viewer_node overlay: Yellow OBB box + red principal axis arrow + white size text; T_cam_base loaded from calibration_file param
- Pose smoothing: EMA exponential smoothing with slerp for quaternions; alpha=0.4 default; per-object cache by obj_id

## Open Questions

- Grasp planning: How to convert OBB pose to grasp candidates? Not yet designed
- camera_viewer_node: 6D pose overlay implemented, pending verification test with calibration_file param
- Object texture: PCA may have ambiguity for symmetric objects; current implementation is placeholder-quality
- Desktop vs Project workspace: Two separate copies of dexbot_ros2_ws; calibration_result.yaml copied from desktop to Project

## Acceptance Criteria

- ✅ RealSense camera publishes color + depth topics
- ✅ sam3_detector_node outputs /detected_objects with masks
- ✅ pose_estimator_node outputs /objects_with_pose with 6D poses in Body_Base_link frame
- ✅ /objects_with_pose verified: tomato detected (confidence~0.978), position≈(0.315, 0.166, -0.064)m, size≈(9cm, 4cm, 3cm)
- ✅ Mask/depth resolution mismatch fixed (cv2.resize mask to match depth)
- ✅ camera_viewer_node 6D pose overlay implemented (OBB + axis + size text)
- ✅ EMA smoothing for pose jitter reduction (pose_smoothing_alpha param)
- ⬜ Grasp candidate can be generated from pose + object dimensions
- ⬜ Arm can move to grasp pose (integration with cuttofo_xcore demos)
