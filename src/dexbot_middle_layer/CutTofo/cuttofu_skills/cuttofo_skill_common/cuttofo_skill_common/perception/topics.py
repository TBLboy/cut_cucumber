"""CutTofo perception topic names (mirror cuttofu_vision.topics)."""

TEXT_PROMPT_TOPIC = "/cuttofu/vision/text_prompt"
DETECTED_OBJECTS_TOPIC = "/cuttofu/perception/detected_objects"
OBJECTS_WITH_POSE_TOPIC = "/cuttofu/perception/objects_with_pose"
TOFU_OBJECTS_WITH_POSE_TOPIC = "/cuttofu/perception/tofu_objects_with_pose"
TOFU_STATE_TOPIC = "/cuttofu/perception/tofu_state"
# hold 锁定后发布，prepare（黄瓜编排）可复用，避免左臂遮挡后重识别
SHARED_CUCUMBER_GEOMETRY_TOPIC = "/cuttofu/perception/shared_cucumber_geometry"
# sauce_pour 等 skill 可复用的豆腐/盘子几何（TRANSIENT_LOCAL）
SHARED_TOFU_GEOMETRY_TOPIC = "/cuttofu/perception/shared_tofu_geometry"
