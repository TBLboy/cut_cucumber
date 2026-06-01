// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_mid:msg/TableWorkspace.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__TABLE_WORKSPACE__BUILDER_HPP_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__TABLE_WORKSPACE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_mid/msg/detail/table_workspace__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_mid
{

namespace msg
{

namespace builder
{

class Init_TableWorkspace_y_max_m
{
public:
  explicit Init_TableWorkspace_y_max_m(::dexbot_interfaces_mid::msg::TableWorkspace & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_mid::msg::TableWorkspace y_max_m(::dexbot_interfaces_mid::msg::TableWorkspace::_y_max_m_type arg)
  {
    msg_.y_max_m = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::TableWorkspace msg_;
};

class Init_TableWorkspace_y_min_m
{
public:
  explicit Init_TableWorkspace_y_min_m(::dexbot_interfaces_mid::msg::TableWorkspace & msg)
  : msg_(msg)
  {}
  Init_TableWorkspace_y_max_m y_min_m(::dexbot_interfaces_mid::msg::TableWorkspace::_y_min_m_type arg)
  {
    msg_.y_min_m = std::move(arg);
    return Init_TableWorkspace_y_max_m(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::TableWorkspace msg_;
};

class Init_TableWorkspace_x_max_m
{
public:
  explicit Init_TableWorkspace_x_max_m(::dexbot_interfaces_mid::msg::TableWorkspace & msg)
  : msg_(msg)
  {}
  Init_TableWorkspace_y_min_m x_max_m(::dexbot_interfaces_mid::msg::TableWorkspace::_x_max_m_type arg)
  {
    msg_.x_max_m = std::move(arg);
    return Init_TableWorkspace_y_min_m(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::TableWorkspace msg_;
};

class Init_TableWorkspace_x_min_m
{
public:
  explicit Init_TableWorkspace_x_min_m(::dexbot_interfaces_mid::msg::TableWorkspace & msg)
  : msg_(msg)
  {}
  Init_TableWorkspace_x_max_m x_min_m(::dexbot_interfaces_mid::msg::TableWorkspace::_x_min_m_type arg)
  {
    msg_.x_min_m = std::move(arg);
    return Init_TableWorkspace_x_max_m(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::TableWorkspace msg_;
};

class Init_TableWorkspace_table_surface_z_m
{
public:
  explicit Init_TableWorkspace_table_surface_z_m(::dexbot_interfaces_mid::msg::TableWorkspace & msg)
  : msg_(msg)
  {}
  Init_TableWorkspace_x_min_m table_surface_z_m(::dexbot_interfaces_mid::msg::TableWorkspace::_table_surface_z_m_type arg)
  {
    msg_.table_surface_z_m = std::move(arg);
    return Init_TableWorkspace_x_min_m(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::TableWorkspace msg_;
};

class Init_TableWorkspace_valid
{
public:
  explicit Init_TableWorkspace_valid(::dexbot_interfaces_mid::msg::TableWorkspace & msg)
  : msg_(msg)
  {}
  Init_TableWorkspace_table_surface_z_m valid(::dexbot_interfaces_mid::msg::TableWorkspace::_valid_type arg)
  {
    msg_.valid = std::move(arg);
    return Init_TableWorkspace_table_surface_z_m(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::TableWorkspace msg_;
};

class Init_TableWorkspace_header
{
public:
  Init_TableWorkspace_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_TableWorkspace_valid header(::dexbot_interfaces_mid::msg::TableWorkspace::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_TableWorkspace_valid(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::TableWorkspace msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_mid::msg::TableWorkspace>()
{
  return dexbot_interfaces_mid::msg::builder::Init_TableWorkspace_header();
}

}  // namespace dexbot_interfaces_mid

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__TABLE_WORKSPACE__BUILDER_HPP_
