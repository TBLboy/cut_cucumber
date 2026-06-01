#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};



#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__ComputeIK_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__ComputeIK_Request__init(msg: *mut ComputeIK_Request) -> bool;
    fn dexbot_interfaces_low__srv__ComputeIK_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ComputeIK_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__ComputeIK_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ComputeIK_Request>);
    fn dexbot_interfaces_low__srv__ComputeIK_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ComputeIK_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<ComputeIK_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__ComputeIK_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ComputeIK_Request {
    /// Request
    pub header: std_msgs::msg::rmw::Header,

    /// 目标位姿
    pub target_pose: geometry_msgs::msg::rmw::Pose,

    /// 种子关节角 (可选)
    pub seed_state: rosidl_runtime_rs::Sequence<f64>,

    /// 位置容差 (m)
    pub position_tolerance: f32,

    /// 姿态容差 (rad)
    pub orientation_tolerance: f32,

}



impl Default for ComputeIK_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__ComputeIK_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__ComputeIK_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ComputeIK_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__ComputeIK_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__ComputeIK_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__ComputeIK_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ComputeIK_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ComputeIK_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/ComputeIK_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__ComputeIK_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__ComputeIK_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__ComputeIK_Response__init(msg: *mut ComputeIK_Response) -> bool;
    fn dexbot_interfaces_low__srv__ComputeIK_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ComputeIK_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__ComputeIK_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ComputeIK_Response>);
    fn dexbot_interfaces_low__srv__ComputeIK_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ComputeIK_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<ComputeIK_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__ComputeIK_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ComputeIK_Response {
    /// Response
    /// 求解是否成功
    pub success: bool,

    /// 状态消息
    pub message: rosidl_runtime_rs::String,

    /// 关节角解 (rad)
    pub joint_positions: rosidl_runtime_rs::Sequence<f64>,

    /// 求解耗时
    pub solving_time_ms: f32,

}



impl Default for ComputeIK_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__ComputeIK_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__ComputeIK_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ComputeIK_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__ComputeIK_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__ComputeIK_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__ComputeIK_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ComputeIK_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ComputeIK_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/ComputeIK_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__ComputeIK_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__GetRobotState_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__GetRobotState_Request__init(msg: *mut GetRobotState_Request) -> bool;
    fn dexbot_interfaces_low__srv__GetRobotState_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<GetRobotState_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__GetRobotState_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<GetRobotState_Request>);
    fn dexbot_interfaces_low__srv__GetRobotState_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<GetRobotState_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<GetRobotState_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__GetRobotState_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GetRobotState_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub structure_needs_at_least_one_member: u8,

}



impl Default for GetRobotState_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__GetRobotState_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__GetRobotState_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for GetRobotState_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__GetRobotState_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__GetRobotState_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__GetRobotState_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for GetRobotState_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for GetRobotState_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/GetRobotState_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__GetRobotState_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__GetRobotState_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__GetRobotState_Response__init(msg: *mut GetRobotState_Response) -> bool;
    fn dexbot_interfaces_low__srv__GetRobotState_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<GetRobotState_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__GetRobotState_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<GetRobotState_Response>);
    fn dexbot_interfaces_low__srv__GetRobotState_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<GetRobotState_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<GetRobotState_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__GetRobotState_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GetRobotState_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

    /// 7 joint angles in radians
    pub joint_positions: rosidl_runtime_rs::Sequence<f64>,

    /// Current end-effector pose
    pub cartesian_pose: geometry_msgs::msg::rmw::Pose,

}



impl Default for GetRobotState_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__GetRobotState_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__GetRobotState_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for GetRobotState_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__GetRobotState_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__GetRobotState_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__GetRobotState_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for GetRobotState_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for GetRobotState_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/GetRobotState_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__GetRobotState_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__GripperAction_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__GripperAction_Request__init(msg: *mut GripperAction_Request) -> bool;
    fn dexbot_interfaces_low__srv__GripperAction_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<GripperAction_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__GripperAction_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<GripperAction_Request>);
    fn dexbot_interfaces_low__srv__GripperAction_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<GripperAction_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<GripperAction_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__GripperAction_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GripperAction_Request {
    /// Action name from YAML config (e.g., "准备抓握", "抓取草莓2.0", "张开")
    pub action_name: rosidl_runtime_rs::String,

}



impl Default for GripperAction_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__GripperAction_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__GripperAction_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for GripperAction_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__GripperAction_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__GripperAction_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__GripperAction_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for GripperAction_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for GripperAction_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/GripperAction_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__GripperAction_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__GripperAction_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__GripperAction_Response__init(msg: *mut GripperAction_Response) -> bool;
    fn dexbot_interfaces_low__srv__GripperAction_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<GripperAction_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__GripperAction_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<GripperAction_Response>);
    fn dexbot_interfaces_low__srv__GripperAction_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<GripperAction_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<GripperAction_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__GripperAction_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GripperAction_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for GripperAction_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__GripperAction_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__GripperAction_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for GripperAction_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__GripperAction_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__GripperAction_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__GripperAction_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for GripperAction_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for GripperAction_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/GripperAction_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__GripperAction_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveCartesian_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__MoveCartesian_Request__init(msg: *mut MoveCartesian_Request) -> bool;
    fn dexbot_interfaces_low__srv__MoveCartesian_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveCartesian_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__MoveCartesian_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveCartesian_Request>);
    fn dexbot_interfaces_low__srv__MoveCartesian_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveCartesian_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveCartesian_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__MoveCartesian_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveCartesian_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub target_pose: geometry_msgs::msg::rmw::Pose,

    /// If false, only position is constrained (orientation free)
    pub use_orientation: bool,

    /// Speed factor (0.0-1.0), 0 uses default
    pub speed: f32,

    /// Optional label for logging
    pub label: rosidl_runtime_rs::String,

    /// Z floor limit (m), 0 means disabled
    pub z_floor: f64,

    /// Skip trajectory validation (for pre-motion moves)
    pub skip_validation: bool,

}



