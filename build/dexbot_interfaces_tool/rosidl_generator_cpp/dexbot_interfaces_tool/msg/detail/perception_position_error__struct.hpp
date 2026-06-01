// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_tool:msg/PerceptionPositionError.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_POSITION_ERROR__STRUCT_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_POSITION_ERROR__STRUCT_HPP_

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
// Member 'predicted_position'
// Member 'ground_truth_position'
#include "geometry_msgs/msg/detail/point__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_tool__msg__PerceptionPositionError __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_tool__msg__PerceptionPositionError __declspec(deprecated)
#endif

namespace dexbot_interfaces_tool
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct PerceptionPositionError_
{
  using Type = PerceptionPositionError_<ContainerAllocator>;

  explicit PerceptionPositionError_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init),
    predicted_position(_init),
    ground_truth_position(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->position_error = 0.0;
      this->object_id = "";
    }
  }

  explicit PerceptionPositionError_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    predicted_position(_alloc, _init),
    ground_truth_position(_alloc, _init),
    object_id(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->position_error = 0.0;
      this->object_id = "";
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _predicted_position_type =
    geometry_msgs::msg::Point_<ContainerAllocator>;
  _predicted_position_type predicted_position;
  using _ground_truth_position_type =
    geometry_msgs::msg::Point_<ContainerAllocator>;
  _ground_truth_position_type ground_truth_position;
  using _position_error_type =
    double;
  _position_error_type position_error;
  using _object_id_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _object_id_type object_id;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__predicted_position(
    const geometry_msgs::msg::Point_<ContainerAllocator> & _arg)
  {
    this->predicted_position = _arg;
    return *this;
  }
  Type & set__ground_truth_position(
    const geometry_msgs::msg::Point_<ContainerAllocator> & _arg)
  {
    this->ground_truth_position = _arg;
    return *this;
  }
  Type & set__position_error(
    const double & _arg)
  {
    this->position_error = _arg;
    return *this;
  }
  Type & set__object_id(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->object_id = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_tool::msg::PerceptionPositionError_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_tool::msg::PerceptionPositionError_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::PerceptionPositionError_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::PerceptionPositionError_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::PerceptionPositionError_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::PerceptionPositionError_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::PerceptionPositionError_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::PerceptionPositionError_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::PerceptionPositionError_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::PerceptionPositionError_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_tool__msg__PerceptionPositionError
    std::shared_ptr<dexbot_interfaces_tool::msg::PerceptionPositionError_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_tool__msg__PerceptionPositionError
    std::shared_ptr<dexbot_interfaces_tool::msg::PerceptionPositionError_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const PerceptionPositionError_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->predicted_position != other.predicted_position) {
      return false;
    }
    if (this->ground_truth_position != other.ground_truth_position) {
      return false;
    }
    if (this->position_error != other.position_error) {
      return false;
    }
    if (this->object_id != other.object_id) {
      return false;
    }
    return true;
  }
  bool operator!=(const PerceptionPositionError_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct PerceptionPositionError_

// alias to use template instance with default allocator
using PerceptionPositionError =
  dexbot_interfaces_tool::msg::PerceptionPositionError_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_POSITION_ERROR__STRUCT_HPP_
