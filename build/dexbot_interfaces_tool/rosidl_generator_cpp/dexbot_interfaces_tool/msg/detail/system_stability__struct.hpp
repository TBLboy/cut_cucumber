// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_tool:msg/SystemStability.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__SYSTEM_STABILITY__STRUCT_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__SYSTEM_STABILITY__STRUCT_HPP_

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
# define DEPRECATED__dexbot_interfaces_tool__msg__SystemStability __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_tool__msg__SystemStability __declspec(deprecated)
#endif

namespace dexbot_interfaces_tool
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct SystemStability_
{
  using Type = SystemStability_<ContainerAllocator>;

  explicit SystemStability_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init),
    start_time(_init),
    end_time(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->total_runtime_hours = 0.0;
      this->num_failures = 0l;
      this->mtbf_hours = 0.0;
      this->intervention_frequency = 0.0;
      this->software_crashes = 0l;
      this->hardware_failures = 0l;
      this->emergency_stops = 0l;
      this->manual_resets = 0l;
    }
  }

  explicit SystemStability_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    start_time(_alloc, _init),
    end_time(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->total_runtime_hours = 0.0;
      this->num_failures = 0l;
      this->mtbf_hours = 0.0;
      this->intervention_frequency = 0.0;
      this->software_crashes = 0l;
      this->hardware_failures = 0l;
      this->emergency_stops = 0l;
      this->manual_resets = 0l;
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _total_runtime_hours_type =
    double;
  _total_runtime_hours_type total_runtime_hours;
  using _num_failures_type =
    int32_t;
  _num_failures_type num_failures;
  using _mtbf_hours_type =
    double;
  _mtbf_hours_type mtbf_hours;
  using _intervention_frequency_type =
    double;
  _intervention_frequency_type intervention_frequency;
  using _software_crashes_type =
    int32_t;
  _software_crashes_type software_crashes;
  using _hardware_failures_type =
    int32_t;
  _hardware_failures_type hardware_failures;
  using _emergency_stops_type =
    int32_t;
  _emergency_stops_type emergency_stops;
  using _manual_resets_type =
    int32_t;
  _manual_resets_type manual_resets;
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
  Type & set__total_runtime_hours(
    const double & _arg)
  {
    this->total_runtime_hours = _arg;
    return *this;
  }
  Type & set__num_failures(
    const int32_t & _arg)
  {
    this->num_failures = _arg;
    return *this;
  }
  Type & set__mtbf_hours(
    const double & _arg)
  {
    this->mtbf_hours = _arg;
    return *this;
  }
  Type & set__intervention_frequency(
    const double & _arg)
  {
    this->intervention_frequency = _arg;
    return *this;
  }
  Type & set__software_crashes(
    const int32_t & _arg)
  {
    this->software_crashes = _arg;
    return *this;
  }
  Type & set__hardware_failures(
    const int32_t & _arg)
  {
    this->hardware_failures = _arg;
    return *this;
  }
  Type & set__emergency_stops(
    const int32_t & _arg)
  {
    this->emergency_stops = _arg;
    return *this;
  }
  Type & set__manual_resets(
    const int32_t & _arg)
  {
    this->manual_resets = _arg;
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
    dexbot_interfaces_tool::msg::SystemStability_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_tool::msg::SystemStability_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::SystemStability_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::SystemStability_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::SystemStability_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::SystemStability_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::SystemStability_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::SystemStability_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::SystemStability_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::SystemStability_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_tool__msg__SystemStability
    std::shared_ptr<dexbot_interfaces_tool::msg::SystemStability_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_tool__msg__SystemStability
    std::shared_ptr<dexbot_interfaces_tool::msg::SystemStability_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const SystemStability_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->total_runtime_hours != other.total_runtime_hours) {
      return false;
    }
    if (this->num_failures != other.num_failures) {
      return false;
    }
    if (this->mtbf_hours != other.mtbf_hours) {
      return false;
    }
    if (this->intervention_frequency != other.intervention_frequency) {
      return false;
    }
    if (this->software_crashes != other.software_crashes) {
      return false;
    }
    if (this->hardware_failures != other.hardware_failures) {
      return false;
    }
    if (this->emergency_stops != other.emergency_stops) {
      return false;
    }
    if (this->manual_resets != other.manual_resets) {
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
  bool operator!=(const SystemStability_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct SystemStability_

// alias to use template instance with default allocator
using SystemStability =
  dexbot_interfaces_tool::msg::SystemStability_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__SYSTEM_STABILITY__STRUCT_HPP_
