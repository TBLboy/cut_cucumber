// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from cuttofo_lbot_interfaces:msg/TofuState.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_LBOT_INTERFACES__MSG__DETAIL__TOFU_STATE__BUILDER_HPP_
#define CUTTOFO_LBOT_INTERFACES__MSG__DETAIL__TOFU_STATE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "cuttofo_lbot_interfaces/msg/detail/tofu_state__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace cuttofo_lbot_interfaces
{

namespace msg
{

namespace builder
{

class Init_TofuState_object_id
{
public:
  explicit Init_TofuState_object_id(::cuttofo_lbot_interfaces::msg::TofuState & msg)
  : msg_(msg)
  {}
  ::cuttofo_lbot_interfaces::msg::TofuState object_id(::cuttofo_lbot_interfaces::msg::TofuState::_object_id_type arg)
  {
    msg_.object_id = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::msg::TofuState msg_;
};

class Init_TofuState_is_valid
{
public:
  explicit Init_TofuState_is_valid(::cuttofo_lbot_interfaces::msg::TofuState & msg)
  : msg_(msg)
  {}
  Init_TofuState_object_id is_valid(::cuttofo_lbot_interfaces::msg::TofuState::_is_valid_type arg)
  {
    msg_.is_valid = std::move(arg);
    return Init_TofuState_object_id(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::msg::TofuState msg_;
};

class Init_TofuState_lost_reason
{
public:
  explicit Init_TofuState_lost_reason(::cuttofo_lbot_interfaces::msg::TofuState & msg)
  : msg_(msg)
  {}
  Init_TofuState_is_valid lost_reason(::cuttofo_lbot_interfaces::msg::TofuState::_lost_reason_type arg)
  {
    msg_.lost_reason = std::move(arg);
    return Init_TofuState_is_valid(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::msg::TofuState msg_;
};

class Init_TofuState_source_status
{
public:
  explicit Init_TofuState_source_status(::cuttofo_lbot_interfaces::msg::TofuState & msg)
  : msg_(msg)
  {}
  Init_TofuState_lost_reason source_status(::cuttofo_lbot_interfaces::msg::TofuState::_source_status_type arg)
  {
    msg_.source_status = std::move(arg);
    return Init_TofuState_lost_reason(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::msg::TofuState msg_;
};

class Init_TofuState_stable_frames
{
public:
  explicit Init_TofuState_stable_frames(::cuttofo_lbot_interfaces::msg::TofuState & msg)
  : msg_(msg)
  {}
  Init_TofuState_source_status stable_frames(::cuttofo_lbot_interfaces::msg::TofuState::_stable_frames_type arg)
  {
    msg_.stable_frames = std::move(arg);
    return Init_TofuState_source_status(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::msg::TofuState msg_;
};

class Init_TofuState_last_update_age
{
public:
  explicit Init_TofuState_last_update_age(::cuttofo_lbot_interfaces::msg::TofuState & msg)
  : msg_(msg)
  {}
  Init_TofuState_stable_frames last_update_age(::cuttofo_lbot_interfaces::msg::TofuState::_last_update_age_type arg)
  {
    msg_.last_update_age = std::move(arg);
    return Init_TofuState_stable_frames(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::msg::TofuState msg_;
};

class Init_TofuState_health_state
{
public:
  explicit Init_TofuState_health_state(::cuttofo_lbot_interfaces::msg::TofuState & msg)
  : msg_(msg)
  {}
  Init_TofuState_last_update_age health_state(::cuttofo_lbot_interfaces::msg::TofuState::_health_state_type arg)
  {
    msg_.health_state = std::move(arg);
    return Init_TofuState_last_update_age(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::msg::TofuState msg_;
};

class Init_TofuState_top_y
{
public:
  explicit Init_TofuState_top_y(::cuttofo_lbot_interfaces::msg::TofuState & msg)
  : msg_(msg)
  {}
  Init_TofuState_health_state top_y(::cuttofo_lbot_interfaces::msg::TofuState::_top_y_type arg)
  {
    msg_.top_y = std::move(arg);
    return Init_TofuState_health_state(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::msg::TofuState msg_;
};

class Init_TofuState_tcp_target
{
public:
  explicit Init_TofuState_tcp_target(::cuttofo_lbot_interfaces::msg::TofuState & msg)
  : msg_(msg)
  {}
  Init_TofuState_top_y tcp_target(::cuttofo_lbot_interfaces::msg::TofuState::_tcp_target_type arg)
  {
    msg_.tcp_target = std::move(arg);
    return Init_TofuState_top_y(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::msg::TofuState msg_;
};

class Init_TofuState_edge_dir
{
public:
  explicit Init_TofuState_edge_dir(::cuttofo_lbot_interfaces::msg::TofuState & msg)
  : msg_(msg)
  {}
  Init_TofuState_tcp_target edge_dir(::cuttofo_lbot_interfaces::msg::TofuState::_edge_dir_type arg)
  {
    msg_.edge_dir = std::move(arg);
    return Init_TofuState_tcp_target(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::msg::TofuState msg_;
};

class Init_TofuState_top_corners
{
public:
  explicit Init_TofuState_top_corners(::cuttofo_lbot_interfaces::msg::TofuState & msg)
  : msg_(msg)
  {}
  Init_TofuState_edge_dir top_corners(::cuttofo_lbot_interfaces::msg::TofuState::_top_corners_type arg)
  {
    msg_.top_corners = std::move(arg);
    return Init_TofuState_edge_dir(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::msg::TofuState msg_;
};

class Init_TofuState_confidence
{
public:
  explicit Init_TofuState_confidence(::cuttofo_lbot_interfaces::msg::TofuState & msg)
  : msg_(msg)
  {}
  Init_TofuState_top_corners confidence(::cuttofo_lbot_interfaces::msg::TofuState::_confidence_type arg)
  {
    msg_.confidence = std::move(arg);
    return Init_TofuState_top_corners(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::msg::TofuState msg_;
};

class Init_TofuState_extents
{
public:
  explicit Init_TofuState_extents(::cuttofo_lbot_interfaces::msg::TofuState & msg)
  : msg_(msg)
  {}
  Init_TofuState_confidence extents(::cuttofo_lbot_interfaces::msg::TofuState::_extents_type arg)
  {
    msg_.extents = std::move(arg);
    return Init_TofuState_confidence(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::msg::TofuState msg_;
};

class Init_TofuState_pose
{
public:
  explicit Init_TofuState_pose(::cuttofo_lbot_interfaces::msg::TofuState & msg)
  : msg_(msg)
  {}
  Init_TofuState_extents pose(::cuttofo_lbot_interfaces::msg::TofuState::_pose_type arg)
  {
    msg_.pose = std::move(arg);
    return Init_TofuState_extents(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::msg::TofuState msg_;
};

class Init_TofuState_header
{
public:
  Init_TofuState_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_TofuState_pose header(::cuttofo_lbot_interfaces::msg::TofuState::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_TofuState_pose(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::msg::TofuState msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_lbot_interfaces::msg::TofuState>()
{
  return cuttofo_lbot_interfaces::msg::builder::Init_TofuState_header();
}

}  // namespace cuttofo_lbot_interfaces

#endif  // CUTTOFO_LBOT_INTERFACES__MSG__DETAIL__TOFU_STATE__BUILDER_HPP_
