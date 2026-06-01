// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_tool:msg/EndToEndTime.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__END_TO_END_TIME__BUILDER_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__END_TO_END_TIME__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_tool/msg/detail/end_to_end_time__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_tool
{

namespace msg
{

namespace builder
{

class Init_EndToEndTime_placement_time_s
{
public:
  explicit Init_EndToEndTime_placement_time_s(::dexbot_interfaces_tool::msg::EndToEndTime & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_tool::msg::EndToEndTime placement_time_s(::dexbot_interfaces_tool::msg::EndToEndTime::_placement_time_s_type arg)
  {
    msg_.placement_time_s = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::EndToEndTime msg_;
};

class Init_EndToEndTime_execution_time_s_detail
{
public:
  explicit Init_EndToEndTime_execution_time_s_detail(::dexbot_interfaces_tool::msg::EndToEndTime & msg)
  : msg_(msg)
  {}
  Init_EndToEndTime_placement_time_s execution_time_s_detail(::dexbot_interfaces_tool::msg::EndToEndTime::_execution_time_s_detail_type arg)
  {
    msg_.execution_time_s_detail = std::move(arg);
    return Init_EndToEndTime_placement_time_s(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::EndToEndTime msg_;
};

class Init_EndToEndTime_planning_time_s
{
public:
  explicit Init_EndToEndTime_planning_time_s(::dexbot_interfaces_tool::msg::EndToEndTime & msg)
  : msg_(msg)
  {}
  Init_EndToEndTime_execution_time_s_detail planning_time_s(::dexbot_interfaces_tool::msg::EndToEndTime::_planning_time_s_type arg)
  {
    msg_.planning_time_s = std::move(arg);
    return Init_EndToEndTime_execution_time_s_detail(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::EndToEndTime msg_;
};

class Init_EndToEndTime_perception_time_s
{
public:
  explicit Init_EndToEndTime_perception_time_s(::dexbot_interfaces_tool::msg::EndToEndTime & msg)
  : msg_(msg)
  {}
  Init_EndToEndTime_planning_time_s perception_time_s(::dexbot_interfaces_tool::msg::EndToEndTime::_perception_time_s_type arg)
  {
    msg_.perception_time_s = std::move(arg);
    return Init_EndToEndTime_planning_time_s(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::EndToEndTime msg_;
};

class Init_EndToEndTime_task_id
{
public:
  explicit Init_EndToEndTime_task_id(::dexbot_interfaces_tool::msg::EndToEndTime & msg)
  : msg_(msg)
  {}
  Init_EndToEndTime_perception_time_s task_id(::dexbot_interfaces_tool::msg::EndToEndTime::_task_id_type arg)
  {
    msg_.task_id = std::move(arg);
    return Init_EndToEndTime_perception_time_s(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::EndToEndTime msg_;
};

class Init_EndToEndTime_execution_time_s
{
public:
  explicit Init_EndToEndTime_execution_time_s(::dexbot_interfaces_tool::msg::EndToEndTime & msg)
  : msg_(msg)
  {}
  Init_EndToEndTime_task_id execution_time_s(::dexbot_interfaces_tool::msg::EndToEndTime::_execution_time_s_type arg)
  {
    msg_.execution_time_s = std::move(arg);
    return Init_EndToEndTime_task_id(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::EndToEndTime msg_;
};

class Init_EndToEndTime_ready_for_next_time_ns
{
public:
  explicit Init_EndToEndTime_ready_for_next_time_ns(::dexbot_interfaces_tool::msg::EndToEndTime & msg)
  : msg_(msg)
  {}
  Init_EndToEndTime_execution_time_s ready_for_next_time_ns(::dexbot_interfaces_tool::msg::EndToEndTime::_ready_for_next_time_ns_type arg)
  {
    msg_.ready_for_next_time_ns = std::move(arg);
    return Init_EndToEndTime_execution_time_s(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::EndToEndTime msg_;
};

class Init_EndToEndTime_command_received_time_ns
{
public:
  explicit Init_EndToEndTime_command_received_time_ns(::dexbot_interfaces_tool::msg::EndToEndTime & msg)
  : msg_(msg)
  {}
  Init_EndToEndTime_ready_for_next_time_ns command_received_time_ns(::dexbot_interfaces_tool::msg::EndToEndTime::_command_received_time_ns_type arg)
  {
    msg_.command_received_time_ns = std::move(arg);
    return Init_EndToEndTime_ready_for_next_time_ns(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::EndToEndTime msg_;
};

class Init_EndToEndTime_header
{
public:
  Init_EndToEndTime_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_EndToEndTime_command_received_time_ns header(::dexbot_interfaces_tool::msg::EndToEndTime::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_EndToEndTime_command_received_time_ns(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::EndToEndTime msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_tool::msg::EndToEndTime>()
{
  return dexbot_interfaces_tool::msg::builder::Init_EndToEndTime_header();
}

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__END_TO_END_TIME__BUILDER_HPP_