impl Default for MoveCartesian_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__MoveCartesian_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__MoveCartesian_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveCartesian_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveCartesian_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveCartesian_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveCartesian_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveCartesian_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveCartesian_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/MoveCartesian_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveCartesian_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveCartesian_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__MoveCartesian_Response__init(msg: *mut MoveCartesian_Response) -> bool;
    fn dexbot_interfaces_low__srv__MoveCartesian_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveCartesian_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__MoveCartesian_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveCartesian_Response>);
    fn dexbot_interfaces_low__srv__MoveCartesian_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveCartesian_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveCartesian_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__MoveCartesian_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveCartesian_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for MoveCartesian_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__MoveCartesian_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__MoveCartesian_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveCartesian_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveCartesian_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveCartesian_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveCartesian_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveCartesian_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveCartesian_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/MoveCartesian_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveCartesian_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveJoints_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__MoveJoints_Request__init(msg: *mut MoveJoints_Request) -> bool;
    fn dexbot_interfaces_low__srv__MoveJoints_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveJoints_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__MoveJoints_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveJoints_Request>);
    fn dexbot_interfaces_low__srv__MoveJoints_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveJoints_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveJoints_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__MoveJoints_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveJoints_Request {
    /// 7 joint angles in radians
    pub target_joints: rosidl_runtime_rs::Sequence<f64>,

    /// Speed factor (0.0-1.0), 0 uses default
    pub speed: f32,

    /// Optional label for logging
    pub label: rosidl_runtime_rs::String,

}



impl Default for MoveJoints_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__MoveJoints_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__MoveJoints_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveJoints_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveJoints_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveJoints_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveJoints_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveJoints_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveJoints_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/MoveJoints_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveJoints_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveJoints_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__MoveJoints_Response__init(msg: *mut MoveJoints_Response) -> bool;
    fn dexbot_interfaces_low__srv__MoveJoints_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveJoints_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__MoveJoints_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveJoints_Response>);
    fn dexbot_interfaces_low__srv__MoveJoints_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveJoints_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveJoints_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__MoveJoints_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveJoints_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for MoveJoints_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__MoveJoints_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__MoveJoints_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveJoints_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveJoints_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveJoints_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveJoints_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveJoints_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveJoints_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/MoveJoints_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveJoints_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveJointSequence_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__MoveJointSequence_Request__init(msg: *mut MoveJointSequence_Request) -> bool;
    fn dexbot_interfaces_low__srv__MoveJointSequence_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveJointSequence_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__MoveJointSequence_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveJointSequence_Request>);
    fn dexbot_interfaces_low__srv__MoveJointSequence_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveJointSequence_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveJointSequence_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__MoveJointSequence_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveJointSequence_Request {
    /// Concatenated joint targets, 7 values per point, radians
    pub target_joints_flat: rosidl_runtime_rs::Sequence<f64>,

    /// Speed factor (0.0-1.0), 0 uses default
    pub speed: f32,

    /// Default zone / blend radius in mm for queued motion
    pub zone_mm: i32,

    /// Optional label for logging
    pub label: rosidl_runtime_rs::String,

}



impl Default for MoveJointSequence_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__MoveJointSequence_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__MoveJointSequence_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveJointSequence_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveJointSequence_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveJointSequence_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveJointSequence_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveJointSequence_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveJointSequence_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/MoveJointSequence_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveJointSequence_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveJointSequence_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__MoveJointSequence_Response__init(msg: *mut MoveJointSequence_Response) -> bool;
    fn dexbot_interfaces_low__srv__MoveJointSequence_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveJointSequence_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__MoveJointSequence_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveJointSequence_Response>);
    fn dexbot_interfaces_low__srv__MoveJointSequence_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveJointSequence_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveJointSequence_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__MoveJointSequence_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveJointSequence_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for MoveJointSequence_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__MoveJointSequence_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__MoveJointSequence_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveJointSequence_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveJointSequence_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveJointSequence_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveJointSequence_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveJointSequence_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveJointSequence_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/MoveJointSequence_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveJointSequence_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__EnableArm_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__EnableArm_Request__init(msg: *mut EnableArm_Request) -> bool;
    fn dexbot_interfaces_low__srv__EnableArm_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<EnableArm_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__EnableArm_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<EnableArm_Request>);
    fn dexbot_interfaces_low__srv__EnableArm_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<EnableArm_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<EnableArm_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__EnableArm_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct EnableArm_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub enable: bool,

}



impl Default for EnableArm_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__EnableArm_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__EnableArm_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for EnableArm_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__EnableArm_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__EnableArm_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__EnableArm_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for EnableArm_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for EnableArm_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/EnableArm_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__EnableArm_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__EnableArm_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__EnableArm_Response__init(msg: *mut EnableArm_Response) -> bool;
    fn dexbot_interfaces_low__srv__EnableArm_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<EnableArm_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__EnableArm_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<EnableArm_Response>);
    fn dexbot_interfaces_low__srv__EnableArm_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<EnableArm_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<EnableArm_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__EnableArm_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct EnableArm_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for EnableArm_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__EnableArm_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__EnableArm_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for EnableArm_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__EnableArm_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__EnableArm_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__EnableArm_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for EnableArm_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for EnableArm_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/EnableArm_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__EnableArm_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__EmergencyStop_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__EmergencyStop_Request__init(msg: *mut EmergencyStop_Request) -> bool;
    fn dexbot_interfaces_low__srv__EmergencyStop_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<EmergencyStop_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__EmergencyStop_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<EmergencyStop_Request>);
    fn dexbot_interfaces_low__srv__EmergencyStop_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<EmergencyStop_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<EmergencyStop_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__EmergencyStop_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct EmergencyStop_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub enable: bool,

}



impl Default for EmergencyStop_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__EmergencyStop_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__EmergencyStop_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for EmergencyStop_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__EmergencyStop_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__EmergencyStop_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__EmergencyStop_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for EmergencyStop_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for EmergencyStop_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/EmergencyStop_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__EmergencyStop_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__EmergencyStop_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__EmergencyStop_Response__init(msg: *mut EmergencyStop_Response) -> bool;
    fn dexbot_interfaces_low__srv__EmergencyStop_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<EmergencyStop_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__EmergencyStop_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<EmergencyStop_Response>);
    fn dexbot_interfaces_low__srv__EmergencyStop_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<EmergencyStop_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<EmergencyStop_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__EmergencyStop_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct EmergencyStop_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for EmergencyStop_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__EmergencyStop_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__EmergencyStop_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for EmergencyStop_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__EmergencyStop_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__EmergencyStop_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__EmergencyStop_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for EmergencyStop_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for EmergencyStop_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/EmergencyStop_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__EmergencyStop_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StopMotion_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__StopMotion_Request__init(msg: *mut StopMotion_Request) -> bool;
    fn dexbot_interfaces_low__srv__StopMotion_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<StopMotion_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__StopMotion_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<StopMotion_Request>);
    fn dexbot_interfaces_low__srv__StopMotion_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<StopMotion_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<StopMotion_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__StopMotion_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StopMotion_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub structure_needs_at_least_one_member: u8,

}



