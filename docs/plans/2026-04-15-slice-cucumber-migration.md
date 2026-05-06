# Slice Cucumber Migration Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 把外部 `sdk_bundle/example` 下的切黄瓜相关脚本整体迁移到 `dexbot_high_layer/dexbot_high_layer/slice_cucumber/`，并通过统一的 `slice_cucumber_*` CLI 入口暴露。

**Architecture:** 新建 `slice_cucumber` 子包承载迁入脚本与兼容辅助文件；所有脚本统一改为复用当前工作区可用的 xCore SDK 导入逻辑，而不是依赖外部 `Release/...` 目录结构。`setup.py` 统一注册带前缀的 `console_scripts`，最终通过构建和 `--help` 冒烟验证每个入口。

**Tech Stack:** Python, ROS 2 `ament_python`, `setuptools`, xCore SDK via `dexbot_bottom_layer`

---

### Task 1: 建立 `slice_cucumber` 子包骨架

**Files:**
- Create: `src/dexbot_high_layer/dexbot_high_layer/slice_cucumber/__init__.py`
- Create: `src/dexbot_high_layer/dexbot_high_layer/slice_cucumber/setup_path.py`
- Create: `src/dexbot_high_layer/dexbot_high_layer/slice_cucumber/log.py`
- Create: `src/dexbot_high_layer/dexbot_high_layer/slice_cucumber/sdk_support.py`

**Step 1: 写最小兼容辅助层**

- `setup_path.py` 保留为兼容 shim，不再修改 `sys.path`
- `log.py` 保留 `print_log()` / `print_separator()`
- `sdk_support.py` 提供统一的 `xCoreSDK_python` 导入和网络辅助函数

**Step 2: 检查包内导入路径**

Run: `python3 -m py_compile src/dexbot_high_layer/dexbot_high_layer/slice_cucumber/*.py`

Expected: 无语法错误

### Task 2: 迁移切片循环脚本

**Files:**
- Create: `src/dexbot_high_layer/dexbot_high_layer/slice_cucumber/slice_cycle_continuous_anchor_impedance.py`
- Modify: `src/dexbot_high_layer/dexbot_high_layer/xcore_slice_cycle_rt.py`

**Step 1: 迁移现有 RT 连续切片逻辑**

- 把当前 `xcore_slice_cycle_rt.py` 主体移动到 `slice_cucumber/slice_cycle_continuous_anchor_impedance.py`
- 改为从 `slice_cucumber.sdk_support` 导入 SDK

**Step 2: 保留兼容包装器**

- 让旧的 `xcore_slice_cycle_rt.py` 只转发到新模块，避免旧路径突然失效

**Step 3: 验证模块导入**

Run: `python3 -m py_compile src/dexbot_high_layer/dexbot_high_layer/slice_cucumber/slice_cycle_continuous_anchor_impedance.py src/dexbot_high_layer/dexbot_high_layer/xcore_slice_cycle_rt.py`

Expected: 无语法错误

### Task 3: 迁移其余 4 个脚本

**Files:**
- Create: `src/dexbot_high_layer/dexbot_high_layer/slice_cucumber/drag_hybrid_record.py`
- Create: `src/dexbot_high_layer/dexbot_high_layer/slice_cucumber/reset_cut_and_home.py`
- Create: `src/dexbot_high_layer/dexbot_high_layer/slice_cucumber/replay_joint_keyframes.py`
- Create: `src/dexbot_high_layer/dexbot_high_layer/slice_cucumber/direct_step_rt_shell.py`

**Step 1: 最小改动迁移源文件**

- 保留原文件名和主流程
- 移除对外部 `setup_path.py` / `Release.*` 的依赖
- 统一改为包内相对导入或 `sdk_support` 导入

**Step 2: 做基本语法检查**

Run: `python3 -m py_compile src/dexbot_high_layer/dexbot_high_layer/slice_cucumber/*.py`

Expected: 无语法错误

### Task 4: 注册 CLI 入口

**Files:**
- Modify: `src/dexbot_high_layer/setup.py`

**Step 1: 添加统一前缀入口**

- `slice_cucumber_slice_cycle_continuous_anchor_impedance`
- `slice_cucumber_drag_hybrid_record`
- `slice_cucumber_reset_cut_and_home`
- `slice_cucumber_replay_joint_keyframes`
- `slice_cucumber_direct_step_rt_shell`

**Step 2: 保留已有入口兼容性**

- 继续保留 `pick_place_action_client`
- 临时保留 `xcore_slice_cycle_rt`

### Task 5: 构建与冒烟验证

**Files:**
- Modify: none

**Step 1: 构建包**

Run: `bash -lc 'source /opt/ros/humble/setup.bash && cd /home/yishui/Yiping/dexbot_ros2_ws && colcon build --packages-select dexbot_high_layer --symlink-install'`

Expected: `dexbot_high_layer` 构建成功

**Step 2: 验证 CLI 入口**

Run:
- `ros2 run dexbot_high_layer slice_cucumber_slice_cycle_continuous_anchor_impedance --help`
- `ros2 run dexbot_high_layer slice_cucumber_drag_hybrid_record --help`
- `ros2 run dexbot_high_layer slice_cucumber_reset_cut_and_home --help`
- `ros2 run dexbot_high_layer slice_cucumber_replay_joint_keyframes --help`
- `ros2 run dexbot_high_layer slice_cucumber_direct_step_rt_shell --help`

Expected: 每个入口都能正常打印帮助信息

