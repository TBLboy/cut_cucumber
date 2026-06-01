// generated from rosidl_generator_py/resource/_idl_support.c.em
// with input from dexbot_interfaces_tool:msg/TrajectorySmoothness.idl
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
#include "dexbot_interfaces_tool/msg/detail/trajectory_smoothness__struct.h"
#include "dexbot_interfaces_tool/msg/detail/trajectory_smoothness__functions.h"

#include "rosidl_runtime_c/string.h"
#include "rosidl_runtime_c/string_functions.h"

ROSIDL_GENERATOR_C_IMPORT
bool std_msgs__msg__header__convert_from_py(PyObject * _pymsg, void * _ros_message);
ROSIDL_GENERATOR_C_IMPORT
PyObject * std_msgs__msg__header__convert_to_py(void * raw_ros_message);

ROSIDL_GENERATOR_C_EXPORT
bool dexbot_interfaces_tool__msg__trajectory_smoothness__convert_from_py(PyObject * _pymsg, void * _ros_message)
{
  // check that the passed message is of the expected Python class
  {
    char full_classname_dest[71];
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
    assert(strncmp("dexbot_interfaces_tool.msg._trajectory_smoothness.TrajectorySmoothness", full_classname_dest, 70) == 0);
  }
  dexbot_interfaces_tool__msg__TrajectorySmoothness * ros_message = _ros_message;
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
  {  // jerk_rms
    PyObject * field = PyObject_GetAttrString(_pymsg, "jerk_rms");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->jerk_rms = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // num_samples
    PyObject * field = PyObject_GetAttrString(_pymsg, "num_samples");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->num_samples = (int32_t)PyLong_AsLong(field);
    Py_DECREF(field);
  }
  {  // sampling_interval_s
    PyObject * field = PyObject_GetAttrString(_pymsg, "sampling_interval_s");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->sampling_interval_s = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // trajectory_id
    PyObject * field = PyObject_GetAttrString(_pymsg, "trajectory_id");
    if (!field) {
      return false;
    }
    assert(PyUnicode_Check(field));
    PyObject * encoded_field = PyUnicode_AsUTF8String(field);
    if (!encoded_field) {
      Py_DECREF(field);
      return false;
    }
    rosidl_runtime_c__String__assign(&ros_message->trajectory_id, PyBytes_AS_STRING(encoded_field));
    Py_DECREF(encoded_field);
    Py_DECREF(field);
  }
  {  // max_jerk
    PyObject * field = PyObject_GetAttrString(_pymsg, "max_jerk");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->max_jerk = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // mean_jerk
    PyObject * field = PyObject_GetAttrString(_pymsg, "mean_jerk");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->mean_jerk = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }

  return true;
}

ROSIDL_GENERATOR_C_EXPORT
PyObject * dexbot_interfaces_tool__msg__trajectory_smoothness__convert_to_py(void * raw_ros_message)
{
  /* NOTE(esteve): Call constructor of TrajectorySmoothness */
  PyObject * _pymessage = NULL;
  {
    PyObject * pymessage_module = PyImport_ImportModule("dexbot_interfaces_tool.msg._trajectory_smoothness");
    assert(pymessage_module);
    PyObject * pymessage_class = PyObject_GetAttrString(pymessage_module, "TrajectorySmoothness");
    assert(pymessage_class);
    Py_DECREF(pymessage_module);
    _pymessage = PyObject_CallObject(pymessage_class, NULL);
    Py_DECREF(pymessage_class);
    if (!_pymessage) {
      return NULL;
    }
  }
  dexbot_interfaces_tool__msg__TrajectorySmoothness * ros_message = (dexbot_interfaces_tool__msg__TrajectorySmoothness *)raw_ros_message;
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
  {  // jerk_rms
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->jerk_rms);
    {
      int rc = PyObject_SetAttrString(_pymessage, "jerk_rms", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // num_samples
    PyObject * field = NULL;
    field = PyLong_FromLong(ros_message->num_samples);
    {
      int rc = PyObject_SetAttrString(_pymessage, "num_samples", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // sampling_interval_s
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->sampling_interval_s);
    {
      int rc = PyObject_SetAttrString(_pymessage, "sampling_interval_s", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // trajectory_id
    PyObject * field = NULL;
    field = PyUnicode_DecodeUTF8(
      ros_message->trajectory_id.data,
      strlen(ros_message->trajectory_id.data),
      "replace");
    if (!field) {
      return NULL;
    }
    {
      int rc = PyObject_SetAttrString(_pymessage, "trajectory_id", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // max_jerk
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->max_jerk);
    {
      int rc = PyObject_SetAttrString(_pymessage, "max_jerk", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // mean_jerk
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->mean_jerk);
    {
      int rc = PyObject_SetAttrString(_pymessage, "mean_jerk", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }

  // ownership of _pymessage is transferred to the caller
  return _pymessage;
}
