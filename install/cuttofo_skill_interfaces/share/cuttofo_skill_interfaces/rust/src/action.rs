
#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};



// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Goal

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuPrepare_Goal {

    // This member is not documented.
    #[allow(missing_docs)]
    pub profile: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub use_vision: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub manual_target_pose: geometry_msgs::msg::Pose,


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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuPrepare_Goal::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuPrepare_Goal {
  type RmwMsg = super::action::rmw::ExecuteTofuPrepare_Goal;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        profile: msg.profile.as_str().into(),
        use_vision: msg.use_vision,
        manual_target_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Owned(msg.manual_target_pose)).into_owned(),
        plane_angle_deg: msg.plane_angle_deg,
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
        fk_verify: msg.fk_verify,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        profile: msg.profile.as_str().into(),
      use_vision: msg.use_vision,
        manual_target_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Borrowed(&msg.manual_target_pose)).into_owned(),
      plane_angle_deg: msg.plane_angle_deg,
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
      fk_verify: msg.fk_verify,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      profile: msg.profile.to_string(),
      use_vision: msg.use_vision,
      manual_target_pose: geometry_msgs::msg::Pose::from_rmw_message(msg.manual_target_pose),
      plane_angle_deg: msg.plane_angle_deg,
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
      fk_verify: msg.fk_verify,
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Result

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuPrepare_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_code: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_tag: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stage_path: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub reached_tcp_pose: geometry_msgs::msg::Pose,


    // This member is not documented.
    #[allow(missing_docs)]
    pub reached_joints: Vec<f64>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub position_error_mm: f64,

}



impl Default for ExecuteTofuPrepare_Result {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuPrepare_Result::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuPrepare_Result {
  type RmwMsg = super::action::rmw::ExecuteTofuPrepare_Result;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
        error_code: msg.error_code,
        error_tag: msg.error_tag.as_str().into(),
        stage_path: msg.stage_path.as_str().into(),
        reached_tcp_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Owned(msg.reached_tcp_pose)).into_owned(),
        reached_joints: msg.reached_joints.into(),
        position_error_mm: msg.position_error_mm,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      error_code: msg.error_code,
        error_tag: msg.error_tag.as_str().into(),
        stage_path: msg.stage_path.as_str().into(),
        reached_tcp_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Borrowed(&msg.reached_tcp_pose)).into_owned(),
        reached_joints: msg.reached_joints.as_slice().into(),
      position_error_mm: msg.position_error_mm,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
      error_code: msg.error_code,
      error_tag: msg.error_tag.to_string(),
      stage_path: msg.stage_path.to_string(),
      reached_tcp_pose: geometry_msgs::msg::Pose::from_rmw_message(msg.reached_tcp_pose),
      reached_joints: msg.reached_joints
          .into_iter()
          .collect(),
      position_error_mm: msg.position_error_mm,
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_Feedback

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuPrepare_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub current_stage: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub progress: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub current_joints: Vec<f64>,

}



