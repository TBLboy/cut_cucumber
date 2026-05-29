# 切豆腐标定 GUI — 架构设计文档

> 创建日期: 2026-05-09
> 包名: `cuttofo_calibration`
> 目标: 手眼标定 + TCP 标定，支持手动/自动模式，实时相机画面

---

## 1. 目录结构

```
src/dexbot_middle_layer/CutTofo/toolbox/cuttofo_calibration/
├── package.xml                              # 依赖声明
├── setup.py                                 # entry_point: calibration_gui
├── setup.cfg                                # ROS2 ament_python 配置
├── CMakeLists.txt                           # 不需要 (纯 Python 包)
│
├── resource/
│   └── cuttofo_calibration                  # ament index 标记文件
│
├── launch/
│   └── calibration_gui.launch.py             # 一键启动：GUI + ArUco + hand_eye 后端
│
├── config/
│   └── default_params.yaml                   # 默认参数（IP、marker 尺寸、标定输出路径等）
│
├── data/                                    # 采样原始数据自动保存目录
│   └── .gitkeep
│
└── cuttofo_calibration/                     # Python 包
    ├── __init__.py
    │
    ├── business/                            # 业务逻辑层（零界面依赖）
    │   ├── __init__.py
    │   ├── calibration_client.py             # 封装 hand_eye_calibration_node 的 Service
    │   ├── camera_stream.py                  # 订阅 /camera/color/image_raw → numpy 帧
    │   ├── aruco_monitor.py                  # 订阅 /aruco/pose + /aruco/debug_image
    │   └── sample_manager.py                 # 采样数据管理 + 本地 CSV + RMSE 自验
    │
    └── view/                                # 界面层（仅依赖 business 接口）
        ├── __init__.py
        ├── calibration_gui.py                # 主入口：组装各面板，启动 ROS spin 线程
        ├── camera_panel.py                   # 左侧 75%：实时画面嵌入 Tkinter Canvas
        ├── control_panel.py                  # 右侧 25%：按钮 + 采样列表
        └── metrics_bar.py                    # 底部：状态栏 + RMSE 显示
```

---

## 2. 架构原则

### 2.1 业务/界面分离 (文件级)

```
┌─────────────────────────────────────────┐
│  view/  (tkinter 组件)                   │
│  - 只调用 business 接口                  │
│  - 不做 ROS2 通信                      │
│  - 不做文件 I/O                         │
│  - 不做数学计算                         │
├─────────────────────────────────────────┤
│  business/  (纯数据/逻辑)               │
│  - ROS2 Service/Topic 通信              │
│  - numpy/opencv 图像处理               │
│  - CSV 读写 + RMSE 计算                │
│  - 零 Tkinter 依赖                      │
└─────────────────────────────────────────┘
```

### 2.2 线程模型

```
主线程 (Tkinter mainloop)
├── 30fps 定时刷新 CameraPanel
├── control_panel 事件响应
└── metrics_bar 更新

                    
调用 business 方法（同步）
```

### 2.3 与已有节点的关系

本 GUI **不修改** 现有标定节点，通过 ROS2 通信对接：

```
calibration_gui (本包)
    │
    ├── Service Client ──→ /calibration/start_calibration (Trigger)
    │                      /calibration/record_sample (Trigger)
    │                      /calibration/delete_last_sample (Trigger)
    │                      /calibration/compute_calibration (Trigger)
    │                      /calibration/auto_calibrate (Trigger)
    │                      /calibration/stop_calibration (Trigger)
    │
    ├── Subscription ──→ /calibration/status (String)
    │                   /aruco/pose (PoseStamped)
    │                   /aruco/debug_image (Image)
    │                   /camera/color/image_raw (Image)
    │
    └── Launch 启动 ──→ aruco_detector_node
                        hand_eye_calibration_node
                        realsense2_camera
```

---

## 3. 界面布局 (1280×720 默认)

