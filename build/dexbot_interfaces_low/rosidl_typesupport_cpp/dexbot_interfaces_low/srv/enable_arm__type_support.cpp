// generated from rosidl_typesupport_cpp/resource/idl__type_support.cpp.em
// with input from dexbot_interfaces_low:srv/EnableArm.idl
// generated code does not contain a copyright notice

#include "cstddef"
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "dexbot_interfaces_low/srv/detail/enable_arm__struct.hpp"
#include "rosidl_typesupport_cpp/identifier.hpp"
#include "rosidl_typesupport_cpp/message_type_support.hpp"
#include "rosidl_typesupport_c/type_support_map.h"
#include "rosidl_typesupport_cpp/message_type_support_dispatch.hpp"
#include "rosidl_typesupport_cpp/visibility_control.h"
#include "rosidl_typesupport_interface/macros.h"

namespace dexbot_interfaces_low
{

namespace srv
{

namespace rosidl_typesupport_cpp
{

typedef struct _EnableArm_Request_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _EnableArm_Request_type_support_ids_t;

static const _EnableArm_Request_type_support_ids_t _EnableArm_Request_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _EnableArm_Request_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _EnableArm_Request_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _EnableArm_Request_type_support_symbol_names_t _EnableArm_Request_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, dexbot_interfaces_low, srv, EnableArm_Request)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, dexbot_interfaces_low, srv, EnableArm_Request)),
  }
};

typedef struct _EnableArm_Request_type_support_data_t
{
  void * data[2];
} _EnableArm_Request_type_support_data_t;

static _EnableArm_Request_type_support_data_t _EnableArm_Request_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _EnableArm_Request_message_typesupport_map = {
  2,
  "dexbot_interfaces_low",
  &_EnableArm_Request_message_typesupport_ids.typesupport_identifier[0],
  &_EnableArm_Request_message_typesupport_symbol_names.symbol_name[0],
  &_EnableArm_Request_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t EnableArm_Request_message_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_EnableArm_Request_message_typesupport_map),
  ::rosidl_typesupport_cpp::get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace srv

}  // namespace dexbot_interfaces_low

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<dexbot_interfaces_low::srv::EnableArm_Request>()
{
  return &::dexbot_interfaces_low::srv::rosidl_typesupport_cpp::EnableArm_Request_message_type_support_handle;
}

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_cpp, dexbot_interfaces_low, srv, EnableArm_Request)() {
  return get_message_type_support_handle<dexbot_interfaces_low::srv::EnableArm_Request>();
}

#ifdef __cplusplus
}
#endif
}  // namespace rosidl_typesupport_cpp

// already included above
// #include "cstddef"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/enable_arm__struct.hpp"
// already included above
// #include "rosidl_typesupport_cpp/identifier.hpp"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support.hpp"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_cpp/message_type_support_dispatch.hpp"
// already included above
// #include "rosidl_typesupport_cpp/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace dexbot_interfaces_low
{

namespace srv
{

namespace rosidl_typesupport_cpp
{

typedef struct _EnableArm_Response_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _EnableArm_Response_type_support_ids_t;

static const _EnableArm_Response_type_support_ids_t _EnableArm_Response_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _EnableArm_Response_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _EnableArm_Response_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _EnableArm_Response_type_support_symbol_names_t _EnableArm_Response_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, dexbot_interfaces_low, srv, EnableArm_Response)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, dexbot_interfaces_low, srv, EnableArm_Response)),
  }
};

typedef struct _EnableArm_Response_type_support_data_t
{
  void * data[2];
} _EnableArm_Response_type_support_data_t;

static _EnableArm_Response_type_support_data_t _EnableArm_Response_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _EnableArm_Response_message_typesupport_map = {
  2,
  "dexbot_interfaces_low",
  &_EnableArm_Response_message_typesupport_ids.typesupport_identifier[0],
  &_EnableArm_Response_message_typesupport_symbol_names.symbol_name[0],
  &_EnableArm_Response_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t EnableArm_Response_message_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_EnableArm_Response_message_typesupport_map),
  ::rosidl_typesupport_cpp::get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace srv

}  // namespace dexbot_interfaces_low

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<dexbot_interfaces_low::srv::EnableArm_Response>()
{
  return &::dexbot_interfaces_low::srv::rosidl_typesupport_cpp::EnableArm_Response_message_type_support_handle;
}

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_cpp, dexbot_interfaces_low, srv, EnableArm_Response)() {
  return get_message_type_support_handle<dexbot_interfaces_low::srv::EnableArm_Response>();
}

#ifdef __cplusplus
}
#endif
}  // namespace rosidl_typesupport_cpp

// already included above
// #include "cstddef"
#include "rosidl_runtime_c/service_type_support_struct.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/enable_arm__struct.hpp"
// already included above
// #include "rosidl_typesupport_cpp/identifier.hpp"
#include "rosidl_typesupport_cpp/service_type_support.hpp"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
#include "rosidl_typesupport_cpp/service_type_support_dispatch.hpp"
// already included above
// #include "rosidl_typesupport_cpp/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace dexbot_interfaces_low
{

namespace srv
{

namespace rosidl_typesupport_cpp
{

typedef struct _EnableArm_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _EnableArm_type_support_ids_t;

static const _EnableArm_type_support_ids_t _EnableArm_service_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _EnableArm_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _EnableArm_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _EnableArm_type_support_symbol_names_t _EnableArm_service_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, dexbot_interfaces_low, srv, EnableArm)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, dexbot_interfaces_low, srv, EnableArm)),
  }
};

typedef struct _EnableArm_type_support_data_t
{
  void * data[2];
} _EnableArm_type_support_data_t;

static _EnableArm_type_support_data_t _EnableArm_service_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _EnableArm_service_typesupport_map = {
  2,
  "dexbot_interfaces_low",
  &_EnableArm_service_typesupport_ids.typesupport_identifier[0],
  &_EnableArm_service_typesupport_symbol_names.symbol_name[0],
  &_EnableArm_service_typesupport_data.data[0],
};

static const rosidl_service_type_support_t EnableArm_service_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_EnableArm_service_typesupport_map),
  ::rosidl_typesupport_cpp::get_service_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace srv

}  // namespace dexbot_interfaces_low

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_service_type_support_t *
get_service_type_support_handle<dexbot_interfaces_low::srv::EnableArm>()
{
  return &::dexbot_interfaces_low::srv::rosidl_typesupport_cpp::EnableArm_service_type_support_handle;
}

}  // namespace rosidl_typesupport_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_cpp, dexbot_interfaces_low, srv, EnableArm)() {
  return ::rosidl_typesupport_cpp::get_service_type_support_handle<dexbot_interfaces_low::srv::EnableArm>();
}

#ifdef __cplusplus
}
#endif
