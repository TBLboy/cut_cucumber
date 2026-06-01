// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_low:msg/TrajectoryCommand.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__MSG__DETAIL__TRAJECTORY_COMMAND__STRUCT_HPP_
#define DEXBOT_INTERFACES_LOW__MSG__DETAIL__TRAJECTORY_COMMAND__STRUCT_HPP_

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
# define DEPRECATED__dexbot_interfaces_low__msg__TrajectoryCommand __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_low__msg__TrajectoryCommand __declspec(deprecated)
#endif

namespace dexbot_interfaces_low
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct TrajectoryCommand_
{
  using Type = TrajectoryCommand_<ContainerAllocator>;

  explicit TrajectoryCommand_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->speed_scaling = 0.0f;
      this->force_control_enabled = false;
      this->force_threshold = 0.0f;
      this->trajectory_id = "";
      this->num_joints = 0ul;
      this->num_points = 0ul;
    }
  }

  explicit TrajectoryCommand_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    trajectory_id(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->speed_scaling = 0.0f;
      this->force_control_enabled = false;
      this->force_threshold = 0.0f;
      this->trajectory_id = "";
      this->num_joints = 0ul;
      this->num_points = 0ul;
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _timestamps_type =
    std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>>;
  _timestamps_type timestamps;
  using _positions_type =
    std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>>;
  _positions_type positions;
  using _velocities_type =
    std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>>;
  _velocities_type velocities;
  using _accelerations_type =
    std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>>;
  _accelerations_type accelerations;
  using _speed_scaling_type =
    float;
  _speed_scaling_type speed_scaling;
  using _force_control_enabled_type =
    bool;
  _force_control_enabled_type force_control_enabled;
  using _force_threshold_type =
    float;
  _force_threshold_type force_threshold;
  using _trajectory_id_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _trajectory_id_type trajectory_id;
  using _num_joints_type =
    uint32_t;
  _num_joints_type num_joints;
  using _num_points_type =
    uint32_t;
  _num_points_type num_points;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__timestamps(
    const std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>> & _arg)
  {
    this->timestamps = _arg;
    return *this;
  }
  Type & set__positions(
    const std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>> & _arg)
  {
    this->positions = _arg;
    return *this;
  }
  Type & set__velocities(
    const std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>> & _arg)
  {
    this->velocities = _arg;
    return *this;
  }
  Type & set__accelerations(
    const std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>> & _arg)
  {
    this->accelerations = _arg;
    return *this;
  }
  Type & set__speed_scaling(
    const float & _arg)
  {
    this->speed_scaling = _arg;
    return *this;
  }
  Type & set__force_control_enabled(
    const bool & _arg)
  {
    this->force_control_enabled = _arg;
    return *this;
  }
  Type & set__force_threshold(
    const float & _arg)
  {
    this->force_threshold = _arg;
    return *this;
  }
  Type & set__trajectory_id(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->trajectory_id = _arg;
    return *this;
  }
  Type & set__num_joints(
    const uint32_t & _arg)
  {
    this->num_joints = _arg;
    return *this;
  }
  Type & set__num_points(
    const uint32_t & _arg)
  {
    this->num_points = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_low::msg::TrajectoryCommand_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_low::msg::TrajectoryCommand_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_low::msg::TrajectoryCommand_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_low::msg::TrajectoryCommand_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::msg::TrajectoryCommand_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::msg::TrajectoryCommand_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::msg::TrajectoryCommand_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::msg::TrajectoryCommand_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_low::msg::TrajectoryCommand_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_low::msg::TrajectoryCommand_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_low__msg__TrajectoryCommand
    std::shared_ptr<dexbot_interfaces_low::msg::TrajectoryCommand_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_low__msg__TrajectoryCommand
    std::shared_ptr<dexbot_interfaces_low::msg::TrajectoryCommand_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const TrajectoryCommand_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->timestamps != other.timestamps) {
      return false;
    }
    if (this->positions != other.positions) {
      return false;
    }
    if (this->velocities != other.velocities) {
      return false;
    }
    if (this->accelerations != other.accelerations) {
      return false;
    }
    if (this->speed_scaling != other.speed_scaling) {
      return false;
    }
    if (this->force_control_enabled != other.force_control_enabled) {
      return false;
    }
    if (this->force_threshold != other.force_threshold) {
      return false;
    }
    if (this->trajectory_id != other.trajectory_id) {
      return false;
    }
    if (this->num_joints != other.num_joints) {
      return false;
    }
    if (this->num_points != other.num_points) {
      return false;
    }
    return true;
  }
  bool operator!=(const TrajectoryCommand_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct TrajectoryCommand_

// alias to use template instance with default allocator
using TrajectoryCommand =
  dexbot_interfaces_low::msg::TrajectoryCommand_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__MSG__DETAIL__TRAJECTORY_COMMAND__STRUCT_HPP_
