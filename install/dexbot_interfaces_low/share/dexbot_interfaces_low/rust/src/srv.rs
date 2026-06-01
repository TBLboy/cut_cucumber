#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};




// Corresponds to dexbot_interfaces_low__srv__ComputeIK_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ComputeIK_Request {
    /// Request
    pub header: std_msgs::msg::Header,

    /// 目标位姿
    pub target_pose: geometry_msgs::msg::Pose,

    /// 种子关节角 (可选)
    pub seed_state: Vec<f64>,

    /// 位置容差 (m)
    pub position_tolerance: f32,

    /// 姿态容差 (rad)
    pub orientation_tolerance: f32,

}



impl Default for ComputeIK_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::ComputeIK_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ComputeIK_Request {
  type RmwMsg = super::srv::rmw::ComputeIK_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        target_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Owned(msg.target_pose)).into_owned(),
        seed_state: msg.seed_state.into(),
        position_tolerance: msg.position_tolerance,
        orientation_tolerance: msg.orientation_tolerance,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
        target_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Borrowed(&msg.target_pose)).into_owned(),
        seed_state: msg.seed_state.as_slice().into(),
      position_tolerance: msg.position_tolerance,
      orientation_tolerance: msg.orientation_tolerance,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      target_pose: geometry_msgs::msg::Pose::from_rmw_message(msg.target_pose),
      seed_state: msg.seed_state
          .into_iter()
          .collect(),
      position_tolerance: msg.position_tolerance,
      orientation_tolerance: msg.orientation_tolerance,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__ComputeIK_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ComputeIK_Response {
    /// Response
    /// 求解是否成功
    pub success: bool,

    /// 状态消息
    pub message: std::string::String,

    /// 关节角解 (rad)
    pub joint_positions: Vec<f64>,

    /// 求解耗时
    pub solving_time_ms: f32,

}



impl Default for ComputeIK_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::ComputeIK_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ComputeIK_Response {
  type RmwMsg = super::srv::rmw::ComputeIK_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
        joint_positions: msg.joint_positions.into(),
        solving_time_ms: msg.solving_time_ms,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
        joint_positions: msg.joint_positions.as_slice().into(),
      solving_time_ms: msg.solving_time_ms,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
      joint_positions: msg.joint_positions
          .into_iter()
          .collect(),
      solving_time_ms: msg.solving_time_ms,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__GetRobotState_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GetRobotState_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub structure_needs_at_least_one_member: u8,

}



impl Default for GetRobotState_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::GetRobotState_Request::default())
  }
}

impl rosidl_runtime_rs::Message for GetRobotState_Request {
  type RmwMsg = super::srv::rmw::GetRobotState_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__GetRobotState_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GetRobotState_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

    /// 7 joint angles in radians
    pub joint_positions: Vec<f64>,

    /// Current end-effector pose
    pub cartesian_pose: geometry_msgs::msg::Pose,

}



impl Default for GetRobotState_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::GetRobotState_Response::default())
  }
}

impl rosidl_runtime_rs::Message for GetRobotState_Response {
  type RmwMsg = super::srv::rmw::GetRobotState_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
        joint_positions: msg.joint_positions.into(),
        cartesian_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Owned(msg.cartesian_pose)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
        joint_positions: msg.joint_positions.as_slice().into(),
        cartesian_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Borrowed(&msg.cartesian_pose)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
      joint_positions: msg.joint_positions
          .into_iter()
          .collect(),
      cartesian_pose: geometry_msgs::msg::Pose::from_rmw_message(msg.cartesian_pose),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__GripperAction_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GripperAction_Request {
    /// Action name from YAML config (e.g., "准备抓握", "抓取草莓2.0", "张开")
    pub action_name: std::string::String,

}



impl Default for GripperAction_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::GripperAction_Request::default())
  }
}

impl rosidl_runtime_rs::Message for GripperAction_Request {
  type RmwMsg = super::srv::rmw::GripperAction_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        action_name: msg.action_name.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        action_name: msg.action_name.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      action_name: msg.action_name.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__GripperAction_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GripperAction_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for GripperAction_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::GripperAction_Response::default())
  }
}

impl rosidl_runtime_rs::Message for GripperAction_Response {
  type RmwMsg = super::srv::rmw::GripperAction_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__MoveCartesian_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveCartesian_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub target_pose: geometry_msgs::msg::Pose,

