// generated from rosidl_generator_py/resource/_idl_support.c.em
// with input from dexbot_interfaces_tool:msg/TaskState.idl
// generated code does not contain a copyright notice
#define NPY_NO_DEPRECATED_API NPY_1_7_API_VERSION
#include <Python.h>
#include <stdbool.h>
#ifndef _WIN32
# pragma GCC diagnostic push
# pragma GCC diagnostic ignored "-Wunused-function"
#endif
#include "numpy/ndarrayobject.h"
#ifndef _WIN32
# pragma GCC diagnostic pop
#endif
#include "rosidl_runtime_c/visibility_control.h"
#include "dexbot_interfaces_tool/msg/detail/task_state__struct.h"
#include "dexbot_interfaces_tool/msg/detail/task_state__functions.h"

#include "rosidl_runtime_c/string.h"
#include "rosidl_runtime_c/string_functions.h"

ROSIDL_GENERATOR_C_IMPORT
bool std_msgs__msg__header__convert_from_py(PyObject * _pymsg, void * _ros_message);
ROSIDL_GENERATOR_C_IMPORT
PyObject * std_msgs__msg__header__convert_to_py(void * raw_ros_message);
ROSIDL_GENERATOR_C_IMPORT
bool builtin_interfaces__msg__time__convert_from_py(PyObject * _pymsg, void * _ros_message);
ROSIDL_GENERATOR_C_IMPORT
PyObject * builtin_interfaces__msg__time__convert_to_py(void * raw_ros_message);

ROSIDL_GENERATOR_C_EXPORT
bool dexbot_interfaces_tool__msg__task_state__convert_from_py(PyObject * _pymsg, void * _ros_message)
{
  // check that the passed message is of the expected Python class
  {
    char full_classname_dest[49];
    {
      char * class_name = NULL;
      char * module_name = NULL;
      {
        PyObject * class_attr = PyObject_GetAttrString(_pymsg, "__class__");
        if (class_attr) {
          PyObject * name_attr = PyObject_GetAttrString(class_attr, "__name__");
          if (name_attr) {
            class_name = (char *)PyUnicode_1BYTE_DATA(name_attr);
            Py_DECREF(name_attr);
          }
          PyObject * module_attr = PyObject_GetAttrString(class_attr, "__module__");
          if (module_attr) {
            module_name = (char *)PyUnicode_1BYTE_DATA(module_attr);
            Py_DECREF(module_attr);
          }
          Py_DECREF(class_attr);
        }
      }
      if (!class_name || !module_name) {
        return false;
      }
      snprintf(full_classname_dest, sizeof(full_classname_dest), "%s.%s", module_name, class_name);
    }
    assert(strncmp("dexbot_interfaces_tool.msg._task_state.TaskState", full_classname_dest, 48) == 0);
  }
  dexbot_interfaces_tool__msg__TaskState * ros_message = _ros_message;
  {  // header
    PyObject * field = PyObject_GetAttrString(_pymsg, "header");
    if (!field) {
      return false;
    }
    if (!std_msgs__msg__header__convert_from_py(field, &ros_message->header)) {
      Py_DECREF(field);
      return false;
    }
    Py_DECREF(field);
  }
  {  // state
    PyObject * field = PyObject_GetAttrString(_pymsg, "state");
    if (!field) {
      return false;
    }
    assert(PyUnicode_Check(field));
    PyObject * encoded_field = PyUnicode_AsUTF8String(field);
    if (!encoded_field) {
      Py_DECREF(field);
      return false;
    }
    rosidl_runtime_c__String__assign(&ros_message->state, PyBytes_AS_STRING(encoded_field));
    Py_DECREF(encoded_field);
    Py_DECREF(field);
  }
  {  // previous_state
    PyObject * field = PyObject_GetAttrString(_pymsg, "previous_state");
    if (!field) {
      return false;
    }
    assert(PyUnicode_Check(field));
    PyObject * encoded_field = PyUnicode_AsUTF8String(field);
    if (!encoded_field) {
      Py_DECREF(field);
      return false;
    }
    rosidl_runtime_c__String__assign(&ros_message->previous_state, PyBytes_AS_STRING(encoded_field));
    Py_DECREF(encoded_field);
    Py_DECREF(field);
  }
  {  // state_entry_time
    PyObject * field = PyObject_GetAttrString(_pymsg, "state_entry_time");
    if (!field) {
      return false;
    }
    if (!builtin_interfaces__msg__time__convert_from_py(field, &ros_message->state_entry_time)) {
      Py_DECREF(field);
      return false;
    }
    Py_DECREF(field);
  }
  {  // state_duration
    PyObject * field = PyObject_GetAttrString(_pymsg, "state_duration");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->state_duration = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // detection_duration
    PyObject * field = PyObject_GetAttrString(_pymsg, "detection_duration");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->detection_duration = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // grasp_planning_duration
    PyObject * field = PyObject_GetAttrString(_pymsg, "grasp_planning_duration");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->grasp_planning_duration = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // grasp_execution_duration
    PyObject * field = PyObject_GetAttrString(_pymsg, "grasp_execution_duration");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->grasp_execution_duration = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // place_planning_duration
    PyObject * field = PyObject_GetAttrString(_pymsg, "place_planning_duration");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->place_planning_duration = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // place_execution_duration
    PyObject * field = PyObject_GetAttrString(_pymsg, "place_execution_duration");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->place_execution_duration = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // task_id
    PyObject * field = PyObject_GetAttrString(_pymsg, "task_id");
    if (!field) {
      return false;
    }
    assert(PyUnicode_Check(field));
    PyObject * encoded_field = PyUnicode_AsUTF8String(field);
    if (!encoded_field) {
      Py_DECREF(field);
      return false;
    }
    rosidl_runtime_c__String__assign(&ros_message->task_id, PyBytes_AS_STRING(encoded_field));
    Py_DECREF(encoded_field);
    Py_DECREF(field);
  }
  {  // object_id
    PyObject * field = PyObject_GetAttrString(_pymsg, "object_id");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->object_id = PyLong_AsUnsignedLong(field);
    Py_DECREF(field);
  }

  return true;
}

