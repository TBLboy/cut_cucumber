#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__msg__TrajectoryCommand() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__msg__TrajectoryCommand__init(msg: *mut TrajectoryCommand) -> bool;
    fn dexbot_interfaces_low__msg__TrajectoryCommand__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<TrajectoryCommand>, size: usize) -> bool;
    fn dexbot_interfaces_low__msg__TrajectoryCommand__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<TrajectoryCommand>);
    fn dexbot_interfaces_low__msg__TrajectoryCommand__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<TrajectoryCommand>, out_seq: *mut rosidl_runtime_rs::Sequence<TrajectoryCommand>) -> bool;
}

// Corresponds to dexbot_interfaces_low__msg__TrajectoryCommand
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// TrajectoryCommand - 轨迹指令 (控制平面 → 数据平面)

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct TrajectoryCommand {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,

    /// 轨迹点序列
    /// 时间戳序列 (s)
    pub timestamps: rosidl_runtime_rs::Sequence<f64>,

    /// 关节位置序列 (rad) [t0_j0, t0_j1, ..., t1_j0, ...]
    pub positions: rosidl_runtime_rs::Sequence<f64>,

    /// 关节速度序列 (rad/s)
    pub velocities: rosidl_runtime_rs::Sequence<f64>,

    /// 关节加速度序列 (rad/s²)
    pub accelerations: rosidl_runtime_rs::Sequence<f64>,

    /// 执行参数
    /// 速度缩放 (0.0-1.0)
    pub speed_scaling: f32,

    /// 是否启用力控
    pub force_control_enabled: bool,

    /// 力控阈值 (N)
    pub force_threshold: f32,

    /// 元数据
    /// 轨迹ID
    pub trajectory_id: rosidl_runtime_rs::String,

    /// 关节数量
    pub num_joints: u32,

    /// 轨迹点数量
    pub num_points: u32,

}



impl Default for TrajectoryCommand {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__msg__TrajectoryCommand__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__msg__TrajectoryCommand__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for TrajectoryCommand {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__msg__TrajectoryCommand__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__msg__TrajectoryCommand__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__msg__TrajectoryCommand__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for TrajectoryCommand {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for TrajectoryCommand where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/msg/TrajectoryCommand";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__msg__TrajectoryCommand() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__msg__RtCartesianStreamStatus() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__msg__RtCartesianStreamStatus__init(msg: *mut RtCartesianStreamStatus) -> bool;
    fn dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<RtCartesianStreamStatus>, size: usize) -> bool;
    fn dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<RtCartesianStreamStatus>);
    fn dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<RtCartesianStreamStatus>, out_seq: *mut rosidl_runtime_rs::Sequence<RtCartesianStreamStatus>) -> bool;
}

// Corresponds to dexbot_interfaces_low__msg__RtCartesianStreamStatus
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct RtCartesianStreamStatus {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,


    // This member is not documented.
    #[allow(missing_docs)]
    pub active: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub state: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub use_impedance: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub position_only: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub timed_out: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub timeout_ms: u32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub last_target_age_ms: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub target_pose: geometry_msgs::msg::rmw::Pose,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for RtCartesianStreamStatus {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__msg__RtCartesianStreamStatus__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__msg__RtCartesianStreamStatus__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for RtCartesianStreamStatus {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__msg__RtCartesianStreamStatus__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for RtCartesianStreamStatus {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for RtCartesianStreamStatus where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/msg/RtCartesianStreamStatus";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__msg__RtCartesianStreamStatus() }
  }
}


