// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_tool:msg/GraspSuccessRate.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__GRASP_SUCCESS_RATE__STRUCT_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__GRASP_SUCCESS_RATE__STRUCT_HPP_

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
# define DEPRECATED__dexbot_interfaces_tool__msg__GraspSuccessRate __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_tool__msg__GraspSuccessRate __declspec(deprecated)
#endif

namespace dexbot_interfaces_tool
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct GraspSuccessRate_
{
  using Type = GraspSuccessRate_<ContainerAllocator>;

  explicit GraspSuccessRate_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init),
    start_time(_init),
    end_time(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->total_attempts = 0l;
      this->successful_grasps = 0l;
      this->failed_grasps = 0l;
      this->missed_grasps = 0l;
      this->drops = 0l;
      this->damages = 0l;
      this->placement_errors = 0l;
      this->success_rate = 0.0;
    }
  }

  explicit GraspSuccessRate_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    start_time(_alloc, _init),
    end_time(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->total_attempts = 0l;
      this->successful_grasps = 0l;
      this->failed_grasps = 0l;
      this->missed_grasps = 0l;
      this->drops = 0l;
      this->damages = 0l;
      this->placement_errors = 0l;
      this->success_rate = 0.0;
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _total_attempts_type =
    int32_t;
  _total_attempts_type total_attempts;
  using _successful_grasps_type =
    int32_t;
  _successful_grasps_type successful_grasps;
  using _failed_grasps_type =
    int32_t;
  _failed_grasps_type failed_grasps;
  using _missed_grasps_type =
    int32_t;
  _missed_grasps_type missed_grasps;
  using _drops_type =
    int32_t;
  _drops_type drops;
  using _damages_type =
    int32_t;
  _damages_type damages;
  using _placement_errors_type =
    int32_t;
  _placement_errors_type placement_errors;
  using _success_rate_type =
    double;
  _success_rate_type success_rate;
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
  Type & set__total_attempts(
    const int32_t & _arg)
  {
    this->total_attempts = _arg;
    return *this;
  }
  Type & set__successful_grasps(
    const int32_t & _arg)
  {
    this->successful_grasps = _arg;
    return *this;
  }
  Type & set__failed_grasps(
    const int32_t & _arg)
  {
    this->failed_grasps = _arg;
    return *this;
  }
  Type & set__missed_grasps(
    const int32_t & _arg)
  {
    this->missed_grasps = _arg;
    return *this;
  }
  Type & set__drops(
    const int32_t & _arg)
  {
    this->drops = _arg;
    return *this;
  }
  Type & set__damages(
    const int32_t & _arg)
  {
    this->damages = _arg;
    return *this;
  }
  Type & set__placement_errors(
    const int32_t & _arg)
  {
    this->placement_errors = _arg;
    return *this;
  }
  Type & set__success_rate(
    const double & _arg)
  {
    this->success_rate = _arg;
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
    dexbot_interfaces_tool::msg::GraspSuccessRate_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_tool::msg::GraspSuccessRate_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::GraspSuccessRate_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::GraspSuccessRate_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::GraspSuccessRate_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::GraspSuccessRate_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::GraspSuccessRate_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::GraspSuccessRate_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::GraspSuccessRate_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::GraspSuccessRate_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_tool__msg__GraspSuccessRate
    std::shared_ptr<dexbot_interfaces_tool::msg::GraspSuccessRate_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_tool__msg__GraspSuccessRate
    std::shared_ptr<dexbot_interfaces_tool::msg::GraspSuccessRate_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const GraspSuccessRate_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->total_attempts != other.total_attempts) {
      return false;
    }
    if (this->successful_grasps != other.successful_grasps) {
      return false;
    }
    if (this->failed_grasps != other.failed_grasps) {
      return false;
    }
    if (this->missed_grasps != other.missed_grasps) {
      return false;
    }
    if (this->drops != other.drops) {
      return false;
    }
    if (this->damages != other.damages) {
      return false;
    }
    if (this->placement_errors != other.placement_errors) {
      return false;
    }
    if (this->success_rate != other.success_rate) {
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
  bool operator!=(const GraspSuccessRate_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct GraspSuccessRate_

// alias to use template instance with default allocator
using GraspSuccessRate =
  dexbot_interfaces_tool::msg::GraspSuccessRate_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__GRASP_SUCCESS_RATE__STRUCT_HPP_
