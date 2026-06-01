// generated from rosidl_typesupport_fastrtps_cpp/resource/idl__type_support.cpp.em
// with input from dexbot_interfaces_tool:msg/EndToEndTime.idl
// generated code does not contain a copyright notice
#include "dexbot_interfaces_tool/msg/detail/end_to_end_time__rosidl_typesupport_fastrtps_cpp.hpp"
#include "dexbot_interfaces_tool/msg/detail/end_to_end_time__struct.hpp"

#include <limits>
#include <stdexcept>
#include <string>
#include "rosidl_typesupport_cpp/message_type_support.hpp"
#include "rosidl_typesupport_fastrtps_cpp/identifier.hpp"
#include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
#include "rosidl_typesupport_fastrtps_cpp/message_type_support_decl.hpp"
#include "rosidl_typesupport_fastrtps_cpp/wstring_conversion.hpp"
#include "fastcdr/Cdr.h"


// forward declaration of message dependencies and their conversion functions
namespace std_msgs
{
namespace msg
{
namespace typesupport_fastrtps_cpp
{
bool cdr_serialize(
  const std_msgs::msg::Header &,
  eprosima::fastcdr::Cdr &);
bool cdr_deserialize(
  eprosima::fastcdr::Cdr &,
  std_msgs::msg::Header &);
size_t get_serialized_size(
  const std_msgs::msg::Header &,
  size_t current_alignment);
size_t
max_serialized_size_Header(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);
}  // namespace typesupport_fastrtps_cpp
}  // namespace msg
}  // namespace std_msgs


