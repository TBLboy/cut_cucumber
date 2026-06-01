// generated from rosidl_typesupport_introspection_cpp/resource/idl__type_support.cpp.em
// with input from cuttofo_skill_interfaces:action/ExecuteTofuVerticalCut.idl
// generated code does not contain a copyright notice

#include "array"
#include "cstddef"
#include "string"
#include "vector"
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_typesupport_cpp/message_type_support.hpp"
#include "rosidl_typesupport_interface/macros.h"
#include "cuttofo_skill_interfaces/action/detail/execute_tofu_vertical_cut__struct.hpp"
#include "rosidl_typesupport_introspection_cpp/field_types.hpp"
#include "rosidl_typesupport_introspection_cpp/identifier.hpp"
#include "rosidl_typesupport_introspection_cpp/message_introspection.hpp"
#include "rosidl_typesupport_introspection_cpp/message_type_support_decl.hpp"
#include "rosidl_typesupport_introspection_cpp/visibility_control.h"

namespace cuttofo_skill_interfaces
{

namespace action
{

namespace rosidl_typesupport_introspection_cpp
{

void ExecuteTofuVerticalCut_Goal_init_function(
  void * message_memory, rosidl_runtime_cpp::MessageInitialization _init)
{
  new (message_memory) cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Goal(_init);
}

void ExecuteTofuVerticalCut_Goal_fini_function(void * message_memory)
{
  auto typed_message = static_cast<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Goal *>(message_memory);
  typed_message->~ExecuteTofuVerticalCut_Goal();
}

static const ::rosidl_typesupport_introspection_cpp::MessageMember ExecuteTofuVerticalCut_Goal_message_member_array[1] = {
  {
    "profile",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Goal, profile),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  }
};

static const ::rosidl_typesupport_introspection_cpp::MessageMembers ExecuteTofuVerticalCut_Goal_message_members = {
  "cuttofo_skill_interfaces::action",  // message namespace
  "ExecuteTofuVerticalCut_Goal",  // message name
  1,  // number of fields
  sizeof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Goal),
  ExecuteTofuVerticalCut_Goal_message_member_array,  // message members
  ExecuteTofuVerticalCut_Goal_init_function,  // function to initialize message memory (memory has to be allocated)
  ExecuteTofuVerticalCut_Goal_fini_function  // function to terminate message instance (will not free memory)
};

static const rosidl_message_type_support_t ExecuteTofuVerticalCut_Goal_message_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &ExecuteTofuVerticalCut_Goal_message_members,
  get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace action

}  // namespace cuttofo_skill_interfaces


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Goal>()
{
  return &::cuttofo_skill_interfaces::action::rosidl_typesupport_introspection_cpp::ExecuteTofuVerticalCut_Goal_message_type_support_handle;
}

}  // namespace rosidl_typesupport_introspection_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, cuttofo_skill_interfaces, action, ExecuteTofuVerticalCut_Goal)() {
  return &::cuttofo_skill_interfaces::action::rosidl_typesupport_introspection_cpp::ExecuteTofuVerticalCut_Goal_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif

// already included above
// #include "array"
// already included above
// #include "cstddef"
// already included above
// #include "string"
// already included above
// #include "vector"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_interface/macros.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_vertical_cut__struct.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/field_types.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/message_introspection.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/message_type_support_decl.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/visibility_control.h"

namespace cuttofo_skill_interfaces
{

namespace action
{

namespace rosidl_typesupport_introspection_cpp
{

void ExecuteTofuVerticalCut_Result_init_function(
  void * message_memory, rosidl_runtime_cpp::MessageInitialization _init)
{
  new (message_memory) cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Result(_init);
}

void ExecuteTofuVerticalCut_Result_fini_function(void * message_memory)
{
  auto typed_message = static_cast<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Result *>(message_memory);
  typed_message->~ExecuteTofuVerticalCut_Result();
}

static const ::rosidl_typesupport_introspection_cpp::MessageMember ExecuteTofuVerticalCut_Result_message_member_array[7] = {
  {
    "success",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Result, success),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "message",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Result, message),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "error_code",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_INT32,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Result, error_code),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "error_tag",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Result, error_tag),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "stage_path",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Result, stage_path),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "executed_waypoints",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_INT32,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Result, executed_waypoints),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "elapsed_s",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Result, elapsed_s),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  }
};

