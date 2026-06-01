// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from cuttofo_lbot_interfaces:action/MoveToPreparePose.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__MOVE_TO_PREPARE_POSE__BUILDER_HPP_
#define CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__MOVE_TO_PREPARE_POSE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace cuttofo_lbot_interfaces
{

namespace action
{

namespace builder
{

class Init_MoveToPreparePose_Goal_staged_zone_mm
{
public:
  explicit Init_MoveToPreparePose_Goal_staged_zone_mm(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg)
  : msg_(msg)
  {}
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal staged_zone_mm(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal::_staged_zone_mm_type arg)
  {
    msg_.staged_zone_mm = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal msg_;
};

class Init_MoveToPreparePose_Goal_staged_orientation_slerp
{
public:
  explicit Init_MoveToPreparePose_Goal_staged_orientation_slerp(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Goal_staged_zone_mm staged_orientation_slerp(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal::_staged_orientation_slerp_type arg)
  {
    msg_.staged_orientation_slerp = std::move(arg);
    return Init_MoveToPreparePose_Goal_staged_zone_mm(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal msg_;
};

class Init_MoveToPreparePose_Goal_staged_via_progress
{
public:
  explicit Init_MoveToPreparePose_Goal_staged_via_progress(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Goal_staged_orientation_slerp staged_via_progress(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal::_staged_via_progress_type arg)
  {
    msg_.staged_via_progress = std::move(arg);
    return Init_MoveToPreparePose_Goal_staged_orientation_slerp(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal msg_;
};

class Init_MoveToPreparePose_Goal_staged_motion_enable
{
public:
  explicit Init_MoveToPreparePose_Goal_staged_motion_enable(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Goal_staged_via_progress staged_motion_enable(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal::_staged_motion_enable_type arg)
  {
    msg_.staged_motion_enable = std::move(arg);
    return Init_MoveToPreparePose_Goal_staged_via_progress(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal msg_;
};

class Init_MoveToPreparePose_Goal_arrival_timeout_s
{
public:
  explicit Init_MoveToPreparePose_Goal_arrival_timeout_s(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Goal_staged_motion_enable arrival_timeout_s(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal::_arrival_timeout_s_type arg)
  {
    msg_.arrival_timeout_s = std::move(arg);
    return Init_MoveToPreparePose_Goal_staged_motion_enable(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal msg_;
};

class Init_MoveToPreparePose_Goal_arrival_tolerance_deg
{
public:
  explicit Init_MoveToPreparePose_Goal_arrival_tolerance_deg(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Goal_arrival_timeout_s arrival_tolerance_deg(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal::_arrival_tolerance_deg_type arg)
  {
    msg_.arrival_tolerance_deg = std::move(arg);
    return Init_MoveToPreparePose_Goal_arrival_timeout_s(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal msg_;
};

class Init_MoveToPreparePose_Goal_joint_speed
{
public:
  explicit Init_MoveToPreparePose_Goal_joint_speed(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Goal_arrival_tolerance_deg joint_speed(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal::_joint_speed_type arg)
  {
    msg_.joint_speed = std::move(arg);
    return Init_MoveToPreparePose_Goal_arrival_tolerance_deg(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal msg_;
};

class Init_MoveToPreparePose_Goal_safety_margin_deg
{
public:
  explicit Init_MoveToPreparePose_Goal_safety_margin_deg(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Goal_joint_speed safety_margin_deg(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal::_safety_margin_deg_type arg)
  {
    msg_.safety_margin_deg = std::move(arg);
    return Init_MoveToPreparePose_Goal_joint_speed(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal msg_;
};

class Init_MoveToPreparePose_Goal_cut_depth
{
public:
  explicit Init_MoveToPreparePose_Goal_cut_depth(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Goal_safety_margin_deg cut_depth(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal::_cut_depth_type arg)
  {
    msg_.cut_depth = std::move(arg);
    return Init_MoveToPreparePose_Goal_safety_margin_deg(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal msg_;
};

class Init_MoveToPreparePose_Goal_preview_steps
{
public:
  explicit Init_MoveToPreparePose_Goal_preview_steps(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Goal_cut_depth preview_steps(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal::_preview_steps_type arg)
  {
    msg_.preview_steps = std::move(arg);
    return Init_MoveToPreparePose_Goal_cut_depth(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal msg_;
};

class Init_MoveToPreparePose_Goal_candidate_count
{
public:
  explicit Init_MoveToPreparePose_Goal_candidate_count(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Goal_preview_steps candidate_count(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal::_candidate_count_type arg)
  {
    msg_.candidate_count = std::move(arg);
    return Init_MoveToPreparePose_Goal_preview_steps(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal msg_;
};

class Init_MoveToPreparePose_Goal_timeout_s
{
public:
  explicit Init_MoveToPreparePose_Goal_timeout_s(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Goal_candidate_count timeout_s(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal::_timeout_s_type arg)
  {
    msg_.timeout_s = std::move(arg);
    return Init_MoveToPreparePose_Goal_candidate_count(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal msg_;
};

class Init_MoveToPreparePose_Goal_edge_align
{
public:
  explicit Init_MoveToPreparePose_Goal_edge_align(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Goal_timeout_s edge_align(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal::_edge_align_type arg)
  {
    msg_.edge_align = std::move(arg);
    return Init_MoveToPreparePose_Goal_timeout_s(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal msg_;
};

class Init_MoveToPreparePose_Goal_vertical_offset
{
public:
  explicit Init_MoveToPreparePose_Goal_vertical_offset(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Goal_edge_align vertical_offset(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal::_vertical_offset_type arg)
  {
    msg_.vertical_offset = std::move(arg);
    return Init_MoveToPreparePose_Goal_edge_align(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal msg_;
};

class Init_MoveToPreparePose_Goal_offset_a
{
public:
  explicit Init_MoveToPreparePose_Goal_offset_a(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Goal_vertical_offset offset_a(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal::_offset_a_type arg)
  {
    msg_.offset_a = std::move(arg);
    return Init_MoveToPreparePose_Goal_vertical_offset(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal msg_;
};

class Init_MoveToPreparePose_Goal_manual_target_pose
{
public:
  explicit Init_MoveToPreparePose_Goal_manual_target_pose(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Goal_offset_a manual_target_pose(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal::_manual_target_pose_type arg)
  {
    msg_.manual_target_pose = std::move(arg);
    return Init_MoveToPreparePose_Goal_offset_a(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal msg_;
};

class Init_MoveToPreparePose_Goal_use_vision
{
public:
  explicit Init_MoveToPreparePose_Goal_use_vision(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Goal_manual_target_pose use_vision(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal::_use_vision_type arg)
  {
    msg_.use_vision = std::move(arg);
    return Init_MoveToPreparePose_Goal_manual_target_pose(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal msg_;
};

class Init_MoveToPreparePose_Goal_plane_angle_deg
{
public:
  Init_MoveToPreparePose_Goal_plane_angle_deg()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveToPreparePose_Goal_use_vision plane_angle_deg(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal::_plane_angle_deg_type arg)
  {
    msg_.plane_angle_deg = std::move(arg);
    return Init_MoveToPreparePose_Goal_use_vision(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal>()
{
  return cuttofo_lbot_interfaces::action::builder::Init_MoveToPreparePose_Goal_plane_angle_deg();
}

}  // namespace cuttofo_lbot_interfaces


namespace cuttofo_lbot_interfaces
{

namespace action
{

namespace builder
{

class Init_MoveToPreparePose_Result_message
{
public:
  explicit Init_MoveToPreparePose_Result_message(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Result & msg)
  : msg_(msg)
  {}
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Result message(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Result::_message_type arg)
  {
    msg_.message = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Result msg_;
};

class Init_MoveToPreparePose_Result_position_error_mm
{
public:
  explicit Init_MoveToPreparePose_Result_position_error_mm(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Result & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Result_message position_error_mm(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Result::_position_error_mm_type arg)
  {
    msg_.position_error_mm = std::move(arg);
    return Init_MoveToPreparePose_Result_message(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Result msg_;
};

class Init_MoveToPreparePose_Result_reached_joints
{
public:
  explicit Init_MoveToPreparePose_Result_reached_joints(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Result & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Result_position_error_mm reached_joints(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Result::_reached_joints_type arg)
  {
    msg_.reached_joints = std::move(arg);
    return Init_MoveToPreparePose_Result_position_error_mm(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Result msg_;
};

class Init_MoveToPreparePose_Result_reached_tcp_pose
{
public:
  explicit Init_MoveToPreparePose_Result_reached_tcp_pose(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Result & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Result_reached_joints reached_tcp_pose(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Result::_reached_tcp_pose_type arg)
  {
    msg_.reached_tcp_pose = std::move(arg);
    return Init_MoveToPreparePose_Result_reached_joints(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Result msg_;
};

class Init_MoveToPreparePose_Result_success
{
public:
  Init_MoveToPreparePose_Result_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveToPreparePose_Result_reached_tcp_pose success(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Result::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_MoveToPreparePose_Result_reached_tcp_pose(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Result msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_lbot_interfaces::action::MoveToPreparePose_Result>()
{
  return cuttofo_lbot_interfaces::action::builder::Init_MoveToPreparePose_Result_success();
}

}  // namespace cuttofo_lbot_interfaces


namespace cuttofo_lbot_interfaces
{

namespace action
{

namespace builder
{

class Init_MoveToPreparePose_Feedback_current_joints
{
public:
  explicit Init_MoveToPreparePose_Feedback_current_joints(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback & msg)
  : msg_(msg)
  {}
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback current_joints(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback::_current_joints_type arg)
  {
    msg_.current_joints = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback msg_;
};

class Init_MoveToPreparePose_Feedback_position_error_mm
{
public:
  explicit Init_MoveToPreparePose_Feedback_position_error_mm(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Feedback_current_joints position_error_mm(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback::_position_error_mm_type arg)
  {
    msg_.position_error_mm = std::move(arg);
    return Init_MoveToPreparePose_Feedback_current_joints(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback msg_;
};

class Init_MoveToPreparePose_Feedback_progress
{
public:
  explicit Init_MoveToPreparePose_Feedback_progress(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback & msg)
  : msg_(msg)
  {}
  Init_MoveToPreparePose_Feedback_position_error_mm progress(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback::_progress_type arg)
  {
    msg_.progress = std::move(arg);
    return Init_MoveToPreparePose_Feedback_position_error_mm(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback msg_;
};

class Init_MoveToPreparePose_Feedback_current_phase
{
public:
  Init_MoveToPreparePose_Feedback_current_phase()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveToPreparePose_Feedback_progress current_phase(::cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback::_current_phase_type arg)
  {
    msg_.current_phase = std::move(arg);
    return Init_MoveToPreparePose_Feedback_progress(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback>()
{
  return cuttofo_lbot_interfaces::action::builder::Init_MoveToPreparePose_Feedback_current_phase();
}

}  // namespace cuttofo_lbot_interfaces


namespace cuttofo_lbot_interfaces
{

namespace action
{

namespace builder
{

class Init_MoveToPreparePose_SendGoal_Request_goal
{
public:
  explicit Init_MoveToPreparePose_SendGoal_Request_goal(::cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request & msg)
  : msg_(msg)
  {}
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request goal(::cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request::_goal_type arg)
  {
    msg_.goal = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request msg_;
};

class Init_MoveToPreparePose_SendGoal_Request_goal_id
{
public:
  Init_MoveToPreparePose_SendGoal_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveToPreparePose_SendGoal_Request_goal goal_id(::cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_MoveToPreparePose_SendGoal_Request_goal(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request>()
{
  return cuttofo_lbot_interfaces::action::builder::Init_MoveToPreparePose_SendGoal_Request_goal_id();
}

}  // namespace cuttofo_lbot_interfaces


namespace cuttofo_lbot_interfaces
{

namespace action
{

namespace builder
{

class Init_MoveToPreparePose_SendGoal_Response_stamp
{
public:
  explicit Init_MoveToPreparePose_SendGoal_Response_stamp(::cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response & msg)
  : msg_(msg)
  {}
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response stamp(::cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response::_stamp_type arg)
  {
    msg_.stamp = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response msg_;
};

class Init_MoveToPreparePose_SendGoal_Response_accepted
{
public:
  Init_MoveToPreparePose_SendGoal_Response_accepted()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveToPreparePose_SendGoal_Response_stamp accepted(::cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response::_accepted_type arg)
  {
    msg_.accepted = std::move(arg);
    return Init_MoveToPreparePose_SendGoal_Response_stamp(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response>()
{
  return cuttofo_lbot_interfaces::action::builder::Init_MoveToPreparePose_SendGoal_Response_accepted();
}

}  // namespace cuttofo_lbot_interfaces


namespace cuttofo_lbot_interfaces
{

namespace action
{

namespace builder
{

class Init_MoveToPreparePose_GetResult_Request_goal_id
{
public:
  Init_MoveToPreparePose_GetResult_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request goal_id(::cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request>()
{
  return cuttofo_lbot_interfaces::action::builder::Init_MoveToPreparePose_GetResult_Request_goal_id();
}

}  // namespace cuttofo_lbot_interfaces


namespace cuttofo_lbot_interfaces
{

namespace action
{

namespace builder
{

class Init_MoveToPreparePose_GetResult_Response_result
{
public:
  explicit Init_MoveToPreparePose_GetResult_Response_result(::cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response & msg)
  : msg_(msg)
  {}
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response result(::cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response::_result_type arg)
  {
    msg_.result = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response msg_;
};

class Init_MoveToPreparePose_GetResult_Response_status
{
public:
  Init_MoveToPreparePose_GetResult_Response_status()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveToPreparePose_GetResult_Response_result status(::cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response::_status_type arg)
  {
    msg_.status = std::move(arg);
    return Init_MoveToPreparePose_GetResult_Response_result(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response>()
{
  return cuttofo_lbot_interfaces::action::builder::Init_MoveToPreparePose_GetResult_Response_status();
}

}  // namespace cuttofo_lbot_interfaces


namespace cuttofo_lbot_interfaces
{

namespace action
{

namespace builder
{

class Init_MoveToPreparePose_FeedbackMessage_feedback
{
public:
  explicit Init_MoveToPreparePose_FeedbackMessage_feedback(::cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage & msg)
  : msg_(msg)
  {}
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage feedback(::cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage::_feedback_type arg)
  {
    msg_.feedback = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage msg_;
};

class Init_MoveToPreparePose_FeedbackMessage_goal_id
{
public:
  Init_MoveToPreparePose_FeedbackMessage_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MoveToPreparePose_FeedbackMessage_feedback goal_id(::cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_MoveToPreparePose_FeedbackMessage_feedback(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage>()
{
  return cuttofo_lbot_interfaces::action::builder::Init_MoveToPreparePose_FeedbackMessage_goal_id();
}

}  // namespace cuttofo_lbot_interfaces

#endif  // CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__MOVE_TO_PREPARE_POSE__BUILDER_HPP_
