
#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};


#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_lbot_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__init(msg: *mut MoveToPreparePose_Goal) -> bool;
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_Goal>, size: usize) -> bool;
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_Goal>);
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveToPreparePose_Goal>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_Goal>) -> bool;
}

// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveToPreparePose_Goal {

    // This member is not documented.
    #[allow(missing_docs)]
    pub plane_angle_deg: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub use_vision: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub manual_target_pose: geometry_msgs::msg::rmw::Pose,


    // This member is not documented.
    #[allow(missing_docs)]
    pub offset_a: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub vertical_offset: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub edge_align: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub timeout_s: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub candidate_count: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub preview_steps: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub cut_depth: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub safety_margin_deg: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub joint_speed: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub arrival_tolerance_deg: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub arrival_timeout_s: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub staged_motion_enable: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub staged_via_progress: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub staged_orientation_slerp: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub staged_zone_mm: i32,

}



impl Default for MoveToPreparePose_Goal {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveToPreparePose_Goal {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveToPreparePose_Goal {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveToPreparePose_Goal where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_lbot_interfaces/action/MoveToPreparePose_Goal";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal() }
  }
}


#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_Result() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_lbot_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__init(msg: *mut MoveToPreparePose_Result) -> bool;
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_Result>, size: usize) -> bool;
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_Result>);
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveToPreparePose_Result>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_Result>) -> bool;
}

// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose_Result
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveToPreparePose_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub reached_tcp_pose: geometry_msgs::msg::rmw::Pose,


    // This member is not documented.
    #[allow(missing_docs)]
    pub reached_joints: rosidl_runtime_rs::Sequence<f64>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub position_error_mm: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for MoveToPreparePose_Result {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveToPreparePose_Result {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveToPreparePose_Result {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveToPreparePose_Result where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_lbot_interfaces/action/MoveToPreparePose_Result";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_Result() }
  }
}


#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_lbot_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__init(msg: *mut MoveToPreparePose_Feedback) -> bool;
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_Feedback>, size: usize) -> bool;
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_Feedback>);
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveToPreparePose_Feedback>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_Feedback>) -> bool;
}

// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveToPreparePose_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub current_phase: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub progress: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub position_error_mm: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub current_joints: rosidl_runtime_rs::Sequence<f64>,

}



impl Default for MoveToPreparePose_Feedback {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveToPreparePose_Feedback {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveToPreparePose_Feedback {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveToPreparePose_Feedback where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_lbot_interfaces/action/MoveToPreparePose_Feedback";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback() }
  }
}


#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_lbot_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__init(msg: *mut MoveToPreparePose_FeedbackMessage) -> bool;
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_FeedbackMessage>, size: usize) -> bool;
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_FeedbackMessage>);
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveToPreparePose_FeedbackMessage>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_FeedbackMessage>) -> bool;
}

// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveToPreparePose_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::super::action::rmw::MoveToPreparePose_Feedback,

}



impl Default for MoveToPreparePose_FeedbackMessage {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveToPreparePose_FeedbackMessage {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveToPreparePose_FeedbackMessage {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveToPreparePose_FeedbackMessage where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_lbot_interfaces/action/MoveToPreparePose_FeedbackMessage";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage() }
  }
}


#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_lbot_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal__init(msg: *mut ExecuteKnifeCut_Goal) -> bool;
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_Goal>, size: usize) -> bool;
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_Goal>);
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteKnifeCut_Goal>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_Goal>) -> bool;
}

// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteKnifeCut_Goal {

    // This member is not documented.
    #[allow(missing_docs)]
    pub phase_name: rosidl_runtime_rs::String,

}



impl Default for ExecuteKnifeCut_Goal {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteKnifeCut_Goal {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteKnifeCut_Goal {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteKnifeCut_Goal where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_lbot_interfaces/action/ExecuteKnifeCut_Goal";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal() }
  }
}


#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_lbot_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result__init(msg: *mut ExecuteKnifeCut_Result) -> bool;
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_Result>, size: usize) -> bool;
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_Result>);
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteKnifeCut_Result>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_Result>) -> bool;
}

// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteKnifeCut_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub executed_waypoints: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub elapsed_s: f64,

}



impl Default for ExecuteKnifeCut_Result {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteKnifeCut_Result {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteKnifeCut_Result {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteKnifeCut_Result where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_lbot_interfaces/action/ExecuteKnifeCut_Result";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result() }
  }
}


#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_lbot_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback__init(msg: *mut ExecuteKnifeCut_Feedback) -> bool;
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_Feedback>, size: usize) -> bool;
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_Feedback>);
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteKnifeCut_Feedback>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_Feedback>) -> bool;
}

// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteKnifeCut_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub current_phase: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub progress: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub waypoint_index: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub waypoint_count: i32,

}



impl Default for ExecuteKnifeCut_Feedback {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteKnifeCut_Feedback {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteKnifeCut_Feedback {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteKnifeCut_Feedback where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_lbot_interfaces/action/ExecuteKnifeCut_Feedback";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback() }
  }
}


#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_lbot_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage__init(msg: *mut ExecuteKnifeCut_FeedbackMessage) -> bool;
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_FeedbackMessage>, size: usize) -> bool;
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_FeedbackMessage>);
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteKnifeCut_FeedbackMessage>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_FeedbackMessage>) -> bool;
}

// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteKnifeCut_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::super::action::rmw::ExecuteKnifeCut_Feedback,

}



impl Default for ExecuteKnifeCut_FeedbackMessage {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteKnifeCut_FeedbackMessage {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteKnifeCut_FeedbackMessage {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteKnifeCut_FeedbackMessage where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_lbot_interfaces/action/ExecuteKnifeCut_FeedbackMessage";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage() }
  }
}




#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_lbot_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__init(msg: *mut MoveToPreparePose_SendGoal_Request) -> bool;
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_SendGoal_Request>, size: usize) -> bool;
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_SendGoal_Request>);
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveToPreparePose_SendGoal_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_SendGoal_Request>) -> bool;
}

// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveToPreparePose_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::super::action::rmw::MoveToPreparePose_Goal,

}



impl Default for MoveToPreparePose_SendGoal_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveToPreparePose_SendGoal_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveToPreparePose_SendGoal_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveToPreparePose_SendGoal_Request where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_lbot_interfaces/action/MoveToPreparePose_SendGoal_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request() }
  }
}


#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_lbot_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__init(msg: *mut MoveToPreparePose_SendGoal_Response) -> bool;
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_SendGoal_Response>, size: usize) -> bool;
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_SendGoal_Response>);
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveToPreparePose_SendGoal_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_SendGoal_Response>) -> bool;
}

// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveToPreparePose_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::rmw::Time,

}



impl Default for MoveToPreparePose_SendGoal_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveToPreparePose_SendGoal_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveToPreparePose_SendGoal_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveToPreparePose_SendGoal_Response where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_lbot_interfaces/action/MoveToPreparePose_SendGoal_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response() }
  }
}


#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_lbot_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__init(msg: *mut MoveToPreparePose_GetResult_Request) -> bool;
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_GetResult_Request>, size: usize) -> bool;
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_GetResult_Request>);
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveToPreparePose_GetResult_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_GetResult_Request>) -> bool;
}

// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveToPreparePose_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,

}



impl Default for MoveToPreparePose_GetResult_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveToPreparePose_GetResult_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveToPreparePose_GetResult_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveToPreparePose_GetResult_Request where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_lbot_interfaces/action/MoveToPreparePose_GetResult_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request() }
  }
}


#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_lbot_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__init(msg: *mut MoveToPreparePose_GetResult_Response) -> bool;
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_GetResult_Response>, size: usize) -> bool;
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_GetResult_Response>);
    fn cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveToPreparePose_GetResult_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveToPreparePose_GetResult_Response>) -> bool;
}

// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveToPreparePose_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::super::action::rmw::MoveToPreparePose_Result,

}



impl Default for MoveToPreparePose_GetResult_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveToPreparePose_GetResult_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveToPreparePose_GetResult_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveToPreparePose_GetResult_Response where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_lbot_interfaces/action/MoveToPreparePose_GetResult_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response() }
  }
}


