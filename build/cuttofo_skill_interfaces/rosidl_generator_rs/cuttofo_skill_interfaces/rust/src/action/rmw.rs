
#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__init(msg: *mut ExecuteTofuPrepare_Goal) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_Goal>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_Goal>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_Goal>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_Goal>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuPrepare_Goal {

    // This member is not documented.
    #[allow(missing_docs)]
    pub profile: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub use_vision: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub manual_target_pose: geometry_msgs::msg::rmw::Pose,


    // This member is not documented.
    #[allow(missing_docs)]
    pub plane_angle_deg: f64,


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
    pub fk_verify: bool,

}



impl Default for ExecuteTofuPrepare_Goal {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuPrepare_Goal {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuPrepare_Goal {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuPrepare_Goal where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuPrepare_Goal";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__init(msg: *mut ExecuteTofuPrepare_Result) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_Result>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_Result>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_Result>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_Result>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuPrepare_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_code: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_tag: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stage_path: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub reached_tcp_pose: geometry_msgs::msg::rmw::Pose,


    // This member is not documented.
    #[allow(missing_docs)]
    pub reached_joints: rosidl_runtime_rs::Sequence<f64>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub position_error_mm: f64,

}



impl Default for ExecuteTofuPrepare_Result {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuPrepare_Result {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuPrepare_Result {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuPrepare_Result where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuPrepare_Result";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__init(msg: *mut ExecuteTofuPrepare_Feedback) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_Feedback>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_Feedback>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_Feedback>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_Feedback>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuPrepare_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub current_stage: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub progress: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub current_joints: rosidl_runtime_rs::Sequence<f64>,

}



impl Default for ExecuteTofuPrepare_Feedback {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuPrepare_Feedback {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuPrepare_Feedback {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuPrepare_Feedback where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuPrepare_Feedback";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__init(msg: *mut ExecuteTofuPrepare_FeedbackMessage) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_FeedbackMessage>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_FeedbackMessage>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_FeedbackMessage>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_FeedbackMessage>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuPrepare_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::super::action::rmw::ExecuteTofuPrepare_Feedback,

}



impl Default for ExecuteTofuPrepare_FeedbackMessage {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuPrepare_FeedbackMessage {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuPrepare_FeedbackMessage {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuPrepare_FeedbackMessage where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuPrepare_FeedbackMessage";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Goal() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Goal__init(msg: *mut ExecuteTofuCutRound_Goal) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Goal__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_Goal>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Goal__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_Goal>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Goal__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_Goal>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_Goal>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Goal
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuCutRound_Goal {

    // This member is not documented.
    #[allow(missing_docs)]
    pub profile: rosidl_runtime_rs::String,

}



impl Default for ExecuteTofuCutRound_Goal {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Goal__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Goal__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuCutRound_Goal {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Goal__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Goal__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Goal__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuCutRound_Goal {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuCutRound_Goal where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuCutRound_Goal";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Goal() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Result() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Result__init(msg: *mut ExecuteTofuCutRound_Result) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Result__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_Result>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Result__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_Result>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Result__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_Result>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_Result>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Result
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuCutRound_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_code: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_tag: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stage_path: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub executed_waypoints: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub elapsed_s: f64,

}



impl Default for ExecuteTofuCutRound_Result {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Result__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Result__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuCutRound_Result {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Result__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Result__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Result__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuCutRound_Result {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuCutRound_Result where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuCutRound_Result";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Result() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Feedback() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Feedback__init(msg: *mut ExecuteTofuCutRound_Feedback) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Feedback__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_Feedback>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Feedback__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_Feedback>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Feedback__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_Feedback>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_Feedback>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Feedback
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuCutRound_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub current_stage: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub progress: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub waypoint_index: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub waypoint_count: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub waiting_for_resume: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub round_index: i32,

}



impl Default for ExecuteTofuCutRound_Feedback {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Feedback__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Feedback__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuCutRound_Feedback {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Feedback__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Feedback__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Feedback__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuCutRound_Feedback {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuCutRound_Feedback where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuCutRound_Feedback";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Feedback() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_FeedbackMessage() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_FeedbackMessage__init(msg: *mut ExecuteTofuCutRound_FeedbackMessage) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_FeedbackMessage__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_FeedbackMessage>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_FeedbackMessage__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_FeedbackMessage>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_FeedbackMessage__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_FeedbackMessage>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_FeedbackMessage>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_FeedbackMessage
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuCutRound_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::super::action::rmw::ExecuteTofuCutRound_Feedback,

}



impl Default for ExecuteTofuCutRound_FeedbackMessage {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuCutRound_FeedbackMessage__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_FeedbackMessage__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuCutRound_FeedbackMessage {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_FeedbackMessage__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_FeedbackMessage__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_FeedbackMessage__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuCutRound_FeedbackMessage {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuCutRound_FeedbackMessage where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuCutRound_FeedbackMessage";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_FeedbackMessage() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__init(msg: *mut ExecuteTofuVerticalCut_Goal) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_Goal>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_Goal>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_Goal>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_Goal>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuVerticalCut_Goal {

