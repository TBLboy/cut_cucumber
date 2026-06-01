// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_mid:msg/GraspCandidate.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_CANDIDATE__STRUCT_HPP_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_CANDIDATE__STRUCT_HPP_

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
// Member 'grasp_pose'
#include "geometry_msgs/msg/detail/pose__struct.hpp"
// Member 'approach_vector'
// Member 'retreat_vector'
#include "geometry_msgs/msg/detail/vector3__struct.hpp"
// Member 'contact_points'
#include "geometry_msgs/msg/detail/point__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_mid__msg__GraspCandidate __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_mid__msg__GraspCandidate __declspec(deprecated)
#endif

namespace dexbot_interfaces_mid
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct GraspCandidate_
{
  using Type = GraspCandidate_<ContainerAllocator>;

  explicit GraspCandidate_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init),
    grasp_pose(_init),
    approach_vector(_init),
    retreat_vector(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->force_threshold = 0.0f;
      this->gripper_width = 0.0f;
      this->stiffness = 0.0f;
      this->damping = 0.0f;
      this->template_id = "";
      this->quality_score = 0.0f;
    }
  }

  explicit GraspCandidate_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    grasp_pose(_alloc, _init),
    approach_vector(_alloc, _init),
    retreat_vector(_alloc, _init),
    template_id(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->force_threshold = 0.0f;
      this->gripper_width = 0.0f;
      this->stiffness = 0.0f;
      this->damping = 0.0f;
      this->template_id = "";
      this->quality_score = 0.0f;
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _grasp_pose_type =
    geometry_msgs::msg::Pose_<ContainerAllocator>;
  _grasp_pose_type grasp_pose;
  using _approach_vector_type =
    geometry_msgs::msg::Vector3_<ContainerAllocator>;
  _approach_vector_type approach_vector;
  using _retreat_vector_type =
    geometry_msgs::msg::Vector3_<ContainerAllocator>;
  _retreat_vector_type retreat_vector;
  using _force_threshold_type =
    float;
  _force_threshold_type force_threshold;
  using _gripper_width_type =
    float;
  _gripper_width_type gripper_width;
  using _stiffness_type =
    float;
  _stiffness_type stiffness;
  using _damping_type =
    float;
  _damping_type damping;
  using _contact_points_type =
    std::vector<geometry_msgs::msg::Point_<ContainerAllocator>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<geometry_msgs::msg::Point_<ContainerAllocator>>>;
  _contact_points_type contact_points;
  using _template_id_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _template_id_type template_id;
  using _quality_score_type =
    float;
  _quality_score_type quality_score;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__grasp_pose(
    const geometry_msgs::msg::Pose_<ContainerAllocator> & _arg)
  {
    this->grasp_pose = _arg;
    return *this;
  }
  Type & set__approach_vector(
    const geometry_msgs::msg::Vector3_<ContainerAllocator> & _arg)
  {
    this->approach_vector = _arg;
    return *this;
  }
  Type & set__retreat_vector(
    const geometry_msgs::msg::Vector3_<ContainerAllocator> & _arg)
  {
    this->retreat_vector = _arg;
    return *this;
  }
  Type & set__force_threshold(
    const float & _arg)
  {
    this->force_threshold = _arg;
    return *this;
  }
  Type & set__gripper_width(
    const float & _arg)
  {
    this->gripper_width = _arg;
    return *this;
  }
  Type & set__stiffness(
    const float & _arg)
  {
    this->stiffness = _arg;
    return *this;
  }
  Type & set__damping(
    const float & _arg)
  {
    this->damping = _arg;
    return *this;
  }
  Type & set__contact_points(
    const std::vector<geometry_msgs::msg::Point_<ContainerAllocator>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<geometry_msgs::msg::Point_<ContainerAllocator>>> & _arg)
  {
    this->contact_points = _arg;
    return *this;
  }
  Type & set__template_id(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->template_id = _arg;
    return *this;
  }
  Type & set__quality_score(
    const float & _arg)
  {
    this->quality_score = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_mid::msg::GraspCandidate_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_mid::msg::GraspCandidate_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::msg::GraspCandidate_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::msg::GraspCandidate_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::msg::GraspCandidate_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::msg::GraspCandidate_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::msg::GraspCandidate_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::msg::GraspCandidate_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::msg::GraspCandidate_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::msg::GraspCandidate_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_mid__msg__GraspCandidate
    std::shared_ptr<dexbot_interfaces_mid::msg::GraspCandidate_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_mid__msg__GraspCandidate
    std::shared_ptr<dexbot_interfaces_mid::msg::GraspCandidate_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const GraspCandidate_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->grasp_pose != other.grasp_pose) {
      return false;
    }
    if (this->approach_vector != other.approach_vector) {
      return false;
    }
    if (this->retreat_vector != other.retreat_vector) {
      return false;
    }
    if (this->force_threshold != other.force_threshold) {
      return false;
    }
    if (this->gripper_width != other.gripper_width) {
      return false;
    }
    if (this->stiffness != other.stiffness) {
      return false;
    }
    if (this->damping != other.damping) {
      return false;
    }
    if (this->contact_points != other.contact_points) {
      return false;
    }
    if (this->template_id != other.template_id) {
      return false;
    }
    if (this->quality_score != other.quality_score) {
      return false;
    }
    return true;
  }
  bool operator!=(const GraspCandidate_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct GraspCandidate_

// alias to use template instance with default allocator
using GraspCandidate =
  dexbot_interfaces_mid::msg::GraspCandidate_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace dexbot_interfaces_mid

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_CANDIDATE__STRUCT_HPP_