```
┌──────────────────────────────────────────────────────────────────┐
│  切豆腐标定工具 v1.0                                    [─][□][×] │
├────────────────────────────────────┬─────────────────────────────┤
│                                    │  模式: ◉ 手动 ○ 自动       │
│                                    │  状态: ● 就绪               │
│                                    │  进度: ████████░░ 15/30    │
│       实时相机画面                  │  ───────────────────────    │
│       640×480                      │                             │
│       (等比缩放填充)                │   [开始标定] [停止]         │
│                                    │   [记录采样] [删除上条]      │
│       ArUco 检测框叠加              │   [计算标定结果]            │
│       位姿文字 HUD                 │   [保存采样数据]            │
│                                    │  ───────────────────────    │
│                                    │  标定参数:                  │
│                                    │   marker: [0.038] m         │
│                                    │   max:    [30] 个           │
│                                    │   output: [...选择...]      │
│                                    │  ───────────────────────    │
│                                    │  采样列表 (Treeview):        │
│                                    │  │ # │ pos (x,y,z)   │稳│ │
│                                    │  │ 1 │ 0.32,-0.45,..│ ✓│ │
│                                    │  │ 2 │ 0.35,-0.41,..│ ✓│ │
│                                    │  │...│              │  │ │
├────────────────────────────────────┴─────────────────────────────┤
│ 状态栏 │ 位置 RMSE: 3.2 mm │ 旋转 RMSE: 0.85° │ 有效样本: 15    │
└──────────────────────────────────────────────────────────────────┘
```

### 比例分配
- 左侧相机画面: 75% (约 960px)
- 右侧控制面板: 25% (约 320px)
- 使用 `PanedWindow` 可拖拽调整

---

## 4. 模块详细设计

### 4.1 `business/calibration_client.py`

```python
class CalibrationClient:
    """封装 hand_eye_calibration_node 的全部 ROS2 Service"""

    def __init__(self, node: rclpy.node.Node):
        # 创建 7 个 Service Client
        self._start_cli       = node.create_client(Trigger, '/calibration/start_calibration')
        self._stop_cli        = node.create_client(Trigger, '/calibration/stop_calibration')
        self._record_cli      = node.create_client(Trigger, '/calibration/record_sample')
        self._delete_cli      = node.create_client(Trigger, '/calibration/delete_last_sample')
        self._compute_cli     = node.create_client(Trigger, '/calibration/compute_calibration')
        self._auto_cli        = node.create_client(Trigger, '/calibration/auto_calibrate')
        self._drag_cli        = node.create_client(SetBool, '/calibration/enable_drag')
        # 状态订阅
        self._status_sub      = node.create_subscription(String, '/calibration/status', ...)
        self._latest_status = ""
        self._result_data   = None  # 从 /calibration/status 解析的标定结果

    # 每个方法都是同步调用（等待 Service 响应）
    def start_calibration(self) -> bool: ...
    def stop_calibration(self) -> bool: ...
    def record_sample(self) -> bool: ...
    def delete_last(self) -> bool: ...
    def compute_calibration(self) -> dict | None: ...   # 返回 YAML 解析结果
    def auto_calibrate(self) -> bool: ...
    def set_drag_mode(self, enable: bool) -> bool: ...
    
    @property
    def status(self) -> str: ...        # 最新状态文本
    @property
    def result(self) -> dict | None: ...  # 标定结果 dict (T_base_cam, T_tcp_marker, rmse)
```

**依赖**：`rclpy`, `std_srvs.srv.Trigger`, `std_srvs.srv.SetBool`, `std_msgs.msg.String`, `yaml`

### 4.2 `business/camera_stream.py`

