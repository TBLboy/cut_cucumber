// generated from rosidl_generator_py/resource/_idl_support.c.em
// with input from dexbot_interfaces_mid:msg/ObstacleBox.idl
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
#include "dexbot_interfaces_mid/msg/detail/obstacle_box__struct.h"
#include "dexbot_interfaces_mid/msg/detail/obstacle_box__functions.h"

ROSIDL_GENERATOR_C_IMPORT
bool std_msgs__msg__header__convert_from_py(PyObject * _pymsg, void * _ros_message);
ROSIDL_GENERATOR_C_IMPORT
PyObject * std_msgs__msg__header__convert_to_py(void * raw_ros_message);

ROSIDL_GENERATOR_C_EXPORT
bool dexbot_interfaces_mid__msg__obstacle_box__convert_from_py(PyObject * _pymsg, void * _ros_message)
{
  // check that the passed message is of the expected Python class
  {
    char full_classname_dest[52];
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
    assert(strncmp("dexbot_interfaces_mid.msg._obstacle_box.ObstacleBox", full_classname_dest, 51) == 0);
  }
  dexbot_interfaces_mid__msg__ObstacleBox * ros_message = _ros_message;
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
  {  // valid
    PyObject * field = PyObject_GetAttrString(_pymsg, "valid");
    if (!field) {
      return false;
    }
    assert(PyBool_Check(field));
    ros_message->valid = (Py_True == field);
    Py_DECREF(field);
  }
  {  // min_x_m
    PyObject * field = PyObject_GetAttrString(_pymsg, "min_x_m");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->min_x_m = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // max_x_m
    PyObject * field = PyObject_GetAttrString(_pymsg, "max_x_m");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->max_x_m = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // min_y_m
    PyObject * field = PyObject_GetAttrString(_pymsg, "min_y_m");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->min_y_m = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // max_y_m
    PyObject * field = PyObject_GetAttrString(_pymsg, "max_y_m");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->max_y_m = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // min_z_m
    PyObject * field = PyObject_GetAttrString(_pymsg, "min_z_m");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->min_z_m = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // max_z_m
    PyObject * field = PyObject_GetAttrString(_pymsg, "max_z_m");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->max_z_m = PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }

  return true;
}

ROSIDL_GENERATOR_C_EXPORT
PyObject * dexbot_interfaces_mid__msg__obstacle_box__convert_to_py(void * raw_ros_message)
{
  /* NOTE(esteve): Call constructor of ObstacleBox */
  PyObject * _pymessage = NULL;
  {
    PyObject * pymessage_module = PyImport_ImportModule("dexbot_interfaces_mid.msg._obstacle_box");
    assert(pymessage_module);
    PyObject * pymessage_class = PyObject_GetAttrString(pymessage_module, "ObstacleBox");
    assert(pymessage_class);
    Py_DECREF(pymessage_module);
    _pymessage = PyObject_CallObject(pymessage_class, NULL);
    Py_DECREF(pymessage_class);
    if (!_pymessage) {
      return NULL;
    }
  }
  dexbot_interfaces_mid__msg__ObstacleBox * ros_message = (dexbot_interfaces_mid__msg__ObstacleBox *)raw_ros_message;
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
  {  // valid
    PyObject * field = NULL;
    field = PyBool_FromLong(ros_message->valid ? 1 : 0);
    {
      int rc = PyObject_SetAttrString(_pymessage, "valid", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // min_x_m
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->min_x_m);
    {
      int rc = PyObject_SetAttrString(_pymessage, "min_x_m", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // max_x_m
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->max_x_m);
    {
      int rc = PyObject_SetAttrString(_pymessage, "max_x_m", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // min_y_m
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->min_y_m);
    {
      int rc = PyObject_SetAttrString(_pymessage, "min_y_m", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // max_y_m
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->max_y_m);
    {
      int rc = PyObject_SetAttrString(_pymessage, "max_y_m", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // min_z_m
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->min_z_m);
    {
      int rc = PyObject_SetAttrString(_pymessage, "min_z_m", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // max_z_m
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->max_z_m);
    {
      int rc = PyObject_SetAttrString(_pymessage, "max_z_m", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }

  // ownership of _pymessage is transferred to the caller
  return _pymessage;
}
