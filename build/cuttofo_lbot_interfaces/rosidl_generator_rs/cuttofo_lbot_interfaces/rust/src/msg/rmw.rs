#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};


#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__msg__TofuState() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_lbot_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_lbot_interfaces__msg__TofuState__init(msg: *mut TofuState) -> bool;
    fn cuttofo_lbot_interfaces__msg__TofuState__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<TofuState>, size: usize) -> bool;
    fn cuttofo_lbot_interfaces__msg__TofuState__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<TofuState>);
    fn cuttofo_lbot_interfaces__msg__TofuState__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<TofuState>, out_seq: *mut rosidl_runtime_rs::Sequence<TofuState>) -> bool;
}

// Corresponds to cuttofo_lbot_interfaces__msg__TofuState
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct TofuState {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,


    // This member is not documented.
    #[allow(missing_docs)]
    pub pose: geometry_msgs::msg::rmw::Pose,


    // This member is not documented.
    #[allow(missing_docs)]
    pub extents: [f32; 3],


    // This member is not documented.
    #[allow(missing_docs)]
    pub confidence: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub top_corners: rosidl_runtime_rs::Sequence<geometry_msgs::msg::rmw::Point>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub edge_dir: geometry_msgs::msg::rmw::Vector3,


    // This member is not documented.
    #[allow(missing_docs)]
    pub tcp_target: geometry_msgs::msg::rmw::Point,


    // This member is not documented.
    #[allow(missing_docs)]
    pub top_y: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub health_state: u8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub last_update_age: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stable_frames: u32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub source_status: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub lost_reason: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub is_valid: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub object_id: u32,

}

impl TofuState {

    // This constant is not documented.
    #[allow(missing_docs)]
    pub const HEALTH_TRACKING: u8 = 0;


    // This constant is not documented.
    #[allow(missing_docs)]
    pub const HEALTH_STALE: u8 = 1;


    // This constant is not documented.
    #[allow(missing_docs)]
    pub const HEALTH_LOST: u8 = 2;

}


impl Default for TofuState {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_lbot_interfaces__msg__TofuState__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_lbot_interfaces__msg__TofuState__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for TofuState {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__msg__TofuState__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__msg__TofuState__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__msg__TofuState__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for TofuState {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for TofuState where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_lbot_interfaces/msg/TofuState";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__msg__TofuState() }
  }
}


