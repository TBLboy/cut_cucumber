"""
calibrate_tool_offset.py - 工具坐标系偏移标定（TCP → 抓取工作点）

工业标准 N 点标定法：
  1. 在工作空间中固定一个尖锐参考点（如笔尖、螺丝尖端）
  2. 手动示教机器人，让灵巧手的抓取中心点从 4~6 个不同姿态触碰同一参考点
  3. 记录每次的 TCP 位姿（法兰盘位姿）
  4. 求解使所有触碰点重合的工具偏移量

原理：
  对于每次触碰 i，参考点在基坐标系中的位置 P_ref 相同：
    P_ref = T_base_tcp_i @ T_tcp_grasp @ [0,0,0,1]^T

  即：P_ref = R_i @ offset + t_i，对所有 i 相同。

  展开：R_1 @ offset + t_1 = R_2 @ offset + t_2 = ... = R_n @ offset + t_n

  构造超定方程组：(R_i - R_j) @ offset = t_j - t_i
  最小二乘求解 offset。

用法：
  python -m lbot_planner.calibration.calibrate_tool_offset --ip 192.168.10.21 --arm right

  脚本会提示你手动示教机器人到不同姿态，每次按回车记录。

作者: Bryntt
"""
import argparse
import numpy as np
import yaml
import os
import time
from typing import Optional, List, Tuple

from dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot.lbot_robot import LbotRobot, LbotArm
from dexbot_bottom_layer.lbot_catch.config import NUM_JOINTS


def _get_tcp_pose(robot: LbotRobot, arm: LbotArm) -> Optional[np.ndarray]:
    """获取当前 TCP 位姿 4x4 矩阵"""
    result = robot.get_cartesian_pose(arm)
    if result is None:
        return None
    pos, euler = result
    xyz = np.array([pos.x, pos.y, pos.z])
    rpy = np.array([euler.x, euler.y, euler.z])
    return _pose_to_matrix(xyz, rpy)


def _pose_to_matrix(xyz: np.ndarray, rpy: np.ndarray) -> np.ndarray:
    """[x,y,z] + [rx,ry,rz] → 4x4 齐次变换矩阵（XYZ 内旋欧拉角）"""
    from scipy.spatial.transform import Rotation
    R = Rotation.from_euler('xyz', rpy).as_matrix()
    T = np.eye(4)
    T[:3, :3] = R
    T[:3, 3] = xyz
    return T


def _check_ec(ec: dict, action: str) -> None:
    """检查 xCore ec 字典，非 0 则抛错。"""
    if not isinstance(ec, dict):
        return
    code = ec.get("ec", 0)
    try:
        code = int(code)
    except Exception:
        code = 0
    if code != 0:
        msg = str(ec.get("message", "")).strip()
        raise RuntimeError(f"{action} 失败: ec={code}, message={msg}")


def _get_xcore_handles(robot: LbotRobot):
    """返回 (backend, xcore_module, raw_robot)。非 xCore 后端返回 (None, None, None)。"""
    backend = getattr(robot, "_backend", None)
    if backend is None:
        if str(getattr(robot, "backend_name", "")).strip().lower() == "xcore":
            backend = robot
        else:
            return None, None, None

    if str(getattr(backend, "backend_name", "")).strip().lower() != "xcore":
        return None, None, None

    return backend, getattr(backend, "_xcore", None), getattr(backend, "_robot", None)


