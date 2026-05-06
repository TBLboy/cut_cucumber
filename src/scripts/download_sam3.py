#!/usr/bin/env python3
"""
SAM3 模型下载脚本

从 ModelScope 下载 facebook/sam3 模型到本地目录。
Usage:
    python3 download_sam3.py

模型保存路径: ~/Project/models/sam3/
"""

from pathlib import Path

LOCAL_DIR = Path.home() / "Project" / "models" / "sam3"


def main() -> None:
    print(f"开始从 ModelScope 下载 SAM3 模型...")
    print(f"保存路径: {LOCAL_DIR}")

    LOCAL_DIR.mkdir(parents=True, exist_ok=True)
    print(f"目录已创建: {LOCAL_DIR}")

    try:
        from modelscope import snapshot_download

        model_dir = snapshot_download(
            "facebook/sam3",
            local_dir=str(LOCAL_DIR),
        )
        print(f"\n下载成功！模型已保存到: {model_dir}")

    except ImportError:
        print("错误: 未安装 modelscope 库")
        print("请先运行: pip install modelscope")
    except Exception as e:
        print(f"下载出错: {e}")


if __name__ == "__main__":
    main()
