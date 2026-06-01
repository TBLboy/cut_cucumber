// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_low:srv/MoveRtCartesianSegment.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_RT_CARTESIAN_SEGMENT__STRUCT_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_RT_CARTESIAN_SEGMENT__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


// Include directives for member types
// Member 'target_pose'
#include "geometry_msgs/msg/detail/pose__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request __declspec(deprecated)
#endif

namespace dexbot_interfaces_low
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct MoveRtCartesianSegment_Request_
{
  using Type = MoveRtCartesianSegment_Request_<ContainerAllocator>;

  explicit MoveRtCartesianSegment_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : target_pose(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->duration_s = 0.0;
      this->speed_scale = 0.0;
      this->max_linear_velocity = 0.0;
      this->max_angular_velocity = 0.0;
      this->use_impedance = false;
    }
  }

  explicit MoveRtCartesianSegment_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : target_pose(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->duration_s = 0.0;
      this->speed_scale = 0.0;
      this->max_linear_velocity = 0.0;
      this->max_angular_velocity = 0.0;
      this->use_impedance = false;
    }
  }

  // field types and members
  using _target_pose_type =
    geometry_msgs::msg::Pose_<ContainerAllocator>;
  _target_pose_type target_pose;
  using _duration_s_type =
    double;
  _duration_s_type duration_s;
  using _speed_scale_type =
    double;
  _speed_scale_type speed_scale;
  using _max_linear_velocity_type =
    double;
  _max_linear_velocity_type max_linear_velocity;
  using _max_angular_velocity_type =
    double;
  _max_angular_velocity_type max_angular_velocity;
  using _use_impedance_type =
    bool;
  _use_impedance_type use_impedance;
  using _stiffness_type =
    std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>>;
  _stiffness_type stiffness;

  // setters for named parameter idiom
  Type & set__target_pose(
    const geometry_msgs::msg::Pose_<ContainerAllocator> & _arg)
  {
    this->target_pose = _arg;
    return *this;
  }
  Type & set__duration_s(
    const double & _arg)
  {
    this->duration_s = _arg;
    return *this;
  }
  Type & set__speed_scale(
    const double & _arg)
  {
    this->speed_scale = _arg;
    return *this;
  }
  Type & set__max_linear_velocity(
    const double & _arg)
  {
    this->max_linear_velocity = _arg;
    return *this;
  }
  Type & set__max_angular_velocity(
    const double & _arg)
  {
    this->max_angular_velocity = _arg;
    return *this;
  }
  Type & set__use_impedance(
    const bool & _arg)
  {
    this->use_impedance = _arg;
    return *this;
  }
  Type & set__stiffness(
    const std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>> & _arg)
  {
    this->stiffness = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_low::srv::MoveRtCartesianSegment_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_low::srv::MoveRtCartesianSegment_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::MoveRtCartesianSegment_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::MoveRtCartesianSegment_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::MoveRtCartesianSegment_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::MoveRtCartesianSegment_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::MoveRtCartesianSegment_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::MoveRtCartesianSegment_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::MoveRtCartesianSegment_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::MoveRtCartesianSegment_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request
    std::shared_ptr<dexbot_interfaces_low::srv::MoveRtCartesianSegment_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_low__srv__MoveRtCartesianSegment_Request
    std::shared_ptr<dexbot_interfaces_low::srv::MoveRtCartesianSegment_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveRtCartesianSegment_Request_ & other) const
  {
    if (this->target_pose != other.target_pose) {
      return false;
    }
    if (this->duration_s != other.duration_s) {
      return false;
    }
    if (this->speed_scale != other.speed_scale) {
      return false;
    }
    if (this->max_linear_velocity != other.max_linear_velocity) {
      return false;
    }
    if (this->max_angular_velocity != other.max_angular_velocity) {
      return false;
    }
    if (this->use_impedance != other.use_impedance) {
      return false;
    }
    if (this->stiffness != other.stiffness) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveRtCartesianSegment_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveRtCartesianSegment_Request_

// alias to use template instance with default allocator
using MoveRtCartesianSegment_Request =
  dexbot_interfaces_low::srv::MoveRtCartesianSegment_Request_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace dexbot_interfaces_low


#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response __declspec(deprecated)
#endif

namespace dexbot_interfaces_low
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct MoveRtCartesianSegment_Response_
{
  using Type = MoveRtCartesianSegment_Response_<ContainerAllocator>;

  explicit MoveRtCartesianSegment_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->message = "";
      this->executed_steps = 0l;
      this->elapsed_s = 0.0;
    }
  }

  explicit MoveRtCartesianSegment_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : message(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->message = "";
      this->executed_steps = 0l;
      this->elapsed_s = 0.0;
    }
  }

  // field types and members
  using _success_type =
    bool;
  _success_type success;
  using _message_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _message_type message;
  using _executed_steps_type =
    int32_t;
  _executed_steps_type executed_steps;
  using _elapsed_s_type =
    double;
  _elapsed_s_type elapsed_s;

  // setters for named parameter idiom
  Type & set__success(
    const bool & _arg)
  {
    this->success = _arg;
    return *this;
  }
  Type & set__message(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->message = _arg;
    return *this;
  }
  Type & set__executed_steps(
    const int32_t & _arg)
  {
    this->executed_steps = _arg;
    return *this;
  }
  Type & set__elapsed_s(
    const double & _arg)
  {
    this->elapsed_s = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_low::srv::MoveRtCartesianSegment_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_low::srv::MoveRtCartesianSegment_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::MoveRtCartesianSegment_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::MoveRtCartesianSegment_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::MoveRtCartesianSegment_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::MoveRtCartesianSegment_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::MoveRtCartesianSegment_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::MoveRtCartesianSegment_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::MoveRtCartesianSegment_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::MoveRtCartesianSegment_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response
    std::shared_ptr<dexbot_interfaces_low::srv::MoveRtCartesianSegment_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_low__srv__MoveRtCartesianSegment_Response
    std::shared_ptr<dexbot_interfaces_low::srv::MoveRtCartesianSegment_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveRtCartesianSegment_Response_ & other) const
  {
    if (this->success != other.success) {
      return false;
    }
    if (this->message != other.message) {
      return false;
    }
    if (this->executed_steps != other.executed_steps) {
      return false;
    }
    if (this->elapsed_s != other.elapsed_s) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveRtCartesianSegment_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveRtCartesianSegment_Response_

// alias to use template instance with default allocator
using MoveRtCartesianSegment_Response =
  dexbot_interfaces_low::srv::MoveRtCartesianSegment_Response_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace dexbot_interfaces_low

namespace dexbot_interfaces_low
{

namespace srv
{

struct MoveRtCartesianSegment
{
  using Request = dexbot_interfaces_low::srv::MoveRtCartesianSegment_Request;
  using Response = dexbot_interfaces_low::srv::MoveRtCartesianSegment_Response;
};

}  // namespace srv

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__MOVE_RT_CARTESIAN_SEGMENT__STRUCT_HPP_