static const ::rosidl_typesupport_introspection_cpp::MessageMembers ExecuteTofuVerticalCut_Result_message_members = {
  "cuttofo_skill_interfaces::action",  // message namespace
  "ExecuteTofuVerticalCut_Result",  // message name
  7,  // number of fields
  sizeof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Result),
  ExecuteTofuVerticalCut_Result_message_member_array,  // message members
  ExecuteTofuVerticalCut_Result_init_function,  // function to initialize message memory (memory has to be allocated)
  ExecuteTofuVerticalCut_Result_fini_function  // function to terminate message instance (will not free memory)
};

static const rosidl_message_type_support_t ExecuteTofuVerticalCut_Result_message_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &ExecuteTofuVerticalCut_Result_message_members,
  get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace action

}  // namespace cuttofo_skill_interfaces


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Result>()
{
  return &::cuttofo_skill_interfaces::action::rosidl_typesupport_introspection_cpp::ExecuteTofuVerticalCut_Result_message_type_support_handle;
}

}  // namespace rosidl_typesupport_introspection_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, cuttofo_skill_interfaces, action, ExecuteTofuVerticalCut_Result)() {
  return &::cuttofo_skill_interfaces::action::rosidl_typesupport_introspection_cpp::ExecuteTofuVerticalCut_Result_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif

// already included above
// #include "array"
// already included above
// #include "cstddef"
// already included above
// #include "string"
// already included above
// #include "vector"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_interface/macros.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_vertical_cut__struct.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/field_types.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/message_introspection.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/message_type_support_decl.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/visibility_control.h"

namespace cuttofo_skill_interfaces
{

namespace action
{

namespace rosidl_typesupport_introspection_cpp
{

void ExecuteTofuVerticalCut_Feedback_init_function(
  void * message_memory, rosidl_runtime_cpp::MessageInitialization _init)
{
  new (message_memory) cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Feedback(_init);
}

void ExecuteTofuVerticalCut_Feedback_fini_function(void * message_memory)
{
  auto typed_message = static_cast<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Feedback *>(message_memory);
  typed_message->~ExecuteTofuVerticalCut_Feedback();
}

static const ::rosidl_typesupport_introspection_cpp::MessageMember ExecuteTofuVerticalCut_Feedback_message_member_array[4] = {
  {
    "current_stage",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Feedback, current_stage),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "progress",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Feedback, progress),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "waypoint_index",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_INT32,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Feedback, waypoint_index),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "waypoint_count",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_INT32,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Feedback, waypoint_count),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  }
};

static const ::rosidl_typesupport_introspection_cpp::MessageMembers ExecuteTofuVerticalCut_Feedback_message_members = {
  "cuttofo_skill_interfaces::action",  // message namespace
  "ExecuteTofuVerticalCut_Feedback",  // message name
  4,  // number of fields
  sizeof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Feedback),
  ExecuteTofuVerticalCut_Feedback_message_member_array,  // message members
  ExecuteTofuVerticalCut_Feedback_init_function,  // function to initialize message memory (memory has to be allocated)
  ExecuteTofuVerticalCut_Feedback_fini_function  // function to terminate message instance (will not free memory)
};

static const rosidl_message_type_support_t ExecuteTofuVerticalCut_Feedback_message_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &ExecuteTofuVerticalCut_Feedback_message_members,
  get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace action

}  // namespace cuttofo_skill_interfaces


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Feedback>()
{
  return &::cuttofo_skill_interfaces::action::rosidl_typesupport_introspection_cpp::ExecuteTofuVerticalCut_Feedback_message_type_support_handle;
}

}  // namespace rosidl_typesupport_introspection_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, cuttofo_skill_interfaces, action, ExecuteTofuVerticalCut_Feedback)() {
  return &::cuttofo_skill_interfaces::action::rosidl_typesupport_introspection_cpp::ExecuteTofuVerticalCut_Feedback_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif

// already included above
// #include "array"
// already included above
// #include "cstddef"
// already included above
// #include "string"
// already included above
// #include "vector"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_interface/macros.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_vertical_cut__struct.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/field_types.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/message_introspection.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/message_type_support_decl.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/visibility_control.h"

namespace cuttofo_skill_interfaces
{

namespace action
{

namespace rosidl_typesupport_introspection_cpp
{

void ExecuteTofuVerticalCut_SendGoal_Request_init_function(
  void * message_memory, rosidl_runtime_cpp::MessageInitialization _init)
{
  new (message_memory) cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_SendGoal_Request(_init);
}

void ExecuteTofuVerticalCut_SendGoal_Request_fini_function(void * message_memory)
{
  auto typed_message = static_cast<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_SendGoal_Request *>(message_memory);
  typed_message->~ExecuteTofuVerticalCut_SendGoal_Request();
}

static const ::rosidl_typesupport_introspection_cpp::MessageMember ExecuteTofuVerticalCut_SendGoal_Request_message_member_array[2] = {
  {
    "goal_id",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    ::rosidl_typesupport_introspection_cpp::get_message_type_support_handle<unique_identifier_msgs::msg::UUID>(),  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_SendGoal_Request, goal_id),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "goal",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    ::rosidl_typesupport_introspection_cpp::get_message_type_support_handle<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Goal>(),  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_SendGoal_Request, goal),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  }
};

static const ::rosidl_typesupport_introspection_cpp::MessageMembers ExecuteTofuVerticalCut_SendGoal_Request_message_members = {
  "cuttofo_skill_interfaces::action",  // message namespace
  "ExecuteTofuVerticalCut_SendGoal_Request",  // message name
  2,  // number of fields
  sizeof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_SendGoal_Request),
  ExecuteTofuVerticalCut_SendGoal_Request_message_member_array,  // message members
  ExecuteTofuVerticalCut_SendGoal_Request_init_function,  // function to initialize message memory (memory has to be allocated)
  ExecuteTofuVerticalCut_SendGoal_Request_fini_function  // function to terminate message instance (will not free memory)
};

static const rosidl_message_type_support_t ExecuteTofuVerticalCut_SendGoal_Request_message_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &ExecuteTofuVerticalCut_SendGoal_Request_message_members,
  get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace action

}  // namespace cuttofo_skill_interfaces


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_SendGoal_Request>()
{
  return &::cuttofo_skill_interfaces::action::rosidl_typesupport_introspection_cpp::ExecuteTofuVerticalCut_SendGoal_Request_message_type_support_handle;
}

}  // namespace rosidl_typesupport_introspection_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, cuttofo_skill_interfaces, action, ExecuteTofuVerticalCut_SendGoal_Request)() {
  return &::cuttofo_skill_interfaces::action::rosidl_typesupport_introspection_cpp::ExecuteTofuVerticalCut_SendGoal_Request_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif

// already included above
// #include "array"
// already included above
// #include "cstddef"
// already included above
// #include "string"
// already included above
// #include "vector"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_interface/macros.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_vertical_cut__struct.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/field_types.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/message_introspection.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/message_type_support_decl.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/visibility_control.h"

