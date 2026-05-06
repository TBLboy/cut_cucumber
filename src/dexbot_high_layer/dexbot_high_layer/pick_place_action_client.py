#!/usr/bin/env python3
"""
Pick-Place Action Client — 摆盘编排
====================================

订阅感知结果，按策略排序水果，循环发送 pick-place goal 完成摆盘。

框架设计：
- ObjectSelector：物体优先级策略（当前：mask 面积最大优先，可扩展）
- PatternGenerator：放置图案生成（当前：心形，可扩展圆形/网格等）
- PickPlaceActionClient：主编排节点，驱动循环抓放

Usage:
    ros2 run dexbot_high_layer pick_place_action_client
    ros2 run dexbot_high_layer pick_place_action_client --ros-args \
        -p heart_scale:=0.18 \
        -p heart_center:="[0.35, 0.0, 0.12]" \
        -p num_fruits:=14 \
        -p fruit_class:=strawberry

Author: Dexbot Team
Date: 2026-04
"""

from abc import ABC, abstractmethod
import math

import numpy as np
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from action_msgs.msg import GoalStatus

from dexbot_interfaces_mid.action import PickPlace
from dexbot_interfaces_mid.msg import ObjectStateArray, ObjectState, GraspCandidate
from geometry_msgs.msg import Pose


# ============================================================
# 策略接口：物体选择
# ============================================================

class ObjectSelector(ABC):
    """物体选择策略基类。子类实现不同的优先级逻辑。"""

    @abstractmethod
    def select(self, objects: list, already_picked_ids: set) -> ObjectState | None:
        """从候选列表中选出下一个要抓取的物体。

        Args:
            objects: 当前检测到的 ObjectState 列表
            already_picked_ids: 已抓取过的物体 ID 集合

        Returns:
            选中的 ObjectState，或 None 表示无可抓取目标
        """


class LargestMaskSelector(ObjectSelector):
    """按 mask 面积降序选择（面积最大优先）。

    面积来源优先级：
    1. geometric_features[2] * geometric_features[3]（bbox width×height，如果有）
    2. 置信度作为兜底排序
    """

    def _estimate_area(self, obj: ObjectState) -> float:
        # 优先用几何特征（bbox: [x, y, width, height]）
        if len(obj.geometric_features) >= 4:
            return obj.geometric_features[2] * obj.geometric_features[3]

        # 兜底：用置信度排序
        return obj.confidence

    def select(self, objects: list, already_picked_ids: set) -> ObjectState | None:
        candidates = [o for o in objects if o.id not in already_picked_ids]
        if not candidates:
            return None
        return max(candidates, key=self._estimate_area)


# ============================================================
# 策略接口：放置图案生成
# ============================================================

class PatternGenerator(ABC):
    """放置图案生成基类。"""

    @abstractmethod
    def generate(self, center: tuple, num_points: int) -> list[Pose]:
        """生成放置点位列表。

        Args:
            center: 图案中心 (x, y, z)
            num_points: 点位数量

        Returns:
            Pose 列表
        """


