from __future__ import annotations

from .descriptors import ErrorContext, ErrorDescriptor, ErrorModule
from .tofu_codes import (
    biz_code_for_module_stage,
    canonical_stage_path,
    classify_error,
    error_hint,
    module_prefix,
    stage_token,
)


def build_error_tag(module: ErrorModule, stage: str, error_class: str) -> str:
    return f"{module_prefix(module)}-{stage_token(stage)}-{error_class}"


def build_biz_error(
    module: ErrorModule,
    stage: str,
    detail: str,
    *,
    biz_code: int | None = None,
    op: str = "execute",
    error_class: str = "",
    profile: str = "",
) -> ErrorDescriptor:
    code = biz_code if biz_code is not None else biz_code_for_module_stage(module, stage)
    err_class = error_class or classify_error("biz", code, stage, detail)
    stage_path = canonical_stage_path(module, stage)
    if profile:
        detail = f"profile={profile}; {detail}"
    return ErrorDescriptor(
        source="biz",
        code=code,
        stage=stage,
        error_class=err_class,
        tag=build_error_tag(module, stage, err_class),
        detail=detail,
        hint=error_hint(err_class),
        context=ErrorContext(op=op, stage_path=stage_path),
    )


def build_sdk_error(
    module: ErrorModule,
    stage: str,
    detail: str,
    *,
    sdk_code: int = 0,
    sdk_msg: str = "",
    op: str = "execute",
    error_class: str = "",
) -> ErrorDescriptor:
    err_class = error_class or classify_error("sdk", sdk_code, stage, detail)
    return ErrorDescriptor(
        source="sdk",
        code=sdk_code or biz_code_for_module_stage(module, stage),
        stage=stage,
        error_class=err_class,
        tag=build_error_tag(module, stage, err_class),
        detail=detail,
        hint=error_hint(err_class),
        context=ErrorContext(
            sdk_code=sdk_code,
            sdk_msg=sdk_msg,
            op=op,
            stage_path=canonical_stage_path(module, stage),
        ),
    )