```python
class CameraStream:
    """ROS2 Image 订阅 → numpy 帧 + FPS 统计"""

    def __init__(self, node: rclpy.node.Node, topic: str = '/camera/color/image_raw'):
        self._sub = node.create_subscription(Image, topic, self._on_image, 10)
        self._bridge = CvBridge()
        self._latest_frame: np.ndarray | None = None
        self._frame_count = 0
        self._last_fps_time = time.time()
        self._fps = 0.0

    def _on_image(self, msg: Image):
        self._latest_frame = self._bridge.imgmsg_to_cv2(msg, 'bgr8')
        # FPS 统计

    def get_latest_frame(self) -> np.ndarray | None: ...
    
    @property
    def fps(self) -> float: ...
    @property
    def resolution(self) -> tuple[int, int]: ...   # (width, height)
```

**依赖**：`rclpy`, `sensor_msgs.msg.Image`, `cv_bridge`, `numpy`, `time`

### 4.3 `business/aruco_monitor.py`

```python
class ArucoMonitor:
    """订阅 /aruco/pose 和 /aruco/debug_image，提供稳定判定"""

    def __init__(self, node: rclpy.node.Node):
        self._pose_sub = node.create_subscription(PoseStamped, '/aruco/pose', ...)
        self._debug_sub = node.create_subscription(Image, '/aruco/debug_image', ...)
        self._bridge = CvBridge()
        
        # 滚动窗口判定 ArUco 是否稳定
        self._pose_window: list[PoseStamped] = []  # 最近 10 帧
        self._stability_threshold = 0.005  # 米

    def get_latest_pose(self) -> PoseStamped | None: ...
    def get_latest_debug_image(self) -> np.ndarray | None: ...
    
    @property
    def is_stable(self) -> bool:
        """最近 N 帧位姿变化 < 稳定阈值"""
        # 检查 self._pose_window 中位姿的方差
```

**依赖**：`rclpy`, `geometry_msgs.msg.PoseStamped`, `sensor_msgs.msg.Image`, `cv_bridge`, `numpy`

### 4.4 `business/sample_manager.py`

```python
@dataclass
class SampleRecord:
    index: int
    timestamp: str
    tcp_position: tuple[float, float, float]     # base 坐标系
    tcp_orientation: tuple[float, float, float, float]  # quat
    aruco_position: tuple[float, float, float]    # camera 坐标系
    aruco_orientation: tuple[float, float, float, float]
    joint_angles: tuple[float, ...]               # 7 关节角
    is_stable: bool
    debug_image_path: str                         # 可选，截帧存储路径


class SampleManager:
    """采样数据本地管理 + RMSE 自验"""

    def __init__(self, data_dir: str = 'data'):
        self._samples: list[SampleRecord] = []
        self._data_dir = data_dir

    def add_sample(self, record: SampleRecord) -> None: ...
    def delete_last(self) -> bool: ...
    def clear_all(self) -> None: ...
    def get_list(self) -> list[SampleRecord]: ...
    
    @property
    def count(self) -> int: ...
    
    def save_csv(self, filepath: str) -> None:
        """导出 CSV (index, timestamp, tcp_x, tcp_y, tcp_z, ...)"""
    
    def load_csv(self, filepath: str) -> None: ...
    
    def compute_cross_validation(self, calib_yaml: dict, fold: int = 5) -> dict:
        """K-fold 交叉验证标定精度"""
        # 返回 {"pos_rmse_mean": ..., "rot_rmse_mean": ..., ...}
```

**依赖**：`csv`, `json`, `numpy`, `dataclasses`

### 4.5 `view/calibration_gui.py`

