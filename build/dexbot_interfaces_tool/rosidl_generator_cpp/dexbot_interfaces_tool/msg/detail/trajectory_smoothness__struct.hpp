// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_tool:msg/TrajectorySmoothness.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TRAJECTORY_SMOOTHNESS__STRUCT_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TRAJECTORY_SMOOTHNESS__STRUCT_HPP_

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
# define DEPRECATED__dexbot_interfaces_tool__msg__TrajectorySmoothness __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_tool__msg__TrajectorySmoothness __declspec(deprecated)
#endif

namespace dexbot_interfaces_tool
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct TrajectorySmoothness_
{
  using Type = TrajectorySmoothness_<ContainerAllocator>;

  explicit TrajectorySmoothness_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->jerk_rms = 0.0;
      this->num_samples = 0l;
      this->sampling_interval_s = 0.0;
      this->trajectory_id = "";
      this->max_jerk = 0.0;
      this->mean_jerk = 0.0;
    }
  }

  explicit TrajectorySmoothness_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    trajectory_id(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->jerk_rms = 0.0;
      this->num_samples = 0l;
      this->sampling_interval_s = 0.0;
      this->trajectory_id = "";
      this->max_jerk = 0.0;
      this->mean_jerk = 0.0;
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _jerk_rms_type =
    double;
  _jerk_rms_type jerk_rms;
  using _num_samples_type =
    int32_t;
  _num_samples_type num_samples;
  using _sampling_interval_s_type =
    double;
  _sampling_interval_s_type sampling_interval_s;
  using _trajectory_id_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _trajectory_id_type trajectory_id;
  using _max_jerk_type =
    double;
  _max_jerk_type max_jerk;
  using _mean_jerk_type =
    double;
  _mean_jerk_type mean_jerk;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__jerk_rms(
    const double & _arg)
  {
    this->jerk_rms = _arg;
    return *this;
  }
  Type & set__num_samples(
    const int32_t & _arg)
  {
    this->num_samples = _arg;
    return *this;
  }
  Type & set__sampling_interval_s(
    const double & _arg)
  {
    this->sampling_interval_s = _arg;
    return *this;
  }
  Type & set__trajectory_id(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->trajectory_id = _arg;
    return *this;
  }
  Type & set__max_jerk(
    const double & _arg)
  {
    this->max_jerk = _arg;
    return *this;
  }
  Type & set__mean_jerk(
    const double & _arg)
  {
    this->mean_jerk = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_tool::msg::TrajectorySmoothness_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_tool::msg::TrajectorySmoothness_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::TrajectorySmoothness_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::TrajectorySmoothness_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::TrajectorySmoothness_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::TrajectorySmoothness_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::TrajectorySmoothness_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::TrajectorySmoothness_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::TrajectorySmoothness_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::TrajectorySmoothness_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_tool__msg__TrajectorySmoothness
    std::shared_ptr<dexbot_interfaces_tool::msg::TrajectorySmoothness_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_tool__msg__TrajectorySmoothness
    std::shared_ptr<dexbot_interfaces_tool::msg::TrajectorySmoothness_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const TrajectorySmoothness_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->jerk_rms != other.jerk_rms) {
      return false;
    }
    if (this->num_samples != other.num_samples) {
      return false;
    }
    if (this->sampling_interval_s != other.sampling_interval_s) {
      return false;
    }
    if (this->trajectory_id != other.trajectory_id) {
      return false;
    }
    if (this->max_jerk != other.max_jerk) {
      return false;
    }
    if (this->mean_jerk != other.mean_jerk) {
      return false;
    }
    return true;
  }
  bool operator!=(const TrajectorySmoothness_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct TrajectorySmoothness_

// alias to use template instance with default allocator
using TrajectorySmoothness =
  dexbot_interfaces_tool::msg::TrajectorySmoothness_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__TRAJECTORY_SMOOTHNESS__STRUCT_HPP_
