"""Resolve AR5 visualization assets under CutTofo/toolbox."""

from __future__ import annotations

import contextlib
import os
from typing import Dict

try:
    from ament_index_python.packages import PackageNotFoundError, get_package_share_directory
except ImportError:  # pragma: no cover - launch-time without ROS env
    PackageNotFoundError = Exception

    def get_package_share_directory(_package: str) -> str:  # type: ignore[misc]
        raise PackageNotFoundError


CUTTOFO_REL = os.path.join("dexbot_middle_layer", "CutTofo")
AR5_TOOLBOX_REL = os.path.join(CUTTOFO_REL, "toolbox")

_AR5_PACKAGES = (
    "ar5_dual_arm_bringup",
    "ar5_07r_w4c1c1_description",
    "ar5_07l_w4c1c1_description",
)


def _has_dexbot_src_tree(root: str) -> bool:
    return os.path.isdir(os.path.join(root, "src", "dexbot_bottom_layer"))


def _nested_dexbot_ros2_ws(colcon_root: str) -> str | None:
    """Colcon root may be dexbot_ros2_ws_525 with sources under dexbot_ros2_ws/."""
    inner = os.path.join(colcon_root, "dexbot_ros2_ws")
    if _has_dexbot_src_tree(inner):
        return os.path.normpath(inner)
    return None


def _resolve_ws_candidate(candidate: str) -> str | None:
    candidate = os.path.normpath(candidate)
    if _has_dexbot_src_tree(candidate):
        return candidate
    return _nested_dexbot_ros2_ws(candidate)


def find_ws_root() -> str:
    env_root = os.environ.get("DEXBOT_WS_ROOT", "").strip()
    if env_root:
        resolved = _resolve_ws_candidate(env_root)
        if resolved:
            return resolved

    here = os.path.dirname(os.path.abspath(__file__))
    candidate = here
    for _ in range(16):
        resolved = _resolve_ws_candidate(candidate)
        if resolved:
            return resolved
        parent = os.path.dirname(candidate)
        if parent == candidate:
            break
        candidate = parent

    if env_root:
        return os.path.normpath(env_root)

    for fallback in (
        os.path.expanduser("~/projects/dexbot_ros2_ws_525/dexbot_ros2_ws"),
        os.path.expanduser("~/projects/dexbot_ros2_ws"),
        os.path.expanduser("~/Project/dexbot_ros2_ws"),
    ):
        resolved = _resolve_ws_candidate(fallback)
        if resolved:
            return resolved

    return os.path.expanduser("~/projects/dexbot_ros2_ws_525/dexbot_ros2_ws")


def cuttofo_root(ws_root: str | None = None) -> str:
    root = find_ws_root() if ws_root is None else ws_root
    return os.path.join(root, "src", CUTTOFO_REL)


RIGHT_HAND_EYE_CALIB_FILENAME = "calibration_result_right.yaml"


def default_hand_eye_calibration_file(ws_root: str | None = None) -> str:
    """Right-arm hand-eye YAML: CutTofo/config/calibration_result_right.yaml"""
    root = find_ws_root() if ws_root is None else ws_root
    candidates = [
        os.path.join(cuttofo_root(root), "config", RIGHT_HAND_EYE_CALIB_FILENAME),
        os.path.join(root, "src", "config", "calib_right", RIGHT_HAND_EYE_CALIB_FILENAME),
        os.path.join(root, "src", "config", "calibration_result.yaml"),
    ]
    try:
        share = get_package_share_directory("dexbot_bottom_layer")
        candidates.append(
            os.path.join(share, "config", "calibration_result.yaml")
        )
    except (PackageNotFoundError, LookupError):
        pass

    for path in candidates:
        if os.path.isfile(path):
            return path
    return candidates[0]


def ar5_toolbox_root(ws_root: str | None = None) -> str:
    return os.path.join(find_ws_root() if ws_root is None else ws_root, "src", AR5_TOOLBOX_REL)


def _source_package_dir(package_name: str, ws_root: str | None = None) -> str:
    return os.path.join(ar5_toolbox_root(ws_root), package_name)


def get_ar5_package_dir(package_name: str, ws_root: str | None = None) -> str:
    try:
        return get_package_share_directory(package_name)
    except (PackageNotFoundError, LookupError):
        pass

    source = _source_package_dir(package_name, ws_root)
    if os.path.isdir(source):
        return source

    raise FileNotFoundError(
        f"Package '{package_name}' not found in ament index or {source}"
    )


def ar5_dual_arm_bringup_dir(ws_root: str | None = None) -> str:
    return get_ar5_package_dir("ar5_dual_arm_bringup", ws_root)


def ar5_rviz_config_path(ws_root: str | None = None) -> str:
    return os.path.join(ar5_dual_arm_bringup_dir(ws_root), "rviz", "dual_display.rviz")


def ar5_package_dir_map(ws_root: str | None = None) -> Dict[str, str]:
    mapping: Dict[str, str] = {}
    root = find_ws_root() if ws_root is None else ws_root

    for name in _AR5_PACKAGES:
        mapping[name] = get_ar5_package_dir(name, root)

    try:
        mapping["linkerhand_o6_r_description"] = get_package_share_directory(
            "linkerhand_o6_r_description"
        )
    except (PackageNotFoundError, LookupError):
        linkerhand = os.path.join(root, "src", "linkerhand_o6_r_description")
        if os.path.isdir(linkerhand):
            mapping["linkerhand_o6_r_description"] = linkerhand

    return mapping


def expand_package_urls(xml_text: str, pkg_map: Dict[str, str] | None = None) -> str:
    mapping = pkg_map or ar5_package_dir_map()
    for package_name, package_root in mapping.items():
        xml_text = xml_text.replace(
            f"package://{package_name}/",
            f"file://{os.path.abspath(package_root)}/",
        )
    return xml_text


@contextlib.contextmanager
def _patched_package_lookup(pkg_map: Dict[str, str]):
    import ament_index_python.packages as ament_packages

    original = ament_packages.get_package_share_directory

    def _lookup(name: str) -> str:
        if name in pkg_map:
            return pkg_map[name]
        return original(name)

    ament_packages.get_package_share_directory = _lookup
    try:
        yield
    finally:
        ament_packages.get_package_share_directory = original


def process_dual_arm_xacro(xacro_path: str, ws_root: str | None = None) -> str:
    import xacro

    pkg_map = ar5_package_dir_map(ws_root)
    with _patched_package_lookup(pkg_map):
        doc = xacro.process_file(xacro_path)
        robot_xml = doc.toprettyxml(indent="  ")
    return expand_package_urls(robot_xml, pkg_map)


def resolve_urdf_rel_path(rel_path: str) -> str:
    rel = rel_path.replace("\\", "/").lstrip("/")
    if rel.startswith("dexbot_middle_layer/"):
        return os.path.join(find_ws_root(), "src", rel)
    if rel.startswith("ar5_"):
        return os.path.join(ar5_toolbox_root(), rel)
    return os.path.join(find_ws_root(), "src", rel)
