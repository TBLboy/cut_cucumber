#!/usr/bin/env python3
"""task_visualizer_node — generic RViz MarkerArray publisher for CutTofo tasks.

Subscribes to a configurable ObjectStateArray topic and renders markers
appropriate for the detected data format (tofu, cucumber, or future tasks).

Usage:
  ros2 launch cuttofo_task_visualizer task_visualizer.launch.py state_topic:=/cuttofu/perception/tofu_state
"""

import numpy as np
import rclpy
from rclpy.node import Node
from builtin_interfaces.msg import Duration
from geometry_msgs.msg import Point, Vector3
from std_msgs.msg import ColorRGBA, Header
from visualization_msgs.msg import Marker, MarkerArray
from dexbot_interfaces_mid.msg import ObjectStateArray


def _point(x, y, z):
    p = Point()
    p.x = float(x)
    p.y = float(y)
    p.z = float(z)
    return p


def _color(r, g, b, a=1.0):
    c = ColorRGBA()
    c.r = r
    c.g = g
    c.b = b
    c.a = a
    return c


def _scale(x, y, z):
    s = Vector3()
    s.x = float(x)
    s.y = float(y)
    s.z = float(z)
    return s


# ── shared color constants ────────────────────────────────────

_CORNER_COLORS = [
    _color(1.0, 0.2, 0.2),
    _color(0.2, 1.0, 0.2),
    _color(0.2, 0.2, 1.0),
    _color(1.0, 1.0, 0.2),
]
_CORNER_LABELS = ["A", "B", "C", "D"]
_EDGE_COLOR = _color(0.0, 1.0, 1.0)
_TCP_COLOR = _color(1.0, 0.0, 1.0)
_BOX_COLOR = _color(1.0, 1.0, 1.0, 0.5)
_SURFACE_COLOR = _color(0.8, 0.6, 0.2, 0.3)


