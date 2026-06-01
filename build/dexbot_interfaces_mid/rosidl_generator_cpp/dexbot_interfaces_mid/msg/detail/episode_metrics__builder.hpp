// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_mid:msg/EpisodeMetrics.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__EPISODE_METRICS__BUILDER_HPP_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__EPISODE_METRICS__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_mid/msg/detail/episode_metrics__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_mid
{

namespace msg
{

namespace builder
{

class Init_EpisodeMetrics_fruit_class
{
public:
  explicit Init_EpisodeMetrics_fruit_class(::dexbot_interfaces_mid::msg::EpisodeMetrics & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_mid::msg::EpisodeMetrics fruit_class(::dexbot_interfaces_mid::msg::EpisodeMetrics::_fruit_class_type arg)
  {
    msg_.fruit_class = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::EpisodeMetrics msg_;
};

class Init_EpisodeMetrics_template_id
{
public:
  explicit Init_EpisodeMetrics_template_id(::dexbot_interfaces_mid::msg::EpisodeMetrics & msg)
  : msg_(msg)
  {}
  Init_EpisodeMetrics_fruit_class template_id(::dexbot_interfaces_mid::msg::EpisodeMetrics::_template_id_type arg)
  {
    msg_.template_id = std::move(arg);
    return Init_EpisodeMetrics_fruit_class(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::EpisodeMetrics msg_;
};

class Init_EpisodeMetrics_experiment_id
{
public:
  explicit Init_EpisodeMetrics_experiment_id(::dexbot_interfaces_mid::msg::EpisodeMetrics & msg)
  : msg_(msg)
  {}
  Init_EpisodeMetrics_template_id experiment_id(::dexbot_interfaces_mid::msg::EpisodeMetrics::_experiment_id_type arg)
  {
    msg_.experiment_id = std::move(arg);
    return Init_EpisodeMetrics_template_id(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::EpisodeMetrics msg_;
};

class Init_EpisodeMetrics_placement_error_rad
{
public:
  explicit Init_EpisodeMetrics_placement_error_rad(::dexbot_interfaces_mid::msg::EpisodeMetrics & msg)
  : msg_(msg)
  {}
  Init_EpisodeMetrics_experiment_id placement_error_rad(::dexbot_interfaces_mid::msg::EpisodeMetrics::_placement_error_rad_type arg)
  {
    msg_.placement_error_rad = std::move(arg);
    return Init_EpisodeMetrics_experiment_id(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::EpisodeMetrics msg_;
};

class Init_EpisodeMetrics_placement_error_m
{
public:
  explicit Init_EpisodeMetrics_placement_error_m(::dexbot_interfaces_mid::msg::EpisodeMetrics & msg)
  : msg_(msg)
  {}
  Init_EpisodeMetrics_placement_error_rad placement_error_m(::dexbot_interfaces_mid::msg::EpisodeMetrics::_placement_error_m_type arg)
  {
    msg_.placement_error_m = std::move(arg);
    return Init_EpisodeMetrics_placement_error_rad(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::EpisodeMetrics msg_;
};

class Init_EpisodeMetrics_peak_jerk
{
public:
  explicit Init_EpisodeMetrics_peak_jerk(::dexbot_interfaces_mid::msg::EpisodeMetrics & msg)
  : msg_(msg)
  {}
  Init_EpisodeMetrics_placement_error_m peak_jerk(::dexbot_interfaces_mid::msg::EpisodeMetrics::_peak_jerk_type arg)
  {
    msg_.peak_jerk = std::move(arg);
    return Init_EpisodeMetrics_placement_error_m(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::EpisodeMetrics msg_;
};

class Init_EpisodeMetrics_peak_force
{
public:
  explicit Init_EpisodeMetrics_peak_force(::dexbot_interfaces_mid::msg::EpisodeMetrics & msg)
  : msg_(msg)
  {}
  Init_EpisodeMetrics_peak_jerk peak_force(::dexbot_interfaces_mid::msg::EpisodeMetrics::_peak_force_type arg)
  {
    msg_.peak_force = std::move(arg);
    return Init_EpisodeMetrics_peak_jerk(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::EpisodeMetrics msg_;
};

class Init_EpisodeMetrics_execution_time_ms
{
public:
  explicit Init_EpisodeMetrics_execution_time_ms(::dexbot_interfaces_mid::msg::EpisodeMetrics & msg)
  : msg_(msg)
  {}
  Init_EpisodeMetrics_peak_force execution_time_ms(::dexbot_interfaces_mid::msg::EpisodeMetrics::_execution_time_ms_type arg)
  {
    msg_.execution_time_ms = std::move(arg);
    return Init_EpisodeMetrics_peak_force(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::EpisodeMetrics msg_;
};

class Init_EpisodeMetrics_failure_code
{
public:
  explicit Init_EpisodeMetrics_failure_code(::dexbot_interfaces_mid::msg::EpisodeMetrics & msg)
  : msg_(msg)
  {}
  Init_EpisodeMetrics_execution_time_ms failure_code(::dexbot_interfaces_mid::msg::EpisodeMetrics::_failure_code_type arg)
  {
    msg_.failure_code = std::move(arg);
    return Init_EpisodeMetrics_execution_time_ms(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::EpisodeMetrics msg_;
};

class Init_EpisodeMetrics_place_success
{
public:
  explicit Init_EpisodeMetrics_place_success(::dexbot_interfaces_mid::msg::EpisodeMetrics & msg)
  : msg_(msg)
  {}
  Init_EpisodeMetrics_failure_code place_success(::dexbot_interfaces_mid::msg::EpisodeMetrics::_place_success_type arg)
  {
    msg_.place_success = std::move(arg);
    return Init_EpisodeMetrics_failure_code(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::EpisodeMetrics msg_;
};

class Init_EpisodeMetrics_pick_success
{
public:
  explicit Init_EpisodeMetrics_pick_success(::dexbot_interfaces_mid::msg::EpisodeMetrics & msg)
  : msg_(msg)
  {}
  Init_EpisodeMetrics_place_success pick_success(::dexbot_interfaces_mid::msg::EpisodeMetrics::_pick_success_type arg)
  {
    msg_.pick_success = std::move(arg);
    return Init_EpisodeMetrics_place_success(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::EpisodeMetrics msg_;
};

class Init_EpisodeMetrics_header
{
public:
  Init_EpisodeMetrics_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_EpisodeMetrics_pick_success header(::dexbot_interfaces_mid::msg::EpisodeMetrics::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_EpisodeMetrics_pick_success(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::EpisodeMetrics msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_mid::msg::EpisodeMetrics>()
{
  return dexbot_interfaces_mid::msg::builder::Init_EpisodeMetrics_header();
}

}  // namespace dexbot_interfaces_mid

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__EPISODE_METRICS__BUILDER_HPP_