impl Default for ExecuteTofuPrepare_Feedback {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuPrepare_Feedback::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuPrepare_Feedback {
  type RmwMsg = super::action::rmw::ExecuteTofuPrepare_Feedback;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        current_stage: msg.current_stage.as_str().into(),
        progress: msg.progress,
        current_joints: msg.current_joints.into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        current_stage: msg.current_stage.as_str().into(),
      progress: msg.progress,
        current_joints: msg.current_joints.as_slice().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      current_stage: msg.current_stage.to_string(),
      progress: msg.progress,
      current_joints: msg.current_joints
          .into_iter()
          .collect(),
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_FeedbackMessage

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuPrepare_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::action::ExecuteTofuPrepare_Feedback,

}



impl Default for ExecuteTofuPrepare_FeedbackMessage {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuPrepare_FeedbackMessage::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuPrepare_FeedbackMessage {
  type RmwMsg = super::action::rmw::ExecuteTofuPrepare_FeedbackMessage;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        feedback: super::action::ExecuteTofuPrepare_Feedback::into_rmw_message(std::borrow::Cow::Owned(msg.feedback)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        feedback: super::action::ExecuteTofuPrepare_Feedback::into_rmw_message(std::borrow::Cow::Borrowed(&msg.feedback)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      feedback: super::action::ExecuteTofuPrepare_Feedback::from_rmw_message(msg.feedback),
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Goal

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuCutRound_Goal {

    // This member is not documented.
    #[allow(missing_docs)]
    pub profile: std::string::String,

}



impl Default for ExecuteTofuCutRound_Goal {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuCutRound_Goal::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuCutRound_Goal {
  type RmwMsg = super::action::rmw::ExecuteTofuCutRound_Goal;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        profile: msg.profile.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        profile: msg.profile.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      profile: msg.profile.to_string(),
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Result

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuCutRound_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_code: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_tag: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stage_path: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub executed_waypoints: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub elapsed_s: f64,

}



impl Default for ExecuteTofuCutRound_Result {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuCutRound_Result::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuCutRound_Result {
  type RmwMsg = super::action::rmw::ExecuteTofuCutRound_Result;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
        error_code: msg.error_code,
        error_tag: msg.error_tag.as_str().into(),
        stage_path: msg.stage_path.as_str().into(),
        executed_waypoints: msg.executed_waypoints,
        elapsed_s: msg.elapsed_s,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      error_code: msg.error_code,
        error_tag: msg.error_tag.as_str().into(),
        stage_path: msg.stage_path.as_str().into(),
      executed_waypoints: msg.executed_waypoints,
      elapsed_s: msg.elapsed_s,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
      error_code: msg.error_code,
      error_tag: msg.error_tag.to_string(),
      stage_path: msg.stage_path.to_string(),
      executed_waypoints: msg.executed_waypoints,
      elapsed_s: msg.elapsed_s,
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_Feedback

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuCutRound_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub current_stage: std::string::String,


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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuCutRound_Feedback::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuCutRound_Feedback {
  type RmwMsg = super::action::rmw::ExecuteTofuCutRound_Feedback;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        current_stage: msg.current_stage.as_str().into(),
        progress: msg.progress,
        waypoint_index: msg.waypoint_index,
        waypoint_count: msg.waypoint_count,
        waiting_for_resume: msg.waiting_for_resume,
        round_index: msg.round_index,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        current_stage: msg.current_stage.as_str().into(),
      progress: msg.progress,
      waypoint_index: msg.waypoint_index,
      waypoint_count: msg.waypoint_count,
      waiting_for_resume: msg.waiting_for_resume,
      round_index: msg.round_index,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      current_stage: msg.current_stage.to_string(),
      progress: msg.progress,
      waypoint_index: msg.waypoint_index,
      waypoint_count: msg.waypoint_count,
      waiting_for_resume: msg.waiting_for_resume,
      round_index: msg.round_index,
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_FeedbackMessage

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuCutRound_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::action::ExecuteTofuCutRound_Feedback,

}



impl Default for ExecuteTofuCutRound_FeedbackMessage {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuCutRound_FeedbackMessage::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuCutRound_FeedbackMessage {
  type RmwMsg = super::action::rmw::ExecuteTofuCutRound_FeedbackMessage;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        feedback: super::action::ExecuteTofuCutRound_Feedback::into_rmw_message(std::borrow::Cow::Owned(msg.feedback)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        feedback: super::action::ExecuteTofuCutRound_Feedback::into_rmw_message(std::borrow::Cow::Borrowed(&msg.feedback)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      feedback: super::action::ExecuteTofuCutRound_Feedback::from_rmw_message(msg.feedback),
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Goal

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuVerticalCut_Goal {

    // This member is not documented.
    #[allow(missing_docs)]
    pub profile: std::string::String,

}



impl Default for ExecuteTofuVerticalCut_Goal {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuVerticalCut_Goal::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuVerticalCut_Goal {
  type RmwMsg = super::action::rmw::ExecuteTofuVerticalCut_Goal;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        profile: msg.profile.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        profile: msg.profile.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      profile: msg.profile.to_string(),
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Result

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuVerticalCut_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_code: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_tag: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stage_path: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub executed_waypoints: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub elapsed_s: f64,

}



impl Default for ExecuteTofuVerticalCut_Result {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuVerticalCut_Result::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuVerticalCut_Result {
  type RmwMsg = super::action::rmw::ExecuteTofuVerticalCut_Result;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
        error_code: msg.error_code,
        error_tag: msg.error_tag.as_str().into(),
        stage_path: msg.stage_path.as_str().into(),
        executed_waypoints: msg.executed_waypoints,
        elapsed_s: msg.elapsed_s,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      error_code: msg.error_code,
        error_tag: msg.error_tag.as_str().into(),
        stage_path: msg.stage_path.as_str().into(),
      executed_waypoints: msg.executed_waypoints,
      elapsed_s: msg.elapsed_s,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
      error_code: msg.error_code,
      error_tag: msg.error_tag.to_string(),
      stage_path: msg.stage_path.to_string(),
      executed_waypoints: msg.executed_waypoints,
      elapsed_s: msg.elapsed_s,
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_Feedback

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuVerticalCut_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub current_stage: std::string::String,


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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuVerticalCut_Feedback::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuVerticalCut_Feedback {
  type RmwMsg = super::action::rmw::ExecuteTofuVerticalCut_Feedback;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        current_stage: msg.current_stage.as_str().into(),
        progress: msg.progress,
        waypoint_index: msg.waypoint_index,
        waypoint_count: msg.waypoint_count,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        current_stage: msg.current_stage.as_str().into(),
      progress: msg.progress,
      waypoint_index: msg.waypoint_index,
      waypoint_count: msg.waypoint_count,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      current_stage: msg.current_stage.to_string(),
      progress: msg.progress,
      waypoint_index: msg.waypoint_index,
      waypoint_count: msg.waypoint_count,
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_FeedbackMessage

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuVerticalCut_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::action::ExecuteTofuVerticalCut_Feedback,

}



impl Default for ExecuteTofuVerticalCut_FeedbackMessage {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuVerticalCut_FeedbackMessage::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuVerticalCut_FeedbackMessage {
  type RmwMsg = super::action::rmw::ExecuteTofuVerticalCut_FeedbackMessage;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        feedback: super::action::ExecuteTofuVerticalCut_Feedback::into_rmw_message(std::borrow::Cow::Owned(msg.feedback)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        feedback: super::action::ExecuteTofuVerticalCut_Feedback::into_rmw_message(std::borrow::Cow::Borrowed(&msg.feedback)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      feedback: super::action::ExecuteTofuVerticalCut_Feedback::from_rmw_message(msg.feedback),
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach_Goal

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteHandleApproach_Goal {

    // This member is not documented.
    #[allow(missing_docs)]
    pub profile: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub use_perception: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub handle_pose: geometry_msgs::msg::Pose,


    // This member is not documented.
    #[allow(missing_docs)]
    pub lock_timeout_s: f64,

}



impl Default for ExecuteHandleApproach_Goal {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteHandleApproach_Goal::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteHandleApproach_Goal {
  type RmwMsg = super::action::rmw::ExecuteHandleApproach_Goal;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        profile: msg.profile.as_str().into(),
        use_perception: msg.use_perception,
        handle_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Owned(msg.handle_pose)).into_owned(),
        lock_timeout_s: msg.lock_timeout_s,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        profile: msg.profile.as_str().into(),
      use_perception: msg.use_perception,
        handle_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Borrowed(&msg.handle_pose)).into_owned(),
      lock_timeout_s: msg.lock_timeout_s,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      profile: msg.profile.to_string(),
      use_perception: msg.use_perception,
      handle_pose: geometry_msgs::msg::Pose::from_rmw_message(msg.handle_pose),
      lock_timeout_s: msg.lock_timeout_s,
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach_Result

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteHandleApproach_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_code: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_tag: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stage_path: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub final_tcp_pose: geometry_msgs::msg::Pose,

}



impl Default for ExecuteHandleApproach_Result {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteHandleApproach_Result::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteHandleApproach_Result {
  type RmwMsg = super::action::rmw::ExecuteHandleApproach_Result;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
        error_code: msg.error_code,
        error_tag: msg.error_tag.as_str().into(),
        stage_path: msg.stage_path.as_str().into(),
        final_tcp_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Owned(msg.final_tcp_pose)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      error_code: msg.error_code,
        error_tag: msg.error_tag.as_str().into(),
        stage_path: msg.stage_path.as_str().into(),
        final_tcp_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Borrowed(&msg.final_tcp_pose)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
      error_code: msg.error_code,
      error_tag: msg.error_tag.to_string(),
      stage_path: msg.stage_path.to_string(),
      final_tcp_pose: geometry_msgs::msg::Pose::from_rmw_message(msg.final_tcp_pose),
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach_Feedback

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteHandleApproach_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub current_stage: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub progress: f32,

}



impl Default for ExecuteHandleApproach_Feedback {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteHandleApproach_Feedback::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteHandleApproach_Feedback {
  type RmwMsg = super::action::rmw::ExecuteHandleApproach_Feedback;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        current_stage: msg.current_stage.as_str().into(),
        progress: msg.progress,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        current_stage: msg.current_stage.as_str().into(),
      progress: msg.progress,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      current_stage: msg.current_stage.to_string(),
      progress: msg.progress,
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach_FeedbackMessage

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteHandleApproach_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::action::ExecuteHandleApproach_Feedback,

}



impl Default for ExecuteHandleApproach_FeedbackMessage {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteHandleApproach_FeedbackMessage::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteHandleApproach_FeedbackMessage {
  type RmwMsg = super::action::rmw::ExecuteHandleApproach_FeedbackMessage;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        feedback: super::action::ExecuteHandleApproach_Feedback::into_rmw_message(std::borrow::Cow::Owned(msg.feedback)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        feedback: super::action::ExecuteHandleApproach_Feedback::into_rmw_message(std::borrow::Cow::Borrowed(&msg.feedback)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      feedback: super::action::ExecuteHandleApproach_Feedback::from_rmw_message(msg.feedback),
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold_Goal

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteCucumberHold_Goal {

    // This member is not documented.
    #[allow(missing_docs)]
    pub profile: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub use_vision: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub timeout_s: f64,

}



impl Default for ExecuteCucumberHold_Goal {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteCucumberHold_Goal::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteCucumberHold_Goal {
  type RmwMsg = super::action::rmw::ExecuteCucumberHold_Goal;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        profile: msg.profile.as_str().into(),
        use_vision: msg.use_vision,
        timeout_s: msg.timeout_s,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        profile: msg.profile.as_str().into(),
      use_vision: msg.use_vision,
      timeout_s: msg.timeout_s,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      profile: msg.profile.to_string(),
      use_vision: msg.use_vision,
      timeout_s: msg.timeout_s,
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold_Result

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteCucumberHold_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_code: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_tag: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stage_path: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub hold_point_right: geometry_msgs::msg::Point,


    // This member is not documented.
    #[allow(missing_docs)]
    pub hold_point_left: geometry_msgs::msg::Point,

}



impl Default for ExecuteCucumberHold_Result {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteCucumberHold_Result::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteCucumberHold_Result {
  type RmwMsg = super::action::rmw::ExecuteCucumberHold_Result;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
        error_code: msg.error_code,
        error_tag: msg.error_tag.as_str().into(),
        stage_path: msg.stage_path.as_str().into(),
        hold_point_right: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Owned(msg.hold_point_right)).into_owned(),
        hold_point_left: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Owned(msg.hold_point_left)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      error_code: msg.error_code,
        error_tag: msg.error_tag.as_str().into(),
        stage_path: msg.stage_path.as_str().into(),
        hold_point_right: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Borrowed(&msg.hold_point_right)).into_owned(),
        hold_point_left: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Borrowed(&msg.hold_point_left)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
      error_code: msg.error_code,
      error_tag: msg.error_tag.to_string(),
      stage_path: msg.stage_path.to_string(),
      hold_point_right: geometry_msgs::msg::Point::from_rmw_message(msg.hold_point_right),
      hold_point_left: geometry_msgs::msg::Point::from_rmw_message(msg.hold_point_left),
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold_Feedback

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteCucumberHold_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub current_stage: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub progress: f32,

}



impl Default for ExecuteCucumberHold_Feedback {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteCucumberHold_Feedback::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteCucumberHold_Feedback {
  type RmwMsg = super::action::rmw::ExecuteCucumberHold_Feedback;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        current_stage: msg.current_stage.as_str().into(),
        progress: msg.progress,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        current_stage: msg.current_stage.as_str().into(),
      progress: msg.progress,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      current_stage: msg.current_stage.to_string(),
      progress: msg.progress,
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold_FeedbackMessage

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteCucumberHold_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::action::ExecuteCucumberHold_Feedback,

}



impl Default for ExecuteCucumberHold_FeedbackMessage {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteCucumberHold_FeedbackMessage::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteCucumberHold_FeedbackMessage {
  type RmwMsg = super::action::rmw::ExecuteCucumberHold_FeedbackMessage;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        feedback: super::action::ExecuteCucumberHold_Feedback::into_rmw_message(std::borrow::Cow::Owned(msg.feedback)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        feedback: super::action::ExecuteCucumberHold_Feedback::into_rmw_message(std::borrow::Cow::Borrowed(&msg.feedback)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      feedback: super::action::ExecuteCucumberHold_Feedback::from_rmw_message(msg.feedback),
    }
  }
}






// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuPrepare_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::action::ExecuteTofuPrepare_Goal,

}



impl Default for ExecuteTofuPrepare_SendGoal_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuPrepare_SendGoal_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuPrepare_SendGoal_Request {
  type RmwMsg = super::action::rmw::ExecuteTofuPrepare_SendGoal_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        goal: super::action::ExecuteTofuPrepare_Goal::into_rmw_message(std::borrow::Cow::Owned(msg.goal)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        goal: super::action::ExecuteTofuPrepare_Goal::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      goal: super::action::ExecuteTofuPrepare_Goal::from_rmw_message(msg.goal),
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_SendGoal_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuPrepare_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::Time,

}



impl Default for ExecuteTofuPrepare_SendGoal_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuPrepare_SendGoal_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuPrepare_SendGoal_Response {
  type RmwMsg = super::action::rmw::ExecuteTofuPrepare_SendGoal_Response;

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


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuPrepare_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,

}



impl Default for ExecuteTofuPrepare_GetResult_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuPrepare_GetResult_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuPrepare_GetResult_Request {
  type RmwMsg = super::action::rmw::ExecuteTofuPrepare_GetResult_Request;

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


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare_GetResult_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuPrepare_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::action::ExecuteTofuPrepare_Result,

}



impl Default for ExecuteTofuPrepare_GetResult_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuPrepare_GetResult_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuPrepare_GetResult_Response {
  type RmwMsg = super::action::rmw::ExecuteTofuPrepare_GetResult_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        status: msg.status,
        result: super::action::ExecuteTofuPrepare_Result::into_rmw_message(std::borrow::Cow::Owned(msg.result)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      status: msg.status,
        result: super::action::ExecuteTofuPrepare_Result::into_rmw_message(std::borrow::Cow::Borrowed(&msg.result)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      status: msg.status,
      result: super::action::ExecuteTofuPrepare_Result::from_rmw_message(msg.result),
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuCutRound_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::action::ExecuteTofuCutRound_Goal,

}



impl Default for ExecuteTofuCutRound_SendGoal_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuCutRound_SendGoal_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuCutRound_SendGoal_Request {
  type RmwMsg = super::action::rmw::ExecuteTofuCutRound_SendGoal_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        goal: super::action::ExecuteTofuCutRound_Goal::into_rmw_message(std::borrow::Cow::Owned(msg.goal)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        goal: super::action::ExecuteTofuCutRound_Goal::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      goal: super::action::ExecuteTofuCutRound_Goal::from_rmw_message(msg.goal),
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_SendGoal_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuCutRound_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::Time,

}



impl Default for ExecuteTofuCutRound_SendGoal_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuCutRound_SendGoal_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuCutRound_SendGoal_Response {
  type RmwMsg = super::action::rmw::ExecuteTofuCutRound_SendGoal_Response;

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


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuCutRound_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,

}



impl Default for ExecuteTofuCutRound_GetResult_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuCutRound_GetResult_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuCutRound_GetResult_Request {
  type RmwMsg = super::action::rmw::ExecuteTofuCutRound_GetResult_Request;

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


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound_GetResult_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuCutRound_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::action::ExecuteTofuCutRound_Result,

}



impl Default for ExecuteTofuCutRound_GetResult_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuCutRound_GetResult_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuCutRound_GetResult_Response {
  type RmwMsg = super::action::rmw::ExecuteTofuCutRound_GetResult_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        status: msg.status,
        result: super::action::ExecuteTofuCutRound_Result::into_rmw_message(std::borrow::Cow::Owned(msg.result)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      status: msg.status,
        result: super::action::ExecuteTofuCutRound_Result::into_rmw_message(std::borrow::Cow::Borrowed(&msg.result)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      status: msg.status,
      result: super::action::ExecuteTofuCutRound_Result::from_rmw_message(msg.result),
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuVerticalCut_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::action::ExecuteTofuVerticalCut_Goal,

}



impl Default for ExecuteTofuVerticalCut_SendGoal_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuVerticalCut_SendGoal_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuVerticalCut_SendGoal_Request {
  type RmwMsg = super::action::rmw::ExecuteTofuVerticalCut_SendGoal_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        goal: super::action::ExecuteTofuVerticalCut_Goal::into_rmw_message(std::borrow::Cow::Owned(msg.goal)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        goal: super::action::ExecuteTofuVerticalCut_Goal::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      goal: super::action::ExecuteTofuVerticalCut_Goal::from_rmw_message(msg.goal),
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_SendGoal_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuVerticalCut_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::Time,

}



impl Default for ExecuteTofuVerticalCut_SendGoal_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuVerticalCut_SendGoal_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuVerticalCut_SendGoal_Response {
  type RmwMsg = super::action::rmw::ExecuteTofuVerticalCut_SendGoal_Response;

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


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuVerticalCut_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,

}



impl Default for ExecuteTofuVerticalCut_GetResult_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuVerticalCut_GetResult_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuVerticalCut_GetResult_Request {
  type RmwMsg = super::action::rmw::ExecuteTofuVerticalCut_GetResult_Request;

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


// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut_GetResult_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteTofuVerticalCut_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::action::ExecuteTofuVerticalCut_Result,

}



impl Default for ExecuteTofuVerticalCut_GetResult_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteTofuVerticalCut_GetResult_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteTofuVerticalCut_GetResult_Response {
  type RmwMsg = super::action::rmw::ExecuteTofuVerticalCut_GetResult_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        status: msg.status,
        result: super::action::ExecuteTofuVerticalCut_Result::into_rmw_message(std::borrow::Cow::Owned(msg.result)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      status: msg.status,
        result: super::action::ExecuteTofuVerticalCut_Result::into_rmw_message(std::borrow::Cow::Borrowed(&msg.result)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      status: msg.status,
      result: super::action::ExecuteTofuVerticalCut_Result::from_rmw_message(msg.result),
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteHandleApproach_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::action::ExecuteHandleApproach_Goal,

}



impl Default for ExecuteHandleApproach_SendGoal_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteHandleApproach_SendGoal_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteHandleApproach_SendGoal_Request {
  type RmwMsg = super::action::rmw::ExecuteHandleApproach_SendGoal_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        goal: super::action::ExecuteHandleApproach_Goal::into_rmw_message(std::borrow::Cow::Owned(msg.goal)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        goal: super::action::ExecuteHandleApproach_Goal::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      goal: super::action::ExecuteHandleApproach_Goal::from_rmw_message(msg.goal),
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach_SendGoal_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteHandleApproach_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::Time,

}



impl Default for ExecuteHandleApproach_SendGoal_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteHandleApproach_SendGoal_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteHandleApproach_SendGoal_Response {
  type RmwMsg = super::action::rmw::ExecuteHandleApproach_SendGoal_Response;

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


// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteHandleApproach_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,

}



impl Default for ExecuteHandleApproach_GetResult_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteHandleApproach_GetResult_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteHandleApproach_GetResult_Request {
  type RmwMsg = super::action::rmw::ExecuteHandleApproach_GetResult_Request;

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


// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach_GetResult_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteHandleApproach_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::action::ExecuteHandleApproach_Result,

}



impl Default for ExecuteHandleApproach_GetResult_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteHandleApproach_GetResult_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteHandleApproach_GetResult_Response {
  type RmwMsg = super::action::rmw::ExecuteHandleApproach_GetResult_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        status: msg.status,
        result: super::action::ExecuteHandleApproach_Result::into_rmw_message(std::borrow::Cow::Owned(msg.result)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      status: msg.status,
        result: super::action::ExecuteHandleApproach_Result::into_rmw_message(std::borrow::Cow::Borrowed(&msg.result)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      status: msg.status,
      result: super::action::ExecuteHandleApproach_Result::from_rmw_message(msg.result),
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteCucumberHold_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::action::ExecuteCucumberHold_Goal,

}



impl Default for ExecuteCucumberHold_SendGoal_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteCucumberHold_SendGoal_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteCucumberHold_SendGoal_Request {
  type RmwMsg = super::action::rmw::ExecuteCucumberHold_SendGoal_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        goal: super::action::ExecuteCucumberHold_Goal::into_rmw_message(std::borrow::Cow::Owned(msg.goal)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        goal: super::action::ExecuteCucumberHold_Goal::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      goal: super::action::ExecuteCucumberHold_Goal::from_rmw_message(msg.goal),
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteCucumberHold_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::Time,

}



impl Default for ExecuteCucumberHold_SendGoal_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteCucumberHold_SendGoal_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteCucumberHold_SendGoal_Response {
  type RmwMsg = super::action::rmw::ExecuteCucumberHold_SendGoal_Response;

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


// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteCucumberHold_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,

}



impl Default for ExecuteCucumberHold_GetResult_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteCucumberHold_GetResult_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteCucumberHold_GetResult_Request {
  type RmwMsg = super::action::rmw::ExecuteCucumberHold_GetResult_Request;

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


// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ExecuteCucumberHold_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::action::ExecuteCucumberHold_Result,

}



impl Default for ExecuteCucumberHold_GetResult_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ExecuteCucumberHold_GetResult_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ExecuteCucumberHold_GetResult_Response {
  type RmwMsg = super::action::rmw::ExecuteCucumberHold_GetResult_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        status: msg.status,
        result: super::action::ExecuteCucumberHold_Result::into_rmw_message(std::borrow::Cow::Owned(msg.result)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      status: msg.status,
        result: super::action::ExecuteCucumberHold_Result::into_rmw_message(std::borrow::Cow::Borrowed(&msg.result)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      status: msg.status,
      result: super::action::ExecuteCucumberHold_Result::from_rmw_message(msg.result),
    }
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






#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_action_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuPrepare
#[allow(missing_docs, non_camel_case_types)]
pub struct ExecuteTofuPrepare;

impl rosidl_runtime_rs::Action for ExecuteTofuPrepare {
  // --- Associated types for client library users ---
  /// The goal message defined in the action definition.
  type Goal = ExecuteTofuPrepare_Goal;

  /// The result message defined in the action definition.
  type Result = ExecuteTofuPrepare_Result;

  /// The feedback message defined in the action definition.
  type Feedback = ExecuteTofuPrepare_Feedback;

  // --- Associated types for client library implementation ---
  /// The feedback message with generic fields which wraps the feedback message.
  type FeedbackMessage = super::action::ExecuteTofuPrepare_FeedbackMessage;

  /// The send_goal service using a wrapped version of the goal message as a request.
  type SendGoalService = super::action::ExecuteTofuPrepare_SendGoal;

  /// The generic service to cancel a goal.
  type CancelGoalService = action_msgs::srv::rmw::CancelGoal;

  /// The get_result service using a wrapped version of the result message as a response.
  type GetResultService = super::action::ExecuteTofuPrepare_GetResult;

  // --- Methods for client library implementation ---
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_action_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuPrepare() }
  }

  fn create_goal_request(
    goal_id: &[u8; 16],
    goal: super::action::rmw::ExecuteTofuPrepare_Goal,
  ) -> super::action::rmw::ExecuteTofuPrepare_SendGoal_Request {
   super::action::rmw::ExecuteTofuPrepare_SendGoal_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
      goal,
    }
  }

  fn split_goal_request(
    request: super::action::rmw::ExecuteTofuPrepare_SendGoal_Request,
  ) -> (
    [u8; 16],
   super::action::rmw::ExecuteTofuPrepare_Goal,
  ) {
    (request.goal_id.uuid, request.goal)
  }

  fn create_goal_response(
    accepted: bool,
    stamp: (i32, u32),
  ) -> super::action::rmw::ExecuteTofuPrepare_SendGoal_Response {
   super::action::rmw::ExecuteTofuPrepare_SendGoal_Response {
      accepted,
      stamp: builtin_interfaces::msg::rmw::Time {
        sec: stamp.0,
        nanosec: stamp.1,
      },
    }
  }

  fn get_goal_response_accepted(
    response: &super::action::rmw::ExecuteTofuPrepare_SendGoal_Response,
  ) -> bool {
    response.accepted
  }

  fn get_goal_response_stamp(
    response: &super::action::rmw::ExecuteTofuPrepare_SendGoal_Response,
  ) -> (i32, u32) {
    (response.stamp.sec, response.stamp.nanosec)
  }

  fn create_feedback_message(
    goal_id: &[u8; 16],
    feedback: super::action::rmw::ExecuteTofuPrepare_Feedback,
  ) -> super::action::rmw::ExecuteTofuPrepare_FeedbackMessage {
    let mut message = super::action::rmw::ExecuteTofuPrepare_FeedbackMessage::default();
    message.goal_id.uuid = *goal_id;
    message.feedback = feedback;
    message
  }

  fn split_feedback_message(
    feedback: super::action::rmw::ExecuteTofuPrepare_FeedbackMessage,
  ) -> (
    [u8; 16],
   super::action::rmw::ExecuteTofuPrepare_Feedback,
  ) {
    (feedback.goal_id.uuid, feedback.feedback)
  }

  fn create_result_request(
    goal_id: &[u8; 16],
  ) -> super::action::rmw::ExecuteTofuPrepare_GetResult_Request {
   super::action::rmw::ExecuteTofuPrepare_GetResult_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
    }
  }

  fn get_result_request_uuid(
    request: &super::action::rmw::ExecuteTofuPrepare_GetResult_Request,
  ) -> &[u8; 16] {
    &request.goal_id.uuid
  }

  fn create_result_response(
    status: i8,
    result: super::action::rmw::ExecuteTofuPrepare_Result,
  ) -> super::action::rmw::ExecuteTofuPrepare_GetResult_Response {
   super::action::rmw::ExecuteTofuPrepare_GetResult_Response {
      status,
      result,
    }
  }

  fn split_result_response(
    response: super::action::rmw::ExecuteTofuPrepare_GetResult_Response
  ) -> (
    i8,
   super::action::rmw::ExecuteTofuPrepare_Result,
  ) {
    (response.status, response.result)
  }
}




#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_action_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuCutRound
#[allow(missing_docs, non_camel_case_types)]
pub struct ExecuteTofuCutRound;

impl rosidl_runtime_rs::Action for ExecuteTofuCutRound {
  // --- Associated types for client library users ---
  /// The goal message defined in the action definition.
  type Goal = ExecuteTofuCutRound_Goal;

  /// The result message defined in the action definition.
  type Result = ExecuteTofuCutRound_Result;

  /// The feedback message defined in the action definition.
  type Feedback = ExecuteTofuCutRound_Feedback;

  // --- Associated types for client library implementation ---
  /// The feedback message with generic fields which wraps the feedback message.
  type FeedbackMessage = super::action::ExecuteTofuCutRound_FeedbackMessage;

  /// The send_goal service using a wrapped version of the goal message as a request.
  type SendGoalService = super::action::ExecuteTofuCutRound_SendGoal;

  /// The generic service to cancel a goal.
  type CancelGoalService = action_msgs::srv::rmw::CancelGoal;

  /// The get_result service using a wrapped version of the result message as a response.
  type GetResultService = super::action::ExecuteTofuCutRound_GetResult;

  // --- Methods for client library implementation ---
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_action_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuCutRound() }
  }

  fn create_goal_request(
    goal_id: &[u8; 16],
    goal: super::action::rmw::ExecuteTofuCutRound_Goal,
  ) -> super::action::rmw::ExecuteTofuCutRound_SendGoal_Request {
   super::action::rmw::ExecuteTofuCutRound_SendGoal_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
      goal,
    }
  }

  fn split_goal_request(
    request: super::action::rmw::ExecuteTofuCutRound_SendGoal_Request,
  ) -> (
    [u8; 16],
   super::action::rmw::ExecuteTofuCutRound_Goal,
  ) {
    (request.goal_id.uuid, request.goal)
  }

  fn create_goal_response(
    accepted: bool,
    stamp: (i32, u32),
  ) -> super::action::rmw::ExecuteTofuCutRound_SendGoal_Response {
   super::action::rmw::ExecuteTofuCutRound_SendGoal_Response {
      accepted,
      stamp: builtin_interfaces::msg::rmw::Time {
        sec: stamp.0,
        nanosec: stamp.1,
      },
    }
  }

  fn get_goal_response_accepted(
    response: &super::action::rmw::ExecuteTofuCutRound_SendGoal_Response,
  ) -> bool {
    response.accepted
  }

  fn get_goal_response_stamp(
    response: &super::action::rmw::ExecuteTofuCutRound_SendGoal_Response,
  ) -> (i32, u32) {
    (response.stamp.sec, response.stamp.nanosec)
  }

  fn create_feedback_message(
    goal_id: &[u8; 16],
    feedback: super::action::rmw::ExecuteTofuCutRound_Feedback,
  ) -> super::action::rmw::ExecuteTofuCutRound_FeedbackMessage {
    let mut message = super::action::rmw::ExecuteTofuCutRound_FeedbackMessage::default();
    message.goal_id.uuid = *goal_id;
    message.feedback = feedback;
    message
  }

  fn split_feedback_message(
    feedback: super::action::rmw::ExecuteTofuCutRound_FeedbackMessage,
  ) -> (
    [u8; 16],
   super::action::rmw::ExecuteTofuCutRound_Feedback,
  ) {
    (feedback.goal_id.uuid, feedback.feedback)
  }

  fn create_result_request(
    goal_id: &[u8; 16],
  ) -> super::action::rmw::ExecuteTofuCutRound_GetResult_Request {
   super::action::rmw::ExecuteTofuCutRound_GetResult_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
    }
  }

  fn get_result_request_uuid(
    request: &super::action::rmw::ExecuteTofuCutRound_GetResult_Request,
  ) -> &[u8; 16] {
    &request.goal_id.uuid
  }

  fn create_result_response(
    status: i8,
    result: super::action::rmw::ExecuteTofuCutRound_Result,
  ) -> super::action::rmw::ExecuteTofuCutRound_GetResult_Response {
   super::action::rmw::ExecuteTofuCutRound_GetResult_Response {
      status,
      result,
    }
  }

  fn split_result_response(
    response: super::action::rmw::ExecuteTofuCutRound_GetResult_Response
  ) -> (
    i8,
   super::action::rmw::ExecuteTofuCutRound_Result,
  ) {
    (response.status, response.result)
  }
}




#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_action_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut
#[allow(missing_docs, non_camel_case_types)]
pub struct ExecuteTofuVerticalCut;

impl rosidl_runtime_rs::Action for ExecuteTofuVerticalCut {
  // --- Associated types for client library users ---
  /// The goal message defined in the action definition.
  type Goal = ExecuteTofuVerticalCut_Goal;

  /// The result message defined in the action definition.
  type Result = ExecuteTofuVerticalCut_Result;

  /// The feedback message defined in the action definition.
  type Feedback = ExecuteTofuVerticalCut_Feedback;

  // --- Associated types for client library implementation ---
  /// The feedback message with generic fields which wraps the feedback message.
  type FeedbackMessage = super::action::ExecuteTofuVerticalCut_FeedbackMessage;

  /// The send_goal service using a wrapped version of the goal message as a request.
  type SendGoalService = super::action::ExecuteTofuVerticalCut_SendGoal;

  /// The generic service to cancel a goal.
  type CancelGoalService = action_msgs::srv::rmw::CancelGoal;

  /// The get_result service using a wrapped version of the result message as a response.
  type GetResultService = super::action::ExecuteTofuVerticalCut_GetResult;

  // --- Methods for client library implementation ---
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_action_type_support_handle__cuttofo_skill_interfaces__action__ExecuteTofuVerticalCut() }
  }

  fn create_goal_request(
    goal_id: &[u8; 16],
    goal: super::action::rmw::ExecuteTofuVerticalCut_Goal,
  ) -> super::action::rmw::ExecuteTofuVerticalCut_SendGoal_Request {
   super::action::rmw::ExecuteTofuVerticalCut_SendGoal_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
      goal,
    }
  }

  fn split_goal_request(
    request: super::action::rmw::ExecuteTofuVerticalCut_SendGoal_Request,
  ) -> (
    [u8; 16],
   super::action::rmw::ExecuteTofuVerticalCut_Goal,
  ) {
    (request.goal_id.uuid, request.goal)
  }

  fn create_goal_response(
    accepted: bool,
    stamp: (i32, u32),
  ) -> super::action::rmw::ExecuteTofuVerticalCut_SendGoal_Response {
   super::action::rmw::ExecuteTofuVerticalCut_SendGoal_Response {
      accepted,
      stamp: builtin_interfaces::msg::rmw::Time {
        sec: stamp.0,
        nanosec: stamp.1,
      },
    }
  }

  fn get_goal_response_accepted(
    response: &super::action::rmw::ExecuteTofuVerticalCut_SendGoal_Response,
  ) -> bool {
    response.accepted
  }

  fn get_goal_response_stamp(
    response: &super::action::rmw::ExecuteTofuVerticalCut_SendGoal_Response,
  ) -> (i32, u32) {
    (response.stamp.sec, response.stamp.nanosec)
  }

  fn create_feedback_message(
    goal_id: &[u8; 16],
    feedback: super::action::rmw::ExecuteTofuVerticalCut_Feedback,
  ) -> super::action::rmw::ExecuteTofuVerticalCut_FeedbackMessage {
    let mut message = super::action::rmw::ExecuteTofuVerticalCut_FeedbackMessage::default();
    message.goal_id.uuid = *goal_id;
    message.feedback = feedback;
    message
  }

  fn split_feedback_message(
    feedback: super::action::rmw::ExecuteTofuVerticalCut_FeedbackMessage,
  ) -> (
    [u8; 16],
   super::action::rmw::ExecuteTofuVerticalCut_Feedback,
  ) {
    (feedback.goal_id.uuid, feedback.feedback)
  }

  fn create_result_request(
    goal_id: &[u8; 16],
  ) -> super::action::rmw::ExecuteTofuVerticalCut_GetResult_Request {
   super::action::rmw::ExecuteTofuVerticalCut_GetResult_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
    }
  }

  fn get_result_request_uuid(
    request: &super::action::rmw::ExecuteTofuVerticalCut_GetResult_Request,
  ) -> &[u8; 16] {
    &request.goal_id.uuid
  }

  fn create_result_response(
    status: i8,
    result: super::action::rmw::ExecuteTofuVerticalCut_Result,
  ) -> super::action::rmw::ExecuteTofuVerticalCut_GetResult_Response {
   super::action::rmw::ExecuteTofuVerticalCut_GetResult_Response {
      status,
      result,
    }
  }

  fn split_result_response(
    response: super::action::rmw::ExecuteTofuVerticalCut_GetResult_Response
  ) -> (
    i8,
   super::action::rmw::ExecuteTofuVerticalCut_Result,
  ) {
    (response.status, response.result)
  }
}




#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_action_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteHandleApproach
#[allow(missing_docs, non_camel_case_types)]
pub struct ExecuteHandleApproach;

impl rosidl_runtime_rs::Action for ExecuteHandleApproach {
  // --- Associated types for client library users ---
  /// The goal message defined in the action definition.
  type Goal = ExecuteHandleApproach_Goal;

  /// The result message defined in the action definition.
  type Result = ExecuteHandleApproach_Result;

  /// The feedback message defined in the action definition.
  type Feedback = ExecuteHandleApproach_Feedback;

  // --- Associated types for client library implementation ---
  /// The feedback message with generic fields which wraps the feedback message.
  type FeedbackMessage = super::action::ExecuteHandleApproach_FeedbackMessage;

  /// The send_goal service using a wrapped version of the goal message as a request.
  type SendGoalService = super::action::ExecuteHandleApproach_SendGoal;

  /// The generic service to cancel a goal.
  type CancelGoalService = action_msgs::srv::rmw::CancelGoal;

  /// The get_result service using a wrapped version of the result message as a response.
  type GetResultService = super::action::ExecuteHandleApproach_GetResult;

  // --- Methods for client library implementation ---
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_action_type_support_handle__cuttofo_skill_interfaces__action__ExecuteHandleApproach() }
  }

  fn create_goal_request(
    goal_id: &[u8; 16],
    goal: super::action::rmw::ExecuteHandleApproach_Goal,
  ) -> super::action::rmw::ExecuteHandleApproach_SendGoal_Request {
   super::action::rmw::ExecuteHandleApproach_SendGoal_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
      goal,
    }
  }

  fn split_goal_request(
    request: super::action::rmw::ExecuteHandleApproach_SendGoal_Request,
  ) -> (
    [u8; 16],
   super::action::rmw::ExecuteHandleApproach_Goal,
  ) {
    (request.goal_id.uuid, request.goal)
  }

  fn create_goal_response(
    accepted: bool,
    stamp: (i32, u32),
  ) -> super::action::rmw::ExecuteHandleApproach_SendGoal_Response {
   super::action::rmw::ExecuteHandleApproach_SendGoal_Response {
      accepted,
      stamp: builtin_interfaces::msg::rmw::Time {
        sec: stamp.0,
        nanosec: stamp.1,
      },
    }
  }

  fn get_goal_response_accepted(
    response: &super::action::rmw::ExecuteHandleApproach_SendGoal_Response,
  ) -> bool {
    response.accepted
  }

  fn get_goal_response_stamp(
    response: &super::action::rmw::ExecuteHandleApproach_SendGoal_Response,
  ) -> (i32, u32) {
    (response.stamp.sec, response.stamp.nanosec)
  }

  fn create_feedback_message(
    goal_id: &[u8; 16],
    feedback: super::action::rmw::ExecuteHandleApproach_Feedback,
  ) -> super::action::rmw::ExecuteHandleApproach_FeedbackMessage {
    let mut message = super::action::rmw::ExecuteHandleApproach_FeedbackMessage::default();
    message.goal_id.uuid = *goal_id;
    message.feedback = feedback;
    message
  }

  fn split_feedback_message(
    feedback: super::action::rmw::ExecuteHandleApproach_FeedbackMessage,
  ) -> (
    [u8; 16],
   super::action::rmw::ExecuteHandleApproach_Feedback,
  ) {
    (feedback.goal_id.uuid, feedback.feedback)
  }

  fn create_result_request(
    goal_id: &[u8; 16],
  ) -> super::action::rmw::ExecuteHandleApproach_GetResult_Request {
   super::action::rmw::ExecuteHandleApproach_GetResult_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
    }
  }

  fn get_result_request_uuid(
    request: &super::action::rmw::ExecuteHandleApproach_GetResult_Request,
  ) -> &[u8; 16] {
    &request.goal_id.uuid
  }

  fn create_result_response(
    status: i8,
    result: super::action::rmw::ExecuteHandleApproach_Result,
  ) -> super::action::rmw::ExecuteHandleApproach_GetResult_Response {
   super::action::rmw::ExecuteHandleApproach_GetResult_Response {
      status,
      result,
    }
  }

  fn split_result_response(
    response: super::action::rmw::ExecuteHandleApproach_GetResult_Response
  ) -> (
    i8,
   super::action::rmw::ExecuteHandleApproach_Result,
  ) {
    (response.status, response.result)
  }
}




#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_action_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_skill_interfaces__action__ExecuteCucumberHold
#[allow(missing_docs, non_camel_case_types)]
pub struct ExecuteCucumberHold;

impl rosidl_runtime_rs::Action for ExecuteCucumberHold {
  // --- Associated types for client library users ---
  /// The goal message defined in the action definition.
  type Goal = ExecuteCucumberHold_Goal;

  /// The result message defined in the action definition.
  type Result = ExecuteCucumberHold_Result;

  /// The feedback message defined in the action definition.
  type Feedback = ExecuteCucumberHold_Feedback;

  // --- Associated types for client library implementation ---
  /// The feedback message with generic fields which wraps the feedback message.
  type FeedbackMessage = super::action::ExecuteCucumberHold_FeedbackMessage;

  /// The send_goal service using a wrapped version of the goal message as a request.
  type SendGoalService = super::action::ExecuteCucumberHold_SendGoal;

  /// The generic service to cancel a goal.
  type CancelGoalService = action_msgs::srv::rmw::CancelGoal;

  /// The get_result service using a wrapped version of the result message as a response.
  type GetResultService = super::action::ExecuteCucumberHold_GetResult;

  // --- Methods for client library implementation ---
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_action_type_support_handle__cuttofo_skill_interfaces__action__ExecuteCucumberHold() }
  }

  fn create_goal_request(
    goal_id: &[u8; 16],
    goal: super::action::rmw::ExecuteCucumberHold_Goal,
  ) -> super::action::rmw::ExecuteCucumberHold_SendGoal_Request {
   super::action::rmw::ExecuteCucumberHold_SendGoal_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
      goal,
    }
  }

  fn split_goal_request(
    request: super::action::rmw::ExecuteCucumberHold_SendGoal_Request,
  ) -> (
    [u8; 16],
   super::action::rmw::ExecuteCucumberHold_Goal,
  ) {
    (request.goal_id.uuid, request.goal)
  }

  fn create_goal_response(
    accepted: bool,
    stamp: (i32, u32),
  ) -> super::action::rmw::ExecuteCucumberHold_SendGoal_Response {
   super::action::rmw::ExecuteCucumberHold_SendGoal_Response {
      accepted,
      stamp: builtin_interfaces::msg::rmw::Time {
        sec: stamp.0,
        nanosec: stamp.1,
      },
    }
  }

  fn get_goal_response_accepted(
    response: &super::action::rmw::ExecuteCucumberHold_SendGoal_Response,
  ) -> bool {
    response.accepted
  }

  fn get_goal_response_stamp(
    response: &super::action::rmw::ExecuteCucumberHold_SendGoal_Response,
  ) -> (i32, u32) {
    (response.stamp.sec, response.stamp.nanosec)
  }

  fn create_feedback_message(
    goal_id: &[u8; 16],
    feedback: super::action::rmw::ExecuteCucumberHold_Feedback,
  ) -> super::action::rmw::ExecuteCucumberHold_FeedbackMessage {
    let mut message = super::action::rmw::ExecuteCucumberHold_FeedbackMessage::default();
    message.goal_id.uuid = *goal_id;
    message.feedback = feedback;
    message
  }

  fn split_feedback_message(
    feedback: super::action::rmw::ExecuteCucumberHold_FeedbackMessage,
  ) -> (
    [u8; 16],
   super::action::rmw::ExecuteCucumberHold_Feedback,
  ) {
    (feedback.goal_id.uuid, feedback.feedback)
  }

  fn create_result_request(
    goal_id: &[u8; 16],
  ) -> super::action::rmw::ExecuteCucumberHold_GetResult_Request {
   super::action::rmw::ExecuteCucumberHold_GetResult_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
    }
  }

  fn get_result_request_uuid(
    request: &super::action::rmw::ExecuteCucumberHold_GetResult_Request,
  ) -> &[u8; 16] {
    &request.goal_id.uuid
  }

  fn create_result_response(
    status: i8,
    result: super::action::rmw::ExecuteCucumberHold_Result,
  ) -> super::action::rmw::ExecuteCucumberHold_GetResult_Response {
   super::action::rmw::ExecuteCucumberHold_GetResult_Response {
      status,
      result,
    }
  }

  fn split_result_response(
    response: super::action::rmw::ExecuteCucumberHold_GetResult_Response
  ) -> (
    i8,
   super::action::rmw::ExecuteCucumberHold_Result,
  ) {
    (response.status, response.result)
  }
}