```python
class CalibrationGUI:
    """主入口：创建 Tkinter root，组装面板，启动 ROS spin 线程"""

    def __init__(self, root: tk.Tk, ros_node: rclpy.node.Node):
        self.root = root
        self.node = ros_node
        
        # 1. 创建业务层实例
        self.calib = CalibrationClient(ros_node)
        self.camera = CameraStream(ros_node)
        self.aruco = ArucoMonitor(ros_node)
        self.samples = SampleManager(data_dir='data')
        
        # 2. 布局
        root.title("切豆腐标定工具 v1.0")
        root.geometry("1280x720")
        root.minsize(1024, 600)
        
        # 主分割面板 (左右)
        self._pane = ttk.PanedWindow(root, orient=tk.HORIZONTAL)
        self._pane.pack(fill=tk.BOTH, expand=True)
        
        # 左侧 75%
        self.cam_panel = CameraPanel(self._pane, self.camera, self.aruco, 
                                      target_width=960)
        self._pane.add(self.cam_panel, weight=75)
        
        # 右侧 25%
        self.ctrl_panel = ControlPanel(self._pane, self.calib, self.samples,
                                        self.aruco)
        self._pane.add(self.ctrl_panel, weight=25)
        
        # 底部状态栏
        self.metrics = MetricsBar(root, self.samples)
        self.metrics.pack(side=tk.BOTTOM, fill=tk.X)
        
        # 3. 启动刷新循环
        self._refresh_interval_ms = 33  # ~30fps
        self._schedule_refresh()
        
        # 4. 绑定快捷键
        root.bind('<Return>', lambda e: self.ctrl_panel.on_record())
        root.bind('<BackSpace>', lambda e: self.ctrl_panel.on_delete())
        root.bind('<Control-s>', lambda e: self.ctrl_panel.on_start())
        root.bind('<Control-q>', lambda e: self.ctrl_panel.on_compute())

    def _schedule_refresh(self):
        self.cam_panel.refresh()
        self.ctrl_panel.refresh()
        self.metrics.refresh()
        self.root.after(self._refresh_interval_ms, self._schedule_refresh)


def main():
    rclpy.init()
    node = rclpy.create_node('calibration_gui_node')
    
    # 启动 ROS spin 在独立线程
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    spin_thread = threading.Thread(target=executor.spin, daemon=True)
    spin_thread.start()
    
    root = tk.Tk()
    app = CalibrationGUI(root, node)
    root.mainloop()
    
    rclpy.shutdown()
```

**依赖**：`tkinter`, `threading`, `rclpy`

### 4.6 `view/camera_panel.py`

```python
class CameraPanel(ttk.Frame):
    """左侧 75% 区域：实时画面 + ArUco 叠加"""

    def __init__(self, parent, camera_stream: CameraStream, 
                 aruco_monitor: ArucoMonitor, target_width: int = 960):
        self._camera = camera_stream
        self._aruco = aruco_monitor
        self._target_width = target_width
        
        # 模式切换
        self._mode = tk.StringVar(value='overlay')  # 'raw' | 'overlay' | 'debug'
        
        # 顶部模式切换栏
        self._topbar = ttk.Frame(self)
        ttk.Radiobutton(self._topbar, text="原始", variable=self._mode, 
                        value='raw').pack(side=tk.LEFT)
        ttk.Radiobutton(self._topbar, text="ArUco叠加", variable=self._mode, 
                        value='overlay').pack(side=tk.LEFT)
        ttk.Radiobutton(self._topbar, text="调试图", variable=self._mode, 
                        value='debug').pack(side=tk.LEFT)
        ttk.Label(self._topbar, 
                  textvariable=self._fps_text).pack(side=tk.RIGHT)
        self._topbar.pack(fill=tk.X)
        
        # Canvas 承载画面
        self._canvas = tk.Canvas(self, bg='black')
        self._canvas.pack(fill=tk.BOTH, expand=True)
        
        # 绑定 resize 事件
        self._canvas.bind('<Configure>', self._on_resize)

    def refresh(self):
        # 1. 获取最新帧
        frame = self._camera.get_latest_frame()
        if frame is None:
            return
        
        # 2. 根据模式处理
        if self._mode.get() == 'debug':
            frame = self._aruco.get_latest_debug_image() or frame
        elif self._mode.get() == 'overlay':
            frame = self._draw_aruco_overlay(frame)
        
        # 3. 缩放 + 显示
        display = self._resize_to_fit(frame)
        img = Image.fromarray(cv2.cvtColor(display, cv2.COLOR_BGR2RGB))
        self._photo = ImageTk.PhotoImage(img)
        self._canvas.create_image(0, 0, anchor=tk.NW, image=self._photo)

    def _draw_aruco_overlay(self, frame: np.ndarray) -> np.ndarray:
        """在原始帧上绘制 ArUco 位姿 HUD"""
        pose = self._aruco.get_latest_pose()
        if pose is None:
            return frame
        # 在帧的左下角叠加坐标文字
        lines = [
            f"X: {pose.pose.position.x:.4f}m",
            f"Y: {pose.pose.position.y:.4f}m",
            f"Z: {pose.pose.position.z:.4f}m",
            f"稳定: {'✓' if self._aruco.is_stable else '✗'}",
        ]
        for i, line in enumerate(lines):
            cv2.putText(frame, line, (10, frame.shape[0]-30 + i*20),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        return frame

    def _resize_to_fit(self, frame: np.ndarray) -> np.ndarray:
        w, h = self._canvas.winfo_width(), self._canvas.winfo_height()
        if w < 10 or h < 10:
            return frame
        scale = min(w / frame.shape[1], h / frame.shape[0])
        new_w, new_h = int(frame.shape[1]*scale), int(frame.shape[0]*scale)
        return cv2.resize(frame, (new_w, new_h))
```

