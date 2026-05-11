import threading

from rclpy.node import Node
from std_srvs.srv import Trigger, SetBool
from std_msgs.msg import String


class CalibrationClient:
    def __init__(self, node: Node):
        self._node = node

        self._start_cli = node.create_client(Trigger, "/calibration/start_calibration")
        self._stop_cli = node.create_client(Trigger, "/calibration/stop_calibration")
        self._record_cli = node.create_client(Trigger, "/calibration/record_sample")
        self._delete_cli = node.create_client(Trigger, "/calibration/delete_last_sample")
        self._compute_cli = node.create_client(Trigger, "/calibration/compute_calibration")
        self._auto_cli = node.create_client(Trigger, "/calibration/auto_calibrate")
        self._drag_cli = node.create_client(SetBool, "/calibration/enable_drag")
        self._status_sub = node.create_subscription(
            String, "/calibration/status", self._on_status, 10
        )

        self._latest_status = ""
        self._result_data: dict | None = None
        self._result_raw = ""

    def _on_status(self, msg: String):
        self._latest_status = msg.data
        try:
            import yaml
            data = yaml.safe_load(msg.data)
            if isinstance(data, dict) and ("rmse" in data or "pos_rmse" in data or "T_base_cam" in data):
                self._result_data = data
        except Exception:
            pass

    def _call_trigger(self, client, timeout: float = 10.0) -> bool:
        if not client.wait_for_service(timeout_sec=2.0):
            return False
        req = Trigger.Request()
        future = client.call_async(req)
        event = threading.Event()
        result_holder = [False]

        def _on_done(fut):
            try:
                result_holder[0] = fut.result().success
            except Exception:
                result_holder[0] = False
            event.set()

        future.add_done_callback(_on_done)
        event.wait(timeout=timeout)
        return result_holder[0]

    def start_calibration(self) -> bool:
        return self._call_trigger(self._start_cli)

    def stop_calibration(self) -> bool:
        return self._call_trigger(self._stop_cli)

    def record_sample(self) -> bool:
        return self._call_trigger(self._record_cli, timeout=10.0)

    def delete_last(self) -> bool:
        return self._call_trigger(self._delete_cli)

    def compute_calibration(self) -> bool:
        return self._call_trigger(self._compute_cli, timeout=60.0)

    def auto_calibrate(self) -> bool:
        return self._call_trigger(self._auto_cli, timeout=600.0)

    def set_drag_mode(self, enable: bool) -> bool:
        if not self._drag_cli.wait_for_service(timeout_sec=2.0):
            return False
        req = SetBool.Request(data=enable)
        future = self._drag_cli.call_async(req)
        event = threading.Event()
        result_holder = [False]

        def _on_done(fut):
            try:
                result_holder[0] = fut.result().success
            except Exception:
                result_holder[0] = False
            event.set()

        future.add_done_callback(_on_done)
        event.wait(timeout=5.0)
        return result_holder[0]

    @property
    def status(self) -> str:
        return self._latest_status

    @property
    def result(self) -> dict | None:
        return self._result_data