    // This member is not documented.
    #[allow(missing_docs)]
    pub profile: rosidl_runtime_rs::String,

}



impl Default for ExecuteTofuVerticalCut_Goal {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuVerticalCut_Goal {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuVerticalCut_Goal {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuVerticalCut_Goal where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuVerticalCut_Goal";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__init(msg: *mut ExecuteTofuVerticalCut_Result) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_Result>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_Result>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_Result>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_Result>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuVerticalCut_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_code: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_tag: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stage_path: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub executed_waypoints: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub elapsed_s: f64,

}



impl Default for ExecuteTofuVerticalCut_Result {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuVerticalCut_Result {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuVerticalCut_Result {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuVerticalCut_Result where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuVerticalCut_Result";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__init(msg: *mut ExecuteTofuVerticalCut_Feedback) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_Feedback>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_Feedback>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_Feedback>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_Feedback>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuVerticalCut_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub current_stage: rosidl_runtime_rs::String,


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



impl Default for ExecuteTofuVerticalCut_Feedback {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuVerticalCut_Feedback {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuVerticalCut_Feedback {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuVerticalCut_Feedback where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuVerticalCut_Feedback";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__init(msg: *mut ExecuteTofuVerticalCut_FeedbackMessage) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_FeedbackMessage>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_FeedbackMessage>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_FeedbackMessage>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_FeedbackMessage>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuVerticalCut_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::super::action::rmw::ExecuteTofuVerticalCut_Feedback,

}



impl Default for ExecuteTofuVerticalCut_FeedbackMessage {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuVerticalCut_FeedbackMessage {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuVerticalCut_FeedbackMessage {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuVerticalCut_FeedbackMessage where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuVerticalCut_FeedbackMessage";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal__init(msg: *mut ExecuteHandleApproach_Goal) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_Goal>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_Goal>);
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteHandleApproach_Goal>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_Goal>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteHandleApproach_Goal {

    // This member is not documented.
    #[allow(missing_docs)]
    pub profile: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub use_perception: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub handle_pose: geometry_msgs::msg::rmw::Pose,


    // This member is not documented.
    #[allow(missing_docs)]
    pub lock_timeout_s: f64,

}



impl Default for ExecuteHandleApproach_Goal {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteHandleApproach_Goal {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteHandleApproach_Goal {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteHandleApproach_Goal where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteHandleApproach_Goal";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result__init(msg: *mut ExecuteHandleApproach_Result) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_Result>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_Result>);
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteHandleApproach_Result>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_Result>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteHandleApproach_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_code: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_tag: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stage_path: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub final_tcp_pose: geometry_msgs::msg::rmw::Pose,

}



impl Default for ExecuteHandleApproach_Result {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteHandleApproach_Result {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteHandleApproach_Result {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteHandleApproach_Result where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteHandleApproach_Result";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback__init(msg: *mut ExecuteHandleApproach_Feedback) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_Feedback>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_Feedback>);
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteHandleApproach_Feedback>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_Feedback>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteHandleApproach_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub current_stage: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub progress: f32,

}



impl Default for ExecuteHandleApproach_Feedback {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteHandleApproach_Feedback {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteHandleApproach_Feedback {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteHandleApproach_Feedback where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteHandleApproach_Feedback";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage__init(msg: *mut ExecuteHandleApproach_FeedbackMessage) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_FeedbackMessage>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_FeedbackMessage>);
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteHandleApproach_FeedbackMessage>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_FeedbackMessage>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteHandleApproach_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::super::action::rmw::ExecuteHandleApproach_Feedback,

}



impl Default for ExecuteHandleApproach_FeedbackMessage {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteHandleApproach_FeedbackMessage {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteHandleApproach_FeedbackMessage {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteHandleApproach_FeedbackMessage where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteHandleApproach_FeedbackMessage";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_Goal() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_Goal__init(msg: *mut ExecuteCucumberHold_Goal) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_Goal__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_Goal>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_Goal__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_Goal>);
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_Goal__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteCucumberHold_Goal>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_Goal>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold_Goal
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteCucumberHold_Goal {

    // This member is not documented.
    #[allow(missing_docs)]
    pub profile: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub use_vision: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub timeout_s: f64,

}



impl Default for ExecuteCucumberHold_Goal {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteCucumberHold_Goal__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteCucumberHold_Goal__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteCucumberHold_Goal {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_Goal__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_Goal__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_Goal__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteCucumberHold_Goal {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteCucumberHold_Goal where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteCucumberHold_Goal";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_Goal() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_Result() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_Result__init(msg: *mut ExecuteCucumberHold_Result) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_Result__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_Result>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_Result__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_Result>);
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_Result__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteCucumberHold_Result>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_Result>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold_Result
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteCucumberHold_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_code: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_tag: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stage_path: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub hold_point_right: geometry_msgs::msg::rmw::Point,


