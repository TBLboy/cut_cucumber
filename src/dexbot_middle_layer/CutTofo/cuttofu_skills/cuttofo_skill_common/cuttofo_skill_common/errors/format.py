from __future__ import annotations

from .descriptors import ErrorDescriptor


def escape_summary_value(text: str) -> str:
    return text.replace("\\", "\\\\").replace('"', '\\"')


def format_error_msg(descriptor: ErrorDescriptor) -> str:
    sdk_code = descriptor.context.sdk_code if descriptor.context.sdk_code else "na"
    op = descriptor.context.op or "na"
    stage_path = descriptor.context.stage_path or "na"
    sdk_msg = escape_summary_value(descriptor.context.sdk_msg)

    formatted = (
        f'[sdk_code={sdk_code} op={op} stage_path={stage_path} sdk_msg="{sdk_msg}"] '
        f"[src={descriptor.source} stage={descriptor.stage} class={descriptor.error_class} "
        f"code={descriptor.code} tag={descriptor.tag}] {descriptor.detail}"
    )
    if descriptor.hint:
        formatted += f"; hint={descriptor.hint}"
    return formatted