class HeartPatternGenerator(PatternGenerator):
    """心形图案生成器，等弧长采样。"""

    def __init__(self, scale: float = 0.18):
        self.scale = scale

    def generate(self, center: tuple, num_points: int) -> list[Pose]:
        offsets = self._make_heart_offsets(self.scale, num_points)
        poses = []
        for dx, dy, dz in offsets:
            p = Pose()
            p.position.x = center[0] + dx
            p.position.y = center[1] + dy
            p.position.z = center[2] + dz
            # 姿态：欧拉角 (rx=-0.9, ry=-0.05, rz=2.0)
            p.orientation.x = -0.2159989137
            p.orientation.y = -0.3780580781
            p.orientation.z = 0.7515886310
            p.orientation.w = 0.4955109369
            poses.append(p)
        return poses

    @staticmethod
    def _make_heart_offsets(scale: float = 0.18, num_points: int = 12):
        """生成圆润饱满的心形偏移（四段 Bézier + 等弧长采样）。"""
        count = max(3, int(num_points))
        dense_per_seg = 1000

        # 通过四段对称三次 Bézier 构造更圆润的心形轮廓。
        # 坐标系约定：上方 y>0，下尖端 y<0。
        segments = [
            ((0.0, 0.48), (-0.16, 0.98), (-0.84, 1.04), (-1.00, 0.34)),
            ((-1.00, 0.34), (-1.22, -0.24), (-0.56, -1.08), (0.0, -1.16)),
            ((0.0, -1.16), (0.56, -1.08), (1.22, -0.24), (1.00, 0.34)),
            ((1.00, 0.34), (0.84, 1.04), (0.16, 0.98), (0.0, 0.48)),
        ]

        def sample_cubic_bezier(p0, p1, p2, p3, u):
            one_minus_u = 1.0 - u
            b0 = one_minus_u**3
            b1 = 3.0 * one_minus_u**2 * u
            b2 = 3.0 * one_minus_u * u**2
            b3 = u**3
            x = b0 * p0[0] + b1 * p1[0] + b2 * p2[0] + b3 * p3[0]
            y = b0 * p0[1] + b1 * p1[1] + b2 * p2[1] + b3 * p3[1]
            return x, y

        xs_all = []
        ys_all = []
        u = np.linspace(0.0, 1.0, dense_per_seg, endpoint=False)
        for p0, p1, p2, p3 in segments:
            xs, ys = sample_cubic_bezier(p0, p1, p2, p3, u)
            xs_all.append(xs)
            ys_all.append(ys)

        raw_xs = np.concatenate(xs_all)
        raw_ys = np.concatenate(ys_all)

        # 归一化后做一次轻微“饱满化”形变：
        # - 上半部略微变宽（两瓣更饱满）
        # - 下半部适度加宽（避免过瘦）
        # - 纵向做轻微幂次平滑（尖端更自然）
        x_mid = 0.5 * (np.min(raw_xs) + np.max(raw_xs))
        y_mid = 0.5 * (np.min(raw_ys) + np.max(raw_ys))
        raw_xs = raw_xs - x_mid
        raw_ys = raw_ys - y_mid

        norm = max(
            float(np.max(np.abs(raw_xs))),
            float(np.max(np.abs(raw_ys))),
            1e-9,
        )
        raw_xs = raw_xs / norm
        raw_ys = raw_ys / norm

        upper = np.clip(raw_ys, 0.0, 1.0)
        lower = np.clip(-raw_ys, 0.0, 1.0)
        raw_xs = raw_xs * (1.0 + 0.16 * upper + 0.06 * lower)
        raw_ys = np.sign(raw_ys) * (np.abs(raw_ys) ** 0.92)

        norm = max(
            float(np.max(np.abs(raw_xs))),
            float(np.max(np.abs(raw_ys))),
            1e-9,
        )
        raw_xs = raw_xs / norm
        raw_ys = raw_ys / norm

        closed_xs = np.concatenate([raw_xs, raw_xs[:1]])
        closed_ys = np.concatenate([raw_ys, raw_ys[:1]])
        dxs = np.diff(closed_xs)
        dys = np.diff(closed_ys)
        seg_lens = np.sqrt(dxs**2 + dys**2)
        arc = np.zeros(len(closed_xs))
        arc[1:] = np.cumsum(seg_lens)
        total_len = arc[-1]

        target_arcs = np.linspace(0.0, total_len, count, endpoint=False)
        offsets = []
        for s in target_arcs:
            idx = int(np.searchsorted(arc, s, side='right')) - 1
            idx = max(0, min(idx, len(seg_lens) - 1))
            frac = (s - arc[idx]) / max(seg_lens[idx], 1e-12)
            rx = closed_xs[idx] + frac * (closed_xs[idx + 1] - closed_xs[idx])
            ry = closed_ys[idx] + frac * (closed_ys[idx + 1] - closed_ys[idx])
            offsets.append((rx * scale, ry * scale, 0.0))
        return offsets


# ============================================================
# 主编排节点
# ============================================================