    /// If false, only position is constrained (orientation free)
    pub use_orientation: bool,

    /// Speed factor (0.0-1.0), 0 uses default
    pub speed: f32,

    /// Optional label for logging
    pub label: std::string::String,

    /// Z floor limit (m), 0 means disabled
    pub z_floor: f64,

    /// Skip trajectory validation (for pre-motion moves)
    pub skip_validation: bool,

}



impl Default for MoveCartesian_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::MoveCartesian_Request::default())
  }
}

impl rosidl_runtime_rs::Message for MoveCartesian_Request {
  type RmwMsg = super::srv::rmw::MoveCartesian_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        target_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Owned(msg.target_pose)).into_owned(),
        use_orientation: msg.use_orientation,
        speed: msg.speed,
        label: msg.label.as_str().into(),
        z_floor: msg.z_floor,
        skip_validation: msg.skip_validation,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        target_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Borrowed(&msg.target_pose)).into_owned(),
      use_orientation: msg.use_orientation,
      speed: msg.speed,
        label: msg.label.as_str().into(),
      z_floor: msg.z_floor,
      skip_validation: msg.skip_validation,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      target_pose: geometry_msgs::msg::Pose::from_rmw_message(msg.target_pose),
      use_orientation: msg.use_orientation,
      speed: msg.speed,
      label: msg.label.to_string(),
      z_floor: msg.z_floor,
      skip_validation: msg.skip_validation,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__MoveCartesian_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveCartesian_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for MoveCartesian_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::MoveCartesian_Response::default())
  }
}

impl rosidl_runtime_rs::Message for MoveCartesian_Response {
  type RmwMsg = super::srv::rmw::MoveCartesian_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__MoveJoints_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveJoints_Request {
    /// 7 joint angles in radians
    pub target_joints: Vec<f64>,

    /// Speed factor (0.0-1.0), 0 uses default
    pub speed: f32,

    /// Optional label for logging
    pub label: std::string::String,

}



impl Default for MoveJoints_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::MoveJoints_Request::default())
  }
}

impl rosidl_runtime_rs::Message for MoveJoints_Request {
  type RmwMsg = super::srv::rmw::MoveJoints_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        target_joints: msg.target_joints.into(),
        speed: msg.speed,
        label: msg.label.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        target_joints: msg.target_joints.as_slice().into(),
      speed: msg.speed,
        label: msg.label.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      target_joints: msg.target_joints
          .into_iter()
          .collect(),
      speed: msg.speed,
      label: msg.label.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__MoveJoints_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveJoints_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for MoveJoints_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::MoveJoints_Response::default())
  }
}

impl rosidl_runtime_rs::Message for MoveJoints_Response {
  type RmwMsg = super::srv::rmw::MoveJoints_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__MoveJointSequence_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveJointSequence_Request {
    /// Concatenated joint targets, 7 values per point, radians
    pub target_joints_flat: Vec<f64>,

    /// Speed factor (0.0-1.0), 0 uses default
    pub speed: f32,

    /// Default zone / blend radius in mm for queued motion
    pub zone_mm: i32,

    /// Optional label for logging
    pub label: std::string::String,

}



impl Default for MoveJointSequence_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::MoveJointSequence_Request::default())
  }
}

impl rosidl_runtime_rs::Message for MoveJointSequence_Request {
  type RmwMsg = super::srv::rmw::MoveJointSequence_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        target_joints_flat: msg.target_joints_flat.into(),
        speed: msg.speed,
        zone_mm: msg.zone_mm,
        label: msg.label.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        target_joints_flat: msg.target_joints_flat.as_slice().into(),
      speed: msg.speed,
      zone_mm: msg.zone_mm,
        label: msg.label.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      target_joints_flat: msg.target_joints_flat
          .into_iter()
          .collect(),
      speed: msg.speed,
      zone_mm: msg.zone_mm,
      label: msg.label.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__MoveJointSequence_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveJointSequence_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for MoveJointSequence_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::MoveJointSequence_Response::default())
  }
}

impl rosidl_runtime_rs::Message for MoveJointSequence_Response {
  type RmwMsg = super::srv::rmw::MoveJointSequence_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__EnableArm_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct EnableArm_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub enable: bool,

}



impl Default for EnableArm_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::EnableArm_Request::default())
  }
}

