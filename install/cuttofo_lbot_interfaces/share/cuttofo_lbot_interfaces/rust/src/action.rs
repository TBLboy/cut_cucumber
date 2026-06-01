
#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};



// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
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
    pub manual_target_pose: geometry_msgs::msg::Pose,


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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::MoveToPreparePose_Goal::default())
  }
}

impl rosidl_runtime_rs::Message for MoveToPreparePose_Goal {
  type RmwMsg = super::action::rmw::MoveToPreparePose_Goal;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        plane_angle_deg: msg.plane_angle_deg,
        use_vision: msg.use_vision,
        manual_target_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Owned(msg.manual_target_pose)).into_owned(),
        offset_a: msg.offset_a,
        vertical_offset: msg.vertical_offset,
        edge_align: msg.edge_align,
        timeout_s: msg.timeout_s,
        candidate_count: msg.candidate_count,
        preview_steps: msg.preview_steps,
        cut_depth: msg.cut_depth,
        safety_margin_deg: msg.safety_margin_deg,
        joint_speed: msg.joint_speed,
        arrival_tolerance_deg: msg.arrival_tolerance_deg,
        arrival_timeout_s: msg.arrival_timeout_s,
        staged_motion_enable: msg.staged_motion_enable,
        staged_via_progress: msg.staged_via_progress,
        staged_orientation_slerp: msg.staged_orientation_slerp,
        staged_zone_mm: msg.staged_zone_mm,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      plane_angle_deg: msg.plane_angle_deg,
      use_vision: msg.use_vision,
        manual_target_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Borrowed(&msg.manual_target_pose)).into_owned(),
      offset_a: msg.offset_a,
      vertical_offset: msg.vertical_offset,
      edge_align: msg.edge_align,
      timeout_s: msg.timeout_s,
      candidate_count: msg.candidate_count,
      preview_steps: msg.preview_steps,
      cut_depth: msg.cut_depth,
      safety_margin_deg: msg.safety_margin_deg,
      joint_speed: msg.joint_speed,
      arrival_tolerance_deg: msg.arrival_tolerance_deg,
      arrival_timeout_s: msg.arrival_timeout_s,
      staged_motion_enable: msg.staged_motion_enable,
      staged_via_progress: msg.staged_via_progress,
      staged_orientation_slerp: msg.staged_orientation_slerp,
      staged_zone_mm: msg.staged_zone_mm,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      plane_angle_deg: msg.plane_angle_deg,
      use_vision: msg.use_vision,
      manual_target_pose: geometry_msgs::msg::Pose::from_rmw_message(msg.manual_target_pose),
      offset_a: msg.offset_a,
      vertical_offset: msg.vertical_offset,
      edge_align: msg.edge_align,
      timeout_s: msg.timeout_s,
      candidate_count: msg.candidate_count,
      preview_steps: msg.preview_steps,
      cut_depth: msg.cut_depth,
      safety_margin_deg: msg.safety_margin_deg,
      joint_speed: msg.joint_speed,
      arrival_tolerance_deg: msg.arrival_tolerance_deg,
      arrival_timeout_s: msg.arrival_timeout_s,
      staged_motion_enable: msg.staged_motion_enable,
      staged_via_progress: msg.staged_via_progress,
      staged_orientation_slerp: msg.staged_orientation_slerp,
      staged_zone_mm: msg.staged_zone_mm,
    }
  }
}


// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose_Result

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveToPreparePose_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub reached_tcp_pose: geometry_msgs::msg::Pose,


    // This member is not documented.
    #[allow(missing_docs)]
    pub reached_joints: Vec<f64>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub position_error_mm: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for MoveToPreparePose_Result {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::MoveToPreparePose_Result::default())
  }
}

impl rosidl_runtime_rs::Message for MoveToPreparePose_Result {
  type RmwMsg = super::action::rmw::MoveToPreparePose_Result;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        reached_tcp_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Owned(msg.reached_tcp_pose)).into_owned(),
        reached_joints: msg.reached_joints.into(),
        position_error_mm: msg.position_error_mm,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        reached_tcp_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Borrowed(&msg.reached_tcp_pose)).into_owned(),
        reached_joints: msg.reached_joints.as_slice().into(),
      position_error_mm: msg.position_error_mm,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      reached_tcp_pose: geometry_msgs::msg::Pose::from_rmw_message(msg.reached_tcp_pose),
      reached_joints: msg.reached_joints
          .into_iter()
          .collect(),
      position_error_mm: msg.position_error_mm,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveToPreparePose_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub current_phase: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub progress: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub position_error_mm: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub current_joints: Vec<f64>,

}



