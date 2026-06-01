// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_mid:msg/ObstacleBox.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__OBSTACLE_BOX__STRUCT_HPP_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__OBSTACLE_BOX__STRUCT_HPP_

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
# define DEPRECATED__dexbot_interfaces_mid__msg__ObstacleBox __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_mid__msg__ObstacleBox __declspec(deprecated)
#endif

namespace dexbot_interfaces_mid
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct ObstacleBox_
{
  using Type = ObstacleBox_<ContainerAllocator>;

  explicit ObstacleBox_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->valid = false;
      this->min_x_m = 0.0;
      this->max_x_m = 0.0;
      this->min_y_m = 0.0;
      this->max_y_m = 0.0;
      this->min_z_m = 0.0;
      this->max_z_m = 0.0;
    }
  }

  explicit ObstacleBox_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->valid = false;
      this->min_x_m = 0.0;
      this->max_x_m = 0.0;
      this->min_y_m = 0.0;
      this->max_y_m = 0.0;
      this->min_z_m = 0.0;
      this->max_z_m = 0.0;
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _valid_type =
    bool;
  _valid_type valid;
  using _min_x_m_type =
    double;
  _min_x_m_type min_x_m;
  using _max_x_m_type =
    double;
  _max_x_m_type max_x_m;
  using _min_y_m_type =
    double;
  _min_y_m_type min_y_m;
  using _max_y_m_type =
    double;
  _max_y_m_type max_y_m;
  using _min_z_m_type =
    double;
  _min_z_m_type min_z_m;
  using _max_z_m_type =
    double;
  _max_z_m_type max_z_m;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__valid(
    const bool & _arg)
  {
    this->valid = _arg;
    return *this;
  }
  Type & set__min_x_m(
    const double & _arg)
  {
    this->min_x_m = _arg;
    return *this;
  }
  Type & set__max_x_m(
    const double & _arg)
  {
    this->max_x_m = _arg;
    return *this;
  }
  Type & set__min_y_m(
    const double & _arg)
  {
    this->min_y_m = _arg;
    return *this;
  }
  Type & set__max_y_m(
    const double & _arg)
  {
    this->max_y_m = _arg;
    return *this;
  }
  Type & set__min_z_m(
    const double & _arg)
  {
    this->min_z_m = _arg;
    return *this;
  }
  Type & set__max_z_m(
    const double & _arg)
  {
    this->max_z_m = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_mid::msg::ObstacleBox_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_mid::msg::ObstacleBox_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::msg::ObstacleBox_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::msg::ObstacleBox_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::msg::ObstacleBox_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::msg::ObstacleBox_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::msg::ObstacleBox_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::msg::ObstacleBox_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::msg::ObstacleBox_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::msg::ObstacleBox_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_mid__msg__ObstacleBox
    std::shared_ptr<dexbot_interfaces_mid::msg::ObstacleBox_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_mid__msg__ObstacleBox
    std::shared_ptr<dexbot_interfaces_mid::msg::ObstacleBox_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const ObstacleBox_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->valid != other.valid) {
      return false;
    }
    if (this->min_x_m != other.min_x_m) {
      return false;
    }
    if (this->max_x_m != other.max_x_m) {
      return false;
    }
    if (this->min_y_m != other.min_y_m) {
      return false;
    }
    if (this->max_y_m != other.max_y_m) {
      return false;
    }
    if (this->min_z_m != other.min_z_m) {
      return false;
    }
    if (this->max_z_m != other.max_z_m) {
      return false;
    }
    return true;
  }
  bool operator!=(const ObstacleBox_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct ObstacleBox_

// alias to use template instance with default allocator
using ObstacleBox =
  dexbot_interfaces_mid::msg::ObstacleBox_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace dexbot_interfaces_mid

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__OBSTACLE_BOX__STRUCT_HPP_
