# Requirements

## Project Summary

- Goal: Build a robotic arm grasping pipeline using SAM3 segmentation + geometric 6D pose estimation for a tofu/food cutting task
- Users: TBL (operator)
- Current stage: Perception pipeline prototyping
- Workspace: `/home/tbl/Project/dexbot_ros2_ws/src/cuttofo_xcore`

## Task Scope

- In scope:
  - SAM3 segmentation integration with RealSense camera
  - Geometric 6D pose estimation from SAM3 mask + depth (PCA-based OBB)
  - ROS2 pipeline: camera → SAM3 → pose_estimator → grasp planning → arm execution
  - Integration with existing cuttofo_xcore motion control demos
- Out of scope:
  - Hand-eye calibration (deferred, camera mount type unconfirmed)
  - Deep learning 6D pose estimation (FoundationPose/Uni6D)
  - Force/impedance control details
  - Actual gripper hardware

## Constraints

- ROS2 / ament_python packages
- xCore/Lbot backend (NOT xbot backend)
- ROS_DOMAIN_ID=13
- RealSense D435I camera
- SAM3 model at `/home/tbl/Project/models/sam3`
- Camera topics: RealSense publishes under `/camera/camera/...` prefix (confirmed from sam3_detector_node working with `/camera/camera/color/image_raw`)
- Workspace path: `~/Project/dexbot_ros2_ws` (NOT `~/Yiping/dexbot_ros2_ws`)

## Key Decisions

- 6D pose method: SAM3 mask + depth → PCA-based OBB (existing placeholder in vision_utils.py)
- Text prompt for SAM3: "cup", "orange", "tomato" (configurable at runtime)
- Calibration file: `/home/tbl/Project/dexbot_ros2_ws/src/config/calibration_result.yaml` (T_base_cam exists)
- Hand-eye calibration: Deferred — camera mount type unknown

## Open Questions

- Camera mount: Fixed (eye-to-hand) or on-tool (eye-in-hand)? Unconfirmed
- RealSense launch: What launch file启动 RealSense? Not currently running
- Depth topic path: Likely `/camera/camera/depth/image_raw` (vs default `/camera/depth/image_raw`)
- Grasp planning: How to convert OBB pose to grasp candidates? Not yet designed
- Object texture: How textured is "textured"? PCA may have ambiguity for symmetric objects

## Acceptance Criteria

- RealSense camera publishes color + depth topics
- sam3_detector_node outputs /detected_objects with masks
- pose_estimator_node outputs /objects_with_pose with 6D poses in Body_Base_link frame
- /objects_with_pose visible in RViz with correct transform
- Grasp candidate can be generated from pose + object dimensions
- Arm can move to grasp pose (integration with cuttofo_xcore demos)
