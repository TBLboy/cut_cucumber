import pytest

from dexbot_toolbox.gui.arm_hand_gui import (
    ArmHandGUI,
    _classify_mixed_sequence_token,
    _compute_servo_progress,
    _extract_servo_pose6_from_record,
    _is_servo_target_reached,
    _make_arm_bank_record,
)


def test_extract_servo_pose6_from_record_reads_cartesian_pose():
    rec = {
        "format": "ros_movejoints_pose_v3",
        "cartesian_pose_frame": "flangeInBase",
        "cartesian_pose_semantic": "flange_native",
        "joint_positions": [0.0] * 7,
        "cartesian_pose": {
            "position": {"x": 0.1, "y": 0.2, "z": 0.3},
            "orientation": {"x": 0.0, "y": 0.0, "z": 0.0, "w": 1.0},
        },
    }

    pose6 = _extract_servo_pose6_from_record(rec)

    assert pose6[:3] == pytest.approx([0.1, 0.2, 0.3])
    assert pose6[3:] == pytest.approx([0.0, 0.0, 0.0])


def test_extract_servo_pose6_from_record_rejects_legacy_entries():
    rec = {
        "format": "ros_movejoints_v1",
        "joint_positions": [0.0] * 7,
    }

    with pytest.raises(ValueError, match="cartesian_pose"):
        _extract_servo_pose6_from_record(rec)


def test_extract_servo_pose6_from_record_rejects_v2_pose_without_flange_metadata():
    rec = {
        "format": "ros_movejoints_pose_v2",
        "joint_positions": [0.0] * 7,
        "cartesian_pose": {
            "position": {"x": 0.1, "y": 0.2, "z": 0.3},
            "orientation": {"x": 0.0, "y": 0.0, "z": 0.0, "w": 1.0},
        },
    }

    with pytest.raises(ValueError, match="重新 Record"):
        _extract_servo_pose6_from_record(rec)


def test_make_arm_bank_record_marks_flange_native_v3():
    pose_dict = {
        "position": {"x": 0.1, "y": 0.2, "z": 0.3},
        "orientation": {"x": 0.0, "y": 0.0, "z": 0.0, "w": 1.0},
    }

    rec = _make_arm_bank_record([0.0] * 7, pose_dict, saved_at_unix=123.0)

    assert rec["format"] == "ros_movejoints_pose_v3"
    assert rec["saved_at_unix"] == pytest.approx(123.0)
    assert rec["cartesian_pose_frame"] == "flangeInBase"
    assert rec["cartesian_pose_semantic"] == "flange_native"
    assert rec["cartesian_pose"] == pose_dict


def test_compute_servo_progress_prefers_distance_when_pose_is_valid():
    progress, mode = _compute_servo_progress(
        current_pose6=[0.2, 0.0, 0.0, 0.0, 0.0, 0.0],
        start_pose6=[0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
        target_pose6=[1.0, 0.0, 0.0, 0.0, 0.0, 0.0],
        elapsed_s=0.1,
        nominal_duration_s=1.0,
    )

    assert progress == pytest.approx(0.2)
    assert mode == "distance"


def test_compute_servo_progress_falls_back_to_time_for_short_segments():
    progress, mode = _compute_servo_progress(
        current_pose6=[0.0005, 0.0, 0.0, 0.0, 0.0, 0.0],
        start_pose6=[0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
        target_pose6=[0.001, 0.0, 0.0, 0.0, 0.0, 0.0],
        elapsed_s=0.8,
        nominal_duration_s=1.0,
    )

    assert progress == pytest.approx(0.8)
    assert mode == "time"


def test_is_servo_target_reached_accepts_close_translation_targets():
    assert _is_servo_target_reached(
        current_pose6=[0.1005, 0.0, 0.0, 0.0, 0.0, 0.0],
        target_pose6=[0.1000, 0.0, 0.0, 0.0, 0.0, 0.0],
        distance_fallback_m=0.005,
    ) is True


def test_is_servo_target_reached_rejects_orientation_only_mismatch():
    assert _is_servo_target_reached(
        current_pose6=[0.1, 0.2, 0.3, 0.0, 0.0, 0.0],
        target_pose6=[0.1, 0.2, 0.3, 0.0, 0.0, 0.5],
        distance_fallback_m=0.005,
    ) is False


def test_list_pose_files_accepts_any_json_in_legacy_poses_o6_dir(tmp_path):
    legacy_dir = tmp_path / "poses" / "poses_o6"
    legacy_dir.mkdir(parents=True)
    (legacy_dir / "right_open.json").write_text('{"angles":[0,0,0,0,0,0]}', encoding="utf-8")
    (legacy_dir / "left_grasp.json").write_text('{"angles":[1,2,3,4,5,6]}', encoding="utf-8")

    gui = ArmHandGUI.__new__(ArmHandGUI)
    gui.ws_root = tmp_path
    gui._hand_model = lambda: "o6"
    gui._side_normalized = lambda: "right"

    files = gui._list_pose_files()

    assert [p.name for p in files] == ["left_grasp.json", "right_open.json"]


def test_classify_mixed_sequence_token_resolves_hand_pose_by_basename(tmp_path):
    pose_path = tmp_path / "right_catch.json"
    pose_path.write_text('{"angles":[0,0,0,0,0,0]}', encoding="utf-8")

    kind, value = _classify_mixed_sequence_token(
        "right_catch",
        arm_bank={},
        pose_files=[pose_path],
    )

    assert kind == "hand"
    assert value == pose_path


def test_classify_mixed_sequence_token_prefers_arm_bank_on_name_conflict(tmp_path):
    pose_path = tmp_path / "start.json"
    pose_path.write_text('{"angles":[0,0,0,0,0,0]}', encoding="utf-8")

    kind, value = _classify_mixed_sequence_token(
        "start",
        arm_bank={"start": {"joints": [0.0] * 7}},
        pose_files=[pose_path],
    )

    assert kind == "arm"
    assert value == "start"


def test_classify_mixed_sequence_token_rejects_unknown_token(tmp_path):
    with pytest.raises(ValueError, match="unknown"):
        _classify_mixed_sequence_token(
            "missing_pose",
            arm_bank={},
            pose_files=[tmp_path / "right_open.json"],
        )