namespace dexbot_interfaces_tool
{

namespace msg
{

namespace typesupport_fastrtps_cpp
{

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_dexbot_interfaces_tool
cdr_serialize(
  const dexbot_interfaces_tool::msg::EndToEndTime & ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Member: header
  std_msgs::msg::typesupport_fastrtps_cpp::cdr_serialize(
    ros_message.header,
    cdr);
  // Member: command_received_time_ns
  cdr << ros_message.command_received_time_ns;
  // Member: ready_for_next_time_ns
  cdr << ros_message.ready_for_next_time_ns;
  // Member: execution_time_s
  cdr << ros_message.execution_time_s;
  // Member: task_id
  cdr << ros_message.task_id;
  // Member: perception_time_s
  cdr << ros_message.perception_time_s;
  // Member: planning_time_s
  cdr << ros_message.planning_time_s;
  // Member: execution_time_s_detail
  cdr << ros_message.execution_time_s_detail;
  // Member: placement_time_s
  cdr << ros_message.placement_time_s;
  return true;
}

bool
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_dexbot_interfaces_tool
cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  dexbot_interfaces_tool::msg::EndToEndTime & ros_message)
{
  // Member: header
  std_msgs::msg::typesupport_fastrtps_cpp::cdr_deserialize(
    cdr, ros_message.header);

  // Member: command_received_time_ns
  cdr >> ros_message.command_received_time_ns;

  // Member: ready_for_next_time_ns
  cdr >> ros_message.ready_for_next_time_ns;

  // Member: execution_time_s
  cdr >> ros_message.execution_time_s;

  // Member: task_id
  cdr >> ros_message.task_id;

  // Member: perception_time_s
  cdr >> ros_message.perception_time_s;

  // Member: planning_time_s
  cdr >> ros_message.planning_time_s;

  // Member: execution_time_s_detail
  cdr >> ros_message.execution_time_s_detail;

  // Member: placement_time_s
  cdr >> ros_message.placement_time_s;

  return true;
}  // NOLINT(readability/fn_size)

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_dexbot_interfaces_tool
get_serialized_size(
  const dexbot_interfaces_tool::msg::EndToEndTime & ros_message,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Member: header

  current_alignment +=
    std_msgs::msg::typesupport_fastrtps_cpp::get_serialized_size(
    ros_message.header, current_alignment);
  // Member: command_received_time_ns
  {
    size_t item_size = sizeof(ros_message.command_received_time_ns);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: ready_for_next_time_ns
  {
    size_t item_size = sizeof(ros_message.ready_for_next_time_ns);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: execution_time_s
  {
    size_t item_size = sizeof(ros_message.execution_time_s);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: task_id
  current_alignment += padding +
    eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
    (ros_message.task_id.size() + 1);
  // Member: perception_time_s
  {
    size_t item_size = sizeof(ros_message.perception_time_s);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: planning_time_s
  {
    size_t item_size = sizeof(ros_message.planning_time_s);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: execution_time_s_detail
  {
    size_t item_size = sizeof(ros_message.execution_time_s_detail);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // Member: placement_time_s
  {
    size_t item_size = sizeof(ros_message.placement_time_s);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  return current_alignment - initial_alignment;
}

size_t
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_PUBLIC_dexbot_interfaces_tool
max_serialized_size_EndToEndTime(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;


  // Member: header
  {
    size_t array_size = 1;


    last_member_size = 0;
    for (size_t index = 0; index < array_size; ++index) {
      bool inner_full_bounded;
      bool inner_is_plain;
      size_t inner_size =
        std_msgs::msg::typesupport_fastrtps_cpp::max_serialized_size_Header(
        inner_full_bounded, inner_is_plain, current_alignment);
      last_member_size += inner_size;
      current_alignment += inner_size;
      full_bounded &= inner_full_bounded;
      is_plain &= inner_is_plain;
    }
  }

  // Member: command_received_time_ns
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Member: ready_for_next_time_ns
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Member: execution_time_s
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Member: task_id
  {
    size_t array_size = 1;

    full_bounded = false;
    is_plain = false;
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += padding +
        eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
        1;
    }
  }

  // Member: perception_time_s
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Member: planning_time_s
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Member: execution_time_s_detail
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  // Member: placement_time_s
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint64_t);
    current_alignment += array_size * sizeof(uint64_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint64_t));
  }

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = dexbot_interfaces_tool::msg::EndToEndTime;
    is_plain =
      (
      offsetof(DataType, placement_time_s) +
      last_member_size
      ) == ret_val;
  }

  return ret_val;
}

static bool _EndToEndTime__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  auto typed_message =
    static_cast<const dexbot_interfaces_tool::msg::EndToEndTime *>(
    untyped_ros_message);
  return cdr_serialize(*typed_message, cdr);
}

static bool _EndToEndTime__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  auto typed_message =
    static_cast<dexbot_interfaces_tool::msg::EndToEndTime *>(
    untyped_ros_message);
  return cdr_deserialize(cdr, *typed_message);
}

static uint32_t _EndToEndTime__get_serialized_size(
  const void * untyped_ros_message)
{
  auto typed_message =
    static_cast<const dexbot_interfaces_tool::msg::EndToEndTime *>(
    untyped_ros_message);
  return static_cast<uint32_t>(get_serialized_size(*typed_message, 0));
}

static size_t _EndToEndTime__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_EndToEndTime(full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}

static message_type_support_callbacks_t _EndToEndTime__callbacks = {
  "dexbot_interfaces_tool::msg",
  "EndToEndTime",
  _EndToEndTime__cdr_serialize,
  _EndToEndTime__cdr_deserialize,
  _EndToEndTime__get_serialized_size,
  _EndToEndTime__max_serialized_size
};

static rosidl_message_type_support_t _EndToEndTime__handle = {
  rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
  &_EndToEndTime__callbacks,
  get_message_typesupport_handle_function,
};

}  // namespace typesupport_fastrtps_cpp

}  // namespace msg

}  // namespace dexbot_interfaces_tool

namespace rosidl_typesupport_fastrtps_cpp
{

template<>
ROSIDL_TYPESUPPORT_FASTRTPS_CPP_EXPORT_dexbot_interfaces_tool
const rosidl_message_type_support_t *
get_message_type_support_handle<dexbot_interfaces_tool::msg::EndToEndTime>()
{
  return &dexbot_interfaces_tool::msg::typesupport_fastrtps_cpp::_EndToEndTime__handle;
}

}  // namespace rosidl_typesupport_fastrtps_cpp

#ifdef __cplusplus
extern "C"
{
#endif

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, dexbot_interfaces_tool, msg, EndToEndTime)() {
  return &dexbot_interfaces_tool::msg::typesupport_fastrtps_cpp::_EndToEndTime__handle;
}

#ifdef __cplusplus
}
#endif
