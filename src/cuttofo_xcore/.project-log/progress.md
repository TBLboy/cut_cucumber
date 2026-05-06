# Progress Log

## 2026-05-06 Local Time

- Objective: Record current working state; understand existing perception pipeline for arm grasping task
- Work completed:
  - Explored cuttofo_xcore package — pure motion control package, no perception/calibration/pose estimation code
  - Explored full dexbot_ros2_ws perception pipeline:
    - sam3_detector_node.py: SAM3 segmentation, publishes /detected_objects (ObjectStateArray with mask), supports image_topic param
    - vision_utils.py: PCA-based OBB 6D pose estimation from mask+depth (placeholder marked with warnings)
    - pose_estimator_node.py: ROS2 wrapper — subscribes /detected_objects + depth + camera_info, publishes /objects_with_pose
    - camera_viewer_node.py: OpenCV visualization with SAM3 mask overlay, supports image_topic param
    - calibration_result.yaml: T_base_cam transformation exists at /home/tbl/Project/dexbot_ros2_ws/src/config/
  - Verified running nodes: only /sam3_detector_node and /hand_monitor active
  - Verified topics: /camera/color/image_raw and /sam3/segmentation_result exist; depth topic absent (camera not running)
  - sam3_detector_node confirmed working with /camera/camera/color/image_raw
  - Fixed sam3_detector_node.py: added declare_parameter("image_topic", "/camera/color/image_raw") and parameterized create_subscription (previous session)
- Problems encountered:
  - RealSense camera NOT running — /camera/depth/image_raw absent
  - pose_estimator_node NOT running
  - Depth topic path likely /camera/camera/depth/image_raw (not /camera/depth/image_raw)
  - vision_utils.py PCA method is placeholder for production use
- Resolution: N/A — investigation only
- Verification: ros2 topic list, ros2 node list, python3 -m py_compile all passed
- Files changed: None (read-only investigation)
- Next steps:
  1. Confirm RealSense startup method (which launch file?)
  2. Fix depth topic path in pose_estimator_node if needed (/camera/camera/depth/image_raw)
  3. Start pose_estimator_node
  4. Test full pipeline: camera → SAM3 → /detected_objects → pose_estimator → /objects_with_pose
  5. Improve vision_utils.py PCA method for textured objects

## 2026-05-06 Local Time (Session 3)

- Objective: Complete full perception pipeline test — SAM3 segmentation + 6D pose estimation
- Work completed:
  - User copied calibration_result.yaml from desktop workspace: `/home/tbl/桌面/dexbot_ros2_ws/src/config/calibration_result.yaml` → `/home/tbl/Project/dexbot_ros2_ws/src/config/`
  - calibration_result.yaml contains T_base_cam transformation: translation=[0.125, -0.006, -0.076]m, rotation RPY=[-16.87°, 88.71°, 39.53°]
  - Desktop workspace (/) contains FULL hand-eye calibration toolchain:
    - hand_eye_calibration_node.py (cv2.calibrateRobotWorldHandEye based)
    - aruco_detector_node.py
    - hand_eye_static_tf_publisher.py
    - calibrate_tool_offset.py
    - calibrate_arm_geometry.py
    - calibration_manual_withUI.launch.py
    - 3 calibration_result.yaml files (28/15/30 samples with varying RMSE)
  - pose_estimator_node requires explicit calibration_file parameter — default paths (install/dexbot_bottom_layer/share/... and /home/kim/...) do not exist
- Problems encountered:
  - Desktop workspace is a SEPARATE copy from Project workspace — different src/ directories
  - Project workspace (/) lacked calibration_result.yaml initially
- Resolution: Copied calibration_result.yaml from desktop workspace to Project workspace src/config/
- Verification:
  - pose_estimator_node launched with params: depth_topic=/camera/camera/depth/image_rect_raw, camera_info_topic=/camera/camera/color/camera_info, calibration_file=/home/tbl/Project/dexbot_ros2_ws/src/config/calibration_result.yaml
  - ros2 topic echo /objects_with_pose --once: SUCCESS — tomato detected with 6D pose in Body_Base_link frame
  - Output verified: class_id=tomato, confidence=0.978, position=[0.279, 0.169, -0.004]m, size=[0.112, 0.056, 0.031]m
