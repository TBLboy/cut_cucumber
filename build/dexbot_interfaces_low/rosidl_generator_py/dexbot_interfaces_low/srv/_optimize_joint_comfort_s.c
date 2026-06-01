// generated from rosidl_generator_py/resource/_idl_support.c.em
// with input from dexbot_interfaces_low:srv/OptimizeJointComfort.idl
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
#include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__struct.h"
#include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__functions.h"

#include "rosidl_runtime_c/primitives_sequence.h"
#include "rosidl_runtime_c/primitives_sequence_functions.h"


ROSIDL_GENERATOR_C_EXPORT
bool dexbot_interfaces_low__srv__optimize_joint_comfort__request__convert_from_py(PyObject * _pymsg, void * _ros_message)
{
  // check that the passed message is of the expected Python class
  {
    char full_classname_dest[79];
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
    assert(strncmp("dexbot_interfaces_low.srv._optimize_joint_comfort.OptimizeJointComfort_Request", full_classname_dest, 78) == 0);
  }
  dexbot_interfaces_low__srv__OptimizeJointComfort_Request * ros_message = _ros_message;
  {  // margins_deg
    PyObject * field = PyObject_GetAttrString(_pymsg, "margins_deg");
    if (!field) {
      return false;
    }
    if (PyObject_CheckBuffer(field)) {
      // Optimization for converting arrays of primitives
      Py_buffer view;
      int rc = PyObject_GetBuffer(field, &view, PyBUF_SIMPLE);
      if (rc < 0) {
        Py_DECREF(field);
        return false;
      }
      Py_ssize_t size = view.len / sizeof(float);
      if (!rosidl_runtime_c__float__Sequence__init(&(ros_message->margins_deg), size)) {
        PyErr_SetString(PyExc_RuntimeError, "unable to create float__Sequence ros_message");
        PyBuffer_Release(&view);
        Py_DECREF(field);
        return false;
      }
      float * dest = ros_message->margins_deg.data;
      rc = PyBuffer_ToContiguous(dest, &view, view.len, 'C');
      if (rc < 0) {
        PyBuffer_Release(&view);
        Py_DECREF(field);
        return false;
      }
      PyBuffer_Release(&view);
    } else {
      PyObject * seq_field = PySequence_Fast(field, "expected a sequence in 'margins_deg'");
      if (!seq_field) {
        Py_DECREF(field);
        return false;
      }
      Py_ssize_t size = PySequence_Size(field);
      if (-1 == size) {
        Py_DECREF(seq_field);
        Py_DECREF(field);
        return false;
      }
      if (!rosidl_runtime_c__float__Sequence__init(&(ros_message->margins_deg), size)) {
        PyErr_SetString(PyExc_RuntimeError, "unable to create float__Sequence ros_message");
        Py_DECREF(seq_field);
        Py_DECREF(field);
        return false;
      }
      float * dest = ros_message->margins_deg.data;
      for (Py_ssize_t i = 0; i < size; ++i) {
        PyObject * item = PySequence_Fast_GET_ITEM(seq_field, i);
        if (!item) {
          Py_DECREF(seq_field);
          Py_DECREF(field);
          return false;
        }
        assert(PyFloat_Check(item));
        float tmp = (float)PyFloat_AS_DOUBLE(item);
        memcpy(&dest[i], &tmp, sizeof(float));
      }
      Py_DECREF(seq_field);
    }
    Py_DECREF(field);
  }
  {  // max_iterations
    PyObject * field = PyObject_GetAttrString(_pymsg, "max_iterations");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->max_iterations = (int32_t)PyLong_AsLong(field);
    Py_DECREF(field);
  }
  {  // learning_rate
    PyObject * field = PyObject_GetAttrString(_pymsg, "learning_rate");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->learning_rate = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // weight_limit
    PyObject * field = PyObject_GetAttrString(_pymsg, "weight_limit");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->weight_limit = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // weight_mid
    PyObject * field = PyObject_GetAttrString(_pymsg, "weight_mid");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->weight_mid = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // weight_smooth
    PyObject * field = PyObject_GetAttrString(_pymsg, "weight_smooth");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->weight_smooth = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // pose_tolerance_m
    PyObject * field = PyObject_GetAttrString(_pymsg, "pose_tolerance_m");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->pose_tolerance_m = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // pose_tolerance_rad
    PyObject * field = PyObject_GetAttrString(_pymsg, "pose_tolerance_rad");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->pose_tolerance_rad = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // speed
    PyObject * field = PyObject_GetAttrString(_pymsg, "speed");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->speed = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // zone_mm
    PyObject * field = PyObject_GetAttrString(_pymsg, "zone_mm");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->zone_mm = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // move
    PyObject * field = PyObject_GetAttrString(_pymsg, "move");
    if (!field) {
      return false;
    }
    assert(PyBool_Check(field));
    ros_message->move = (Py_True == field);
    Py_DECREF(field);
  }

  return true;
}

