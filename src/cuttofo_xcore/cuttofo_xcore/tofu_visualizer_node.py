"""RViz visualization node for tofu cutting Phase 2.

Subscribes to /tofu_state and publishes visualization_msgs/MarkerArray
showing:
  - Top 4 corners (A, B, C, D) as colored spheres with labels
  - TCP target point as a larger sphere
  - Edge direction / knife spine as an arrow
  - Tofu top surface as a semi-transparent polygon
  - Knife plane orientation as a flat disc at TCP target

Usage:
    ros2 run cuttofo_xcore tofu_visualizer_node
"""

from __future__ import annotations

import numpy as np
import rclpy
from rclpy.node import Node
from builtin_interfaces.msg import Duration
from cuttofo_lbot_interfaces.msg import TofuState
from geometry_msgs.msg import Point, Vector3
from std_msgs.msg import ColorRGBA, Header
from visualization_msgs.msg import Marker, MarkerArray

from cuttofo_xcore.tofu_geometry import (
    build_rotation_with_edge_dir,
    build_target_rotation_from_constraints,
)


def _point(x: float, y: float, z: float) -> Point:
    p = Point()
    p.x, p.y, p.z = float(x), float(y), float(z)
    return p


def _color(r: float, g: float, b: float, a: float = 1.0) -> ColorRGBA:
    c = ColorRGBA()
    c.r, c.g, c.b, c.a = float(r), float(g), float(b), float(a)
    return c


def _scale(x: float, y: float, z: float) -> Vector3:
    s = Vector3()
    s.x, s.y, s.z = float(x), float(y), float(z)
    return s


# Corner colors: A=red, B=green, C=blue, D=yellow
_CORNER_COLORS = [
    _color(1.0, 0.2, 0.2),  # A - red
    _color(0.2, 1.0, 0.2),  # B - green
    _color(0.2, 0.2, 1.0),  # C - blue
    _color(1.0, 1.0, 0.2),  # D - yellow
]
_CORNER_LABELS = ['A', 'B', 'C', 'D']
_TCP_COLOR = _color(1.0, 0.0, 1.0)       # magenta
_EDGE_COLOR = _color(0.0, 1.0, 1.0)      # cyan
_SURFACE_COLOR = _color(0.8, 0.6, 0.2, 0.3)  # semi-transparent gold
_KNIFE_COLOR = _color(1.0, 0.5, 0.0, 0.5)    # semi-transparent orange


def _dim_color(color: ColorRGBA, alpha: float) -> ColorRGBA:
    return _color(color.r, color.g, color.b, alpha)