impl Default for StopMotion_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__StopMotion_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__StopMotion_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for StopMotion_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopMotion_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopMotion_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopMotion_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for StopMotion_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for StopMotion_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/StopMotion_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StopMotion_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StopMotion_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__StopMotion_Response__init(msg: *mut StopMotion_Response) -> bool;
    fn dexbot_interfaces_low__srv__StopMotion_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<StopMotion_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__StopMotion_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<StopMotion_Response>);
    fn dexbot_interfaces_low__srv__StopMotion_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<StopMotion_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<StopMotion_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__StopMotion_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StopMotion_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for StopMotion_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__StopMotion_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__StopMotion_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for StopMotion_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopMotion_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopMotion_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopMotion_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for StopMotion_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for StopMotion_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/StopMotion_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StopMotion_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__ClearErrors_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__ClearErrors_Request__init(msg: *mut ClearErrors_Request) -> bool;
    fn dexbot_interfaces_low__srv__ClearErrors_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ClearErrors_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__ClearErrors_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ClearErrors_Request>);
    fn dexbot_interfaces_low__srv__ClearErrors_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ClearErrors_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<ClearErrors_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__ClearErrors_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ClearErrors_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub structure_needs_at_least_one_member: u8,

}



impl Default for ClearErrors_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__ClearErrors_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__ClearErrors_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ClearErrors_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__ClearErrors_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__ClearErrors_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__ClearErrors_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ClearErrors_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ClearErrors_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/ClearErrors_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__ClearErrors_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__ClearErrors_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__ClearErrors_Response__init(msg: *mut ClearErrors_Response) -> bool;
    fn dexbot_interfaces_low__srv__ClearErrors_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ClearErrors_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__ClearErrors_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ClearErrors_Response>);
    fn dexbot_interfaces_low__srv__ClearErrors_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ClearErrors_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<ClearErrors_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__ClearErrors_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ClearErrors_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for ClearErrors_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__ClearErrors_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__ClearErrors_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ClearErrors_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__ClearErrors_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__ClearErrors_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__ClearErrors_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ClearErrors_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ClearErrors_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/ClearErrors_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__ClearErrors_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__SetCollisionDetection_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__SetCollisionDetection_Request__init(msg: *mut SetCollisionDetection_Request) -> bool;
    fn dexbot_interfaces_low__srv__SetCollisionDetection_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<SetCollisionDetection_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__SetCollisionDetection_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<SetCollisionDetection_Request>);
    fn dexbot_interfaces_low__srv__SetCollisionDetection_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<SetCollisionDetection_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<SetCollisionDetection_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__SetCollisionDetection_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct SetCollisionDetection_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub enable: bool,

    /// seconds or vendor-specific; 0 uses node default
    pub fallback: f32,

    /// optional (vendor-defined), empty uses SDK defaults
    pub sensitivity: rosidl_runtime_rs::Sequence<f32>,

    /// optional (e.g. "stop0"/"stop1"); empty uses SDK default
    pub behaviour: rosidl_runtime_rs::String,

}



impl Default for SetCollisionDetection_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__SetCollisionDetection_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__SetCollisionDetection_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for SetCollisionDetection_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__SetCollisionDetection_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__SetCollisionDetection_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__SetCollisionDetection_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for SetCollisionDetection_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for SetCollisionDetection_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/SetCollisionDetection_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__SetCollisionDetection_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__SetCollisionDetection_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__SetCollisionDetection_Response__init(msg: *mut SetCollisionDetection_Response) -> bool;
    fn dexbot_interfaces_low__srv__SetCollisionDetection_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<SetCollisionDetection_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__SetCollisionDetection_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<SetCollisionDetection_Response>);
    fn dexbot_interfaces_low__srv__SetCollisionDetection_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<SetCollisionDetection_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<SetCollisionDetection_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__SetCollisionDetection_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct SetCollisionDetection_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for SetCollisionDetection_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__SetCollisionDetection_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__SetCollisionDetection_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for SetCollisionDetection_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__SetCollisionDetection_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__SetCollisionDetection_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__SetCollisionDetection_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for SetCollisionDetection_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for SetCollisionDetection_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/SetCollisionDetection_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__SetCollisionDetection_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StartCartesianJog_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__StartCartesianJog_Request__init(msg: *mut StartCartesianJog_Request) -> bool;
    fn dexbot_interfaces_low__srv__StartCartesianJog_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<StartCartesianJog_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__StartCartesianJog_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<StartCartesianJog_Request>);
    fn dexbot_interfaces_low__srv__StartCartesianJog_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<StartCartesianJog_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<StartCartesianJog_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__StartCartesianJog_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StartCartesianJog_Request {
    /// "x"|"y"|"z"
    pub axis: rosidl_runtime_rs::String,

    /// +1 / -1
    pub direction: i32,

    /// step in millimeters per tick
    pub step_mm: f32,

    /// ticks per second
    pub rate_hz: f32,

    /// 0.0-1.0, 0 uses default
    pub speed: f32,

    /// keep current orientation if true
    pub use_orientation: bool,

    /// Z floor limit (m), 0 means disabled
    pub z_floor: f64,

}



impl Default for StartCartesianJog_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__StartCartesianJog_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__StartCartesianJog_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for StartCartesianJog_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StartCartesianJog_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StartCartesianJog_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StartCartesianJog_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for StartCartesianJog_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for StartCartesianJog_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/StartCartesianJog_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StartCartesianJog_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StartCartesianJog_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__StartCartesianJog_Response__init(msg: *mut StartCartesianJog_Response) -> bool;
    fn dexbot_interfaces_low__srv__StartCartesianJog_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<StartCartesianJog_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__StartCartesianJog_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<StartCartesianJog_Response>);
    fn dexbot_interfaces_low__srv__StartCartesianJog_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<StartCartesianJog_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<StartCartesianJog_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__StartCartesianJog_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StartCartesianJog_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for StartCartesianJog_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__StartCartesianJog_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__StartCartesianJog_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for StartCartesianJog_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StartCartesianJog_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StartCartesianJog_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StartCartesianJog_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for StartCartesianJog_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for StartCartesianJog_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/StartCartesianJog_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StartCartesianJog_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StopCartesianJog_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__StopCartesianJog_Request__init(msg: *mut StopCartesianJog_Request) -> bool;
    fn dexbot_interfaces_low__srv__StopCartesianJog_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<StopCartesianJog_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__StopCartesianJog_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<StopCartesianJog_Request>);
    fn dexbot_interfaces_low__srv__StopCartesianJog_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<StopCartesianJog_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<StopCartesianJog_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__StopCartesianJog_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StopCartesianJog_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub structure_needs_at_least_one_member: u8,

}



