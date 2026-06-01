// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from dexbot_interfaces_low:srv/StartCartesianJog.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "dexbot_interfaces_low/srv/detail/start_cartesian_jog__rosidl_typesupport_introspection_c.h"
#include "dexbot_interfaces_low/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "dexbot_interfaces_low/srv/detail/start_cartesian_jog__functions.h"
#include "dexbot_interfaces_low/srv/detail/start_cartesian_jog__struct.h"


// Include directives for member types
// Member `axis`
#include "rosidl_runtime_c/string_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void dexbot_interfaces_low__srv__StartCartesianJog_Request__rosidl_typesupport_introspection_c__StartCartesianJog_Request_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  dexbot_interfaces_low__srv__StartCartesianJog_Request__init(message_memory);
}

void dexbot_interfaces_low__srv__StartCartesianJog_Request__rosidl_typesupport_introspection_c__StartCartesianJog_Request_fini_function(void * message_memory)
{
  dexbot_interfaces_low__srv__StartCartesianJog_Request__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember dexbot_interfaces_low__srv__StartCartesianJog_Request__rosidl_typesupport_introspection_c__StartCartesianJog_Request_message_member_array[7] = {
  {
    "axis",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__StartCartesianJog_Request, axis),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "direction",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__StartCartesianJog_Request, direction),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "step_mm",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__StartCartesianJog_Request, step_mm),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "rate_hz",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__StartCartesianJog_Request, rate_hz),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "speed",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__StartCartesianJog_Request, speed),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "use_orientation",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__StartCartesianJog_Request, use_orientation),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "z_floor",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__StartCartesianJog_Request, z_floor),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers dexbot_interfaces_low__srv__StartCartesianJog_Request__rosidl_typesupport_introspection_c__StartCartesianJog_Request_message_members = {
  "dexbot_interfaces_low__srv",  // message namespace
  "StartCartesianJog_Request",  // message name
  7,  // number of fields
  sizeof(dexbot_interfaces_low__srv__StartCartesianJog_Request),
  dexbot_interfaces_low__srv__StartCartesianJog_Request__rosidl_typesupport_introspection_c__StartCartesianJog_Request_message_member_array,  // message members
  dexbot_interfaces_low__srv__StartCartesianJog_Request__rosidl_typesupport_introspection_c__StartCartesianJog_Request_init_function,  // function to initialize message memory (memory has to be allocated)
  dexbot_interfaces_low__srv__StartCartesianJog_Request__rosidl_typesupport_introspection_c__StartCartesianJog_Request_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t dexbot_interfaces_low__srv__StartCartesianJog_Request__rosidl_typesupport_introspection_c__StartCartesianJog_Request_message_type_support_handle = {
  0,
  &dexbot_interfaces_low__srv__StartCartesianJog_Request__rosidl_typesupport_introspection_c__StartCartesianJog_Request_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_dexbot_interfaces_low
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, StartCartesianJog_Request)() {
  if (!dexbot_interfaces_low__srv__StartCartesianJog_Request__rosidl_typesupport_introspection_c__StartCartesianJog_Request_message_type_support_handle.typesupport_identifier) {
    dexbot_interfaces_low__srv__StartCartesianJog_Request__rosidl_typesupport_introspection_c__StartCartesianJog_Request_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &dexbot_interfaces_low__srv__StartCartesianJog_Request__rosidl_typesupport_introspection_c__StartCartesianJog_Request_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// already included above
// #include <stddef.h>
// already included above
// #include "dexbot_interfaces_low/srv/detail/start_cartesian_jog__rosidl_typesupport_introspection_c.h"
// already included above
// #include "dexbot_interfaces_low/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "rosidl_typesupport_introspection_c/field_types.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
// already included above
// #include "rosidl_typesupport_introspection_c/message_introspection.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/start_cartesian_jog__functions.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/start_cartesian_jog__struct.h"


// Include directives for member types
// Member `message`
// already included above
// #include "rosidl_runtime_c/string_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void dexbot_interfaces_low__srv__StartCartesianJog_Response__rosidl_typesupport_introspection_c__StartCartesianJog_Response_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  dexbot_interfaces_low__srv__StartCartesianJog_Response__init(message_memory);
}

void dexbot_interfaces_low__srv__StartCartesianJog_Response__rosidl_typesupport_introspection_c__StartCartesianJog_Response_fini_function(void * message_memory)
{
  dexbot_interfaces_low__srv__StartCartesianJog_Response__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember dexbot_interfaces_low__srv__StartCartesianJog_Response__rosidl_typesupport_introspection_c__StartCartesianJog_Response_message_member_array[2] = {
  {
    "success",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__StartCartesianJog_Response, success),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "message",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(dexbot_interfaces_low__srv__StartCartesianJog_Response, message),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers dexbot_interfaces_low__srv__StartCartesianJog_Response__rosidl_typesupport_introspection_c__StartCartesianJog_Response_message_members = {
  "dexbot_interfaces_low__srv",  // message namespace
  "StartCartesianJog_Response",  // message name
  2,  // number of fields
  sizeof(dexbot_interfaces_low__srv__StartCartesianJog_Response),
  dexbot_interfaces_low__srv__StartCartesianJog_Response__rosidl_typesupport_introspection_c__StartCartesianJog_Response_message_member_array,  // message members
  dexbot_interfaces_low__srv__StartCartesianJog_Response__rosidl_typesupport_introspection_c__StartCartesianJog_Response_init_function,  // function to initialize message memory (memory has to be allocated)
  dexbot_interfaces_low__srv__StartCartesianJog_Response__rosidl_typesupport_introspection_c__StartCartesianJog_Response_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t dexbot_interfaces_low__srv__StartCartesianJog_Response__rosidl_typesupport_introspection_c__StartCartesianJog_Response_message_type_support_handle = {
  0,
  &dexbot_interfaces_low__srv__StartCartesianJog_Response__rosidl_typesupport_introspection_c__StartCartesianJog_Response_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_dexbot_interfaces_low
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, StartCartesianJog_Response)() {
  if (!dexbot_interfaces_low__srv__StartCartesianJog_Response__rosidl_typesupport_introspection_c__StartCartesianJog_Response_message_type_support_handle.typesupport_identifier) {
    dexbot_interfaces_low__srv__StartCartesianJog_Response__rosidl_typesupport_introspection_c__StartCartesianJog_Response_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &dexbot_interfaces_low__srv__StartCartesianJog_Response__rosidl_typesupport_introspection_c__StartCartesianJog_Response_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

#include "rosidl_runtime_c/service_type_support_struct.h"
// already included above
// #include "dexbot_interfaces_low/msg/rosidl_typesupport_introspection_c__visibility_control.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/start_cartesian_jog__rosidl_typesupport_introspection_c.h"
// already included above
// #include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/service_introspection.h"

// this is intentionally not const to allow initialization later to prevent an initialization race
static rosidl_typesupport_introspection_c__ServiceMembers dexbot_interfaces_low__srv__detail__start_cartesian_jog__rosidl_typesupport_introspection_c__StartCartesianJog_service_members = {
  "dexbot_interfaces_low__srv",  // service namespace
  "StartCartesianJog",  // service name
  // these two fields are initialized below on the first access
  NULL,  // request message
  // dexbot_interfaces_low__srv__detail__start_cartesian_jog__rosidl_typesupport_introspection_c__StartCartesianJog_Request_message_type_support_handle,
  NULL  // response message
  // dexbot_interfaces_low__srv__detail__start_cartesian_jog__rosidl_typesupport_introspection_c__StartCartesianJog_Response_message_type_support_handle
};

static rosidl_service_type_support_t dexbot_interfaces_low__srv__detail__start_cartesian_jog__rosidl_typesupport_introspection_c__StartCartesianJog_service_type_support_handle = {
  0,
  &dexbot_interfaces_low__srv__detail__start_cartesian_jog__rosidl_typesupport_introspection_c__StartCartesianJog_service_members,
  get_service_typesupport_handle_function,
};

// Forward declaration of request/response type support functions
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, StartCartesianJog_Request)();

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, StartCartesianJog_Response)();

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_dexbot_interfaces_low
const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, StartCartesianJog)() {
  if (!dexbot_interfaces_low__srv__detail__start_cartesian_jog__rosidl_typesupport_introspection_c__StartCartesianJog_service_type_support_handle.typesupport_identifier) {
    dexbot_interfaces_low__srv__detail__start_cartesian_jog__rosidl_typesupport_introspection_c__StartCartesianJog_service_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  rosidl_typesupport_introspection_c__ServiceMembers * service_members =
    (rosidl_typesupport_introspection_c__ServiceMembers *)dexbot_interfaces_low__srv__detail__start_cartesian_jog__rosidl_typesupport_introspection_c__StartCartesianJog_service_type_support_handle.data;

  if (!service_members->request_members_) {
    service_members->request_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, StartCartesianJog_Request)()->data;
  }
  if (!service_members->response_members_) {
    service_members->response_members_ =
      (const rosidl_typesupport_introspection_c__MessageMembers *)
      ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, StartCartesianJog_Response)()->data;
  }

  return &dexbot_interfaces_low__srv__detail__start_cartesian_jog__rosidl_typesupport_introspection_c__StartCartesianJog_service_type_support_handle;
}
