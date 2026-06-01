// generated from rosidl_generator_c/resource/idl__functions.h.em
// with input from cuttofo_skill_interfaces:srv/ResumeTofuCutRound.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_SKILL_INTERFACES__SRV__DETAIL__RESUME_TOFU_CUT_ROUND__FUNCTIONS_H_
#define CUTTOFO_SKILL_INTERFACES__SRV__DETAIL__RESUME_TOFU_CUT_ROUND__FUNCTIONS_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stdlib.h>

#include "rosidl_runtime_c/visibility_control.h"
#include "cuttofo_skill_interfaces/msg/rosidl_generator_c__visibility_control.h"

#include "cuttofo_skill_interfaces/srv/detail/resume_tofu_cut_round__struct.h"

/// Initialize srv/ResumeTofuCutRound message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request
 * )) before or use
 * cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__init(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request * msg);

/// Finalize srv/ResumeTofuCutRound message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
void
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__fini(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request * msg);

/// Create srv/ResumeTofuCutRound message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request *
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__create();

/// Destroy srv/ResumeTofuCutRound message.
/**
 * It calls
 * cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
void
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__destroy(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request * msg);

/// Check for srv/ResumeTofuCutRound message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__are_equal(const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request * lhs, const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request * rhs);

/// Copy a srv/ResumeTofuCutRound message.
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
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__copy(
  const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request * input,
  cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request * output);

/// Initialize array of srv/ResumeTofuCutRound messages.
/**
 * It allocates the memory for the number of elements and calls
 * cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence__init(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence * array, size_t size);

/// Finalize array of srv/ResumeTofuCutRound messages.
/**
 * It calls
 * cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
void
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence__fini(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence * array);

/// Create array of srv/ResumeTofuCutRound messages.
/**
 * It allocates the memory for the array and calls
 * cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence *
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence__create(size_t size);

/// Destroy array of srv/ResumeTofuCutRound messages.
/**
 * It calls
 * cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
void
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence__destroy(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence * array);

/// Check for srv/ResumeTofuCutRound message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence__are_equal(const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence * lhs, const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence * rhs);

/// Copy an array of srv/ResumeTofuCutRound messages.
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
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence__copy(
  const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence * input,
  cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Request__Sequence * output);

/// Initialize srv/ResumeTofuCutRound message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response
 * )) before or use
 * cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__init(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response * msg);

/// Finalize srv/ResumeTofuCutRound message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
void
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__fini(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response * msg);

/// Create srv/ResumeTofuCutRound message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response *
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__create();

/// Destroy srv/ResumeTofuCutRound message.
/**
 * It calls
 * cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
void
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__destroy(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response * msg);

/// Check for srv/ResumeTofuCutRound message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__are_equal(const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response * lhs, const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response * rhs);

/// Copy a srv/ResumeTofuCutRound message.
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
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__copy(
  const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response * input,
  cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response * output);

/// Initialize array of srv/ResumeTofuCutRound messages.
/**
 * It allocates the memory for the number of elements and calls
 * cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence__init(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence * array, size_t size);

/// Finalize array of srv/ResumeTofuCutRound messages.
/**
 * It calls
 * cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
void
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence__fini(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence * array);

/// Create array of srv/ResumeTofuCutRound messages.
/**
 * It allocates the memory for the array and calls
 * cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence *
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence__create(size_t size);

/// Destroy array of srv/ResumeTofuCutRound messages.
/**
 * It calls
 * cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
void
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence__destroy(cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence * array);

/// Check for srv/ResumeTofuCutRound message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence__are_equal(const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence * lhs, const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence * rhs);

/// Copy an array of srv/ResumeTofuCutRound messages.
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
ROSIDL_GENERATOR_C_PUBLIC_cuttofo_skill_interfaces
bool
cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence__copy(
  const cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence * input,
  cuttofo_skill_interfaces__srv__ResumeTofuCutRound_Response__Sequence * output);

#ifdef __cplusplus
}
#endif

#endif  // CUTTOFO_SKILL_INTERFACES__SRV__DETAIL__RESUME_TOFU_CUT_ROUND__FUNCTIONS_H_