impl Default for StopCartesianJog_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__StopCartesianJog_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__StopCartesianJog_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for StopCartesianJog_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopCartesianJog_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopCartesianJog_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopCartesianJog_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for StopCartesianJog_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for StopCartesianJog_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/StopCartesianJog_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StopCartesianJog_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StopCartesianJog_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__StopCartesianJog_Response__init(msg: *mut StopCartesianJog_Response) -> bool;
    fn dexbot_interfaces_low__srv__StopCartesianJog_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<StopCartesianJog_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__StopCartesianJog_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<StopCartesianJog_Response>);
    fn dexbot_interfaces_low__srv__StopCartesianJog_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<StopCartesianJog_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<StopCartesianJog_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__StopCartesianJog_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StopCartesianJog_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for StopCartesianJog_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__StopCartesianJog_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__StopCartesianJog_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for StopCartesianJog_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopCartesianJog_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopCartesianJog_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopCartesianJog_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for StopCartesianJog_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for StopCartesianJog_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/StopCartesianJog_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StopCartesianJog_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StartRtFollow_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__StartRtFollow_Request__init(msg: *mut StartRtFollow_Request) -> bool;
    fn dexbot_interfaces_low__srv__StartRtFollow_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<StartRtFollow_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__StartRtFollow_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<StartRtFollow_Request>);
    fn dexbot_interfaces_low__srv__StartRtFollow_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<StartRtFollow_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<StartRtFollow_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__StartRtFollow_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StartRtFollow_Request {
    /// e.g. "1-3,8"
    pub seq: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub hz: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub segment_s: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub state_ms: f32,

    /// 0.0-1.0, 0 uses default
    pub speed: f32,

}



impl Default for StartRtFollow_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__StartRtFollow_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__StartRtFollow_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for StartRtFollow_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StartRtFollow_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StartRtFollow_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StartRtFollow_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for StartRtFollow_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for StartRtFollow_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/StartRtFollow_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StartRtFollow_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StartRtFollow_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__StartRtFollow_Response__init(msg: *mut StartRtFollow_Response) -> bool;
    fn dexbot_interfaces_low__srv__StartRtFollow_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<StartRtFollow_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__StartRtFollow_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<StartRtFollow_Response>);
    fn dexbot_interfaces_low__srv__StartRtFollow_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<StartRtFollow_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<StartRtFollow_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__StartRtFollow_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StartRtFollow_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for StartRtFollow_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__StartRtFollow_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__StartRtFollow_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for StartRtFollow_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StartRtFollow_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StartRtFollow_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StartRtFollow_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for StartRtFollow_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for StartRtFollow_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/StartRtFollow_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StartRtFollow_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StopRtFollow_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__StopRtFollow_Request__init(msg: *mut StopRtFollow_Request) -> bool;
    fn dexbot_interfaces_low__srv__StopRtFollow_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<StopRtFollow_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__StopRtFollow_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<StopRtFollow_Request>);
    fn dexbot_interfaces_low__srv__StopRtFollow_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<StopRtFollow_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<StopRtFollow_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__StopRtFollow_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StopRtFollow_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub structure_needs_at_least_one_member: u8,

}



impl Default for StopRtFollow_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__StopRtFollow_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__StopRtFollow_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for StopRtFollow_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopRtFollow_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopRtFollow_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopRtFollow_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for StopRtFollow_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for StopRtFollow_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/StopRtFollow_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StopRtFollow_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StopRtFollow_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__StopRtFollow_Response__init(msg: *mut StopRtFollow_Response) -> bool;
    fn dexbot_interfaces_low__srv__StopRtFollow_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<StopRtFollow_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__StopRtFollow_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<StopRtFollow_Response>);
    fn dexbot_interfaces_low__srv__StopRtFollow_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<StopRtFollow_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<StopRtFollow_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__StopRtFollow_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StopRtFollow_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for StopRtFollow_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__StopRtFollow_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__StopRtFollow_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for StopRtFollow_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopRtFollow_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopRtFollow_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopRtFollow_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for StopRtFollow_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for StopRtFollow_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/StopRtFollow_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StopRtFollow_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StartRtCartesianStream_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__StartRtCartesianStream_Request__init(msg: *mut StartRtCartesianStream_Request) -> bool;
    fn dexbot_interfaces_low__srv__StartRtCartesianStream_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<StartRtCartesianStream_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__StartRtCartesianStream_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<StartRtCartesianStream_Request>);
    fn dexbot_interfaces_low__srv__StartRtCartesianStream_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<StartRtCartesianStream_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<StartRtCartesianStream_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__StartRtCartesianStream_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StartRtCartesianStream_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub use_impedance: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub position_only: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub timeout_ms: u32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stiffness: [f64; 6],


    // This member is not documented.
    #[allow(missing_docs)]
    pub desired_force: [f64; 6],

}



impl Default for StartRtCartesianStream_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__StartRtCartesianStream_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__StartRtCartesianStream_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for StartRtCartesianStream_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StartRtCartesianStream_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StartRtCartesianStream_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StartRtCartesianStream_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for StartRtCartesianStream_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for StartRtCartesianStream_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/StartRtCartesianStream_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StartRtCartesianStream_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StartRtCartesianStream_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__StartRtCartesianStream_Response__init(msg: *mut StartRtCartesianStream_Response) -> bool;
    fn dexbot_interfaces_low__srv__StartRtCartesianStream_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<StartRtCartesianStream_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__StartRtCartesianStream_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<StartRtCartesianStream_Response>);
    fn dexbot_interfaces_low__srv__StartRtCartesianStream_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<StartRtCartesianStream_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<StartRtCartesianStream_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__StartRtCartesianStream_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StartRtCartesianStream_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for StartRtCartesianStream_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__StartRtCartesianStream_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__StartRtCartesianStream_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for StartRtCartesianStream_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StartRtCartesianStream_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StartRtCartesianStream_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StartRtCartesianStream_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for StartRtCartesianStream_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for StartRtCartesianStream_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/StartRtCartesianStream_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StartRtCartesianStream_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StopRtCartesianStream_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__StopRtCartesianStream_Request__init(msg: *mut StopRtCartesianStream_Request) -> bool;
    fn dexbot_interfaces_low__srv__StopRtCartesianStream_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<StopRtCartesianStream_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__StopRtCartesianStream_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<StopRtCartesianStream_Request>);
    fn dexbot_interfaces_low__srv__StopRtCartesianStream_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<StopRtCartesianStream_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<StopRtCartesianStream_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__StopRtCartesianStream_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StopRtCartesianStream_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub structure_needs_at_least_one_member: u8,

}



