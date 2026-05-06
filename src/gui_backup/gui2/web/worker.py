#!/usr/bin/env python3
"""Per-user WebSocket worker subprocess."""

import sys, json

sys.path.insert(0, "/home/tbl/Project/dexbot_ros2_ws/src/gui")

from services.arm.control import ArmControlService
from services.hand.control import HandControlService
from services.registry import ServiceRegistry

class Worker:
    def __init__(self, arm_ip: str, side: str = "right"):
        self.arm_ip = arm_ip
        self.side = side
        self.registry = ServiceRegistry(start_path=__file__)
        self.arm = ArmControlService(arm_ip=arm_ip, ws_root=self.registry.paths.ws_root)
        self.hand = HandControlService(side=side)

    def send(self, msg: dict) -> None:
        print(json.dumps(msg), flush=True)

    def handle_command(self, cmd: str, params: dict) -> None:
        msg_id = params.get("id")
        if cmd == "arm.call":
            method = params.get("method")
            args = params.get("args", [])
            kwargs = params.get("kwargs", {})
            try:
                result = getattr(self.arm, method)(*args, **kwargs)
                self.send({"type": "response", "id": msg_id, "result": result})
            except Exception as e:
                self.send({"type": "error", "id": msg_id, "error": str(e)})
        elif cmd == "hand.call":
            method = params.get("method")
            args = params.get("args", [])
            kwargs = params.get("kwargs", {})
            try:
                result = getattr(self.hand, method)(*args, **kwargs)
                self.send({"type": "response", "id": msg_id, "result": result})
            except Exception as e:
                self.send({"type": "error", "id": msg_id, "error": str(e)})
        elif cmd == "ping":
            self.send({"type": "pong"})
        else:
            self.send({"type": "error", "error": f"Unknown command: {cmd}"})

    def run(self) -> None:
        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue
            try:
                msg = json.loads(line)
            except json.JSONDecodeError:
                continue
            cmd = msg.get("cmd", "")
            params = msg.get("params", {})
            self.handle_command(cmd, params)

    def shutdown(self) -> None:
        try:
            self.arm.shutdown()
        except Exception:
            pass

if __name__ == "__main__":
    arm_ip = sys.argv[1] if len(sys.argv) > 1 else ""
    side = sys.argv[2] if len(sys.argv) > 2 else "right"
    worker = Worker(arm_ip=arm_ip, side=side)
    try:
        worker.run()
    finally:
        worker.shutdown()