    // This member is not documented.
    #[allow(missing_docs)]
    pub hold_point_left: geometry_msgs::msg::rmw::Point,

}



impl Default for ExecuteCucumberHold_Result {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteCucumberHold_Result__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteCucumberHold_Result__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteCucumberHold_Result {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_Result__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_Result__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_Result__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteCucumberHold_Result {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteCucumberHold_Result where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteCucumberHold_Result";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_Result() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_Feedback() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_Feedback__init(msg: *mut ExecuteCucumberHold_Feedback) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_Feedback__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_Feedback>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_Feedback__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_Feedback>);
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_Feedback__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteCucumberHold_Feedback>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_Feedback>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold_Feedback
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteCucumberHold_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub current_stage: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub progress: f32,

}



impl Default for ExecuteCucumberHold_Feedback {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteCucumberHold_Feedback__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteCucumberHold_Feedback__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteCucumberHold_Feedback {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_Feedback__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_Feedback__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_Feedback__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteCucumberHold_Feedback {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteCucumberHold_Feedback where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteCucumberHold_Feedback";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_Feedback() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_FeedbackMessage() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_FeedbackMessage__init(msg: *mut ExecuteCucumberHold_FeedbackMessage) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_FeedbackMessage__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_FeedbackMessage>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_FeedbackMessage__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_FeedbackMessage>);
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_FeedbackMessage__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteCucumberHold_FeedbackMessage>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_FeedbackMessage>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold_FeedbackMessage
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteCucumberHold_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::super::action::rmw::ExecuteCucumberHold_Feedback,

}



impl Default for ExecuteCucumberHold_FeedbackMessage {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteCucumberHold_FeedbackMessage__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteCucumberHold_FeedbackMessage__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteCucumberHold_FeedbackMessage {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_FeedbackMessage__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_FeedbackMessage__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_FeedbackMessage__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteCucumberHold_FeedbackMessage {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteCucumberHold_FeedbackMessage where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteCucumberHold_FeedbackMessage";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_FeedbackMessage() }
  }
}




#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__init(msg: *mut ExecuteTofuPrepare_SendGoal_Request) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_SendGoal_Request>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_SendGoal_Request>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_SendGoal_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_SendGoal_Request>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuPrepare_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::super::action::rmw::ExecuteTofuPrepare_Goal,

}



impl Default for ExecuteTofuPrepare_SendGoal_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuPrepare_SendGoal_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuPrepare_SendGoal_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuPrepare_SendGoal_Request where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuPrepare_SendGoal_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__init(msg: *mut ExecuteTofuPrepare_SendGoal_Response) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_SendGoal_Response>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_SendGoal_Response>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_SendGoal_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_SendGoal_Response>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuPrepare_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::rmw::Time,

}



impl Default for ExecuteTofuPrepare_SendGoal_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuPrepare_SendGoal_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuPrepare_SendGoal_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuPrepare_SendGoal_Response where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuPrepare_SendGoal_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__init(msg: *mut ExecuteTofuPrepare_GetResult_Request) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_GetResult_Request>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_GetResult_Request>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_GetResult_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_GetResult_Request>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuPrepare_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,

}



impl Default for ExecuteTofuPrepare_GetResult_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuPrepare_GetResult_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuPrepare_GetResult_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuPrepare_GetResult_Request where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuPrepare_GetResult_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__init(msg: *mut ExecuteTofuPrepare_GetResult_Response) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_GetResult_Response>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_GetResult_Response>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_GetResult_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuPrepare_GetResult_Response>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuPrepare_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::super::action::rmw::ExecuteTofuPrepare_Result,

}



impl Default for ExecuteTofuPrepare_GetResult_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuPrepare_GetResult_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuPrepare_GetResult_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuPrepare_GetResult_Response where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuPrepare_GetResult_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Request() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Request__init(msg: *mut ExecuteTofuCutRound_SendGoal_Request) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_SendGoal_Request>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_SendGoal_Request>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_SendGoal_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_SendGoal_Request>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuCutRound_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::super::action::rmw::ExecuteTofuCutRound_Goal,

}



impl Default for ExecuteTofuCutRound_SendGoal_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Request__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuCutRound_SendGoal_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuCutRound_SendGoal_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuCutRound_SendGoal_Request where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuCutRound_SendGoal_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Request() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Response() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Response__init(msg: *mut ExecuteTofuCutRound_SendGoal_Response) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_SendGoal_Response>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_SendGoal_Response>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_SendGoal_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_SendGoal_Response>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuCutRound_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::rmw::Time,

}



impl Default for ExecuteTofuCutRound_SendGoal_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Response__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuCutRound_SendGoal_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuCutRound_SendGoal_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuCutRound_SendGoal_Response where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuCutRound_SendGoal_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Response() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Request() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Request__init(msg: *mut ExecuteTofuCutRound_GetResult_Request) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_GetResult_Request>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_GetResult_Request>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_GetResult_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_GetResult_Request>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuCutRound_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,

}



impl Default for ExecuteTofuCutRound_GetResult_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Request__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuCutRound_GetResult_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuCutRound_GetResult_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuCutRound_GetResult_Request where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuCutRound_GetResult_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Request() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Response() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Response__init(msg: *mut ExecuteTofuCutRound_GetResult_Response) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_GetResult_Response>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_GetResult_Response>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_GetResult_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuCutRound_GetResult_Response>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuCutRound_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::super::action::rmw::ExecuteTofuCutRound_Result,

}



impl Default for ExecuteTofuCutRound_GetResult_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Response__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuCutRound_GetResult_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuCutRound_GetResult_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuCutRound_GetResult_Response where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuCutRound_GetResult_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Response() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__init(msg: *mut ExecuteTofuVerticalCut_SendGoal_Request) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_SendGoal_Request>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_SendGoal_Request>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_SendGoal_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_SendGoal_Request>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuVerticalCut_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::super::action::rmw::ExecuteTofuVerticalCut_Goal,

}



impl Default for ExecuteTofuVerticalCut_SendGoal_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuVerticalCut_SendGoal_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuVerticalCut_SendGoal_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuVerticalCut_SendGoal_Request where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuVerticalCut_SendGoal_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__init(msg: *mut ExecuteTofuVerticalCut_SendGoal_Response) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_SendGoal_Response>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_SendGoal_Response>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_SendGoal_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_SendGoal_Response>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuVerticalCut_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::rmw::Time,

}



impl Default for ExecuteTofuVerticalCut_SendGoal_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuVerticalCut_SendGoal_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuVerticalCut_SendGoal_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuVerticalCut_SendGoal_Response where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuVerticalCut_SendGoal_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__init(msg: *mut ExecuteTofuVerticalCut_GetResult_Request) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_GetResult_Request>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_GetResult_Request>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_GetResult_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_GetResult_Request>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuVerticalCut_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,

}



impl Default for ExecuteTofuVerticalCut_GetResult_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuVerticalCut_GetResult_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuVerticalCut_GetResult_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuVerticalCut_GetResult_Request where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuVerticalCut_GetResult_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__init(msg: *mut ExecuteTofuVerticalCut_GetResult_Response) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_GetResult_Response>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_GetResult_Response>);
    fn cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_GetResult_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteTofuVerticalCut_GetResult_Response>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuVerticalCut_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::super::action::rmw::ExecuteTofuVerticalCut_Result,

}



impl Default for ExecuteTofuVerticalCut_GetResult_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteTofuVerticalCut_GetResult_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuVerticalCut_GetResult_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteTofuVerticalCut_GetResult_Response where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteTofuVerticalCut_GetResult_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request__init(msg: *mut ExecuteHandleApproach_SendGoal_Request) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_SendGoal_Request>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_SendGoal_Request>);
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteHandleApproach_SendGoal_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_SendGoal_Request>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteHandleApproach_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::super::action::rmw::ExecuteHandleApproach_Goal,

}



impl Default for ExecuteHandleApproach_SendGoal_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteHandleApproach_SendGoal_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteHandleApproach_SendGoal_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteHandleApproach_SendGoal_Request where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteHandleApproach_SendGoal_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response__init(msg: *mut ExecuteHandleApproach_SendGoal_Response) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_SendGoal_Response>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_SendGoal_Response>);
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteHandleApproach_SendGoal_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_SendGoal_Response>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteHandleApproach_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::rmw::Time,

}



impl Default for ExecuteHandleApproach_SendGoal_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteHandleApproach_SendGoal_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteHandleApproach_SendGoal_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteHandleApproach_SendGoal_Response where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteHandleApproach_SendGoal_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request__init(msg: *mut ExecuteHandleApproach_GetResult_Request) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_GetResult_Request>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_GetResult_Request>);
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteHandleApproach_GetResult_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_GetResult_Request>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteHandleApproach_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,

}



impl Default for ExecuteHandleApproach_GetResult_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteHandleApproach_GetResult_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteHandleApproach_GetResult_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteHandleApproach_GetResult_Request where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteHandleApproach_GetResult_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response__init(msg: *mut ExecuteHandleApproach_GetResult_Response) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_GetResult_Response>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_GetResult_Response>);
    fn cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteHandleApproach_GetResult_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteHandleApproach_GetResult_Response>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteHandleApproach_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::super::action::rmw::ExecuteHandleApproach_Result,

}



impl Default for ExecuteHandleApproach_GetResult_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteHandleApproach_GetResult_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteHandleApproach_GetResult_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteHandleApproach_GetResult_Response where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteHandleApproach_GetResult_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Request() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Request__init(msg: *mut ExecuteCucumberHold_SendGoal_Request) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_SendGoal_Request>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_SendGoal_Request>);
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteCucumberHold_SendGoal_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_SendGoal_Request>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteCucumberHold_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::super::action::rmw::ExecuteCucumberHold_Goal,

}



impl Default for ExecuteCucumberHold_SendGoal_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Request__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteCucumberHold_SendGoal_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteCucumberHold_SendGoal_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteCucumberHold_SendGoal_Request where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteCucumberHold_SendGoal_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Request() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Response() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Response__init(msg: *mut ExecuteCucumberHold_SendGoal_Response) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_SendGoal_Response>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_SendGoal_Response>);
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteCucumberHold_SendGoal_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_SendGoal_Response>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteCucumberHold_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::rmw::Time,

}



impl Default for ExecuteCucumberHold_SendGoal_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Response__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteCucumberHold_SendGoal_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteCucumberHold_SendGoal_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteCucumberHold_SendGoal_Response where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteCucumberHold_SendGoal_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Response() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Request() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Request__init(msg: *mut ExecuteCucumberHold_GetResult_Request) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_GetResult_Request>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_GetResult_Request>);
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteCucumberHold_GetResult_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_GetResult_Request>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteCucumberHold_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,

}



impl Default for ExecuteCucumberHold_GetResult_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Request__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteCucumberHold_GetResult_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteCucumberHold_GetResult_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteCucumberHold_GetResult_Request where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteCucumberHold_GetResult_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Request() }
  }
}


#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Response() -> *const std::ffi::c_void;
}

#[link(name = "cuttofo_skill_interfaces__rosidl_generator_c")]
extern "C" {
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Response__init(msg: *mut ExecuteCucumberHold_GetResult_Response) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_GetResult_Response>, size: usize) -> bool;
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_GetResult_Response>);
    fn cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ExecuteCucumberHold_GetResult_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<ExecuteCucumberHold_GetResult_Response>) -> bool;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteCucumberHold_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::super::action::rmw::ExecuteCucumberHold_Result,

}



impl Default for ExecuteCucumberHold_GetResult_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Response__init(&mut msg as *mut _) {
        panic!("Call to cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ExecuteCucumberHold_GetResult_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ExecuteCucumberHold_GetResult_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ExecuteCucumberHold_GetResult_Response where Self: Sized {
  const TYPE_NAME: &'static str = "cuttofo_skill_interfaces/action/ExecuteCucumberHold_GetResult_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Response() }
  }
}






#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal
#[allow(missing_docs, non_camel_case_types)]
pub struct ExecuteTofuPrepare_SendGoal;

impl rosidl_runtime_rs::Service for ExecuteTofuPrepare_SendGoal {
    type Request = ExecuteTofuPrepare_SendGoal_Request;
    type Response = ExecuteTofuPrepare_SendGoal_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal() }
    }
}




#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult
#[allow(missing_docs, non_camel_case_types)]
pub struct ExecuteTofuPrepare_GetResult;

impl rosidl_runtime_rs::Service for ExecuteTofuPrepare_GetResult {
    type Request = ExecuteTofuPrepare_GetResult_Request;
    type Response = ExecuteTofuPrepare_GetResult_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult() }
    }
}




#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal
#[allow(missing_docs, non_camel_case_types)]
pub struct ExecuteTofuCutRound_SendGoal;

impl rosidl_runtime_rs::Service for ExecuteTofuCutRound_SendGoal {
    type Request = ExecuteTofuCutRound_SendGoal_Request;
    type Response = ExecuteTofuCutRound_SendGoal_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal() }
    }
}




#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult
#[allow(missing_docs, non_camel_case_types)]
pub struct ExecuteTofuCutRound_GetResult;

impl rosidl_runtime_rs::Service for ExecuteTofuCutRound_GetResult {
    type Request = ExecuteTofuCutRound_GetResult_Request;
    type Response = ExecuteTofuCutRound_GetResult_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult() }
    }
}




#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal
#[allow(missing_docs, non_camel_case_types)]
pub struct ExecuteTofuVerticalCut_SendGoal;

impl rosidl_runtime_rs::Service for ExecuteTofuVerticalCut_SendGoal {
    type Request = ExecuteTofuVerticalCut_SendGoal_Request;
    type Response = ExecuteTofuVerticalCut_SendGoal_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal() }
    }
}




