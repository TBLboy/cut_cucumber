// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_tool:msg/EndToEndTime.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__END_TO_END_TIME__STRUCT_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__END_TO_END_TIME__STRUCT_HPP_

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
# define DEPRECATED__dexbot_interfaces_tool__msg__EndToEndTime __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_tool__msg__EndToEndTime __declspec(deprecated)
#endif

namespace dexbot_interfaces_tool
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct EndToEndTime_
{
  using Type = EndToEndTime_<ContainerAllocator>;

  explicit EndToEndTime_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->command_received_time_ns = 0ll;
      this->ready_for_next_time_ns = 0ll;
      this->execution_time_s = 0.0;
      this->task_id = "";
      this->perception_time_s = 0.0;
      this->planning_time_s = 0.0;
      this->execution_time_s_detail = 0.0;
      this->placement_time_s = 0.0;
    }
  }

  explicit EndToEndTime_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    task_id(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->command_received_time_ns = 0ll;
      this->ready_for_next_time_ns = 0ll;
      this->execution_time_s = 0.0;
      this->task_id = "";
      this->perception_time_s = 0.0;
      this->planning_time_s = 0.0;
      this->execution_time_s_detail = 0.0;
      this->placement_time_s = 0.0;
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _command_received_time_ns_type =
    int64_t;
  _command_received_time_ns_type command_received_time_ns;
  using _ready_for_next_time_ns_type =
    int64_t;
  _ready_for_next_time_ns_type ready_for_next_time_ns;
  using _execution_time_s_type =
    double;
  _execution_time_s_type execution_time_s;
  using _task_id_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _task_id_type task_id;
  using _perception_time_s_type =
    double;
  _perception_time_s_type perception_time_s;
  using _planning_time_s_type =
    double;
  _planning_time_s_type planning_time_s;
  using _execution_time_s_detail_type =
    double;
  _execution_time_s_detail_type execution_time_s_detail;
  using _placement_time_s_type =
    double;
  _placement_time_s_type placement_time_s;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__command_received_time_ns(
    const int64_t & _arg)
  {
    this->command_received_time_ns = _arg;
    return *this;
  }
  Type & set__ready_for_next_time_ns(
    const int64_t & _arg)
  {
    this->ready_for_next_time_ns = _arg;
    return *this;
  }
  Type & set__execution_time_s(
    const double & _arg)
  {
    this->execution_time_s = _arg;
    return *this;
  }
  Type & set__task_id(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->task_id = _arg;
    return *this;
  }
  Type & set__perception_time_s(
    const double & _arg)
  {
    this->perception_time_s = _arg;
    return *this;
  }
  Type & set__planning_time_s(
    const double & _arg)
  {
    this->planning_time_s = _arg;
    return *this;
  }
  Type & set__execution_time_s_detail(
    const double & _arg)
  {
    this->execution_time_s_detail = _arg;
    return *this;
  }
  Type & set__placement_time_s(
    const double & _arg)
  {
    this->placement_time_s = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_tool::msg::EndToEndTime_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_tool::msg::EndToEndTime_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::EndToEndTime_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::EndToEndTime_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::EndToEndTime_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::EndToEndTime_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::EndToEndTime_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::EndToEndTime_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::EndToEndTime_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::EndToEndTime_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_tool__msg__EndToEndTime
    std::shared_ptr<dexbot_interfaces_tool::msg::EndToEndTime_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_tool__msg__EndToEndTime
    std::shared_ptr<dexbot_interfaces_tool::msg::EndToEndTime_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const EndToEndTime_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->command_received_time_ns != other.command_received_time_ns) {
      return false;
    }
    if (this->ready_for_next_time_ns != other.ready_for_next_time_ns) {
      return false;
    }
    if (this->execution_time_s != other.execution_time_s) {
      return false;
    }
    if (this->task_id != other.task_id) {
      return false;
    }
    if (this->perception_time_s != other.perception_time_s) {
      return false;
    }
    if (this->planning_time_s != other.planning_time_s) {
      return false;
    }
    if (this->execution_time_s_detail != other.execution_time_s_detail) {
      return false;
    }
    if (this->placement_time_s != other.placement_time_s) {
      return false;
    }
    return true;
  }
  bool operator!=(const EndToEndTime_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct EndToEndTime_

// alias to use template instance with default allocator
using EndToEndTime =
  dexbot_interfaces_tool::msg::EndToEndTime_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__END_TO_END_TIME__STRUCT_HPP_
