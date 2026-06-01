// generated from rosidl_typesupport_cpp/resource/idl__type_support.cpp.em
// with input from cuttofo_lbot_interfaces:msg/TofuState.idl
// generated code does not contain a copyright notice

#include "cstddef"
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "cuttofo_lbot_interfaces/msg/detail/tofu_state__struct.hpp"
#include "rosidl_typesupport_cpp/identifier.hpp"
#include "rosidl_typesupport_cpp/message_type_support.hpp"
#include "rosidl_typesupport_c/type_support_map.h"
#include "rosidl_typesupport_cpp/message_type_support_dispatch.hpp"
#include "rosidl_typesupport_cpp/visibility_control.h"
#include "rosidl_typesupport_interface/macros.h"

namespace cuttofo_lbot_interfaces
{

namespace msg
{

namespace rosidl_typesupport_cpp
{

typedef struct _TofuState_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _TofuState_type_support_ids_t;

static const _TofuState_type_support_ids_t _TofuState_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _TofuState_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _TofuState_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _TofuState_type_support_symbol_names_t _TofuState_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, cuttofo_lbot_interfaces, msg, TofuState)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, cuttofo_lbot_interfaces, msg, TofuState)),
  }
};

typedef struct _TofuState_type_support_data_t
{
  void * data[2];
} _TofuState_type_support_data_t;

static _TofuState_type_support_data_t _TofuState_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _TofuState_message_typesupport_map = {
  2,
  "cuttofo_lbot_interfaces",
  &_TofuState_message_typesupport_ids.typesupport_identifier[0],
  &_TofuState_message_typesupport_symbol_names.symbol_name[0],
  &_TofuState_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t TofuState_message_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_TofuState_message_typesupport_map),
  ::rosidl_typesupport_cpp::get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace msg

}  // namespace cuttofo_lbot_interfaces

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<cuttofo_lbot_interfaces::msg::TofuState>()
{
  return &::cuttofo_lbot_interfaces::msg::rosidl_typesupport_cpp::TofuState_message_type_support_handle;
}

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_cpp, cuttofo_lbot_interfaces, msg, TofuState)() {
  return get_message_type_support_handle<cuttofo_lbot_interfaces::msg::TofuState>();
}

#ifdef __cplusplus
}
#endif
}  // namespace rosidl_typesupport_cpp
