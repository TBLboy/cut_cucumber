// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_mid:msg/GraspResult.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_RESULT__STRUCT_HPP_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_RESULT__STRUCT_HPP_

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
// Member 'start_time'
// Member 'end_time'
#include "builtin_interfaces/msg/detail/time__struct.hpp"
// Member 'target_pose'
// Member 'actual_pose'
#include "geometry_msgs/msg/detail/pose__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_mid__msg__GraspResult __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_mid__msg__GraspResult __declspec(deprecated)
#endif

namespace dexbot_interfaces_mid
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct GraspResult_
{
  using Type = GraspResult_<ContainerAllocator>;

  explicit GraspResult_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init),
    start_time(_init),
    end_time(_init),
    target_pose(_init),
    actual_pose(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->failure_type = "";
      this->task_id = "";
      this->object_id = 0ul;
    }
  }

  explicit GraspResult_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    failure_type(_alloc),
    start_time(_alloc, _init),
    end_time(_alloc, _init),
    target_pose(_alloc, _init),
    actual_pose(_alloc, _init),
    task_id(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->failure_type = "";
      this->task_id = "";
      this->object_id = 0ul;
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _success_type =
    bool;
  _success_type success;
  using _failure_type_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _failure_type_type failure_type;
  using _start_time_type =
    builtin_interfaces::msg::Time_<ContainerAllocator>;
  _start_time_type start_time;
  using _end_time_type =
    builtin_interfaces::msg::Time_<ContainerAllocator>;
  _end_time_type end_time;
  using _target_pose_type =
    geometry_msgs::msg::Pose_<ContainerAllocator>;
  _target_pose_type target_pose;
  using _actual_pose_type =
    geometry_msgs::msg::Pose_<ContainerAllocator>;
  _actual_pose_type actual_pose;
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
  Type & set__success(
    const bool & _arg)
  {
    this->success = _arg;
    return *this;
  }
  Type & set__failure_type(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->failure_type = _arg;
    return *this;
  }
  Type & set__start_time(
    const builtin_interfaces::msg::Time_<ContainerAllocator> & _arg)
  {
    this->start_time = _arg;
    return *this;
  }
  Type & set__end_time(
    const builtin_interfaces::msg::Time_<ContainerAllocator> & _arg)
  {
    this->end_time = _arg;
    return *this;
  }
  Type & set__target_pose(
    const geometry_msgs::msg::Pose_<ContainerAllocator> & _arg)
  {
    this->target_pose = _arg;
    return *this;
  }
  Type & set__actual_pose(
    const geometry_msgs::msg::Pose_<ContainerAllocator> & _arg)
  {
    this->actual_pose = _arg;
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
    dexbot_interfaces_mid::msg::GraspResult_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_mid::msg::GraspResult_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::msg::GraspResult_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::msg::GraspResult_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::msg::GraspResult_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::msg::GraspResult_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::msg::GraspResult_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::msg::GraspResult_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::msg::GraspResult_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::msg::GraspResult_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_mid__msg__GraspResult
    std::shared_ptr<dexbot_interfaces_mid::msg::GraspResult_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_mid__msg__GraspResult
    std::shared_ptr<dexbot_interfaces_mid::msg::GraspResult_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const GraspResult_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->success != other.success) {
      return false;
    }
    if (this->failure_type != other.failure_type) {
      return false;
    }
    if (this->start_time != other.start_time) {
      return false;
    }
    if (this->end_time != other.end_time) {
      return false;
    }
    if (this->target_pose != other.target_pose) {
      return false;
    }
    if (this->actual_pose != other.actual_pose) {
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
  bool operator!=(const GraspResult_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct GraspResult_

// alias to use template instance with default allocator
using GraspResult =
  dexbot_interfaces_mid::msg::GraspResult_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace dexbot_interfaces_mid

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_RESULT__STRUCT_HPP_