ROSIDL_GENERATOR_C_EXPORT
PyObject * dexbot_interfaces_tool__msg__task_state__convert_to_py(void * raw_ros_message)
{
  /* NOTE(esteve): Call constructor of TaskState */
  PyObject * _pymessage = NULL;
  {
    PyObject * pymessage_module = PyImport_ImportModule("dexbot_interfaces_tool.msg._task_state");
    assert(pymessage_module);
    PyObject * pymessage_class = PyObject_GetAttrString(pymessage_module, "TaskState");
    assert(pymessage_class);
    Py_DECREF(pymessage_module);
    _pymessage = PyObject_CallObject(pymessage_class, NULL);
    Py_DECREF(pymessage_class);
    if (!_pymessage) {
      return NULL;
    }
  }
  dexbot_interfaces_tool__msg__TaskState * ros_message = (dexbot_interfaces_tool__msg__TaskState *)raw_ros_message;
  {  // header
    PyObject * field = NULL;
    field = std_msgs__msg__header__convert_to_py(&ros_message->header);
    if (!field) {
      return NULL;
    }
    {
      int rc = PyObject_SetAttrString(_pymessage, "header", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // state
    PyObject * field = NULL;
    field = PyUnicode_DecodeUTF8(
      ros_message->state.data,
      strlen(ros_message->state.data),
      "replace");
    if (!field) {
      return NULL;
    }
    {
      int rc = PyObject_SetAttrString(_pymessage, "state", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // previous_state
    PyObject * field = NULL;
    field = PyUnicode_DecodeUTF8(
      ros_message->previous_state.data,
      strlen(ros_message->previous_state.data),
      "replace");
    if (!field) {
      return NULL;
    }
    {
      int rc = PyObject_SetAttrString(_pymessage, "previous_state", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // state_entry_time
    PyObject * field = NULL;
    field = builtin_interfaces__msg__time__convert_to_py(&ros_message->state_entry_time);
    if (!field) {
      return NULL;
    }
    {
      int rc = PyObject_SetAttrString(_pymessage, "state_entry_time", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // state_duration
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->state_duration);
    {
      int rc = PyObject_SetAttrString(_pymessage, "state_duration", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // detection_duration
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->detection_duration);
    {
      int rc = PyObject_SetAttrString(_pymessage, "detection_duration", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // grasp_planning_duration
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->grasp_planning_duration);
    {
      int rc = PyObject_SetAttrString(_pymessage, "grasp_planning_duration", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // grasp_execution_duration
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->grasp_execution_duration);
    {
      int rc = PyObject_SetAttrString(_pymessage, "grasp_execution_duration", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // place_planning_duration
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->place_planning_duration);
    {
      int rc = PyObject_SetAttrString(_pymessage, "place_planning_duration", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // place_execution_duration
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->place_execution_duration);
    {
      int rc = PyObject_SetAttrString(_pymessage, "place_execution_duration", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // task_id
    PyObject * field = NULL;
    field = PyUnicode_DecodeUTF8(
      ros_message->task_id.data,
      strlen(ros_message->task_id.data),
      "replace");
    if (!field) {
      return NULL;
    }
    {
      int rc = PyObject_SetAttrString(_pymessage, "task_id", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // object_id
    PyObject * field = NULL;
    field = PyLong_FromUnsignedLong(ros_message->object_id);
    {
      int rc = PyObject_SetAttrString(_pymessage, "object_id", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }

  // ownership of _pymessage is transferred to the caller
  return _pymessage;
}