impl rosidl_runtime_rs::Message for EnableArm_Request {
  type RmwMsg = super::srv::rmw::EnableArm_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        enable: msg.enable,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      enable: msg.enable,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      enable: msg.enable,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__EnableArm_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct EnableArm_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for EnableArm_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::EnableArm_Response::default())
  }
}

impl rosidl_runtime_rs::Message for EnableArm_Response {
  type RmwMsg = super::srv::rmw::EnableArm_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__EmergencyStop_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct EmergencyStop_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub enable: bool,

}



impl Default for EmergencyStop_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::EmergencyStop_Request::default())
  }
}

impl rosidl_runtime_rs::Message for EmergencyStop_Request {
  type RmwMsg = super::srv::rmw::EmergencyStop_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        enable: msg.enable,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      enable: msg.enable,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      enable: msg.enable,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__EmergencyStop_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct EmergencyStop_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for EmergencyStop_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::EmergencyStop_Response::default())
  }
}

impl rosidl_runtime_rs::Message for EmergencyStop_Response {
  type RmwMsg = super::srv::rmw::EmergencyStop_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__StopMotion_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StopMotion_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub structure_needs_at_least_one_member: u8,

}



impl Default for StopMotion_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::StopMotion_Request::default())
  }
}

impl rosidl_runtime_rs::Message for StopMotion_Request {
  type RmwMsg = super::srv::rmw::StopMotion_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__StopMotion_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StopMotion_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for StopMotion_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::StopMotion_Response::default())
  }
}

impl rosidl_runtime_rs::Message for StopMotion_Response {
  type RmwMsg = super::srv::rmw::StopMotion_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__ClearErrors_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ClearErrors_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub structure_needs_at_least_one_member: u8,

}



impl Default for ClearErrors_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::ClearErrors_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ClearErrors_Request {
  type RmwMsg = super::srv::rmw::ClearErrors_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__ClearErrors_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ClearErrors_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for ClearErrors_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::ClearErrors_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ClearErrors_Response {
  type RmwMsg = super::srv::rmw::ClearErrors_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__SetCollisionDetection_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct SetCollisionDetection_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub enable: bool,

    /// seconds or vendor-specific; 0 uses node default
    pub fallback: f32,

    /// optional (vendor-defined), empty uses SDK defaults
    pub sensitivity: Vec<f32>,

    /// optional (e.g. "stop0"/"stop1"); empty uses SDK default
    pub behaviour: std::string::String,

}



impl Default for SetCollisionDetection_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::SetCollisionDetection_Request::default())
  }
}

impl rosidl_runtime_rs::Message for SetCollisionDetection_Request {
  type RmwMsg = super::srv::rmw::SetCollisionDetection_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        enable: msg.enable,
        fallback: msg.fallback,
        sensitivity: msg.sensitivity.into(),
        behaviour: msg.behaviour.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      enable: msg.enable,
      fallback: msg.fallback,
        sensitivity: msg.sensitivity.as_slice().into(),
        behaviour: msg.behaviour.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      enable: msg.enable,
      fallback: msg.fallback,
      sensitivity: msg.sensitivity
          .into_iter()
          .collect(),
      behaviour: msg.behaviour.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__SetCollisionDetection_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct SetCollisionDetection_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for SetCollisionDetection_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::SetCollisionDetection_Response::default())
  }
}

impl rosidl_runtime_rs::Message for SetCollisionDetection_Response {
  type RmwMsg = super::srv::rmw::SetCollisionDetection_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__StartCartesianJog_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StartCartesianJog_Request {
    /// "x"|"y"|"z"
    pub axis: std::string::String,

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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::StartCartesianJog_Request::default())
  }
}

impl rosidl_runtime_rs::Message for StartCartesianJog_Request {
  type RmwMsg = super::srv::rmw::StartCartesianJog_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        axis: msg.axis.as_str().into(),
        direction: msg.direction,
        step_mm: msg.step_mm,
        rate_hz: msg.rate_hz,
        speed: msg.speed,
        use_orientation: msg.use_orientation,
        z_floor: msg.z_floor,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        axis: msg.axis.as_str().into(),
      direction: msg.direction,
      step_mm: msg.step_mm,
      rate_hz: msg.rate_hz,
      speed: msg.speed,
      use_orientation: msg.use_orientation,
      z_floor: msg.z_floor,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      axis: msg.axis.to_string(),
      direction: msg.direction,
      step_mm: msg.step_mm,
      rate_hz: msg.rate_hz,
      speed: msg.speed,
      use_orientation: msg.use_orientation,
      z_floor: msg.z_floor,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__StartCartesianJog_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StartCartesianJog_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for StartCartesianJog_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::StartCartesianJog_Response::default())
  }
}

