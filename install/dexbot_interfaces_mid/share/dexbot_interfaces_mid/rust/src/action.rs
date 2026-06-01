
#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};



// Corresponds to dexbot_interfaces_mid__action__PickPlace_Goal

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PickPlace_Goal {
    /// Goal
    pub header: std_msgs::msg::Header,

    /// 抓取策略
    pub grasp_candidate: super::msg::GraspCandidate,

    /// 放置点位
    pub place_pose: geometry_msgs::msg::Pose,

    /// 实验ID
    pub experiment_id: std::string::String,

    /// 速度缩放 (0.0-1.0)
    pub speed_scaling: f32,

}



impl Default for PickPlace_Goal {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::PickPlace_Goal::default())
  }
}

impl rosidl_runtime_rs::Message for PickPlace_Goal {
  type RmwMsg = super::action::rmw::PickPlace_Goal;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        grasp_candidate: super::msg::GraspCandidate::into_rmw_message(std::borrow::Cow::Owned(msg.grasp_candidate)).into_owned(),
        place_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Owned(msg.place_pose)).into_owned(),
        experiment_id: msg.experiment_id.as_str().into(),
        speed_scaling: msg.speed_scaling,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
        grasp_candidate: super::msg::GraspCandidate::into_rmw_message(std::borrow::Cow::Borrowed(&msg.grasp_candidate)).into_owned(),
        place_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Borrowed(&msg.place_pose)).into_owned(),
        experiment_id: msg.experiment_id.as_str().into(),
      speed_scaling: msg.speed_scaling,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      grasp_candidate: super::msg::GraspCandidate::from_rmw_message(msg.grasp_candidate),
      place_pose: geometry_msgs::msg::Pose::from_rmw_message(msg.place_pose),
      experiment_id: msg.experiment_id.to_string(),
      speed_scaling: msg.speed_scaling,
    }
  }
}


// Corresponds to dexbot_interfaces_mid__action__PickPlace_Result

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PickPlace_Result {
    /// Result
    /// 整体是否成功
    pub success: bool,

    /// 评估指标
    pub metrics: super::msg::EpisodeMetrics,

    /// 状态消息
    pub message: std::string::String,

}



impl Default for PickPlace_Result {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::PickPlace_Result::default())
  }
}

impl rosidl_runtime_rs::Message for PickPlace_Result {
  type RmwMsg = super::action::rmw::PickPlace_Result;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        metrics: super::msg::EpisodeMetrics::into_rmw_message(std::borrow::Cow::Owned(msg.metrics)).into_owned(),
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        metrics: super::msg::EpisodeMetrics::into_rmw_message(std::borrow::Cow::Borrowed(&msg.metrics)).into_owned(),
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      metrics: super::msg::EpisodeMetrics::from_rmw_message(msg.metrics),
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_mid__action__PickPlace_Feedback

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PickPlace_Feedback {
    /// Feedback
    /// 当前阶段 ("approaching"/"grasping"/"lifting"/"placing"/"retracting")
    pub current_phase: std::string::String,

    /// 进度 (0.0-1.0)
    pub progress: f32,

    /// 当前接触力 (N)
    pub current_force: f32,

}



impl Default for PickPlace_Feedback {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::PickPlace_Feedback::default())
  }
}

impl rosidl_runtime_rs::Message for PickPlace_Feedback {
  type RmwMsg = super::action::rmw::PickPlace_Feedback;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        current_phase: msg.current_phase.as_str().into(),
        progress: msg.progress,
        current_force: msg.current_force,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        current_phase: msg.current_phase.as_str().into(),
      progress: msg.progress,
      current_force: msg.current_force,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      current_phase: msg.current_phase.to_string(),
      progress: msg.progress,
      current_force: msg.current_force,
    }
  }
}


// Corresponds to dexbot_interfaces_mid__action__PickPlace_FeedbackMessage

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PickPlace_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::action::PickPlace_Feedback,

}



impl Default for PickPlace_FeedbackMessage {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::PickPlace_FeedbackMessage::default())
  }
}

impl rosidl_runtime_rs::Message for PickPlace_FeedbackMessage {
  type RmwMsg = super::action::rmw::PickPlace_FeedbackMessage;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        feedback: super::action::PickPlace_Feedback::into_rmw_message(std::borrow::Cow::Owned(msg.feedback)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        feedback: super::action::PickPlace_Feedback::into_rmw_message(std::borrow::Cow::Borrowed(&msg.feedback)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      feedback: super::action::PickPlace_Feedback::from_rmw_message(msg.feedback),
    }
  }
}






// Corresponds to dexbot_interfaces_mid__action__PickPlace_SendGoal_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PickPlace_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::action::PickPlace_Goal,

}



impl Default for PickPlace_SendGoal_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::PickPlace_SendGoal_Request::default())
  }
}

impl rosidl_runtime_rs::Message for PickPlace_SendGoal_Request {
  type RmwMsg = super::action::rmw::PickPlace_SendGoal_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        goal: super::action::PickPlace_Goal::into_rmw_message(std::borrow::Cow::Owned(msg.goal)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        goal: super::action::PickPlace_Goal::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      goal: super::action::PickPlace_Goal::from_rmw_message(msg.goal),
    }
  }
}


// Corresponds to dexbot_interfaces_mid__action__PickPlace_SendGoal_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PickPlace_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::Time,

}



impl Default for PickPlace_SendGoal_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::PickPlace_SendGoal_Response::default())
  }
}