namespace cuttofo_skill_interfaces
{

namespace action
{

namespace rosidl_typesupport_introspection_cpp
{

void ExecuteTofuVerticalCut_SendGoal_Response_init_function(
  void * message_memory, rosidl_runtime_cpp::MessageInitialization _init)
{
  new (message_memory) cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_SendGoal_Response(_init);
}

void ExecuteTofuVerticalCut_SendGoal_Response_fini_function(void * message_memory)
{
  auto typed_message = static_cast<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_SendGoal_Response *>(message_memory);
  typed_message->~ExecuteTofuVerticalCut_SendGoal_Response();
}

static const ::rosidl_typesupport_introspection_cpp::MessageMember ExecuteTofuVerticalCut_SendGoal_Response_message_member_array[2] = {
  {
    "accepted",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_SendGoal_Response, accepted),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "stamp",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    ::rosidl_typesupport_introspection_cpp::get_message_type_support_handle<builtin_interfaces::msg::Time>(),  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_SendGoal_Response, stamp),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  }
};

static const ::rosidl_typesupport_introspection_cpp::MessageMembers ExecuteTofuVerticalCut_SendGoal_Response_message_members = {
  "cuttofo_skill_interfaces::action",  // message namespace
  "ExecuteTofuVerticalCut_SendGoal_Response",  // message name
  2,  // number of fields
  sizeof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_SendGoal_Response),
  ExecuteTofuVerticalCut_SendGoal_Response_message_member_array,  // message members
  ExecuteTofuVerticalCut_SendGoal_Response_init_function,  // function to initialize message memory (memory has to be allocated)
  ExecuteTofuVerticalCut_SendGoal_Response_fini_function  // function to terminate message instance (will not free memory)
};

static const rosidl_message_type_support_t ExecuteTofuVerticalCut_SendGoal_Response_message_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &ExecuteTofuVerticalCut_SendGoal_Response_message_members,
  get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace action

}  // namespace cuttofo_skill_interfaces


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_SendGoal_Response>()
{
  return &::cuttofo_skill_interfaces::action::rosidl_typesupport_introspection_cpp::ExecuteTofuVerticalCut_SendGoal_Response_message_type_support_handle;
}

}  // namespace rosidl_typesupport_introspection_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, cuttofo_skill_interfaces, action, ExecuteTofuVerticalCut_SendGoal_Response)() {
  return &::cuttofo_skill_interfaces::action::rosidl_typesupport_introspection_cpp::ExecuteTofuVerticalCut_SendGoal_Response_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif

#include "rosidl_runtime_c/service_type_support_struct.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
#include "rosidl_typesupport_cpp/service_type_support.hpp"
// already included above
// #include "rosidl_typesupport_interface/macros.h"
// already included above
// #include "rosidl_typesupport_introspection_cpp/visibility_control.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_vertical_cut__struct.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/message_type_support_decl.hpp"
#include "rosidl_typesupport_introspection_cpp/service_introspection.hpp"
#include "rosidl_typesupport_introspection_cpp/service_type_support_decl.hpp"

namespace cuttofo_skill_interfaces
{

namespace action
{

namespace rosidl_typesupport_introspection_cpp
{

// this is intentionally not const to allow initialization later to prevent an initialization race
static ::rosidl_typesupport_introspection_cpp::ServiceMembers ExecuteTofuVerticalCut_SendGoal_service_members = {
  "cuttofo_skill_interfaces::action",  // service namespace
  "ExecuteTofuVerticalCut_SendGoal",  // service name
  // these two fields are initialized below on the first access
  // see get_service_type_support_handle<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_SendGoal>()
  nullptr,  // request message
  nullptr  // response message
};

static const rosidl_service_type_support_t ExecuteTofuVerticalCut_SendGoal_service_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &ExecuteTofuVerticalCut_SendGoal_service_members,
  get_service_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace action

}  // namespace cuttofo_skill_interfaces


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_service_type_support_t *
get_service_type_support_handle<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_SendGoal>()
{
  // get a handle to the value to be returned
  auto service_type_support =
    &::cuttofo_skill_interfaces::action::rosidl_typesupport_introspection_cpp::ExecuteTofuVerticalCut_SendGoal_service_type_support_handle;
  // get a non-const and properly typed version of the data void *
  auto service_members = const_cast<::rosidl_typesupport_introspection_cpp::ServiceMembers *>(
    static_cast<const ::rosidl_typesupport_introspection_cpp::ServiceMembers *>(
      service_type_support->data));
  // make sure that both the request_members_ and the response_members_ are initialized
  // if they are not, initialize them
  if (
    service_members->request_members_ == nullptr ||
    service_members->response_members_ == nullptr)
  {
    // initialize the request_members_ with the static function from the external library
    service_members->request_members_ = static_cast<
      const ::rosidl_typesupport_introspection_cpp::MessageMembers *
      >(
      ::rosidl_typesupport_introspection_cpp::get_message_type_support_handle<
        ::cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_SendGoal_Request
      >()->data
      );
    // initialize the response_members_ with the static function from the external library
    service_members->response_members_ = static_cast<
      const ::rosidl_typesupport_introspection_cpp::MessageMembers *
      >(
      ::rosidl_typesupport_introspection_cpp::get_message_type_support_handle<
        ::cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_SendGoal_Response
      >()->data
      );
  }
  // finally return the properly initialized service_type_support handle
  return service_type_support;
}

}  // namespace rosidl_typesupport_introspection_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, cuttofo_skill_interfaces, action, ExecuteTofuVerticalCut_SendGoal)() {
  return ::rosidl_typesupport_introspection_cpp::get_service_type_support_handle<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_SendGoal>();
}