**依赖**：`tkinter`, `PIL.Image`, `PIL.ImageTk`, `cv2`, `numpy`

### 4.7 `view/control_panel.py`

```python
class ControlPanel(ttk.Frame):
    """右侧 25% 区域：操作控件"""

    def __init__(self, parent, calib_client: CalibrationClient,
                 sample_mgr: SampleManager, aruco: ArucoMonitor):
        self._calib = calib_client
        self._samples = sample_mgr
        self._aruco = aruco

        # ── 模式 ──
        mode_frame = ttk.LabelFrame(self, text="模式", padding=5)
        self._mode = tk.StringVar(value='manual')
        ttk.Radiobutton(mode_frame, text="手动示意", variable=self._mode, 
                        value='manual').pack(anchor=tk.W)
        ttk.Radiobutton(mode_frame, text="自动标定", variable=self._mode, 
                        value='auto').pack(anchor=tk.W)
        mode_frame.pack(fill=tk.X, pady=(0,5))

        # ── 状态 ──
        status_frame = ttk.LabelFrame(self, text="状态", padding=5)
        self._status_label = ttk.Label(status_frame, text="● 就绪", 
                                       foreground='gray')
        self._status_label.pack(anchor=tk.W)
        self._progress = ttk.Progressbar(status_frame, mode='determinate')
        self._progress.pack(fill=tk.X)
        self._progress_label = ttk.Label(status_frame, text="0/30")
        self._progress_label.pack(anchor=tk.E)
        status_frame.pack(fill=tk.X, pady=(0,5))

        # ── 控制按钮 ──
        btn_frame = ttk.LabelFrame(self, text="操作", padding=5)
        self._btn_start = ttk.Button(btn_frame, text="开始标定", 
                                     command=self.on_start)
        self._btn_start.pack(fill=tk.X)
        self._btn_stop = ttk.Button(btn_frame, text="停止", 
                                    command=self.on_stop, state=tk.DISABLED)
        self._btn_stop.pack(fill=tk.X)
        ttk.Separator(btn_frame).pack(fill=tk.X, pady=3)
        self._btn_record = ttk.Button(btn_frame, text="记录采样 [Enter]", 
                                      command=self.on_record)
        self._btn_record.pack(fill=tk.X)
        self._btn_delete = ttk.Button(btn_frame, text="删除上条 [Backspace]", 
                                      command=self.on_delete)
        self._btn_delete.pack(fill=tk.X)
        ttk.Separator(btn_frame).pack(fill=tk.X, pady=3)
        self._btn_compute = ttk.Button(btn_frame, text="计算标定结果 [Ctrl+Q]", 
                                       command=self.on_compute)
        self._btn_compute.pack(fill=tk.X)
        self._btn_save = ttk.Button(btn_frame, text="保存采样数据", 
                                    command=self.on_save_csv)
        self._btn_save.pack(fill=tk.X)
        btn_frame.pack(fill=tk.X, pady=(0,5))

        # ── 参数 ──
        param_frame = ttk.LabelFrame(self, text="标定参数", padding=5)
        # marker_length
        ttk.Label(param_frame, text="marker (m):").grid(row=0, column=0, sticky=tk.W)
        self._marker_entry = ttk.Entry(param_frame, width=8)
        self._marker_entry.insert(0, '0.038')
        self._marker_entry.grid(row=0, column=1, sticky=tk.E)
        # max_samples
        ttk.Label(param_frame, text="max 样本:").grid(row=1, column=0, sticky=tk.W)
        self._max_entry = ttk.Entry(param_frame, width=8)
        self._max_entry.insert(0, '30')
        self._max_entry.grid(row=1, column=1, sticky=tk.E)
        # output_file (label only, select from button)
        self._output_path = tk.StringVar(value='config/calibration_result.yaml')
        ttk.Label(param_frame, text="输出:").grid(row=2, column=0, sticky=tk.W)
        ttk.Label(param_frame, textvariable=self._output_path, 
                  wraplength=200).grid(row=2, column=1, sticky=tk.E)
        ttk.Button(param_frame, text="选择路径", 
                   command=self.on_select_output).grid(row=3, column=0, columnspan=2)
        param_frame.pack(fill=tk.X, pady=(0,5))
        param_frame.columnconfigure(1, weight=1)

        # ── 采样列表 ──
        list_frame = ttk.LabelFrame(self, text="采样列表", padding=5)
        columns = ('#', 'pos', '稳定')
        self._tree = ttk.Treeview(list_frame, columns=columns, show='headings',
                                   height=10)
        self._tree.heading('#', text='#')
        self._tree.heading('pos', text='TCP 位置 (base)')
        self._tree.heading('稳定', text='稳')
        self._tree.column('#', width=30, anchor=tk.CENTER)
        self._tree.column('pos', width=180)
        self._tree.column('稳定', width=30, anchor=tk.CENTER)
        
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, 
                                  command=self._tree.yview)
        self._tree.configure(yscrollcommand=scrollbar.set)
        self._tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        list_frame.pack(fill=tk.BOTH, expand=True)

    def refresh(self):
        """每秒调用：更新状态、进度、列表"""
        # 更新采样列表
        for item in self._tree.get_children():
            self._tree.delete(item)
        for rec in self._samples.get_list():
            self._tree.insert('', tk.END,
                values=(rec.index,
                       f"{rec.tcp_position[0]:.2f},{rec.tcp_position[1]:.2f},"
                       f"{rec.tcp_position[2]:.2f}",
                       '✓' if rec.is_stable else '✗'))
        
        # 更新进度
        n = self._samples.count
        max_n = int(self._max_entry.get() or '30')
        self._progress['maximum'] = max_n
        self._progress['value'] = n
        self._progress_label.config(text=f"{n}/{max_n}")

    def on_start(self): ...
    def on_stop(self): ...
    def on_record(self): ...
    def on_delete(self): ...
    def on_compute(self): ...
    def on_save_csv(self): ...
    def on_select_output(self): ...
```

