// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_tool:msg/FruitLossRate.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__FRUIT_LOSS_RATE__STRUCT_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__FRUIT_LOSS_RATE__STRUCT_HPP_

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

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_tool__msg__FruitLossRate __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_tool__msg__FruitLossRate __declspec(deprecated)
#endif

namespace dexbot_interfaces_tool
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct FruitLossRate_
{
  using Type = FruitLossRate_<ContainerAllocator>;

  explicit FruitLossRate_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init),
    start_time(_init),
    end_time(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->total_fruits = 0l;
      this->damaged_fruits = 0l;
      this->crushed_fruits = 0l;
      this->dropped_fruits = 0l;
      this->loss_rate = 0.0;
    }
  }

  explicit FruitLossRate_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    start_time(_alloc, _init),
    end_time(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->total_fruits = 0l;
      this->damaged_fruits = 0l;
      this->crushed_fruits = 0l;
      this->dropped_fruits = 0l;
      this->loss_rate = 0.0;
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _total_fruits_type =
    int32_t;
  _total_fruits_type total_fruits;
  using _damaged_fruits_type =
    int32_t;
  _damaged_fruits_type damaged_fruits;
  using _crushed_fruits_type =
    int32_t;
  _crushed_fruits_type crushed_fruits;
  using _dropped_fruits_type =
    int32_t;
  _dropped_fruits_type dropped_fruits;
  using _loss_rate_type =
    double;
  _loss_rate_type loss_rate;
  using _start_time_type =
    builtin_interfaces::msg::Time_<ContainerAllocator>;
  _start_time_type start_time;
  using _end_time_type =
    builtin_interfaces::msg::Time_<ContainerAllocator>;
  _end_time_type end_time;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__total_fruits(
    const int32_t & _arg)
  {
    this->total_fruits = _arg;
    return *this;
  }
  Type & set__damaged_fruits(
    const int32_t & _arg)
  {
    this->damaged_fruits = _arg;
    return *this;
  }
  Type & set__crushed_fruits(
    const int32_t & _arg)
  {
    this->crushed_fruits = _arg;
    return *this;
  }
  Type & set__dropped_fruits(
    const int32_t & _arg)
  {
    this->dropped_fruits = _arg;
    return *this;
  }
  Type & set__loss_rate(
    const double & _arg)
  {
    this->loss_rate = _arg;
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

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_tool::msg::FruitLossRate_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_tool::msg::FruitLossRate_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::FruitLossRate_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::FruitLossRate_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::FruitLossRate_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::FruitLossRate_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::FruitLossRate_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::FruitLossRate_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::FruitLossRate_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::FruitLossRate_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_tool__msg__FruitLossRate
    std::shared_ptr<dexbot_interfaces_tool::msg::FruitLossRate_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_tool__msg__FruitLossRate
    std::shared_ptr<dexbot_interfaces_tool::msg::FruitLossRate_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const FruitLossRate_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->total_fruits != other.total_fruits) {
      return false;
    }
    if (this->damaged_fruits != other.damaged_fruits) {
      return false;
    }
    if (this->crushed_fruits != other.crushed_fruits) {
      return false;
    }
    if (this->dropped_fruits != other.dropped_fruits) {
      return false;
    }
    if (this->loss_rate != other.loss_rate) {
      return false;
    }
    if (this->start_time != other.start_time) {
      return false;
    }
    if (this->end_time != other.end_time) {
      return false;
    }
    return true;
  }
  bool operator!=(const FruitLossRate_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct FruitLossRate_

// alias to use template instance with default allocator
using FruitLossRate =
  dexbot_interfaces_tool::msg::FruitLossRate_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__FRUIT_LOSS_RATE__STRUCT_HPP_
