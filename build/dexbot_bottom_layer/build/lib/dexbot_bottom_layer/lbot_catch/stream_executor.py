"""
planner/stream_executor.py - 流式轨迹执行器

通过 joint_follow 以固定频率发送轨迹点。

特性：
- 前瞻时序控制：基于 monotonic clock 计算每个点的绝对发送时间，
  不受单点延迟累积影响
- 自适应追赶：如果某个点发送延迟，后续点会自动追赶（跳过已过期的点）
- 终点锁定：轨迹结束后持续发送终点一段时间，确保到位

作者: Bryntt
"""
import time
import numpy as np
from typing import Callable, Optional

from .time_parameterization import resample_trajectory
from .trajectory_interpolator import Trajectory


class StreamExecutor:
    """流式轨迹执行器 - 通过 joint_follow 发送轨迹"""

    def __init__(self, api, arm, config=None):
        """
        Args:
            api: LbotAPI 或 LbotRobot 实例
            arm: LbotArm 枚举值
            config: StreamConfig 实例
        """
        from .config import StreamConfig
        self.api = api
        self.arm = arm
        self.config = config or StreamConfig()
        self._abort = False
        self._on_point = None  # 回调: (index, total, joints) -> None

    def set_point_callback(self, callback: Callable):
        """设置每个点发送后的回调"""
        self._on_point = callback

    def abort(self):
        """中止执行"""
        self._abort = True

    def execute(self, trajectory: Trajectory, resample_hz: float = None) -> dict:
        """执行轨迹（前瞻时序控制）

        Args:
            trajectory: 输入轨迹（任意时间分布）
            resample_hz: 重采样频率，None 则使用 config 默认值

        Returns:
            执行报告 dict
        """
        self._abort = False
        hz = resample_hz or self.config.CONTROL_FREQUENCY
        dt = 1.0 / hz

        # 重采样到固定频率
        resampled = resample_trajectory(trajectory, frequency=hz, use_spline=False)
        n = resampled.num_points
        joints_matrix = resampled.joint_matrix
        print(
            f"[流式执行] 第二阶段重采样点数: {trajectory.num_points} -> {n} "
            f"(频率={hz}Hz)"
        )

        report = {
            "num_points": n,
            "frequency": hz,
            "duration": resampled.total_time,
            "points_sent": 0,
            "points_skipped": 0,
            "aborted": False,
            "errors": [],
            "max_latency_ms": 0.0,
        }

        # 步长诊断
        if n > 1:
            diffs = np.abs(np.diff(joints_matrix, axis=0))
            max_step_deg = np.degrees(np.max(diffs))
            avg_step_deg = np.degrees(np.mean(np.max(diffs, axis=1)))
            print(f"[流式执行] 执行 {n} 个点, 频率={hz}Hz, "
                  f"时长={resampled.total_time:.2f}s")
            print(f"[流式执行] 步长: 最大={max_step_deg:.3f}°, "
                  f"平均={avg_step_deg:.3f}°/步")
        else:
            print(f"[流式执行] 执行 {n} 个点, 频率={hz}Hz, "
                  f"时长={resampled.total_time:.2f}s")

        follow = self.config.FOLLOW_MODE
        print(f"[流式执行] 跟随模式={'高跟随' if follow else '平滑'}")

        # 尝试提升线程优先级（减少 OS 调度抖动）
        _old_sched = None
        try:
            import os as _os
            pid = _os.getpid()
            _old_sched = _os.sched_getparam(pid)
            _os.sched_setscheduler(pid, _os.SCHED_FIFO,
                                   _os.sched_param(50))
            print("[流式执行] 实时优先级: SCHED_FIFO(50)")
        except (PermissionError, OSError, AttributeError):
            print("[流式执行] 实时优先级: 不可用（需 sudo 运行以获得最佳效果）")

        try:
            # 预热：重复发送首点（低跟随模式平滑起步）
            first_joints = list(joints_matrix[0])
            print(f"[流式执行] 预热: 发送首点 {self.config.WARMUP_COUNT} 次")
            for _ in range(self.config.WARMUP_COUNT):
                try:
                    self.api.joint_follow(self.arm, first_joints, follow)
                except Exception as e:
                    report["errors"].append(f"warmup: {e}")
                    break
                time.sleep(self.config.WARMUP_INTERVAL)

            # EMA 平滑滤波器
            alpha = self.config.EMA_ALPHA
            ema_state = np.array(joints_matrix[0], dtype=float)  # 初始化为第一个点
            use_ema = 0 < alpha < 1.0
            if use_ema:
                print(f"[流式执行] EMA 滤波器: alpha={alpha}")

            # 前瞻执行：基于绝对时间调度
            t_start = time.monotonic()
            next_idx = 0
            latency_sum = 0.0
            latency_count = 0

            while next_idx < n:
                if self._abort:
                    report["aborted"] = True
                    print(f"[流式执行] 在第 {next_idx}/{n} 点中止")
                    break

                elapsed = time.monotonic() - t_start
                # 计算当前应该发送哪个点
                target_idx = int(elapsed / dt)

                if target_idx > next_idx:
                    # 有延迟，跳过中间的点追赶进度
                    skipped = target_idx - next_idx
                    if skipped > 1:
                        report["points_skipped"] += skipped - 1
                    next_idx = min(target_idx, n - 1)

                # EMA 平滑：动态 alpha，线性渐变避免阶跃
                raw_joints = joints_matrix[next_idx]
                if use_ema:
                    progress = next_idx / max(n - 1, 1)
                    # 线性渐变：从 alpha（起步）平滑过渡到 alpha（终点）
                    # 全程使用相同的 alpha，不做阶跃切换
                    dyn_alpha = alpha
                    ema_state = dyn_alpha * raw_joints + (1 - dyn_alpha) * ema_state
                    joints = list(ema_state)
                else:
                    joints = list(raw_joints)
                t_before = time.monotonic()
                try:
                    self.api.joint_follow(self.arm, joints, follow)
                    report["points_sent"] += 1
                except Exception as e:
                    report["errors"].append(f"pt {next_idx}: {e}")

                # 记录延迟
                send_latency = (time.monotonic() - t_before) * 1000
                latency_sum += send_latency
                latency_count += 1
                if send_latency > report["max_latency_ms"]:
                    report["max_latency_ms"] = send_latency

                if self._on_point:
                    self._on_point(next_idx, n, joints)

                next_idx += 1

                # 精确等待到下一个点的绝对时间
                # 混合策略：先 sleep 到剩余 2ms，再 busy-wait 精确对齐
                next_time = t_start + next_idx * dt
                remaining = next_time - time.monotonic()
                if remaining > 0.003:
                    time.sleep(remaining - 0.002)  # sleep 到剩余 2ms
                while time.monotonic() < next_time:
                    pass  # busy-wait 精确对齐（<2ms CPU 开销可忽略）

            # 锁定终点（EMA 持续收敛，用同样的 alpha 避免阶跃）
            target_joints = joints_matrix[-1]
            print(f"[流式执行] 锁定终点 {self.config.ENDPOINT_SETTLE_TIME}s")
            t_lock = time.monotonic()
            while time.monotonic() - t_lock < self.config.ENDPOINT_SETTLE_TIME:
                if use_ema:
                    ema_state = alpha * target_joints + (1 - alpha) * ema_state
                    joints = list(ema_state)
                else:
                    joints = list(target_joints)
                try:
                    self.api.joint_follow(self.arm, joints, follow)
                except Exception:
                    pass
                # 精确计时（与主循环一致）
                next_time = time.monotonic() + dt
                remaining = next_time - time.monotonic()
                if remaining > 0.003:
                    time.sleep(remaining - 0.002)
                while time.monotonic() < next_time:
                    pass

            actual_duration = time.monotonic() - t_start
            report["actual_duration"] = actual_duration
            avg_lat = latency_sum / max(latency_count, 1)
            report["avg_latency_ms"] = avg_lat
            print(f"[流式执行] 完成. 发送 {report['points_sent']}/{n} 点 "
                  f"(跳过 {report['points_skipped']}), "
                  f"实际耗时={actual_duration:.2f}s, "
                  f"延迟 平均={avg_lat:.1f}ms 最大={report['max_latency_ms']:.1f}ms")

        finally:
            # 无论是否异常，都恢复调度器优先级
            if _old_sched is not None:
                try:
                    import os as _os
                    _os.sched_setscheduler(_os.getpid(), _os.SCHED_OTHER,
                                           _os.sched_param(0))
                except Exception:
                    pass

        return report
