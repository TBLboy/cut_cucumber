// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_tool:msg/TrajectorySmoothness.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TRAJECTORY_SMOOTHNESS__BUILDER_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TRAJECTORY_SMOOTHNESS__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_tool/msg/detail/trajectory_smoothness__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_tool
{

namespace msg
{

namespace builder
{

class Init_TrajectorySmoothness_mean_jerk
{
public:
  explicit Init_TrajectorySmoothness_mean_jerk(::dexbot_interfaces_tool::msg::TrajectorySmoothness & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_tool::msg::TrajectorySmoothness mean_jerk(::dexbot_interfaces_tool::msg::TrajectorySmoothness::_mean_jerk_type arg)
  {
    msg_.mean_jerk = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TrajectorySmoothness msg_;
};

class Init_TrajectorySmoothness_max_jerk
{
public:
  explicit Init_TrajectorySmoothness_max_jerk(::dexbot_interfaces_tool::msg::TrajectorySmoothness & msg)
  : msg_(msg)
  {}
  Init_TrajectorySmoothness_mean_jerk max_jerk(::dexbot_interfaces_tool::msg::TrajectorySmoothness::_max_jerk_type arg)
  {
    msg_.max_jerk = std::move(arg);
    return Init_TrajectorySmoothness_mean_jerk(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TrajectorySmoothness msg_;
};

class Init_TrajectorySmoothness_trajectory_id
{
public:
  explicit Init_TrajectorySmoothness_trajectory_id(::dexbot_interfaces_tool::msg::TrajectorySmoothness & msg)
  : msg_(msg)
  {}
  Init_TrajectorySmoothness_max_jerk trajectory_id(::dexbot_interfaces_tool::msg::TrajectorySmoothness::_trajectory_id_type arg)
  {
    msg_.trajectory_id = std::move(arg);
    return Init_TrajectorySmoothness_max_jerk(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TrajectorySmoothness msg_;
};

class Init_TrajectorySmoothness_sampling_interval_s
{
public:
  explicit Init_TrajectorySmoothness_sampling_interval_s(::dexbot_interfaces_tool::msg::TrajectorySmoothness & msg)
  : msg_(msg)
  {}
  Init_TrajectorySmoothness_trajectory_id sampling_interval_s(::dexbot_interfaces_tool::msg::TrajectorySmoothness::_sampling_interval_s_type arg)
  {
    msg_.sampling_interval_s = std::move(arg);
    return Init_TrajectorySmoothness_trajectory_id(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TrajectorySmoothness msg_;
};

class Init_TrajectorySmoothness_num_samples
{
public:
  explicit Init_TrajectorySmoothness_num_samples(::dexbot_interfaces_tool::msg::TrajectorySmoothness & msg)
  : msg_(msg)
  {}
  Init_TrajectorySmoothness_sampling_interval_s num_samples(::dexbot_interfaces_tool::msg::TrajectorySmoothness::_num_samples_type arg)
  {
    msg_.num_samples = std::move(arg);
    return Init_TrajectorySmoothness_sampling_interval_s(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TrajectorySmoothness msg_;
};

class Init_TrajectorySmoothness_jerk_rms
{
public:
  explicit Init_TrajectorySmoothness_jerk_rms(::dexbot_interfaces_tool::msg::TrajectorySmoothness & msg)
  : msg_(msg)
  {}
  Init_TrajectorySmoothness_num_samples jerk_rms(::dexbot_interfaces_tool::msg::TrajectorySmoothness::_jerk_rms_type arg)
  {
    msg_.jerk_rms = std::move(arg);
    return Init_TrajectorySmoothness_num_samples(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TrajectorySmoothness msg_;
};

class Init_TrajectorySmoothness_header
{
public:
  Init_TrajectorySmoothness_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_TrajectorySmoothness_jerk_rms header(::dexbot_interfaces_tool::msg::TrajectorySmoothness::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_TrajectorySmoothness_jerk_rms(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::TrajectorySmoothness msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_tool::msg::TrajectorySmoothness>()
{
  return dexbot_interfaces_tool::msg::builder::Init_TrajectorySmoothness_header();
}

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TRAJECTORY_SMOOTHNESS__BUILDER_HPP_
