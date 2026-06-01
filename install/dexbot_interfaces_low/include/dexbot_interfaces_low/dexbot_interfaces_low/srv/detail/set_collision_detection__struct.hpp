// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_low:srv/SetCollisionDetection.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__SET_COLLISION_DETECTION__STRUCT_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__SET_COLLISION_DETECTION__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_low__srv__SetCollisionDetection_Request __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_low__srv__SetCollisionDetection_Request __declspec(deprecated)
#endif

namespace dexbot_interfaces_low
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct SetCollisionDetection_Request_
{
  using Type = SetCollisionDetection_Request_<ContainerAllocator>;

  explicit SetCollisionDetection_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->enable = false;
      this->fallback = 0.0f;
      this->behaviour = "";
    }
  }

  explicit SetCollisionDetection_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : behaviour(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->enable = false;
      this->fallback = 0.0f;
      this->behaviour = "";
    }
  }

  // field types and members
  using _enable_type =
    bool;
  _enable_type enable;
  using _fallback_type =
    float;
  _fallback_type fallback;
  using _sensitivity_type =
    std::vector<float, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<float>>;
  _sensitivity_type sensitivity;
  using _behaviour_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _behaviour_type behaviour;

  // setters for named parameter idiom
  Type & set__enable(
    const bool & _arg)
  {
    this->enable = _arg;
    return *this;
  }
  Type & set__fallback(
    const float & _arg)
  {
    this->fallback = _arg;
    return *this;
  }
  Type & set__sensitivity(
    const std::vector<float, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<float>> & _arg)
  {
    this->sensitivity = _arg;
    return *this;
  }
  Type & set__behaviour(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->behaviour = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_low::srv::SetCollisionDetection_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_low::srv::SetCollisionDetection_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::SetCollisionDetection_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::SetCollisionDetection_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::SetCollisionDetection_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::SetCollisionDetection_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::SetCollisionDetection_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::SetCollisionDetection_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::SetCollisionDetection_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::SetCollisionDetection_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_low__srv__SetCollisionDetection_Request
    std::shared_ptr<dexbot_interfaces_low::srv::SetCollisionDetection_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_low__srv__SetCollisionDetection_Request
    std::shared_ptr<dexbot_interfaces_low::srv::SetCollisionDetection_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const SetCollisionDetection_Request_ & other) const
  {
    if (this->enable != other.enable) {
      return false;
    }
    if (this->fallback != other.fallback) {
      return false;
    }
    if (this->sensitivity != other.sensitivity) {
      return false;
    }
    if (this->behaviour != other.behaviour) {
      return false;
    }
    return true;
  }
  bool operator!=(const SetCollisionDetection_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct SetCollisionDetection_Request_

// alias to use template instance with default allocator
using SetCollisionDetection_Request =
  dexbot_interfaces_low::srv::SetCollisionDetection_Request_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace dexbot_interfaces_low


#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_low__srv__SetCollisionDetection_Response __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_low__srv__SetCollisionDetection_Response __declspec(deprecated)
#endif

namespace dexbot_interfaces_low
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct SetCollisionDetection_Response_
{
  using Type = SetCollisionDetection_Response_<ContainerAllocator>;

  explicit SetCollisionDetection_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->message = "";
    }
  }

  explicit SetCollisionDetection_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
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
    dexbot_interfaces_low::srv::SetCollisionDetection_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_low::srv::SetCollisionDetection_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::SetCollisionDetection_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::SetCollisionDetection_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::SetCollisionDetection_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::SetCollisionDetection_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::SetCollisionDetection_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::SetCollisionDetection_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::SetCollisionDetection_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::SetCollisionDetection_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_low__srv__SetCollisionDetection_Response
    std::shared_ptr<dexbot_interfaces_low::srv::SetCollisionDetection_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_low__srv__SetCollisionDetection_Response
    std::shared_ptr<dexbot_interfaces_low::srv::SetCollisionDetection_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const SetCollisionDetection_Response_ & other) const
  {
    if (this->success != other.success) {
      return false;
    }
    if (this->message != other.message) {
      return false;
    }
    return true;
  }
  bool operator!=(const SetCollisionDetection_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct SetCollisionDetection_Response_

// alias to use template instance with default allocator
using SetCollisionDetection_Response =
  dexbot_interfaces_low::srv::SetCollisionDetection_Response_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace dexbot_interfaces_low

namespace dexbot_interfaces_low
{

namespace srv
{

struct SetCollisionDetection
{
  using Request = dexbot_interfaces_low::srv::SetCollisionDetection_Request;
  using Response = dexbot_interfaces_low::srv::SetCollisionDetection_Response;
};

}  // namespace srv

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__SET_COLLISION_DETECTION__STRUCT_HPP_
