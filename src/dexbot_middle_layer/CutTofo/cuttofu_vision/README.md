# cuttofu_vision

CutTofo 感知层：与 `cuttofo_orchestrator`、`cuttofu_skills` 平级，负责相机 + SAM3 + 位姿估计。

## 话题（规范名）

| 话题 | 方向 | 说明 |
|------|------|------|
| `/cuttofu/vision/text_prompt` | 订阅（SAM3） | 全局单话题；skill 发布英文 prompt |
| `/cuttofu/perception/detected_objects` | 发布 | SAM3 分割结果 |
| `/cuttofu/perception/objects_with_pose` | 发布 | 位姿结果；skill 订阅 |

## 启动

```bash
ros2 launch cuttofu_vision vision_bringup.launch.py
```

常用参数：

- `enable_realsense:=true|false` — 是否在本 launch 内起 RealSense
- `calibration_file:=<yaml>` — 手眼标定覆盖（默认 `CutTofo/config/calibration_result_right.yaml`）
- `model_path:=<dir>` — 覆盖 YAML；须为 **HuggingFace 本地目录**（含 `config.json`），不是单独的 `sam3.pt`；默认见 `config/vision_params.yaml`
- `use_legacy_topics:=true` — 同时转发到 `/objects_with_pose`、`/detected_objects`、`/sam3/text_prompt`

## Skill 发 prompt

使用 `cuttofo_skill_common.perception.VisionPromptClient`：

```python
client = VisionPromptClient(node)
client.publish_prompt("wooden cleaver handle")
```

编排层不发 prompt；需要换识别目标的 skill 在锁位姿前自行发布。

## 调试显示

`vision_bringup` 默认启动 `dexbot_toolbox/camera_viewer_node`（彩色 + SAM3 + 位姿叠加）。关闭：`show_camera_display:=false`。

```bash
ros2 topic echo /cuttofu/perception/objects_with_pose --once
```

## 依赖

节点实现仍在 `dexbot_middle_layer`（`sam3_detector_node`、`pose_estimator_node`），本包提供 launch、配置与话题约定。