impl Default for StopRtCartesianStream_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__StopRtCartesianStream_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__StopRtCartesianStream_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for StopRtCartesianStream_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopRtCartesianStream_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopRtCartesianStream_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopRtCartesianStream_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for StopRtCartesianStream_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for StopRtCartesianStream_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/StopRtCartesianStream_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StopRtCartesianStream_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StopRtCartesianStream_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__StopRtCartesianStream_Response__init(msg: *mut StopRtCartesianStream_Response) -> bool;
    fn dexbot_interfaces_low__srv__StopRtCartesianStream_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<StopRtCartesianStream_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__StopRtCartesianStream_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<StopRtCartesianStream_Response>);
    fn dexbot_interfaces_low__srv__StopRtCartesianStream_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<StopRtCartesianStream_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<StopRtCartesianStream_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__StopRtCartesianStream_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StopRtCartesianStream_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for StopRtCartesianStream_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__StopRtCartesianStream_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__StopRtCartesianStream_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for StopRtCartesianStream_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopRtCartesianStream_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopRtCartesianStream_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__StopRtCartesianStream_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for StopRtCartesianStream_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for StopRtCartesianStream_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/StopRtCartesianStream_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__StopRtCartesianStream_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__init(msg: *mut MoveRtCartesianSegment_Request) -> bool;
    fn dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveRtCartesianSegment_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveRtCartesianSegment_Request>);
    fn dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveRtCartesianSegment_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveRtCartesianSegment_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveRtCartesianSegment_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub target_pose: geometry_msgs::msg::rmw::Pose,


    // This member is not documented.
    #[allow(missing_docs)]
    pub duration_s: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub speed_scale: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub max_linear_velocity: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub max_angular_velocity: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub use_impedance: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stiffness: rosidl_runtime_rs::Sequence<f64>,

}



impl Default for MoveRtCartesianSegment_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveRtCartesianSegment_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveRtCartesianSegment_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveRtCartesianSegment_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/MoveRtCartesianSegment_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__init(msg: *mut MoveRtCartesianSegment_Response) -> bool;
    fn dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveRtCartesianSegment_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveRtCartesianSegment_Response>);
    fn dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveRtCartesianSegment_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveRtCartesianSegment_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveRtCartesianSegment_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub executed_steps: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub elapsed_s: f64,

}



impl Default for MoveRtCartesianSegment_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveRtCartesianSegment_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveRtCartesianSegment_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveRtCartesianSegment_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/MoveRtCartesianSegment_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveRtCartesianPath_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__init(msg: *mut MoveRtCartesianPath_Request) -> bool;
    fn dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveRtCartesianPath_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveRtCartesianPath_Request>);
    fn dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveRtCartesianPath_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveRtCartesianPath_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__MoveRtCartesianPath_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveRtCartesianPath_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub waypoints: rosidl_runtime_rs::Sequence<geometry_msgs::msg::rmw::Pose>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub duration_s: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub speed_scale: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub max_linear_velocity: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub max_acceleration: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub max_angular_velocity: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub use_impedance: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stiffness: rosidl_runtime_rs::Sequence<f64>,

}



impl Default for MoveRtCartesianPath_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveRtCartesianPath_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveRtCartesianPath_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveRtCartesianPath_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveRtCartesianPath_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/MoveRtCartesianPath_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveRtCartesianPath_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveRtCartesianPath_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__init(msg: *mut MoveRtCartesianPath_Response) -> bool;
    fn dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveRtCartesianPath_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveRtCartesianPath_Response>);
    fn dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveRtCartesianPath_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveRtCartesianPath_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__MoveRtCartesianPath_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveRtCartesianPath_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub executed_steps: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub elapsed_s: f64,

}



impl Default for MoveRtCartesianPath_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveRtCartesianPath_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__MoveRtCartesianPath_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveRtCartesianPath_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveRtCartesianPath_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/MoveRtCartesianPath_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__MoveRtCartesianPath_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__OptimizeJointComfort_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__OptimizeJointComfort_Request__init(msg: *mut OptimizeJointComfort_Request) -> bool;
    fn dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<OptimizeJointComfort_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<OptimizeJointComfort_Request>);
    fn dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<OptimizeJointComfort_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<OptimizeJointComfort_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__OptimizeJointComfort_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct OptimizeJointComfort_Request {
    /// len=7
    pub margins_deg: rosidl_runtime_rs::Sequence<f32>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub max_iterations: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub learning_rate: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub weight_limit: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub weight_mid: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub weight_smooth: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub pose_tolerance_m: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub pose_tolerance_rad: f32,

    /// 0.0-1.0, 0 uses default
    pub speed: f32,

    /// 0 means default
    pub zone_mm: f32,

    /// apply motion if true
    pub move_: bool,

}



impl Default for OptimizeJointComfort_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__OptimizeJointComfort_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__OptimizeJointComfort_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for OptimizeJointComfort_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__OptimizeJointComfort_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for OptimizeJointComfort_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for OptimizeJointComfort_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/OptimizeJointComfort_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__OptimizeJointComfort_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__OptimizeJointComfort_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__OptimizeJointComfort_Response__init(msg: *mut OptimizeJointComfort_Response) -> bool;
    fn dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<OptimizeJointComfort_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<OptimizeJointComfort_Response>);
    fn dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<OptimizeJointComfort_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<OptimizeJointComfort_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__OptimizeJointComfort_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct OptimizeJointComfort_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub min_distance_before_deg: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub min_distance_after_deg: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub all_satisfied: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub iterations: i32,

}



impl Default for OptimizeJointComfort_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__OptimizeJointComfort_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__OptimizeJointComfort_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for OptimizeJointComfort_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__OptimizeJointComfort_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for OptimizeJointComfort_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for OptimizeJointComfort_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/OptimizeJointComfort_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__OptimizeJointComfort_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__ValidateTrajectory_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__ValidateTrajectory_Request__init(msg: *mut ValidateTrajectory_Request) -> bool;
    fn dexbot_interfaces_low__srv__ValidateTrajectory_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ValidateTrajectory_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__ValidateTrajectory_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ValidateTrajectory_Request>);
    fn dexbot_interfaces_low__srv__ValidateTrajectory_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ValidateTrajectory_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<ValidateTrajectory_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__ValidateTrajectory_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ValidateTrajectory_Request {
    /// Request
    pub header: std_msgs::msg::rmw::Header,

    /// 待验证轨迹
    pub trajectory: super::super::msg::rmw::TrajectoryCommand,

}



