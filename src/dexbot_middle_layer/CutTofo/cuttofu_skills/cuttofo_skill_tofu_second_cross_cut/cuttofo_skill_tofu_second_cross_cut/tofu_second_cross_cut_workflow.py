from __future__ import annotations


def workflow_summary() -> dict:
    return {
        "stages": [
            "hook_lift",
            "transfer_to_drop_zone",
            "left_scrape_drop",
            "return_to_next_cut_anchor",
        ],
        "implemented": ["hook_lift_debug_entrypoint"],
    }
