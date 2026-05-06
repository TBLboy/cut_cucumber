# 当前工作记录

**日期**：2026-04-28
**工作内容**：将 cuttofo 工程从 lbot 机械臂迁移到 xCore 机械臂

---

## 任务目标

用户的切豆腐任务从公司自研 lbot 机械臂切换到 xCore 机械臂（luoshi）。需要将原有代码适配到 xCore 平台。

## 已完成

### 1. 探索与调研

- 分析了 lbot API 和 xCore API 的差异
- 确认 xCore SDK 路径
- 确认 xCore 支持 `linear_move_to_pose`（法兰坐标系直线运动）

### 2. 新建切豆腐脚本

- **文件**：`src/cuttofo_xcore/demo_cut_tofu_xcore.py`
- **特点**：
  - 简化版：去掉了 IK 求解、关节约束、轨迹缓存
  - 直接使用 `linear_move_to_pose` 做直线切割
  - 所有切割参数（轴、方向、距离、循环数）均可通过命令行调整
- **通过静态编译检查**

### 3. 更新 README.md

- 替换标题和任务描述
- 保留环境准备和 GUI 启动部分
- 新增 cuttofo_xcore 任务说明和参数表

### 4. 创建文档

- `docs/PROJECT_LOG.md` - 项目进展日志
- `docs/CURRENT_WORK.md` - 当前工作记录（本文档）

## 进行中

暂无

## 下一步工作

1. **实际机械臂测试**：连接 xCore 机械臂运行 `demo_cut_tofu_xcore.py`
2. **参数微调**：根据实际切割效果调整 `--flange-distance`、`--speed` 等参数
3. **功能扩展（如需要）**：
   - 添加起始点 MoveJ 逻辑
   - 添加逐圈深度补偿
   - 支持多轴斜切（如同时沿 x 和 z 下刀）

## 关键文件清单

| 文件 | 说明 |
|------|------|
| `src/cuttofo_xcore/demo_cut_tofu_xcore.py` | 新建 xCore 切豆腐脚本 |
| `README.md` | 更新后的项目说明文档 |
| `docs/PROJECT_LOG.md` | 项目进展日志 |
| `docs/CURRENT_WORK.md` | 当前工作记录 |
