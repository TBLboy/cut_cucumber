#!/usr/bin/env python3
"""把外部 keyframe（仅含关节角 q）导入到 GUI 的 arm bank。

使用场景：
- 从示教/规划工具（poselib / 视频示教 / RL 输出）拿到 ``{"t": "keyframe#N", "q": [j0..j6]}``
  这种"只有 7 关节"的关键帧，希望塞进 ``joint_pose_bank_{side}.json`` 让
  GUI 可以直接 ``MoveJ 到该键`` 或加入序列。

为什么不算 cartesian_pose？
- GUI 的 PTP MoveJ 路径（``arm_goto`` / ``arm_run``）只读 ``joint_positions``，
  cartesian_pose 不需要。导入后立刻可用。
- Servo / RT 路径会读 ``cartesian_pose`` 并要求 ``format == ros_movejoints_pose_v3``、
  ``frame == flangeInBase``，离线 FK 算出来的与 SDK 内部 FK 数值上有差异，硬塞反而
  危险。本脚本写入时把 ``format`` 标成 ``imported_joints_only_v1``，让 Servo 路径
  主动拒绝并提示"请重新 Record"——逼用户 MoveJ 到位后再 Record 一次得到真值。

示例：
  # 单条注入（最常用）
  python3 tools/import_arm_keyframe.py \
      --bank joint_pose_bank_left.json \
      --name start_point \
      --joints '-0.615286,1.528625,1.553938,1.802681,0.046155,0.370290,-0.021820'

  # 从 keyframe JSON 文件批量注入
  python3 tools/import_arm_keyframe.py \
      --bank joint_pose_bank_left.json \
      --from-json keyframes.json
  # keyframes.json 支持以下三种结构之一：
  #   1. 单条 dict:    {"t": "keyframe#1", "q": [...]}
  #   2. 多条 list:    [{"t": "kf1", "q": [...]}, ...]
  #   3. 多条 dict:    {"start_point": {"q": [...]}, "wp1": {"q": [...]}, ...}

  # 从 stdin
  echo '{"t":"start_point","q":[-0.615,1.529,1.554,1.803,0.046,0.370,-0.022]}' \
      | python3 tools/import_arm_keyframe.py --bank joint_pose_bank_left.json --from-stdin
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

NUM_JOINTS = 7

PLACEHOLDER_CARTESIAN = {
    "position": {"x": 0.0, "y": 0.0, "z": 0.0},
    "orientation": {"x": 0.0, "y": 0.0, "z": 0.0, "w": 1.0},
}


def make_record(joints: list[float], note: str | None = None) -> dict:
    if len(joints) != NUM_JOINTS:
        raise ValueError(f"需要 {NUM_JOINTS} 个关节角，得到 {len(joints)}")
    rec: dict = {
        "format": "imported_joints_only_v1",
        "saved_at_unix": float(time.time()),
        "joint_positions": [float(x) for x in joints],
        "cartesian_pose_frame": "flangeInBase",
        "cartesian_pose_semantic": "flange_native",
        "cartesian_pose": json.loads(json.dumps(PLACEHOLDER_CARTESIAN)),
        "_note": (
            "imported by tools/import_arm_keyframe.py; cartesian_pose 是占位值。"
            "若要 servo/RT 使用，请先 MoveJ 到位再用 GUI 'Record from current' 覆盖。"
        ),
    }
    if note:
        rec["_source_note"] = note
    return rec


def load_bank(path: Path) -> dict:
    if not path.exists():
        return {}
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError(f"{path} 不是 JSON object，而是 {type(data).__name__}")
    return {str(k): v for k, v in data.items()}


def save_bank(path: Path, bank: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

    def key_fn(item):
        k = item[0]
        try:
            return (0, int(k))
        except Exception:
            return (1, str(k))

    ordered = {k: bank[k] for k, _ in sorted(bank.items(), key=key_fn)}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(ordered, f, indent=2, ensure_ascii=False)


def parse_joints_str(s: str) -> list[float]:
    parts = [p for p in s.replace("[", "").replace("]", "").split(",") if p.strip()]
    return [float(p) for p in parts]


def collect_kfs_from_obj(obj) -> list[tuple[str, list[float]]]:
    """把任意支持的 JSON 结构解析成 [(name, joints), ...]。"""
    out: list[tuple[str, list[float]]] = []

    def emit(name: str, q):
        if not isinstance(q, list):
            raise ValueError(f"keyframe '{name}' 的 q 不是列表")
        joints = [float(x) for x in q]
        if len(joints) != NUM_JOINTS:
            raise ValueError(f"keyframe '{name}' 长度 {len(joints)} ≠ {NUM_JOINTS}")
        out.append((name, joints))

    if isinstance(obj, dict):
        if "q" in obj:
            name = str(obj.get("t") or obj.get("name") or "imported")
            emit(name, obj["q"])
        else:
            for k, v in obj.items():
                if isinstance(v, dict) and "q" in v:
                    emit(str(k), v["q"])
                elif isinstance(v, list):
                    emit(str(k), v)
                else:
                    raise ValueError(f"key '{k}' 的 value 既不是 dict(q=) 也不是 list")
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            if not isinstance(item, dict) or "q" not in item:
                raise ValueError(f"list[{i}] 不是含 q 字段的 dict")
            name = str(item.get("t") or item.get("name") or f"imported_{i+1}")
            emit(name, item["q"])
    else:
        raise ValueError(f"不支持的顶层结构：{type(obj).__name__}")
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="导入外部 keyframe (q only) 到 arm bank JSON。",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    ap.add_argument("--bank", required=True, help="目标 bank 文件，例如 joint_pose_bank_left.json")
    ap.add_argument("--name", help="单条注入时的键名")
    ap.add_argument("--joints", help="单条注入时的关节角，逗号分隔（rad）")
    ap.add_argument("--from-json", help="批量注入：keyframes.json 文件路径")
    ap.add_argument("--from-stdin", action="store_true", help="从标准输入读 JSON")
    ap.add_argument(
        "--overwrite",
        action="store_true",
        help="同名键已存在时覆盖；默认会拒绝并退出非零",
    )
    ap.add_argument("--dry-run", action="store_true", help="只打印 diff，不真的写文件")
    args = ap.parse_args(argv)

    bank_path = Path(args.bank).expanduser().resolve()

    sources = sum(bool(x) for x in (args.joints, args.from_json, args.from_stdin))
    if sources != 1:
        ap.error("--joints / --from-json / --from-stdin 三选一")

    new_kfs: list[tuple[str, list[float]]]
    if args.joints:
        if not args.name:
            ap.error("--joints 必须配合 --name 使用")
        new_kfs = [(str(args.name), parse_joints_str(args.joints))]
    elif args.from_json:
        with open(args.from_json, encoding="utf-8") as f:
            obj = json.load(f)
        new_kfs = collect_kfs_from_obj(obj)
        if args.name and len(new_kfs) == 1:
            new_kfs = [(str(args.name), new_kfs[0][1])]
    else:
        obj = json.load(sys.stdin)
        new_kfs = collect_kfs_from_obj(obj)
        if args.name and len(new_kfs) == 1:
            new_kfs = [(str(args.name), new_kfs[0][1])]

    bank = load_bank(bank_path)
    print(f"[info] bank file: {bank_path}")
    print(f"[info] existing keys ({len(bank)}): {list(bank.keys())}")

    conflicts = [name for name, _ in new_kfs if name in bank]
    if conflicts and not args.overwrite:
        print(
            f"[error] 这些键已存在，且未带 --overwrite: {conflicts}",
            file=sys.stderr,
        )
        return 2

    for name, joints in new_kfs:
        bank[name] = make_record(joints, note=f"imported via tools/import_arm_keyframe.py")
        j_preview = ", ".join(f"{x:+.4f}" for x in joints)
        print(f"[ok] +{name:<20s} J=[{j_preview}]")

    if args.dry_run:
        print("[dry-run] 不会写入文件")
        return 0

    save_bank(bank_path, bank)
    print(f"[done] wrote {bank_path} (now {len(bank)} keys)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
