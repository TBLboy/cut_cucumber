// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_tool:msg/TaskState.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TASK_STATE__STRUCT_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TASK_STATE__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__struct.hpp"
// Member 'state_entry_time'
#include "builtin_interfaces/msg/detail/time__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_tool__msg__TaskState __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_tool__msg__TaskState __declspec(deprecated)
#endif

namespace dexbot_interfaces_tool
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct TaskState_
{
  using Type = TaskState_<ContainerAllocator>;

  explicit TaskState_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init),
    state_entry_time(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->state = "";
      this->previous_state = "";
      this->state_duration = 0.0;
      this->detection_duration = 0.0;
      this->grasp_planning_duration = 0.0;
      this->grasp_execution_duration = 0.0;
      this->place_planning_duration = 0.0;
      this->place_execution_duration = 0.0;
      this->task_id = "";
      this->object_id = 0ul;
    }
  }

  explicit TaskState_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    state(_alloc),
    previous_state(_alloc),
    state_entry_time(_alloc, _init),
    task_id(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->state = "";
      this->previous_state = "";
      this->state_duration = 0.0;
      this->detection_duration = 0.0;
      this->grasp_planning_duration = 0.0;
      this->grasp_execution_duration = 0.0;
      this->place_planning_duration = 0.0;
      this->place_execution_duration = 0.0;
      this->task_id = "";
      this->object_id = 0ul;
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _state_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _state_type state;
  using _previous_state_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _previous_state_type previous_state;
  using _state_entry_time_type =
    builtin_interfaces::msg::Time_<ContainerAllocator>;
  _state_entry_time_type state_entry_time;
  using _state_duration_type =
    double;
  _state_duration_type state_duration;
  using _detection_duration_type =
    double;
  _detection_duration_type detection_duration;
  using _grasp_planning_duration_type =
    double;
  _grasp_planning_duration_type grasp_planning_duration;
  using _grasp_execution_duration_type =
    double;
  _grasp_execution_duration_type grasp_execution_duration;
  using _place_planning_duration_type =
    double;
  _place_planning_duration_type place_planning_duration;
  using _place_execution_duration_type =
    double;
  _place_execution_duration_type place_execution_duration;
  using _task_id_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _task_id_type task_id;
  using _object_id_type =
    uint32_t;
  _object_id_type object_id;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__state(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->state = _arg;
    return *this;
  }
  Type & set__previous_state(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->previous_state = _arg;
    return *this;
  }
  Type & set__state_entry_time(
    const builtin_interfaces::msg::Time_<ContainerAllocator> & _arg)
  {
    this->state_entry_time = _arg;
    return *this;
  }
  Type & set__state_duration(
    const double & _arg)
  {
    this->state_duration = _arg;
    return *this;
  }
  Type & set__detection_duration(
    const double & _arg)
  {
    this->detection_duration = _arg;
    return *this;
  }
  Type & set__grasp_planning_duration(
    const double & _arg)
  {
    this->grasp_planning_duration = _arg;
    return *this;
  }
  Type & set__grasp_execution_duration(
    const double & _arg)
  {
    this->grasp_execution_duration = _arg;
    return *this;
  }
  Type & set__place_planning_duration(
    const double & _arg)
  {
    this->place_planning_duration = _arg;
    return *this;
  }
  Type & set__place_execution_duration(
    const double & _arg)
  {
    this->place_execution_duration = _arg;
    return *this;
  }
  Type & set__task_id(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->task_id = _arg;
    return *this;
  }
  Type & set__object_id(
    const uint32_t & _arg)
  {
    this->object_id = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_tool::msg::TaskState_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_tool::msg::TaskState_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::TaskState_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::TaskState_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::TaskState_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::TaskState_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::TaskState_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::TaskState_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::TaskState_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::TaskState_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_tool__msg__TaskState
    std::shared_ptr<dexbot_interfaces_tool::msg::TaskState_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_tool__msg__TaskState
    std::shared_ptr<dexbot_interfaces_tool::msg::TaskState_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const TaskState_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->state != other.state) {
      return false;
    }
    if (this->previous_state != other.previous_state) {
      return false;
    }
    if (this->state_entry_time != other.state_entry_time) {
      return false;
    }
    if (this->state_duration != other.state_duration) {
      return false;
    }
    if (this->detection_duration != other.detection_duration) {
      return false;
    }
    if (this->grasp_planning_duration != other.grasp_planning_duration) {
      return false;
    }
    if (this->grasp_execution_duration != other.grasp_execution_duration) {
      return false;
    }
    if (this->place_planning_duration != other.place_planning_duration) {
      return false;
    }
    if (this->place_execution_duration != other.place_execution_duration) {
      return false;
    }
    if (this->task_id != other.task_id) {
      return false;
    }
    if (this->object_id != other.object_id) {
      return false;
    }
    return true;
  }
  bool operator!=(const TaskState_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct TaskState_

// alias to use template instance with default allocator
using TaskState =
  dexbot_interfaces_tool::msg::TaskState_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TASK_STATE__STRUCT_HPP_
