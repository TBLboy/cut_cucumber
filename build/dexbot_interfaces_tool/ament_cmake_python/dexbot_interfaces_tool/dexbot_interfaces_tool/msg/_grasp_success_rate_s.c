// generated from rosidl_generator_py/resource/_idl_support.c.em
// with input from dexbot_interfaces_tool:msg/GraspSuccessRate.idl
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
#include "dexbot_interfaces_tool/msg/detail/grasp_success_rate__struct.h"
#include "dexbot_interfaces_tool/msg/detail/grasp_success_rate__functions.h"

ROSIDL_GENERATOR_C_IMPORT
bool std_msgs__msg__header__convert_from_py(PyObject * _pymsg, void * _ros_message);
ROSIDL_GENERATOR_C_IMPORT
PyObject * std_msgs__msg__header__convert_to_py(void * raw_ros_message);
ROSIDL_GENERATOR_C_IMPORT
bool builtin_interfaces__msg__time__convert_from_py(PyObject * _pymsg, void * _ros_message);
ROSIDL_GENERATOR_C_IMPORT
PyObject * builtin_interfaces__msg__time__convert_to_py(void * raw_ros_message);
ROSIDL_GENERATOR_C_IMPORT
bool builtin_interfaces__msg__time__convert_from_py(PyObject * _pymsg, void * _ros_message);
ROSIDL_GENERATOR_C_IMPORT
PyObject * builtin_interfaces__msg__time__convert_to_py(void * raw_ros_message);

ROSIDL_GENERATOR_C_EXPORT
bool dexbot_interfaces_tool__msg__grasp_success_rate__convert_from_py(PyObject * _pymsg, void * _ros_message)
{
  // check that the passed message is of the expected Python class
  {
    char full_classname_dest[64];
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
    assert(strncmp("dexbot_interfaces_tool.msg._grasp_success_rate.GraspSuccessRate", full_classname_dest, 63) == 0);
  }
  dexbot_interfaces_tool__msg__GraspSuccessRate * ros_message = _ros_message;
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
  {  // total_attempts
    PyObject * field = PyObject_GetAttrString(_pymsg, "total_attempts");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->total_attempts = (int32_t)PyLong_AsLong(field);
    Py_DECREF(field);
  }
  {  // successful_grasps
    PyObject * field = PyObject_GetAttrString(_pymsg, "successful_grasps");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->successful_grasps = (int32_t)PyLong_AsLong(field);
    Py_DECREF(field);
  }
  {  // failed_grasps
    PyObject * field = PyObject_GetAttrString(_pymsg, "failed_grasps");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->failed_grasps = (int32_t)PyLong_AsLong(field);
    Py_DECREF(field);
  }
  {  // missed_grasps
    PyObject * field = PyObject_GetAttrString(_pymsg, "missed_grasps");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->missed_grasps = (int32_t)PyLong_AsLong(field);
    Py_DECREF(field);
  }
  {  // drops
    PyObject * field = PyObject_GetAttrString(_pymsg, "drops");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->drops = (int32_t)PyLong_AsLong(field);
    Py_DECREF(field);
  }
  {  // damages
    PyObject * field = PyObject_GetAttrString(_pymsg, "damages");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->damages = (int32_t)PyLong_AsLong(field);
    Py_DECREF(field);
  }
  {  // placement_errors
    PyObject * field = PyObject_GetAttrString(_pymsg, "placement_errors");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->placement_errors = (int32_t)PyLong_AsLong(field);
    Py_DECREF(field);
  }
  {  // success_rate
    PyObject * field = PyObject_GetAttrString(_pymsg, "success_rate");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->success_rate = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // start_time
    PyObject * field = PyObject_GetAttrString(_pymsg, "start_time");
    if (!field) {
      return false;
    }
    if (!builtin_interfaces__msg__time__convert_from_py(field, &ros_message->start_time)) {
      Py_DECREF(field);
      return false;
    }
    Py_DECREF(field);
  }
  {  // end_time
    PyObject * field = PyObject_GetAttrString(_pymsg, "end_time");
    if (!field) {
      return false;
    }
    if (!builtin_interfaces__msg__time__convert_from_py(field, &ros_message->end_time)) {
      Py_DECREF(field);
      return false;
    }
    Py_DECREF(field);
  }

  return true;
}

ROSIDL_GENERATOR_C_EXPORT
PyObject * dexbot_interfaces_tool__msg__grasp_success_rate__convert_to_py(void * raw_ros_message)
{
  /* NOTE(esteve): Call constructor of GraspSuccessRate */
  PyObject * _pymessage = NULL;
  {
    PyObject * pymessage_module = PyImport_ImportModule("dexbot_interfaces_tool.msg._grasp_success_rate");
    assert(pymessage_module);
    PyObject * pymessage_class = PyObject_GetAttrString(pymessage_module, "GraspSuccessRate");
    assert(pymessage_class);
    Py_DECREF(pymessage_module);
    _pymessage = PyObject_CallObject(pymessage_class, NULL);
    Py_DECREF(pymessage_class);
    if (!_pymessage) {
      return NULL;
    }
  }
  dexbot_interfaces_tool__msg__GraspSuccessRate * ros_message = (dexbot_interfaces_tool__msg__GraspSuccessRate *)raw_ros_message;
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
  {  // total_attempts
    PyObject * field = NULL;
    field = PyLong_FromLong(ros_message->total_attempts);
    {
      int rc = PyObject_SetAttrString(_pymessage, "total_attempts", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // successful_grasps
    PyObject * field = NULL;
    field = PyLong_FromLong(ros_message->successful_grasps);
    {
      int rc = PyObject_SetAttrString(_pymessage, "successful_grasps", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // failed_grasps
    PyObject * field = NULL;
    field = PyLong_FromLong(ros_message->failed_grasps);
    {
      int rc = PyObject_SetAttrString(_pymessage, "failed_grasps", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // missed_grasps
    PyObject * field = NULL;
    field = PyLong_FromLong(ros_message->missed_grasps);
    {
      int rc = PyObject_SetAttrString(_pymessage, "missed_grasps", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // drops
    PyObject * field = NULL;
    field = PyLong_FromLong(ros_message->drops);
    {
      int rc = PyObject_SetAttrString(_pymessage, "drops", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // damages
    PyObject * field = NULL;
    field = PyLong_FromLong(ros_message->damages);
    {
      int rc = PyObject_SetAttrString(_pymessage, "damages", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // placement_errors
    PyObject * field = NULL;
    field = PyLong_FromLong(ros_message->placement_errors);
    {
      int rc = PyObject_SetAttrString(_pymessage, "placement_errors", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // success_rate
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->success_rate);
    {
      int rc = PyObject_SetAttrString(_pymessage, "success_rate", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // start_time
    PyObject * field = NULL;
    field = builtin_interfaces__msg__time__convert_to_py(&ros_message->start_time);
    if (!field) {
      return NULL;
    }
    {
      int rc = PyObject_SetAttrString(_pymessage, "start_time", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // end_time
    PyObject * field = NULL;
    field = builtin_interfaces__msg__time__convert_to_py(&ros_message->end_time);
    if (!field) {
      return NULL;
    }
    {
      int rc = PyObject_SetAttrString(_pymessage, "end_time", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }

  // ownership of _pymessage is transferred to the caller
  return _pymessage;
}
