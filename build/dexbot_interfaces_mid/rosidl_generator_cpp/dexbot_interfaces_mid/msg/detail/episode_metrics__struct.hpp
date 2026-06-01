// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_mid:msg/EpisodeMetrics.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__EPISODE_METRICS__STRUCT_HPP_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__EPISODE_METRICS__STRUCT_HPP_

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
# define DEPRECATED__dexbot_interfaces_mid__msg__EpisodeMetrics __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_mid__msg__EpisodeMetrics __declspec(deprecated)
#endif

namespace dexbot_interfaces_mid
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct EpisodeMetrics_
{
  using Type = EpisodeMetrics_<ContainerAllocator>;

  explicit EpisodeMetrics_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->pick_success = false;
      this->place_success = false;
      this->failure_code = 0;
      this->execution_time_ms = 0.0f;
      this->peak_force = 0.0f;
      this->peak_jerk = 0.0f;
      this->placement_error_m = 0.0f;
      this->placement_error_rad = 0.0f;
      this->experiment_id = "";
      this->template_id = "";
      this->fruit_class = "";
    }
  }

  explicit EpisodeMetrics_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    experiment_id(_alloc),
    template_id(_alloc),
    fruit_class(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->pick_success = false;
      this->place_success = false;
      this->failure_code = 0;
      this->execution_time_ms = 0.0f;
      this->peak_force = 0.0f;
      this->peak_jerk = 0.0f;
      this->placement_error_m = 0.0f;
      this->placement_error_rad = 0.0f;
      this->experiment_id = "";
      this->template_id = "";
      this->fruit_class = "";
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _pick_success_type =
    bool;
  _pick_success_type pick_success;
  using _place_success_type =
    bool;
  _place_success_type place_success;
  using _failure_code_type =
    uint16_t;
  _failure_code_type failure_code;
  using _execution_time_ms_type =
    float;
  _execution_time_ms_type execution_time_ms;
  using _peak_force_type =
    float;
  _peak_force_type peak_force;
  using _peak_jerk_type =
    float;
  _peak_jerk_type peak_jerk;
  using _placement_error_m_type =
    float;
  _placement_error_m_type placement_error_m;
  using _placement_error_rad_type =
    float;
  _placement_error_rad_type placement_error_rad;
  using _experiment_id_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _experiment_id_type experiment_id;
  using _template_id_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _template_id_type template_id;
  using _fruit_class_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _fruit_class_type fruit_class;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__pick_success(
    const bool & _arg)
  {
    this->pick_success = _arg;
    return *this;
  }
  Type & set__place_success(
    const bool & _arg)
  {
    this->place_success = _arg;
    return *this;
  }
  Type & set__failure_code(
    const uint16_t & _arg)
  {
    this->failure_code = _arg;
    return *this;
  }
  Type & set__execution_time_ms(
    const float & _arg)
  {
    this->execution_time_ms = _arg;
    return *this;
  }
  Type & set__peak_force(
    const float & _arg)
  {
    this->peak_force = _arg;
    return *this;
  }
  Type & set__peak_jerk(
    const float & _arg)
  {
    this->peak_jerk = _arg;
    return *this;
  }
  Type & set__placement_error_m(
    const float & _arg)
  {
    this->placement_error_m = _arg;
    return *this;
  }
  Type & set__placement_error_rad(
    const float & _arg)
  {
    this->placement_error_rad = _arg;
    return *this;
  }
  Type & set__experiment_id(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->experiment_id = _arg;
    return *this;
  }
  Type & set__template_id(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->template_id = _arg;
    return *this;
  }
  Type & set__fruit_class(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->fruit_class = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_mid::msg::EpisodeMetrics_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_mid::msg::EpisodeMetrics_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::msg::EpisodeMetrics_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::msg::EpisodeMetrics_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::msg::EpisodeMetrics_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::msg::EpisodeMetrics_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::msg::EpisodeMetrics_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::msg::EpisodeMetrics_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::msg::EpisodeMetrics_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::msg::EpisodeMetrics_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_mid__msg__EpisodeMetrics
    std::shared_ptr<dexbot_interfaces_mid::msg::EpisodeMetrics_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_mid__msg__EpisodeMetrics
    std::shared_ptr<dexbot_interfaces_mid::msg::EpisodeMetrics_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const EpisodeMetrics_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->pick_success != other.pick_success) {
      return false;
    }
    if (this->place_success != other.place_success) {
      return false;
    }
    if (this->failure_code != other.failure_code) {
      return false;
    }
    if (this->execution_time_ms != other.execution_time_ms) {
      return false;
    }
    if (this->peak_force != other.peak_force) {
      return false;
    }
    if (this->peak_jerk != other.peak_jerk) {
      return false;
    }
    if (this->placement_error_m != other.placement_error_m) {
      return false;
    }
    if (this->placement_error_rad != other.placement_error_rad) {
      return false;
    }
    if (this->experiment_id != other.experiment_id) {
      return false;
    }
    if (this->template_id != other.template_id) {
      return false;
    }
    if (this->fruit_class != other.fruit_class) {
      return false;
    }
    return true;
  }
  bool operator!=(const EpisodeMetrics_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct EpisodeMetrics_

// alias to use template instance with default allocator
using EpisodeMetrics =
  dexbot_interfaces_mid::msg::EpisodeMetrics_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace dexbot_interfaces_mid

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__EPISODE_METRICS__STRUCT_HPP_