def _enable_xcore_drag(
    robot: LbotRobot,
    drag_space: str = "cartesian",
    drag_type: str = "freely",
    enable_drag_button: bool = True,
) -> None:
    """调用 xCore SDK 打开拖动模式。"""
    backend, xcore, raw_robot = _get_xcore_handles(robot)
    if backend is None or xcore is None or raw_robot is None:
        raise RuntimeError("当前连接不是 xCore 后端，无法开启拖动模式")

    stop_follow = getattr(backend, "_stop_follow", None)
    if callable(stop_follow):
        try:
            stop_follow()
        except Exception:
            pass

    space_map = {
        "cartesian": xcore.DragParameterSpace.cartesianSpace,
        "joint": xcore.DragParameterSpace.jointSpace,
    }
    type_map = {
        "freely": xcore.DragParameterType.freely,
        "translation": xcore.DragParameterType.translationOnly,
        "rotation": xcore.DragParameterType.rotationOnly,
    }

    drag_space = str(drag_space).strip().lower()
    drag_type = str(drag_type).strip().lower()
    if drag_space not in space_map:
        raise ValueError(f"不支持 drag_space={drag_space}")
    if drag_type not in type_map:
        raise ValueError(f"不支持 drag_type={drag_type}")

    # 用户指定组合优先，其次按 SDK 示例做兜底组合尝试。
    trials = [
        (space_map[drag_space], type_map[drag_type], bool(enable_drag_button)),
        (
            xcore.DragParameterSpace.cartesianSpace,
            xcore.DragParameterType.freely,
            True,
        ),
        (
            xcore.DragParameterSpace.cartesianSpace,
            xcore.DragParameterType.freely,
            False,
        ),
        (
            xcore.DragParameterSpace.jointSpace,
            xcore.DragParameterType.freely,
            True,
        ),
        (
            xcore.DragParameterSpace.jointSpace,
            xcore.DragParameterType.freely,
            False,
        ),
    ]

    unique_trials = []
    seen = set()
    for space, dtype, btn in trials:
        key = (int(getattr(space, "value", int(space))), int(getattr(dtype, "value", int(dtype))), bool(btn))
        if key in seen:
            continue
        seen.add(key)
        unique_trials.append((space, dtype, btn))

    errors = []
    for space, dtype, btn in unique_trials:
        try:
            ec = {}
            raw_robot.setMotionControlMode(
                xcore.MotionControlMode.NrtCommandMode, ec
            )
            _check_ec(ec, "setMotionControlMode(NrtCommandMode)")

            ec = {}
            raw_robot.setOperateMode(xcore.OperateMode.manual, ec)
            _check_ec(ec, "setOperateMode(manual)")

            ec = {}
            raw_robot.setPowerState(False, ec)
            _check_ec(ec, "setPowerState(off)")

            ec = {}
            raw_robot.moveReset(ec)
            _check_ec(ec, "moveReset")

            ec = {}
            raw_robot.enableDrag(space, dtype, ec, bool(btn))
            _check_ec(ec, "enableDrag")
            return
        except Exception as e:
            errors.append(str(e))

    detail = "\n  - ".join(errors) if errors else "未知错误"
    raise RuntimeError(f"xCore 拖动开启失败:\n  - {detail}")


def _disable_xcore_drag(robot: LbotRobot) -> None:
    """调用 xCore SDK 关闭拖动模式。"""
    _, _, raw_robot = _get_xcore_handles(robot)
    if raw_robot is None:
        return
    ec = {}
    raw_robot.disableDrag(ec)
    _check_ec(ec, "disableDrag")


def solve_tool_offset(tcp_poses: List[np.ndarray]) -> Tuple[np.ndarray, float]:
    """从多组 TCP 位姿求解工具偏移量

    Args:
        tcp_poses: N 个 4x4 TCP 位姿矩阵（N >= 3）

    Returns:
        (offset, residual): 偏移量 [x, y, z]（米）和残差（米）
    """
    N = len(tcp_poses)
    assert N >= 3, f"至少需要 3 组位姿，当前 {N} 组"

    # 构造超定方程组：(R_i - R_j) @ offset = t_j - t_i
    # 取所有相邻对 (i, i+1)
    A_rows = []
    b_rows = []

    for i in range(N):
        for j in range(i + 1, N):
            R_i = tcp_poses[i][:3, :3]
            R_j = tcp_poses[j][:3, :3]
            t_i = tcp_poses[i][:3, 3]
            t_j = tcp_poses[j][:3, 3]

            A_rows.append(R_i - R_j)
            b_rows.append(t_j - t_i)

    A = np.vstack(A_rows)
    b = np.concatenate(b_rows)

    # 最小二乘求解
    offset, residuals, _, _ = np.linalg.lstsq(A, b, rcond=None)

    # 计算残差：所有触碰点应该重合
    ref_points = []
    for T in tcp_poses:
        p = T[:3, :3] @ offset + T[:3, 3]
        ref_points.append(p)
    ref_points = np.array(ref_points)
    centroid = ref_points.mean(axis=0)
    residual = np.sqrt(np.mean(np.sum((ref_points - centroid) ** 2, axis=1)))

    return offset, residual