impl Default for ValidateTrajectory_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__ValidateTrajectory_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__ValidateTrajectory_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ValidateTrajectory_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__ValidateTrajectory_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__ValidateTrajectory_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__ValidateTrajectory_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ValidateTrajectory_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ValidateTrajectory_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/ValidateTrajectory_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__ValidateTrajectory_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__ValidateTrajectory_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__ValidateTrajectory_Response__init(msg: *mut ValidateTrajectory_Response) -> bool;
    fn dexbot_interfaces_low__srv__ValidateTrajectory_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ValidateTrajectory_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__ValidateTrajectory_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ValidateTrajectory_Response>);
    fn dexbot_interfaces_low__srv__ValidateTrajectory_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ValidateTrajectory_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<ValidateTrajectory_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__ValidateTrajectory_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ValidateTrajectory_Response {
    /// Response
    /// 轨迹是否有效
    pub valid: bool,

    /// 验证消息
    pub message: rosidl_runtime_rs::String,

    /// 违规项列表 (e.g., "joint_limit", "velocity_limit")
    pub violations: rosidl_runtime_rs::Sequence<rosidl_runtime_rs::String>,

    /// 验证耗时
    pub validation_time_ms: f32,

}



impl Default for ValidateTrajectory_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__ValidateTrajectory_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__ValidateTrajectory_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ValidateTrajectory_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__ValidateTrajectory_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__ValidateTrajectory_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__ValidateTrajectory_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ValidateTrajectory_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ValidateTrajectory_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/ValidateTrajectory_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__ValidateTrajectory_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandExecuteAction_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__HandExecuteAction_Request__init(msg: *mut HandExecuteAction_Request) -> bool;
    fn dexbot_interfaces_low__srv__HandExecuteAction_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<HandExecuteAction_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__HandExecuteAction_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<HandExecuteAction_Request>);
    fn dexbot_interfaces_low__srv__HandExecuteAction_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<HandExecuteAction_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<HandExecuteAction_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__HandExecuteAction_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandExecuteAction_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub action_name: rosidl_runtime_rs::String,

}



impl Default for HandExecuteAction_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__HandExecuteAction_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__HandExecuteAction_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for HandExecuteAction_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandExecuteAction_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandExecuteAction_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandExecuteAction_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for HandExecuteAction_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for HandExecuteAction_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/HandExecuteAction_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandExecuteAction_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandExecuteAction_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__HandExecuteAction_Response__init(msg: *mut HandExecuteAction_Response) -> bool;
    fn dexbot_interfaces_low__srv__HandExecuteAction_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<HandExecuteAction_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__HandExecuteAction_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<HandExecuteAction_Response>);
    fn dexbot_interfaces_low__srv__HandExecuteAction_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<HandExecuteAction_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<HandExecuteAction_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__HandExecuteAction_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandExecuteAction_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for HandExecuteAction_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__HandExecuteAction_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__HandExecuteAction_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for HandExecuteAction_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandExecuteAction_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandExecuteAction_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandExecuteAction_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for HandExecuteAction_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for HandExecuteAction_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/HandExecuteAction_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandExecuteAction_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandGetSnapshot_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__HandGetSnapshot_Request__init(msg: *mut HandGetSnapshot_Request) -> bool;
    fn dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<HandGetSnapshot_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<HandGetSnapshot_Request>);
    fn dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<HandGetSnapshot_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<HandGetSnapshot_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__HandGetSnapshot_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandGetSnapshot_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub structure_needs_at_least_one_member: u8,

}



impl Default for HandGetSnapshot_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__HandGetSnapshot_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__HandGetSnapshot_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for HandGetSnapshot_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandGetSnapshot_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for HandGetSnapshot_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for HandGetSnapshot_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/HandGetSnapshot_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandGetSnapshot_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandGetSnapshot_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__HandGetSnapshot_Response__init(msg: *mut HandGetSnapshot_Response) -> bool;
    fn dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<HandGetSnapshot_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<HandGetSnapshot_Response>);
    fn dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<HandGetSnapshot_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<HandGetSnapshot_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__HandGetSnapshot_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandGetSnapshot_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub timestamp: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub model: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub side: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub angle_pct: rosidl_runtime_rs::Sequence<f64>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub angle_u8: rosidl_runtime_rs::Sequence<u8>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub speed_pct: rosidl_runtime_rs::Sequence<f64>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub speed_u8: rosidl_runtime_rs::Sequence<u8>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub torque_pct: rosidl_runtime_rs::Sequence<f64>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub torque_u8: rosidl_runtime_rs::Sequence<u8>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub force_rows: u32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub force_cols: u32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub force_thumb_u8: rosidl_runtime_rs::Sequence<u8>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub force_index_u8: rosidl_runtime_rs::Sequence<u8>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub force_middle_u8: rosidl_runtime_rs::Sequence<u8>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub force_ring_u8: rosidl_runtime_rs::Sequence<u8>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub force_pinky_u8: rosidl_runtime_rs::Sequence<u8>,

}



impl Default for HandGetSnapshot_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__HandGetSnapshot_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__HandGetSnapshot_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for HandGetSnapshot_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandGetSnapshot_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for HandGetSnapshot_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for HandGetSnapshot_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/HandGetSnapshot_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandGetSnapshot_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandListActions_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__HandListActions_Request__init(msg: *mut HandListActions_Request) -> bool;
    fn dexbot_interfaces_low__srv__HandListActions_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<HandListActions_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__HandListActions_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<HandListActions_Request>);
    fn dexbot_interfaces_low__srv__HandListActions_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<HandListActions_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<HandListActions_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__HandListActions_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandListActions_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub structure_needs_at_least_one_member: u8,

}



impl Default for HandListActions_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__HandListActions_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__HandListActions_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for HandListActions_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandListActions_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandListActions_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandListActions_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for HandListActions_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for HandListActions_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/HandListActions_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandListActions_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandListActions_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__HandListActions_Response__init(msg: *mut HandListActions_Response) -> bool;
    fn dexbot_interfaces_low__srv__HandListActions_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<HandListActions_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__HandListActions_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<HandListActions_Response>);
    fn dexbot_interfaces_low__srv__HandListActions_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<HandListActions_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<HandListActions_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__HandListActions_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandListActions_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub actions: rosidl_runtime_rs::Sequence<rosidl_runtime_rs::String>,

}