impl rosidl_runtime_rs::Message for StartCartesianJog_Response {
  type RmwMsg = super::srv::rmw::StartCartesianJog_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__StopCartesianJog_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StopCartesianJog_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub structure_needs_at_least_one_member: u8,

}



impl Default for StopCartesianJog_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::StopCartesianJog_Request::default())
  }
}

impl rosidl_runtime_rs::Message for StopCartesianJog_Request {
  type RmwMsg = super::srv::rmw::StopCartesianJog_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__StopCartesianJog_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StopCartesianJog_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for StopCartesianJog_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::StopCartesianJog_Response::default())
  }
}

impl rosidl_runtime_rs::Message for StopCartesianJog_Response {
  type RmwMsg = super::srv::rmw::StopCartesianJog_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__StartRtFollow_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StartRtFollow_Request {
    /// e.g. "1-3,8"
    pub seq: std::string::String,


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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::StartRtFollow_Request::default())
  }
}

impl rosidl_runtime_rs::Message for StartRtFollow_Request {
  type RmwMsg = super::srv::rmw::StartRtFollow_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        seq: msg.seq.as_str().into(),
        hz: msg.hz,
        segment_s: msg.segment_s,
        state_ms: msg.state_ms,
        speed: msg.speed,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        seq: msg.seq.as_str().into(),
      hz: msg.hz,
      segment_s: msg.segment_s,
      state_ms: msg.state_ms,
      speed: msg.speed,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      seq: msg.seq.to_string(),
      hz: msg.hz,
      segment_s: msg.segment_s,
      state_ms: msg.state_ms,
      speed: msg.speed,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__StartRtFollow_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StartRtFollow_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for StartRtFollow_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::StartRtFollow_Response::default())
  }
}

impl rosidl_runtime_rs::Message for StartRtFollow_Response {
  type RmwMsg = super::srv::rmw::StartRtFollow_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__StopRtFollow_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StopRtFollow_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub structure_needs_at_least_one_member: u8,

}



impl Default for StopRtFollow_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::StopRtFollow_Request::default())
  }
}

impl rosidl_runtime_rs::Message for StopRtFollow_Request {
  type RmwMsg = super::srv::rmw::StopRtFollow_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__StopRtFollow_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StopRtFollow_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for StopRtFollow_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::StopRtFollow_Response::default())
  }
}

impl rosidl_runtime_rs::Message for StopRtFollow_Response {
  type RmwMsg = super::srv::rmw::StopRtFollow_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__StartRtCartesianStream_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::StartRtCartesianStream_Request::default())
  }
}

impl rosidl_runtime_rs::Message for StartRtCartesianStream_Request {
  type RmwMsg = super::srv::rmw::StartRtCartesianStream_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        use_impedance: msg.use_impedance,
        position_only: msg.position_only,
        timeout_ms: msg.timeout_ms,
        stiffness: msg.stiffness,
        desired_force: msg.desired_force,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      use_impedance: msg.use_impedance,
      position_only: msg.position_only,
      timeout_ms: msg.timeout_ms,
        stiffness: msg.stiffness,
        desired_force: msg.desired_force,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      use_impedance: msg.use_impedance,
      position_only: msg.position_only,
      timeout_ms: msg.timeout_ms,
      stiffness: msg.stiffness,
      desired_force: msg.desired_force,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__StartRtCartesianStream_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StartRtCartesianStream_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for StartRtCartesianStream_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::StartRtCartesianStream_Response::default())
  }
}

impl rosidl_runtime_rs::Message for StartRtCartesianStream_Response {
  type RmwMsg = super::srv::rmw::StartRtCartesianStream_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__StopRtCartesianStream_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StopRtCartesianStream_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub structure_needs_at_least_one_member: u8,

}



impl Default for StopRtCartesianStream_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::StopRtCartesianStream_Request::default())
  }
}

impl rosidl_runtime_rs::Message for StopRtCartesianStream_Request {
  type RmwMsg = super::srv::rmw::StopRtCartesianStream_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__StopRtCartesianStream_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct StopRtCartesianStream_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for StopRtCartesianStream_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::StopRtCartesianStream_Response::default())
  }
}

