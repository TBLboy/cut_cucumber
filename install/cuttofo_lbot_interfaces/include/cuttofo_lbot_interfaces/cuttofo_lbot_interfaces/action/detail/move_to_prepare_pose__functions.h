// generated from rosidl_generator_c/resource/idl__functions.h.em
// with input from cuttofo_lbot_interfaces:action/MoveToPreparePose.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__MOVE_TO_PREPARE_POSE__FUNCTIONS_H_
#define CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__MOVE_TO_PREPARE_POSE__FUNCTIONS_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stdlib.h>

#include "rosidl_runtime_c/visibility_control.h"
#include "cuttofo_lbot_interfaces/msg/rosidl_generator_c__visibility_control.h"

#include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__struct.h"

/// Initialize action/MoveToPreparePose message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal
 * )) before or use
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal * msg);

/// Finalize action/MoveToPreparePose message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal * msg);

/// Create action/MoveToPreparePose message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal *
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__create();

/// Destroy action/MoveToPreparePose message.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal * msg);

/// Check for action/MoveToPreparePose message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal * rhs);

/// Copy a action/MoveToPreparePose message.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source message pointer.
 * \param[out] output The target message pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer is null
 *   or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal * output);

/// Initialize array of action/MoveToPreparePose messages.
/**
 * It allocates the memory for the number of elements and calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence * array, size_t size);

/// Finalize array of action/MoveToPreparePose messages.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence * array);

/// Create array of action/MoveToPreparePose messages.
/**
 * It allocates the memory for the array and calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence *
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__create(size_t size);

/// Destroy array of action/MoveToPreparePose messages.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence * array);

/// Check for action/MoveToPreparePose message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence * rhs);

/// Copy an array of action/MoveToPreparePose messages.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source array pointer.
 * \param[out] output The target array pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer
 *   is null or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal__Sequence * output);

/// Initialize action/MoveToPreparePose message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Result
 * )) before or use
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result * msg);

/// Finalize action/MoveToPreparePose message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result * msg);

/// Create action/MoveToPreparePose message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result *
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__create();

/// Destroy action/MoveToPreparePose message.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result * msg);

/// Check for action/MoveToPreparePose message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_Result * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_Result * rhs);

/// Copy a action/MoveToPreparePose message.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source message pointer.
 * \param[out] output The target message pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer is null
 *   or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_Result * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Result * output);

/// Initialize array of action/MoveToPreparePose messages.
/**
 * It allocates the memory for the number of elements and calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence * array, size_t size);

/// Finalize array of action/MoveToPreparePose messages.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence * array);

/// Create array of action/MoveToPreparePose messages.
/**
 * It allocates the memory for the array and calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence *
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__create(size_t size);

/// Destroy array of action/MoveToPreparePose messages.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence * array);

/// Check for action/MoveToPreparePose message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence * rhs);

/// Copy an array of action/MoveToPreparePose messages.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source array pointer.
 * \param[out] output The target array pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer
 *   is null or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Result__Sequence * output);

/// Initialize action/MoveToPreparePose message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback
 * )) before or use
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback * msg);

/// Finalize action/MoveToPreparePose message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback * msg);

/// Create action/MoveToPreparePose message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback *
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__create();

/// Destroy action/MoveToPreparePose message.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback * msg);

/// Check for action/MoveToPreparePose message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback * rhs);

/// Copy a action/MoveToPreparePose message.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source message pointer.
 * \param[out] output The target message pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer is null
 *   or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback * output);

/// Initialize array of action/MoveToPreparePose messages.
/**
 * It allocates the memory for the number of elements and calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence * array, size_t size);

/// Finalize array of action/MoveToPreparePose messages.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence * array);

/// Create array of action/MoveToPreparePose messages.
/**
 * It allocates the memory for the array and calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence *
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__create(size_t size);

/// Destroy array of action/MoveToPreparePose messages.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence * array);

/// Check for action/MoveToPreparePose message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence * rhs);

/// Copy an array of action/MoveToPreparePose messages.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source array pointer.
 * \param[out] output The target array pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer
 *   is null or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback__Sequence * output);

/// Initialize action/MoveToPreparePose message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request
 * )) before or use
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request * msg);

/// Finalize action/MoveToPreparePose message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request * msg);

/// Create action/MoveToPreparePose message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request *
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__create();

/// Destroy action/MoveToPreparePose message.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request * msg);

/// Check for action/MoveToPreparePose message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request * rhs);

/// Copy a action/MoveToPreparePose message.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source message pointer.
 * \param[out] output The target message pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer is null
 *   or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request * output);

/// Initialize array of action/MoveToPreparePose messages.
/**
 * It allocates the memory for the number of elements and calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence * array, size_t size);

/// Finalize array of action/MoveToPreparePose messages.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence * array);

/// Create array of action/MoveToPreparePose messages.
/**
 * It allocates the memory for the array and calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence *
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__create(size_t size);

/// Destroy array of action/MoveToPreparePose messages.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence * array);

/// Check for action/MoveToPreparePose message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence * rhs);

/// Copy an array of action/MoveToPreparePose messages.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source array pointer.
 * \param[out] output The target array pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer
 *   is null or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request__Sequence * output);

/// Initialize action/MoveToPreparePose message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response
 * )) before or use
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response * msg);

/// Finalize action/MoveToPreparePose message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response * msg);

/// Create action/MoveToPreparePose message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response *
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__create();

/// Destroy action/MoveToPreparePose message.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response * msg);

/// Check for action/MoveToPreparePose message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response * rhs);

/// Copy a action/MoveToPreparePose message.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source message pointer.
 * \param[out] output The target message pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer is null
 *   or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response * output);

/// Initialize array of action/MoveToPreparePose messages.
/**
 * It allocates the memory for the number of elements and calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence * array, size_t size);

/// Finalize array of action/MoveToPreparePose messages.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence * array);

/// Create array of action/MoveToPreparePose messages.
/**
 * It allocates the memory for the array and calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence *
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__create(size_t size);

/// Destroy array of action/MoveToPreparePose messages.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence * array);

/// Check for action/MoveToPreparePose message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence * rhs);

/// Copy an array of action/MoveToPreparePose messages.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source array pointer.
 * \param[out] output The target array pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer
 *   is null or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response__Sequence * output);

/// Initialize action/MoveToPreparePose message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request
 * )) before or use
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request * msg);

/// Finalize action/MoveToPreparePose message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request * msg);

/// Create action/MoveToPreparePose message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request *
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__create();

/// Destroy action/MoveToPreparePose message.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request * msg);

/// Check for action/MoveToPreparePose message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request * rhs);

/// Copy a action/MoveToPreparePose message.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source message pointer.
 * \param[out] output The target message pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer is null
 *   or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request * output);

/// Initialize array of action/MoveToPreparePose messages.
/**
 * It allocates the memory for the number of elements and calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence * array, size_t size);

/// Finalize array of action/MoveToPreparePose messages.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence * array);

/// Create array of action/MoveToPreparePose messages.
/**
 * It allocates the memory for the array and calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence *
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__create(size_t size);

/// Destroy array of action/MoveToPreparePose messages.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence * array);

/// Check for action/MoveToPreparePose message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence * rhs);

/// Copy an array of action/MoveToPreparePose messages.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source array pointer.
 * \param[out] output The target array pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer
 *   is null or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request__Sequence * output);

/// Initialize action/MoveToPreparePose message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response
 * )) before or use
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response * msg);

/// Finalize action/MoveToPreparePose message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response * msg);

/// Create action/MoveToPreparePose message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response *
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__create();

/// Destroy action/MoveToPreparePose message.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response * msg);

/// Check for action/MoveToPreparePose message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response * rhs);

/// Copy a action/MoveToPreparePose message.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source message pointer.
 * \param[out] output The target message pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer is null
 *   or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response * output);

/// Initialize array of action/MoveToPreparePose messages.
/**
 * It allocates the memory for the number of elements and calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence * array, size_t size);

/// Finalize array of action/MoveToPreparePose messages.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence * array);

/// Create array of action/MoveToPreparePose messages.
/**
 * It allocates the memory for the array and calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence *
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__create(size_t size);

/// Destroy array of action/MoveToPreparePose messages.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence * array);

/// Check for action/MoveToPreparePose message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence * rhs);

/// Copy an array of action/MoveToPreparePose messages.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source array pointer.
 * \param[out] output The target array pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer
 *   is null or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response__Sequence * output);

/// Initialize action/MoveToPreparePose message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage
 * )) before or use
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage * msg);

/// Finalize action/MoveToPreparePose message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage * msg);

/// Create action/MoveToPreparePose message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage *
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__create();

/// Destroy action/MoveToPreparePose message.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage * msg);

/// Check for action/MoveToPreparePose message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage * rhs);

/// Copy a action/MoveToPreparePose message.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source message pointer.
 * \param[out] output The target message pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer is null
 *   or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage * output);

/// Initialize array of action/MoveToPreparePose messages.
/**
 * It allocates the memory for the number of elements and calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__init(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence * array, size_t size);

/// Finalize array of action/MoveToPreparePose messages.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__fini(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence * array);

/// Create array of action/MoveToPreparePose messages.
/**
 * It allocates the memory for the array and calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence *
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__create(size_t size);

/// Destroy array of action/MoveToPreparePose messages.
/**
 * It calls
 * cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
void
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__destroy(cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence * array);

/// Check for action/MoveToPreparePose message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__are_equal(const cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence * lhs, const cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence * rhs);

/// Copy an array of action/MoveToPreparePose messages.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source array pointer.
 * \param[out] output The target array pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer
 *   is null or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_lbot_interfaces
bool
cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence__copy(
  const cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence * input,
  cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage__Sequence * output);

#ifdef __cplusplus
}
#endif

#endif  // CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__MOVE_TO_PREPARE_POSE__FUNCTIONS_H_
