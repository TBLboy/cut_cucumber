// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_low:msg/RtCartesianStreamStatus.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__MSG__DETAIL__RT_CARTESIAN_STREAM_STATUS__STRUCT_HPP_
#define DEXBOT_INTERFACES_LOW__MSG__DETAIL__RT_CARTESIAN_STREAM_STATUS__STRUCT_HPP_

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
// Member 'target_pose'
#include "geometry_msgs/msg/detail/pose__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_low__msg__RtCartesianStreamStatus __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_low__msg__RtCartesianStreamStatus __declspec(deprecated)
#endif

namespace dexbot_interfaces_low
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct RtCartesianStreamStatus_
{
  using Type = RtCartesianStreamStatus_<ContainerAllocator>;

  explicit RtCartesianStreamStatus_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init),
    target_pose(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->active = false;
      this->state = "";
      this->use_impedance = false;
      this->position_only = false;
      this->timed_out = false;
      this->timeout_ms = 0ul;
      this->last_target_age_ms = 0.0;
      this->message = "";
    }
  }

  explicit RtCartesianStreamStatus_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    state(_alloc),
    target_pose(_alloc, _init),
    message(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->active = false;
      this->state = "";
      this->use_impedance = false;
      this->position_only = false;
      this->timed_out = false;
      this->timeout_ms = 0ul;
      this->last_target_age_ms = 0.0;
      this->message = "";
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _active_type =
    bool;
  _active_type active;
  using _state_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _state_type state;
  using _use_impedance_type =
    bool;
  _use_impedance_type use_impedance;
  using _position_only_type =
    bool;
  _position_only_type position_only;
  using _timed_out_type =
    bool;
  _timed_out_type timed_out;
  using _timeout_ms_type =
    uint32_t;
  _timeout_ms_type timeout_ms;
  using _last_target_age_ms_type =
    double;
  _last_target_age_ms_type last_target_age_ms;
  using _target_pose_type =
    geometry_msgs::msg::Pose_<ContainerAllocator>;
  _target_pose_type target_pose;
  using _message_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _message_type message;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__active(
    const bool & _arg)
  {
    this->active = _arg;
    return *this;
  }
  Type & set__state(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->state = _arg;
    return *this;
  }
  Type & set__use_impedance(
    const bool & _arg)
  {
    this->use_impedance = _arg;
    return *this;
  }
  Type & set__position_only(
    const bool & _arg)
  {
    this->position_only = _arg;
    return *this;
  }
  Type & set__timed_out(
    const bool & _arg)
  {
    this->timed_out = _arg;
    return *this;
  }
  Type & set__timeout_ms(
    const uint32_t & _arg)
  {
    this->timeout_ms = _arg;
    return *this;
  }
  Type & set__last_target_age_ms(
    const double & _arg)
  {
    this->last_target_age_ms = _arg;
    return *this;
  }
  Type & set__target_pose(
    const geometry_msgs::msg::Pose_<ContainerAllocator> & _arg)
  {
    this->target_pose = _arg;
    return *this;
  }
  Type & set__message(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->message = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_low::msg::RtCartesianStreamStatus_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_low::msg::RtCartesianStreamStatus_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_low::msg::RtCartesianStreamStatus_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_low::msg::RtCartesianStreamStatus_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::msg::RtCartesianStreamStatus_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::msg::RtCartesianStreamStatus_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::msg::RtCartesianStreamStatus_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::msg::RtCartesianStreamStatus_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_low::msg::RtCartesianStreamStatus_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_low::msg::RtCartesianStreamStatus_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_low__msg__RtCartesianStreamStatus
    std::shared_ptr<dexbot_interfaces_low::msg::RtCartesianStreamStatus_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_low__msg__RtCartesianStreamStatus
    std::shared_ptr<dexbot_interfaces_low::msg::RtCartesianStreamStatus_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const RtCartesianStreamStatus_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->active != other.active) {
      return false;
    }
    if (this->state != other.state) {
      return false;
    }
    if (this->use_impedance != other.use_impedance) {
      return false;
    }
    if (this->position_only != other.position_only) {
      return false;
    }
    if (this->timed_out != other.timed_out) {
      return false;
    }
    if (this->timeout_ms != other.timeout_ms) {
      return false;
    }
    if (this->last_target_age_ms != other.last_target_age_ms) {
      return false;
    }
    if (this->target_pose != other.target_pose) {
      return false;
    }
    if (this->message != other.message) {
      return false;
    }
    return true;
  }
  bool operator!=(const RtCartesianStreamStatus_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct RtCartesianStreamStatus_

// alias to use template instance with default allocator
using RtCartesianStreamStatus =
  dexbot_interfaces_low::msg::RtCartesianStreamStatus_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__MSG__DETAIL__RT_CARTESIAN_STREAM_STATUS__STRUCT_HPP_