impl rosidl_runtime_rs::Message for StopRtCartesianStream_Response {
  type RmwMsg = super::srv::rmw::StopRtCartesianStream_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveRtCartesianSegment_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub target_pose: geometry_msgs::msg::Pose,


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
    pub stiffness: Vec<f64>,

}



impl Default for MoveRtCartesianSegment_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::MoveRtCartesianSegment_Request::default())
  }
}

impl rosidl_runtime_rs::Message for MoveRtCartesianSegment_Request {
  type RmwMsg = super::srv::rmw::MoveRtCartesianSegment_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        target_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Owned(msg.target_pose)).into_owned(),
        duration_s: msg.duration_s,
        speed_scale: msg.speed_scale,
        max_linear_velocity: msg.max_linear_velocity,
        max_angular_velocity: msg.max_angular_velocity,
        use_impedance: msg.use_impedance,
        stiffness: msg.stiffness.into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        target_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Borrowed(&msg.target_pose)).into_owned(),
      duration_s: msg.duration_s,
      speed_scale: msg.speed_scale,
      max_linear_velocity: msg.max_linear_velocity,
      max_angular_velocity: msg.max_angular_velocity,
      use_impedance: msg.use_impedance,
        stiffness: msg.stiffness.as_slice().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      target_pose: geometry_msgs::msg::Pose::from_rmw_message(msg.target_pose),
      duration_s: msg.duration_s,
      speed_scale: msg.speed_scale,
      max_linear_velocity: msg.max_linear_velocity,
      max_angular_velocity: msg.max_angular_velocity,
      use_impedance: msg.use_impedance,
      stiffness: msg.stiffness
          .into_iter()
          .collect(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveRtCartesianSegment_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub executed_steps: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub elapsed_s: f64,

}



impl Default for MoveRtCartesianSegment_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::MoveRtCartesianSegment_Response::default())
  }
}

impl rosidl_runtime_rs::Message for MoveRtCartesianSegment_Response {
  type RmwMsg = super::srv::rmw::MoveRtCartesianSegment_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
        executed_steps: msg.executed_steps,
        elapsed_s: msg.elapsed_s,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      executed_steps: msg.executed_steps,
      elapsed_s: msg.elapsed_s,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
      executed_steps: msg.executed_steps,
      elapsed_s: msg.elapsed_s,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__MoveRtCartesianPath_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveRtCartesianPath_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub waypoints: Vec<geometry_msgs::msg::Pose>,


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
    pub stiffness: Vec<f64>,

}



impl Default for MoveRtCartesianPath_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::MoveRtCartesianPath_Request::default())
  }
}

impl rosidl_runtime_rs::Message for MoveRtCartesianPath_Request {
  type RmwMsg = super::srv::rmw::MoveRtCartesianPath_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        waypoints: msg.waypoints
          .into_iter()
          .map(|elem| geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Owned(elem)).into_owned())
          .collect(),
        duration_s: msg.duration_s,
        speed_scale: msg.speed_scale,
        max_linear_velocity: msg.max_linear_velocity,
        max_acceleration: msg.max_acceleration,
        max_angular_velocity: msg.max_angular_velocity,
        use_impedance: msg.use_impedance,
        stiffness: msg.stiffness.into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        waypoints: msg.waypoints
          .iter()
          .map(|elem| geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Borrowed(elem)).into_owned())
          .collect(),
      duration_s: msg.duration_s,
      speed_scale: msg.speed_scale,
      max_linear_velocity: msg.max_linear_velocity,
      max_acceleration: msg.max_acceleration,
      max_angular_velocity: msg.max_angular_velocity,
      use_impedance: msg.use_impedance,
        stiffness: msg.stiffness.as_slice().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      waypoints: msg.waypoints
          .into_iter()
          .map(geometry_msgs::msg::Pose::from_rmw_message)
          .collect(),
      duration_s: msg.duration_s,
      speed_scale: msg.speed_scale,
      max_linear_velocity: msg.max_linear_velocity,
      max_acceleration: msg.max_acceleration,
      max_angular_velocity: msg.max_angular_velocity,
      use_impedance: msg.use_impedance,
      stiffness: msg.stiffness
          .into_iter()
          .collect(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__MoveRtCartesianPath_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveRtCartesianPath_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub executed_steps: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub elapsed_s: f64,

}



impl Default for MoveRtCartesianPath_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::MoveRtCartesianPath_Response::default())
  }
}

