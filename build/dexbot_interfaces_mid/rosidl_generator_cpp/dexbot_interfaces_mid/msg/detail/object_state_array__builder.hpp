// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_mid:msg/ObjectStateArray.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__OBJECT_STATE_ARRAY__BUILDER_HPP_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__OBJECT_STATE_ARRAY__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_mid/msg/detail/object_state_array__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_mid
{

namespace msg
{

namespace builder
{

class Init_ObjectStateArray_objects
{
public:
  explicit Init_ObjectStateArray_objects(::dexbot_interfaces_mid::msg::ObjectStateArray & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_mid::msg::ObjectStateArray objects(::dexbot_interfaces_mid::msg::ObjectStateArray::_objects_type arg)
  {
    msg_.objects = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObjectStateArray msg_;
};

class Init_ObjectStateArray_header
{
public:
  Init_ObjectStateArray_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ObjectStateArray_objects header(::dexbot_interfaces_mid::msg::ObjectStateArray::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_ObjectStateArray_objects(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObjectStateArray msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_mid::msg::ObjectStateArray>()
{
  return dexbot_interfaces_mid::msg::builder::Init_ObjectStateArray_header();
}

}  // namespace dexbot_interfaces_mid

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__OBJECT_STATE_ARRAY__BUILDER_HPP_
