// generated from rosidl_typesupport_c/resource/idl__type_support.cpp.em
// with input from dexbot_interfaces_low:srv/HandSetVelocity.idl
// generated code does not contain a copyright notice

#include "cstddef"
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "dexbot_interfaces_low/srv/detail/hand_set_velocity__struct.h"
#include "dexbot_interfaces_low/srv/detail/hand_set_velocity__type_support.h"
#include "rosidl_typesupport_c/identifier.h"
#include "rosidl_typesupport_c/message_type_support_dispatch.h"
#include "rosidl_typesupport_c/type_support_map.h"
#include "rosidl_typesupport_c/visibility_control.h"
#include "rosidl_typesupport_interface/macros.h"

namespace dexbot_interfaces_low
{

namespace srv
{

namespace rosidl_typesupport_c
{

typedef struct _HandSetVelocity_Request_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _HandSetVelocity_Request_type_support_ids_t;

static const _HandSetVelocity_Request_type_support_ids_t _HandSetVelocity_Request_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_c",  // ::rosidl_typesupport_fastrtps_c::typesupport_identifier,
    "rosidl_typesupport_introspection_c",  // ::rosidl_typesupport_introspection_c::typesupport_identifier,
  }
};

typedef struct _HandSetVelocity_Request_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _HandSetVelocity_Request_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _HandSetVelocity_Request_type_support_symbol_names_t _HandSetVelocity_Request_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, dexbot_interfaces_low, srv, HandSetVelocity_Request)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, HandSetVelocity_Request)),
  }
};

typedef struct _HandSetVelocity_Request_type_support_data_t
{
  void * data[2];
} _HandSetVelocity_Request_type_support_data_t;

static _HandSetVelocity_Request_type_support_data_t _HandSetVelocity_Request_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _HandSetVelocity_Request_message_typesupport_map = {
  2,
  "dexbot_interfaces_low",
  &_HandSetVelocity_Request_message_typesupport_ids.typesupport_identifier[0],
  &_HandSetVelocity_Request_message_typesupport_symbol_names.symbol_name[0],
  &_HandSetVelocity_Request_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t HandSetVelocity_Request_message_type_support_handle = {
  rosidl_typesupport_c__typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_HandSetVelocity_Request_message_typesupport_map),
  rosidl_typesupport_c__get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_c

}  // namespace srv

}  // namespace dexbot_interfaces_low

#ifdef __cplusplus
extern "C"
{
#endif

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_c, dexbot_interfaces_low, srv, HandSetVelocity_Request)() {
  return &::dexbot_interfaces_low::srv::rosidl_typesupport_c::HandSetVelocity_Request_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif

// already included above
// #include "cstddef"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/hand_set_velocity__struct.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/hand_set_velocity__type_support.h"
// already included above
// #include "rosidl_typesupport_c/identifier.h"
// already included above
// #include "rosidl_typesupport_c/message_type_support_dispatch.h"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_c/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace dexbot_interfaces_low
{

namespace srv
{

namespace rosidl_typesupport_c
{

typedef struct _HandSetVelocity_Response_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _HandSetVelocity_Response_type_support_ids_t;

static const _HandSetVelocity_Response_type_support_ids_t _HandSetVelocity_Response_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_c",  // ::rosidl_typesupport_fastrtps_c::typesupport_identifier,
    "rosidl_typesupport_introspection_c",  // ::rosidl_typesupport_introspection_c::typesupport_identifier,
  }
};

typedef struct _HandSetVelocity_Response_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _HandSetVelocity_Response_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _HandSetVelocity_Response_type_support_symbol_names_t _HandSetVelocity_Response_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, dexbot_interfaces_low, srv, HandSetVelocity_Response)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, HandSetVelocity_Response)),
  }
};

typedef struct _HandSetVelocity_Response_type_support_data_t
{
  void * data[2];
} _HandSetVelocity_Response_type_support_data_t;

static _HandSetVelocity_Response_type_support_data_t _HandSetVelocity_Response_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _HandSetVelocity_Response_message_typesupport_map = {
  2,
  "dexbot_interfaces_low",
  &_HandSetVelocity_Response_message_typesupport_ids.typesupport_identifier[0],
  &_HandSetVelocity_Response_message_typesupport_symbol_names.symbol_name[0],
  &_HandSetVelocity_Response_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t HandSetVelocity_Response_message_type_support_handle = {
  rosidl_typesupport_c__typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_HandSetVelocity_Response_message_typesupport_map),
  rosidl_typesupport_c__get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_c

}  // namespace srv

}  // namespace dexbot_interfaces_low

#ifdef __cplusplus
extern "C"
{
#endif

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_c, dexbot_interfaces_low, srv, HandSetVelocity_Response)() {
  return &::dexbot_interfaces_low::srv::rosidl_typesupport_c::HandSetVelocity_Response_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif

// already included above
// #include "cstddef"
#include "rosidl_runtime_c/service_type_support_struct.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/hand_set_velocity__type_support.h"
// already included above
// #include "rosidl_typesupport_c/identifier.h"
#include "rosidl_typesupport_c/service_type_support_dispatch.h"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace dexbot_interfaces_low
{

namespace srv
{

namespace rosidl_typesupport_c
{

typedef struct _HandSetVelocity_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _HandSetVelocity_type_support_ids_t;

static const _HandSetVelocity_type_support_ids_t _HandSetVelocity_service_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_c",  // ::rosidl_typesupport_fastrtps_c::typesupport_identifier,
    "rosidl_typesupport_introspection_c",  // ::rosidl_typesupport_introspection_c::typesupport_identifier,
  }
};

typedef struct _HandSetVelocity_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _HandSetVelocity_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _HandSetVelocity_type_support_symbol_names_t _HandSetVelocity_service_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, dexbot_interfaces_low, srv, HandSetVelocity)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_c, dexbot_interfaces_low, srv, HandSetVelocity)),
  }
};

typedef struct _HandSetVelocity_type_support_data_t
{
  void * data[2];
} _HandSetVelocity_type_support_data_t;

static _HandSetVelocity_type_support_data_t _HandSetVelocity_service_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _HandSetVelocity_service_typesupport_map = {
  2,
  "dexbot_interfaces_low",
  &_HandSetVelocity_service_typesupport_ids.typesupport_identifier[0],
  &_HandSetVelocity_service_typesupport_symbol_names.symbol_name[0],
  &_HandSetVelocity_service_typesupport_data.data[0],
};

static const rosidl_service_type_support_t HandSetVelocity_service_type_support_handle = {
  rosidl_typesupport_c__typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_HandSetVelocity_service_typesupport_map),
  rosidl_typesupport_c__get_service_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_c

}  // namespace srv

}  // namespace dexbot_interfaces_low

#ifdef __cplusplus
extern "C"
{
#endif

const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_c, dexbot_interfaces_low, srv, HandSetVelocity)() {
  return &::dexbot_interfaces_low::srv::rosidl_typesupport_c::HandSetVelocity_service_type_support_handle;
}

#ifdef __cplusplus
}
#endif
