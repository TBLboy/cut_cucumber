#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};



// Corresponds to dexbot_interfaces_low__msg__TrajectoryCommand
/// TrajectoryCommand - 轨迹指令 (控制平面 → 数据平面)

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct TrajectoryCommand {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,

    /// 轨迹点序列
    /// 时间戳序列 (s)
    pub timestamps: Vec<f64>,

    /// 关节位置序列 (rad) [t0_j0, t0_j1, ..., t1_j0, ...]
    pub positions: Vec<f64>,

    /// 关节速度序列 (rad/s)
    pub velocities: Vec<f64>,

    /// 关节加速度序列 (rad/s²)
    pub accelerations: Vec<f64>,

    /// 执行参数
    /// 速度缩放 (0.0-1.0)
    pub speed_scaling: f32,

    /// 是否启用力控
    pub force_control_enabled: bool,

    /// 力控阈值 (N)
    pub force_threshold: f32,

    /// 元数据
    /// 轨迹ID
    pub trajectory_id: std::string::String,

    /// 关节数量
    pub num_joints: u32,

    /// 轨迹点数量
    pub num_points: u32,

}



impl Default for TrajectoryCommand {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::TrajectoryCommand::default())
  }
}

impl rosidl_runtime_rs::Message for TrajectoryCommand {
  type RmwMsg = super::msg::rmw::TrajectoryCommand;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        timestamps: msg.timestamps.into(),
        positions: msg.positions.into(),
        velocities: msg.velocities.into(),
        accelerations: msg.accelerations.into(),
        speed_scaling: msg.speed_scaling,
        force_control_enabled: msg.force_control_enabled,
        force_threshold: msg.force_threshold,
        trajectory_id: msg.trajectory_id.as_str().into(),
        num_joints: msg.num_joints,
        num_points: msg.num_points,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
        timestamps: msg.timestamps.as_slice().into(),
        positions: msg.positions.as_slice().into(),
        velocities: msg.velocities.as_slice().into(),
        accelerations: msg.accelerations.as_slice().into(),
      speed_scaling: msg.speed_scaling,
      force_control_enabled: msg.force_control_enabled,
      force_threshold: msg.force_threshold,
        trajectory_id: msg.trajectory_id.as_str().into(),
      num_joints: msg.num_joints,
      num_points: msg.num_points,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      timestamps: msg.timestamps
          .into_iter()
          .collect(),
      positions: msg.positions
          .into_iter()
          .collect(),
      velocities: msg.velocities
          .into_iter()
          .collect(),
      accelerations: msg.accelerations
          .into_iter()
          .collect(),
      speed_scaling: msg.speed_scaling,
      force_control_enabled: msg.force_control_enabled,
      force_threshold: msg.force_threshold,
      trajectory_id: msg.trajectory_id.to_string(),
      num_joints: msg.num_joints,
      num_points: msg.num_points,
    }
  }
}


// Corresponds to dexbot_interfaces_low__msg__RtCartesianStreamStatus

// This struct is not documented.
#[allow(missing_docs)]

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct RtCartesianStreamStatus {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,


    // This member is not documented.
    #[allow(missing_docs)]
    pub active: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub state: std::string::String,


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
    pub target_pose: geometry_msgs::msg::Pose,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for RtCartesianStreamStatus {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::RtCartesianStreamStatus::default())
  }
}

impl rosidl_runtime_rs::Message for RtCartesianStreamStatus {
  type RmwMsg = super::msg::rmw::RtCartesianStreamStatus;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        active: msg.active,
        state: msg.state.as_str().into(),
        use_impedance: msg.use_impedance,
        position_only: msg.position_only,
        timed_out: msg.timed_out,
        timeout_ms: msg.timeout_ms,
        last_target_age_ms: msg.last_target_age_ms,
        target_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Owned(msg.target_pose)).into_owned(),
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
      active: msg.active,
        state: msg.state.as_str().into(),
      use_impedance: msg.use_impedance,
      position_only: msg.position_only,
      timed_out: msg.timed_out,
      timeout_ms: msg.timeout_ms,
      last_target_age_ms: msg.last_target_age_ms,
        target_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Borrowed(&msg.target_pose)).into_owned(),
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      active: msg.active,
      state: msg.state.to_string(),
      use_impedance: msg.use_impedance,
      position_only: msg.position_only,
      timed_out: msg.timed_out,
      timeout_ms: msg.timeout_ms,
      last_target_age_ms: msg.last_target_age_ms,
      target_pose: geometry_msgs::msg::Pose::from_rmw_message(msg.target_pose),
      message: msg.message.to_string(),
    }
  }
}


