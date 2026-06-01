// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_tool:msg/PerceptionOrientationError.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_ORIENTATION_ERROR__BUILDER_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_ORIENTATION_ERROR__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_tool/msg/detail/perception_orientation_error__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_tool
{

namespace msg
{

namespace builder
{

class Init_PerceptionOrientationError_object_id
{
public:
  explicit Init_PerceptionOrientationError_object_id(::dexbot_interfaces_tool::msg::PerceptionOrientationError & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_tool::msg::PerceptionOrientationError object_id(::dexbot_interfaces_tool::msg::PerceptionOrientationError::_object_id_type arg)
  {
    msg_.object_id = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PerceptionOrientationError msg_;
};

class Init_PerceptionOrientationError_orientation_error_deg
{
public:
  explicit Init_PerceptionOrientationError_orientation_error_deg(::dexbot_interfaces_tool::msg::PerceptionOrientationError & msg)
  : msg_(msg)
  {}
  Init_PerceptionOrientationError_object_id orientation_error_deg(::dexbot_interfaces_tool::msg::PerceptionOrientationError::_orientation_error_deg_type arg)
  {
    msg_.orientation_error_deg = std::move(arg);
    return Init_PerceptionOrientationError_object_id(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PerceptionOrientationError msg_;
};

class Init_PerceptionOrientationError_orientation_error_rad
{
public:
  explicit Init_PerceptionOrientationError_orientation_error_rad(::dexbot_interfaces_tool::msg::PerceptionOrientationError & msg)
  : msg_(msg)
  {}
  Init_PerceptionOrientationError_orientation_error_deg orientation_error_rad(::dexbot_interfaces_tool::msg::PerceptionOrientationError::_orientation_error_rad_type arg)
  {
    msg_.orientation_error_rad = std::move(arg);
    return Init_PerceptionOrientationError_orientation_error_deg(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PerceptionOrientationError msg_;
};

class Init_PerceptionOrientationError_ground_truth_rotation
{
public:
  explicit Init_PerceptionOrientationError_ground_truth_rotation(::dexbot_interfaces_tool::msg::PerceptionOrientationError & msg)
  : msg_(msg)
  {}
  Init_PerceptionOrientationError_orientation_error_rad ground_truth_rotation(::dexbot_interfaces_tool::msg::PerceptionOrientationError::_ground_truth_rotation_type arg)
  {
    msg_.ground_truth_rotation = std::move(arg);
    return Init_PerceptionOrientationError_orientation_error_rad(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PerceptionOrientationError msg_;
};

class Init_PerceptionOrientationError_predicted_rotation
{
public:
  explicit Init_PerceptionOrientationError_predicted_rotation(::dexbot_interfaces_tool::msg::PerceptionOrientationError & msg)
  : msg_(msg)
  {}
  Init_PerceptionOrientationError_ground_truth_rotation predicted_rotation(::dexbot_interfaces_tool::msg::PerceptionOrientationError::_predicted_rotation_type arg)
  {
    msg_.predicted_rotation = std::move(arg);
    return Init_PerceptionOrientationError_ground_truth_rotation(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PerceptionOrientationError msg_;
};

class Init_PerceptionOrientationError_header
{
public:
  Init_PerceptionOrientationError_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_PerceptionOrientationError_predicted_rotation header(::dexbot_interfaces_tool::msg::PerceptionOrientationError::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_PerceptionOrientationError_predicted_rotation(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PerceptionOrientationError msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_tool::msg::PerceptionOrientationError>()
{
  return dexbot_interfaces_tool::msg::builder::Init_PerceptionOrientationError_header();
}

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_ORIENTATION_ERROR__BUILDER_HPP_
