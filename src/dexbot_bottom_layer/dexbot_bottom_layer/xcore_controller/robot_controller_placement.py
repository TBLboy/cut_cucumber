"""robot_controller_placement.py - RobotController 可达性与放置搜索 mixin。"""

import numpy as np

from ..lbot_catch.arm_api.Python.lbot.lbot_robot import LbotEuler, LbotPosition
from ..lbot_catch.config import NUM_JOINTS, WorkspaceConfig
from ..lbot_catch.weighted_ik import WeightedIK


class RobotControllerPlacementMixin:
    def reachability_check(
        self, targets, orientation=None, ori_tolerance=None, position_only=False
    ):
        """批量可达性预检查 — 在执行前测试所有目标点

        参数:
            targets: 目标点列表，每个元素为 (x,y,z) 或 LbotPosition
            orientation: 固定姿态 LbotEuler 或 (rx,ry,rz)，None=(0,0,0)
            ori_tolerance: 姿态容差（度），None=严格匹配
            position_only: True 时只检查位置可达性

        返回:
            dict: {
                'total': 总点数,
                'reachable': 可达点数,
                'unreachable': 不可达点数,
                'reachable_rate': 可达率 (0~1),
                'results': [(index, position, reachable, method), ...],
                'unreachable_indices': [不可达点的索引列表],
            }
        """
        # 解析姿态
        if orientation is None:
            rx, ry, rz = 0.0, 0.0, 0.0
        elif isinstance(orientation, LbotEuler):
            rx, ry, rz = orientation.x, orientation.y, orientation.z
        else:
            rx, ry, rz = (
                float(orientation[0]),
                float(orientation[1]),
                float(orientation[2]),
            )

        current = self.get_current_joints()
        if current is None:
            current = np.zeros(NUM_JOINTS)

        fk_func = self.make_fk_func()
        ik_solver = WeightedIK(fk_func)

        results = []
        reachable_count = 0
        unreachable_indices = []

        print(f"\n=== 可达性预检查: {len(targets)} 个目标点 ===")
        if ori_tolerance is not None:
            if hasattr(ori_tolerance, "__len__") and len(ori_tolerance) == 3:
                tol_str = f"Rx±{ori_tolerance[0]:.0f}° Ry±{ori_tolerance[1]:.0f}° Rz±{ori_tolerance[2]:.0f}°"
            else:
                tol_str = f"±{ori_tolerance}°"
        else:
            tol_str = "严格匹配"
        print(f"姿态: ({rx:.3f}, {ry:.3f}, {rz:.3f}) rad, 容差: {tol_str}")

        for i, pos in enumerate(targets):
            if isinstance(pos, LbotPosition):
                x, y, z = pos.x, pos.y, pos.z
            else:
                x, y, z = float(pos[0]), float(pos[1]), float(pos[2])

            # 距离检查
            dist = np.sqrt(x * x + y * y + z * z)
            if dist > WorkspaceConfig.MAX_REACH:
                results.append(
                    (
                        i,
                        (x, y, z),
                        False,
                        f"超出臂展({dist * 1000:.0f}mm>{WorkspaceConfig.MAX_REACH * 1000:.0f}mm)",
                    )
                )
                unreachable_indices.append(i)
                continue

            reachable = False
            method = None

            if position_only:
                q = ik_solver.solve_position_only(
                    np.array([x, y, z]), current, pos_tolerance=0.003
                )
                if q is not None:
                    reachable = True
                    method = "position_only"
            else:
                target_pose = np.array([x, y, z, rx, ry, rz])
                # 精确求解
                q = ik_solver.solve(
                    target_pose,
                    current,
                    pos_tolerance=0.001,
                    ori_tolerance=np.radians(1.0),
                )
                if q is not None:
                    reachable = True
                    method = "exact"
                elif ori_tolerance is not None:
                    # 放宽姿态容差（支持标量或分轴 (rx°, ry°, rz°)）
                    if hasattr(ori_tolerance, "__len__") and len(ori_tolerance) == 3:
                        ori_tol_rad = np.radians(ori_tolerance)
                        label = f"relaxed(rx±{ori_tolerance[0]:.0f}°,ry±{ori_tolerance[1]:.0f}°,rz±{ori_tolerance[2]:.0f}°)"
                    else:
                        ori_tol_rad = np.radians(float(ori_tolerance))
                        label = f"relaxed(±{ori_tolerance:.0f}°)"
                    q = ik_solver.solve(
                        target_pose,
                        current,
                        pos_tolerance=0.001,
                        ori_tolerance=ori_tol_rad,
                    )
                    if q is not None:
                        reachable = True
                        method = label

            if reachable:
                reachable_count += 1
                # 用成功的关节角作为下一个点的 seed（连续轨迹更容易收敛）
                current = q
            else:
                unreachable_indices.append(i)

            results.append((i, (x, y, z), reachable, method))

        rate = reachable_count / len(targets) if targets else 0
        print(
            f"\n可达性结果: {reachable_count}/{len(targets)} ({rate * 100:.1f}%) 可达"
        )
        if unreachable_indices:
            print(
                f"不可达点索引: {unreachable_indices[:20]}"
                f"{'...' if len(unreachable_indices) > 20 else ''}"
            )

        return {
            "total": len(targets),
            "reachable": reachable_count,
            "unreachable": len(targets) - reachable_count,
            "reachable_rate": rate,
            "results": results,
            "unreachable_indices": unreachable_indices,
        }

    def find_reachable_placement(
        self,
        shape_offsets,
        orientation=None,
        search_region=None,
        z_fixed=None,
        grid_step=0.02,
        ori_tolerance=None,
        strategy="center_first",
        prep_z=None,
        refine=False,
        max_candidates: int = 5,
    ):
        """在 XY 平面四边形区域内搜索全部可达的形状放置位置

        算法：
          1. 在 search_region 定义的四边形内按 grid_step 生成候选中心点
          2. 对每个候选中心，将 shape_offsets 平移到该中心
          3. 逐个检查可达性，任何一个点不可达就立即中断（early exit）
          4. 收集前 max_candidates 个全部可达的候选，选可操作度最高的返回

        参数:
            shape_offsets: 形状点相对于中心的偏移列表，每个元素为 (dx, dy, dz)
                          例如心形 8 个点: [(0, 0.03, 0), (0.02, 0.02, 0), ...]
            orientation: 姿态，支持三种格式:
                         - 单个姿态 (rx, ry, rz) 或 LbotEuler — 所有点共用
                         - 姿态列表 [(rx,ry,rz), ...] — 每个点独立姿态（长度须等于 shape_offsets）
                         - None — 默认 (0,0,0)
            search_region: 搜索四边形，格式为 dict:
                          {'x_min': float, 'x_max': float,
                           'y_min': float, 'y_max': float}
                          默认: x=[0.20, 0.50], y=[-0.20, 0.20]
            z_fixed: 固定 Z 高度（米），None 时使用 shape_offsets 中的 dz
            grid_step: 网格步长（米），默认 20mm
            ori_tolerance: 姿态容差（度），None=严格匹配
            strategy: 搜索策略
                     "center_first" — 从区域中心向外螺旋搜索（优先找最中心的位置）
                     "grid" — 简单网格遍历
            prep_z: 预备点Z高度（米）。设置后，搜索阶段会同时为每个放置点
                    计算预备点（同XY、Z=prep_z）的关节角，确保预备点和放置点
                    的关节构型兼容。返回结果中包含 'prep_joints' 字段。
            max_candidates: 最多收集多少个可达候选再做可操作度比较，默认 5。
                           设为 1 则退化为原来的"找到第一个就返回"行为。

        返回:
            dict: {
                'found': bool,          # 是否找到
                'center': (cx, cy, cz), # 可达中心坐标
                'points': [(x,y,z),...], # 实际目标点坐标列表
                'joints': [q1, q2, ...], # 每个点对应的关节角解（放置点）
                'prep_joints': [q1, q2, ...],  # 每个点对应的预备点关节角解（仅当 prep_z 设置时）
                'tested': int,           # 测试过的候选中心数
            }
            找不到时 found=False, 其余字段为 None
        """
        n_shape = len(shape_offsets)

        # 解析姿态 — 支持单个或每个点独立
        if orientation is None:
            orientations = [(0.0, 0.0, 0.0)] * n_shape
        elif (
            isinstance(orientation, list)
            and len(orientation) == n_shape
            and not isinstance(orientation[0], (int, float))
        ):
            # 每个点独立姿态: [(rx,ry,rz), ...]
            orientations = [
                (float(o[0]), float(o[1]), float(o[2])) for o in orientation
            ]
        elif isinstance(orientation, LbotEuler):
            orientations = [(orientation.x, orientation.y, orientation.z)] * n_shape
        else:
            rx, ry, rz = (
                float(orientation[0]),
                float(orientation[1]),
                float(orientation[2]),
            )
            orientations = [(rx, ry, rz)] * n_shape

        # 搜索区域默认值
        if search_region is None:
            search_region = {
                "x_min": 0.10,
                "x_max": 0.40,
                "y_min": -0.30,
                "y_max": 0.30,
            }

        x_min = search_region["x_min"]
        x_max = search_region["x_max"]
        y_min = search_region["y_min"]
        y_max = search_region["y_max"]

        # 生成候选中心点
        xs = np.arange(x_min, x_max + grid_step * 0.5, grid_step)
        ys = np.arange(y_min, y_max + grid_step * 0.5, grid_step)

        # 预过滤：排除任何偏移点超出工作空间的候选中心（纯算术，瞬间完成）
        max_reach = WorkspaceConfig.MAX_REACH
        offsets_arr = np.array(shape_offsets, dtype=float)
        raw_candidates = [(x, y) for x in xs for y in ys]
        candidates = []
        for cx, cy in raw_candidates:
            pz_val = z_fixed if z_fixed is not None else 0.0
            pts = np.column_stack(
                [
                    offsets_arr[:, 0] + cx,
                    offsets_arr[:, 1] + cy,
                    np.full(len(offsets_arr), pz_val),
                ]
            )
            dists = np.linalg.norm(pts, axis=1)
            if np.all(dists <= max_reach):
                candidates.append((cx, cy))

        if strategy == "center_first":
            cx_mid = (x_min + x_max) / 2
            cy_mid = (y_min + y_max) / 2
            candidates.sort(key=lambda t: (t[0] - cx_mid) ** 2 + (t[1] - cy_mid) ** 2)

        # 获取当前关节角作为初始 seed
        current = self.get_current_joints()
        if current is None:
            current = np.zeros(NUM_JOINTS)

        fk_func = self.make_fk_func()

        n_points = len(shape_offsets)
        n_raw = len(raw_candidates)
        print(
            f"\n=== 搜索可达放置位置: {n_points} 个点, "
            f"{len(candidates)} 个候选中心（预过滤掉 {n_raw - len(candidates)} 个超限） ==="
        )
        print(
            f"搜索区域: x=[{x_min:.3f}, {x_max:.3f}], "
            f"y=[{y_min:.3f}, {y_max:.3f}], 步长={grid_step * 1000:.0f}mm"
        )
        # 打印姿态信息
        unique_oris = set(orientations)
        if len(unique_oris) == 1:
            o = orientations[0]
            print(f"统一姿态: ({o[0]:.3f}, {o[1]:.3f}, {o[2]:.3f}) rad")
        else:
            print(
                f"每点独立姿态: rz 范围 [{min(o[2] for o in orientations):.3f}, "
                f"{max(o[2] for o in orientations):.3f}] rad"
            )

        ori_tol_rad = np.radians(ori_tolerance) if ori_tolerance else np.radians(1.0)

        # --- 单线程顺序搜索（C 库 FK 非线程安全） ---
        try:
            from tqdm import tqdm

            _has_tqdm = True
        except ImportError:
            _has_tqdm = False

        # 跟踪最佳部分结果（用于失败诊断）
        best_partial = {"solved": 0, "center": None, "fail_idx": 0}

        ik_solver = WeightedIK(fk_func)
        print(f"单线程顺序搜索 + solve_fast + FK验证...")

        pbar = (
            tqdm(total=len(candidates), desc="搜索可达位置", unit="点", ncols=80)
            if _has_tqdm
            else None
        )

        found_result = None
        reachable_candidates = []  # 收集可达候选，选可操作度最高的
        for ci, (cx, cy) in enumerate(candidates):
            if pbar:
                pbar.update(1)

            # 已收集足够候选，提前退出
            if len(reachable_candidates) >= max_candidates:
                break

            joints_list = []
            prep_joints_list = []
            points_list = []
            seed = current.copy()
            all_ok = True

            for i, offset in enumerate(shape_offsets):
                dx, dy, dz = float(offset[0]), float(offset[1]), float(offset[2])
                px, py = cx + dx, cy + dy
                pz = z_fixed if z_fixed is not None else dz

                ori_i = orientations[i]
                target_pose = np.array([px, py, pz, ori_i[0], ori_i[1], ori_i[2]])
                q = ik_solver.solve_fast(
                    target_pose,
                    seed,
                    max_iter=80,
                    pos_tolerance=0.002,
                    ori_tolerance=ori_tol_rad,
                )
                if q is None:
                    if i > best_partial["solved"]:
                        best_partial["solved"] = i
                        best_partial["center"] = (cx, cy)
                        best_partial["fail_idx"] = i
                        best_partial["fail_point"] = (px, py, pz)
                    all_ok = False
                    break

                # FK 验证：确保 IK 解的实际位置偏差 < 3mm
                fk_pose = fk_func(q)
                if fk_pose is None:
                    all_ok = False
                    break
                fk_pos_err = np.sqrt(
                    (fk_pose[0] - px) ** 2
                    + (fk_pose[1] - py) ** 2
                    + (fk_pose[2] - pz) ** 2
                )
                if fk_pos_err > 0.003:  # 3mm
                    if i > best_partial["solved"]:
                        best_partial["solved"] = i
                        best_partial["center"] = (cx, cy)
                        best_partial["fail_idx"] = i
                        best_partial["fail_point"] = (px, py, pz)
                    all_ok = False
                    break

                # 预备点关节角：同XY、Z=prep_z，用放置点关节角作为seed
                if prep_z is not None:
                    prep_pose = np.array([px, py, prep_z, ori_i[0], ori_i[1], ori_i[2]])
                    q_prep = ik_solver.solve_fast(
                        prep_pose,
                        q,
                        max_iter=80,
                        pos_tolerance=0.002,
                        ori_tolerance=ori_tol_rad,
                    )
                    if q_prep is None:
                        all_ok = False
                        break
                    # FK 验证预备点
                    fk_prep = fk_func(q_prep)
                    if fk_prep is None:
                        all_ok = False
                        break
                    prep_err = np.sqrt(
                        (fk_prep[0] - px) ** 2
                        + (fk_prep[1] - py) ** 2
                        + (fk_prep[2] - prep_z) ** 2
                    )
                    if prep_err > 0.005:  # 5mm（预备点容差稍宽）
                        all_ok = False
                        break
                    prep_joints_list.append(q_prep.copy())

                joints_list.append(q.copy())
                points_list.append((px, py, pz))
                seed = q

            if all_ok and len(joints_list) == n_points:
                # 计算该候选的可操作度分数：取所有放置点关节解的最小可操作度
                manip_score = min(ik_solver.get_manipulability(q) for q in joints_list)
                candidate_result = {
                    "center": (cx, cy, z_fixed if z_fixed is not None else 0.0),
                    "points": points_list,
                    "joints": joints_list,
                    "prep_joints": prep_joints_list if prep_z is not None else None,
                    "tested": ci + 1,
                    "manipulability": manip_score,
                }
                reachable_candidates.append(candidate_result)
                print(
                    f"  候选 #{len(reachable_candidates)}: 中心=({cx:.3f}, {cy:.3f}), "
                    f"可操作度={manip_score:.4f}"
                )

        # 从收集到的可达候选中选可操作度最高的
        if reachable_candidates:
            found_result = max(reachable_candidates, key=lambda r: r["manipulability"])
            if len(reachable_candidates) > 1:
                print(
                    f"\n从 {len(reachable_candidates)} 个可达候选中选择可操作度最高的: "
                    f"中心=({found_result['center'][0]:.3f}, {found_result['center'][1]:.3f}), "
                    f"可操作度={found_result['manipulability']:.4f}"
                )

        if pbar:
            if found_result:
                remaining = len(candidates) - pbar.n
                if remaining > 0:
                    pbar.update(remaining)
            pbar.close()

        if found_result is not None:
            r = found_result
            print(
                f"✓ 找到可达位置! 中心=({r['center'][0]:.3f}, {r['center'][1]:.3f}), "
                f"测试了 {r['tested']} 个候选"
            )

            # --- IK 精细化：用 solve() 收紧每个点的位置精度 ---
            if refine:
                print(f"\n--- IK 精细化 (solve, pos_tol=0.5mm) ---")
                refined_joints = []
                refined_prep = []
                for i, (q_fast, (tx, ty, tz)) in enumerate(
                    zip(r["joints"], r["points"])
                ):
                    ori_i = orientations[i]
                    target_pose = np.array([tx, ty, tz, ori_i[0], ori_i[1], ori_i[2]])

                    # 精细化放置点
                    q_ref = ik_solver.solve(
                        target_pose,
                        q_fast,
                        pos_tolerance=0.0005,
                        ori_tolerance=ori_tol_rad,
                        max_iter=200,
                    )
                    if q_ref is not None:
                        # FK 验证精细化结果确实更好
                        fk_ref = fk_func(q_ref)
                        fk_fast = fk_func(q_fast)
                        if fk_ref is not None and fk_fast is not None:
                            err_ref = np.linalg.norm(fk_ref[:3] - target_pose[:3])
                            err_fast = np.linalg.norm(fk_fast[:3] - target_pose[:3])
                            if err_ref < err_fast:
                                refined_joints.append(q_ref)
                                print(
                                    f"  点{i:2d}: {err_fast * 1000:.2f}mm → {err_ref * 1000:.2f}mm ✓"
                                )
                            else:
                                refined_joints.append(q_fast)
                                print(
                                    f"  点{i:2d}: 保持原解 {err_fast * 1000:.2f}mm (精细化={err_ref * 1000:.2f}mm)"
                                )
                        else:
                            refined_joints.append(q_fast)
                            print(f"  点{i:2d}: FK失败，保持原解")
                    else:
                        refined_joints.append(q_fast)
                        print(f"  点{i:2d}: solve()未收敛，保持原解")

                    # 精细化预备点
                    if r.get("prep_joints") and i < len(r["prep_joints"]):
                        q_prep_fast = r["prep_joints"][i]
                        prep_pose = np.array(
                            [tx, ty, prep_z, ori_i[0], ori_i[1], ori_i[2]]
                        )
                        q_prep_ref = ik_solver.solve(
                            prep_pose,
                            q_prep_fast,
                            pos_tolerance=0.0005,
                            ori_tolerance=ori_tol_rad,
                            max_iter=200,
                        )
                        if q_prep_ref is not None:
                            fk_pr = fk_func(q_prep_ref)
                            fk_pf = fk_func(q_prep_fast)
                            if fk_pr is not None and fk_pf is not None:
                                err_pr = np.linalg.norm(fk_pr[:3] - prep_pose[:3])
                                err_pf = np.linalg.norm(fk_pf[:3] - prep_pose[:3])
                                if err_pr < err_pf:
                                    refined_prep.append(q_prep_ref)
                                else:
                                    refined_prep.append(q_prep_fast)
                            else:
                                refined_prep.append(q_prep_fast)
                        else:
                            refined_prep.append(q_prep_fast)

                r["joints"] = refined_joints
                if r.get("prep_joints"):
                    r["prep_joints"] = refined_prep
            else:
                print("\n--- 跳过 IK 精细化 (未启用 --ik-refine) ---")

            # FK 验证所有点的实际位置精度
            fk_points = []
            print(f"\n--- FK 验证放置点精度 ---")
            for i, (q, (tx, ty, tz)) in enumerate(zip(r["joints"], r["points"])):
                fk_result = self.robot.compute_forward_kinematics(
                    self.arm_enum, list(q)
                )
                if fk_result:
                    pos, _ = fk_result
                    ax, ay, az = pos.x, pos.y, pos.z
                    err_x = (ax - tx) * 1000
                    err_y = (ay - ty) * 1000
                    err = np.sqrt(err_x**2 + err_y**2)
                    fk_points.append((ax, ay, az))
                    print(
                        f"  点{i:2d}: 目标({tx:.4f},{ty:.4f}) FK({ax:.4f},{ay:.4f}) "
                        f"偏差=({err_x:+.1f},{err_y:+.1f})mm 总={err:.1f}mm"
                    )
                else:
                    fk_points.append((tx, ty, tz))
                    print(f"  点{i:2d}: FK失败，使用目标坐标")

            # 打印 FK 验证后的实际间距
            print(f"\n--- FK 验证后实际间距 ---")
            for i in range(len(fk_points)):
                j = (i + 1) % len(fk_points)
                d = (
                    np.sqrt(
                        (fk_points[i][0] - fk_points[j][0]) ** 2
                        + (fk_points[i][1] - fk_points[j][1]) ** 2
                    )
                    * 1000
                )
                print(f"  点{i}→点{j}: {d:.1f}mm")

            return {
                "found": True,
                "center": r["center"],
                "points": r["points"],
                "joints": r["joints"],
                "prep_joints": r.get("prep_joints"),
                "fk_points": fk_points,
                "tested": r["tested"],
                "manipulability": r.get("manipulability", 0.0),
            }

        # 诊断信息
        bp = best_partial
        print(
            f"\n✗ 在搜索区域内未找到全部可达的放置位置 "
            f"(共测试 {len(candidates)} 个候选)"
        )
        if bp["center"] is not None:
            print(
                f"  最佳候选: 中心=({bp['center'][0]:.3f}, {bp['center'][1]:.3f}), "
                f"成功 {bp['solved']}/{n_points} 个点, "
                f"第 {bp['fail_idx'] + 1} 个点失败"
            )
            if "fail_point" in bp:
                fp = bp["fail_point"]
                print(f"  失败点坐标: ({fp[0]:.3f}, {fp[1]:.3f}, {fp[2]:.3f})")
            print(
                f"  建议: 缩小心形(--heart-scale)、放宽容差(--ori-tolerance)、"
                f"调整搜索区域或Z高度"
            )
        return {
            "found": False,
            "center": None,
            "points": None,
            "joints": None,
            "tested": len(candidates),
            "best_partial": bp,
        }

    @staticmethod
    def make_heart_offsets(scale=0.18, num_points=12):
        """生成心形点的相对偏移 (dx, dy, 0) — 等弧长采样"""
        # 1) 密集采样心形曲线
        N_dense = 4000
        t_dense = np.linspace(0, 2 * np.pi, N_dense, endpoint=False)
        raw_xs = 16 * np.sin(t_dense) ** 3
        raw_ys = (
            13 * np.cos(t_dense)
            - 5 * np.cos(2 * t_dense)
            - 2 * np.cos(3 * t_dense)
            - np.cos(4 * t_dense)
        )

        # 2) 计算累积弧长
        dxs = np.diff(raw_xs)
        dys = np.diff(raw_ys)
        seg_lens = np.sqrt(dxs**2 + dys**2)
        arc = np.zeros(N_dense)
        arc[1:] = np.cumsum(seg_lens)
        total_len = arc[-1]

        # 3) 等弧长插值取 num_points 个点
        target_arcs = np.linspace(0, total_len, num_points, endpoint=False)
        offsets = []
        for s in target_arcs:
            idx = np.searchsorted(arc, s, side="right") - 1
            idx = max(0, min(idx, N_dense - 2))
            frac = (s - arc[idx]) / max(seg_lens[idx], 1e-12)
            rx = raw_xs[idx] + frac * (raw_xs[idx + 1] - raw_xs[idx])
            ry = raw_ys[idx] + frac * (raw_ys[idx + 1] - raw_ys[idx])
            # 机器人坐标系: X=前方(远离机体), Y=左右(正=左)
            # rz≈90°时草莓长轴沿Y, 心形上下也映射到Y轴
            # 尖端朝 Y- (右侧/远离身体/朝观众), 两瓣朝 Y+ (左侧/靠近身体)
            dx = rx / 17.0 * scale  # 心形左右 → X轴(前后)
            dy = ry / 17.0 * scale  # 心形上下 → Y轴, 尖端(raw_y=-17)→Y-
            offsets.append((dx, dy, 0.0))
        return offsets
