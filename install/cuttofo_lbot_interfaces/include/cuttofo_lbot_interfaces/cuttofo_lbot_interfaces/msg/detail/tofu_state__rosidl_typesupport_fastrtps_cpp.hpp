// generated from rosidl_typesupport_fastrtps_cpp/resource/idl__rosidl_typesupport_fastrtps_cpp.hpp.em
// with input from cuttofo_lbot_interfaces:msg/TofuState.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_LBOT_INTERFACES__MSG__DETAIL__TOFU_STATE__ROSIDL_TYPESUPPORT_FASTRTPS_CPP_HPP_
#define CUTTOFO_LBOT_INTERFACES__MSG__DETAIL__TOFU_STATE__ROSIDL_TYPESUPPORT_FASTRTPS_CPP_HPP_

#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_typesupport_interface/macros.h"
#include "cuttofo_lbot_interfaces/msg/rosidl_typesupport_fastrtps_cpp__visibility_control.h"
#include "cuttofo_lbot_interfaces/msg/detail/tofu_state__struct.hpp"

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

namespace cuttofo_lbot_interfaces
{

namespace msg
{

namespace typesupport_fastrtps_cpp
{

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_cuttofo_lbot_interfaces
cdr_serialize(
  const cuttofo_lbot_interfaces::msg::TofuState & ros_message,
  eprosima::fastcdr::Cdr & cdr);

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_cuttofo_lbot_interfaces
cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  cuttofo_lbot_interfaces::msg::TofuState & ros_message);

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_cuttofo_lbot_interfaces
get_serialized_size(
  const cuttofo_lbot_interfaces::msg::TofuState & ros_message,
  size_t current_alignment);

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_cuttofo_lbot_interfaces
max_serialized_size_TofuState(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

}  // namespace typesupport_fastrtps_cpp

}  // namespace msg

}  // namespace cuttofo_lbot_interfaces

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_cuttofo_lbot_interfaces
const rosidl_message_type_support_t *
  ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, cuttofo_lbot_interfaces, msg, TofuState)();

#ifdef __cplusplus
}
#endif

#endif  // CUTTOFO_LBOT_INTERFACES__MSG__DETAIL__TOFU_STATE__ROSIDL_TYPESUPPORT_FASTRTPS_CPP_HPP_
