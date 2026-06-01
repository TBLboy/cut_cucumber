// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_low:srv/GetRobotState.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__GET_ROBOT_STATE__STRUCT_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__GET_ROBOT_STATE__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_low__srv__GetRobotState_Request __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_low__srv__GetRobotState_Request __declspec(deprecated)
#endif

namespace dexbot_interfaces_low
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct GetRobotState_Request_
{
  using Type = GetRobotState_Request_<ContainerAllocator>;

  explicit GetRobotState_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->structure_needs_at_least_one_member = 0;
    }
  }

  explicit GetRobotState_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_alloc;
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->structure_needs_at_least_one_member = 0;
    }
  }

  // field types and members
  using _structure_needs_at_least_one_member_type =
    uint8_t;
  _structure_needs_at_least_one_member_type structure_needs_at_least_one_member;


  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_low::srv::GetRobotState_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_low::srv::GetRobotState_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::GetRobotState_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::GetRobotState_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::GetRobotState_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::GetRobotState_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::GetRobotState_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::GetRobotState_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::GetRobotState_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::GetRobotState_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_low__srv__GetRobotState_Request
    std::shared_ptr<dexbot_interfaces_low::srv::GetRobotState_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_low__srv__GetRobotState_Request
    std::shared_ptr<dexbot_interfaces_low::srv::GetRobotState_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const GetRobotState_Request_ & other) const
  {
    if (this->structure_needs_at_least_one_member != other.structure_needs_at_least_one_member) {
      return false;
    }
    return true;
  }
  bool operator!=(const GetRobotState_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct GetRobotState_Request_

// alias to use template instance with default allocator
using GetRobotState_Request =
  dexbot_interfaces_low::srv::GetRobotState_Request_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace dexbot_interfaces_low


// Include directives for member types
// Member 'cartesian_pose'
#include "geometry_msgs/msg/detail/pose__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_low__srv__GetRobotState_Response __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_low__srv__GetRobotState_Response __declspec(deprecated)
#endif

namespace dexbot_interfaces_low
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct GetRobotState_Response_
{
  using Type = GetRobotState_Response_<ContainerAllocator>;

  explicit GetRobotState_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : cartesian_pose(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->message = "";
    }
  }

  explicit GetRobotState_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : message(_alloc),
    cartesian_pose(_alloc, _init)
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
  using _joint_positions_type =
    std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>>;
  _joint_positions_type joint_positions;
  using _cartesian_pose_type =
    geometry_msgs::msg::Pose_<ContainerAllocator>;
  _cartesian_pose_type cartesian_pose;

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
  Type & set__joint_positions(
    const std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>> & _arg)
  {
    this->joint_positions = _arg;
    return *this;
  }
  Type & set__cartesian_pose(
    const geometry_msgs::msg::Pose_<ContainerAllocator> & _arg)
  {
    this->cartesian_pose = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_low::srv::GetRobotState_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_low::srv::GetRobotState_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::GetRobotState_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::GetRobotState_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::GetRobotState_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::GetRobotState_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::GetRobotState_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::GetRobotState_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::GetRobotState_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::GetRobotState_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_low__srv__GetRobotState_Response
    std::shared_ptr<dexbot_interfaces_low::srv::GetRobotState_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_low__srv__GetRobotState_Response
    std::shared_ptr<dexbot_interfaces_low::srv::GetRobotState_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const GetRobotState_Response_ & other) const
  {
    if (this->success != other.success) {
      return false;
    }
    if (this->message != other.message) {
      return false;
    }
    if (this->joint_positions != other.joint_positions) {
      return false;
    }
    if (this->cartesian_pose != other.cartesian_pose) {
      return false;
    }
    return true;
  }
  bool operator!=(const GetRobotState_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct GetRobotState_Response_

// alias to use template instance with default allocator
using GetRobotState_Response =
  dexbot_interfaces_low::srv::GetRobotState_Response_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace dexbot_interfaces_low

namespace dexbot_interfaces_low
{

namespace srv
{

struct GetRobotState
{
  using Request = dexbot_interfaces_low::srv::GetRobotState_Request;
  using Response = dexbot_interfaces_low::srv::GetRobotState_Response;
};

}  // namespace srv

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__GET_ROBOT_STATE__STRUCT_HPP_
