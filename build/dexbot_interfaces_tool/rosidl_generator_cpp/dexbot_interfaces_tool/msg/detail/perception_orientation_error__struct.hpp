// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_tool:msg/PerceptionOrientationError.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_ORIENTATION_ERROR__STRUCT_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_ORIENTATION_ERROR__STRUCT_HPP_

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

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_tool__msg__PerceptionOrientationError __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_tool__msg__PerceptionOrientationError __declspec(deprecated)
#endif

namespace dexbot_interfaces_tool
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct PerceptionOrientationError_
{
  using Type = PerceptionOrientationError_<ContainerAllocator>;

  explicit PerceptionOrientationError_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      std::fill<typename std::array<double, 9>::iterator, double>(this->predicted_rotation.begin(), this->predicted_rotation.end(), 0.0);
      std::fill<typename std::array<double, 9>::iterator, double>(this->ground_truth_rotation.begin(), this->ground_truth_rotation.end(), 0.0);
      this->orientation_error_rad = 0.0;
      this->orientation_error_deg = 0.0;
      this->object_id = "";
    }
  }

  explicit PerceptionOrientationError_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    predicted_rotation(_alloc),
    ground_truth_rotation(_alloc),
    object_id(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      std::fill<typename std::array<double, 9>::iterator, double>(this->predicted_rotation.begin(), this->predicted_rotation.end(), 0.0);
      std::fill<typename std::array<double, 9>::iterator, double>(this->ground_truth_rotation.begin(), this->ground_truth_rotation.end(), 0.0);
      this->orientation_error_rad = 0.0;
      this->orientation_error_deg = 0.0;
      this->object_id = "";
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _predicted_rotation_type =
    std::array<double, 9>;
  _predicted_rotation_type predicted_rotation;
  using _ground_truth_rotation_type =
    std::array<double, 9>;
  _ground_truth_rotation_type ground_truth_rotation;
  using _orientation_error_rad_type =
    double;
  _orientation_error_rad_type orientation_error_rad;
  using _orientation_error_deg_type =
    double;
  _orientation_error_deg_type orientation_error_deg;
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
  Type & set__predicted_rotation(
    const std::array<double, 9> & _arg)
  {
    this->predicted_rotation = _arg;
    return *this;
  }
  Type & set__ground_truth_rotation(
    const std::array<double, 9> & _arg)
  {
    this->ground_truth_rotation = _arg;
    return *this;
  }
  Type & set__orientation_error_rad(
    const double & _arg)
  {
    this->orientation_error_rad = _arg;
    return *this;
  }
  Type & set__orientation_error_deg(
    const double & _arg)
  {
    this->orientation_error_deg = _arg;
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
    dexbot_interfaces_tool::msg::PerceptionOrientationError_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_tool::msg::PerceptionOrientationError_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::PerceptionOrientationError_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::PerceptionOrientationError_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::PerceptionOrientationError_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::PerceptionOrientationError_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::PerceptionOrientationError_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::PerceptionOrientationError_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::PerceptionOrientationError_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::PerceptionOrientationError_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_tool__msg__PerceptionOrientationError
    std::shared_ptr<dexbot_interfaces_tool::msg::PerceptionOrientationError_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_tool__msg__PerceptionOrientationError
    std::shared_ptr<dexbot_interfaces_tool::msg::PerceptionOrientationError_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const PerceptionOrientationError_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->predicted_rotation != other.predicted_rotation) {
      return false;
    }
    if (this->ground_truth_rotation != other.ground_truth_rotation) {
      return false;
    }
    if (this->orientation_error_rad != other.orientation_error_rad) {
      return false;
    }
    if (this->orientation_error_deg != other.orientation_error_deg) {
      return false;
    }
    if (this->object_id != other.object_id) {
      return false;
    }
    return true;
  }
  bool operator!=(const PerceptionOrientationError_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct PerceptionOrientationError_

// alias to use template instance with default allocator
using PerceptionOrientationError =
  dexbot_interfaces_tool::msg::PerceptionOrientationError_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_ORIENTATION_ERROR__STRUCT_HPP_
