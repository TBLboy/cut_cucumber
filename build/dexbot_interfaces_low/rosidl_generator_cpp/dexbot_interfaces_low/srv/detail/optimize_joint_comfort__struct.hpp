// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_low:srv/OptimizeJointComfort.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__OPTIMIZE_JOINT_COMFORT__STRUCT_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__OPTIMIZE_JOINT_COMFORT__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_low__srv__OptimizeJointComfort_Request __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_low__srv__OptimizeJointComfort_Request __declspec(deprecated)
#endif

namespace dexbot_interfaces_low
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct OptimizeJointComfort_Request_
{
  using Type = OptimizeJointComfort_Request_<ContainerAllocator>;

  explicit OptimizeJointComfort_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->max_iterations = 0l;
      this->learning_rate = 0.0f;
      this->weight_limit = 0.0f;
      this->weight_mid = 0.0f;
      this->weight_smooth = 0.0f;
      this->pose_tolerance_m = 0.0f;
      this->pose_tolerance_rad = 0.0f;
      this->speed = 0.0f;
      this->zone_mm = 0.0f;
      this->move = false;
    }
  }

  explicit OptimizeJointComfort_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_alloc;
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->max_iterations = 0l;
      this->learning_rate = 0.0f;
      this->weight_limit = 0.0f;
      this->weight_mid = 0.0f;
      this->weight_smooth = 0.0f;
      this->pose_tolerance_m = 0.0f;
      this->pose_tolerance_rad = 0.0f;
      this->speed = 0.0f;
      this->zone_mm = 0.0f;
      this->move = false;
    }
  }

  // field types and members
  using _margins_deg_type =
    std::vector<float, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<float>>;
  _margins_deg_type margins_deg;
  using _max_iterations_type =
    int32_t;
  _max_iterations_type max_iterations;
  using _learning_rate_type =
    float;
  _learning_rate_type learning_rate;
  using _weight_limit_type =
    float;
  _weight_limit_type weight_limit;
  using _weight_mid_type =
    float;
  _weight_mid_type weight_mid;
  using _weight_smooth_type =
    float;
  _weight_smooth_type weight_smooth;
  using _pose_tolerance_m_type =
    float;
  _pose_tolerance_m_type pose_tolerance_m;
  using _pose_tolerance_rad_type =
    float;
  _pose_tolerance_rad_type pose_tolerance_rad;
  using _speed_type =
    float;
  _speed_type speed;
  using _zone_mm_type =
    float;
  _zone_mm_type zone_mm;
  using _move_type =
    bool;
  _move_type move;

  // setters for named parameter idiom
  Type & set__margins_deg(
    const std::vector<float, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<float>> & _arg)
  {
    this->margins_deg = _arg;
    return *this;
  }
  Type & set__max_iterations(
    const int32_t & _arg)
  {
    this->max_iterations = _arg;
    return *this;
  }
  Type & set__learning_rate(
    const float & _arg)
  {
    this->learning_rate = _arg;
    return *this;
  }
  Type & set__weight_limit(
    const float & _arg)
  {
    this->weight_limit = _arg;
    return *this;
  }
  Type & set__weight_mid(
    const float & _arg)
  {
    this->weight_mid = _arg;
    return *this;
  }
  Type & set__weight_smooth(
    const float & _arg)
  {
    this->weight_smooth = _arg;
    return *this;
  }
  Type & set__pose_tolerance_m(
    const float & _arg)
  {
    this->pose_tolerance_m = _arg;
    return *this;
  }
  Type & set__pose_tolerance_rad(
    const float & _arg)
  {
    this->pose_tolerance_rad = _arg;
    return *this;
  }
  Type & set__speed(
    const float & _arg)
  {
    this->speed = _arg;
    return *this;
  }
  Type & set__zone_mm(
    const float & _arg)
  {
    this->zone_mm = _arg;
    return *this;
  }
  Type & set__move(
    const bool & _arg)
  {
    this->move = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_low::srv::OptimizeJointComfort_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_low::srv::OptimizeJointComfort_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::OptimizeJointComfort_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::OptimizeJointComfort_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::OptimizeJointComfort_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::OptimizeJointComfort_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::OptimizeJointComfort_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::OptimizeJointComfort_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::OptimizeJointComfort_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::OptimizeJointComfort_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_low__srv__OptimizeJointComfort_Request
    std::shared_ptr<dexbot_interfaces_low::srv::OptimizeJointComfort_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_low__srv__OptimizeJointComfort_Request
    std::shared_ptr<dexbot_interfaces_low::srv::OptimizeJointComfort_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const OptimizeJointComfort_Request_ & other) const
  {
    if (this->margins_deg != other.margins_deg) {
      return false;
    }
    if (this->max_iterations != other.max_iterations) {
      return false;
    }
    if (this->learning_rate != other.learning_rate) {
      return false;
    }
    if (this->weight_limit != other.weight_limit) {
      return false;
    }
    if (this->weight_mid != other.weight_mid) {
      return false;
    }
    if (this->weight_smooth != other.weight_smooth) {
      return false;
    }
    if (this->pose_tolerance_m != other.pose_tolerance_m) {
      return false;
    }
    if (this->pose_tolerance_rad != other.pose_tolerance_rad) {
      return false;
    }
    if (this->speed != other.speed) {
      return false;
    }
    if (this->zone_mm != other.zone_mm) {
      return false;
    }
    if (this->move != other.move) {
      return false;
    }
    return true;
  }
  bool operator!=(const OptimizeJointComfort_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct OptimizeJointComfort_Request_

// alias to use template instance with default allocator
using OptimizeJointComfort_Request =
  dexbot_interfaces_low::srv::OptimizeJointComfort_Request_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace dexbot_interfaces_low


#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_low__srv__OptimizeJointComfort_Response __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_low__srv__OptimizeJointComfort_Response __declspec(deprecated)
#endif

namespace dexbot_interfaces_low
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct OptimizeJointComfort_Response_
{
  using Type = OptimizeJointComfort_Response_<ContainerAllocator>;

  explicit OptimizeJointComfort_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->message = "";
      this->min_distance_before_deg = 0.0f;
      this->min_distance_after_deg = 0.0f;
      this->all_satisfied = false;
      this->iterations = 0l;
    }
  }

  explicit OptimizeJointComfort_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : message(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->message = "";
      this->min_distance_before_deg = 0.0f;
      this->min_distance_after_deg = 0.0f;
      this->all_satisfied = false;
      this->iterations = 0l;
    }
  }

  // field types and members
  using _success_type =
    bool;
  _success_type success;
  using _message_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _message_type message;
  using _min_distance_before_deg_type =
    float;
  _min_distance_before_deg_type min_distance_before_deg;
  using _min_distance_after_deg_type =
    float;
  _min_distance_after_deg_type min_distance_after_deg;
  using _all_satisfied_type =
    bool;
  _all_satisfied_type all_satisfied;
  using _iterations_type =
    int32_t;
  _iterations_type iterations;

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
  Type & set__min_distance_before_deg(
    const float & _arg)
  {
    this->min_distance_before_deg = _arg;
    return *this;
  }
  Type & set__min_distance_after_deg(
    const float & _arg)
  {
    this->min_distance_after_deg = _arg;
    return *this;
  }
  Type & set__all_satisfied(
    const bool & _arg)
  {
    this->all_satisfied = _arg;
    return *this;
  }
  Type & set__iterations(
    const int32_t & _arg)
  {
    this->iterations = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_low::srv::OptimizeJointComfort_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_low::srv::OptimizeJointComfort_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::OptimizeJointComfort_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::OptimizeJointComfort_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::OptimizeJointComfort_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::OptimizeJointComfort_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::OptimizeJointComfort_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::OptimizeJointComfort_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::OptimizeJointComfort_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::OptimizeJointComfort_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_low__srv__OptimizeJointComfort_Response
    std::shared_ptr<dexbot_interfaces_low::srv::OptimizeJointComfort_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_low__srv__OptimizeJointComfort_Response
    std::shared_ptr<dexbot_interfaces_low::srv::OptimizeJointComfort_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const OptimizeJointComfort_Response_ & other) const
  {
    if (this->success != other.success) {
      return false;
    }
    if (this->message != other.message) {
      return false;
    }
    if (this->min_distance_before_deg != other.min_distance_before_deg) {
      return false;
    }
    if (this->min_distance_after_deg != other.min_distance_after_deg) {
      return false;
    }
    if (this->all_satisfied != other.all_satisfied) {
      return false;
    }
    if (this->iterations != other.iterations) {
      return false;
    }
    return true;
  }
  bool operator!=(const OptimizeJointComfort_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct OptimizeJointComfort_Response_

// alias to use template instance with default allocator
using OptimizeJointComfort_Response =
  dexbot_interfaces_low::srv::OptimizeJointComfort_Response_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace dexbot_interfaces_low

namespace dexbot_interfaces_low
{

namespace srv
{

struct OptimizeJointComfort
{
  using Request = dexbot_interfaces_low::srv::OptimizeJointComfort_Request;
  using Response = dexbot_interfaces_low::srv::OptimizeJointComfort_Response;
};

}  // namespace srv

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__OPTIMIZE_JOINT_COMFORT__STRUCT_HPP_