impl Default for MoveToPreparePose_Feedback {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::MoveToPreparePose_Feedback::default())
  }
}

impl rosidl_runtime_rs::Message for MoveToPreparePose_Feedback {
  type RmwMsg = super::action::rmw::MoveToPreparePose_Feedback;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        current_phase: msg.current_phase.as_str().into(),
        progress: msg.progress,
        position_error_mm: msg.position_error_mm,
        current_joints: msg.current_joints.into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        current_phase: msg.current_phase.as_str().into(),
      progress: msg.progress,
      position_error_mm: msg.position_error_mm,
        current_joints: msg.current_joints.as_slice().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      current_phase: msg.current_phase.to_string(),
      progress: msg.progress,
      position_error_mm: msg.position_error_mm,
      current_joints: msg.current_joints
          .into_iter()
          .collect(),
    }
  }
}


// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveToPreparePose_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::action::MoveToPreparePose_Feedback,

}



impl Default for MoveToPreparePose_FeedbackMessage {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::MoveToPreparePose_FeedbackMessage::default())
  }
}

impl rosidl_runtime_rs::Message for MoveToPreparePose_FeedbackMessage {
  type RmwMsg = super::action::rmw::MoveToPreparePose_FeedbackMessage;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        feedback: super::action::MoveToPreparePose_Feedback::into_rmw_message(std::borrow::Cow::Owned(msg.feedback)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        feedback: super::action::MoveToPreparePose_Feedback::into_rmw_message(std::borrow::Cow::Borrowed(&msg.feedback)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      feedback: super::action::MoveToPreparePose_Feedback::from_rmw_message(msg.feedback),
    }
  }
}


// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Goal

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteKnifeCut_Goal {

    // This member is not documented.
    #[allow(missing_docs)]
    pub phase_name: std::string::String,

}



impl Default for ExecuteKnifeCut_Goal {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteKnifeCut_Goal::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteKnifeCut_Goal {
  type RmwMsg = super::action::rmw::ExecuteKnifeCut_Goal;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        phase_name: msg.phase_name.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        phase_name: msg.phase_name.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      phase_name: msg.phase_name.to_string(),
    }
  }
}


// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Result

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteKnifeCut_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub executed_waypoints: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub elapsed_s: f64,

}



impl Default for ExecuteKnifeCut_Result {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteKnifeCut_Result::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteKnifeCut_Result {
  type RmwMsg = super::action::rmw::ExecuteKnifeCut_Result;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
        executed_waypoints: msg.executed_waypoints,
        elapsed_s: msg.elapsed_s,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      executed_waypoints: msg.executed_waypoints,
      elapsed_s: msg.elapsed_s,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
      executed_waypoints: msg.executed_waypoints,
      elapsed_s: msg.elapsed_s,
    }
  }
}


// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_Feedback

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteKnifeCut_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub current_phase: std::string::String,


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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteKnifeCut_Feedback::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteKnifeCut_Feedback {
  type RmwMsg = super::action::rmw::ExecuteKnifeCut_Feedback;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        current_phase: msg.current_phase.as_str().into(),
        progress: msg.progress,
        waypoint_index: msg.waypoint_index,
        waypoint_count: msg.waypoint_count,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        current_phase: msg.current_phase.as_str().into(),
      progress: msg.progress,
      waypoint_index: msg.waypoint_index,
      waypoint_count: msg.waypoint_count,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      current_phase: msg.current_phase.to_string(),
      progress: msg.progress,
      waypoint_index: msg.waypoint_index,
      waypoint_count: msg.waypoint_count,
    }
  }
}


// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_FeedbackMessage

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteKnifeCut_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::action::ExecuteKnifeCut_Feedback,

}



impl Default for ExecuteKnifeCut_FeedbackMessage {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteKnifeCut_FeedbackMessage::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteKnifeCut_FeedbackMessage {
  type RmwMsg = super::action::rmw::ExecuteKnifeCut_FeedbackMessage;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        feedback: super::action::ExecuteKnifeCut_Feedback::into_rmw_message(std::borrow::Cow::Owned(msg.feedback)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        feedback: super::action::ExecuteKnifeCut_Feedback::into_rmw_message(std::borrow::Cow::Borrowed(&msg.feedback)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      feedback: super::action::ExecuteKnifeCut_Feedback::from_rmw_message(msg.feedback),
    }
  }
}






// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveToPreparePose_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::action::MoveToPreparePose_Goal,

}