#ifdef __cplusplus
}
#endif

// already included above
// #include "array"
// already included above
// #include "cstddef"
// already included above
// #include "string"
// already included above
// #include "vector"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_interface/macros.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_vertical_cut__struct.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/field_types.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/message_introspection.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/message_type_support_decl.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/visibility_control.h"

namespace cuttofo_skill_interfaces
{

namespace action
{

namespace rosidl_typesupport_introspection_cpp
{

void ExecuteTofuVerticalCut_GetResult_Request_init_function(
  void * message_memory, rosidl_runtime_cpp::MessageInitialization _init)
{
  new (message_memory) cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_GetResult_Request(_init);
}

void ExecuteTofuVerticalCut_GetResult_Request_fini_function(void * message_memory)
{
  auto typed_message = static_cast<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_GetResult_Request *>(message_memory);
  typed_message->~ExecuteTofuVerticalCut_GetResult_Request();
}

static const ::rosidl_typesupport_introspection_cpp::MessageMember ExecuteTofuVerticalCut_GetResult_Request_message_member_array[1] = {
  {
    "goal_id",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    ::rosidl_typesupport_introspection_cpp::get_message_type_support_handle<unique_identifier_msgs::msg::UUID>(),  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_GetResult_Request, goal_id),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  }
};

static const ::rosidl_typesupport_introspection_cpp::MessageMembers ExecuteTofuVerticalCut_GetResult_Request_message_members = {
  "cuttofo_skill_interfaces::action",  // message namespace
  "ExecuteTofuVerticalCut_GetResult_Request",  // message name
  1,  // number of fields
  sizeof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_GetResult_Request),
  ExecuteTofuVerticalCut_GetResult_Request_message_member_array,  // message members
  ExecuteTofuVerticalCut_GetResult_Request_init_function,  // function to initialize message memory (memory has to be allocated)
  ExecuteTofuVerticalCut_GetResult_Request_fini_function  // function to terminate message instance (will not free memory)
};

static const rosidl_message_type_support_t ExecuteTofuVerticalCut_GetResult_Request_message_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &ExecuteTofuVerticalCut_GetResult_Request_message_members,
  get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace action

}  // namespace cuttofo_skill_interfaces


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_GetResult_Request>()
{
  return &::cuttofo_skill_interfaces::action::rosidl_typesupport_introspection_cpp::ExecuteTofuVerticalCut_GetResult_Request_message_type_support_handle;
}

}  // namespace rosidl_typesupport_introspection_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, cuttofo_skill_interfaces, action, ExecuteTofuVerticalCut_GetResult_Request)() {
  return &::cuttofo_skill_interfaces::action::rosidl_typesupport_introspection_cpp::ExecuteTofuVerticalCut_GetResult_Request_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif

// already included above
// #include "array"
// already included above
// #include "cstddef"
// already included above
// #include "string"
// already included above
// #include "vector"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_interface/macros.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_vertical_cut__struct.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/field_types.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/message_introspection.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/message_type_support_decl.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/visibility_control.h"

