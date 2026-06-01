// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_tool:msg/FruitLossRate.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__FRUIT_LOSS_RATE__BUILDER_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__FRUIT_LOSS_RATE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_tool/msg/detail/fruit_loss_rate__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_tool
{

namespace msg
{

namespace builder
{

class Init_FruitLossRate_end_time
{
public:
  explicit Init_FruitLossRate_end_time(::dexbot_interfaces_tool::msg::FruitLossRate & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_tool::msg::FruitLossRate end_time(::dexbot_interfaces_tool::msg::FruitLossRate::_end_time_type arg)
  {
    msg_.end_time = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::FruitLossRate msg_;
};

class Init_FruitLossRate_start_time
{
public:
  explicit Init_FruitLossRate_start_time(::dexbot_interfaces_tool::msg::FruitLossRate & msg)
  : msg_(msg)
  {}
  Init_FruitLossRate_end_time start_time(::dexbot_interfaces_tool::msg::FruitLossRate::_start_time_type arg)
  {
    msg_.start_time = std::move(arg);
    return Init_FruitLossRate_end_time(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::FruitLossRate msg_;
};

class Init_FruitLossRate_loss_rate
{
public:
  explicit Init_FruitLossRate_loss_rate(::dexbot_interfaces_tool::msg::FruitLossRate & msg)
  : msg_(msg)
  {}
  Init_FruitLossRate_start_time loss_rate(::dexbot_interfaces_tool::msg::FruitLossRate::_loss_rate_type arg)
  {
    msg_.loss_rate = std::move(arg);
    return Init_FruitLossRate_start_time(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::FruitLossRate msg_;
};

class Init_FruitLossRate_dropped_fruits
{
public:
  explicit Init_FruitLossRate_dropped_fruits(::dexbot_interfaces_tool::msg::FruitLossRate & msg)
  : msg_(msg)
  {}
  Init_FruitLossRate_loss_rate dropped_fruits(::dexbot_interfaces_tool::msg::FruitLossRate::_dropped_fruits_type arg)
  {
    msg_.dropped_fruits = std::move(arg);
    return Init_FruitLossRate_loss_rate(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::FruitLossRate msg_;
};

class Init_FruitLossRate_crushed_fruits
{
public:
  explicit Init_FruitLossRate_crushed_fruits(::dexbot_interfaces_tool::msg::FruitLossRate & msg)
  : msg_(msg)
  {}
  Init_FruitLossRate_dropped_fruits crushed_fruits(::dexbot_interfaces_tool::msg::FruitLossRate::_crushed_fruits_type arg)
  {
    msg_.crushed_fruits = std::move(arg);
    return Init_FruitLossRate_dropped_fruits(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::FruitLossRate msg_;
};

class Init_FruitLossRate_damaged_fruits
{
public:
  explicit Init_FruitLossRate_damaged_fruits(::dexbot_interfaces_tool::msg::FruitLossRate & msg)
  : msg_(msg)
  {}
  Init_FruitLossRate_crushed_fruits damaged_fruits(::dexbot_interfaces_tool::msg::FruitLossRate::_damaged_fruits_type arg)
  {
    msg_.damaged_fruits = std::move(arg);
    return Init_FruitLossRate_crushed_fruits(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::FruitLossRate msg_;
};

class Init_FruitLossRate_total_fruits
{
public:
  explicit Init_FruitLossRate_total_fruits(::dexbot_interfaces_tool::msg::FruitLossRate & msg)
  : msg_(msg)
  {}
  Init_FruitLossRate_damaged_fruits total_fruits(::dexbot_interfaces_tool::msg::FruitLossRate::_total_fruits_type arg)
  {
    msg_.total_fruits = std::move(arg);
    return Init_FruitLossRate_damaged_fruits(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::FruitLossRate msg_;
};

class Init_FruitLossRate_header
{
public:
  Init_FruitLossRate_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_FruitLossRate_total_fruits header(::dexbot_interfaces_tool::msg::FruitLossRate::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_FruitLossRate_total_fruits(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::FruitLossRate msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_tool::msg::FruitLossRate>()
{
  return dexbot_interfaces_tool::msg::builder::Init_FruitLossRate_header();
}

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__FRUIT_LOSS_RATE__BUILDER_HPP_
