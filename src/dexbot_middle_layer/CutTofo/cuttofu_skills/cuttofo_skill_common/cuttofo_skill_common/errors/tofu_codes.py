from __future__ import annotations

from .descriptors import ErrorModule

# --- Tofu prepare 3000-3099 ---
BIZ_TPREP_CONNECTING = 3000
BIZ_TPREP_ENABLE_ARM = 3001
BIZ_TPREP_WAITING_TOFU = 3002
BIZ_TPREP_TARGET_POSE = 3003
BIZ_TPREP_COMPUTING_IK = 3004
BIZ_TPREP_PREVIEWING_CUT = 3005
BIZ_TPREP_FK_VERIFY = 3006
BIZ_TPREP_MOVING = 3007
BIZ_TPREP_VERIFYING = 3008
BIZ_TPREP_INTERNAL = 3009
BIZ_TPREP_CANCELLED = 3010

# --- Tofu cut round 3100-3199 ---
BIZ_TCUT_INIT = 3100
BIZ_TCUT_ENABLE_ARM = 3101
BIZ_TCUT_CUT_CYCLES = 3110
BIZ_TCUT_RETURN_ANCHOR = 3120
BIZ_TCUT_WAIT_JOINTS = 3130
BIZ_TCUT_WAIT_HUMAN = 3140
BIZ_TCUT_CONFIG = 3150
BIZ_TCUT_CANCELLED = 3151
BIZ_TCUT_INTERNAL = 3152

# --- Tofu vertical cut 3200-3299 ---
BIZ_TVERT_INIT = 3200
BIZ_TVERT_ENABLE_ARM = 3201
BIZ_TVERT_READ_POSE = 3210
BIZ_TVERT_SEG_PRE_MID = 3220
BIZ_TVERT_MID_PUSH = 3230
BIZ_TVERT_SEG_POST_MID = 3240
BIZ_TVERT_SEG_LAST_RETRACT = 3250
BIZ_TVERT_TAIL_PUSH = 3260
BIZ_TVERT_RT_PATH = 3270
BIZ_TVERT_CONFIG = 3280
BIZ_TVERT_CANCELLED = 3281
BIZ_TVERT_INTERNAL = 3282

# --- Cucumber hold 3400-3499 ---
BIZ_CHOLD_CONNECTING = 3400
BIZ_CHOLD_ENABLE_ARM = 3401
BIZ_CHOLD_WAITING_VISION = 3402
BIZ_CHOLD_READ_POSE = 3403
BIZ_CHOLD_RT_MOVE = 3404
BIZ_CHOLD_RELEASE = 3405
BIZ_CHOLD_INTERNAL = 3410

# --- Pick place 3500-3599 ---
BIZ_PICK_VISION_PLATE = 3500
BIZ_PICK_CONNECT_ARM = 3501
BIZ_PICK_ENABLE_ARM = 3502
BIZ_PICK_RECORD_TCP = 3503
BIZ_PICK_O6_CONNECT = 3504
BIZ_PICK_O6_SEMI_CLOSE = 3505
BIZ_PICK_MOVE_GRAB1 = 3506
BIZ_PICK_MOVE_GRAB2 = 3507
BIZ_PICK_O6_GRAB = 3508
BIZ_PICK_MOVE_TO_PLATE = 3509
BIZ_PICK_O6_RELEASE = 3510
BIZ_PICK_RETURN_HOME = 3511
BIZ_PICK_CONFIG = 3512
BIZ_PICK_CANCELLED = 3513
BIZ_PICK_INTERNAL = 3599

# --- Orchestrator 3300-3399 ---
BIZ_TORCH_INVALID_PHASE = 3300
BIZ_TORCH_PREPARE_GOAL_SEND = 3310
BIZ_TORCH_PREPARE_GOAL_REJECTED = 3311
BIZ_TORCH_PREPARE_RESULT = 3312
BIZ_TORCH_CUT_ROUND_GOAL_SEND = 3320
BIZ_TORCH_CUT_ROUND_GOAL_REJECTED = 3321
BIZ_TORCH_CUT_ROUND_RESULT = 3322
BIZ_TORCH_VERTICAL_GOAL_SEND = 3330
BIZ_TORCH_VERTICAL_GOAL_REJECTED = 3331
BIZ_TORCH_VERTICAL_RESULT = 3332

