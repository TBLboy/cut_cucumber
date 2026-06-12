from __future__ import annotations

import importlib
import os
import socket
import subprocess
import sys


# 机器人默认 IP 的单一真相源：优先读环境变量 DEXBOT_ROBOT_IP，fallback 192.168.2.84。
# 集中修改请见 config/robot_defaults.env。所有 slice_cucumber 脚本都引用这个常量，
# 避免在每个 argparse default 里重复硬编码 IP。
DEFAULT_ROBOT_IP = os.environ.get("DEXBOT_ROBOT_IP", "192.168.2.160")
DEFAULT_LOCAL_IP = os.environ.get("DEXBOT_LOCAL_IP", "192.168.2.100")


def _locate_lbot_robot_xcore() -> str:
    here = os.path.abspath(__file__)
    candidates: list[str] = []

    for marker in (os.sep + "build" + os.sep, os.sep + "install" + os.sep):
        if marker in here:
            ws_root = here.split(marker, 1)[0]
            candidates.append(
                os.path.join(
                    ws_root,
                    "src",
                    "dexbot_bottom_layer",
                    "dexbot_bottom_layer",
                    "lbot_catch",
                    "arm_api",
                    "Python",
                    "lbot",
                    "lbot_robot_xcore.py",
                )
            )

    cur = os.path.dirname(here)
    for _ in range(8):
        candidates.append(
            os.path.join(
                cur,
                "dexbot_bottom_layer",
                "dexbot_bottom_layer",
                "lbot_catch",
                "arm_api",
                "Python",
                "lbot",
                "lbot_robot_xcore.py",
            )
        )
        candidates.append(
            os.path.join(
                cur,
                "src",
                "dexbot_bottom_layer",
                "dexbot_bottom_layer",
                "lbot_catch",
                "arm_api",
                "Python",
                "lbot",
                "lbot_robot_xcore.py",
            )
        )
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent

    for cand in candidates:
        if os.path.isfile(cand):
            return cand
    raise FileNotFoundError("未找到 lbot_robot_xcore.py")


def import_xcore_sdk():
    module_path = _locate_lbot_robot_xcore()
    python_root = os.path.dirname(os.path.dirname(module_path))
    if python_root not in sys.path:
        sys.path.insert(0, python_root)
    mod = importlib.import_module("lbot.lbot_robot_xcore")
    helper = mod.XCoreLbotRobot()
    return helper._import_xcore()  # noqa: SLF001


xCoreSDK_python = import_xcore_sdk()


def guess_local_ipv4_for_remote(remote_ip: str) -> str:
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.connect((remote_ip, 7))
        out = sock.getsockname()[0]
    finally:
        sock.close()
    if not out or out == "0.0.0.0":
        raise RuntimeError("无法得到有效本机 IPv4")
    return out


def resolve_local_ip_for_rt(robot_ip: str, user_local: str) -> str:
    local_ip = (user_local or "").strip()
    if local_ip:
        return local_ip
    guessed = guess_local_ipv4_for_remote(robot_ip)
    print(f"[net] --local-ip 未指定，自动探测本机源地址（供 RT/UDP）: {guessed}")
    return guessed


def print_network_connect_help(robot_ip: str, local_ip: str) -> None:
    print("\n=== SDK「网络连接错误」排查（ping 通仍可能失败）===")
    print("- SDK 使用独立 TCP/控制通道，与 ICMP ping 无关。")
    print(f"- 控制器 IP: {robot_ip}；当前 --local-ip: {local_ip!r}")
    print("- 实时模式还需绑定 UDP：请使用与 `ip route get <控制器IP>` 中 src 一致的本机 IPv4。")
    try:
        result = subprocess.run(
            ["ip", "route", "get", robot_ip],
            capture_output=True,
            text=True,
            timeout=2,
        )
        if result.stdout.strip():
            print("- 路由:", result.stdout.strip().replace("\n", " "))
    except Exception:
        pass


def create_robot(robot_cls, robot_ip: str, local_ip: str):
    lip = (local_ip or "").strip()
    if not lip:
        raise RuntimeError("local_ip 为空（RT/UDP 必须可绑定）")

    def _one(ip: str):
        return robot_cls(robot_ip, ip)

    try:
        return _one(lip)
    except Exception as first_error:
        print(f"[net] 连接失败 local_ip={lip!r}: {first_error}")
        try:
            guessed = guess_local_ipv4_for_remote(robot_ip)
            if guessed != lip:
                print(f"[net] 尝试使用自动探测的本机地址: {guessed!r}")
                return _one(guessed)
        except Exception:
            pass
        print_network_connect_help(robot_ip, lip)
        raise


def connect_robot(robot_ip: str, local_ip: str, robot_class: str):
    robot_cls = getattr(xCoreSDK_python, robot_class, None)
    if robot_cls is None:
        raise RuntimeError(f"SDK 中无 robot class: {robot_class}")
    return create_robot(robot_cls, robot_ip, local_ip)

