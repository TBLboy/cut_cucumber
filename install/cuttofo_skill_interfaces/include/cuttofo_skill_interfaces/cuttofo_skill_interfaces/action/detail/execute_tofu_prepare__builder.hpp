// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from cuttofo_skill_interfaces:action/ExecuteTofuPrepare.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_SKILL_INTERFACES__ACTION__DETAIL__EXECUTE_TOFU_PREPARE__BUILDER_HPP_
#define CUTTOFO_SKILL_INTERFACES__ACTION__DETAIL__EXECUTE_TOFU_PREPARE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "cuttofo_skill_interfaces/action/detail/execute_tofu_prepare__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace cuttofo_skill_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteTofuPrepare_Goal_fk_verify
{
public:
  explicit Init_ExecuteTofuPrepare_Goal_fk_verify(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal & msg)
  : msg_(msg)
  {}
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal fk_verify(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal::_fk_verify_type arg)
  {
    msg_.fk_verify = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal msg_;
};

class Init_ExecuteTofuPrepare_Goal_arrival_timeout_s
{
public:
  explicit Init_ExecuteTofuPrepare_Goal_arrival_timeout_s(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Goal_fk_verify arrival_timeout_s(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal::_arrival_timeout_s_type arg)
  {
    msg_.arrival_timeout_s = std::move(arg);
    return Init_ExecuteTofuPrepare_Goal_fk_verify(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal msg_;
};

class Init_ExecuteTofuPrepare_Goal_arrival_tolerance_deg
{
public:
  explicit Init_ExecuteTofuPrepare_Goal_arrival_tolerance_deg(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Goal_arrival_timeout_s arrival_tolerance_deg(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal::_arrival_tolerance_deg_type arg)
  {
    msg_.arrival_tolerance_deg = std::move(arg);
    return Init_ExecuteTofuPrepare_Goal_arrival_timeout_s(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal msg_;
};

class Init_ExecuteTofuPrepare_Goal_joint_speed
{
public:
  explicit Init_ExecuteTofuPrepare_Goal_joint_speed(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Goal_arrival_tolerance_deg joint_speed(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal::_joint_speed_type arg)
  {
    msg_.joint_speed = std::move(arg);
    return Init_ExecuteTofuPrepare_Goal_arrival_tolerance_deg(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal msg_;
};

class Init_ExecuteTofuPrepare_Goal_safety_margin_deg
{
public:
  explicit Init_ExecuteTofuPrepare_Goal_safety_margin_deg(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Goal_joint_speed safety_margin_deg(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal::_safety_margin_deg_type arg)
  {
    msg_.safety_margin_deg = std::move(arg);
    return Init_ExecuteTofuPrepare_Goal_joint_speed(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal msg_;
};

class Init_ExecuteTofuPrepare_Goal_cut_depth
{
public:
  explicit Init_ExecuteTofuPrepare_Goal_cut_depth(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Goal_safety_margin_deg cut_depth(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal::_cut_depth_type arg)
  {
    msg_.cut_depth = std::move(arg);
    return Init_ExecuteTofuPrepare_Goal_safety_margin_deg(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal msg_;
};

class Init_ExecuteTofuPrepare_Goal_preview_steps
{
public:
  explicit Init_ExecuteTofuPrepare_Goal_preview_steps(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Goal_cut_depth preview_steps(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal::_preview_steps_type arg)
  {
    msg_.preview_steps = std::move(arg);
    return Init_ExecuteTofuPrepare_Goal_cut_depth(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal msg_;
};

class Init_ExecuteTofuPrepare_Goal_candidate_count
{
public:
  explicit Init_ExecuteTofuPrepare_Goal_candidate_count(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Goal_preview_steps candidate_count(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal::_candidate_count_type arg)
  {
    msg_.candidate_count = std::move(arg);
    return Init_ExecuteTofuPrepare_Goal_preview_steps(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal msg_;
};

class Init_ExecuteTofuPrepare_Goal_timeout_s
{
public:
  explicit Init_ExecuteTofuPrepare_Goal_timeout_s(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Goal_candidate_count timeout_s(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal::_timeout_s_type arg)
  {
    msg_.timeout_s = std::move(arg);
    return Init_ExecuteTofuPrepare_Goal_candidate_count(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal msg_;
};

class Init_ExecuteTofuPrepare_Goal_edge_align
{
public:
  explicit Init_ExecuteTofuPrepare_Goal_edge_align(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Goal_timeout_s edge_align(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal::_edge_align_type arg)
  {
    msg_.edge_align = std::move(arg);
    return Init_ExecuteTofuPrepare_Goal_timeout_s(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal msg_;
};

class Init_ExecuteTofuPrepare_Goal_vertical_offset
{
public:
  explicit Init_ExecuteTofuPrepare_Goal_vertical_offset(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Goal_edge_align vertical_offset(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal::_vertical_offset_type arg)
  {
    msg_.vertical_offset = std::move(arg);
    return Init_ExecuteTofuPrepare_Goal_edge_align(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal msg_;
};

class Init_ExecuteTofuPrepare_Goal_offset_a
{
public:
  explicit Init_ExecuteTofuPrepare_Goal_offset_a(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Goal_vertical_offset offset_a(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal::_offset_a_type arg)
  {
    msg_.offset_a = std::move(arg);
    return Init_ExecuteTofuPrepare_Goal_vertical_offset(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal msg_;
};

class Init_ExecuteTofuPrepare_Goal_plane_angle_deg
{
public:
  explicit Init_ExecuteTofuPrepare_Goal_plane_angle_deg(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Goal_offset_a plane_angle_deg(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal::_plane_angle_deg_type arg)
  {
    msg_.plane_angle_deg = std::move(arg);
    return Init_ExecuteTofuPrepare_Goal_offset_a(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal msg_;
};

class Init_ExecuteTofuPrepare_Goal_manual_target_pose
{
public:
  explicit Init_ExecuteTofuPrepare_Goal_manual_target_pose(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Goal_plane_angle_deg manual_target_pose(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal::_manual_target_pose_type arg)
  {
    msg_.manual_target_pose = std::move(arg);
    return Init_ExecuteTofuPrepare_Goal_plane_angle_deg(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal msg_;
};

class Init_ExecuteTofuPrepare_Goal_use_vision
{
public:
  explicit Init_ExecuteTofuPrepare_Goal_use_vision(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Goal_manual_target_pose use_vision(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal::_use_vision_type arg)
  {
    msg_.use_vision = std::move(arg);
    return Init_ExecuteTofuPrepare_Goal_manual_target_pose(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal msg_;
};

class Init_ExecuteTofuPrepare_Goal_profile
{
public:
  Init_ExecuteTofuPrepare_Goal_profile()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteTofuPrepare_Goal_use_vision profile(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal::_profile_type arg)
  {
    msg_.profile = std::move(arg);
    return Init_ExecuteTofuPrepare_Goal_use_vision(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Goal>()
{
  return cuttofo_skill_interfaces::action::builder::Init_ExecuteTofuPrepare_Goal_profile();
}

}  // namespace cuttofo_skill_interfaces


namespace cuttofo_skill_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteTofuPrepare_Result_position_error_mm
{
public:
  explicit Init_ExecuteTofuPrepare_Result_position_error_mm(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result & msg)
  : msg_(msg)
  {}
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result position_error_mm(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result::_position_error_mm_type arg)
  {
    msg_.position_error_mm = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result msg_;
};

class Init_ExecuteTofuPrepare_Result_reached_joints
{
public:
  explicit Init_ExecuteTofuPrepare_Result_reached_joints(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Result_position_error_mm reached_joints(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result::_reached_joints_type arg)
  {
    msg_.reached_joints = std::move(arg);
    return Init_ExecuteTofuPrepare_Result_position_error_mm(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result msg_;
};

class Init_ExecuteTofuPrepare_Result_reached_tcp_pose
{
public:
  explicit Init_ExecuteTofuPrepare_Result_reached_tcp_pose(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Result_reached_joints reached_tcp_pose(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result::_reached_tcp_pose_type arg)
  {
    msg_.reached_tcp_pose = std::move(arg);
    return Init_ExecuteTofuPrepare_Result_reached_joints(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result msg_;
};

class Init_ExecuteTofuPrepare_Result_stage_path
{
public:
  explicit Init_ExecuteTofuPrepare_Result_stage_path(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Result_reached_tcp_pose stage_path(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result::_stage_path_type arg)
  {
    msg_.stage_path = std::move(arg);
    return Init_ExecuteTofuPrepare_Result_reached_tcp_pose(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result msg_;
};

class Init_ExecuteTofuPrepare_Result_error_tag
{
public:
  explicit Init_ExecuteTofuPrepare_Result_error_tag(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Result_stage_path error_tag(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result::_error_tag_type arg)
  {
    msg_.error_tag = std::move(arg);
    return Init_ExecuteTofuPrepare_Result_stage_path(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result msg_;
};

class Init_ExecuteTofuPrepare_Result_error_code
{
public:
  explicit Init_ExecuteTofuPrepare_Result_error_code(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Result_error_tag error_code(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result::_error_code_type arg)
  {
    msg_.error_code = std::move(arg);
    return Init_ExecuteTofuPrepare_Result_error_tag(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result msg_;
};

class Init_ExecuteTofuPrepare_Result_message
{
public:
  explicit Init_ExecuteTofuPrepare_Result_message(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Result_error_code message(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result::_message_type arg)
  {
    msg_.message = std::move(arg);
    return Init_ExecuteTofuPrepare_Result_error_code(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result msg_;
};

class Init_ExecuteTofuPrepare_Result_success
{
public:
  Init_ExecuteTofuPrepare_Result_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteTofuPrepare_Result_message success(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_ExecuteTofuPrepare_Result_message(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Result>()
{
  return cuttofo_skill_interfaces::action::builder::Init_ExecuteTofuPrepare_Result_success();
}

}  // namespace cuttofo_skill_interfaces


namespace cuttofo_skill_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteTofuPrepare_Feedback_current_joints
{
public:
  explicit Init_ExecuteTofuPrepare_Feedback_current_joints(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Feedback & msg)
  : msg_(msg)
  {}
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Feedback current_joints(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Feedback::_current_joints_type arg)
  {
    msg_.current_joints = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Feedback msg_;
};

class Init_ExecuteTofuPrepare_Feedback_progress
{
public:
  explicit Init_ExecuteTofuPrepare_Feedback_progress(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Feedback & msg)
  : msg_(msg)
  {}
  Init_ExecuteTofuPrepare_Feedback_current_joints progress(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Feedback::_progress_type arg)
  {
    msg_.progress = std::move(arg);
    return Init_ExecuteTofuPrepare_Feedback_current_joints(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Feedback msg_;
};

class Init_ExecuteTofuPrepare_Feedback_current_stage
{
public:
  Init_ExecuteTofuPrepare_Feedback_current_stage()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteTofuPrepare_Feedback_progress current_stage(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Feedback::_current_stage_type arg)
  {
    msg_.current_stage = std::move(arg);
    return Init_ExecuteTofuPrepare_Feedback_progress(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Feedback msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_Feedback>()
{
  return cuttofo_skill_interfaces::action::builder::Init_ExecuteTofuPrepare_Feedback_current_stage();
}

}  // namespace cuttofo_skill_interfaces


namespace cuttofo_skill_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteTofuPrepare_SendGoal_Request_goal
{
public:
  explicit Init_ExecuteTofuPrepare_SendGoal_Request_goal(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_SendGoal_Request & msg)
  : msg_(msg)
  {}
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_SendGoal_Request goal(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_SendGoal_Request::_goal_type arg)
  {
    msg_.goal = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_SendGoal_Request msg_;
};

class Init_ExecuteTofuPrepare_SendGoal_Request_goal_id
{
public:
  Init_ExecuteTofuPrepare_SendGoal_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteTofuPrepare_SendGoal_Request_goal goal_id(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_SendGoal_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_ExecuteTofuPrepare_SendGoal_Request_goal(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_SendGoal_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_SendGoal_Request>()
{
  return cuttofo_skill_interfaces::action::builder::Init_ExecuteTofuPrepare_SendGoal_Request_goal_id();
}

}  // namespace cuttofo_skill_interfaces


namespace cuttofo_skill_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteTofuPrepare_SendGoal_Response_stamp
{
public:
  explicit Init_ExecuteTofuPrepare_SendGoal_Response_stamp(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_SendGoal_Response & msg)
  : msg_(msg)
  {}
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_SendGoal_Response stamp(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_SendGoal_Response::_stamp_type arg)
  {
    msg_.stamp = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_SendGoal_Response msg_;
};

class Init_ExecuteTofuPrepare_SendGoal_Response_accepted
{
public:
  Init_ExecuteTofuPrepare_SendGoal_Response_accepted()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteTofuPrepare_SendGoal_Response_stamp accepted(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_SendGoal_Response::_accepted_type arg)
  {
    msg_.accepted = std::move(arg);
    return Init_ExecuteTofuPrepare_SendGoal_Response_stamp(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_SendGoal_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_SendGoal_Response>()
{
  return cuttofo_skill_interfaces::action::builder::Init_ExecuteTofuPrepare_SendGoal_Response_accepted();
}

}  // namespace cuttofo_skill_interfaces


namespace cuttofo_skill_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteTofuPrepare_GetResult_Request_goal_id
{
public:
  Init_ExecuteTofuPrepare_GetResult_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_GetResult_Request goal_id(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_GetResult_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_GetResult_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_GetResult_Request>()
{
  return cuttofo_skill_interfaces::action::builder::Init_ExecuteTofuPrepare_GetResult_Request_goal_id();
}

}  // namespace cuttofo_skill_interfaces


namespace cuttofo_skill_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteTofuPrepare_GetResult_Response_result
{
public:
  explicit Init_ExecuteTofuPrepare_GetResult_Response_result(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_GetResult_Response & msg)
  : msg_(msg)
  {}
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_GetResult_Response result(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_GetResult_Response::_result_type arg)
  {
    msg_.result = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_GetResult_Response msg_;
};

class Init_ExecuteTofuPrepare_GetResult_Response_status
{
public:
  Init_ExecuteTofuPrepare_GetResult_Response_status()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteTofuPrepare_GetResult_Response_result status(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_GetResult_Response::_status_type arg)
  {
    msg_.status = std::move(arg);
    return Init_ExecuteTofuPrepare_GetResult_Response_result(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_GetResult_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_GetResult_Response>()
{
  return cuttofo_skill_interfaces::action::builder::Init_ExecuteTofuPrepare_GetResult_Response_status();
}

}  // namespace cuttofo_skill_interfaces


namespace cuttofo_skill_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteTofuPrepare_FeedbackMessage_feedback
{
public:
  explicit Init_ExecuteTofuPrepare_FeedbackMessage_feedback(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_FeedbackMessage & msg)
  : msg_(msg)
  {}
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_FeedbackMessage feedback(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_FeedbackMessage::_feedback_type arg)
  {
    msg_.feedback = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_FeedbackMessage msg_;
};

class Init_ExecuteTofuPrepare_FeedbackMessage_goal_id
{
public:
  Init_ExecuteTofuPrepare_FeedbackMessage_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteTofuPrepare_FeedbackMessage_feedback goal_id(::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_FeedbackMessage::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_ExecuteTofuPrepare_FeedbackMessage_feedback(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_FeedbackMessage msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_skill_interfaces::action::ExecuteTofuPrepare_FeedbackMessage>()
{
  return cuttofo_skill_interfaces::action::builder::Init_ExecuteTofuPrepare_FeedbackMessage_goal_id();
}

}  // namespace cuttofo_skill_interfaces

#endif  // CUTTOFO_SKILL_INTERFACES__ACTION__DETAIL__EXECUTE_TOFU_PREPARE__BUILDER_HPP_