ROSIDL_GENERATOR_C_EXPORT
PyObject * dexbot_interfaces_low__srv__optimize_joint_comfort__request__convert_to_py(void * raw_ros_message)
{
  /* NOTE(esteve): Call constructor of OptimizeJointComfort_Request */
  PyObject * _pymessage = NULL;
  {
    PyObject * pymessage_module = PyImport_ImportModule("dexbot_interfaces_low.srv._optimize_joint_comfort");
    assert(pymessage_module);
    PyObject * pymessage_class = PyObject_GetAttrString(pymessage_module, "OptimizeJointComfort_Request");
    assert(pymessage_class);
    Py_DECREF(pymessage_module);
    _pymessage = PyObject_CallObject(pymessage_class, NULL);
    Py_DECREF(pymessage_class);
    if (!_pymessage) {
      return NULL;
    }
  }
  dexbot_interfaces_low__srv__OptimizeJointComfort_Request * ros_message = (dexbot_interfaces_low__srv__OptimizeJointComfort_Request *)raw_ros_message;
  {  // margins_deg
    PyObject * field = NULL;
    field = PyObject_GetAttrString(_pymessage, "margins_deg");
    if (!field) {
      return NULL;
    }
    assert(field->ob_type != NULL);
    assert(field->ob_type->tp_name != NULL);
    assert(strcmp(field->ob_type->tp_name, "array.array") == 0);
    // ensure that itemsize matches the sizeof of the ROS message field
    PyObject * itemsize_attr = PyObject_GetAttrString(field, "itemsize");
    assert(itemsize_attr != NULL);
    size_t itemsize = PyLong_AsSize_t(itemsize_attr);
    Py_DECREF(itemsize_attr);
    if (itemsize != sizeof(float)) {
      PyErr_SetString(PyExc_RuntimeError, "itemsize doesn't match expectation");
      Py_DECREF(field);
      return NULL;
    }
    // clear the array, poor approach to remove potential default values
    Py_ssize_t length = PyObject_Length(field);
    if (-1 == length) {
      Py_DECREF(field);
      return NULL;
    }
    if (length > 0) {
      PyObject * pop = PyObject_GetAttrString(field, "pop");
      assert(pop != NULL);
      for (Py_ssize_t i = 0; i < length; ++i) {
        PyObject * ret = PyObject_CallFunctionObjArgs(pop, NULL);
        if (!ret) {
          Py_DECREF(pop);
          Py_DECREF(field);
          return NULL;
        }
        Py_DECREF(ret);
      }
      Py_DECREF(pop);
    }
    if (ros_message->margins_deg.size > 0) {
      // populating the array.array using the frombytes method
      PyObject * frombytes = PyObject_GetAttrString(field, "frombytes");
      assert(frombytes != NULL);
      float * src = &(ros_message->margins_deg.data[0]);
      PyObject * data = PyBytes_FromStringAndSize((const char *)src, ros_message->margins_deg.size * sizeof(float));
      assert(data != NULL);
      PyObject * ret = PyObject_CallFunctionObjArgs(frombytes, data, NULL);
      Py_DECREF(data);
      Py_DECREF(frombytes);
      if (!ret) {
        Py_DECREF(field);
        return NULL;
      }
      Py_DECREF(ret);
    }
    Py_DECREF(field);
  }
  {  // max_iterations
    PyObject * field = NULL;
    field = PyLong_FromLong(ros_message->max_iterations);
    {
      int rc = PyObject_SetAttrString(_pymessage, "max_iterations", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // learning_rate
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->learning_rate);
    {
      int rc = PyObject_SetAttrString(_pymessage, "learning_rate", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // weight_limit
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->weight_limit);
    {
      int rc = PyObject_SetAttrString(_pymessage, "weight_limit", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // weight_mid
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->weight_mid);
    {
      int rc = PyObject_SetAttrString(_pymessage, "weight_mid", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // weight_smooth
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->weight_smooth);
    {
      int rc = PyObject_SetAttrString(_pymessage, "weight_smooth", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // pose_tolerance_m
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->pose_tolerance_m);
    {
      int rc = PyObject_SetAttrString(_pymessage, "pose_tolerance_m", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // pose_tolerance_rad
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->pose_tolerance_rad);
    {
      int rc = PyObject_SetAttrString(_pymessage, "pose_tolerance_rad", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // speed
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->speed);
    {
      int rc = PyObject_SetAttrString(_pymessage, "speed", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // zone_mm
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->zone_mm);
    {
      int rc = PyObject_SetAttrString(_pymessage, "zone_mm", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // move
    PyObject * field = NULL;
    field = PyBool_FromLong(ros_message->move ? 1 : 0);
    {
      int rc = PyObject_SetAttrString(_pymessage, "move", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }

  // ownership of _pymessage is transferred to the caller
  return _pymessage;
}

#define NPY_NO_DEPRECATED_API NPY_1_7_API_VERSION
// already included above
// #include <Python.h>
// already included above
// #include <stdbool.h>
// already included above
// #include "numpy/ndarrayobject.h"
// already included above
// #include "rosidl_runtime_c/visibility_control.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__struct.h"
// already included above
// #include "dexbot_interfaces_low/srv/detail/optimize_joint_comfort__functions.h"

#include "rosidl_runtime_c/string.h"
#include "rosidl_runtime_c/string_functions.h"


ROSIDL_GENERATOR_C_EXPORT
bool dexbot_interfaces_low__srv__optimize_joint_comfort__response__convert_from_py(PyObject * _pymsg, void * _ros_message)
{
  // check that the passed message is of the expected Python class
  {
    char full_classname_dest[80];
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
    assert(strncmp("dexbot_interfaces_low.srv._optimize_joint_comfort.OptimizeJointComfort_Response", full_classname_dest, 79) == 0);
  }
  dexbot_interfaces_low__srv__OptimizeJointComfort_Response * ros_message = _ros_message;
  {  // success
    PyObject * field = PyObject_GetAttrString(_pymsg, "success");
    if (!field) {
      return false;
    }
    assert(PyBool_Check(field));
    ros_message->success = (Py_True == field);
    Py_DECREF(field);
  }
  {  // message
    PyObject * field = PyObject_GetAttrString(_pymsg, "message");
    if (!field) {
      return false;
    }
    assert(PyUnicode_Check(field));
    PyObject * encoded_field = PyUnicode_AsUTF8String(field);
    if (!encoded_field) {
      Py_DECREF(field);
      return false;
    }
    rosidl_runtime_c__String__assign(&ros_message->message, PyBytes_AS_STRING(encoded_field));
    Py_DECREF(encoded_field);
    Py_DECREF(field);
  }
  {  // min_distance_before_deg
    PyObject * field = PyObject_GetAttrString(_pymsg, "min_distance_before_deg");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->min_distance_before_deg = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // min_distance_after_deg
    PyObject * field = PyObject_GetAttrString(_pymsg, "min_distance_after_deg");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->min_distance_after_deg = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // all_satisfied
    PyObject * field = PyObject_GetAttrString(_pymsg, "all_satisfied");
    if (!field) {
      return false;
    }
    assert(PyBool_Check(field));
    ros_message->all_satisfied = (Py_True == field);
    Py_DECREF(field);
  }
  {  // iterations
    PyObject * field = PyObject_GetAttrString(_pymsg, "iterations");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->iterations = (int32_t)PyLong_AsLong(field);
    Py_DECREF(field);
  }

  return true;
}

ROSIDL_GENERATOR_C_EXPORT
PyObject * dexbot_interfaces_low__srv__optimize_joint_comfort__response__convert_to_py(void * raw_ros_message)
{
  /* NOTE(esteve): Call constructor of OptimizeJointComfort_Response */
  PyObject * _pymessage = NULL;
  {
    PyObject * pymessage_module = PyImport_ImportModule("dexbot_interfaces_low.srv._optimize_joint_comfort");
    assert(pymessage_module);
    PyObject * pymessage_class = PyObject_GetAttrString(pymessage_module, "OptimizeJointComfort_Response");
    assert(pymessage_class);
    Py_DECREF(pymessage_module);
    _pymessage = PyObject_CallObject(pymessage_class, NULL);
    Py_DECREF(pymessage_class);
    if (!_pymessage) {
      return NULL;
    }
  }
  dexbot_interfaces_low__srv__OptimizeJointComfort_Response * ros_message = (dexbot_interfaces_low__srv__OptimizeJointComfort_Response *)raw_ros_message;
  {  // success
    PyObject * field = NULL;
    field = PyBool_FromLong(ros_message->success ? 1 : 0);
    {
      int rc = PyObject_SetAttrString(_pymessage, "success", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // message
    PyObject * field = NULL;
    field = PyUnicode_DecodeUTF8(
      ros_message->message.data,
      strlen(ros_message->message.data),
      "replace");
    if (!field) {
      return NULL;
    }
    {
      int rc = PyObject_SetAttrString(_pymessage, "message", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // min_distance_before_deg
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->min_distance_before_deg);
    {
      int rc = PyObject_SetAttrString(_pymessage, "min_distance_before_deg", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // min_distance_after_deg
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->min_distance_after_deg);
    {
      int rc = PyObject_SetAttrString(_pymessage, "min_distance_after_deg", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // all_satisfied
    PyObject * field = NULL;
    field = PyBool_FromLong(ros_message->all_satisfied ? 1 : 0);
    {
      int rc = PyObject_SetAttrString(_pymessage, "all_satisfied", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // iterations
    PyObject * field = NULL;
    field = PyLong_FromLong(ros_message->iterations);
    {
      int rc = PyObject_SetAttrString(_pymessage, "iterations", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }

  // ownership of _pymessage is transferred to the caller
  return _pymessage;
}
