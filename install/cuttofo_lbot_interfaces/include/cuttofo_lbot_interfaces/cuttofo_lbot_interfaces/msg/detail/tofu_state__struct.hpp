// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from cuttofo_lbot_interfaces:msg/TofuState.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_LBOT_INTERFACES__MSG__DETAIL__TOFU_STATE__STRUCT_HPP_
#define CUTTOFO_LBOT_INTERFACES__MSG__DETAIL__TOFU_STATE__STRUCT_HPP_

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
// Member 'pose'
#include "geometry_msgs/msg/detail/pose__struct.hpp"
// Member 'top_corners'
// Member 'tcp_target'
#include "geometry_msgs/msg/detail/point__struct.hpp"
// Member 'edge_dir'
#include "geometry_msgs/msg/detail/vector3__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__cuttofo_lbot_interfaces__msg__TofuState __attribute__((deprecated))
#else
# define DEPRECATED__cuttofo_lbot_interfaces__msg__TofuState __declspec(deprecated)
#endif

namespace cuttofo_lbot_interfaces
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct TofuState_
{
  using Type = TofuState_<ContainerAllocator>;

  explicit TofuState_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init),
    pose(_init),
    edge_dir(_init),
    tcp_target(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      std::fill<typename std::array<float, 3>::iterator, float>(this->extents.begin(), this->extents.end(), 0.0f);
      this->confidence = 0.0f;
      this->top_y = 0.0f;
      this->health_state = 0;
      this->last_update_age = 0.0f;
      this->stable_frames = 0ul;
      this->source_status = "";
      this->lost_reason = "";
      this->is_valid = false;
      this->object_id = 0ul;
    }
  }

  explicit TofuState_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    pose(_alloc, _init),
    extents(_alloc),
    edge_dir(_alloc, _init),
    tcp_target(_alloc, _init),
    source_status(_alloc),
    lost_reason(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      std::fill<typename std::array<float, 3>::iterator, float>(this->extents.begin(), this->extents.end(), 0.0f);
      this->confidence = 0.0f;
      this->top_y = 0.0f;
      this->health_state = 0;
      this->last_update_age = 0.0f;
      this->stable_frames = 0ul;
      this->source_status = "";
      this->lost_reason = "";
      this->is_valid = false;
      this->object_id = 0ul;
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _pose_type =
    geometry_msgs::msg::Pose_<ContainerAllocator>;
  _pose_type pose;
  using _extents_type =
    std::array<float, 3>;
  _extents_type extents;
  using _confidence_type =
    float;
  _confidence_type confidence;
  using _top_corners_type =
    std::vector<geometry_msgs::msg::Point_<ContainerAllocator>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<geometry_msgs::msg::Point_<ContainerAllocator>>>;
  _top_corners_type top_corners;
  using _edge_dir_type =
    geometry_msgs::msg::Vector3_<ContainerAllocator>;
  _edge_dir_type edge_dir;
  using _tcp_target_type =
    geometry_msgs::msg::Point_<ContainerAllocator>;
  _tcp_target_type tcp_target;
  using _top_y_type =
    float;
  _top_y_type top_y;
  using _health_state_type =
    uint8_t;
  _health_state_type health_state;
  using _last_update_age_type =
    float;
  _last_update_age_type last_update_age;
  using _stable_frames_type =
    uint32_t;
  _stable_frames_type stable_frames;
  using _source_status_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _source_status_type source_status;
  using _lost_reason_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _lost_reason_type lost_reason;
  using _is_valid_type =
    bool;
  _is_valid_type is_valid;
  using _object_id_type =
    uint32_t;
  _object_id_type object_id;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__pose(
    const geometry_msgs::msg::Pose_<ContainerAllocator> & _arg)
  {
    this->pose = _arg;
    return *this;
  }
  Type & set__extents(
    const std::array<float, 3> & _arg)
  {
    this->extents = _arg;
    return *this;
  }
  Type & set__confidence(
    const float & _arg)
  {
    this->confidence = _arg;
    return *this;
  }
  Type & set__top_corners(
    const std::vector<geometry_msgs::msg::Point_<ContainerAllocator>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<geometry_msgs::msg::Point_<ContainerAllocator>>> & _arg)
  {
    this->top_corners = _arg;
    return *this;
  }
  Type & set__edge_dir(
    const geometry_msgs::msg::Vector3_<ContainerAllocator> & _arg)
  {
    this->edge_dir = _arg;
    return *this;
  }
  Type & set__tcp_target(
    const geometry_msgs::msg::Point_<ContainerAllocator> & _arg)
  {
    this->tcp_target = _arg;
    return *this;
  }
  Type & set__top_y(
    const float & _arg)
  {
    this->top_y = _arg;
    return *this;
  }
  Type & set__health_state(
    const uint8_t & _arg)
  {
    this->health_state = _arg;
    return *this;
  }
  Type & set__last_update_age(
    const float & _arg)
  {
    this->last_update_age = _arg;
    return *this;
  }
  Type & set__stable_frames(
    const uint32_t & _arg)
  {
    this->stable_frames = _arg;
    return *this;
  }
  Type & set__source_status(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->source_status = _arg;
    return *this;
  }
  Type & set__lost_reason(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->lost_reason = _arg;
    return *this;
  }
  Type & set__is_valid(
    const bool & _arg)
  {
    this->is_valid = _arg;
    return *this;
  }
  Type & set__object_id(
    const uint32_t & _arg)
  {
    this->object_id = _arg;
    return *this;
  }

  // constant declarations
  static constexpr uint8_t HEALTH_TRACKING =
    0u;
  static constexpr uint8_t HEALTH_STALE =
    1u;
  static constexpr uint8_t HEALTH_LOST =
    2u;

  // pointer types
  using RawPtr =
    cuttofo_lbot_interfaces::msg::TofuState_<ContainerAllocator> *;
  using ConstRawPtr =
    const cuttofo_lbot_interfaces::msg::TofuState_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<cuttofo_lbot_interfaces::msg::TofuState_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<cuttofo_lbot_interfaces::msg::TofuState_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      cuttofo_lbot_interfaces::msg::TofuState_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<cuttofo_lbot_interfaces::msg::TofuState_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      cuttofo_lbot_interfaces::msg::TofuState_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<cuttofo_lbot_interfaces::msg::TofuState_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<cuttofo_lbot_interfaces::msg::TofuState_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<cuttofo_lbot_interfaces::msg::TofuState_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__cuttofo_lbot_interfaces__msg__TofuState
    std::shared_ptr<cuttofo_lbot_interfaces::msg::TofuState_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__cuttofo_lbot_interfaces__msg__TofuState
    std::shared_ptr<cuttofo_lbot_interfaces::msg::TofuState_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const TofuState_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->pose != other.pose) {
      return false;
    }
    if (this->extents != other.extents) {
      return false;
    }
    if (this->confidence != other.confidence) {
      return false;
    }
    if (this->top_corners != other.top_corners) {
      return false;
    }
    if (this->edge_dir != other.edge_dir) {
      return false;
    }
    if (this->tcp_target != other.tcp_target) {
      return false;
    }
    if (this->top_y != other.top_y) {
      return false;
    }
    if (this->health_state != other.health_state) {
      return false;
    }
    if (this->last_update_age != other.last_update_age) {
      return false;
    }
    if (this->stable_frames != other.stable_frames) {
      return false;
    }
    if (this->source_status != other.source_status) {
      return false;
    }
    if (this->lost_reason != other.lost_reason) {
      return false;
    }
    if (this->is_valid != other.is_valid) {
      return false;
    }
    if (this->object_id != other.object_id) {
      return false;
    }
    return true;
  }
  bool operator!=(const TofuState_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct TofuState_

// alias to use template instance with default allocator
using TofuState =
  cuttofo_lbot_interfaces::msg::TofuState_<std::allocator<void>>;

// constant definitions
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t TofuState_<ContainerAllocator>::HEALTH_TRACKING;
#endif  // __cplusplus < 201703L
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t TofuState_<ContainerAllocator>::HEALTH_STALE;
#endif  // __cplusplus < 201703L
#if __cplusplus < 201703L
// static constexpr member variable definitions are only needed in C++14 and below, deprecated in C++17
template<typename ContainerAllocator>
constexpr uint8_t TofuState_<ContainerAllocator>::HEALTH_LOST;
#endif  // __cplusplus < 201703L

}  // namespace msg

}  // namespace cuttofo_lbot_interfaces

#endif  // CUTTOFO_LBOT_INTERFACES__MSG__DETAIL__TOFU_STATE__STRUCT_HPP_
