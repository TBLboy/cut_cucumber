// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_mid:msg/GraspResult.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_RESULT__BUILDER_HPP_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_RESULT__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_mid/msg/detail/grasp_result__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_mid
{

namespace msg
{

namespace builder
{

class Init_GraspResult_object_id
{
public:
  explicit Init_GraspResult_object_id(::dexbot_interfaces_mid::msg::GraspResult & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_mid::msg::GraspResult object_id(::dexbot_interfaces_mid::msg::GraspResult::_object_id_type arg)
  {
    msg_.object_id = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspResult msg_;
};

class Init_GraspResult_task_id
{
public:
  explicit Init_GraspResult_task_id(::dexbot_interfaces_mid::msg::GraspResult & msg)
  : msg_(msg)
  {}
  Init_GraspResult_object_id task_id(::dexbot_interfaces_mid::msg::GraspResult::_task_id_type arg)
  {
    msg_.task_id = std::move(arg);
    return Init_GraspResult_object_id(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspResult msg_;
};

class Init_GraspResult_actual_pose
{
public:
  explicit Init_GraspResult_actual_pose(::dexbot_interfaces_mid::msg::GraspResult & msg)
  : msg_(msg)
  {}
  Init_GraspResult_task_id actual_pose(::dexbot_interfaces_mid::msg::GraspResult::_actual_pose_type arg)
  {
    msg_.actual_pose = std::move(arg);
    return Init_GraspResult_task_id(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspResult msg_;
};

class Init_GraspResult_target_pose
{
public:
  explicit Init_GraspResult_target_pose(::dexbot_interfaces_mid::msg::GraspResult & msg)
  : msg_(msg)
  {}
  Init_GraspResult_actual_pose target_pose(::dexbot_interfaces_mid::msg::GraspResult::_target_pose_type arg)
  {
    msg_.target_pose = std::move(arg);
    return Init_GraspResult_actual_pose(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspResult msg_;
};

class Init_GraspResult_end_time
{
public:
  explicit Init_GraspResult_end_time(::dexbot_interfaces_mid::msg::GraspResult & msg)
  : msg_(msg)
  {}
  Init_GraspResult_target_pose end_time(::dexbot_interfaces_mid::msg::GraspResult::_end_time_type arg)
  {
    msg_.end_time = std::move(arg);
    return Init_GraspResult_target_pose(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspResult msg_;
};

class Init_GraspResult_start_time
{
public:
  explicit Init_GraspResult_start_time(::dexbot_interfaces_mid::msg::GraspResult & msg)
  : msg_(msg)
  {}
  Init_GraspResult_end_time start_time(::dexbot_interfaces_mid::msg::GraspResult::_start_time_type arg)
  {
    msg_.start_time = std::move(arg);
    return Init_GraspResult_end_time(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspResult msg_;
};

class Init_GraspResult_failure_type
{
public:
  explicit Init_GraspResult_failure_type(::dexbot_interfaces_mid::msg::GraspResult & msg)
  : msg_(msg)
  {}
  Init_GraspResult_start_time failure_type(::dexbot_interfaces_mid::msg::GraspResult::_failure_type_type arg)
  {
    msg_.failure_type = std::move(arg);
    return Init_GraspResult_start_time(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspResult msg_;
};

class Init_GraspResult_success
{
public:
  explicit Init_GraspResult_success(::dexbot_interfaces_mid::msg::GraspResult & msg)
  : msg_(msg)
  {}
  Init_GraspResult_failure_type success(::dexbot_interfaces_mid::msg::GraspResult::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_GraspResult_failure_type(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspResult msg_;
};

class Init_GraspResult_header
{
public:
  Init_GraspResult_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_GraspResult_success header(::dexbot_interfaces_mid::msg::GraspResult::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_GraspResult_success(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspResult msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_mid::msg::GraspResult>()
{
  return dexbot_interfaces_mid::msg::builder::Init_GraspResult_header();
}

}  // namespace dexbot_interfaces_mid

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_RESULT__BUILDER_HPP_
