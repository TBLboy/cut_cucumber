# 法兰动作编辑器

一键采集、处理、回放机械臂拟人复合动作。

## 快速开始

### 1. 一体化采集 + 处理

```bash
python3 motion_editor_demo.py --name "pick_tofu" --hz 80
```

**交互流程：**
1. 按 Enter 启动拖动模式
2. 缓冲 1 秒
3. 开始采样，拖动机械臂执行动作
4. 输入 `q` 停止记录

**输出文件：**
- `pick_tofu_YYYYMMDD_HHMMSS_raw.yaml` — 原始采样
- `pick_tofu_YYYYMMDD_HHMMSS_processed.yaml` — 平滑后绝对轨迹
- `pick_tofu_YYYYMMDD_HHMMSS_delta.yaml` — 可回放的增量轨迹 ✓

**参数：**
- `--name` — 动作名称（默认 motion）
- `--hz` — 采样频率（默认 80 Hz）
- `--output` — 输出目录（默认 `./recordings`）
- `--robot-ip` — 机器人 IP（默认 192.168.2.160）
- `--local-ip` — 本机 IP（默认 192.168.2.100）

### 2. 回放动作

```bash
python3 replay_flange_motion.py ./recordings/pick_tofu_YYYYMMDD_HHMMSS_delta.yaml --speed 0.5
```

**回放流程：**
1. 读取增量轨迹
2. 获取当前法兰位姿
3. 计算绝对轨迹
4. 执行 RT 笛卡尔路径

**参数：**
- `--speed` — 速度缩放 [0, 1]（默认 0.5）
- `--duration` — 总执行时间秒数（0=自动）
- `--max-linear-vel` — 最大线速度 m/s（默认 0.03）
- `--max-angular-vel` — 最大角速度 rad/s（默认 0.35）
- `--robot-ip` — 机器人 IP
- `--local-ip` — 本机 IP

## 测试回放（不执行动作）

```bash
python3 test_replay_motion.py ./recordings/pick_tofu_YYYYMMDD_HHMMSS_delta.yaml --test-only
```

## 环境

```bash
pip3 install pyyaml numpy scipy
```

**运行前**：停止对应臂的 xcore 控制节点，再执行采集/回放脚本（直连 SDK）。