impl Default for HandListActions_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__HandListActions_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__HandListActions_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for HandListActions_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandListActions_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandListActions_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandListActions_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for HandListActions_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for HandListActions_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/HandListActions_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandListActions_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandSetEffort_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__HandSetEffort_Request__init(msg: *mut HandSetEffort_Request) -> bool;
    fn dexbot_interfaces_low__srv__HandSetEffort_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<HandSetEffort_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__HandSetEffort_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<HandSetEffort_Request>);
    fn dexbot_interfaces_low__srv__HandSetEffort_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<HandSetEffort_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<HandSetEffort_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__HandSetEffort_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandSetEffort_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub values: rosidl_runtime_rs::Sequence<f64>,

}



impl Default for HandSetEffort_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__HandSetEffort_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__HandSetEffort_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for HandSetEffort_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandSetEffort_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandSetEffort_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandSetEffort_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for HandSetEffort_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for HandSetEffort_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/HandSetEffort_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandSetEffort_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandSetEffort_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__HandSetEffort_Response__init(msg: *mut HandSetEffort_Response) -> bool;
    fn dexbot_interfaces_low__srv__HandSetEffort_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<HandSetEffort_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__HandSetEffort_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<HandSetEffort_Response>);
    fn dexbot_interfaces_low__srv__HandSetEffort_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<HandSetEffort_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<HandSetEffort_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__HandSetEffort_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandSetEffort_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for HandSetEffort_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__HandSetEffort_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__HandSetEffort_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for HandSetEffort_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandSetEffort_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandSetEffort_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandSetEffort_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for HandSetEffort_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for HandSetEffort_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/HandSetEffort_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandSetEffort_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandSetPosition_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__HandSetPosition_Request__init(msg: *mut HandSetPosition_Request) -> bool;
    fn dexbot_interfaces_low__srv__HandSetPosition_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<HandSetPosition_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__HandSetPosition_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<HandSetPosition_Request>);
    fn dexbot_interfaces_low__srv__HandSetPosition_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<HandSetPosition_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<HandSetPosition_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__HandSetPosition_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandSetPosition_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub values: rosidl_runtime_rs::Sequence<f64>,

}



impl Default for HandSetPosition_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__HandSetPosition_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__HandSetPosition_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for HandSetPosition_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandSetPosition_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandSetPosition_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandSetPosition_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for HandSetPosition_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for HandSetPosition_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/HandSetPosition_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandSetPosition_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandSetPosition_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__HandSetPosition_Response__init(msg: *mut HandSetPosition_Response) -> bool;
    fn dexbot_interfaces_low__srv__HandSetPosition_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<HandSetPosition_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__HandSetPosition_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<HandSetPosition_Response>);
    fn dexbot_interfaces_low__srv__HandSetPosition_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<HandSetPosition_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<HandSetPosition_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__HandSetPosition_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandSetPosition_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for HandSetPosition_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__HandSetPosition_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__HandSetPosition_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for HandSetPosition_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandSetPosition_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandSetPosition_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandSetPosition_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for HandSetPosition_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for HandSetPosition_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/HandSetPosition_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandSetPosition_Response() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandSetVelocity_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__HandSetVelocity_Request__init(msg: *mut HandSetVelocity_Request) -> bool;
    fn dexbot_interfaces_low__srv__HandSetVelocity_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<HandSetVelocity_Request>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__HandSetVelocity_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<HandSetVelocity_Request>);
    fn dexbot_interfaces_low__srv__HandSetVelocity_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<HandSetVelocity_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<HandSetVelocity_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__HandSetVelocity_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandSetVelocity_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub values: rosidl_runtime_rs::Sequence<f64>,

}



impl Default for HandSetVelocity_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__HandSetVelocity_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__HandSetVelocity_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for HandSetVelocity_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandSetVelocity_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandSetVelocity_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandSetVelocity_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for HandSetVelocity_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for HandSetVelocity_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/HandSetVelocity_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandSetVelocity_Request() }
  }
}


#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandSetVelocity_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_low__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_low__srv__HandSetVelocity_Response__init(msg: *mut HandSetVelocity_Response) -> bool;
    fn dexbot_interfaces_low__srv__HandSetVelocity_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<HandSetVelocity_Response>, size: usize) -> bool;
    fn dexbot_interfaces_low__srv__HandSetVelocity_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<HandSetVelocity_Response>);
    fn dexbot_interfaces_low__srv__HandSetVelocity_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<HandSetVelocity_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<HandSetVelocity_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_low__srv__HandSetVelocity_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandSetVelocity_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for HandSetVelocity_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_low__srv__HandSetVelocity_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_low__srv__HandSetVelocity_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for HandSetVelocity_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandSetVelocity_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandSetVelocity_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_low__srv__HandSetVelocity_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for HandSetVelocity_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for HandSetVelocity_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_low/srv/HandSetVelocity_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_low__srv__HandSetVelocity_Response() }
  }
}






#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__ComputeIK() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__ComputeIK
#[allow(missing_docs, non_camel_case_types)]
pub struct ComputeIK;