#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult
#[allow(missing_docs, non_camel_case_types)]
pub struct ExecuteTofuVerticalCut_GetResult;

impl rosidl_runtime_rs::Service for ExecuteTofuVerticalCut_GetResult {
    type Request = ExecuteTofuVerticalCut_GetResult_Request;
    type Response = ExecuteTofuVerticalCut_GetResult_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult() }
    }
}




#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal
#[allow(missing_docs, non_camel_case_types)]
pub struct ExecuteHandleApproach_SendGoal;

impl rosidl_runtime_rs::Service for ExecuteHandleApproach_SendGoal {
    type Request = ExecuteHandleApproach_SendGoal_Request;
    type Response = ExecuteHandleApproach_SendGoal_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal() }
    }
}




#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult
#[allow(missing_docs, non_camel_case_types)]
pub struct ExecuteHandleApproach_GetResult;

impl rosidl_runtime_rs::Service for ExecuteHandleApproach_GetResult {
    type Request = ExecuteHandleApproach_GetResult_Request;
    type Response = ExecuteHandleApproach_GetResult_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult() }
    }
}




#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal
#[allow(missing_docs, non_camel_case_types)]
pub struct ExecuteCucumberHold_SendGoal;

impl rosidl_runtime_rs::Service for ExecuteCucumberHold_SendGoal {
    type Request = ExecuteCucumberHold_SendGoal_Request;
    type Response = ExecuteCucumberHold_SendGoal_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal() }
    }
}




#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult
#[allow(missing_docs, non_camel_case_types)]
pub struct ExecuteCucumberHold_GetResult;

impl rosidl_runtime_rs::Service for ExecuteCucumberHold_GetResult {
    type Request = ExecuteCucumberHold_GetResult_Request;
    type Response = ExecuteCucumberHold_GetResult_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult() }
    }
}


