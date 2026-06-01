// generated from rosidl_generator_py/resource/_idl_support.c.em
// with input from dexbot_interfaces_mid:msg/EpisodeMetrics.idl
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
#include "dexbot_interfaces_mid/msg/detail/episode_metrics__struct.h"
#include "dexbot_interfaces_mid/msg/detail/episode_metrics__functions.h"

#include "rosidl_runtime_c/string.h"
#include "rosidl_runtime_c/string_functions.h"

ROSIDL_GENERATOR_C_IMPORT
bool std_msgs__msg__header__convert_from_py(PyObject * _pymsg, void * _ros_message);
ROSIDL_GENERATOR_C_IMPORT
PyObject * std_msgs__msg__header__convert_to_py(void * raw_ros_message);

ROSIDL_GENERATOR_C_EXPORT
bool dexbot_interfaces_mid__msg__episode_metrics__convert_from_py(PyObject * _pymsg, void * _ros_message)
{
  // check that the passed message is of the expected Python class
  {
    char full_classname_dest[58];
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
    assert(strncmp("dexbot_interfaces_mid.msg._episode_metrics.EpisodeMetrics", full_classname_dest, 57) == 0);
  }
  dexbot_interfaces_mid__msg__EpisodeMetrics * ros_message = _ros_message;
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
  {  // pick_success
    PyObject * field = PyObject_GetAttrString(_pymsg, "pick_success");
    if (!field) {
      return false;
    }
    assert(PyBool_Check(field));
    ros_message->pick_success = (Py_True == field);
    Py_DECREF(field);
  }
  {  // place_success
    PyObject * field = PyObject_GetAttrString(_pymsg, "place_success");
    if (!field) {
      return false;
    }
    assert(PyBool_Check(field));
    ros_message->place_success = (Py_True == field);
    Py_DECREF(field);
  }
  {  // failure_code
    PyObject * field = PyObject_GetAttrString(_pymsg, "failure_code");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->failure_code = (uint16_t)PyLong_AsUnsignedLong(field);
    Py_DECREF(field);
  }
  {  // execution_time_ms
    PyObject * field = PyObject_GetAttrString(_pymsg, "execution_time_ms");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->execution_time_ms = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // peak_force
    PyObject * field = PyObject_GetAttrString(_pymsg, "peak_force");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->peak_force = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // peak_jerk
    PyObject * field = PyObject_GetAttrString(_pymsg, "peak_jerk");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->peak_jerk = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // placement_error_m
    PyObject * field = PyObject_GetAttrString(_pymsg, "placement_error_m");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->placement_error_m = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // placement_error_rad
    PyObject * field = PyObject_GetAttrString(_pymsg, "placement_error_rad");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->placement_error_rad = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // experiment_id
    PyObject * field = PyObject_GetAttrString(_pymsg, "experiment_id");
    if (!field) {
      return false;
    }
    assert(PyUnicode_Check(field));
    PyObject * encoded_field = PyUnicode_AsUTF8String(field);
    if (!encoded_field) {
      Py_DECREF(field);
      return false;
    }
    rosidl_runtime_c__String__assign(&ros_message->experiment_id, PyBytes_AS_STRING(encoded_field));
    Py_DECREF(encoded_field);
    Py_DECREF(field);
  }
  {  // template_id
    PyObject * field = PyObject_GetAttrString(_pymsg, "template_id");
    if (!field) {
      return false;
    }
    assert(PyUnicode_Check(field));
    PyObject * encoded_field = PyUnicode_AsUTF8String(field);
    if (!encoded_field) {
      Py_DECREF(field);
      return false;
    }
    rosidl_runtime_c__String__assign(&ros_message->template_id, PyBytes_AS_STRING(encoded_field));
    Py_DECREF(encoded_field);
    Py_DECREF(field);
  }
  {  // fruit_class
    PyObject * field = PyObject_GetAttrString(_pymsg, "fruit_class");
    if (!field) {
      return false;
    }
    assert(PyUnicode_Check(field));
    PyObject * encoded_field = PyUnicode_AsUTF8String(field);
    if (!encoded_field) {
      Py_DECREF(field);
      return false;
    }
    rosidl_runtime_c__String__assign(&ros_message->fruit_class, PyBytes_AS_STRING(encoded_field));
    Py_DECREF(encoded_field);
    Py_DECREF(field);
  }

  return true;
}

ROSIDL_GENERATOR_C_EXPORT
PyObject * dexbot_interfaces_mid__msg__episode_metrics__convert_to_py(void * raw_ros_message)
{
  /* NOTE(esteve): Call constructor of EpisodeMetrics */
  PyObject * _pymessage = NULL;
  {
    PyObject * pymessage_module = PyImport_ImportModule("dexbot_interfaces_mid.msg._episode_metrics");
    assert(pymessage_module);
    PyObject * pymessage_class = PyObject_GetAttrString(pymessage_module, "EpisodeMetrics");
    assert(pymessage_class);
    Py_DECREF(pymessage_module);
    _pymessage = PyObject_CallObject(pymessage_class, NULL);
    Py_DECREF(pymessage_class);
    if (!_pymessage) {
      return NULL;
    }
  }
  dexbot_interfaces_mid__msg__EpisodeMetrics * ros_message = (dexbot_interfaces_mid__msg__EpisodeMetrics *)raw_ros_message;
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
  {  // pick_success
    PyObject * field = NULL;
    field = PyBool_FromLong(ros_message->pick_success ? 1 : 0);
    {
      int rc = PyObject_SetAttrString(_pymessage, "pick_success", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // place_success
    PyObject * field = NULL;
    field = PyBool_FromLong(ros_message->place_success ? 1 : 0);
    {
      int rc = PyObject_SetAttrString(_pymessage, "place_success", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // failure_code
    PyObject * field = NULL;
    field = PyLong_FromUnsignedLong(ros_message->failure_code);
    {
      int rc = PyObject_SetAttrString(_pymessage, "failure_code", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // execution_time_ms
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->execution_time_ms);
    {
      int rc = PyObject_SetAttrString(_pymessage, "execution_time_ms", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // peak_force
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->peak_force);
    {
      int rc = PyObject_SetAttrString(_pymessage, "peak_force", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // peak_jerk
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->peak_jerk);
    {
      int rc = PyObject_SetAttrString(_pymessage, "peak_jerk", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // placement_error_m
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->placement_error_m);
    {
      int rc = PyObject_SetAttrString(_pymessage, "placement_error_m", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // placement_error_rad
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->placement_error_rad);
    {
      int rc = PyObject_SetAttrString(_pymessage, "placement_error_rad", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // experiment_id
    PyObject * field = NULL;
    field = PyUnicode_DecodeUTF8(
      ros_message->experiment_id.data,
      strlen(ros_message->experiment_id.data),
      "replace");
    if (!field) {
      return NULL;
    }
    {
      int rc = PyObject_SetAttrString(_pymessage, "experiment_id", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // template_id
    PyObject * field = NULL;
    field = PyUnicode_DecodeUTF8(
      ros_message->template_id.data,
      strlen(ros_message->template_id.data),
      "replace");
    if (!field) {
      return NULL;
    }
    {
      int rc = PyObject_SetAttrString(_pymessage, "template_id", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // fruit_class
    PyObject * field = NULL;
    field = PyUnicode_DecodeUTF8(
      ros_message->fruit_class.data,
      strlen(ros_message->fruit_class.data),
      "replace");
    if (!field) {
      return NULL;
    }
    {
      int rc = PyObject_SetAttrString(_pymessage, "fruit_class", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }

  // ownership of _pymessage is transferred to the caller
  return _pymessage;
}