impl rosidl_runtime_rs::Message for MoveRtCartesianPath_Response {
  type RmwMsg = super::srv::rmw::MoveRtCartesianPath_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
        executed_steps: msg.executed_steps,
        elapsed_s: msg.elapsed_s,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      executed_steps: msg.executed_steps,
      elapsed_s: msg.elapsed_s,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
      executed_steps: msg.executed_steps,
      elapsed_s: msg.elapsed_s,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__OptimizeJointComfort_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct OptimizeJointComfort_Request {
    /// len=7
    pub margins_deg: Vec<f32>,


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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::OptimizeJointComfort_Request::default())
  }
}

impl rosidl_runtime_rs::Message for OptimizeJointComfort_Request {
  type RmwMsg = super::srv::rmw::OptimizeJointComfort_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        margins_deg: msg.margins_deg.into(),
        max_iterations: msg.max_iterations,
        learning_rate: msg.learning_rate,
        weight_limit: msg.weight_limit,
        weight_mid: msg.weight_mid,
        weight_smooth: msg.weight_smooth,
        pose_tolerance_m: msg.pose_tolerance_m,
        pose_tolerance_rad: msg.pose_tolerance_rad,
        speed: msg.speed,
        zone_mm: msg.zone_mm,
        move_: msg.move_,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        margins_deg: msg.margins_deg.as_slice().into(),
      max_iterations: msg.max_iterations,
      learning_rate: msg.learning_rate,
      weight_limit: msg.weight_limit,
      weight_mid: msg.weight_mid,
      weight_smooth: msg.weight_smooth,
      pose_tolerance_m: msg.pose_tolerance_m,
      pose_tolerance_rad: msg.pose_tolerance_rad,
      speed: msg.speed,
      zone_mm: msg.zone_mm,
      move_: msg.move_,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      margins_deg: msg.margins_deg
          .into_iter()
          .collect(),
      max_iterations: msg.max_iterations,
      learning_rate: msg.learning_rate,
      weight_limit: msg.weight_limit,
      weight_mid: msg.weight_mid,
      weight_smooth: msg.weight_smooth,
      pose_tolerance_m: msg.pose_tolerance_m,
      pose_tolerance_rad: msg.pose_tolerance_rad,
      speed: msg.speed,
      zone_mm: msg.zone_mm,
      move_: msg.move_,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__OptimizeJointComfort_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct OptimizeJointComfort_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,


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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::OptimizeJointComfort_Response::default())
  }
}

impl rosidl_runtime_rs::Message for OptimizeJointComfort_Response {
  type RmwMsg = super::srv::rmw::OptimizeJointComfort_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
        min_distance_before_deg: msg.min_distance_before_deg,
        min_distance_after_deg: msg.min_distance_after_deg,
        all_satisfied: msg.all_satisfied,
        iterations: msg.iterations,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      min_distance_before_deg: msg.min_distance_before_deg,
      min_distance_after_deg: msg.min_distance_after_deg,
      all_satisfied: msg.all_satisfied,
      iterations: msg.iterations,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
      min_distance_before_deg: msg.min_distance_before_deg,
      min_distance_after_deg: msg.min_distance_after_deg,
      all_satisfied: msg.all_satisfied,
      iterations: msg.iterations,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__ValidateTrajectory_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ValidateTrajectory_Request {
    /// Request
    pub header: std_msgs::msg::Header,

    /// 待验证轨迹
    pub trajectory: super::msg::TrajectoryCommand,

}



impl Default for ValidateTrajectory_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::ValidateTrajectory_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ValidateTrajectory_Request {
  type RmwMsg = super::srv::rmw::ValidateTrajectory_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        trajectory: super::msg::TrajectoryCommand::into_rmw_message(std::borrow::Cow::Owned(msg.trajectory)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
        trajectory: super::msg::TrajectoryCommand::into_rmw_message(std::borrow::Cow::Borrowed(&msg.trajectory)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      trajectory: super::msg::TrajectoryCommand::from_rmw_message(msg.trajectory),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__ValidateTrajectory_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ValidateTrajectory_Response {
    /// Response
    /// 轨迹是否有效
    pub valid: bool,

    /// 验证消息
    pub message: std::string::String,

    /// 违规项列表 (e.g., "joint_limit", "velocity_limit")
    pub violations: Vec<std::string::String>,

    /// 验证耗时
    pub validation_time_ms: f32,

}



impl Default for ValidateTrajectory_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::ValidateTrajectory_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ValidateTrajectory_Response {
  type RmwMsg = super::srv::rmw::ValidateTrajectory_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        valid: msg.valid,
        message: msg.message.as_str().into(),
        violations: msg.violations
          .into_iter()
          .map(|elem| elem.as_str().into())
          .collect(),
        validation_time_ms: msg.validation_time_ms,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      valid: msg.valid,
        message: msg.message.as_str().into(),
        violations: msg.violations
          .iter()
          .map(|elem| elem.as_str().into())
          .collect(),
      validation_time_ms: msg.validation_time_ms,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      valid: msg.valid,
      message: msg.message.to_string(),
      violations: msg.violations
          .into_iter()
          .map(|elem| elem.to_string())
          .collect(),
      validation_time_ms: msg.validation_time_ms,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__HandExecuteAction_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandExecuteAction_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub action_name: std::string::String,

}



impl Default for HandExecuteAction_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::HandExecuteAction_Request::default())
  }
}

impl rosidl_runtime_rs::Message for HandExecuteAction_Request {
  type RmwMsg = super::srv::rmw::HandExecuteAction_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        action_name: msg.action_name.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        action_name: msg.action_name.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      action_name: msg.action_name.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__HandExecuteAction_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandExecuteAction_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for HandExecuteAction_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::HandExecuteAction_Response::default())
  }
}