**依赖**：`tkinter.ttk`, 业务层接口

### 4.8 `view/metrics_bar.py`

```python
class MetricsBar(ttk.Frame):
    """底部状态栏"""

    def __init__(self, parent, sample_mgr: SampleManager):
        self._samples = sample_mgr
        
        # 状态文本
        self._status_text = tk.StringVar(value="就绪")
        ttk.Label(self, textvariable=self._status_text, 
                  foreground='gray').pack(side=tk.LEFT, padx=5)
        
        ttk.Separator(self, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=5)
        
        # RMSE
        self._pos_rmse = tk.StringVar(value="-- mm")
        self._rot_rmse = tk.StringVar(value="-- °")
        ttk.Label(self, text="位置 RMSE:").pack(side=tk.LEFT, padx=(5,2))
        ttk.Label(self, textvariable=self._pos_rmse, foreground='blue').pack(side=tk.LEFT)
        ttk.Label(self, text="旋转 RMSE:").pack(side=tk.LEFT, padx=(10,2))
        ttk.Label(self, textvariable=self._rot_rmse, foreground='blue').pack(side=tk.LEFT)
        
        # 样本计数
        self._sample_count = tk.StringVar(value="样本: 0")
        ttk.Label(self, textvariable=self._sample_count).pack(side=tk.RIGHT, padx=5)

    def refresh(self):
        self._sample_count.set(f"样本: {self._samples.count}")

    def set_rmse(self, pos_mm: float, rot_deg: float):
        self._pos_rmse.set(f"{pos_mm:.1f} mm")
        self._rot_rmse.set(f"{rot_deg:.2f}°")

    def set_status(self, text: str, color: str = 'gray'):
        self._status_text.set(text)
```