def interactive_calibration(robot: LbotRobot, arm: LbotArm, min_poses: int = 4) -> dict:
    """交互式标定流程

    引导用户手动示教机器人，记录多组 TCP 位姿，求解工具偏移。
    """
    print(f"\n{'='*60}")
    print(f"  工具坐标系偏移标定（N 点法）")
    print(f"{'='*60}")
    print(f"""
  操作步骤：
  1. 在工作空间中固定一个尖锐参考点（笔尖、螺丝等）
  2. 让灵巧手执行抓取动作（手指合拢到抓取位姿）
  3. 手动示教机器人，让手指合拢中心点触碰参考点
  4. 每次从不同的姿态（角度）触碰同一个点
  5. 至少 {min_poses} 个姿态，建议 6 个
  6. 姿态之间的角度差越大越好（如正面、侧面、倾斜等）

  按 Enter 记录当前位姿
  输入 'q' 结束采集
  输入 'd' 删除上一条记录
""")

    tcp_poses = []

    while True:
        cmd = input(f"  [{len(tcp_poses)}/{min_poses}+] 按 Enter 记录 / q 结束 / d 删除上一条: ").strip().lower()

        if cmd == 'q':
            if len(tcp_poses) < min_poses:
                print(f"  ⚠ 至少需要 {min_poses} 组位姿，当前只有 {len(tcp_poses)} 组")
                continue
            break
        elif cmd == 'd':
            if tcp_poses:
                tcp_poses.pop()
                print(f"  已删除，剩余 {len(tcp_poses)} 组")
            else:
                print("  没有可删除的记录")
            continue
        elif cmd != '':
            print("  无效输入，按 Enter 记录，q 结束，d 删除")
            continue

        # 记录当前 TCP 位姿
        T = _get_tcp_pose(robot, arm)
        if T is None:
            print("  ⚠ 获取 TCP 位姿失败，请检查连接")
            continue

        tcp_poses.append(T)
        pos = T[:3, 3]
        print(f"  ✓ 记录第 {len(tcp_poses)} 组: "
              f"pos=[{pos[0]:.4f}, {pos[1]:.4f}, {pos[2]:.4f}]")

        # 实时预览（3 组以上就可以算）
        if len(tcp_poses) >= 3:
            offset, residual = solve_tool_offset(tcp_poses)
            print(f"    当前估计: offset=[{offset[0]:.4f}, {offset[1]:.4f}, {offset[2]:.4f}] m, "
                  f"残差={residual*1000:.2f} mm")

    # 最终求解
    offset, residual = solve_tool_offset(tcp_poses)

    print(f"\n{'='*60}")
    print(f"  标定结果")
    print(f"{'='*60}")
    print(f"  采集位姿数: {len(tcp_poses)}")
    print(f"  工具偏移量:")
    print(f"    X (手心方向):     {offset[0]:.5f} m  ({offset[0]*1000:.1f} mm)")
    print(f"    Y (侧向):         {offset[1]:.5f} m  ({offset[1]*1000:.1f} mm)")
    print(f"    Z (手指延伸方向): {offset[2]:.5f} m  ({offset[2]*1000:.1f} mm)")
    print(f"  残差: {residual*1000:.2f} mm")

    if residual > 5.0e-3:
        print(f"\n  ⚠ 残差较大 (> 5mm)，可能原因：")
        print(f"    - 触碰点不够精确（手指没有准确对准参考点）")
        print(f"    - 姿态变化不够大（建议从更多角度触碰）")
        print(f"    - 参考点在采集过程中移动了")
    else:
        print(f"\n  ✓ 标定精度良好 (残差 < 5mm)")

    return {
        'x_offset': float(offset[0]),
        'y_offset': float(offset[1]),
        'z_offset': float(offset[2]),
        'residual_mm': float(residual * 1000),
        'num_poses': len(tcp_poses),
    }


def save_result(result: dict, output_path: str):
    """保存标定结果到 YAML"""
    data = {
        'tool_offset': {
            'x_offset': result['x_offset'],
            'y_offset': result['y_offset'],
            'z_offset': result['z_offset'],
            'residual_mm': result['residual_mm'],
            'num_poses': result['num_poses'],
            'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
        }
    }

    os.makedirs(os.path.dirname(output_path) or '.', exist_ok=True)
    with open(output_path, 'w') as f:
        yaml.dump(data, f, default_flow_style=False, allow_unicode=True)
    print(f"\n  结果已保存到: {output_path}")


