// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_tool:msg/GraspSuccessRate.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__GRASP_SUCCESS_RATE__BUILDER_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__GRASP_SUCCESS_RATE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_tool/msg/detail/grasp_success_rate__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_tool
{

namespace msg
{

namespace builder
{

class Init_GraspSuccessRate_end_time
{
public:
  explicit Init_GraspSuccessRate_end_time(::dexbot_interfaces_tool::msg::GraspSuccessRate & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_tool::msg::GraspSuccessRate end_time(::dexbot_interfaces_tool::msg::GraspSuccessRate::_end_time_type arg)
  {
    msg_.end_time = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::GraspSuccessRate msg_;
};

class Init_GraspSuccessRate_start_time
{
public:
  explicit Init_GraspSuccessRate_start_time(::dexbot_interfaces_tool::msg::GraspSuccessRate & msg)
  : msg_(msg)
  {}
  Init_GraspSuccessRate_end_time start_time(::dexbot_interfaces_tool::msg::GraspSuccessRate::_start_time_type arg)
  {
    msg_.start_time = std::move(arg);
    return Init_GraspSuccessRate_end_time(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::GraspSuccessRate msg_;
};

class Init_GraspSuccessRate_success_rate
{
public:
  explicit Init_GraspSuccessRate_success_rate(::dexbot_interfaces_tool::msg::GraspSuccessRate & msg)
  : msg_(msg)
  {}
  Init_GraspSuccessRate_start_time success_rate(::dexbot_interfaces_tool::msg::GraspSuccessRate::_success_rate_type arg)
  {
    msg_.success_rate = std::move(arg);
    return Init_GraspSuccessRate_start_time(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::GraspSuccessRate msg_;
};

class Init_GraspSuccessRate_placement_errors
{
public:
  explicit Init_GraspSuccessRate_placement_errors(::dexbot_interfaces_tool::msg::GraspSuccessRate & msg)
  : msg_(msg)
  {}
  Init_GraspSuccessRate_success_rate placement_errors(::dexbot_interfaces_tool::msg::GraspSuccessRate::_placement_errors_type arg)
  {
    msg_.placement_errors = std::move(arg);
    return Init_GraspSuccessRate_success_rate(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::GraspSuccessRate msg_;
};

class Init_GraspSuccessRate_damages
{
public:
  explicit Init_GraspSuccessRate_damages(::dexbot_interfaces_tool::msg::GraspSuccessRate & msg)
  : msg_(msg)
  {}
  Init_GraspSuccessRate_placement_errors damages(::dexbot_interfaces_tool::msg::GraspSuccessRate::_damages_type arg)
  {
    msg_.damages = std::move(arg);
    return Init_GraspSuccessRate_placement_errors(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::GraspSuccessRate msg_;
};

class Init_GraspSuccessRate_drops
{
public:
  explicit Init_GraspSuccessRate_drops(::dexbot_interfaces_tool::msg::GraspSuccessRate & msg)
  : msg_(msg)
  {}
  Init_GraspSuccessRate_damages drops(::dexbot_interfaces_tool::msg::GraspSuccessRate::_drops_type arg)
  {
    msg_.drops = std::move(arg);
    return Init_GraspSuccessRate_damages(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::GraspSuccessRate msg_;
};

class Init_GraspSuccessRate_missed_grasps
{
public:
  explicit Init_GraspSuccessRate_missed_grasps(::dexbot_interfaces_tool::msg::GraspSuccessRate & msg)
  : msg_(msg)
  {}
  Init_GraspSuccessRate_drops missed_grasps(::dexbot_interfaces_tool::msg::GraspSuccessRate::_missed_grasps_type arg)
  {
    msg_.missed_grasps = std::move(arg);
    return Init_GraspSuccessRate_drops(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::GraspSuccessRate msg_;
};

class Init_GraspSuccessRate_failed_grasps
{
public:
  explicit Init_GraspSuccessRate_failed_grasps(::dexbot_interfaces_tool::msg::GraspSuccessRate & msg)
  : msg_(msg)
  {}
  Init_GraspSuccessRate_missed_grasps failed_grasps(::dexbot_interfaces_tool::msg::GraspSuccessRate::_failed_grasps_type arg)
  {
    msg_.failed_grasps = std::move(arg);
    return Init_GraspSuccessRate_missed_grasps(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::GraspSuccessRate msg_;
};

class Init_GraspSuccessRate_successful_grasps
{
public:
  explicit Init_GraspSuccessRate_successful_grasps(::dexbot_interfaces_tool::msg::GraspSuccessRate & msg)
  : msg_(msg)
  {}
  Init_GraspSuccessRate_failed_grasps successful_grasps(::dexbot_interfaces_tool::msg::GraspSuccessRate::_successful_grasps_type arg)
  {
    msg_.successful_grasps = std::move(arg);
    return Init_GraspSuccessRate_failed_grasps(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::GraspSuccessRate msg_;
};

class Init_GraspSuccessRate_total_attempts
{
public:
  explicit Init_GraspSuccessRate_total_attempts(::dexbot_interfaces_tool::msg::GraspSuccessRate & msg)
  : msg_(msg)
  {}
  Init_GraspSuccessRate_successful_grasps total_attempts(::dexbot_interfaces_tool::msg::GraspSuccessRate::_total_attempts_type arg)
  {
    msg_.total_attempts = std::move(arg);
    return Init_GraspSuccessRate_successful_grasps(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::GraspSuccessRate msg_;
};

class Init_GraspSuccessRate_header
{
public:
  Init_GraspSuccessRate_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_GraspSuccessRate_total_attempts header(::dexbot_interfaces_tool::msg::GraspSuccessRate::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_GraspSuccessRate_total_attempts(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::GraspSuccessRate msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_tool::msg::GraspSuccessRate>()
{
  return dexbot_interfaces_tool::msg::builder::Init_GraspSuccessRate_header();
}

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__GRASP_SUCCESS_RATE__BUILDER_HPP_
