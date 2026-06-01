// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_tool:msg/PlacementAccuracy.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PLACEMENT_ACCURACY__STRUCT_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PLACEMENT_ACCURACY__STRUCT_HPP_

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
// Member 'target_position'
// Member 'actual_position'
#include "geometry_msgs/msg/detail/point__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_tool__msg__PlacementAccuracy __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_tool__msg__PlacementAccuracy __declspec(deprecated)
#endif

namespace dexbot_interfaces_tool
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct PlacementAccuracy_
{
  using Type = PlacementAccuracy_<ContainerAllocator>;

  explicit PlacementAccuracy_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init),
    target_position(_init),
    actual_position(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->position_error_m = 0.0;
      this->target_angle_rad = 0.0;
      this->actual_angle_rad = 0.0;
      this->angle_error_rad = 0.0;
      this->angle_error_deg = 0.0;
      this->meets_threshold = false;
      this->task_id = "";
    }
  }

  explicit PlacementAccuracy_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    target_position(_alloc, _init),
    actual_position(_alloc, _init),
    task_id(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->position_error_m = 0.0;
      this->target_angle_rad = 0.0;
      this->actual_angle_rad = 0.0;
      this->angle_error_rad = 0.0;
      this->angle_error_deg = 0.0;
      this->meets_threshold = false;
      this->task_id = "";
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _target_position_type =
    geometry_msgs::msg::Point_<ContainerAllocator>;
  _target_position_type target_position;
  using _actual_position_type =
    geometry_msgs::msg::Point_<ContainerAllocator>;
  _actual_position_type actual_position;
  using _position_error_m_type =
    double;
  _position_error_m_type position_error_m;
  using _target_angle_rad_type =
    double;
  _target_angle_rad_type target_angle_rad;
  using _actual_angle_rad_type =
    double;
  _actual_angle_rad_type actual_angle_rad;
  using _angle_error_rad_type =
    double;
  _angle_error_rad_type angle_error_rad;
  using _angle_error_deg_type =
    double;
  _angle_error_deg_type angle_error_deg;
  using _meets_threshold_type =
    bool;
  _meets_threshold_type meets_threshold;
  using _task_id_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _task_id_type task_id;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__target_position(
    const geometry_msgs::msg::Point_<ContainerAllocator> & _arg)
  {
    this->target_position = _arg;
    return *this;
  }
  Type & set__actual_position(
    const geometry_msgs::msg::Point_<ContainerAllocator> & _arg)
  {
    this->actual_position = _arg;
    return *this;
  }
  Type & set__position_error_m(
    const double & _arg)
  {
    this->position_error_m = _arg;
    return *this;
  }
  Type & set__target_angle_rad(
    const double & _arg)
  {
    this->target_angle_rad = _arg;
    return *this;
  }
  Type & set__actual_angle_rad(
    const double & _arg)
  {
    this->actual_angle_rad = _arg;
    return *this;
  }
  Type & set__angle_error_rad(
    const double & _arg)
  {
    this->angle_error_rad = _arg;
    return *this;
  }
  Type & set__angle_error_deg(
    const double & _arg)
  {
    this->angle_error_deg = _arg;
    return *this;
  }
  Type & set__meets_threshold(
    const bool & _arg)
  {
    this->meets_threshold = _arg;
    return *this;
  }
  Type & set__task_id(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->task_id = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_tool::msg::PlacementAccuracy_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_tool::msg::PlacementAccuracy_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::PlacementAccuracy_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::PlacementAccuracy_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::PlacementAccuracy_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::PlacementAccuracy_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::PlacementAccuracy_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::PlacementAccuracy_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::PlacementAccuracy_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::PlacementAccuracy_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_tool__msg__PlacementAccuracy
    std::shared_ptr<dexbot_interfaces_tool::msg::PlacementAccuracy_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_tool__msg__PlacementAccuracy
    std::shared_ptr<dexbot_interfaces_tool::msg::PlacementAccuracy_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const PlacementAccuracy_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->target_position != other.target_position) {
      return false;
    }
    if (this->actual_position != other.actual_position) {
      return false;
    }
    if (this->position_error_m != other.position_error_m) {
      return false;
    }
    if (this->target_angle_rad != other.target_angle_rad) {
      return false;
    }
    if (this->actual_angle_rad != other.actual_angle_rad) {
      return false;
    }
    if (this->angle_error_rad != other.angle_error_rad) {
      return false;
    }
    if (this->angle_error_deg != other.angle_error_deg) {
      return false;
    }
    if (this->meets_threshold != other.meets_threshold) {
      return false;
    }
    if (this->task_id != other.task_id) {
      return false;
    }
    return true;
  }
  bool operator!=(const PlacementAccuracy_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct PlacementAccuracy_

// alias to use template instance with default allocator
using PlacementAccuracy =
  dexbot_interfaces_tool::msg::PlacementAccuracy_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PLACEMENT_ACCURACY__STRUCT_HPP_