#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_lbot_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request__init(msg: *mut ExecuteKnifeCut_SendGoal_Request) -> bool;
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_SendGoal_Request>, size: usize) -> bool;
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_SendGoal_Request>);
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteKnifeCut_SendGoal_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_SendGoal_Request>) -> bool;
}

// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteKnifeCut_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::super::action::rmw::ExecuteKnifeCut_Goal,

}



impl Default for ExecuteKnifeCut_SendGoal_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteKnifeCut_SendGoal_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteKnifeCut_SendGoal_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteKnifeCut_SendGoal_Request where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_lbot_interfaces/action/ExecuteKnifeCut_SendGoal_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request() }
  }
}


#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_lbot_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response__init(msg: *mut ExecuteKnifeCut_SendGoal_Response) -> bool;
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_SendGoal_Response>, size: usize) -> bool;
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_SendGoal_Response>);
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteKnifeCut_SendGoal_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_SendGoal_Response>) -> bool;
}

// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteKnifeCut_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::rmw::Time,

}



impl Default for ExecuteKnifeCut_SendGoal_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteKnifeCut_SendGoal_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteKnifeCut_SendGoal_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteKnifeCut_SendGoal_Response where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_lbot_interfaces/action/ExecuteKnifeCut_SendGoal_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response() }
  }
}


#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_lbot_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request__init(msg: *mut ExecuteKnifeCut_GetResult_Request) -> bool;
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_GetResult_Request>, size: usize) -> bool;
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_GetResult_Request>);
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteKnifeCut_GetResult_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_GetResult_Request>) -> bool;
}

// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteKnifeCut_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,

}



impl Default for ExecuteKnifeCut_GetResult_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteKnifeCut_GetResult_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteKnifeCut_GetResult_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteKnifeCut_GetResult_Request where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_lbot_interfaces/action/ExecuteKnifeCut_GetResult_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request() }
  }
}


#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_lbot_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response__init(msg: *mut ExecuteKnifeCut_GetResult_Response) -> bool;
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_GetResult_Response>, size: usize) -> bool;
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_GetResult_Response>);
    fn cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteKnifeCut_GetResult_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteKnifeCut_GetResult_Response>) -> bool;
}

// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteKnifeCut_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::super::action::rmw::ExecuteKnifeCut_Result,

}



impl Default for ExecuteKnifeCut_GetResult_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteKnifeCut_GetResult_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteKnifeCut_GetResult_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteKnifeCut_GetResult_Response where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_lbot_interfaces/action/ExecuteKnifeCut_GetResult_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response() }
  }
}






#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal
#[allow(missing_docs, non_camel_case_types)]
pub struct MoveToPreparePose_SendGoal;

impl rosidl_runtime_rs::Service for MoveToPreparePose_SendGoal {
    type Request = MoveToPreparePose_SendGoal_Request;
    type Response = MoveToPreparePose_SendGoal_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal() }
    }
}




#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult
#[allow(missing_docs, non_camel_case_types)]
pub struct MoveToPreparePose_GetResult;

impl rosidl_runtime_rs::Service for MoveToPreparePose_GetResult {
    type Request = MoveToPreparePose_GetResult_Request;
    type Response = MoveToPreparePose_GetResult_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult() }
    }
}




#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal
#[allow(missing_docs, non_camel_case_types)]
pub struct ExecuteKnifeCut_SendGoal;

impl rosidl_runtime_rs::Service for ExecuteKnifeCut_SendGoal {
    type Request = ExecuteKnifeCut_SendGoal_Request;
    type Response = ExecuteKnifeCut_SendGoal_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal() }
    }
}




#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult
#[allow(missing_docs, non_camel_case_types)]
pub struct ExecuteKnifeCut_GetResult;

impl rosidl_runtime_rs::Service for ExecuteKnifeCut_GetResult {
    type Request = ExecuteKnifeCut_GetResult_Request;
    type Response = ExecuteKnifeCut_GetResult_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult() }
    }
}