class PickPlaceActionClient(Node):
    """摆盘编排客户端。

    流程：
    1. 等待感知结果
    2. 生成放置点位
    3. 循环：选择优先级最高的水果 → 发送 pick-place goal → 等待完成 → 下一个
    """

    def __init__(
        self,
        selector: ObjectSelector | None = None,
        pattern: PatternGenerator | None = None,
    ):
        super().__init__('pick_place_action_client')

        # 参数声明
        self.declare_parameter('heart_scale', 0.18)
        self.declare_parameter('heart_center', [0.35, 0.0, 0.12])
        self.declare_parameter('num_fruits', 14)
        self.declare_parameter('fruit_class', 'strawberry')
        self.declare_parameter('experiment_id', 'heart_exp_001')
        self.declare_parameter('speed_scaling', 0.30)
        self.declare_parameter('max_retries', 2)
        # 已放置目标空间剔除（双保险：ID + 空间半径）
        self.declare_parameter('enable_spatial_exclusion', True)
        self.declare_parameter('placed_exclusion_radius_m', 0.06)
        self.declare_parameter('placed_exclusion_xy_only', True)
        self.declare_parameter('placed_exclusion_max_points', 64)

        # 策略注入（可替换）
        scale = self.get_parameter('heart_scale').value
        self._selector = selector or LargestMaskSelector()
        self._pattern = pattern or HeartPatternGenerator(scale=scale)
        self._enable_spatial_exclusion = bool(
            self.get_parameter('enable_spatial_exclusion').value
        )
        self._placed_exclusion_radius_m = max(
            0.0, float(self.get_parameter('placed_exclusion_radius_m').value)
        )
        self._placed_exclusion_xy_only = bool(
            self.get_parameter('placed_exclusion_xy_only').value
        )
        self._placed_exclusion_max_points = max(
            1, int(self.get_parameter('placed_exclusion_max_points').value)
        )

        # Action client
        self._action_client = ActionClient(self, PickPlace, '/pick_place')

        # 感知订阅
        self._latest_objects = None
        self.create_subscription(
            ObjectStateArray, '/objects_with_pose', self._objects_cb, 10
        )

        # 状态
        self._picked_ids: set = set()
        self._current_place_idx = 0
        self._place_poses: list[Pose] = []
        self._placed_points: list[tuple[float, float, float]] = []
        self._running = False
        self._retry_timer = None
        self._current_target_id = None  # 当前正在抓取的物体 ID
        self._current_retries = 0  # 当前放置点的重试次数

    def _objects_cb(self, msg: ObjectStateArray):
        self._latest_objects = msg

    def start(self):
        """启动摆盘流程。"""
        self.get_logger().info('等待 /pick_place action server...')
        if not self._action_client.wait_for_server(timeout_sec=10.0):
            self.get_logger().error('Action server 不可用，退出')
            return

        # 生成放置点位
        center = self.get_parameter('heart_center').value
        num = self.get_parameter('num_fruits').value
        self._place_poses = self._pattern.generate(tuple(center), num)
        self.get_logger().info(f'生成 {len(self._place_poses)} 个心形放置点位')

        self._running = True
        self._pick_next()

    def _pick_next(self):
        """选择下一个水果并发送 goal。"""
        if not self._running:
            return

        # 检查是否已完成所有放置点
        num_fruits = self.get_parameter('num_fruits').value
        if self._current_place_idx >= num_fruits:
            self.get_logger().info(
                f'摆盘完成！共放置 {self._current_place_idx} 个水果'
            )
            self._running = False
            return

        # 等待感知数据
        if self._latest_objects is None or len(self._latest_objects.objects) == 0:
            self.get_logger().info('等待感知数据...')
            self._schedule_retry(1.0)
            return

        # 选择目标
        objects = list(self._latest_objects.objects)
        if self._enable_spatial_exclusion and self._placed_points:
            before = len(objects)
            objects = [o for o in objects if not self._is_in_placed_exclusion(o)]
            removed = before - len(objects)
            if removed > 0:
                self.get_logger().info(
                    f'空间剔除已过滤 {removed} 个候选（radius='
                    f'{self._placed_exclusion_radius_m:.3f}m, '
                    f'xy_only={self._placed_exclusion_xy_only}）'
                )

        target = self._selector.select(
            objects, self._picked_ids
        )
        if target is None:
            self.get_logger().warning('没有可抓取的目标，等待新检测...')
            self._schedule_retry(2.0)
            return

        # 构建 goal
        place_pose = self._place_poses[self._current_place_idx]
        self._current_target_id = target.id
        self._send_pick_place_goal(target, place_pose)

    def _schedule_retry(self, delay: float):
        """安排一次性重试，先销毁旧定时器防止累积。"""
        if self._retry_timer is not None:
            self._retry_timer.cancel()
            self.destroy_timer(self._retry_timer)
        self._retry_timer = self.create_timer(delay, self._retry_cb)

    def _retry_cb(self):
        """一次性定时器回调：触发后立即销毁自身，再重试。"""
        if self._retry_timer is not None:
            self._retry_timer.cancel()
            self.destroy_timer(self._retry_timer)
            self._retry_timer = None
        self._pick_next()

    def _send_pick_place_goal(self, target: ObjectState, place_pose: Pose):
        """构建并发送单次 pick-place goal。"""
        fruit_class = self.get_parameter('fruit_class').value
        experiment_id = self.get_parameter('experiment_id').value
        speed = self.get_parameter('speed_scaling').value

        goal = PickPlace.Goal()
        goal.experiment_id = experiment_id
        goal.speed_scaling = float(speed)

        # 抓取候选：使用感知输出的位姿
        goal.grasp_candidate = GraspCandidate()
        goal.grasp_candidate.grasp_pose = target.pose
        goal.grasp_candidate.template_id = fruit_class

        # 放置位姿
        goal.place_pose = place_pose

        self.get_logger().info(
            f'[{self._current_place_idx + 1}/{self.get_parameter("num_fruits").value}] '
            f'抓取物体 #{target.id} → 放置点 '
            f'({place_pose.position.x:.3f}, {place_pose.position.y:.3f}, {place_pose.position.z:.3f})'
        )

        future = self._action_client.send_goal_async(
            goal, feedback_callback=self._feedback_cb
        )
        future.add_done_callback(self._goal_response_cb)

    def _feedback_cb(self, feedback_msg):
        fb = feedback_msg.feedback
        self.get_logger().info(
            f'  [{fb.current_phase}] 进度={fb.progress:.0%}'
        )

    def _goal_response_cb(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().warning('目标被拒绝，稍后重试...')
            self._schedule_retry(2.0)
            return

        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self._result_cb)

    def _result_cb(self, future):
        result = future.result()
        status = result.status
        r = result.result

        if status == GoalStatus.STATUS_SUCCEEDED and r.success:
            self.get_logger().info(
                f'  放置成功 ({r.metrics.execution_time_ms:.0f}ms)'
            )
            # 记录已抓取的物体 ID，防止重复选取
            if self._current_target_id is not None:
                self._picked_ids.add(self._current_target_id)
            # 记录已放置点位，作为空间剔除区域，防止 ID 抖动导致重复抓取
            placed_pose = self._place_poses[self._current_place_idx]
            placed_xyz = (
                float(placed_pose.position.x),
                float(placed_pose.position.y),
                float(placed_pose.position.z),
            )
            self._placed_points.append(placed_xyz)
            if len(self._placed_points) > self._placed_exclusion_max_points:
                self._placed_points = self._placed_points[-self._placed_exclusion_max_points:]
            self.get_logger().info(
                f'  已记录放置排除区: ({placed_xyz[0]:.3f}, {placed_xyz[1]:.3f}, {placed_xyz[2]:.3f}), '
                f'radius={self._placed_exclusion_radius_m:.3f}m'
            )
            self._current_place_idx += 1
            self._current_retries = 0
        else:
            self._current_retries += 1
            max_retries = self.get_parameter('max_retries').value
            if self._current_retries >= max_retries:
                self.get_logger().error(
                    f'  放置点 #{self._current_place_idx + 1} 重试 {max_retries} 次仍失败，跳过'
                )
                self._current_place_idx += 1
                self._current_retries = 0
            else:
                self.get_logger().warning(
                    f'  放置失败: {r.message} (重试 {self._current_retries}/{max_retries})'
                )

        # 清空感知缓存，等待新一轮检测
        self._latest_objects = None
        self._pick_next()

    def _is_in_placed_exclusion(self, obj: ObjectState) -> bool:
        pose = getattr(obj, 'pose', None)
        pos = getattr(pose, 'position', None)
        if pos is None:
            return False

        x = float(pos.x)
        y = float(pos.y)
        z = float(pos.z)
        radius = self._placed_exclusion_radius_m
        if radius <= 0.0:
            return False

        for ex_x, ex_y, ex_z in self._placed_points:
            dx = x - ex_x
            dy = y - ex_y
            if self._placed_exclusion_xy_only:
                dist = math.sqrt(dx * dx + dy * dy)
            else:
                dz = z - ex_z
                dist = math.sqrt(dx * dx + dy * dy + dz * dz)
            if dist <= radius:
                return True
        return False


def main(args=None):
    rclpy.init(args=args)
    client = PickPlaceActionClient()
    client.start()
    try:
        rclpy.spin(client)
    except KeyboardInterrupt:
        pass
    finally:
        client.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