impl rosidl_runtime_rs::Message for HandExecuteAction_Response {
  type RmwMsg = super::srv::rmw::HandExecuteAction_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__HandGetSnapshot_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandGetSnapshot_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub structure_needs_at_least_one_member: u8,

}



impl Default for HandGetSnapshot_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::HandGetSnapshot_Request::default())
  }
}

impl rosidl_runtime_rs::Message for HandGetSnapshot_Request {
  type RmwMsg = super::srv::rmw::HandGetSnapshot_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__HandGetSnapshot_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandGetSnapshot_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub timestamp: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub model: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub side: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub angle_pct: Vec<f64>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub angle_u8: Vec<u8>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub speed_pct: Vec<f64>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub speed_u8: Vec<u8>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub torque_pct: Vec<f64>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub torque_u8: Vec<u8>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub force_rows: u32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub force_cols: u32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub force_thumb_u8: Vec<u8>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub force_index_u8: Vec<u8>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub force_middle_u8: Vec<u8>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub force_ring_u8: Vec<u8>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub force_pinky_u8: Vec<u8>,

}



impl Default for HandGetSnapshot_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::HandGetSnapshot_Response::default())
  }
}

impl rosidl_runtime_rs::Message for HandGetSnapshot_Response {
  type RmwMsg = super::srv::rmw::HandGetSnapshot_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
        timestamp: msg.timestamp,
        model: msg.model.as_str().into(),
        side: msg.side.as_str().into(),
        angle_pct: msg.angle_pct.into(),
        angle_u8: msg.angle_u8.into(),
        speed_pct: msg.speed_pct.into(),
        speed_u8: msg.speed_u8.into(),
        torque_pct: msg.torque_pct.into(),
        torque_u8: msg.torque_u8.into(),
        force_rows: msg.force_rows,
        force_cols: msg.force_cols,
        force_thumb_u8: msg.force_thumb_u8.into(),
        force_index_u8: msg.force_index_u8.into(),
        force_middle_u8: msg.force_middle_u8.into(),
        force_ring_u8: msg.force_ring_u8.into(),
        force_pinky_u8: msg.force_pinky_u8.into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      timestamp: msg.timestamp,
        model: msg.model.as_str().into(),
        side: msg.side.as_str().into(),
        angle_pct: msg.angle_pct.as_slice().into(),
        angle_u8: msg.angle_u8.as_slice().into(),
        speed_pct: msg.speed_pct.as_slice().into(),
        speed_u8: msg.speed_u8.as_slice().into(),
        torque_pct: msg.torque_pct.as_slice().into(),
        torque_u8: msg.torque_u8.as_slice().into(),
      force_rows: msg.force_rows,
      force_cols: msg.force_cols,
        force_thumb_u8: msg.force_thumb_u8.as_slice().into(),
        force_index_u8: msg.force_index_u8.as_slice().into(),
        force_middle_u8: msg.force_middle_u8.as_slice().into(),
        force_ring_u8: msg.force_ring_u8.as_slice().into(),
        force_pinky_u8: msg.force_pinky_u8.as_slice().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
      timestamp: msg.timestamp,
      model: msg.model.to_string(),
      side: msg.side.to_string(),
      angle_pct: msg.angle_pct
          .into_iter()
          .collect(),
      angle_u8: msg.angle_u8
          .into_iter()
          .collect(),
      speed_pct: msg.speed_pct
          .into_iter()
          .collect(),
      speed_u8: msg.speed_u8
          .into_iter()
          .collect(),
      torque_pct: msg.torque_pct
          .into_iter()
          .collect(),
      torque_u8: msg.torque_u8
          .into_iter()
          .collect(),
      force_rows: msg.force_rows,
      force_cols: msg.force_cols,
      force_thumb_u8: msg.force_thumb_u8
          .into_iter()
          .collect(),
      force_index_u8: msg.force_index_u8
          .into_iter()
          .collect(),
      force_middle_u8: msg.force_middle_u8
          .into_iter()
          .collect(),
      force_ring_u8: msg.force_ring_u8
          .into_iter()
          .collect(),
      force_pinky_u8: msg.force_pinky_u8
          .into_iter()
          .collect(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__HandListActions_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandListActions_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub structure_needs_at_least_one_member: u8,

}



impl Default for HandListActions_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::HandListActions_Request::default())
  }
}