def update_config_py(result: dict):
    """自动将标定结果写入 config.py 的 ToolOffsetConfig"""
    import re

    # config_path = os.path.normpath(os.path.join(
    #     os.path.dirname(os.path.realpath(__file__)), '..', 'config.py'
    # ))

    from dexbot_bottom_layer.ws_paths import bottom_layer_package_dir
    config_path = os.path.join(bottom_layer_package_dir(), "lbot_catch", "config.py")

    if not os.path.exists(config_path):
        print(f'\n  ⚠ 找不到 config.py: {config_path}')
        return False

    with open(config_path, 'r') as f:
        content = f.read()

    replacements = [
        (r'(class ToolOffsetConfig[\s\S]*?)X_OFFSET\s*=\s*[\d.eE+-]+',
         f'\\1X_OFFSET = {result["x_offset"]:.4f}'),
        (r'(class ToolOffsetConfig[\s\S]*?)Y_OFFSET\s*=\s*[\d.eE+-]+',
         f'\\1Y_OFFSET = {result["y_offset"]:.4f}'),
        (r'(class ToolOffsetConfig[\s\S]*?)Z_OFFSET\s*=\s*[\d.eE+-]+',
         f'\\1Z_OFFSET = {result["z_offset"]:.4f}'),
    ]

    for pattern, replacement in replacements:
        content, count = re.subn(pattern, replacement, content, count=1)
        if count == 0:
            print(f'  ⚠ 未找到匹配项: {pattern[:40]}...')

    with open(config_path, 'w') as f:
        f.write(content)

    print(f'\n  ✓ 已自动更新 config.py: {config_path}')
    print(f'    X_OFFSET = {result["x_offset"]:.4f}')
    print(f'    Y_OFFSET = {result["y_offset"]:.4f}')
    print(f'    Z_OFFSET = {result["z_offset"]:.4f}')
    return True


def main():
    parser = argparse.ArgumentParser(description='工具坐标系偏移标定（N 点法）')
    parser.add_argument('--ip', default='192.168.10.21', help='机器人 IP')
    parser.add_argument('--arm', default='right', choices=['left', 'right'], help='左/右臂')
    parser.add_argument('--min-poses', type=int, default=4, help='最少采集位姿数')
    parser.add_argument('--output', default=None, help='输出 YAML 路径')
    parser.add_argument(
        '--use-xcore-drag',
        action='store_true',
        help='使用 xCore enableDrag/disableDrag 进入拖动采样模式（无需上位机并连）',
    )
    parser.add_argument(
        '--drag-space',
        default='cartesian',
        choices=['cartesian', 'joint'],
        help='xCore 拖动空间（仅 --use-xcore-drag 生效）',
    )
    parser.add_argument(
        '--drag-type',
        default='freely',
        choices=['freely', 'translation', 'rotation'],
        help='xCore 拖动类型（仅 --use-xcore-drag 生效）',
    )
    parser.add_argument(
        '--drag-enable-button',
        type=int,
        choices=[0, 1],
        default=1,
        help='开启拖动后是否允许不按末端按键直接拖动：1=是, 0=否',
    )
    args = parser.parse_args()

    arm_enum = LbotArm.LEFT_ARM if args.arm == 'left' else LbotArm.RIGHT_ARM

    if args.output is None:
        src_dir = os.path.normpath(os.path.join(
            os.path.dirname(os.path.realpath(__file__)), '..', '..', 'config'
        ))
        args.output = os.path.join(src_dir, 'tool_offset.yaml')

    # 连接机器人
    print(f"连接机器人 {args.ip} ({args.arm} arm)...")
    robot = LbotRobot(args.ip)
    if not robot.connect(timeout=10.0):
        print(f"连接失败: {robot.get_last_error()}")
        return

    print("连接成功")

    drag_enabled = False
    try:
        if args.use_xcore_drag:
            print(
                "尝试开启 xCore 拖动模式: "
                f"space={args.drag_space}, type={args.drag_type}, "
                f"enable_drag_button={bool(args.drag_enable_button)}"
            )
            _enable_xcore_drag(
                robot,
                drag_space=args.drag_space,
                drag_type=args.drag_type,
                enable_drag_button=bool(args.drag_enable_button),
            )
            drag_enabled = True
            print("✓ xCore 拖动已开启。请直接手拖机械臂到目标位姿后按 Enter 记录。")

        result = interactive_calibration(robot, arm_enum, min_poses=args.min_poses)
        save_result(result, args.output)
        update_config_py(result)
    except KeyboardInterrupt:
        print("\n\n标定已取消")
    except Exception as e:
        print(f"\n标定失败: {e}")
        import traceback
        traceback.print_exc()
    finally:
        if drag_enabled:
            try:
                _disable_xcore_drag(robot)
                print("✓ xCore 拖动已关闭")
            except Exception as e:
                print(f"⚠ 关闭 xCore 拖动失败: {e}")
        robot.disconnect()
        print("\n已断开连接")


if __name__ == '__main__':
    main()