impl Default for MoveToPreparePose_SendGoal_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::MoveToPreparePose_SendGoal_Request::default())
  }
}

impl rosidl_runtime_rs::Message for MoveToPreparePose_SendGoal_Request {
  type RmwMsg = super::action::rmw::MoveToPreparePose_SendGoal_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        goal: super::action::MoveToPreparePose_Goal::into_rmw_message(std::borrow::Cow::Owned(msg.goal)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        goal: super::action::MoveToPreparePose_Goal::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      goal: super::action::MoveToPreparePose_Goal::from_rmw_message(msg.goal),
    }
  }
}


// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveToPreparePose_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::Time,

}



impl Default for MoveToPreparePose_SendGoal_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::MoveToPreparePose_SendGoal_Response::default())
  }
}

impl rosidl_runtime_rs::Message for MoveToPreparePose_SendGoal_Response {
  type RmwMsg = super::action::rmw::MoveToPreparePose_SendGoal_Response;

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


// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveToPreparePose_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,

}



impl Default for MoveToPreparePose_GetResult_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::MoveToPreparePose_GetResult_Request::default())
  }
}

impl rosidl_runtime_rs::Message for MoveToPreparePose_GetResult_Request {
  type RmwMsg = super::action::rmw::MoveToPreparePose_GetResult_Request;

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


// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveToPreparePose_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::action::MoveToPreparePose_Result,

}



impl Default for MoveToPreparePose_GetResult_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::MoveToPreparePose_GetResult_Response::default())
  }
}

impl rosidl_runtime_rs::Message for MoveToPreparePose_GetResult_Response {
  type RmwMsg = super::action::rmw::MoveToPreparePose_GetResult_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        status: msg.status,
        result: super::action::MoveToPreparePose_Result::into_rmw_message(std::borrow::Cow::Owned(msg.result)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      status: msg.status,
        result: super::action::MoveToPreparePose_Result::into_rmw_message(std::borrow::Cow::Borrowed(&msg.result)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      status: msg.status,
      result: super::action::MoveToPreparePose_Result::from_rmw_message(msg.result),
    }
  }
}


// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteKnifeCut_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::action::ExecuteKnifeCut_Goal,

}



impl Default for ExecuteKnifeCut_SendGoal_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteKnifeCut_SendGoal_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteKnifeCut_SendGoal_Request {
  type RmwMsg = super::action::rmw::ExecuteKnifeCut_SendGoal_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        goal: super::action::ExecuteKnifeCut_Goal::into_rmw_message(std::borrow::Cow::Owned(msg.goal)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        goal: super::action::ExecuteKnifeCut_Goal::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      goal: super::action::ExecuteKnifeCut_Goal::from_rmw_message(msg.goal),
    }
  }
}


// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_SendGoal_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteKnifeCut_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::Time,

}



impl Default for ExecuteKnifeCut_SendGoal_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteKnifeCut_SendGoal_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteKnifeCut_SendGoal_Response {
  type RmwMsg = super::action::rmw::ExecuteKnifeCut_SendGoal_Response;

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


// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteKnifeCut_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,

}



impl Default for ExecuteKnifeCut_GetResult_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteKnifeCut_GetResult_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteKnifeCut_GetResult_Request {
  type RmwMsg = super::action::rmw::ExecuteKnifeCut_GetResult_Request;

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


// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut_GetResult_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteKnifeCut_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::action::ExecuteKnifeCut_Result,

}