impl rosidl_runtime_rs::Message for HandListActions_Request {
  type RmwMsg = super::srv::rmw::HandListActions_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      structure_needs_at_least_one_member: msg.structure_needs_at_least_one_member,
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__HandListActions_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandListActions_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub actions: Vec<std::string::String>,

}



impl Default for HandListActions_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::HandListActions_Response::default())
  }
}

impl rosidl_runtime_rs::Message for HandListActions_Response {
  type RmwMsg = super::srv::rmw::HandListActions_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
        actions: msg.actions
          .into_iter()
          .map(|elem| elem.as_str().into())
          .collect(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
        actions: msg.actions
          .iter()
          .map(|elem| elem.as_str().into())
          .collect(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
      actions: msg.actions
          .into_iter()
          .map(|elem| elem.to_string())
          .collect(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__HandSetEffort_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandSetEffort_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub values: Vec<f64>,

}



impl Default for HandSetEffort_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::HandSetEffort_Request::default())
  }
}

impl rosidl_runtime_rs::Message for HandSetEffort_Request {
  type RmwMsg = super::srv::rmw::HandSetEffort_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        values: msg.values.into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        values: msg.values.as_slice().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      values: msg.values
          .into_iter()
          .collect(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__HandSetEffort_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandSetEffort_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for HandSetEffort_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::HandSetEffort_Response::default())
  }
}

impl rosidl_runtime_rs::Message for HandSetEffort_Response {
  type RmwMsg = super::srv::rmw::HandSetEffort_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__HandSetPosition_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandSetPosition_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub values: Vec<f64>,

}



impl Default for HandSetPosition_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::HandSetPosition_Request::default())
  }
}

impl rosidl_runtime_rs::Message for HandSetPosition_Request {
  type RmwMsg = super::srv::rmw::HandSetPosition_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        values: msg.values.into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        values: msg.values.as_slice().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      values: msg.values
          .into_iter()
          .collect(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__HandSetPosition_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandSetPosition_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for HandSetPosition_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::HandSetPosition_Response::default())
  }
}

impl rosidl_runtime_rs::Message for HandSetPosition_Response {
  type RmwMsg = super::srv::rmw::HandSetPosition_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__HandSetVelocity_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandSetVelocity_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub values: Vec<f64>,

}



impl Default for HandSetVelocity_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::HandSetVelocity_Request::default())
  }
}

impl rosidl_runtime_rs::Message for HandSetVelocity_Request {
  type RmwMsg = super::srv::rmw::HandSetVelocity_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        values: msg.values.into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        values: msg.values.as_slice().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      values: msg.values
          .into_iter()
          .collect(),
    }
  }
}


// Corresponds to dexbot_interfaces_low__srv__HandSetVelocity_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct HandSetVelocity_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for HandSetVelocity_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::HandSetVelocity_Response::default())
  }
}

impl rosidl_runtime_rs::Message for HandSetVelocity_Response {
  type RmwMsg = super::srv::rmw::HandSetVelocity_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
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


