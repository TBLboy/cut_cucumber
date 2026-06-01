#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};




// Corresponds to cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ResumeTofuCutRound_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub round_index: i32,

}



impl Default for ResumeTofuCutRound_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::ResumeTofuCutRound_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ResumeTofuCutRound_Request {
  type RmwMsg = super::srv::rmw::ResumeTofuCutRound_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        round_index: msg.round_index,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      round_index: msg.round_index,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      round_index: msg.round_index,
    }
  }
}


// Corresponds to cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ResumeTofuCutRound_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for ResumeTofuCutRound_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::ResumeTofuCutRound_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ResumeTofuCutRound_Response {
  type RmwMsg = super::srv::rmw::ResumeTofuCutRound_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        accepted: msg.accepted,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      accepted: msg.accepted,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      accepted: msg.accepted,
      message: msg.message.to_string(),
    }
  }
}






#[link(name = "cuttofo_skill_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__srv__ResumeTofuCutRound() -> *const std::ffi::c_void;
}

// Corresponds to cuttofo_skill_interfaces__srv__ResumeTofuCutRound
#[allow(missing_docs, non_camel_case_types)]
pub struct ResumeTofuCutRound;

impl rosidl_runtime_rs::Service for ResumeTofuCutRound {
    type Request = ResumeTofuCutRound_Request;
    type Response = ResumeTofuCutRound_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__cuttofo_skill_interfaces__srv__ResumeTofuCutRound() }
    }
}