_PREPARE_STAGE_CODES = {
    "connecting": BIZ_TPREP_CONNECTING,
    "enable_arm": BIZ_TPREP_ENABLE_ARM,
    "waiting_tofu": BIZ_TPREP_WAITING_TOFU,
    "target_pose": BIZ_TPREP_TARGET_POSE,
    "computing_ik": BIZ_TPREP_COMPUTING_IK,
    "previewing_cut": BIZ_TPREP_PREVIEWING_CUT,
    "fk_verify": BIZ_TPREP_FK_VERIFY,
    "moving": BIZ_TPREP_MOVING,
    "verifying": BIZ_TPREP_VERIFYING,
    "internal": BIZ_TPREP_INTERNAL,
    "cancelled": BIZ_TPREP_CANCELLED,
}

_CUT_ROUND_STAGE_CODES = {
    "init": BIZ_TCUT_INIT,
    "enable_arm": BIZ_TCUT_ENABLE_ARM,
    "cut_cycles": BIZ_TCUT_CUT_CYCLES,
    "return_anchor": BIZ_TCUT_RETURN_ANCHOR,
    "wait_joints": BIZ_TCUT_WAIT_JOINTS,
    "wait_human": BIZ_TCUT_WAIT_HUMAN,
    "config": BIZ_TCUT_CONFIG,
    "cancelled": BIZ_TCUT_CANCELLED,
    "internal": BIZ_TCUT_INTERNAL,
}

_VERTICAL_STAGE_CODES = {
    "init": BIZ_TVERT_INIT,
    "enable_arm": BIZ_TVERT_ENABLE_ARM,
    "read_pose": BIZ_TVERT_READ_POSE,
    "seg_pre_mid": BIZ_TVERT_SEG_PRE_MID,
    "mid_push": BIZ_TVERT_MID_PUSH,
    "seg_post_mid": BIZ_TVERT_SEG_POST_MID,
    "seg_last_retract": BIZ_TVERT_SEG_LAST_RETRACT,
    "tail_push": BIZ_TVERT_TAIL_PUSH,
    "rt_path": BIZ_TVERT_RT_PATH,
    "config": BIZ_TVERT_CONFIG,
    "cancelled": BIZ_TVERT_CANCELLED,
    "internal": BIZ_TVERT_INTERNAL,
}

_CUCUMBER_HOLD_STAGE_CODES = {
    "connecting": BIZ_CHOLD_CONNECTING,
    "enable_arm": BIZ_CHOLD_ENABLE_ARM,
    "waiting_vision": BIZ_CHOLD_WAITING_VISION,
    "read_pose": BIZ_CHOLD_READ_POSE,
    "rt_move": BIZ_CHOLD_RT_MOVE,
    "release": BIZ_CHOLD_RELEASE,
    "internal": BIZ_CHOLD_INTERNAL,
}

_PICK_PLACE_STAGE_CODES = {
    "vision_plate": BIZ_PICK_VISION_PLATE,
    "connect_arm": BIZ_PICK_CONNECT_ARM,
    "enable_arm": BIZ_PICK_ENABLE_ARM,
    "record_tcp": BIZ_PICK_RECORD_TCP,
    "o6_connect": BIZ_PICK_O6_CONNECT,
    "o6_semi_close": BIZ_PICK_O6_SEMI_CLOSE,
    "move_grab1": BIZ_PICK_MOVE_GRAB1,
    "move_grab2": BIZ_PICK_MOVE_GRAB2,
    "o6_grab": BIZ_PICK_O6_GRAB,
    "move_to_plate": BIZ_PICK_MOVE_TO_PLATE,
    "o6_release": BIZ_PICK_O6_RELEASE,
    "return_home": BIZ_PICK_RETURN_HOME,
    "config": BIZ_PICK_CONFIG,
    "cancelled": BIZ_PICK_CANCELLED,
    "internal": BIZ_PICK_INTERNAL,
}

_ORCH_STAGE_CODES = {
    "invalid_phase": BIZ_TORCH_INVALID_PHASE,
    "prepare_goal_send": BIZ_TORCH_PREPARE_GOAL_SEND,
    "prepare_goal_rejected": BIZ_TORCH_PREPARE_GOAL_REJECTED,
    "prepare_result": BIZ_TORCH_PREPARE_RESULT,
    "cut_round_goal_send": BIZ_TORCH_CUT_ROUND_GOAL_SEND,
    "cut_round_goal_rejected": BIZ_TORCH_CUT_ROUND_GOAL_REJECTED,
    "cut_round_result": BIZ_TORCH_CUT_ROUND_RESULT,
    "vertical_goal_send": BIZ_TORCH_VERTICAL_GOAL_SEND,
    "vertical_goal_rejected": BIZ_TORCH_VERTICAL_GOAL_REJECTED,
    "vertical_result": BIZ_TORCH_VERTICAL_RESULT,
}


