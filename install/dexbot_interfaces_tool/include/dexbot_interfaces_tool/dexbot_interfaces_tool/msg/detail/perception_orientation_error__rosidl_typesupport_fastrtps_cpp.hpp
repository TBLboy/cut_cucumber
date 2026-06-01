// generated from rosidl_typesupport_fastrtps_cpp/resource/idl__rosidl_typesupport_fastrtps_cpp.hpp.em
// with input from dexbot_interfaces_tool:msg/PerceptionOrientationError.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_ORIENTATION_ERROR__ROSIDL_TYPESUPPORT_FASTRTPS_CPP_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_ORIENTATION_ERROR__ROSIDL_TYPESUPPORT_FASTRTPS_CPP_HPP_

#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_typesupport_interface/macros.h"
#include "dexbot_interfaces_tool/msg/rosidl_typesupport_fastrtps_cpp__visibility_control.h"
#include "dexbot_interfaces_tool/msg/detail/perception_orientation_error__struct.hpp"

#ifndef _WIN32
# pragma GCC diagnostic push
# pragma GCC diagnostic ignored "-Wunused-parameter"
# ifdef __clang__
#  pragma clang diagnostic ignored "-Wdeprecated-register"
#  pragma clang diagnostic ignored "-Wreturn-type-c-linkage"
# endif
#endif
#ifndef _WIN32
# pragma GCC diagnostic pop
#endif

#include "fastcdr/Cdr.h"

namespace dexbot_interfaces_tool
{

namespace msg
{

namespace typesupport_fastrtps_cpp
{

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_dexbot_interfaces_tool
cdr_serialize(
  const dexbot_interfaces_tool::msg::PerceptionOrientationError & ros_message,
  eprosima::fastcdr::Cdr & cdr);

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_dexbot_interfaces_tool
cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  dexbot_interfaces_tool::msg::PerceptionOrientationError & ros_message);

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_dexbot_interfaces_tool
get_serialized_size(
  const dexbot_interfaces_tool::msg::PerceptionOrientationError & ros_message,
  size_t current_alignment);

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_dexbot_interfaces_tool
max_serialized_size_PerceptionOrientationError(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

}  // namespace typesupport_fastrtps_cpp

}  // namespace msg

}  // namespace dexbot_interfaces_tool

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_dexbot_interfaces_tool
const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, dexbot_interfaces_tool, msg, PerceptionOrientationError)();

#ifdef __cplusplus
}
#endif

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_ORIENTATION_ERROR__ROSIDL_TYPESUPPORT_FASTRTPS_CPP_HPP_
