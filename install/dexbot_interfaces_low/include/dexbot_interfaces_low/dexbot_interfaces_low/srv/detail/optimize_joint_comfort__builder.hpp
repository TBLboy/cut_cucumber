// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_low:srv/OptimizeJointComfort.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__OPTIMIZE_JOINT_COMFORT__BUILDER_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__OPTIMIZE_JOINT_COMFORT__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_OptimizeJointComfort_Request_move
{
public:
  explicit Init_OptimizeJointComfort_Request_move(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Request move(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request::_move_type arg)
  {
    msg_.move = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Request msg_;
};

class Init_OptimizeJointComfort_Request_zone_mm
{
public:
  explicit Init_OptimizeJointComfort_Request_zone_mm(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request & msg)
  : msg_(msg)
  {}
  Init_OptimizeJointComfort_Request_move zone_mm(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request::_zone_mm_type arg)
  {
    msg_.zone_mm = std::move(arg);
    return Init_OptimizeJointComfort_Request_move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Request msg_;
};

class Init_OptimizeJointComfort_Request_speed
{
public:
  explicit Init_OptimizeJointComfort_Request_speed(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request & msg)
  : msg_(msg)
  {}
  Init_OptimizeJointComfort_Request_zone_mm speed(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request::_speed_type arg)
  {
    msg_.speed = std::move(arg);
    return Init_OptimizeJointComfort_Request_zone_mm(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Request msg_;
};

class Init_OptimizeJointComfort_Request_pose_tolerance_rad
{
public:
  explicit Init_OptimizeJointComfort_Request_pose_tolerance_rad(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request & msg)
  : msg_(msg)
  {}
  Init_OptimizeJointComfort_Request_speed pose_tolerance_rad(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request::_pose_tolerance_rad_type arg)
  {
    msg_.pose_tolerance_rad = std::move(arg);
    return Init_OptimizeJointComfort_Request_speed(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Request msg_;
};

class Init_OptimizeJointComfort_Request_pose_tolerance_m
{
public:
  explicit Init_OptimizeJointComfort_Request_pose_tolerance_m(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request & msg)
  : msg_(msg)
  {}
  Init_OptimizeJointComfort_Request_pose_tolerance_rad pose_tolerance_m(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request::_pose_tolerance_m_type arg)
  {
    msg_.pose_tolerance_m = std::move(arg);
    return Init_OptimizeJointComfort_Request_pose_tolerance_rad(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Request msg_;
};

class Init_OptimizeJointComfort_Request_weight_smooth
{
public:
  explicit Init_OptimizeJointComfort_Request_weight_smooth(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request & msg)
  : msg_(msg)
  {}
  Init_OptimizeJointComfort_Request_pose_tolerance_m weight_smooth(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request::_weight_smooth_type arg)
  {
    msg_.weight_smooth = std::move(arg);
    return Init_OptimizeJointComfort_Request_pose_tolerance_m(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Request msg_;
};

class Init_OptimizeJointComfort_Request_weight_mid
{
public:
  explicit Init_OptimizeJointComfort_Request_weight_mid(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request & msg)
  : msg_(msg)
  {}
  Init_OptimizeJointComfort_Request_weight_smooth weight_mid(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request::_weight_mid_type arg)
  {
    msg_.weight_mid = std::move(arg);
    return Init_OptimizeJointComfort_Request_weight_smooth(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Request msg_;
};

class Init_OptimizeJointComfort_Request_weight_limit
{
public:
  explicit Init_OptimizeJointComfort_Request_weight_limit(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request & msg)
  : msg_(msg)
  {}
  Init_OptimizeJointComfort_Request_weight_mid weight_limit(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request::_weight_limit_type arg)
  {
    msg_.weight_limit = std::move(arg);
    return Init_OptimizeJointComfort_Request_weight_mid(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Request msg_;
};

class Init_OptimizeJointComfort_Request_learning_rate
{
public:
  explicit Init_OptimizeJointComfort_Request_learning_rate(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request & msg)
  : msg_(msg)
  {}
  Init_OptimizeJointComfort_Request_weight_limit learning_rate(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request::_learning_rate_type arg)
  {
    msg_.learning_rate = std::move(arg);
    return Init_OptimizeJointComfort_Request_weight_limit(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Request msg_;
};

class Init_OptimizeJointComfort_Request_max_iterations
{
public:
  explicit Init_OptimizeJointComfort_Request_max_iterations(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request & msg)
  : msg_(msg)
  {}
  Init_OptimizeJointComfort_Request_learning_rate max_iterations(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request::_max_iterations_type arg)
  {
    msg_.max_iterations = std::move(arg);
    return Init_OptimizeJointComfort_Request_learning_rate(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Request msg_;
};

class Init_OptimizeJointComfort_Request_margins_deg
{
public:
  Init_OptimizeJointComfort_Request_margins_deg()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_OptimizeJointComfort_Request_max_iterations margins_deg(::dexbot_interfaces_low::srv::OptimizeJointComfort_Request::_margins_deg_type arg)
  {
    msg_.margins_deg = std::move(arg);
    return Init_OptimizeJointComfort_Request_max_iterations(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::OptimizeJointComfort_Request>()
{
  return dexbot_interfaces_low::srv::builder::Init_OptimizeJointComfort_Request_margins_deg();
}

}  // namespace dexbot_interfaces_low


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_OptimizeJointComfort_Response_iterations
{
public:
  explicit Init_OptimizeJointComfort_Response_iterations(::dexbot_interfaces_low::srv::OptimizeJointComfort_Response & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Response iterations(::dexbot_interfaces_low::srv::OptimizeJointComfort_Response::_iterations_type arg)
  {
    msg_.iterations = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Response msg_;
};

class Init_OptimizeJointComfort_Response_all_satisfied
{
public:
  explicit Init_OptimizeJointComfort_Response_all_satisfied(::dexbot_interfaces_low::srv::OptimizeJointComfort_Response & msg)
  : msg_(msg)
  {}
  Init_OptimizeJointComfort_Response_iterations all_satisfied(::dexbot_interfaces_low::srv::OptimizeJointComfort_Response::_all_satisfied_type arg)
  {
    msg_.all_satisfied = std::move(arg);
    return Init_OptimizeJointComfort_Response_iterations(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Response msg_;
};

class Init_OptimizeJointComfort_Response_min_distance_after_deg
{
public:
  explicit Init_OptimizeJointComfort_Response_min_distance_after_deg(::dexbot_interfaces_low::srv::OptimizeJointComfort_Response & msg)
  : msg_(msg)
  {}
  Init_OptimizeJointComfort_Response_all_satisfied min_distance_after_deg(::dexbot_interfaces_low::srv::OptimizeJointComfort_Response::_min_distance_after_deg_type arg)
  {
    msg_.min_distance_after_deg = std::move(arg);
    return Init_OptimizeJointComfort_Response_all_satisfied(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Response msg_;
};

class Init_OptimizeJointComfort_Response_min_distance_before_deg
{
public:
  explicit Init_OptimizeJointComfort_Response_min_distance_before_deg(::dexbot_interfaces_low::srv::OptimizeJointComfort_Response & msg)
  : msg_(msg)
  {}
  Init_OptimizeJointComfort_Response_min_distance_after_deg min_distance_before_deg(::dexbot_interfaces_low::srv::OptimizeJointComfort_Response::_min_distance_before_deg_type arg)
  {
    msg_.min_distance_before_deg = std::move(arg);
    return Init_OptimizeJointComfort_Response_min_distance_after_deg(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Response msg_;
};

class Init_OptimizeJointComfort_Response_message
{
public:
  explicit Init_OptimizeJointComfort_Response_message(::dexbot_interfaces_low::srv::OptimizeJointComfort_Response & msg)
  : msg_(msg)
  {}
  Init_OptimizeJointComfort_Response_min_distance_before_deg message(::dexbot_interfaces_low::srv::OptimizeJointComfort_Response::_message_type arg)
  {
    msg_.message = std::move(arg);
    return Init_OptimizeJointComfort_Response_min_distance_before_deg(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Response msg_;
};

class Init_OptimizeJointComfort_Response_success
{
public:
  Init_OptimizeJointComfort_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_OptimizeJointComfort_Response_message success(::dexbot_interfaces_low::srv::OptimizeJointComfort_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_OptimizeJointComfort_Response_message(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::OptimizeJointComfort_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::OptimizeJointComfort_Response>()
{
  return dexbot_interfaces_low::srv::builder::Init_OptimizeJointComfort_Response_success();
}

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__OPTIMIZE_JOINT_COMFORT__BUILDER_HPP_
