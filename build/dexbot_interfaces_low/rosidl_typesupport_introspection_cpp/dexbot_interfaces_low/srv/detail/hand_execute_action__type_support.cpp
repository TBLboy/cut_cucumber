// generated from rosidl_typesupport_introspection_cpp/resource/idl__type_support.cpp.em
// with input from dexbot_interfaces_low:srv/HandExecuteAction.idl
// generated code does not contain a copyright notice

#include "array"
#include "cstddef"
#include "string"
#include "vector"
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_typesupport_cpp/message_type_support.hpp"
#include "rosidl_typesupport_interface/macros.h"
#include "dexbot_interfaces_low/srv/detail/hand_execute_action__struct.hpp"
#include "rosidl_typesupport_introspection_cpp/field_types.hpp"
#include "rosidl_typesupport_introspection_cpp/identifier.hpp"
#include "rosidl_typesupport_introspection_cpp/message_introspection.hpp"
#include "rosidl_typesupport_introspection_cpp/message_type_support_decl.hpp"
#include "rosidl_typesupport_introspection_cpp/visibility_control.h"

namespace dexbot_interfaces_low
{

namespace srv
{

namespace rosidl_typesupport_introspection_cpp
{

void HandExecuteAction_Request_init_function(
  void * message_memory, rosidl_runtime_cpp::MessageInitialization _init)
{
  new (message_memory) dexbot_interfaces_low::srv::HandExecuteAction_Request(_init);
}

void HandExecuteAction_Request_fini_function(void * message_memory)
{
  auto typed_message = static_cast<dexbot_interfaces_low::srv::HandExecuteAction_Request *>(message_memory);
  typed_message->~HandExecuteAction_Request();
}

static const ::rosidl_typesupport_introspection_cpp::MessageMember HandExecuteAction_Request_message_member_array[1] = {
  {
    "action_name",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low::srv::HandExecuteAction_Request, action_name),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  }
};

static const ::rosidl_typesupport_introspection_cpp::MessageMembers HandExecuteAction_Request_message_members = {
  "dexbot_interfaces_low::srv",  // message namespace
  "HandExecuteAction_Request",  // message name
  1,  // number of fields
  sizeof(dexbot_interfaces_low::srv::HandExecuteAction_Request),
  HandExecuteAction_Request_message_member_array,  // message members
  HandExecuteAction_Request_init_function,  // function to initialize message memory (memory has to be allocated)
  HandExecuteAction_Request_fini_function  // function to terminate message instance (will not free memory)
};

static const rosidl_message_type_support_t HandExecuteAction_Request_message_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &HandExecuteAction_Request_message_members,
  get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace srv

}  // namespace dexbot_interfaces_low


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<dexbot_interfaces_low::srv::HandExecuteAction_Request>()
{
  return &::dexbot_interfaces_low::srv::rosidl_typesupport_introspection_cpp::HandExecuteAction_Request_message_type_support_handle;
}

}  // namespace rosidl_typesupport_introspection_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, dexbot_interfaces_low, srv, HandExecuteAction_Request)() {
  return &::dexbot_interfaces_low::srv::rosidl_typesupport_introspection_cpp::HandExecuteAction_Request_message_type_support_handle;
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
// #include "dexbot_interfaces_low/srv/detail/hand_execute_action__struct.hpp"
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

namespace dexbot_interfaces_low
{

namespace srv
{

namespace rosidl_typesupport_introspection_cpp
{

void HandExecuteAction_Response_init_function(
  void * message_memory, rosidl_runtime_cpp::MessageInitialization _init)
{
  new (message_memory) dexbot_interfaces_low::srv::HandExecuteAction_Response(_init);
}

void HandExecuteAction_Response_fini_function(void * message_memory)
{
  auto typed_message = static_cast<dexbot_interfaces_low::srv::HandExecuteAction_Response *>(message_memory);
  typed_message->~HandExecuteAction_Response();
}

static const ::rosidl_typesupport_introspection_cpp::MessageMember HandExecuteAction_Response_message_member_array[2] = {
  {
    "success",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low::srv::HandExecuteAction_Response, success),  // bytes offset in struct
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
    offsetof(dexbot_interfaces_low::srv::HandExecuteAction_Response, message),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  }
};

static const ::rosidl_typesupport_introspection_cpp::MessageMembers HandExecuteAction_Response_message_members = {
  "dexbot_interfaces_low::srv",  // message namespace
  "HandExecuteAction_Response",  // message name
  2,  // number of fields
  sizeof(dexbot_interfaces_low::srv::HandExecuteAction_Response),
  HandExecuteAction_Response_message_member_array,  // message members
  HandExecuteAction_Response_init_function,  // function to initialize message memory (memory has to be allocated)
  HandExecuteAction_Response_fini_function  // function to terminate message instance (will not free memory)
};

static const rosidl_message_type_support_t HandExecuteAction_Response_message_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &HandExecuteAction_Response_message_members,
  get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace srv

}  // namespace dexbot_interfaces_low


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<dexbot_interfaces_low::srv::HandExecuteAction_Response>()
{
  return &::dexbot_interfaces_low::srv::rosidl_typesupport_introspection_cpp::HandExecuteAction_Response_message_type_support_handle;
}

}  // namespace rosidl_typesupport_introspection_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, dexbot_interfaces_low, srv, HandExecuteAction_Response)() {
  return &::dexbot_interfaces_low::srv::rosidl_typesupport_introspection_cpp::HandExecuteAction_Response_message_type_support_handle;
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
// #include "dexbot_interfaces_low/srv/detail/hand_execute_action__struct.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_introspection_cpp/message_type_support_decl.hpp"
#include "rosidl_typesupport_introspection_cpp/service_introspection.hpp"
#include "rosidl_typesupport_introspection_cpp/service_type_support_decl.hpp"

namespace dexbot_interfaces_low
{

namespace srv
{

namespace rosidl_typesupport_introspection_cpp
{

// this is intentionally not const to allow initialization later to prevent an initialization race
static ::rosidl_typesupport_introspection_cpp::ServiceMembers HandExecuteAction_service_members = {
  "dexbot_interfaces_low::srv",  // service namespace
  "HandExecuteAction",  // service name
  // these two fields are initialized below on the first access
  // see get_service_type_support_handle<dexbot_interfaces_low::srv::HandExecuteAction>()
  nullptr,  // request message
  nullptr  // response message
};

static const rosidl_service_type_support_t HandExecuteAction_service_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &HandExecuteAction_service_members,
  get_service_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace srv

}  // namespace dexbot_interfaces_low


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_service_type_support_t *
get_service_type_support_handle<dexbot_interfaces_low::srv::HandExecuteAction>()
{
  // get a handle to the value to be returned
  auto service_type_support =
    &::dexbot_interfaces_low::srv::rosidl_typesupport_introspection_cpp::HandExecuteAction_service_type_support_handle;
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
        ::dexbot_interfaces_low::srv::HandExecuteAction_Request
      >()->data
      );
    // initialize the response_members_ with the static function from the external library
    service_members->response_members_ = static_cast<
      const ::rosidl_typesupport_introspection_cpp::MessageMembers *
      >(
      ::rosidl_typesupport_introspection_cpp::get_message_type_support_handle<
        ::dexbot_interfaces_low::srv::HandExecuteAction_Response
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
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, dexbot_interfaces_low, srv, HandExecuteAction)() {
  return ::rosidl_typesupport_introspection_cpp::get_service_type_support_handle<dexbot_interfaces_low::srv::HandExecuteAction>();
}

#ifdef __cplusplus
}
#endif