impl rosidl_runtime_rs::Service for ComputeIK {
    type Request = ComputeIK_Request;
    type Response = ComputeIK_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__ComputeIK() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__GetRobotState() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__GetRobotState
#[allow(missing_docs, non_camel_case_types)]
pub struct GetRobotState;

impl rosidl_runtime_rs::Service for GetRobotState {
    type Request = GetRobotState_Request;
    type Response = GetRobotState_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__GetRobotState() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__GripperAction() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__GripperAction
#[allow(missing_docs, non_camel_case_types)]
pub struct GripperAction;

impl rosidl_runtime_rs::Service for GripperAction {
    type Request = GripperAction_Request;
    type Response = GripperAction_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__GripperAction() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__MoveCartesian() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__MoveCartesian
#[allow(missing_docs, non_camel_case_types)]
pub struct MoveCartesian;

impl rosidl_runtime_rs::Service for MoveCartesian {
    type Request = MoveCartesian_Request;
    type Response = MoveCartesian_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__MoveCartesian() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__MoveJoints() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__MoveJoints
#[allow(missing_docs, non_camel_case_types)]
pub struct MoveJoints;

impl rosidl_runtime_rs::Service for MoveJoints {
    type Request = MoveJoints_Request;
    type Response = MoveJoints_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__MoveJoints() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__MoveJointSequence() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__MoveJointSequence
#[allow(missing_docs, non_camel_case_types)]
pub struct MoveJointSequence;

impl rosidl_runtime_rs::Service for MoveJointSequence {
    type Request = MoveJointSequence_Request;
    type Response = MoveJointSequence_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__MoveJointSequence() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__EnableArm() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__EnableArm
#[allow(missing_docs, non_camel_case_types)]
pub struct EnableArm;

impl rosidl_runtime_rs::Service for EnableArm {
    type Request = EnableArm_Request;
    type Response = EnableArm_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__EnableArm() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__EmergencyStop() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__EmergencyStop
#[allow(missing_docs, non_camel_case_types)]
pub struct EmergencyStop;

impl rosidl_runtime_rs::Service for EmergencyStop {
    type Request = EmergencyStop_Request;
    type Response = EmergencyStop_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__EmergencyStop() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__StopMotion() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__StopMotion
#[allow(missing_docs, non_camel_case_types)]
pub struct StopMotion;

impl rosidl_runtime_rs::Service for StopMotion {
    type Request = StopMotion_Request;
    type Response = StopMotion_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__StopMotion() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__ClearErrors() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__ClearErrors
#[allow(missing_docs, non_camel_case_types)]
pub struct ClearErrors;

impl rosidl_runtime_rs::Service for ClearErrors {
    type Request = ClearErrors_Request;
    type Response = ClearErrors_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__ClearErrors() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__SetCollisionDetection() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__SetCollisionDetection
#[allow(missing_docs, non_camel_case_types)]
pub struct SetCollisionDetection;

impl rosidl_runtime_rs::Service for SetCollisionDetection {
    type Request = SetCollisionDetection_Request;
    type Response = SetCollisionDetection_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__SetCollisionDetection() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__StartCartesianJog() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__StartCartesianJog
#[allow(missing_docs, non_camel_case_types)]
pub struct StartCartesianJog;

impl rosidl_runtime_rs::Service for StartCartesianJog {
    type Request = StartCartesianJog_Request;
    type Response = StartCartesianJog_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__StartCartesianJog() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__StopCartesianJog() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__StopCartesianJog
#[allow(missing_docs, non_camel_case_types)]
pub struct StopCartesianJog;

impl rosidl_runtime_rs::Service for StopCartesianJog {
    type Request = StopCartesianJog_Request;
    type Response = StopCartesianJog_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__StopCartesianJog() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__StartRtFollow() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__StartRtFollow
#[allow(missing_docs, non_camel_case_types)]
pub struct StartRtFollow;

impl rosidl_runtime_rs::Service for StartRtFollow {
    type Request = StartRtFollow_Request;
    type Response = StartRtFollow_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__StartRtFollow() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__StopRtFollow() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__StopRtFollow
#[allow(missing_docs, non_camel_case_types)]
pub struct StopRtFollow;

impl rosidl_runtime_rs::Service for StopRtFollow {
    type Request = StopRtFollow_Request;
    type Response = StopRtFollow_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__StopRtFollow() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__StartRtCartesianStream() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__StartRtCartesianStream
#[allow(missing_docs, non_camel_case_types)]
pub struct StartRtCartesianStream;

impl rosidl_runtime_rs::Service for StartRtCartesianStream {
    type Request = StartRtCartesianStream_Request;
    type Response = StartRtCartesianStream_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__StartRtCartesianStream() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__StopRtCartesianStream() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__StopRtCartesianStream
#[allow(missing_docs, non_camel_case_types)]
pub struct StopRtCartesianStream;

impl rosidl_runtime_rs::Service for StopRtCartesianStream {
    type Request = StopRtCartesianStream_Request;
    type Response = StopRtCartesianStream_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__StopRtCartesianStream() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__MoveRtCartesianSegment() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__MoveRtCartesianSegment
#[allow(missing_docs, non_camel_case_types)]
pub struct MoveRtCartesianSegment;

impl rosidl_runtime_rs::Service for MoveRtCartesianSegment {
    type Request = MoveRtCartesianSegment_Request;
    type Response = MoveRtCartesianSegment_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__MoveRtCartesianSegment() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__MoveRtCartesianPath() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__MoveRtCartesianPath
#[allow(missing_docs, non_camel_case_types)]
pub struct MoveRtCartesianPath;

impl rosidl_runtime_rs::Service for MoveRtCartesianPath {
    type Request = MoveRtCartesianPath_Request;
    type Response = MoveRtCartesianPath_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__MoveRtCartesianPath() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__OptimizeJointComfort() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__OptimizeJointComfort
#[allow(missing_docs, non_camel_case_types)]
pub struct OptimizeJointComfort;

impl rosidl_runtime_rs::Service for OptimizeJointComfort {
    type Request = OptimizeJointComfort_Request;
    type Response = OptimizeJointComfort_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__OptimizeJointComfort() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__ValidateTrajectory() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__ValidateTrajectory
#[allow(missing_docs, non_camel_case_types)]
pub struct ValidateTrajectory;

impl rosidl_runtime_rs::Service for ValidateTrajectory {
    type Request = ValidateTrajectory_Request;
    type Response = ValidateTrajectory_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__ValidateTrajectory() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__HandExecuteAction() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__HandExecuteAction
#[allow(missing_docs, non_camel_case_types)]
pub struct HandExecuteAction;

impl rosidl_runtime_rs::Service for HandExecuteAction {
    type Request = HandExecuteAction_Request;
    type Response = HandExecuteAction_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__HandExecuteAction() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__HandGetSnapshot() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__HandGetSnapshot
#[allow(missing_docs, non_camel_case_types)]
pub struct HandGetSnapshot;

impl rosidl_runtime_rs::Service for HandGetSnapshot {
    type Request = HandGetSnapshot_Request;
    type Response = HandGetSnapshot_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__HandGetSnapshot() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__HandListActions() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__HandListActions
#[allow(missing_docs, non_camel_case_types)]
pub struct HandListActions;

impl rosidl_runtime_rs::Service for HandListActions {
    type Request = HandListActions_Request;
    type Response = HandListActions_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__HandListActions() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__HandSetEffort() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__HandSetEffort
#[allow(missing_docs, non_camel_case_types)]
pub struct HandSetEffort;

impl rosidl_runtime_rs::Service for HandSetEffort {
    type Request = HandSetEffort_Request;
    type Response = HandSetEffort_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__HandSetEffort() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__HandSetPosition() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__HandSetPosition
#[allow(missing_docs, non_camel_case_types)]
pub struct HandSetPosition;

impl rosidl_runtime_rs::Service for HandSetPosition {
    type Request = HandSetPosition_Request;
    type Response = HandSetPosition_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__HandSetPosition() }
    }
}




#[link(name = "dexbot_interfaces_low__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__HandSetVelocity() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_low__srv__HandSetVelocity
#[allow(missing_docs, non_camel_case_types)]
pub struct HandSetVelocity;

impl rosidl_runtime_rs::Service for HandSetVelocity {
    type Request = HandSetVelocity_Request;
    type Response = HandSetVelocity_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_low__srv__HandSetVelocity() }
    }
}


