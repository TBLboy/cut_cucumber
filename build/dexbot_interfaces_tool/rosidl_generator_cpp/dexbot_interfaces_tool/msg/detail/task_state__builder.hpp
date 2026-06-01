// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_tool:msg/TaskState.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TASK_STATE__BUILDER_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TASK_STATE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_tool/msg/detail/task_state__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_tool
{

namespace msg
{

namespace builder
{

class Init_TaskState_object_id
{
public:
  explicit Init_TaskState_object_id(::dexbot_interfaces_tool::msg::TaskState & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_tool::msg::TaskState object_id(::dexbot_interfaces_tool::msg::TaskState::_object_id_type arg)
  {
    msg_.object_id = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TaskState msg_;
};

class Init_TaskState_task_id
{
public:
  explicit Init_TaskState_task_id(::dexbot_interfaces_tool::msg::TaskState & msg)
  : msg_(msg)
  {}
  Init_TaskState_object_id task_id(::dexbot_interfaces_tool::msg::TaskState::_task_id_type arg)
  {
    msg_.task_id = std::move(arg);
    return Init_TaskState_object_id(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TaskState msg_;
};

class Init_TaskState_place_execution_duration
{
public:
  explicit Init_TaskState_place_execution_duration(::dexbot_interfaces_tool::msg::TaskState & msg)
  : msg_(msg)
  {}
  Init_TaskState_task_id place_execution_duration(::dexbot_interfaces_tool::msg::TaskState::_place_execution_duration_type arg)
  {
    msg_.place_execution_duration = std::move(arg);
    return Init_TaskState_task_id(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TaskState msg_;
};

class Init_TaskState_place_planning_duration
{
public:
  explicit Init_TaskState_place_planning_duration(::dexbot_interfaces_tool::msg::TaskState & msg)
  : msg_(msg)
  {}
  Init_TaskState_place_execution_duration place_planning_duration(::dexbot_interfaces_tool::msg::TaskState::_place_planning_duration_type arg)
  {
    msg_.place_planning_duration = std::move(arg);
    return Init_TaskState_place_execution_duration(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TaskState msg_;
};

class Init_TaskState_grasp_execution_duration
{
public:
  explicit Init_TaskState_grasp_execution_duration(::dexbot_interfaces_tool::msg::TaskState & msg)
  : msg_(msg)
  {}
  Init_TaskState_place_planning_duration grasp_execution_duration(::dexbot_interfaces_tool::msg::TaskState::_grasp_execution_duration_type arg)
  {
    msg_.grasp_execution_duration = std::move(arg);
    return Init_TaskState_place_planning_duration(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TaskState msg_;
};

class Init_TaskState_grasp_planning_duration
{
public:
  explicit Init_TaskState_grasp_planning_duration(::dexbot_interfaces_tool::msg::TaskState & msg)
  : msg_(msg)
  {}
  Init_TaskState_grasp_execution_duration grasp_planning_duration(::dexbot_interfaces_tool::msg::TaskState::_grasp_planning_duration_type arg)
  {
    msg_.grasp_planning_duration = std::move(arg);
    return Init_TaskState_grasp_execution_duration(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TaskState msg_;
};

class Init_TaskState_detection_duration
{
public:
  explicit Init_TaskState_detection_duration(::dexbot_interfaces_tool::msg::TaskState & msg)
  : msg_(msg)
  {}
  Init_TaskState_grasp_planning_duration detection_duration(::dexbot_interfaces_tool::msg::TaskState::_detection_duration_type arg)
  {
    msg_.detection_duration = std::move(arg);
    return Init_TaskState_grasp_planning_duration(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TaskState msg_;
};

class Init_TaskState_state_duration
{
public:
  explicit Init_TaskState_state_duration(::dexbot_interfaces_tool::msg::TaskState & msg)
  : msg_(msg)
  {}
  Init_TaskState_detection_duration state_duration(::dexbot_interfaces_tool::msg::TaskState::_state_duration_type arg)
  {
    msg_.state_duration = std::move(arg);
    return Init_TaskState_detection_duration(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TaskState msg_;
};

class Init_TaskState_state_entry_time
{
public:
  explicit Init_TaskState_state_entry_time(::dexbot_interfaces_tool::msg::TaskState & msg)
  : msg_(msg)
  {}
  Init_TaskState_state_duration state_entry_time(::dexbot_interfaces_tool::msg::TaskState::_state_entry_time_type arg)
  {
    msg_.state_entry_time = std::move(arg);
    return Init_TaskState_state_duration(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TaskState msg_;
};

class Init_TaskState_previous_state
{
public:
  explicit Init_TaskState_previous_state(::dexbot_interfaces_tool::msg::TaskState & msg)
  : msg_(msg)
  {}
  Init_TaskState_state_entry_time previous_state(::dexbot_interfaces_tool::msg::TaskState::_previous_state_type arg)
  {
    msg_.previous_state = std::move(arg);
    return Init_TaskState_state_entry_time(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TaskState msg_;
};

class Init_TaskState_state
{
public:
  explicit Init_TaskState_state(::dexbot_interfaces_tool::msg::TaskState & msg)
  : msg_(msg)
  {}
  Init_TaskState_previous_state state(::dexbot_interfaces_tool::msg::TaskState::_state_type arg)
  {
    msg_.state = std::move(arg);
    return Init_TaskState_previous_state(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TaskState msg_;
};

class Init_TaskState_header
{
public:
  Init_TaskState_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_TaskState_state header(::dexbot_interfaces_tool::msg::TaskState::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_TaskState_state(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TaskState msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_tool::msg::TaskState>()
{
  return dexbot_interfaces_tool::msg::builder::Init_TaskState_header();
}

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TASK_STATE__BUILDER_HPP_