class TofuVisualizerNode(Node):
    """Visualize tofu state in RViz."""

    def __init__(self) -> None:
        super().__init__('tofu_visualizer_node')

        self.declare_parameter('tofu_state_topic', '/tofu_state')
        self.declare_parameter('marker_topic', '/tofu_visualization')
        self.declare_parameter('frame_id', 'world')
        self.declare_parameter('plane_angle_deg', 40.0)
        self.declare_parameter('edge_align', False)
        self.declare_parameter('knife_length', 0.12)

        tofu_topic = self.get_parameter('tofu_state_topic').value
        marker_topic = self.get_parameter('marker_topic').value
        self._frame_id_fallback = self.get_parameter('frame_id').value
        self._plane_angle = self.get_parameter('plane_angle_deg').value
        self._edge_align = bool(self.get_parameter('edge_align').value)
        self._knife_length = self.get_parameter('knife_length').value
        self._lost_clear_timeout = 2.5
        self._last_seen_stamp = None
        self._last_markers: MarkerArray | None = None

        self._pub = self.create_publisher(MarkerArray, marker_topic, 10)
        self.create_subscription(TofuState, tofu_topic, self._on_tofu_state, 10)

        self.get_logger().info(
            f'TofuVisualizerNode started: {tofu_topic} -> {marker_topic} (frame={self._frame_id_fallback})'
        )

    def _on_tofu_state(self, msg: TofuState) -> None:
        self._last_seen_stamp = msg.header.stamp

        if msg.health_state == TofuState.HEALTH_LOST:
            clear = MarkerArray()
            m = Marker()
            m.action = Marker.DELETEALL
            clear.markers.append(m)
            self._pub.publish(clear)
            self._last_markers = None
            return

        markers = MarkerArray()
        stamp = msg.header.stamp
        marker_id = 0
        is_stale = msg.health_state == TofuState.HEALTH_STALE
        dim_alpha = 0.18 if is_stale else 1.0

        # --- Top corners (A, B, C, D) as spheres ---
        corners = msg.top_corners
        for i, corner in enumerate(corners[:4]):
            # Sphere
            m = Marker()
            m.header = Header(stamp=stamp, frame_id=msg.header.frame_id)
            m.ns = 'tofu_corners'
            m.id = marker_id
            m.type = Marker.SPHERE
            m.action = Marker.ADD
            m.pose.position = corner
            m.pose.orientation.w = 1.0
            m.scale = _scale(0.012, 0.012, 0.012)
            base_color = _CORNER_COLORS[i] if i < len(_CORNER_COLORS) else _color(1, 1, 1)
            m.color = _dim_color(base_color, dim_alpha)
            m.lifetime = Duration(sec=0, nanosec=500_000_000)
            markers.markers.append(m)
            marker_id += 1

            # Label
            m_text = Marker()
            m_text.header = Header(stamp=stamp, frame_id=msg.header.frame_id)
            m_text.ns = 'tofu_labels'
            m_text.id = marker_id
            m_text.type = Marker.TEXT_VIEW_FACING
            m_text.action = Marker.ADD
            m_text.pose.position = _point(
                corner.x, corner.y + 0.015, corner.z
            )
            m_text.pose.orientation.w = 1.0
            m_text.scale = _scale(0.0, 0.0, 0.015)
            base_color = _CORNER_COLORS[i] if i < len(_CORNER_COLORS) else _color(1, 1, 1)
            m_text.color = _dim_color(base_color, dim_alpha)
            m_text.text = _CORNER_LABELS[i] if i < len(_CORNER_LABELS) else f'P{i}'
            m_text.lifetime = Duration(sec=0, nanosec=500_000_000)
            markers.markers.append(m_text)
            marker_id += 1

        # --- TCP target point (larger sphere, magenta) ---
        m_tcp = Marker()
        m_tcp.header = Header(stamp=stamp, frame_id=msg.header.frame_id)
        m_tcp.ns = 'tcp_target'
        m_tcp.id = marker_id
        m_tcp.type = Marker.SPHERE
        m_tcp.action = Marker.ADD
        m_tcp.pose.position = msg.tcp_target
        m_tcp.pose.orientation.w = 1.0
        m_tcp.scale = _scale(0.018, 0.018, 0.018)
        m_tcp.color = _dim_color(_TCP_COLOR, dim_alpha)
        m_tcp.lifetime = Duration(sec=0, nanosec=500_000_000)
        markers.markers.append(m_tcp)
        marker_id += 1

        # TCP label
        m_tcp_label = Marker()
        m_tcp_label.header = Header(stamp=stamp, frame_id=msg.header.frame_id)
        m_tcp_label.ns = 'tcp_label'
        m_tcp_label.id = marker_id
        m_tcp_label.type = Marker.TEXT_VIEW_FACING
        m_tcp_label.action = Marker.ADD
        m_tcp_label.pose.position = _point(
            msg.tcp_target.x, msg.tcp_target.y + 0.02, msg.tcp_target.z
        )
        m_tcp_label.pose.orientation.w = 1.0
        m_tcp_label.scale = _scale(0.0, 0.0, 0.015)
        m_tcp_label.color = _dim_color(_TCP_COLOR, dim_alpha)
        m_tcp_label.text = 'TCP' if not is_stale else 'TCP (stale)'
        m_tcp_label.lifetime = Duration(sec=0, nanosec=500_000_000)
        markers.markers.append(m_tcp_label)
        marker_id += 1

        # --- Edge direction / knife spine (arrow from TCP) ---
        edge = msg.edge_dir
        edge_len = np.sqrt(edge.x**2 + edge.y**2 + edge.z**2)
        if edge_len > 1e-6:
            arrow_length = self._knife_length
            m_edge = Marker()
            m_edge.header = Header(stamp=stamp, frame_id=msg.header.frame_id)
            m_edge.ns = 'knife_spine'
            m_edge.id = marker_id
            m_edge.type = Marker.ARROW
            m_edge.action = Marker.ADD
            # Arrow from TCP target along edge_dir
            start = msg.tcp_target
            end = _point(
                start.x + edge.x * arrow_length,
                start.y + edge.y * arrow_length,
                start.z + edge.z * arrow_length,
            )
            m_edge.points = [start, end]
            m_edge.scale = _scale(0.006, 0.012, 0.0)  # shaft diameter, head diameter
            m_edge.color = _dim_color(_EDGE_COLOR, dim_alpha)
            m_edge.lifetime = Duration(sec=0, nanosec=500_000_000)
            markers.markers.append(m_edge)
            marker_id += 1

            # Edge label
            m_edge_label = Marker()
            m_edge_label.header = Header(stamp=stamp, frame_id=msg.header.frame_id)
            m_edge_label.ns = 'knife_spine_label'
            m_edge_label.id = marker_id
            m_edge_label.type = Marker.TEXT_VIEW_FACING
            m_edge_label.action = Marker.ADD
            m_edge_label.pose.position = end
            m_edge_label.pose.orientation.w = 1.0
            m_edge_label.scale = _scale(0.0, 0.0, 0.012)
            m_edge_label.color = _dim_color(_EDGE_COLOR, dim_alpha)
            m_edge_label.text = 'knife spine' if not is_stale else 'knife spine (stale)'
            m_edge_label.lifetime = Duration(sec=0, nanosec=500_000_000)
            markers.markers.append(m_edge_label)
            marker_id += 1

        # --- Tofu top surface (LINE_STRIP connecting 4 corners) ---
        if len(corners) >= 4:
            m_surface = Marker()
            m_surface.header = Header(stamp=stamp, frame_id=msg.header.frame_id)
            m_surface.ns = 'tofu_surface'
            m_surface.id = marker_id
            m_surface.type = Marker.LINE_STRIP
            m_surface.action = Marker.ADD
            m_surface.pose.orientation.w = 1.0
            # Sort corners to form a proper polygon (convex hull in XZ plane)
            pts = [(c.x, c.y, c.z) for c in corners[:4]]
            # Simple convex ordering: sort by angle from centroid
            cx = sum(p[0] for p in pts) / 4.0
            cz = sum(p[2] for p in pts) / 4.0
            angles = [np.arctan2(p[2] - cz, p[0] - cx) for p in pts]
            order = np.argsort(angles)
            for idx in order:
                m_surface.points.append(_point(*pts[idx]))
            m_surface.points.append(_point(*pts[order[0]]))  # close the loop
            m_surface.scale = _scale(0.004, 0.0, 0.0)  # line width
            m_surface.color = _dim_color(_SURFACE_COLOR, dim_alpha)
            m_surface.lifetime = Duration(sec=0, nanosec=500_000_000)
            markers.markers.append(m_surface)
            marker_id += 1

        # --- Knife plane indicator (line showing knife tilt at TCP) ---
        # Show the knife face normal direction as a short arrow from TCP
        edge_vec = np.array([msg.edge_dir.x, msg.edge_dir.y, msg.edge_dir.z], dtype=float)
        if self._edge_align and np.linalg.norm(edge_vec) > 1e-6:
            R = build_rotation_with_edge_dir(self._plane_angle, edge_vec)
        else:
            R = build_target_rotation_from_constraints(self._plane_angle)
        # R columns: [x_axis, y_axis, z_axis] of the flange frame
        # z_axis = knife face normal direction
        knife_normal = R[:, 2]
        normal_length = 0.06
        m_normal = Marker()
        m_normal.header = Header(stamp=stamp, frame_id=msg.header.frame_id)
        m_normal.ns = 'knife_normal'
        m_normal.id = marker_id
        m_normal.type = Marker.ARROW
        m_normal.action = Marker.ADD
        tcp_p = msg.tcp_target
        m_normal.points = [
            tcp_p,
            _point(
                tcp_p.x + knife_normal[0] * normal_length,
                tcp_p.y + knife_normal[1] * normal_length,
                tcp_p.z + knife_normal[2] * normal_length,
            ),
        ]
        m_normal.scale = _scale(0.004, 0.008, 0.0)
        m_normal.color = _dim_color(_KNIFE_COLOR, dim_alpha)
        m_normal.lifetime = Duration(sec=0, nanosec=500_000_000)
        markers.markers.append(m_normal)
        marker_id += 1

        # Knife normal label
        m_normal_label = Marker()
        m_normal_label.header = Header(stamp=stamp, frame_id=msg.header.frame_id)
        m_normal_label.ns = 'knife_normal_label'
        m_normal_label.id = marker_id
        m_normal_label.type = Marker.TEXT_VIEW_FACING
        m_normal_label.action = Marker.ADD
        m_normal_label.pose.position = _point(
            tcp_p.x + knife_normal[0] * normal_length,
            tcp_p.y + knife_normal[1] * normal_length + 0.015,
            tcp_p.z + knife_normal[2] * normal_length,
        )
        m_normal_label.pose.orientation.w = 1.0
        m_normal_label.scale = _scale(0.0, 0.0, 0.010)
        m_normal_label.color = _dim_color(_KNIFE_COLOR, dim_alpha)
        m_normal_label.text = f'knife normal ({self._plane_angle:.0f} deg)'
        m_normal_label.lifetime = Duration(sec=0, nanosec=500_000_000)
        markers.markers.append(m_normal_label)
        marker_id += 1

        self._pub.publish(markers)
        self._last_markers = markers


def main() -> None:
    rclpy.init()
    node = TofuVisualizerNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        try:
            rclpy.shutdown()
        except Exception:
            pass


if __name__ == '__main__':
    main()