namespace cuttofo_skill_interfaces
{

namespace action
{

namespace rosidl_typesupport_introspection_cpp
{

void ExecuteTofuVerticalCut_GetResult_Response_init_function(
  void * message_memory, rosidl_runtime_cpp::MessageInitialization _init)
{
  new (message_memory) cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_GetResult_Response(_init);
}

void ExecuteTofuVerticalCut_GetResult_Response_fini_function(void * message_memory)
{
  auto typed_message = static_cast<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_GetResult_Response *>(message_memory);
  typed_message->~ExecuteTofuVerticalCut_GetResult_Response();
}

static const ::rosidl_typesupport_introspection_cpp::MessageMember ExecuteTofuVerticalCut_GetResult_Response_message_member_array[2] = {
  {
    "status",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_INT8,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_GetResult_Response, status),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "result",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    ::rosidl_typesupport_introspection_cpp::get_message_type_support_handle<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Result>(),  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_GetResult_Response, result),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  }
};

static const ::rosidl_typesupport_introspection_cpp::MessageMembers ExecuteTofuVerticalCut_GetResult_Response_message_members = {
  "cuttofo_skill_interfaces::action",  // message namespace
  "ExecuteTofuVerticalCut_GetResult_Response",  // message name
  2,  // number of fields
  sizeof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_GetResult_Response),
  ExecuteTofuVerticalCut_GetResult_Response_message_member_array,  // message members
  ExecuteTofuVerticalCut_GetResult_Response_init_function,  // function to initialize message memory (memory has to be allocated)
  ExecuteTofuVerticalCut_GetResult_Response_fini_function  // function to terminate message instance (will not free memory)
};

static const rosidl_message_type_support_t ExecuteTofuVerticalCut_GetResult_Response_message_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &ExecuteTofuVerticalCut_GetResult_Response_message_members,
  get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace action

}  // namespace cuttofo_skill_interfaces


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_GetResult_Response>()
{
  return &::cuttofo_skill_interfaces::action::rosidl_typesupport_introspection_cpp::ExecuteTofuVerticalCut_GetResult_Response_message_type_support_handle;
}

}  // namespace rosidl_typesupport_introspection_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, cuttofo_skill_interfaces, action, ExecuteTofuVerticalCut_GetResult_Response)() {
  return &::cuttofo_skill_interfaces::action::rosidl_typesupport_introspection_cpp::ExecuteTofuVerticalCut_GetResult_Response_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif

// already included above
// #include "rosidl_runtime_c/service_type_support_struct.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_cpp/service_type_support.hpp"
// already included above
// #include "rosidl_typesupport_interface/macros.h"
// already included above
// #include "rosidl_typesupport_introspection_cpp/visibility_control.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_vertical_cut__struct.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/message_type_support_decl.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/service_introspection.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/service_type_support_decl.hpp"

namespace cuttofo_skill_interfaces
{

namespace action
{

namespace rosidl_typesupport_introspection_cpp
{

// this is intentionally not const to allow initialization later to prevent an initialization race
static ::rosidl_typesupport_introspection_cpp::ServiceMembers ExecuteTofuVerticalCut_GetResult_service_members = {
  "cuttofo_skill_interfaces::action",  // service namespace
  "ExecuteTofuVerticalCut_GetResult",  // service name
  // these two fields are initialized below on the first access
  // see get_service_type_support_handle<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_GetResult>()
  nullptr,  // request message
  nullptr  // response message
};

static const rosidl_service_type_support_t ExecuteTofuVerticalCut_GetResult_service_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &ExecuteTofuVerticalCut_GetResult_service_members,
  get_service_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace action

}  // namespace cuttofo_skill_interfaces


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_service_type_support_t *
get_service_type_support_handle<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_GetResult>()
{
  // get a handle to the value to be returned
  auto service_type_support =
    &::cuttofo_skill_interfaces::action::rosidl_typesupport_introspection_cpp::ExecuteTofuVerticalCut_GetResult_service_type_support_handle;
  // get a non-const and properly typed version of the data void *
  auto service_members = const_cast<::rosidl_typesupport_introspection_cpp::ServiceMembers *>(
    static_cast<const ::rosidl_typesupport_introspection_cpp::ServiceMembers *>(
      service_type_support->data));
  // make sure that both the request_members_ and the response_members_ are initialized
  // if they are not, initialize them
  if (
    service_members->request_members_ == nullptr ||
    service_members->response_members_ == nullptr)
  {
    // initialize the request_members_ with the static function from the external library
    service_members->request_members_ = static_cast<
      const ::rosidl_typesupport_introspection_cpp::MessageMembers *
      >(
      ::rosidl_typesupport_introspection_cpp::get_message_type_support_handle<
        ::cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_GetResult_Request
      >()->data
      );
    // initialize the response_members_ with the static function from the external library
    service_members->response_members_ = static_cast<
      const ::rosidl_typesupport_introspection_cpp::MessageMembers *
      >(
      ::rosidl_typesupport_introspection_cpp::get_message_type_support_handle<
        ::cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_GetResult_Response
      >()->data
      );
  }
  // finally return the properly initialized service_type_support handle
  return service_type_support;
}

}  // namespace rosidl_typesupport_introspection_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, cuttofo_skill_interfaces, action, ExecuteTofuVerticalCut_GetResult)() {
  return ::rosidl_typesupport_introspection_cpp::get_service_type_support_handle<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_GetResult>();
}