- Files changed:
  - `/home/tbl/Project/dexbot_ros2_ws/src/config/calibration_result.yaml` (copied from desktop workspace)
## 2026-05-06 Local Time (Session 4)

- Objective: Add 6D pose visualization overlay to camera_viewer_node; fix mask/depth resolution mismatch
- Work completed:
  1. **camera_viewer_node.py upgrade (FULL version)**:
     - Added ObjectStateArray subscription for /objects_with_pose
     - Added calibration_file parameter (loads T_base_cam, computes T_cam_base inverse)
     - Added auto camera_info subscription (infers from image_topic path)
     - Added _draw_pose_overlay(): draws yellow OBB bounding box (12 edges) + red principal axis arrow + size text
     - Added _project_points(): 3D(base)→2D(image) projection using T_cam_base + K matrix
     - Pose overlay priority: always drawn on top of SAM3/CALIBRATION/RAW images
     - pose_topic parameter (default: /objects_with_pose)
  2. **vision_utils.py mask/depth resolution mismatch fix**:
     - Error: "index 894 is out of bounds for axis 1 with size 848" — RGB 1280x720 vs Depth 848x480
     - Fix: Added auto-resize of mask to match depth image dimensions at get_pose_from_mask() entry
     - 3 lines of code: if shape mismatch, cv2.resize mask to match depth
- Problems encountered:
  - Mask (1280x720) and depth (848x480) resolution mismatch caused index out of bounds
- Resolution: Added cv2.resize in vision_utils.py get_pose_from_mask() entry
- Verification:
  - python3 -m py_compile on camera_viewer_node.py: pass
  - colcon build --packages-select dexbot_toolbox: pass
  - colcon build --packages-select dexbot_middle_layer: pass
- Files changed:
  - `src/dexbot_toolbox/dexbot_toolbox/visualization/camera_viewer_node.py`: full overlay implementation (~200 lines added)
  - `src/dexbot_middle_layer/dexbot_middle_layer/vision/pipeline/vision_utils.py`: mask resize fix
## 2026-05-06 Local Time (Session 5)

- Objective: Fix OBB pose jittering — yellow bounding box fluctuating even when tomato is stationary
- Root cause: RealSense depth noise + SAM3 mask boundary variation → PCA sensitive to point cloud distribution changes
- Observed jitter: position ±2mm, size ±6mm, quaternion angles fluctuating frame-to-frame
- Work completed:
  - Added EMA (Exponential Moving Average) smoothing to pose_estimator_node.py:
    - New parameter: `pose_smoothing_alpha` (default 0.4, range 0.01-1.0)
    - Position: EMA smoothing (alpha * raw + (1-alpha) * old)
    - Rotation: Spherical linear interpolation (slerp) for quaternion smoothing
    - Extents: EMA smoothing
    - Principal axis: recomputed from smoothed quaternion → rotation matrix
    - Per-object smoothing cache: `_smoothed_poses` dict keyed by obj_id
  - New methods: `_smooth_pose()` and `_slerp_quat()`
- Problems encountered:
  - OBB box jittering despite object being stationary (depth noise + mask boundary variation)
- Resolution: Implemented EMA exponential smoothing with slerp for quaternions
- Verification:
  - python3 -m py_compile on pose_estimator_node.py: pass
  - colcon build --packages-select dexbot_middle_layer: pass
- Files changed:
  - `src/dexbot_middle_layer/dexbot_middle_layer/pose_estimator_node.py`: added pose_smoothing_alpha param, _smooth_pose(), _slerp_quat(), EMA smoothing in synced_callback
- Next steps:
  1. Test pose_estimator_node with smoothing — verify OBB stability
  2. Test camera_viewer_node with calibration_file param — verify pose overlay display
  3. Integrate /objects_with_pose with cuttofo_xcore arm grasping control
