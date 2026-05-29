from cuttofo_skill_common.errors import ErrorModule, build_biz_error, format_error_msg


def test_format_error_msg_contains_tags():
    desc = build_biz_error(
        ErrorModule.TOFU_PREPARE,
        "computing_ik",
        "ik_no_solution: valid_candidates=0",
        profile="first_cut",
    )
    text = format_error_msg(desc)
    assert "TPREP" in desc.tag
    assert "tofu_prepare:computing_ik" in desc.context.stage_path
    assert "profile=first_cut" in desc.detail
    assert "[src=biz" in text
    assert "code=3004" in text