class TaskVisualizerNode(Node):
    def __init__(self):
        super().__init__("task_visualizer_node")

        self.declare_parameter("state_topic", "/cuttofu/perception/tofu_state")
        self.declare_parameter("marker_topic", "/cuttofu/perception/task_visualization")
        self.declare_parameter("frame_id", "world")
        self.declare_parameter("corner_sphere_radius", 0.014)
        self.declare_parameter("tcp_sphere_radius", 0.020)
        self.declare_parameter("lifetime_s", 1.0)
        self.declare_parameter("clear_on_empty", True)
        self.declare_parameter("plane_angle_deg", 135.0)
        self.declare_parameter("edge_align", True)
        self.declare_parameter("knife_length", 0.12)

        state_topic = self.get_parameter("state_topic").value
        marker_topic = self.get_parameter("marker_topic").value
        self._frame_id = self.get_parameter("frame_id").value
        self._corner_r = float(self.get_parameter("corner_sphere_radius").value)
        self._tcp_r = float(self.get_parameter("tcp_sphere_radius").value)
        self._lifetime_s = float(self.get_parameter("lifetime_s").value)
        self._clear_on_empty = bool(self.get_parameter("clear_on_empty").value)

        self._pub = self.create_publisher(MarkerArray, marker_topic, 10)
        self._sub = self.create_subscription(ObjectStateArray, state_topic, self._on_state, 10)
        self.get_logger().info(f"task_visualizer: {state_topic} -> {marker_topic}")

    # ── helpers ────────────────────────────────────────────────

    def _delete_all(self) -> MarkerArray:
        clear = MarkerArray()
        m = Marker()
        m.action = Marker.DELETEALL
        clear.markers.append(m)
        return clear

    # ── tofu rendering (aligned with cuttofo_xcore tofu_visualizer_node) ──

    def _render_tofu(self, msg: ObjectStateArray, obj):
        """Tofu markers aligned with cuttofo_xcore tofu_visualizer_node.

        Reads rich geometric_features from tofu_perception_node state message:
          [0:3]   OBB pos        — raw single-frame center
          [3:7]   OBB quat xyzw  — raw single-frame orientation
          [7:10]  OBB extents     — raw size
          [10:22] top_corners     — A/B/C/D (4×3, multi-frame averaged)
          [22:25] tcp_target      — knife TCP on right edge
          [25:28] edge_dir        — knife spine direction
          [28]    top_y
          [29]    health_state
          [30]    stable_frames
          [31]    last_update_age
        """
        gf = obj.geometric_features
        stamp = msg.header.stamp
        frame = msg.header.frame_id if msg.header.frame_id else self._frame_id
        markers = MarkerArray()
        mid = 0

        # ── xcore health semantics ────────────────────────────────
        health = int(gf[29]) if len(gf) >= 30 else 0
        if health == 2:
            self._pub.publish(self._delete_all())
            return
        is_stale = health == 1
        dim_alpha = 0.18 if is_stale else 1.0

        def dim(color):
            return _color(color.r, color.g, color.b, color.a * dim_alpha)

        # ── corner data extraction ────────────────────────────────
        has_corners = len(gf) >= 22
        has_tcp = len(gf) >= 25

        if has_corners:
            top_corners = np.array(gf[10:22], dtype=float).reshape(4, 3)
        else:
            # fallback: OBB reconstruction
            pos = np.array(gf[0:3], dtype=float)
            quat = np.array(gf[3:7], dtype=float)
            extents = np.array(gf[7:10], dtype=float)
            half = extents / 2.0
            from scipy.spatial.transform import Rotation
            R = Rotation.from_quat(quat).as_matrix()
            signs = np.array([
                [-1, -1, -1], [+1, -1, -1], [+1, +1, -1], [-1, +1, -1],
                [-1, -1, +1], [+1, -1, +1], [+1, +1, +1], [-1, +1, +1],
            ], dtype=float)
            corners_8 = (signs * half) @ R.T + pos
            idx = np.argsort(corners_8[:, 1])[-4:]
            top_corners = corners_8[idx]

        # TCP: use pre-computed value from perception node if available
        if has_tcp:
            tcp = np.array(gf[22:25], dtype=float)
        else:
            self.get_logger().warn("Tofu object missing precomputed tcp_target; skipping TCP marker")
            tcp = None

        # Edge direction: prefer rich gf[25:28], fallback to principal_axis.
        if len(gf) >= 28:
            edge_dir = np.array(gf[25:28], dtype=float)
        else:
            edge_dir = np.array([
                obj.principal_axis.x,
                obj.principal_axis.y,
                obj.principal_axis.z,
            ], dtype=float)
        edge_norm = float(np.linalg.norm(edge_dir))
        has_edge = edge_norm > 1e-9
        if has_edge:
            edge_dir = edge_dir / edge_norm

        # ── top surface fill (disabled to match xcore marker style) ─────────
        cx = float(np.mean(top_corners[:, 0]))
        cz = float(np.mean(top_corners[:, 2]))
        angles = np.arctan2(top_corners[:, 2] - cz, top_corners[:, 0] - cx)
        surf_idx = np.argsort(angles)

        # ── top outline (LINE_STRIP, gold, matches xcore tofu_surface) ──
        m_outline = Marker()
        m_outline.header = Header(stamp=stamp, frame_id=frame)
        m_outline.ns = "tofu_surface"; m_outline.id = mid; mid += 1
        m_outline.type = Marker.LINE_STRIP; m_outline.action = Marker.ADD
        m_outline.pose.orientation.w = 1.0
        m_outline.scale = _scale(0.004, 0.0, 0.0)
        m_outline.color = dim(_color(0.8, 0.6, 0.2, 0.85))  # gold
        m_outline.lifetime = Duration(sec=int(self._lifetime_s), nanosec=0)
        for i in surf_idx:
            m_outline.points.append(_point(*top_corners[i]))
        m_outline.points.append(_point(*top_corners[surf_idx[0]]))  # close loop
        markers.markers.append(m_outline)

        # ── corner spheres + labels (matches xcore sizes & colors) ──
        for i in range(4):
            c = top_corners[i]
            ms = Marker()
            ms.header = Header(stamp=stamp, frame_id=frame)
            ms.ns = "tofu_corners"; ms.id = mid; mid += 1
            ms.type = Marker.SPHERE; ms.action = Marker.ADD
            ms.pose.position = _point(*c)
            ms.scale = _scale(0.012, 0.012, 0.012)  # matches xcore
            ms.color = dim(_CORNER_COLORS[i])
            ms.lifetime = Duration(sec=int(self._lifetime_s), nanosec=0)
            markers.markers.append(ms)

            ml = Marker()
            ml.header = Header(stamp=stamp, frame_id=frame)
            ml.ns = "tofu_labels"; ml.id = mid; mid += 1
            ml.type = Marker.TEXT_VIEW_FACING; ml.action = Marker.ADD
            ml.pose.position = _point(c[0], c[1] + 0.015, c[2])  # matches xcore
            ml.scale = _scale(0.0, 0.0, 0.015)
            ml.color = dim(_CORNER_COLORS[i])
            ml.text = _CORNER_LABELS[i]
            ml.lifetime = Duration(sec=int(self._lifetime_s), nanosec=0)
            markers.markers.append(ml)

        # ── TCP target point (magenta sphere, matches xcore) ───────
        if tcp is not None:
            m_tcp = Marker()
            m_tcp.header = Header(stamp=stamp, frame_id=frame)
            m_tcp.ns = "tcp_target"; m_tcp.id = mid; mid += 1
            m_tcp.type = Marker.SPHERE; m_tcp.action = Marker.ADD
            m_tcp.pose.position = _point(*tcp)
            m_tcp.scale = _scale(0.018, 0.018, 0.018)  # matches xcore
            m_tcp.color = dim(_TCP_COLOR)
            m_tcp.lifetime = Duration(sec=int(self._lifetime_s), nanosec=0)
            markers.markers.append(m_tcp)

            m_tcpl = Marker()
            m_tcpl.header = Header(stamp=stamp, frame_id=frame)
            m_tcpl.ns = "tcp_label"; m_tcpl.id = mid; mid += 1
            m_tcpl.type = Marker.TEXT_VIEW_FACING; m_tcpl.action = Marker.ADD
            m_tcpl.pose.position = _point(tcp[0], tcp[1] + 0.02, tcp[2])
            m_tcpl.scale = _scale(0.0, 0.0, 0.015)
            m_tcpl.color = dim(_TCP_COLOR)
            m_tcpl.text = "TCP" if not is_stale else "TCP (stale)"
            m_tcpl.lifetime = Duration(sec=int(self._lifetime_s), nanosec=0)
            markers.markers.append(m_tcpl)

        # ── edge direction / knife spine (arrow from TCP, aligned with xcore) ──
        if has_edge and tcp is not None:
            knife_length = float(self.get_parameter("knife_length").value
                                 if self.has_parameter("knife_length") else 0.12)
            edge_end = tcp + edge_dir * knife_length
            m_edge = Marker()
            m_edge.header = Header(stamp=stamp, frame_id=frame)
            m_edge.ns = "knife_spine"; m_edge.id = mid; mid += 1
            m_edge.type = Marker.ARROW; m_edge.action = Marker.ADD
            m_edge.points = [_point(*tcp), _point(*edge_end)]
            m_edge.scale = _scale(0.006, 0.012, 0.0)  # matches xcore
            m_edge.color = dim(_color(0.0, 1.0, 1.0))  # cyan, matches xcore
            m_edge.lifetime = Duration(sec=int(self._lifetime_s), nanosec=0)
            markers.markers.append(m_edge)

            m_el = Marker()
            m_el.header = Header(stamp=stamp, frame_id=frame)
            m_el.ns = "knife_spine_label"; m_el.id = mid; mid += 1
            m_el.type = Marker.TEXT_VIEW_FACING; m_el.action = Marker.ADD
            m_el.pose.position = _point(*edge_end)
            m_el.scale = _scale(0.0, 0.0, 0.012)
            m_el.color = dim(_color(0.0, 1.0, 1.0))
            m_el.text = "knife spine" if not is_stale else "knife spine (stale)"
            m_el.lifetime = Duration(sec=int(self._lifetime_s), nanosec=0)
            markers.markers.append(m_el)

            # ── knife normal arrow (from TCP, matches xcore) ────────
            plane_angle = float(self.get_parameter("plane_angle_deg").value
                                if self.has_parameter("plane_angle_deg") else 135.0)
            edge_align = bool(self.get_parameter("edge_align").value
                              if self.has_parameter("edge_align") else True)
            from cuttofo_skill_common.geometry.tofu_geometry import (
                build_rotation_with_edge_dir,
                build_target_rotation_from_constraints,
            )
            if edge_align:
                R_knife = build_rotation_with_edge_dir(plane_angle, edge_dir)
            else:
                R_knife = build_target_rotation_from_constraints(plane_angle)
            knife_normal = R_knife[:, 2]  # tcp_Z = knife face normal
            normal_length = 0.06
            normal_end = tcp + knife_normal * normal_length

            m_normal = Marker()
            m_normal.header = Header(stamp=stamp, frame_id=frame)
            m_normal.ns = "knife_normal"; m_normal.id = mid; mid += 1
            m_normal.type = Marker.ARROW; m_normal.action = Marker.ADD
            m_normal.points = [_point(*tcp), _point(*normal_end)]
            m_normal.scale = _scale(0.004, 0.008, 0.0)  # matches xcore
            m_normal.color = dim(_color(1.0, 0.5, 0.0, 0.5))  # orange semi-transparent
            m_normal.lifetime = Duration(sec=int(self._lifetime_s), nanosec=0)
            markers.markers.append(m_normal)

            m_nl = Marker()
            m_nl.header = Header(stamp=stamp, frame_id=frame)
            m_nl.ns = "knife_normal_label"; m_nl.id = mid; mid += 1
            m_nl.type = Marker.TEXT_VIEW_FACING; m_nl.action = Marker.ADD
            m_nl.pose.position = _point(normal_end[0], normal_end[1] + 0.015, normal_end[2])
            m_nl.scale = _scale(0.0, 0.0, 0.010)
            m_nl.color = dim(_color(1.0, 0.5, 0.0, 0.5))
            stale_suffix = " (stale)" if is_stale else ""
            m_nl.text = f"knife normal ({plane_angle:.0f} deg){stale_suffix}"
            m_nl.lifetime = Duration(sec=int(self._lifetime_s), nanosec=0)
            markers.markers.append(m_nl)

        self._pub.publish(markers)

    # ── future: cucumber rendering ──────────────────────────────

    def _render_cucumber(self, msg: ObjectStateArray, obj):
        """Cucumber markers from objects_with_pose topic.

        gf layout (cucumber control format, len == 20):
          [0:3]   right_TCP (knife)
          [3:5]   zeros (reserved)
          [5:8]   extents (raw pose_estimator output)
          [8:20]  corners_flat (4x3, averaged top-face corners A/B/C/D)

        obj.pose.position     → left_TCP (hold hand)
        obj.principal_axis    → cucumber long axis direction
        """
        gf = obj.geometric_features
        stamp = msg.header.stamp
        frame = msg.header.frame_id if msg.header.frame_id else self._frame_id
        markers = MarkerArray()
        mid = 0

        # ── corners ─────────────────────────────────────────────────
        has_corners = len(gf) >= 20
        if has_corners:
            corners = np.array(gf[8:20], dtype=float).reshape(4, 3)

            # Re-sort by angle around centroid for correct polygon rendering
            cx = float(np.mean(corners[:, 0]))
            cz = float(np.mean(corners[:, 2]))
            angles = np.arctan2(corners[:, 2] - cz, corners[:, 0] - cx)
            surf_idx = np.argsort(angles)

            # Top face semi-transparent fill (TRIANGLE_LIST)
            m_poly = Marker()
            m_poly.header = Header(stamp=stamp, frame_id=frame)
            m_poly.ns = "cucumber_poly"; m_poly.id = mid; mid += 1
            m_poly.type = Marker.TRIANGLE_LIST; m_poly.action = Marker.ADD
            m_poly.pose.orientation.w = 1.0
            m_poly.scale = _scale(1.0, 1.0, 1.0)
            m_poly.color = _color(0.2, 1.0, 0.2, 0.35)
            m_poly.lifetime = Duration(sec=int(self._lifetime_s), nanosec=0)
            s = surf_idx
            for tri in [(s[0], s[1], s[2]), (s[0], s[2], s[3])]:
                for i in tri:
                    m_poly.points.append(_point(*corners[i]))
            markers.markers.append(m_poly)

            # Top outline (LINE_STRIP)
            m_outline = Marker()
            m_outline.header = Header(stamp=stamp, frame_id=frame)
            m_outline.ns = "cucumber_outline"; m_outline.id = mid; mid += 1
            m_outline.type = Marker.LINE_STRIP; m_outline.action = Marker.ADD
            m_outline.pose.orientation.w = 1.0
            m_outline.scale = _scale(0.004, 0.0, 0.0)
            m_outline.color = _color(0.2, 1.0, 0.2)
            m_outline.lifetime = Duration(sec=int(self._lifetime_s), nanosec=0)
            for i in surf_idx:
                m_outline.points.append(_point(*corners[i]))
            m_outline.points.append(_point(*corners[surf_idx[0]]))
            markers.markers.append(m_outline)

            # Corner spheres + labels
            for i in range(4):
                c = corners[i]
                ms = Marker()
                ms.header = Header(stamp=stamp, frame_id=frame)
                ms.ns = "cucumber_corners"; ms.id = mid; mid += 1
                ms.type = Marker.SPHERE; ms.action = Marker.ADD
                ms.pose.position = _point(*c)
                ms.scale = _scale(self._corner_r, self._corner_r, self._corner_r)
                ms.color = _CORNER_COLORS[i]
                ms.lifetime = Duration(sec=int(self._lifetime_s), nanosec=0)
                markers.markers.append(ms)

                ml = Marker()
                ml.header = Header(stamp=stamp, frame_id=frame)
                ml.ns = "cucumber_labels"; ml.id = mid; mid += 1
                ml.type = Marker.TEXT_VIEW_FACING; ml.action = Marker.ADD
                ml.pose.position = _point(c[0], c[1] + 0.012, c[2])
                ml.scale = _scale(0.0, 0.0, 0.012)
                ml.color = _CORNER_COLORS[i]
                ml.text = _CORNER_LABELS[i]
                ml.lifetime = Duration(sec=int(self._lifetime_s), nanosec=0)
                markers.markers.append(ml)

        # ── Left TCP (hold hand) ─────────────────────────────────────
        l_tcp = np.array([
            obj.pose.position.x,
            obj.pose.position.y,
            obj.pose.position.z,
        ], dtype=float)

        m_tcp_l = Marker()
        m_tcp_l.header = Header(stamp=stamp, frame_id=frame)
        m_tcp_l.ns = "cucumber_tcp"; m_tcp_l.id = mid; mid += 1
        m_tcp_l.type = Marker.SPHERE; m_tcp_l.action = Marker.ADD
        m_tcp_l.pose.position = _point(*l_tcp)
        m_tcp_l.scale = _scale(self._tcp_r, self._tcp_r, self._tcp_r)
        m_tcp_l.color = _color(0.0, 1.0, 0.0)
        m_tcp_l.lifetime = Duration(sec=int(self._lifetime_s), nanosec=0)
        markers.markers.append(m_tcp_l)

        m_tcp_l_l = Marker()
        m_tcp_l_l.header = Header(stamp=stamp, frame_id=frame)
        m_tcp_l_l.ns = "cucumber_tcp_label"; m_tcp_l_l.id = mid; mid += 1
        m_tcp_l_l.type = Marker.TEXT_VIEW_FACING; m_tcp_l_l.action = Marker.ADD
        m_tcp_l_l.pose.position = _point(l_tcp[0], l_tcp[1] + 0.022, l_tcp[2])
        m_tcp_l_l.scale = _scale(0.0, 0.0, 0.014)
        m_tcp_l_l.color = _color(0.0, 1.0, 0.0)
        m_tcp_l_l.text = "TCP-L"
        m_tcp_l_l.lifetime = Duration(sec=int(self._lifetime_s), nanosec=0)
        markers.markers.append(m_tcp_l_l)

        # ── Right TCP (knife) ────────────────────────────────────────
        r_tcp = np.array(gf[0:3], dtype=float)
        m_tcp_r = Marker()
        m_tcp_r.header = Header(stamp=stamp, frame_id=frame)
        m_tcp_r.ns = "cucumber_tcp"; m_tcp_r.id = mid; mid += 1
        m_tcp_r.type = Marker.SPHERE; m_tcp_r.action = Marker.ADD
        m_tcp_r.pose.position = _point(*r_tcp)
        m_tcp_r.scale = _scale(self._tcp_r, self._tcp_r, self._tcp_r)
        m_tcp_r.color = _color(1.0, 0.0, 0.0)
        m_tcp_r.lifetime = Duration(sec=int(self._lifetime_s), nanosec=0)
        markers.markers.append(m_tcp_r)

        m_tcp_r_l = Marker()
        m_tcp_r_l.header = Header(stamp=stamp, frame_id=frame)
        m_tcp_r_l.ns = "cucumber_tcp_label"; m_tcp_r_l.id = mid; mid += 1
        m_tcp_r_l.type = Marker.TEXT_VIEW_FACING; m_tcp_r_l.action = Marker.ADD
        m_tcp_r_l.pose.position = _point(r_tcp[0], r_tcp[1] + 0.022, r_tcp[2])
        m_tcp_r_l.scale = _scale(0.0, 0.0, 0.014)
        m_tcp_r_l.color = _color(1.0, 0.0, 0.0)
        m_tcp_r_l.text = "TCP-R"
        m_tcp_r_l.lifetime = Duration(sec=int(self._lifetime_s), nanosec=0)
        markers.markers.append(m_tcp_r_l)

        # ── Principal axis arrow ─────────────────────────────────────
        if has_corners:
            centroid = np.mean(corners, axis=0)
            axis_dir = np.array([
                obj.principal_axis.x,
                obj.principal_axis.y,
                obj.principal_axis.z,
            ], dtype=float)
            norm = float(np.linalg.norm(axis_dir))
            if norm > 1e-9:
                axis_dir /= norm
                # Arrow from centroid along axis_dir (scale 0.15)
                arrow_end = centroid + axis_dir * 0.15
                m_axis = Marker()
                m_axis.header = Header(stamp=stamp, frame_id=frame)
                m_axis.ns = "cucumber_axis"; m_axis.id = mid; mid += 1
                m_axis.type = Marker.ARROW; m_axis.action = Marker.ADD
                m_axis.points = [_point(*centroid), _point(*arrow_end)]
                m_axis.scale = _scale(0.005, 0.012, 0.0)
                m_axis.color = _color(1.0, 1.0, 0.0)
                m_axis.lifetime = Duration(sec=int(self._lifetime_s), nanosec=0)
                markers.markers.append(m_axis)

        self._pub.publish(markers)

    # ── task routing ───────────────────────────────────────────

    @staticmethod
    def _is_cucumber(obj, gf) -> bool:
        if obj.class_id == "cucumber":
            return True
        return len(gf) == 20 and not obj.class_id

    @staticmethod
    def _is_tofu_lost(obj, gf) -> bool:
        if TaskVisualizerNode._is_cucumber(obj, gf):
            return False
        if len(gf) >= 30 and int(gf[29]) == 2:
            return True
        # tofu_perception LOST: class_id=ridged_tofu_block / ridged_tofu / tofu with empty gf
        return len(gf) == 0 and bool(obj.class_id)

    @staticmethod
    def _is_tofu(obj, gf) -> bool:
        if TaskVisualizerNode._is_cucumber(obj, gf):
            return False
        if obj.class_id in ("tofu", "ridged_tofu", "ridged_tofu_block"):
            return True
        # Rich tofu layout (32 elements from tofu_perception_node)
        return len(gf) >= 22

    # ── callback ───────────────────────────────────────────────

    def _on_state(self, msg: ObjectStateArray):
        if not msg.objects:
            if self._clear_on_empty:
                self._pub.publish(self._delete_all())
            return

        obj = msg.objects[0]
        gf = obj.geometric_features

        if self._is_tofu_lost(obj, gf):
            self._pub.publish(self._delete_all())
            return

        if self._is_cucumber(obj, gf):
            self._render_cucumber(msg, obj)
        elif self._is_tofu(obj, gf):
            self._render_tofu(msg, obj)
        else:
            if self._clear_on_empty:
                self._pub.publish(self._delete_all())


def main():
    rclpy.init(signal_handler_options=rclpy.SignalHandlerOptions.NO)
    node = TaskVisualizerNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
