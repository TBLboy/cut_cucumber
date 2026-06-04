from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum, auto


class ErrorModule(Enum):
    TOFU_PREPARE = auto()
    TOFU_CUT_ROUND = auto()
    TOFU_VERTICAL_CUT = auto()
    CUCUMBER_HOLD = auto()
    TOFU_ORCHESTRATOR = auto()
    PICK_PLACE = auto()
    UTILITY = auto()


@dataclass
class ErrorContext:
    sdk_code: int = 0
    sdk_msg: str = ""
    op: str = "execute"
    stage_path: str = ""


@dataclass
class ErrorDescriptor:
    source: str = "biz"
    code: int = 0
    stage: str = ""
    error_class: str = "UNKNOWN"
    tag: str = ""
    detail: str = ""
    hint: str = ""
    context: ErrorContext = field(default_factory=ErrorContext)
