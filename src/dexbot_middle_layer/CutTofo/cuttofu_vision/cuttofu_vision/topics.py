"""Canonical ROS topic names for the CutTofo perception stack."""

TEXT_PROMPT_TOPIC = "/cuttofu/vision/text_prompt"
DETECTED_OBJECTS_TOPIC = "/cuttofu/perception/detected_objects"
OBJECTS_WITH_POSE_TOPIC = "/cuttofu/perception/objects_with_pose"
SEGMENTATION_RESULT_TOPIC = "/cuttofu/perception/segmentation_result"
TOFU_STATE_TOPIC = "/tofu_state"

# Legacy aliases (dexbot_middle_layer defaults before cuttofu_vision).
LEGACY_TEXT_PROMPT_TOPIC = "/sam3/text_prompt"
LEGACY_DETECTED_OBJECTS_TOPIC = "/detected_objects"
LEGACY_OBJECTS_WITH_POSE_TOPIC = "/objects_with_pose"