impl rosidl_runtime_rs::Message for PickPlace_SendGoal_Response {
  type RmwMsg = super::action::rmw::PickPlace_SendGoal_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        accepted: msg.accepted,
        stamp: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Owned(msg.stamp)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      accepted: msg.accepted,
        stamp: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Borrowed(&msg.stamp)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      accepted: msg.accepted,
      stamp: builtin_interfaces::msg::Time::from_rmw_message(msg.stamp),
    }
  }
}


// Corresponds to dexbot_interfaces_mid__action__PickPlace_GetResult_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PickPlace_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,

}



impl Default for PickPlace_GetResult_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::PickPlace_GetResult_Request::default())
  }
}

impl rosidl_runtime_rs::Message for PickPlace_GetResult_Request {
  type RmwMsg = super::action::rmw::PickPlace_GetResult_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
    }
  }
}


// Corresponds to dexbot_interfaces_mid__action__PickPlace_GetResult_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PickPlace_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::action::PickPlace_Result,

}



impl Default for PickPlace_GetResult_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::PickPlace_GetResult_Response::default())
  }
}

impl rosidl_runtime_rs::Message for PickPlace_GetResult_Response {
  type RmwMsg = super::action::rmw::PickPlace_GetResult_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        status: msg.status,
        result: super::action::PickPlace_Result::into_rmw_message(std::borrow::Cow::Owned(msg.result)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      status: msg.status,
        result: super::action::PickPlace_Result::into_rmw_message(std::borrow::Cow::Borrowed(&msg.result)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      status: msg.status,
      result: super::action::PickPlace_Result::from_rmw_message(msg.result),
    }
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






#[link(name = "dexbot_interfaces_mid__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_action_type_support_handle__dexbot_interfaces_mid__action__PickPlace() -> *const std::ffi::c_void;
}

// Corresponds to dexbot_interfaces_mid__action__PickPlace
#[allow(missing_docs, non_camel_case_types)]
pub struct PickPlace;

impl rosidl_runtime_rs::Action for PickPlace {
  // --- Associated types for client library users ---
  /// The goal message defined in the action definition.
  type Goal = PickPlace_Goal;

  /// The result message defined in the action definition.
  type Result = PickPlace_Result;

  /// The feedback message defined in the action definition.
  type Feedback = PickPlace_Feedback;

  // --- Associated types for client library implementation ---
  /// The feedback message with generic fields which wraps the feedback message.
  type FeedbackMessage = super::action::PickPlace_FeedbackMessage;

  /// The send_goal service using a wrapped version of the goal message as a request.
  type SendGoalService = super::action::PickPlace_SendGoal;

  /// The generic service to cancel a goal.
  type CancelGoalService = action_msgs::srv::rmw::CancelGoal;

  /// The get_result service using a wrapped version of the result message as a response.
  type GetResultService = super::action::PickPlace_GetResult;

  // --- Methods for client library implementation ---
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_action_type_support_handle__dexbot_interfaces_mid__action__PickPlace() }
  }

  fn create_goal_request(
    goal_id: &[u8; 16],
    goal: super::action::rmw::PickPlace_Goal,
  ) -> super::action::rmw::PickPlace_SendGoal_Request {
   super::action::rmw::PickPlace_SendGoal_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
      goal,
    }
  }

  fn split_goal_request(
    request: super::action::rmw::PickPlace_SendGoal_Request,
  ) -> (
    [u8; 16],
   super::action::rmw::PickPlace_Goal,
  ) {
    (request.goal_id.uuid, request.goal)
  }

  fn create_goal_response(
    accepted: bool,
    stamp: (i32, u32),
  ) -> super::action::rmw::PickPlace_SendGoal_Response {
   super::action::rmw::PickPlace_SendGoal_Response {
      accepted,
      stamp: builtin_interfaces::msg::rmw::Time {
        sec: stamp.0,
        nanosec: stamp.1,
      },
    }
  }

  fn get_goal_response_accepted(
    response: &super::action::rmw::PickPlace_SendGoal_Response,
  ) -> bool {
    response.accepted
  }

  fn get_goal_response_stamp(
    response: &super::action::rmw::PickPlace_SendGoal_Response,
  ) -> (i32, u32) {
    (response.stamp.sec, response.stamp.nanosec)
  }

  fn create_feedback_message(
    goal_id: &[u8; 16],
    feedback: super::action::rmw::PickPlace_Feedback,
  ) -> super::action::rmw::PickPlace_FeedbackMessage {
    let mut message = super::action::rmw::PickPlace_FeedbackMessage::default();
    message.goal_id.uuid = *goal_id;
    message.feedback = feedback;
    message
  }

  fn split_feedback_message(
    feedback: super::action::rmw::PickPlace_FeedbackMessage,
  ) -> (
    [u8; 16],
   super::action::rmw::PickPlace_Feedback,
  ) {
    (feedback.goal_id.uuid, feedback.feedback)
  }

  fn create_result_request(
    goal_id: &[u8; 16],
  ) -> super::action::rmw::PickPlace_GetResult_Request {
   super::action::rmw::PickPlace_GetResult_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
    }
  }

  fn get_result_request_uuid(
    request: &super::action::rmw::PickPlace_GetResult_Request,
  ) -> &[u8; 16] {
    &request.goal_id.uuid
  }

  fn create_result_response(
    status: i8,
    result: super::action::rmw::PickPlace_Result,
  ) -> super::action::rmw::PickPlace_GetResult_Response {
   super::action::rmw::PickPlace_GetResult_Response {
      status,
      result,
    }
  }

  fn split_result_response(
    response: super::action::rmw::PickPlace_GetResult_Response
  ) -> (
    i8,
   super::action::rmw::PickPlace_Result,
  ) {
    (response.status, response.result)
  }
}


