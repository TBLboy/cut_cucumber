// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_tool:msg/PlacementAccuracy.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PLACEMENT_ACCURACY__BUILDER_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PLACEMENT_ACCURACY__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_tool/msg/detail/placement_accuracy__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_tool
{

namespace msg
{

namespace builder
{

class Init_PlacementAccuracy_task_id
{
public:
  explicit Init_PlacementAccuracy_task_id(::dexbot_interfaces_tool::msg::PlacementAccuracy & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_tool::msg::PlacementAccuracy task_id(::dexbot_interfaces_tool::msg::PlacementAccuracy::_task_id_type arg)
  {
    msg_.task_id = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PlacementAccuracy msg_;
};

class Init_PlacementAccuracy_meets_threshold
{
public:
  explicit Init_PlacementAccuracy_meets_threshold(::dexbot_interfaces_tool::msg::PlacementAccuracy & msg)
  : msg_(msg)
  {}
  Init_PlacementAccuracy_task_id meets_threshold(::dexbot_interfaces_tool::msg::PlacementAccuracy::_meets_threshold_type arg)
  {
    msg_.meets_threshold = std::move(arg);
    return Init_PlacementAccuracy_task_id(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PlacementAccuracy msg_;
};

class Init_PlacementAccuracy_angle_error_deg
{
public:
  explicit Init_PlacementAccuracy_angle_error_deg(::dexbot_interfaces_tool::msg::PlacementAccuracy & msg)
  : msg_(msg)
  {}
  Init_PlacementAccuracy_meets_threshold angle_error_deg(::dexbot_interfaces_tool::msg::PlacementAccuracy::_angle_error_deg_type arg)
  {
    msg_.angle_error_deg = std::move(arg);
    return Init_PlacementAccuracy_meets_threshold(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PlacementAccuracy msg_;
};

class Init_PlacementAccuracy_angle_error_rad
{
public:
  explicit Init_PlacementAccuracy_angle_error_rad(::dexbot_interfaces_tool::msg::PlacementAccuracy & msg)
  : msg_(msg)
  {}
  Init_PlacementAccuracy_angle_error_deg angle_error_rad(::dexbot_interfaces_tool::msg::PlacementAccuracy::_angle_error_rad_type arg)
  {
    msg_.angle_error_rad = std::move(arg);
    return Init_PlacementAccuracy_angle_error_deg(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PlacementAccuracy msg_;
};

class Init_PlacementAccuracy_actual_angle_rad
{
public:
  explicit Init_PlacementAccuracy_actual_angle_rad(::dexbot_interfaces_tool::msg::PlacementAccuracy & msg)
  : msg_(msg)
  {}
  Init_PlacementAccuracy_angle_error_rad actual_angle_rad(::dexbot_interfaces_tool::msg::PlacementAccuracy::_actual_angle_rad_type arg)
  {
    msg_.actual_angle_rad = std::move(arg);
    return Init_PlacementAccuracy_angle_error_rad(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PlacementAccuracy msg_;
};

class Init_PlacementAccuracy_target_angle_rad
{
public:
  explicit Init_PlacementAccuracy_target_angle_rad(::dexbot_interfaces_tool::msg::PlacementAccuracy & msg)
  : msg_(msg)
  {}
  Init_PlacementAccuracy_actual_angle_rad target_angle_rad(::dexbot_interfaces_tool::msg::PlacementAccuracy::_target_angle_rad_type arg)
  {
    msg_.target_angle_rad = std::move(arg);
    return Init_PlacementAccuracy_actual_angle_rad(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PlacementAccuracy msg_;
};

class Init_PlacementAccuracy_position_error_m
{
public:
  explicit Init_PlacementAccuracy_position_error_m(::dexbot_interfaces_tool::msg::PlacementAccuracy & msg)
  : msg_(msg)
  {}
  Init_PlacementAccuracy_target_angle_rad position_error_m(::dexbot_interfaces_tool::msg::PlacementAccuracy::_position_error_m_type arg)
  {
    msg_.position_error_m = std::move(arg);
    return Init_PlacementAccuracy_target_angle_rad(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PlacementAccuracy msg_;
};

class Init_PlacementAccuracy_actual_position
{
public:
  explicit Init_PlacementAccuracy_actual_position(::dexbot_interfaces_tool::msg::PlacementAccuracy & msg)
  : msg_(msg)
  {}
  Init_PlacementAccuracy_position_error_m actual_position(::dexbot_interfaces_tool::msg::PlacementAccuracy::_actual_position_type arg)
  {
    msg_.actual_position = std::move(arg);
    return Init_PlacementAccuracy_position_error_m(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PlacementAccuracy msg_;
};

class Init_PlacementAccuracy_target_position
{
public:
  explicit Init_PlacementAccuracy_target_position(::dexbot_interfaces_tool::msg::PlacementAccuracy & msg)
  : msg_(msg)
  {}
  Init_PlacementAccuracy_actual_position target_position(::dexbot_interfaces_tool::msg::PlacementAccuracy::_target_position_type arg)
  {
    msg_.target_position = std::move(arg);
    return Init_PlacementAccuracy_actual_position(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PlacementAccuracy msg_;
};

class Init_PlacementAccuracy_header
{
public:
  Init_PlacementAccuracy_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_PlacementAccuracy_target_position header(::dexbot_interfaces_tool::msg::PlacementAccuracy::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_PlacementAccuracy_target_position(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PlacementAccuracy msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_tool::msg::PlacementAccuracy>()
{
  return dexbot_interfaces_tool::msg::builder::Init_PlacementAccuracy_header();
}

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PLACEMENT_ACCURACY__BUILDER_HPP_
