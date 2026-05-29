import xml.etree.ElementTree as ET

import numpy as np
from scipy.spatial.transform import Rotation as R


def _parse_vec(text, default):
    if text is None:
        return np.array(default, dtype=float)
    return np.array([float(x) for x in text.split()], dtype=float)


def xyz_rpy_to_T(xyz, rpy):
    T = np.eye(4)
    T[:3, 3] = xyz
    T[:3, :3] = R.from_euler("xyz", rpy).as_matrix()
    return T


def axis_angle_to_T(axis, angle):
    axis = np.asarray(axis, dtype=float)
    norm = np.linalg.norm(axis)
    if norm < 1e-12:
        raise ValueError(f"Invalid joint axis: {axis}")
    axis = axis / norm

    T = np.eye(4)
    T[:3, :3] = R.from_rotvec(axis * angle).as_matrix()
    return T


def axis_translation_to_T(axis, value):
    axis = np.asarray(axis, dtype=float)
    norm = np.linalg.norm(axis)
    if norm < 1e-12:
        raise ValueError(f"Invalid prismatic joint axis: {axis}")
    axis = axis / norm

    T = np.eye(4)
    T[:3, 3] = axis * value
    return T


class OfflineURDFKinematics:
    """
    Pure URDF-based FK.

    Does not connect to real robot.
    Does not import xCore SDK.
    Does not use KDL.
    """

    def __init__(
        self,
        urdf_path,
        active_joint_names,
        base_link=None,
        tip_link=None,
    ):
        self.urdf_path = urdf_path
        self.active_joint_names = list(active_joint_names)

        self.joints = {}
        self.child_to_joint = {}
        self.parent_to_children = {}
        self.links = set()

        self._parse_urdf()

        self.base_link = base_link or self._guess_base_link()
        self.tip_link = tip_link or self._guess_tip_link_from_last_active_joint()

        self.chain_joint_names = self._find_chain(self.base_link, self.tip_link)

        missing = [j for j in self.active_joint_names if j not in self.joints]
        if missing:
            raise ValueError(f"Active joints not found in URDF: {missing}")

        print("[OfflineURDFKinematics] base_link:", self.base_link)
        print("[OfflineURDFKinematics] tip_link:", self.tip_link)
        print("[OfflineURDFKinematics] chain:")
        for name in self.chain_joint_names:
            j = self.joints[name]
            mark = "*" if name in self.active_joint_names else " "
            print(
                f"  {mark} {name:40s} "
                f"{j['type']:12s} "
                f"{j['parent']} -> {j['child']}"
            )

    def _parse_urdf(self):
        tree = ET.parse(self.urdf_path)
        root = tree.getroot()

        for link in root.findall("link"):
            self.links.add(link.attrib["name"])

        for joint_el in root.findall("joint"):
            name = joint_el.attrib["name"]
            jtype = joint_el.attrib.get("type", "fixed")

            parent_el = joint_el.find("parent")
            child_el = joint_el.find("child")
            if parent_el is None or child_el is None:
                continue

            parent = parent_el.attrib["link"]
            child = child_el.attrib["link"]

            origin_el = joint_el.find("origin")
            if origin_el is not None:
                xyz = _parse_vec(origin_el.attrib.get("xyz"), [0, 0, 0])
                rpy = _parse_vec(origin_el.attrib.get("rpy"), [0, 0, 0])
            else:
                xyz = np.zeros(3)
                rpy = np.zeros(3)

            axis_el = joint_el.find("axis")
            if axis_el is not None:
                axis = _parse_vec(axis_el.attrib.get("xyz"), [1, 0, 0])
            else:
                axis = np.array([1.0, 0.0, 0.0])

            lower = None
            upper = None
            limit_el = joint_el.find("limit")
            if limit_el is not None:
                if "lower" in limit_el.attrib:
                    lower = float(limit_el.attrib["lower"])
                if "upper" in limit_el.attrib:
                    upper = float(limit_el.attrib["upper"])

            self.joints[name] = {
                "name": name,
                "type": jtype,
                "parent": parent,
                "child": child,
                "xyz": xyz,
                "rpy": rpy,
                "axis": axis,
                "lower": lower,
                "upper": upper,
            }

            self.child_to_joint[child] = name
            self.parent_to_children.setdefault(parent, []).append(name)

    def _guess_base_link(self):
        child_links = {j["child"] for j in self.joints.values()}
        root_links = sorted(list(self.links - child_links))

        if len(root_links) == 1:
            return root_links[0]

        for candidate in ["base_link", "base", "world"]:
            if candidate in self.links:
                return candidate

        raise ValueError(
            f"Cannot guess base link. Candidates: {root_links}. "
            f"Please pass --base-link explicitly."
        )

    def _guess_tip_link_from_last_active_joint(self):
        last_joint = self.active_joint_names[-1]
        if last_joint not in self.joints:
            raise ValueError(f"Last active joint not found: {last_joint}")

        link = self.joints[last_joint]["child"]

        # If there are fixed joints after joint_7, follow them to flange/tool leaf.
        while True:
            children = self.parent_to_children.get(link, [])
            fixed_children = [
                jn for jn in children
                if self.joints[jn]["type"] == "fixed"
            ]

            if len(fixed_children) == 1:
                link = self.joints[fixed_children[0]]["child"]
            else:
                break

        return link

    def _find_chain(self, base_link, tip_link):
        chain_reversed = []
        current = tip_link

        while current != base_link:
            if current not in self.child_to_joint:
                raise ValueError(
                    f"Cannot find chain from {base_link} to {tip_link}. "
                    f"Stopped at link: {current}"
                )

            joint_name = self.child_to_joint[current]
            joint = self.joints[joint_name]
            chain_reversed.append(joint_name)
            current = joint["parent"]

        return list(reversed(chain_reversed))

    def print_all_joints(self):
        print("All URDF joints:")
        for name, j in self.joints.items():
            print(
                f"{name:45s} {j['type']:12s} "
                f"{j['parent']} -> {j['child']} "
                f"axis={j['axis']} "
                f"limit=({j['lower']}, {j['upper']})"
            )

    def joint_bounds(self):
        lower = []
        upper = []

        for name in self.active_joint_names:
            j = self.joints[name]
            jtype = j["type"]

            if jtype == "continuous":
                lower.append(-np.pi)
                upper.append(np.pi)
            elif jtype in ("revolute", "prismatic"):
                lo = j["lower"] if j["lower"] is not None else -np.pi
                hi = j["upper"] if j["upper"] is not None else np.pi
                lower.append(lo)
                upper.append(hi)
            else:
                lower.append(0.0)
                upper.append(0.0)

        return np.array(lower, dtype=float), np.array(upper, dtype=float)

    def fk_matrix(self, q):
        q = np.asarray(q, dtype=float)

        if len(q) != len(self.active_joint_names):
            raise ValueError(
                f"Expected {len(self.active_joint_names)} joints, got {len(q)}"
            )

        q_map = {
            name: value
            for name, value in zip(self.active_joint_names, q)
        }

        T = np.eye(4)

        for joint_name in self.chain_joint_names:
            j = self.joints[joint_name]

            # URDF convention: parent link -> joint frame is origin xyz/rpy,
            # then motion occurs in the joint frame around/along joint axis.
            T = T @ xyz_rpy_to_T(j["xyz"], j["rpy"])

            jtype = j["type"]
            if jtype in ("revolute", "continuous"):
                value = q_map.get(joint_name, 0.0)
                T = T @ axis_angle_to_T(j["axis"], value)
            elif jtype == "prismatic":
                value = q_map.get(joint_name, 0.0)
                T = T @ axis_translation_to_T(j["axis"], value)
            elif jtype == "fixed":
                pass
            else:
                raise ValueError(f"Unsupported joint type: {jtype}")

        return T

    def fk_pose_rotvec(self, q):
        T = self.fk_matrix(q)
        pos = T[:3, 3]
        rotvec = R.from_matrix(T[:3, :3]).as_rotvec()
        return np.concatenate([pos, rotvec])

    def fk_pose_euler_xyz(self, q):
        T = self.fk_matrix(q)
        pos = T[:3, 3]
        euler = R.from_matrix(T[:3, :3]).as_euler("xyz")
        return np.concatenate([pos, euler])
