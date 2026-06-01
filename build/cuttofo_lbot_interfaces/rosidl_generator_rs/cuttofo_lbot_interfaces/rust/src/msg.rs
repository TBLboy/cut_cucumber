#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};



// Corresponds to cuttofo_lbot_interfaces__msg__TofuState

// This struct is not documented.
#[allow(missing_docs)]

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct TofuState {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,


    // This member is not documented.
    #[allow(missing_docs)]
    pub pose: geometry_msgs::msg::Pose,


    // This member is not documented.
    #[allow(missing_docs)]
    pub extents: [f32; 3],


    // This member is not documented.
    #[allow(missing_docs)]
    pub confidence: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub top_corners: Vec<geometry_msgs::msg::Point>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub edge_dir: geometry_msgs::msg::Vector3,


    // This member is not documented.
    #[allow(missing_docs)]
    pub tcp_target: geometry_msgs::msg::Point,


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
    pub source_status: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub lost_reason: std::string::String,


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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::TofuState::default())
  }
}

impl rosidl_runtime_rs::Message for TofuState {
  type RmwMsg = super::msg::rmw::TofuState;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Owned(msg.pose)).into_owned(),
        extents: msg.extents,
        confidence: msg.confidence,
        top_corners: msg.top_corners
          .into_iter()
          .map(|elem| geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Owned(elem)).into_owned())
          .collect(),
        edge_dir: geometry_msgs::msg::Vector3::into_rmw_message(std::borrow::Cow::Owned(msg.edge_dir)).into_owned(),
        tcp_target: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Owned(msg.tcp_target)).into_owned(),
        top_y: msg.top_y,
        health_state: msg.health_state,
        last_update_age: msg.last_update_age,
        stable_frames: msg.stable_frames,
        source_status: msg.source_status.as_str().into(),
        lost_reason: msg.lost_reason.as_str().into(),
        is_valid: msg.is_valid,
        object_id: msg.object_id,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
        pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Borrowed(&msg.pose)).into_owned(),
        extents: msg.extents,
      confidence: msg.confidence,
        top_corners: msg.top_corners
          .iter()
          .map(|elem| geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Borrowed(elem)).into_owned())
          .collect(),
        edge_dir: geometry_msgs::msg::Vector3::into_rmw_message(std::borrow::Cow::Borrowed(&msg.edge_dir)).into_owned(),
        tcp_target: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Borrowed(&msg.tcp_target)).into_owned(),
      top_y: msg.top_y,
      health_state: msg.health_state,
      last_update_age: msg.last_update_age,
      stable_frames: msg.stable_frames,
        source_status: msg.source_status.as_str().into(),
        lost_reason: msg.lost_reason.as_str().into(),
      is_valid: msg.is_valid,
      object_id: msg.object_id,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      pose: geometry_msgs::msg::Pose::from_rmw_message(msg.pose),
      extents: msg.extents,
      confidence: msg.confidence,
      top_corners: msg.top_corners
          .into_iter()
          .map(geometry_msgs::msg::Point::from_rmw_message)
          .collect(),
      edge_dir: geometry_msgs::msg::Vector3::from_rmw_message(msg.edge_dir),
      tcp_target: geometry_msgs::msg::Point::from_rmw_message(msg.tcp_target),
      top_y: msg.top_y,
      health_state: msg.health_state,
      last_update_age: msg.last_update_age,
      stable_frames: msg.stable_frames,
      source_status: msg.source_status.to_string(),
      lost_reason: msg.lost_reason.to_string(),
      is_valid: msg.is_valid,
      object_id: msg.object_id,
    }
  }
}


