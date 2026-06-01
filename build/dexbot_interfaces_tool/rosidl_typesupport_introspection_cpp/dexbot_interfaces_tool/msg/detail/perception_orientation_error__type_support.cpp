// generated from rosidl_typesupport_introspection_cpp/resource/idl__type_support.cpp.em
// with input from dexbot_interfaces_tool:msg/PerceptionOrientationError.idl
// generated code does not contain a copyright notice

#include "array"
#include "cstddef"
#include "string"
#include "vector"
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_typesupport_cpp/message_type_support.hpp"
#include "rosidl_typesupport_interface/macros.h"
#include "dexbot_interfaces_tool/msg/detail/perception_orientation_error__struct.hpp"
#include "rosidl_typesupport_introspection_cpp/field_types.hpp"
#include "rosidl_typesupport_introspection_cpp/identifier.hpp"
#include "rosidl_typesupport_introspection_cpp/message_introspection.hpp"
#include "rosidl_typesupport_introspection_cpp/message_type_support_decl.hpp"
#include "rosidl_typesupport_introspection_cpp/visibility_control.h"

namespace dexbot_interfaces_tool
{

namespace msg
{

namespace rosidl_typesupport_introspection_cpp
{

void PerceptionOrientationError_init_function(
  void * message_memory, rosidl_runtime_cpp::MessageInitialization _init)
{
  new (message_memory) dexbot_interfaces_tool::msg::PerceptionOrientationError(_init);
}

void PerceptionOrientationError_fini_function(void * message_memory)
{
  auto typed_message = static_cast<dexbot_interfaces_tool::msg::PerceptionOrientationError *>(message_memory);
  typed_message->~PerceptionOrientationError();
}

size_t size_function__PerceptionOrientationError__predicted_rotation(const void * untyped_member)
{
  (void)untyped_member;
  return 9;
}

const void * get_const_function__PerceptionOrientationError__predicted_rotation(const void * untyped_member, size_t index)
{
  const auto & member =
    *reinterpret_cast<const std::array<double, 9> *>(untyped_member);
  return &member[index];
}

void * get_function__PerceptionOrientationError__predicted_rotation(void * untyped_member, size_t index)
{
  auto & member =
    *reinterpret_cast<std::array<double, 9> *>(untyped_member);
  return &member[index];
}

void fetch_function__PerceptionOrientationError__predicted_rotation(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const auto & item = *reinterpret_cast<const double *>(
    get_const_function__PerceptionOrientationError__predicted_rotation(untyped_member, index));
  auto & value = *reinterpret_cast<double *>(untyped_value);
  value = item;
}

void assign_function__PerceptionOrientationError__predicted_rotation(
  void * untyped_member, size_t index, const void * untyped_value)
{
  auto & item = *reinterpret_cast<double *>(
    get_function__PerceptionOrientationError__predicted_rotation(untyped_member, index));
  const auto & value = *reinterpret_cast<const double *>(untyped_value);
  item = value;
}

size_t size_function__PerceptionOrientationError__ground_truth_rotation(const void * untyped_member)
{
  (void)untyped_member;
  return 9;
}

const void * get_const_function__PerceptionOrientationError__ground_truth_rotation(const void * untyped_member, size_t index)
{
  const auto & member =
    *reinterpret_cast<const std::array<double, 9> *>(untyped_member);
  return &member[index];
}

void * get_function__PerceptionOrientationError__ground_truth_rotation(void * untyped_member, size_t index)
{
  auto & member =
    *reinterpret_cast<std::array<double, 9> *>(untyped_member);
  return &member[index];
}

void fetch_function__PerceptionOrientationError__ground_truth_rotation(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const auto & item = *reinterpret_cast<const double *>(
    get_const_function__PerceptionOrientationError__ground_truth_rotation(untyped_member, index));
  auto & value = *reinterpret_cast<double *>(untyped_value);
  value = item;
}

void assign_function__PerceptionOrientationError__ground_truth_rotation(
  void * untyped_member, size_t index, const void * untyped_value)
{
  auto & item = *reinterpret_cast<double *>(
    get_function__PerceptionOrientationError__ground_truth_rotation(untyped_member, index));
  const auto & value = *reinterpret_cast<const double *>(untyped_value);
  item = value;
}

static const ::rosidl_typesupport_introspection_cpp::MessageMember PerceptionOrientationError_message_member_array[6] = {
  {
    "header",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    ::rosidl_typesupport_introspection_cpp::get_message_type_support_handle<std_msgs::msg::Header>(),  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool::msg::PerceptionOrientationError, header),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "predicted_rotation",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    true,  // is array
    9,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool::msg::PerceptionOrientationError, predicted_rotation),  // bytes offset in struct
    nullptr,  // default value
    size_function__PerceptionOrientationError__predicted_rotation,  // size() function pointer
    get_const_function__PerceptionOrientationError__predicted_rotation,  // get_const(index) function pointer
    get_function__PerceptionOrientationError__predicted_rotation,  // get(index) function pointer
    fetch_function__PerceptionOrientationError__predicted_rotation,  // fetch(index, &value) function pointer
    assign_function__PerceptionOrientationError__predicted_rotation,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "ground_truth_rotation",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    true,  // is array
    9,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool::msg::PerceptionOrientationError, ground_truth_rotation),  // bytes offset in struct
    nullptr,  // default value
    size_function__PerceptionOrientationError__ground_truth_rotation,  // size() function pointer
    get_const_function__PerceptionOrientationError__ground_truth_rotation,  // get_const(index) function pointer
    get_function__PerceptionOrientationError__ground_truth_rotation,  // get(index) function pointer
    fetch_function__PerceptionOrientationError__ground_truth_rotation,  // fetch(index, &value) function pointer
    assign_function__PerceptionOrientationError__ground_truth_rotation,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "orientation_error_rad",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool::msg::PerceptionOrientationError, orientation_error_rad),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "orientation_error_deg",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool::msg::PerceptionOrientationError, orientation_error_deg),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "object_id",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_tool::msg::PerceptionOrientationError, object_id),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  }
};

static const ::rosidl_typesupport_introspection_cpp::MessageMembers PerceptionOrientationError_message_members = {
  "dexbot_interfaces_tool::msg",  // message namespace
  "PerceptionOrientationError",  // message name
  6,  // number of fields
  sizeof(dexbot_interfaces_tool::msg::PerceptionOrientationError),
  PerceptionOrientationError_message_member_array,  // message members
  PerceptionOrientationError_init_function,  // function to initialize message memory (memory has to be allocated)
  PerceptionOrientationError_fini_function  // function to terminate message instance (will not free memory)
};

static const rosidl_message_type_support_t PerceptionOrientationError_message_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &PerceptionOrientationError_message_members,
  get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace msg

}  // namespace dexbot_interfaces_tool


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<dexbot_interfaces_tool::msg::PerceptionOrientationError>()
{
  return &::dexbot_interfaces_tool::msg::rosidl_typesupport_introspection_cpp::PerceptionOrientationError_message_type_support_handle;
}

}  // namespace rosidl_typesupport_introspection_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, dexbot_interfaces_tool, msg, PerceptionOrientationError)() {
  return &::dexbot_interfaces_tool::msg::rosidl_typesupport_introspection_cpp::PerceptionOrientationError_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif
