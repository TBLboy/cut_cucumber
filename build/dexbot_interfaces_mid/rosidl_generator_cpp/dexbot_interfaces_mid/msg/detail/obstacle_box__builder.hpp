// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_mid:msg/ObstacleBox.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__OBSTACLE_BOX__BUILDER_HPP_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__OBSTACLE_BOX__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_mid/msg/detail/obstacle_box__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_mid
{

namespace msg
{

namespace builder
{

class Init_ObstacleBox_max_z_m
{
public:
  explicit Init_ObstacleBox_max_z_m(::dexbot_interfaces_mid::msg::ObstacleBox & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_mid::msg::ObstacleBox max_z_m(::dexbot_interfaces_mid::msg::ObstacleBox::_max_z_m_type arg)
  {
    msg_.max_z_m = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObstacleBox msg_;
};

class Init_ObstacleBox_min_z_m
{
public:
  explicit Init_ObstacleBox_min_z_m(::dexbot_interfaces_mid::msg::ObstacleBox & msg)
  : msg_(msg)
  {}
  Init_ObstacleBox_max_z_m min_z_m(::dexbot_interfaces_mid::msg::ObstacleBox::_min_z_m_type arg)
  {
    msg_.min_z_m = std::move(arg);
    return Init_ObstacleBox_max_z_m(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObstacleBox msg_;
};

class Init_ObstacleBox_max_y_m
{
public:
  explicit Init_ObstacleBox_max_y_m(::dexbot_interfaces_mid::msg::ObstacleBox & msg)
  : msg_(msg)
  {}
  Init_ObstacleBox_min_z_m max_y_m(::dexbot_interfaces_mid::msg::ObstacleBox::_max_y_m_type arg)
  {
    msg_.max_y_m = std::move(arg);
    return Init_ObstacleBox_min_z_m(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObstacleBox msg_;
};

class Init_ObstacleBox_min_y_m
{
public:
  explicit Init_ObstacleBox_min_y_m(::dexbot_interfaces_mid::msg::ObstacleBox & msg)
  : msg_(msg)
  {}
  Init_ObstacleBox_max_y_m min_y_m(::dexbot_interfaces_mid::msg::ObstacleBox::_min_y_m_type arg)
  {
    msg_.min_y_m = std::move(arg);
    return Init_ObstacleBox_max_y_m(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObstacleBox msg_;
};

class Init_ObstacleBox_max_x_m
{
public:
  explicit Init_ObstacleBox_max_x_m(::dexbot_interfaces_mid::msg::ObstacleBox & msg)
  : msg_(msg)
  {}
  Init_ObstacleBox_min_y_m max_x_m(::dexbot_interfaces_mid::msg::ObstacleBox::_max_x_m_type arg)
  {
    msg_.max_x_m = std::move(arg);
    return Init_ObstacleBox_min_y_m(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObstacleBox msg_;
};

class Init_ObstacleBox_min_x_m
{
public:
  explicit Init_ObstacleBox_min_x_m(::dexbot_interfaces_mid::msg::ObstacleBox & msg)
  : msg_(msg)
  {}
  Init_ObstacleBox_max_x_m min_x_m(::dexbot_interfaces_mid::msg::ObstacleBox::_min_x_m_type arg)
  {
    msg_.min_x_m = std::move(arg);
    return Init_ObstacleBox_max_x_m(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObstacleBox msg_;
};

class Init_ObstacleBox_valid
{
public:
  explicit Init_ObstacleBox_valid(::dexbot_interfaces_mid::msg::ObstacleBox & msg)
  : msg_(msg)
  {}
  Init_ObstacleBox_min_x_m valid(::dexbot_interfaces_mid::msg::ObstacleBox::_valid_type arg)
  {
    msg_.valid = std::move(arg);
    return Init_ObstacleBox_min_x_m(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObstacleBox msg_;
};

class Init_ObstacleBox_header
{
public:
  Init_ObstacleBox_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ObstacleBox_valid header(::dexbot_interfaces_mid::msg::ObstacleBox::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_ObstacleBox_valid(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObstacleBox msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_mid::msg::ObstacleBox>()
{
  return dexbot_interfaces_mid::msg::builder::Init_ObstacleBox_header();
}

}  // namespace dexbot_interfaces_mid

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__OBSTACLE_BOX__BUILDER_HPP_
