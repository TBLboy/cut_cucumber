// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_low:srv/StartRtCartesianStream.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_CARTESIAN_STREAM__STRUCT_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_CARTESIAN_STREAM__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_low__srv__StartRtCartesianStream_Request __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_low__srv__StartRtCartesianStream_Request __declspec(deprecated)
#endif

namespace dexbot_interfaces_low
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct StartRtCartesianStream_Request_
{
  using Type = StartRtCartesianStream_Request_<ContainerAllocator>;

  explicit StartRtCartesianStream_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->use_impedance = false;
      this->position_only = false;
      this->timeout_ms = 0ul;
      std::fill<typename std::array<double, 6>::iterator, double>(this->stiffness.begin(), this->stiffness.end(), 0.0);
      std::fill<typename std::array<double, 6>::iterator, double>(this->desired_force.begin(), this->desired_force.end(), 0.0);
    }
  }

  explicit StartRtCartesianStream_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : stiffness(_alloc),
    desired_force(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->use_impedance = false;
      this->position_only = false;
      this->timeout_ms = 0ul;
      std::fill<typename std::array<double, 6>::iterator, double>(this->stiffness.begin(), this->stiffness.end(), 0.0);
      std::fill<typename std::array<double, 6>::iterator, double>(this->desired_force.begin(), this->desired_force.end(), 0.0);
    }
  }

  // field types and members
  using _use_impedance_type =
    bool;
  _use_impedance_type use_impedance;
  using _position_only_type =
    bool;
  _position_only_type position_only;
  using _timeout_ms_type =
    uint32_t;
  _timeout_ms_type timeout_ms;
  using _stiffness_type =
    std::array<double, 6>;
  _stiffness_type stiffness;
  using _desired_force_type =
    std::array<double, 6>;
  _desired_force_type desired_force;

  // setters for named parameter idiom
  Type & set__use_impedance(
    const bool & _arg)
  {
    this->use_impedance = _arg;
    return *this;
  }
  Type & set__position_only(
    const bool & _arg)
  {
    this->position_only = _arg;
    return *this;
  }
  Type & set__timeout_ms(
    const uint32_t & _arg)
  {
    this->timeout_ms = _arg;
    return *this;
  }
  Type & set__stiffness(
    const std::array<double, 6> & _arg)
  {
    this->stiffness = _arg;
    return *this;
  }
  Type & set__desired_force(
    const std::array<double, 6> & _arg)
  {
    this->desired_force = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_low::srv::StartRtCartesianStream_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_low::srv::StartRtCartesianStream_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::StartRtCartesianStream_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::StartRtCartesianStream_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::StartRtCartesianStream_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::StartRtCartesianStream_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::StartRtCartesianStream_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::StartRtCartesianStream_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::StartRtCartesianStream_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::StartRtCartesianStream_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_low__srv__StartRtCartesianStream_Request
    std::shared_ptr<dexbot_interfaces_low::srv::StartRtCartesianStream_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_low__srv__StartRtCartesianStream_Request
    std::shared_ptr<dexbot_interfaces_low::srv::StartRtCartesianStream_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const StartRtCartesianStream_Request_ & other) const
  {
    if (this->use_impedance != other.use_impedance) {
      return false;
    }
    if (this->position_only != other.position_only) {
      return false;
    }
    if (this->timeout_ms != other.timeout_ms) {
      return false;
    }
    if (this->stiffness != other.stiffness) {
      return false;
    }
    if (this->desired_force != other.desired_force) {
      return false;
    }
    return true;
  }
  bool operator!=(const StartRtCartesianStream_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct StartRtCartesianStream_Request_

// alias to use template instance with default allocator
using StartRtCartesianStream_Request =
  dexbot_interfaces_low::srv::StartRtCartesianStream_Request_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace dexbot_interfaces_low


#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_low__srv__StartRtCartesianStream_Response __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_low__srv__StartRtCartesianStream_Response __declspec(deprecated)
#endif

namespace dexbot_interfaces_low
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct StartRtCartesianStream_Response_
{
  using Type = StartRtCartesianStream_Response_<ContainerAllocator>;

  explicit StartRtCartesianStream_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->message = "";
    }
  }

  explicit StartRtCartesianStream_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : message(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->message = "";
    }
  }

  // field types and members
  using _success_type =
    bool;
  _success_type success;
  using _message_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _message_type message;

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

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_low::srv::StartRtCartesianStream_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_low::srv::StartRtCartesianStream_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::StartRtCartesianStream_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::StartRtCartesianStream_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::StartRtCartesianStream_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::StartRtCartesianStream_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::StartRtCartesianStream_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::StartRtCartesianStream_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::StartRtCartesianStream_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::StartRtCartesianStream_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_low__srv__StartRtCartesianStream_Response
    std::shared_ptr<dexbot_interfaces_low::srv::StartRtCartesianStream_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_low__srv__StartRtCartesianStream_Response
    std::shared_ptr<dexbot_interfaces_low::srv::StartRtCartesianStream_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const StartRtCartesianStream_Response_ & other) const
  {
    if (this->success != other.success) {
      return false;
    }
    if (this->message != other.message) {
      return false;
    }
    return true;
  }
  bool operator!=(const StartRtCartesianStream_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct StartRtCartesianStream_Response_

// alias to use template instance with default allocator
using StartRtCartesianStream_Response =
  dexbot_interfaces_low::srv::StartRtCartesianStream_Response_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace dexbot_interfaces_low

namespace dexbot_interfaces_low
{

namespace srv
{

struct StartRtCartesianStream
{
  using Request = dexbot_interfaces_low::srv::StartRtCartesianStream_Request;
  using Response = dexbot_interfaces_low::srv::StartRtCartesianStream_Response;
};

}  // namespace srv

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_RT_CARTESIAN_STREAM__STRUCT_HPP_
