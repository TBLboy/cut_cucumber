// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_low:srv/HandGetSnapshot.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_GET_SNAPSHOT__BUILDER_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_GET_SNAPSHOT__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_low/srv/detail/hand_get_snapshot__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_low
{

namespace srv
{


}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::HandGetSnapshot_Request>()
{
  return ::dexbot_interfaces_low::srv::HandGetSnapshot_Request(rosidl_runtime_cpp::MessageInitialization::ZERO);
}

}  // namespace dexbot_interfaces_low


namespace dexbot_interfaces_low
{

namespace srv
{

namespace builder
{

class Init_HandGetSnapshot_Response_force_pinky_u8
{
public:
  explicit Init_HandGetSnapshot_Response_force_pinky_u8(::dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response force_pinky_u8(::dexbot_interfaces_low::srv::HandGetSnapshot_Response::_force_pinky_u8_type arg)
  {
    msg_.force_pinky_u8 = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response msg_;
};

class Init_HandGetSnapshot_Response_force_ring_u8
{
public:
  explicit Init_HandGetSnapshot_Response_force_ring_u8(::dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg)
  : msg_(msg)
  {}
  Init_HandGetSnapshot_Response_force_pinky_u8 force_ring_u8(::dexbot_interfaces_low::srv::HandGetSnapshot_Response::_force_ring_u8_type arg)
  {
    msg_.force_ring_u8 = std::move(arg);
    return Init_HandGetSnapshot_Response_force_pinky_u8(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response msg_;
};

class Init_HandGetSnapshot_Response_force_middle_u8
{
public:
  explicit Init_HandGetSnapshot_Response_force_middle_u8(::dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg)
  : msg_(msg)
  {}
  Init_HandGetSnapshot_Response_force_ring_u8 force_middle_u8(::dexbot_interfaces_low::srv::HandGetSnapshot_Response::_force_middle_u8_type arg)
  {
    msg_.force_middle_u8 = std::move(arg);
    return Init_HandGetSnapshot_Response_force_ring_u8(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response msg_;
};

class Init_HandGetSnapshot_Response_force_index_u8
{
public:
  explicit Init_HandGetSnapshot_Response_force_index_u8(::dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg)
  : msg_(msg)
  {}
  Init_HandGetSnapshot_Response_force_middle_u8 force_index_u8(::dexbot_interfaces_low::srv::HandGetSnapshot_Response::_force_index_u8_type arg)
  {
    msg_.force_index_u8 = std::move(arg);
    return Init_HandGetSnapshot_Response_force_middle_u8(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response msg_;
};

class Init_HandGetSnapshot_Response_force_thumb_u8
{
public:
  explicit Init_HandGetSnapshot_Response_force_thumb_u8(::dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg)
  : msg_(msg)
  {}
  Init_HandGetSnapshot_Response_force_index_u8 force_thumb_u8(::dexbot_interfaces_low::srv::HandGetSnapshot_Response::_force_thumb_u8_type arg)
  {
    msg_.force_thumb_u8 = std::move(arg);
    return Init_HandGetSnapshot_Response_force_index_u8(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response msg_;
};

class Init_HandGetSnapshot_Response_force_cols
{
public:
  explicit Init_HandGetSnapshot_Response_force_cols(::dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg)
  : msg_(msg)
  {}
  Init_HandGetSnapshot_Response_force_thumb_u8 force_cols(::dexbot_interfaces_low::srv::HandGetSnapshot_Response::_force_cols_type arg)
  {
    msg_.force_cols = std::move(arg);
    return Init_HandGetSnapshot_Response_force_thumb_u8(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response msg_;
};

class Init_HandGetSnapshot_Response_force_rows
{
public:
  explicit Init_HandGetSnapshot_Response_force_rows(::dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg)
  : msg_(msg)
  {}
  Init_HandGetSnapshot_Response_force_cols force_rows(::dexbot_interfaces_low::srv::HandGetSnapshot_Response::_force_rows_type arg)
  {
    msg_.force_rows = std::move(arg);
    return Init_HandGetSnapshot_Response_force_cols(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response msg_;
};

class Init_HandGetSnapshot_Response_torque_u8
{
public:
  explicit Init_HandGetSnapshot_Response_torque_u8(::dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg)
  : msg_(msg)
  {}
  Init_HandGetSnapshot_Response_force_rows torque_u8(::dexbot_interfaces_low::srv::HandGetSnapshot_Response::_torque_u8_type arg)
  {
    msg_.torque_u8 = std::move(arg);
    return Init_HandGetSnapshot_Response_force_rows(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response msg_;
};

class Init_HandGetSnapshot_Response_torque_pct
{
public:
  explicit Init_HandGetSnapshot_Response_torque_pct(::dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg)
  : msg_(msg)
  {}
  Init_HandGetSnapshot_Response_torque_u8 torque_pct(::dexbot_interfaces_low::srv::HandGetSnapshot_Response::_torque_pct_type arg)
  {
    msg_.torque_pct = std::move(arg);
    return Init_HandGetSnapshot_Response_torque_u8(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response msg_;
};

class Init_HandGetSnapshot_Response_speed_u8
{
public:
  explicit Init_HandGetSnapshot_Response_speed_u8(::dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg)
  : msg_(msg)
  {}
  Init_HandGetSnapshot_Response_torque_pct speed_u8(::dexbot_interfaces_low::srv::HandGetSnapshot_Response::_speed_u8_type arg)
  {
    msg_.speed_u8 = std::move(arg);
    return Init_HandGetSnapshot_Response_torque_pct(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response msg_;
};

class Init_HandGetSnapshot_Response_speed_pct
{
public:
  explicit Init_HandGetSnapshot_Response_speed_pct(::dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg)
  : msg_(msg)
  {}
  Init_HandGetSnapshot_Response_speed_u8 speed_pct(::dexbot_interfaces_low::srv::HandGetSnapshot_Response::_speed_pct_type arg)
  {
    msg_.speed_pct = std::move(arg);
    return Init_HandGetSnapshot_Response_speed_u8(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response msg_;
};

class Init_HandGetSnapshot_Response_angle_u8
{
public:
  explicit Init_HandGetSnapshot_Response_angle_u8(::dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg)
  : msg_(msg)
  {}
  Init_HandGetSnapshot_Response_speed_pct angle_u8(::dexbot_interfaces_low::srv::HandGetSnapshot_Response::_angle_u8_type arg)
  {
    msg_.angle_u8 = std::move(arg);
    return Init_HandGetSnapshot_Response_speed_pct(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response msg_;
};

class Init_HandGetSnapshot_Response_angle_pct
{
public:
  explicit Init_HandGetSnapshot_Response_angle_pct(::dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg)
  : msg_(msg)
  {}
  Init_HandGetSnapshot_Response_angle_u8 angle_pct(::dexbot_interfaces_low::srv::HandGetSnapshot_Response::_angle_pct_type arg)
  {
    msg_.angle_pct = std::move(arg);
    return Init_HandGetSnapshot_Response_angle_u8(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response msg_;
};

class Init_HandGetSnapshot_Response_side
{
public:
  explicit Init_HandGetSnapshot_Response_side(::dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg)
  : msg_(msg)
  {}
  Init_HandGetSnapshot_Response_angle_pct side(::dexbot_interfaces_low::srv::HandGetSnapshot_Response::_side_type arg)
  {
    msg_.side = std::move(arg);
    return Init_HandGetSnapshot_Response_angle_pct(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response msg_;
};

class Init_HandGetSnapshot_Response_model
{
public:
  explicit Init_HandGetSnapshot_Response_model(::dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg)
  : msg_(msg)
  {}
  Init_HandGetSnapshot_Response_side model(::dexbot_interfaces_low::srv::HandGetSnapshot_Response::_model_type arg)
  {
    msg_.model = std::move(arg);
    return Init_HandGetSnapshot_Response_side(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response msg_;
};

class Init_HandGetSnapshot_Response_timestamp
{
public:
  explicit Init_HandGetSnapshot_Response_timestamp(::dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg)
  : msg_(msg)
  {}
  Init_HandGetSnapshot_Response_model timestamp(::dexbot_interfaces_low::srv::HandGetSnapshot_Response::_timestamp_type arg)
  {
    msg_.timestamp = std::move(arg);
    return Init_HandGetSnapshot_Response_model(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response msg_;
};

class Init_HandGetSnapshot_Response_message
{
public:
  explicit Init_HandGetSnapshot_Response_message(::dexbot_interfaces_low::srv::HandGetSnapshot_Response & msg)
  : msg_(msg)
  {}
  Init_HandGetSnapshot_Response_timestamp message(::dexbot_interfaces_low::srv::HandGetSnapshot_Response::_message_type arg)
  {
    msg_.message = std::move(arg);
    return Init_HandGetSnapshot_Response_timestamp(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response msg_;
};

class Init_HandGetSnapshot_Response_success
{
public:
  Init_HandGetSnapshot_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_HandGetSnapshot_Response_message success(::dexbot_interfaces_low::srv::HandGetSnapshot_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_HandGetSnapshot_Response_message(msg_);
  }

private:
  ::dexbot_interfaces_low::srv::HandGetSnapshot_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_low::srv::HandGetSnapshot_Response>()
{
  return dexbot_interfaces_low::srv::builder::Init_HandGetSnapshot_Response_success();
}

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_GET_SNAPSHOT__BUILDER_HPP_