impl Default for ExecuteKnifeCut_GetResult_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteKnifeCut_GetResult_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteKnifeCut_GetResult_Response {
  type RmwMsg = super::action::rmw::ExecuteKnifeCut_GetResult_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        status: msg.status,
        result: super::action::ExecuteKnifeCut_Result::into_rmw_message(std::borrow::Cow::Owned(msg.result)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      status: msg.status,
        result: super::action::ExecuteKnifeCut_Result::into_rmw_message(std::borrow::Cow::Borrowed(&msg.result)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      status: msg.status,
      result: super::action::ExecuteKnifeCut_Result::from_rmw_message(msg.result),
    }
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






#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_action_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_lbot_interfaces__action__MoveToPreparePose
#[allow(missing_docs, non_camel_case_types)]
pub struct MoveToPreparePose;

impl rosidl_runtime_rs::Action for MoveToPreparePose {
  // --- Associated types for client library users ---
  /// The goal message defined in the action definition.
  type Goal = MoveToPreparePose_Goal;

  /// The result message defined in the action definition.
  type Result = MoveToPreparePose_Result;

  /// The feedback message defined in the action definition.
  type Feedback = MoveToPreparePose_Feedback;

  // --- Associated types for client library implementation ---
  /// The feedback message with generic fields which wraps the feedback message.
  type FeedbackMessage = super::action::MoveToPreparePose_FeedbackMessage;

  /// The send_goal service using a wrapped version of the goal message as a request.
  type SendGoalService = super::action::MoveToPreparePose_SendGoal;

  /// The generic service to cancel a goal.
  type CancelGoalService = action_msgs::srv::rmw::CancelGoal;

  /// The get_result service using a wrapped version of the result message as a response.
  type GetResultService = super::action::MoveToPreparePose_GetResult;

  // --- Methods for client library implementation ---
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_action_type_support_handle__cuttofo_lbot_interfaces__action__MoveToPreparePose() }
  }

  fn create_goal_request(
    goal_id: &[u8; 16],
    goal: super::action::rmw::MoveToPreparePose_Goal,
  ) -> super::action::rmw::MoveToPreparePose_SendGoal_Request {
   super::action::rmw::MoveToPreparePose_SendGoal_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
      goal,
    }
  }

  fn split_goal_request(
    request: super::action::rmw::MoveToPreparePose_SendGoal_Request,
  ) -> (
    [u8; 16],
   super::action::rmw::MoveToPreparePose_Goal,
  ) {
    (request.goal_id.uuid, request.goal)
  }

  fn create_goal_response(
    accepted: bool,
    stamp: (i32, u32),
  ) -> super::action::rmw::MoveToPreparePose_SendGoal_Response {
   super::action::rmw::MoveToPreparePose_SendGoal_Response {
      accepted,
      stamp: builtin_interfaces::msg::rmw::Time {
        sec: stamp.0,
        nanosec: stamp.1,
      },
    }
  }

  fn get_goal_response_accepted(
    response: &super::action::rmw::MoveToPreparePose_SendGoal_Response,
  ) -> bool {
    response.accepted
  }

  fn get_goal_response_stamp(
    response: &super::action::rmw::MoveToPreparePose_SendGoal_Response,
  ) -> (i32, u32) {
    (response.stamp.sec, response.stamp.nanosec)
  }

  fn create_feedback_message(
    goal_id: &[u8; 16],
    feedback: super::action::rmw::MoveToPreparePose_Feedback,
  ) -> super::action::rmw::MoveToPreparePose_FeedbackMessage {
    let mut message = super::action::rmw::MoveToPreparePose_FeedbackMessage::default();
    message.goal_id.uuid = *goal_id;
    message.feedback = feedback;
    message
  }

  fn split_feedback_message(
    feedback: super::action::rmw::MoveToPreparePose_FeedbackMessage,
  ) -> (
    [u8; 16],
   super::action::rmw::MoveToPreparePose_Feedback,
  ) {
    (feedback.goal_id.uuid, feedback.feedback)
  }

  fn create_result_request(
    goal_id: &[u8; 16],
  ) -> super::action::rmw::MoveToPreparePose_GetResult_Request {
   super::action::rmw::MoveToPreparePose_GetResult_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
    }
  }

  fn get_result_request_uuid(
    request: &super::action::rmw::MoveToPreparePose_GetResult_Request,
  ) -> &[u8; 16] {
    &request.goal_id.uuid
  }

  fn create_result_response(
    status: i8,
    result: super::action::rmw::MoveToPreparePose_Result,
  ) -> super::action::rmw::MoveToPreparePose_GetResult_Response {
   super::action::rmw::MoveToPreparePose_GetResult_Response {
      status,
      result,
    }
  }

  fn split_result_response(
    response: super::action::rmw::MoveToPreparePose_GetResult_Response
  ) -> (
    i8,
   super::action::rmw::MoveToPreparePose_Result,
  ) {
    (response.status, response.result)
  }
}




#[link(name = "cuttofo_lbot_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_action_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_lbot_interfaces__action__ExecuteKnifeCut
#[allow(missing_docs, non_camel_case_types)]
pub struct ExecuteKnifeCut;

