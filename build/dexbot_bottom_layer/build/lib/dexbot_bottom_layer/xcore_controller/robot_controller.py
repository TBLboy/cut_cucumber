"""lbot_planner/robot_controller.py - 机器人轨迹控制器统一入口。

重构说明：
- 该文件现在仅保留对外入口类定义。
- 具体功能已按职责拆分到独立模块：
  - robot_controller_state.py: 连接、状态同步、工具偏移、FK 接口
  - robot_controller_ik.py: IK 搜索与轨迹点修正
  - robot_controller_motion.py: 笛卡尔/关节运动执行主流程
  - robot_controller_placement.py: 可达性检查与放置位搜索
  - robot_controller_interaction.py: 交互确认辅助
  - hand_controller.py: 灵巧手控制器
"""

import logging

from .hand_controller import HandController
from .robot_controller_ik import RobotControllerIKMixin
from .robot_controller_interaction import RobotControllerInteractionMixin
from .robot_controller_motion import RobotControllerMotionMixin
from .robot_controller_placement import RobotControllerPlacementMixin
from .robot_controller_state import RobotControllerStateMixin

logger = logging.getLogger(__name__)
if not logger.handlers:
    logging.basicConfig(level=logging.INFO, format="[%(name)s] %(message)s")


class RobotController(
    RobotControllerMotionMixin,
    RobotControllerIKMixin,
    RobotControllerPlacementMixin,
    RobotControllerStateMixin,
    RobotControllerInteractionMixin,
):
    """机器人轨迹控制器（门面类）。

    保持外部 API 不变：
    - connect / disconnect
    - move_to_cartesian / move_to_joints
    - reachability_check / find_reachable_placement
    - hand_* 系列接口
    """

    pass


__all__ = ["RobotController", "HandController"]