**依赖**：`tkinter.ttk`

---

## 5. Launch 文件

`launch/calibration_gui.launch.py`

### 功能
启动完整标定环境：RealSense + ArUco 检测 + hand_eye_calibration_node + GUI

### 参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `robot_ip` | `192.168.10.21` | Lbot 控制器 IP |
| `arm_backend` | `lbot` | xcore / lbot |
| `arm_type` | `right` | left / right |
| `marker_length` | `0.038` | ArUco 标定板边长 (m) |
| `max_samples` | `30` | 最大采样数 |
| `output_file` | `./data/calibration_result.yaml` | 结果输出路径 |
| `enable_realsense` | `true` | 是否启动 RealSense |
| `camera_image_topic` | `/camera/camera/color/image_raw` | 彩色图话题 |

---

## 6. 依赖声明 (package.xml)

```xml
<depend>rclpy</depend>
<depend>std_srvs</depend>
<depend>std_msgs</depend>
<depend>sensor_msgs</depend>
<depend>geometry_msgs</depend>
<depend>cv_bridge</depend>
<exec_depend>dexbot_toolbox</exec_depend>       <!-- aruco_detector, hand_eye_calibration -->
<exec_depend>dexbot_bottom_layer</exec_depend>   <!-- LbotRobot, 感知参数 -->
<exec_depend>realsense2_camera</exec_depend>
<exec_depend>python3-numpy</exec_depend>
<exec_depend>python3-opencv</exec_depend>
<exec_depend>python3-pil</exec_depend>
<exec_depend>python3-yaml</exec_depend>
```

---

## 7. 实现顺序

| 序号 | 文件 | 依赖 | 说明 |
|------|------|------|------|
| 1 | `package.xml` | — | 基础依赖 |
| 2 | `setup.py`, `setup.cfg` | — | 包配置 |
| 3 | `business/camera_stream.py` | — | 最简单，独立 |
| 4 | `business/aruco_monitor.py` | — | 独立 |
| 5 | `business/calibration_client.py` | — | 依赖已有 Service 接口 |
| 6 | `business/sample_manager.py` | — | 纯数据管理 |
| 7 | `view/metrics_bar.py` | — | 最简单界面 |
| 8 | `view/camera_panel.py` | 3,4 | 画面渲染 |
| 9 | `view/control_panel.py` | 5,6 | 控件核心 |
| 10 | `view/calibration_gui.py` | 7,8,9 | 组装主窗口 |
| 11 | `launch/calibration_gui.launch.py` | — | 一键启动 |
