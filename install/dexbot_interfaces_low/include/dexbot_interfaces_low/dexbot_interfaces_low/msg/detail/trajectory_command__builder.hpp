// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_low:msg/TrajectoryCommand.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__MSG__DETAIL__TRAJECTORY_COMMAND__BUILDER_HPP_
#define DEXBOT_INTERFACES_LOW__MSG__DETAIL__TRAJECTORY_COMMAND__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_low/msg/detail/trajectory_command__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_low
{

namespace msg
{

namespace builder
{

class Init_TrajectoryCommand_num_points
{
public:
  explicit Init_TrajectoryCommand_num_points(::dexbot_interfaces_low::msg::TrajectoryCommand & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::msg::TrajectoryCommand num_points(::dexbot_interfaces_low::msg::TrajectoryCommand::_num_points_type arg)
  {
    msg_.num_points = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::TrajectoryCommand msg_;
};

class Init_TrajectoryCommand_num_joints
{
public:
  explicit Init_TrajectoryCommand_num_joints(::dexbot_interfaces_low::msg::TrajectoryCommand & msg)
  : msg_(msg)
  {}
  Init_TrajectoryCommand_num_points num_joints(::dexbot_interfaces_low::msg::TrajectoryCommand::_num_joints_type arg)
  {
    msg_.num_joints = std::move(arg);
    return Init_TrajectoryCommand_num_points(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::TrajectoryCommand msg_;
};

class Init_TrajectoryCommand_trajectory_id
{
public:
  explicit Init_TrajectoryCommand_trajectory_id(::dexbot_interfaces_low::msg::TrajectoryCommand & msg)
  : msg_(msg)
  {}
  Init_TrajectoryCommand_num_joints trajectory_id(::dexbot_interfaces_low::msg::TrajectoryCommand::_trajectory_id_type arg)
  {
    msg_.trajectory_id = std::move(arg);
    return Init_TrajectoryCommand_num_joints(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::TrajectoryCommand msg_;
};

class Init_TrajectoryCommand_force_threshold
{
public:
  explicit Init_TrajectoryCommand_force_threshold(::dexbot_interfaces_low::msg::TrajectoryCommand & msg)
  : msg_(msg)
  {}
  Init_TrajectoryCommand_trajectory_id force_threshold(::dexbot_interfaces_low::msg::TrajectoryCommand::_force_threshold_type arg)
  {
    msg_.force_threshold = std::move(arg);
    return Init_TrajectoryCommand_trajectory_id(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::TrajectoryCommand msg_;
};

class Init_TrajectoryCommand_force_control_enabled
{
public:
  explicit Init_TrajectoryCommand_force_control_enabled(::dexbot_interfaces_low::msg::TrajectoryCommand & msg)
  : msg_(msg)
  {}
  Init_TrajectoryCommand_force_threshold force_control_enabled(::dexbot_interfaces_low::msg::TrajectoryCommand::_force_control_enabled_type arg)
  {
    msg_.force_control_enabled = std::move(arg);
    return Init_TrajectoryCommand_force_threshold(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::TrajectoryCommand msg_;
};

class Init_TrajectoryCommand_speed_scaling
{
public:
  explicit Init_TrajectoryCommand_speed_scaling(::dexbot_interfaces_low::msg::TrajectoryCommand & msg)
  : msg_(msg)
  {}
  Init_TrajectoryCommand_force_control_enabled speed_scaling(::dexbot_interfaces_low::msg::TrajectoryCommand::_speed_scaling_type arg)
  {
    msg_.speed_scaling = std::move(arg);
    return Init_TrajectoryCommand_force_control_enabled(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::TrajectoryCommand msg_;
};

class Init_TrajectoryCommand_accelerations
{
public:
  explicit Init_TrajectoryCommand_accelerations(::dexbot_interfaces_low::msg::TrajectoryCommand & msg)
  : msg_(msg)
  {}
  Init_TrajectoryCommand_speed_scaling accelerations(::dexbot_interfaces_low::msg::TrajectoryCommand::_accelerations_type arg)
  {
    msg_.accelerations = std::move(arg);
    return Init_TrajectoryCommand_speed_scaling(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::TrajectoryCommand msg_;
};

class Init_TrajectoryCommand_velocities
{
public:
  explicit Init_TrajectoryCommand_velocities(::dexbot_interfaces_low::msg::TrajectoryCommand & msg)
  : msg_(msg)
  {}
  Init_TrajectoryCommand_accelerations velocities(::dexbot_interfaces_low::msg::TrajectoryCommand::_velocities_type arg)
  {
    msg_.velocities = std::move(arg);
    return Init_TrajectoryCommand_accelerations(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::TrajectoryCommand msg_;
};

class Init_TrajectoryCommand_positions
{
public:
  explicit Init_TrajectoryCommand_positions(::dexbot_interfaces_low::msg::TrajectoryCommand & msg)
  : msg_(msg)
  {}
  Init_TrajectoryCommand_velocities positions(::dexbot_interfaces_low::msg::TrajectoryCommand::_positions_type arg)
  {
    msg_.positions = std::move(arg);
    return Init_TrajectoryCommand_velocities(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::TrajectoryCommand msg_;
};

class Init_TrajectoryCommand_timestamps
{
public:
  explicit Init_TrajectoryCommand_timestamps(::dexbot_interfaces_low::msg::TrajectoryCommand & msg)
  : msg_(msg)
  {}
  Init_TrajectoryCommand_positions timestamps(::dexbot_interfaces_low::msg::TrajectoryCommand::_timestamps_type arg)
  {
    msg_.timestamps = std::move(arg);
    return Init_TrajectoryCommand_positions(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::TrajectoryCommand msg_;
};

class Init_TrajectoryCommand_header
{
public:
  Init_TrajectoryCommand_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_TrajectoryCommand_timestamps header(::dexbot_interfaces_low::msg::TrajectoryCommand::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_TrajectoryCommand_timestamps(msg_);
  }

private:
  ::dexbot_interfaces_low::msg::TrajectoryCommand msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::msg::TrajectoryCommand>()
{
  return dexbot_interfaces_low::msg::builder::Init_TrajectoryCommand_header();
}

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__MSG__DETAIL__TRAJECTORY_COMMAND__BUILDER_HPP_