def module_prefix(module: ErrorModule) -> str:
    return {
        ErrorModule.TOFU_PREPARE: "TPREP",
        ErrorModule.TOFU_CUT_ROUND: "TCUT",
        ErrorModule.TOFU_VERTICAL_CUT: "TVERT",
        ErrorModule.CUCUMBER_HOLD: "CHOLD",
        ErrorModule.TOFU_ORCHESTRATOR: "TORCH",
        ErrorModule.PICK_PLACE: "PICK",
        ErrorModule.UTILITY: "UTIL",
    }.get(module, "GEN")


def module_path_prefix(module: ErrorModule) -> str:
    return {
        ErrorModule.TOFU_PREPARE: "tofu_prepare",
        ErrorModule.TOFU_CUT_ROUND: "tofu_cut_round",
        ErrorModule.TOFU_VERTICAL_CUT: "tofu_vertical_cut",
        ErrorModule.CUCUMBER_HOLD: "cucumber_hold",
        ErrorModule.TOFU_ORCHESTRATOR: "tofu_orchestrator",
        ErrorModule.PICK_PLACE: "pick_place",
        ErrorModule.UTILITY: "utility",
    }.get(module, "generic")


def canonical_stage_path(module: ErrorModule, stage: str) -> str:
    prefix = module_path_prefix(module)
    token = stage.strip() or "unknown"
    return f"{prefix}:{token}"


def stage_token(stage: str) -> str:
    if not stage:
        return "UNK"
    normalized = "".join(ch for ch in stage if ch.isalnum() or ch == "_")
    return normalized.upper()[:24] or "UNK"


def biz_code_for_module_stage(module: ErrorModule, stage: str) -> int:
    key = stage.strip().lower()
    if module == ErrorModule.TOFU_PREPARE:
        return _PREPARE_STAGE_CODES.get(key, BIZ_TPREP_COMPUTING_IK)
    if module == ErrorModule.TOFU_CUT_ROUND:
        return _CUT_ROUND_STAGE_CODES.get(key, BIZ_TCUT_CUT_CYCLES)
    if module == ErrorModule.TOFU_VERTICAL_CUT:
        return _VERTICAL_STAGE_CODES.get(key, BIZ_TVERT_RT_PATH)
    if module == ErrorModule.CUCUMBER_HOLD:
        return _CUCUMBER_HOLD_STAGE_CODES.get(key, BIZ_CHOLD_RT_MOVE)
    if module == ErrorModule.TOFU_ORCHESTRATOR:
        return _ORCH_STAGE_CODES.get(key, BIZ_TORCH_INVALID_PHASE)
    if module == ErrorModule.PICK_PLACE:
        return _PICK_PLACE_STAGE_CODES.get(key, BIZ_PICK_VISION_PLATE)
    return 1


def classify_error(source: str, code: int, stage: str, detail: str) -> str:
    text = f"{source} {code} {stage} {detail}".lower()
    if "timeout" in text or "timed out" in text:
        return "TIMEOUT"
    if "cancel" in text or "interrupt" in text:
        return "CANCEL"
    if "connect" in text:
        return "CONN"
    if "ik" in text or "preview" in text:
        return "IK"
    if "joint" in text or "move" in text or "arrival" in text:
        return "MOTION"
    if "config" in text or "unsupported" in text or "invalid" in text:
        return "CONFIG"
    if "vision" in text or "tofu state" in text:
        return "VISION"
    if "internal" in text:
        return "INTERNAL"
    return "UNKNOWN"


def error_hint(error_class: str) -> str:
    return {
        "TIMEOUT": "check upstream service latency and increase timeout if needed",
        "CONN": "verify xCore arm services and namespace",
        "IK": "relax prepare geometry or increase candidate_count",
        "MOTION": "inspect joint limits, speed, and RT path parameters",
        "CONFIG": "fix skill profile YAML or launch parameters",
        "VISION": "ensure valid objects_with_pose before prepare",
        "CANCEL": "operation cancelled by user or supervisor",
        "INTERNAL": "inspect node logs for stack trace",
    }.get(error_class, "inspect logs and downstream error detail")
