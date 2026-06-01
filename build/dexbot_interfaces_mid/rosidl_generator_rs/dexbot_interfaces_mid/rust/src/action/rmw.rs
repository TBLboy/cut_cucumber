
#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};


#[link(name = "dexbot_interfaces_mid__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__action__PickPlace_Goal() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_mid__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_mid__action__PickPlace_Goal__init(msg: *mut PickPlace_Goal) -> bool;
    fn dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<PickPlace_Goal>, size: usize) -> bool;
    fn dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<PickPlace_Goal>);
    fn dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<PickPlace_Goal>, out_seq: *mut rosidl_runtime_rs::Sequence<PickPlace_Goal>) -> bool;
}

// Corresponds to dexbot_interfaces_mid__action__PickPlace_Goal
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PickPlace_Goal {
    /// Goal
    pub header: std_msgs::msg::rmw::Header,

    /// 抓取策略
    pub grasp_candidate: super::super::msg::rmw::GraspCandidate,

    /// 放置点位
    pub place_pose: geometry_msgs::msg::rmw::Pose,

    /// 实验ID
    pub experiment_id: rosidl_runtime_rs::String,

    /// 速度缩放 (0.0-1.0)
    pub speed_scaling: f32,

}



impl Default for PickPlace_Goal {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_mid__action__PickPlace_Goal__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_mid__action__PickPlace_Goal__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for PickPlace_Goal {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_Goal__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for PickPlace_Goal {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for PickPlace_Goal where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_mid/action/PickPlace_Goal";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__action__PickPlace_Goal() }
  }
}


#[link(name = "dexbot_interfaces_mid__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__action__PickPlace_Result() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_mid__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_mid__action__PickPlace_Result__init(msg: *mut PickPlace_Result) -> bool;
    fn dexbot_interfaces_mid__action__PickPlace_Result__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<PickPlace_Result>, size: usize) -> bool;
    fn dexbot_interfaces_mid__action__PickPlace_Result__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<PickPlace_Result>);
    fn dexbot_interfaces_mid__action__PickPlace_Result__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<PickPlace_Result>, out_seq: *mut rosidl_runtime_rs::Sequence<PickPlace_Result>) -> bool;
}

// Corresponds to dexbot_interfaces_mid__action__PickPlace_Result
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PickPlace_Result {
    /// Result
    /// 整体是否成功
    pub success: bool,

    /// 评估指标
    pub metrics: super::super::msg::rmw::EpisodeMetrics,

    /// 状态消息
    pub message: rosidl_runtime_rs::String,

}



impl Default for PickPlace_Result {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_mid__action__PickPlace_Result__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_mid__action__PickPlace_Result__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for PickPlace_Result {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_Result__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_Result__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_Result__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for PickPlace_Result {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for PickPlace_Result where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_mid/action/PickPlace_Result";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__action__PickPlace_Result() }
  }
}


#[link(name = "dexbot_interfaces_mid__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__action__PickPlace_Feedback() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_mid__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_mid__action__PickPlace_Feedback__init(msg: *mut PickPlace_Feedback) -> bool;
    fn dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<PickPlace_Feedback>, size: usize) -> bool;
    fn dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<PickPlace_Feedback>);
    fn dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<PickPlace_Feedback>, out_seq: *mut rosidl_runtime_rs::Sequence<PickPlace_Feedback>) -> bool;
}

// Corresponds to dexbot_interfaces_mid__action__PickPlace_Feedback
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PickPlace_Feedback {
    /// Feedback
    /// 当前阶段 ("approaching"/"grasping"/"lifting"/"placing"/"retracting")
    pub current_phase: rosidl_runtime_rs::String,

    /// 进度 (0.0-1.0)
    pub progress: f32,

    /// 当前接触力 (N)
    pub current_force: f32,

}



impl Default for PickPlace_Feedback {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_mid__action__PickPlace_Feedback__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_mid__action__PickPlace_Feedback__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for PickPlace_Feedback {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_Feedback__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for PickPlace_Feedback {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for PickPlace_Feedback where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_mid/action/PickPlace_Feedback";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__action__PickPlace_Feedback() }
  }
}


#[link(name = "dexbot_interfaces_mid__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__action__PickPlace_FeedbackMessage() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_mid__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__init(msg: *mut PickPlace_FeedbackMessage) -> bool;
    fn dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<PickPlace_FeedbackMessage>, size: usize) -> bool;
    fn dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<PickPlace_FeedbackMessage>);
    fn dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<PickPlace_FeedbackMessage>, out_seq: *mut rosidl_runtime_rs::Sequence<PickPlace_FeedbackMessage>) -> bool;
}

// Corresponds to dexbot_interfaces_mid__action__PickPlace_FeedbackMessage
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PickPlace_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::super::action::rmw::PickPlace_Feedback,

}



