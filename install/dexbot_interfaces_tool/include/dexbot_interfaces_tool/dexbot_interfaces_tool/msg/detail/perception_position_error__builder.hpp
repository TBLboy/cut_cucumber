// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_tool:msg/PerceptionPositionError.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_POSITION_ERROR__BUILDER_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_POSITION_ERROR__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_tool/msg/detail/perception_position_error__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_tool
{

namespace msg
{

namespace builder
{

class Init_PerceptionPositionError_object_id
{
public:
  explicit Init_PerceptionPositionError_object_id(::dexbot_interfaces_tool::msg::PerceptionPositionError & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_tool::msg::PerceptionPositionError object_id(::dexbot_interfaces_tool::msg::PerceptionPositionError::_object_id_type arg)
  {
    msg_.object_id = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PerceptionPositionError msg_;
};

class Init_PerceptionPositionError_position_error
{
public:
  explicit Init_PerceptionPositionError_position_error(::dexbot_interfaces_tool::msg::PerceptionPositionError & msg)
  : msg_(msg)
  {}
  Init_PerceptionPositionError_object_id position_error(::dexbot_interfaces_tool::msg::PerceptionPositionError::_position_error_type arg)
  {
    msg_.position_error = std::move(arg);
    return Init_PerceptionPositionError_object_id(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PerceptionPositionError msg_;
};

class Init_PerceptionPositionError_ground_truth_position
{
public:
  explicit Init_PerceptionPositionError_ground_truth_position(::dexbot_interfaces_tool::msg::PerceptionPositionError & msg)
  : msg_(msg)
  {}
  Init_PerceptionPositionError_position_error ground_truth_position(::dexbot_interfaces_tool::msg::PerceptionPositionError::_ground_truth_position_type arg)
  {
    msg_.ground_truth_position = std::move(arg);
    return Init_PerceptionPositionError_position_error(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PerceptionPositionError msg_;
};

class Init_PerceptionPositionError_predicted_position
{
public:
  explicit Init_PerceptionPositionError_predicted_position(::dexbot_interfaces_tool::msg::PerceptionPositionError & msg)
  : msg_(msg)
  {}
  Init_PerceptionPositionError_ground_truth_position predicted_position(::dexbot_interfaces_tool::msg::PerceptionPositionError::_predicted_position_type arg)
  {
    msg_.predicted_position = std::move(arg);
    return Init_PerceptionPositionError_ground_truth_position(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PerceptionPositionError msg_;
};

class Init_PerceptionPositionError_header
{
public:
  Init_PerceptionPositionError_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_PerceptionPositionError_predicted_position header(::dexbot_interfaces_tool::msg::PerceptionPositionError::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_PerceptionPositionError_predicted_position(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PerceptionPositionError msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_tool::msg::PerceptionPositionError>()
{
  return dexbot_interfaces_tool::msg::builder::Init_PerceptionPositionError_header();
}

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_POSITION_ERROR__BUILDER_HPP_