impl rosidl_runtime_rs::Action for ExecuteKnifeCut {
  // --- Associated types for client library users ---
  /// The goal message defined in the action definition.
  type Goal = ExecuteKnifeCut_Goal;

  /// The result message defined in the action definition.
  type Result = ExecuteKnifeCut_Result;

  /// The feedback message defined in the action definition.
  type Feedback = ExecuteKnifeCut_Feedback;

  // --- Associated types for client library implementation ---
  /// The feedback message with generic fields which wraps the feedback message.
  type FeedbackMessage = super::action::ExecuteKnifeCut_FeedbackMessage;

  /// The send_goal service using a wrapped version of the goal message as a request.
  type SendGoalService = super::action::ExecuteKnifeCut_SendGoal;

  /// The generic service to cancel a goal.
  type CancelGoalService = action_msgs::srv::rmw::CancelGoal;

  /// The get_result service using a wrapped version of the result message as a response.
  type GetResultService = super::action::ExecuteKnifeCut_GetResult;

  // --- Methods for client library implementation ---
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_action_type_support_handle__cuttofo_lbot_interfaces__action__ExecuteKnifeCut() }
  }

  fn create_goal_request(
    goal_id: &[u8; 16],
    goal: super::action::rmw::ExecuteKnifeCut_Goal,
  ) -> super::action::rmw::ExecuteKnifeCut_SendGoal_Request {
   super::action::rmw::ExecuteKnifeCut_SendGoal_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
      goal,
    }
  }

  fn split_goal_request(
    request: super::action::rmw::ExecuteKnifeCut_SendGoal_Request,
  ) -> (
    [u8; 16],
   super::action::rmw::ExecuteKnifeCut_Goal,
  ) {
    (request.goal_id.uuid, request.goal)
  }

  fn create_goal_response(
    accepted: bool,
    stamp: (i32, u32),
  ) -> super::action::rmw::ExecuteKnifeCut_SendGoal_Response {
   super::action::rmw::ExecuteKnifeCut_SendGoal_Response {
      accepted,
      stamp: builtin_interfaces::msg::rmw::Time {
        sec: stamp.0,
        nanosec: stamp.1,
      },
    }
  }

  fn get_goal_response_accepted(
    response: &super::action::rmw::ExecuteKnifeCut_SendGoal_Response,
  ) -> bool {
    response.accepted
  }

  fn get_goal_response_stamp(
    response: &super::action::rmw::ExecuteKnifeCut_SendGoal_Response,
  ) -> (i32, u32) {
    (response.stamp.sec, response.stamp.nanosec)
  }

  fn create_feedback_message(
    goal_id: &[u8; 16],
    feedback: super::action::rmw::ExecuteKnifeCut_Feedback,
  ) -> super::action::rmw::ExecuteKnifeCut_FeedbackMessage {
    let mut message = super::action::rmw::ExecuteKnifeCut_FeedbackMessage::default();
    message.goal_id.uuid = *goal_id;
    message.feedback = feedback;
    message
  }

  fn split_feedback_message(
    feedback: super::action::rmw::ExecuteKnifeCut_FeedbackMessage,
  ) -> (
    [u8; 16],
   super::action::rmw::ExecuteKnifeCut_Feedback,
  ) {
    (feedback.goal_id.uuid, feedback.feedback)
  }

  fn create_result_request(
    goal_id: &[u8; 16],
  ) -> super::action::rmw::ExecuteKnifeCut_GetResult_Request {
   super::action::rmw::ExecuteKnifeCut_GetResult_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
    }
  }

  fn get_result_request_uuid(
    request: &super::action::rmw::ExecuteKnifeCut_GetResult_Request,
  ) -> &[u8; 16] {
    &request.goal_id.uuid
  }

  fn create_result_response(
    status: i8,
    result: super::action::rmw::ExecuteKnifeCut_Result,
  ) -> super::action::rmw::ExecuteKnifeCut_GetResult_Response {
   super::action::rmw::ExecuteKnifeCut_GetResult_Response {
      status,
      result,
    }
  }

  fn split_result_response(
    response: super::action::rmw::ExecuteKnifeCut_GetResult_Response
  ) -> (
    i8,
   super::action::rmw::ExecuteKnifeCut_Result,
  ) {
    (response.status, response.result)
  }
}