impl Default for PickPlace_FeedbackMessage {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for PickPlace_FeedbackMessage {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_FeedbackMessage__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for PickPlace_FeedbackMessage {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for PickPlace_FeedbackMessage where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_mid/action/PickPlace_FeedbackMessage";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__action__PickPlace_FeedbackMessage() }
  }
}




#[link(name = "dexbot_interfaces_mid__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__action__PickPlace_SendGoal_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_mid__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__init(msg: *mut PickPlace_SendGoal_Request) -> bool;
    fn dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<PickPlace_SendGoal_Request>, size: usize) -> bool;
    fn dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<PickPlace_SendGoal_Request>);
    fn dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<PickPlace_SendGoal_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<PickPlace_SendGoal_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_mid__action__PickPlace_SendGoal_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PickPlace_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::super::action::rmw::PickPlace_Goal,

}



impl Default for PickPlace_SendGoal_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for PickPlace_SendGoal_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_SendGoal_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for PickPlace_SendGoal_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for PickPlace_SendGoal_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_mid/action/PickPlace_SendGoal_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__action__PickPlace_SendGoal_Request() }
  }
}


#[link(name = "dexbot_interfaces_mid__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__action__PickPlace_SendGoal_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_mid__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__init(msg: *mut PickPlace_SendGoal_Response) -> bool;
    fn dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<PickPlace_SendGoal_Response>, size: usize) -> bool;
    fn dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<PickPlace_SendGoal_Response>);
    fn dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<PickPlace_SendGoal_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<PickPlace_SendGoal_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_mid__action__PickPlace_SendGoal_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PickPlace_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::rmw::Time,

}



impl Default for PickPlace_SendGoal_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for PickPlace_SendGoal_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_SendGoal_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for PickPlace_SendGoal_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for PickPlace_SendGoal_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_mid/action/PickPlace_SendGoal_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__action__PickPlace_SendGoal_Response() }
  }
}


#[link(name = "dexbot_interfaces_mid__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__action__PickPlace_GetResult_Request() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_mid__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_mid__action__PickPlace_GetResult_Request__init(msg: *mut PickPlace_GetResult_Request) -> bool;
    fn dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<PickPlace_GetResult_Request>, size: usize) -> bool;
    fn dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<PickPlace_GetResult_Request>);
    fn dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<PickPlace_GetResult_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<PickPlace_GetResult_Request>) -> bool;
}

// Corresponds to dexbot_interfaces_mid__action__PickPlace_GetResult_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PickPlace_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,

}



impl Default for PickPlace_GetResult_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_mid__action__PickPlace_GetResult_Request__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_mid__action__PickPlace_GetResult_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for PickPlace_GetResult_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_GetResult_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for PickPlace_GetResult_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for PickPlace_GetResult_Request where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_mid/action/PickPlace_GetResult_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__action__PickPlace_GetResult_Request() }
  }
}


#[link(name = "dexbot_interfaces_mid__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__action__PickPlace_GetResult_Response() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_mid__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_mid__action__PickPlace_GetResult_Response__init(msg: *mut PickPlace_GetResult_Response) -> bool;
    fn dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<PickPlace_GetResult_Response>, size: usize) -> bool;
    fn dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<PickPlace_GetResult_Response>);
    fn dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<PickPlace_GetResult_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<PickPlace_GetResult_Response>) -> bool;
}

// Corresponds to dexbot_interfaces_mid__action__PickPlace_GetResult_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PickPlace_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::super::action::rmw::PickPlace_Result,

}



impl Default for PickPlace_GetResult_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_mid__action__PickPlace_GetResult_Response__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_mid__action__PickPlace_GetResult_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for PickPlace_GetResult_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__action__PickPlace_GetResult_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for PickPlace_GetResult_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for PickPlace_GetResult_Response where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_mid/action/PickPlace_GetResult_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__action__PickPlace_GetResult_Response() }
  }
}






#[link(name = "dexbot_interfaces_mid__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_mid__action__PickPlace_SendGoal() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_mid__action__PickPlace_SendGoal
#[allow(missing_docs, non_camel_case_types)]
pub struct PickPlace_SendGoal;

impl rosidl_runtime_rs::Service for PickPlace_SendGoal {
    type Request = PickPlace_SendGoal_Request;
    type Response = PickPlace_SendGoal_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_mid__action__PickPlace_SendGoal() }
    }
}




#[link(name = "dexbot_interfaces_mid__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_mid__action__PickPlace_GetResult() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_mid__action__PickPlace_GetResult
#[allow(missing_docs, non_camel_case_types)]
pub struct PickPlace_GetResult;

impl rosidl_runtime_rs::Service for PickPlace_GetResult {
    type Request = PickPlace_GetResult_Request;
    type Response = PickPlace_GetResult_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__dexbot_interfaces_mid__action__PickPlace_GetResult() }
    }
}


