// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_low:srv/StartCartesianJog.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_CARTESIAN_JOG__STRUCT_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_CARTESIAN_JOG__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_low__srv__StartCartesianJog_Request __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_low__srv__StartCartesianJog_Request __declspec(deprecated)
#endif

namespace dexbot_interfaces_low
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct StartCartesianJog_Request_
{
  using Type = StartCartesianJog_Request_<ContainerAllocator>;

  explicit StartCartesianJog_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->axis = "";
      this->direction = 0l;
      this->step_mm = 0.0f;
      this->rate_hz = 0.0f;
      this->speed = 0.0f;
      this->use_orientation = false;
      this->z_floor = 0.0;
    }
  }

  explicit StartCartesianJog_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : axis(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->axis = "";
      this->direction = 0l;
      this->step_mm = 0.0f;
      this->rate_hz = 0.0f;
      this->speed = 0.0f;
      this->use_orientation = false;
      this->z_floor = 0.0;
    }
  }

  // field types and members
  using _axis_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _axis_type axis;
  using _direction_type =
    int32_t;
  _direction_type direction;
  using _step_mm_type =
    float;
  _step_mm_type step_mm;
  using _rate_hz_type =
    float;
  _rate_hz_type rate_hz;
  using _speed_type =
    float;
  _speed_type speed;
  using _use_orientation_type =
    bool;
  _use_orientation_type use_orientation;
  using _z_floor_type =
    double;
  _z_floor_type z_floor;

  // setters for named parameter idiom
  Type & set__axis(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->axis = _arg;
    return *this;
  }
  Type & set__direction(
    const int32_t & _arg)
  {
    this->direction = _arg;
    return *this;
  }
  Type & set__step_mm(
    const float & _arg)
  {
    this->step_mm = _arg;
    return *this;
  }
  Type & set__rate_hz(
    const float & _arg)
  {
    this->rate_hz = _arg;
    return *this;
  }
  Type & set__speed(
    const float & _arg)
  {
    this->speed = _arg;
    return *this;
  }
  Type & set__use_orientation(
    const bool & _arg)
  {
    this->use_orientation = _arg;
    return *this;
  }
  Type & set__z_floor(
    const double & _arg)
  {
    this->z_floor = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_low::srv::StartCartesianJog_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_low::srv::StartCartesianJog_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::StartCartesianJog_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::StartCartesianJog_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::StartCartesianJog_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::StartCartesianJog_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::StartCartesianJog_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::StartCartesianJog_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::StartCartesianJog_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::StartCartesianJog_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_low__srv__StartCartesianJog_Request
    std::shared_ptr<dexbot_interfaces_low::srv::StartCartesianJog_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_low__srv__StartCartesianJog_Request
    std::shared_ptr<dexbot_interfaces_low::srv::StartCartesianJog_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const StartCartesianJog_Request_ & other) const
  {
    if (this->axis != other.axis) {
      return false;
    }
    if (this->direction != other.direction) {
      return false;
    }
    if (this->step_mm != other.step_mm) {
      return false;
    }
    if (this->rate_hz != other.rate_hz) {
      return false;
    }
    if (this->speed != other.speed) {
      return false;
    }
    if (this->use_orientation != other.use_orientation) {
      return false;
    }
    if (this->z_floor != other.z_floor) {
      return false;
    }
    return true;
  }
  bool operator!=(const StartCartesianJog_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct StartCartesianJog_Request_

// alias to use template instance with default allocator
using StartCartesianJog_Request =
  dexbot_interfaces_low::srv::StartCartesianJog_Request_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace dexbot_interfaces_low


#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_low__srv__StartCartesianJog_Response __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_low__srv__StartCartesianJog_Response __declspec(deprecated)
#endif

namespace dexbot_interfaces_low
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct StartCartesianJog_Response_
{
  using Type = StartCartesianJog_Response_<ContainerAllocator>;

  explicit StartCartesianJog_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->message = "";
    }
  }

  explicit StartCartesianJog_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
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
    dexbot_interfaces_low::srv::StartCartesianJog_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_low::srv::StartCartesianJog_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::StartCartesianJog_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::StartCartesianJog_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::StartCartesianJog_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::StartCartesianJog_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::StartCartesianJog_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::StartCartesianJog_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::StartCartesianJog_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::StartCartesianJog_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_low__srv__StartCartesianJog_Response
    std::shared_ptr<dexbot_interfaces_low::srv::StartCartesianJog_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_low__srv__StartCartesianJog_Response
    std::shared_ptr<dexbot_interfaces_low::srv::StartCartesianJog_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const StartCartesianJog_Response_ & other) const
  {
    if (this->success != other.success) {
      return false;
    }
    if (this->message != other.message) {
      return false;
    }
    return true;
  }
  bool operator!=(const StartCartesianJog_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct StartCartesianJog_Response_

// alias to use template instance with default allocator
using StartCartesianJog_Response =
  dexbot_interfaces_low::srv::StartCartesianJog_Response_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace dexbot_interfaces_low

namespace dexbot_interfaces_low
{

namespace srv
{

struct StartCartesianJog
{
  using Request = dexbot_interfaces_low::srv::StartCartesianJog_Request;
  using Response = dexbot_interfaces_low::srv::StartCartesianJog_Response;
};

}  // namespace srv

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__START_CARTESIAN_JOG__STRUCT_HPP_