#ifdef __cplusplus
}
#endif

// already included above
// #include "array"
// already included above
// #include "cstddef"
// already included above
// #include "string"
// already included above
// #include "vector"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_interface/macros.h"
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_tofu_vertical_cut__struct.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/field_types.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/message_introspection.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/message_type_support_decl.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/visibility_control.h"

namespace cuttofo_skill_interfaces
{

namespace action
{

namespace rosidl_typesupport_introspection_cpp
{

void ExecuteTofuVerticalCut_FeedbackMessage_init_function(
  void * message_memory, rosidl_runtime_cpp::MessageInitialization _init)
{
  new (message_memory) cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_FeedbackMessage(_init);
}

void ExecuteTofuVerticalCut_FeedbackMessage_fini_function(void * message_memory)
{
  auto typed_message = static_cast<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_FeedbackMessage *>(message_memory);
  typed_message->~ExecuteTofuVerticalCut_FeedbackMessage();
}

static const ::rosidl_typesupport_introspection_cpp::MessageMember ExecuteTofuVerticalCut_FeedbackMessage_message_member_array[2] = {
  {
    "goal_id",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    ::rosidl_typesupport_introspection_cpp::get_message_type_support_handle<unique_identifier_msgs::msg::UUID>(),  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_FeedbackMessage, goal_id),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "feedback",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    ::rosidl_typesupport_introspection_cpp::get_message_type_support_handle<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_Feedback>(),  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_FeedbackMessage, feedback),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  }
};

static const ::rosidl_typesupport_introspection_cpp::MessageMembers ExecuteTofuVerticalCut_FeedbackMessage_message_members = {
  "cuttofo_skill_interfaces::action",  // message namespace
  "ExecuteTofuVerticalCut_FeedbackMessage",  // message name
  2,  // number of fields
  sizeof(cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_FeedbackMessage),
  ExecuteTofuVerticalCut_FeedbackMessage_message_member_array,  // message members
  ExecuteTofuVerticalCut_FeedbackMessage_init_function,  // function to initialize message memory (memory has to be allocated)
  ExecuteTofuVerticalCut_FeedbackMessage_fini_function  // function to terminate message instance (will not free memory)
};

static const rosidl_message_type_support_t ExecuteTofuVerticalCut_FeedbackMessage_message_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &ExecuteTofuVerticalCut_FeedbackMessage_message_members,
  get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace action

}  // namespace cuttofo_skill_interfaces


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<cuttofo_skill_interfaces::action::ExecuteTofuVerticalCut_FeedbackMessage>()
{
  return &::cuttofo_skill_interfaces::action::rosidl_typesupport_introspection_cpp::ExecuteTofuVerticalCut_FeedbackMessage_message_type_support_handle;
}

}  // namespace rosidl_typesupport_introspection_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, cuttofo_skill_interfaces, action, ExecuteTofuVerticalCut_FeedbackMessage)() {
  return &::cuttofo_skill_interfaces::action::rosidl_typesupport_introspection_cpp::ExecuteTofuVerticalCut_FeedbackMessage_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif
