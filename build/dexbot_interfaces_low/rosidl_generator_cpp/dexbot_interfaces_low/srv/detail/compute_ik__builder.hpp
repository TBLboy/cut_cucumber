// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_low:srv/ComputeIK.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__COMPUTE_IK__BUILDER_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__COMPUTE_IK__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_low/srv/detail/compute_ik__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_ComputeIK_Request_orientation_tolerance
{
public:
  explicit Init_ComputeIK_Request_orientation_tolerance(::dexbot_interfaces_low::srv::ComputeIK_Request & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::ComputeIK_Request orientation_tolerance(::dexbot_interfaces_low::srv::ComputeIK_Request::_orientation_tolerance_type arg)
  {
    msg_.orientation_tolerance = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::ComputeIK_Request msg_;
};

class Init_ComputeIK_Request_position_tolerance
{
public:
  explicit Init_ComputeIK_Request_position_tolerance(::dexbot_interfaces_low::srv::ComputeIK_Request & msg)
  : msg_(msg)
  {}
  Init_ComputeIK_Request_orientation_tolerance position_tolerance(::dexbot_interfaces_low::srv::ComputeIK_Request::_position_tolerance_type arg)
  {
    msg_.position_tolerance = std::move(arg);
    return Init_ComputeIK_Request_orientation_tolerance(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::ComputeIK_Request msg_;
};

class Init_ComputeIK_Request_seed_state
{
public:
  explicit Init_ComputeIK_Request_seed_state(::dexbot_interfaces_low::srv::ComputeIK_Request & msg)
  : msg_(msg)
  {}
  Init_ComputeIK_Request_position_tolerance seed_state(::dexbot_interfaces_low::srv::ComputeIK_Request::_seed_state_type arg)
  {
    msg_.seed_state = std::move(arg);
    return Init_ComputeIK_Request_position_tolerance(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::ComputeIK_Request msg_;
};

class Init_ComputeIK_Request_target_pose
{
public:
  explicit Init_ComputeIK_Request_target_pose(::dexbot_interfaces_low::srv::ComputeIK_Request & msg)
  : msg_(msg)
  {}
  Init_ComputeIK_Request_seed_state target_pose(::dexbot_interfaces_low::srv::ComputeIK_Request::_target_pose_type arg)
  {
    msg_.target_pose = std::move(arg);
    return Init_ComputeIK_Request_seed_state(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::ComputeIK_Request msg_;
};

class Init_ComputeIK_Request_header
{
public:
  Init_ComputeIK_Request_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ComputeIK_Request_target_pose header(::dexbot_interfaces_low::srv::ComputeIK_Request::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_ComputeIK_Request_target_pose(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::ComputeIK_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::ComputeIK_Request>()
{
  return dexbot_interfaces_low::srv::builder::Init_ComputeIK_Request_header();
}

}  // namespace dexbot_interfaces_low


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_ComputeIK_Response_solving_time_ms
{
public:
  explicit Init_ComputeIK_Response_solving_time_ms(::dexbot_interfaces_low::srv::ComputeIK_Response & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::ComputeIK_Response solving_time_ms(::dexbot_interfaces_low::srv::ComputeIK_Response::_solving_time_ms_type arg)
  {
    msg_.solving_time_ms = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::ComputeIK_Response msg_;
};

class Init_ComputeIK_Response_joint_positions
{
public:
  explicit Init_ComputeIK_Response_joint_positions(::dexbot_interfaces_low::srv::ComputeIK_Response & msg)
  : msg_(msg)
  {}
  Init_ComputeIK_Response_solving_time_ms joint_positions(::dexbot_interfaces_low::srv::ComputeIK_Response::_joint_positions_type arg)
  {
    msg_.joint_positions = std::move(arg);
    return Init_ComputeIK_Response_solving_time_ms(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::ComputeIK_Response msg_;
};

class Init_ComputeIK_Response_message
{
public:
  explicit Init_ComputeIK_Response_message(::dexbot_interfaces_low::srv::ComputeIK_Response & msg)
  : msg_(msg)
  {}
  Init_ComputeIK_Response_joint_positions message(::dexbot_interfaces_low::srv::ComputeIK_Response::_message_type arg)
  {
    msg_.message = std::move(arg);
    return Init_ComputeIK_Response_joint_positions(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::ComputeIK_Response msg_;
};

class Init_ComputeIK_Response_success
{
public:
  Init_ComputeIK_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ComputeIK_Response_message success(::dexbot_interfaces_low::srv::ComputeIK_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_ComputeIK_Response_message(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::ComputeIK_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::ComputeIK_Response>()
{
  return dexbot_interfaces_low::srv::builder::Init_ComputeIK_Response_success();
}

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__COMPUTE_IK__BUILDER_HPP_
