// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from cuttofo_lbot_interfaces:action/MoveToPreparePose.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__MOVE_TO_PREPARE_POSE__STRUCT_HPP_
#define CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__MOVE_TO_PREPARE_POSE__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


// Include directives for member types
// Member 'manual_target_pose'
#include "geometry_msgs/msg/detail/pose__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal __attribute__((deprecated))
#else
# define DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal __declspec(deprecated)
#endif

namespace cuttofo_lbot_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct MoveToPreparePose_Goal_
{
  using Type = MoveToPreparePose_Goal_<ContainerAllocator>;

  explicit MoveToPreparePose_Goal_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : manual_target_pose(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->plane_angle_deg = 0.0;
      this->use_vision = false;
      this->offset_a = 0.0;
      this->vertical_offset = 0.0;
      this->edge_align = false;
      this->timeout_s = 0.0;
      this->candidate_count = 0l;
      this->preview_steps = 0l;
      this->cut_depth = 0.0;
      this->safety_margin_deg = 0.0;
      this->joint_speed = 0.0;
      this->arrival_tolerance_deg = 0.0;
      this->arrival_timeout_s = 0.0;
      this->staged_motion_enable = false;
      this->staged_via_progress = 0.0;
      this->staged_orientation_slerp = 0.0;
      this->staged_zone_mm = 0l;
    }
  }

  explicit MoveToPreparePose_Goal_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : manual_target_pose(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->plane_angle_deg = 0.0;
      this->use_vision = false;
      this->offset_a = 0.0;
      this->vertical_offset = 0.0;
      this->edge_align = false;
      this->timeout_s = 0.0;
      this->candidate_count = 0l;
      this->preview_steps = 0l;
      this->cut_depth = 0.0;
      this->safety_margin_deg = 0.0;
      this->joint_speed = 0.0;
      this->arrival_tolerance_deg = 0.0;
      this->arrival_timeout_s = 0.0;
      this->staged_motion_enable = false;
      this->staged_via_progress = 0.0;
      this->staged_orientation_slerp = 0.0;
      this->staged_zone_mm = 0l;
    }
  }

  // field types and members
  using _plane_angle_deg_type =
    double;
  _plane_angle_deg_type plane_angle_deg;
  using _use_vision_type =
    bool;
  _use_vision_type use_vision;
  using _manual_target_pose_type =
    geometry_msgs::msg::Pose_<ContainerAllocator>;
  _manual_target_pose_type manual_target_pose;
  using _offset_a_type =
    double;
  _offset_a_type offset_a;
  using _vertical_offset_type =
    double;
  _vertical_offset_type vertical_offset;
  using _edge_align_type =
    bool;
  _edge_align_type edge_align;
  using _timeout_s_type =
    double;
  _timeout_s_type timeout_s;
  using _candidate_count_type =
    int32_t;
  _candidate_count_type candidate_count;
  using _preview_steps_type =
    int32_t;
  _preview_steps_type preview_steps;
  using _cut_depth_type =
    double;
  _cut_depth_type cut_depth;
  using _safety_margin_deg_type =
    double;
  _safety_margin_deg_type safety_margin_deg;
  using _joint_speed_type =
    double;
  _joint_speed_type joint_speed;
  using _arrival_tolerance_deg_type =
    double;
  _arrival_tolerance_deg_type arrival_tolerance_deg;
  using _arrival_timeout_s_type =
    double;
  _arrival_timeout_s_type arrival_timeout_s;
  using _staged_motion_enable_type =
    bool;
  _staged_motion_enable_type staged_motion_enable;
  using _staged_via_progress_type =
    double;
  _staged_via_progress_type staged_via_progress;
  using _staged_orientation_slerp_type =
    double;
  _staged_orientation_slerp_type staged_orientation_slerp;
  using _staged_zone_mm_type =
    int32_t;
  _staged_zone_mm_type staged_zone_mm;

  // setters for named parameter idiom
  Type & set__plane_angle_deg(
    const double & _arg)
  {
    this->plane_angle_deg = _arg;
    return *this;
  }
  Type & set__use_vision(
    const bool & _arg)
  {
    this->use_vision = _arg;
    return *this;
  }
  Type & set__manual_target_pose(
    const geometry_msgs::msg::Pose_<ContainerAllocator> & _arg)
  {
    this->manual_target_pose = _arg;
    return *this;
  }
  Type & set__offset_a(
    const double & _arg)
  {
    this->offset_a = _arg;
    return *this;
  }
  Type & set__vertical_offset(
    const double & _arg)
  {
    this->vertical_offset = _arg;
    return *this;
  }
  Type & set__edge_align(
    const bool & _arg)
  {
    this->edge_align = _arg;
    return *this;
  }
  Type & set__timeout_s(
    const double & _arg)
  {
    this->timeout_s = _arg;
    return *this;
  }
  Type & set__candidate_count(
    const int32_t & _arg)
  {
    this->candidate_count = _arg;
    return *this;
  }
  Type & set__preview_steps(
    const int32_t & _arg)
  {
    this->preview_steps = _arg;
    return *this;
  }
  Type & set__cut_depth(
    const double & _arg)
  {
    this->cut_depth = _arg;
    return *this;
  }
  Type & set__safety_margin_deg(
    const double & _arg)
  {
    this->safety_margin_deg = _arg;
    return *this;
  }
  Type & set__joint_speed(
    const double & _arg)
  {
    this->joint_speed = _arg;
    return *this;
  }
  Type & set__arrival_tolerance_deg(
    const double & _arg)
  {
    this->arrival_tolerance_deg = _arg;
    return *this;
  }
  Type & set__arrival_timeout_s(
    const double & _arg)
  {
    this->arrival_timeout_s = _arg;
    return *this;
  }
  Type & set__staged_motion_enable(
    const bool & _arg)
  {
    this->staged_motion_enable = _arg;
    return *this;
  }
  Type & set__staged_via_progress(
    const double & _arg)
  {
    this->staged_via_progress = _arg;
    return *this;
  }
  Type & set__staged_orientation_slerp(
    const double & _arg)
  {
    this->staged_orientation_slerp = _arg;
    return *this;
  }
  Type & set__staged_zone_mm(
    const int32_t & _arg)
  {
    this->staged_zone_mm = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal_<ContainerAllocator> *;
  using ConstRawPtr =
    const cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_Goal
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveToPreparePose_Goal_ & other) const
  {
    if (this->plane_angle_deg != other.plane_angle_deg) {
      return false;
    }
    if (this->use_vision != other.use_vision) {
      return false;
    }
    if (this->manual_target_pose != other.manual_target_pose) {
      return false;
    }
    if (this->offset_a != other.offset_a) {
      return false;
    }
    if (this->vertical_offset != other.vertical_offset) {
      return false;
    }
    if (this->edge_align != other.edge_align) {
      return false;
    }
    if (this->timeout_s != other.timeout_s) {
      return false;
    }
    if (this->candidate_count != other.candidate_count) {
      return false;
    }
    if (this->preview_steps != other.preview_steps) {
      return false;
    }
    if (this->cut_depth != other.cut_depth) {
      return false;
    }
    if (this->safety_margin_deg != other.safety_margin_deg) {
      return false;
    }
    if (this->joint_speed != other.joint_speed) {
      return false;
    }
    if (this->arrival_tolerance_deg != other.arrival_tolerance_deg) {
      return false;
    }
    if (this->arrival_timeout_s != other.arrival_timeout_s) {
      return false;
    }
    if (this->staged_motion_enable != other.staged_motion_enable) {
      return false;
    }
    if (this->staged_via_progress != other.staged_via_progress) {
      return false;
    }
    if (this->staged_orientation_slerp != other.staged_orientation_slerp) {
      return false;
    }
    if (this->staged_zone_mm != other.staged_zone_mm) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveToPreparePose_Goal_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveToPreparePose_Goal_

// alias to use template instance with default allocator
using MoveToPreparePose_Goal =
  cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace cuttofo_lbot_interfaces


// Include directives for member types
// Member 'reached_tcp_pose'
// already included above
// #include "geometry_msgs/msg/detail/pose__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_Result __attribute__((deprecated))
#else
# define DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_Result __declspec(deprecated)
#endif

namespace cuttofo_lbot_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct MoveToPreparePose_Result_
{
  using Type = MoveToPreparePose_Result_<ContainerAllocator>;

  explicit MoveToPreparePose_Result_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : reached_tcp_pose(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->position_error_mm = 0.0;
      this->message = "";
    }
  }

  explicit MoveToPreparePose_Result_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : reached_tcp_pose(_alloc, _init),
    message(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->position_error_mm = 0.0;
      this->message = "";
    }
  }

  // field types and members
  using _success_type =
    bool;
  _success_type success;
  using _reached_tcp_pose_type =
    geometry_msgs::msg::Pose_<ContainerAllocator>;
  _reached_tcp_pose_type reached_tcp_pose;
  using _reached_joints_type =
    std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>>;
  _reached_joints_type reached_joints;
  using _position_error_mm_type =
    double;
  _position_error_mm_type position_error_mm;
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
  Type & set__reached_tcp_pose(
    const geometry_msgs::msg::Pose_<ContainerAllocator> & _arg)
  {
    this->reached_tcp_pose = _arg;
    return *this;
  }
  Type & set__reached_joints(
    const std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>> & _arg)
  {
    this->reached_joints = _arg;
    return *this;
  }
  Type & set__position_error_mm(
    const double & _arg)
  {
    this->position_error_mm = _arg;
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
    cuttofo_lbot_interfaces::action::MoveToPreparePose_Result_<ContainerAllocator> *;
  using ConstRawPtr =
    const cuttofo_lbot_interfaces::action::MoveToPreparePose_Result_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Result_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Result_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      cuttofo_lbot_interfaces::action::MoveToPreparePose_Result_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Result_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      cuttofo_lbot_interfaces::action::MoveToPreparePose_Result_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Result_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Result_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Result_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_Result
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Result_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_Result
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Result_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveToPreparePose_Result_ & other) const
  {
    if (this->success != other.success) {
      return false;
    }
    if (this->reached_tcp_pose != other.reached_tcp_pose) {
      return false;
    }
    if (this->reached_joints != other.reached_joints) {
      return false;
    }
    if (this->position_error_mm != other.position_error_mm) {
      return false;
    }
    if (this->message != other.message) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveToPreparePose_Result_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveToPreparePose_Result_

// alias to use template instance with default allocator
using MoveToPreparePose_Result =
  cuttofo_lbot_interfaces::action::MoveToPreparePose_Result_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace cuttofo_lbot_interfaces


#ifndef _WIN32
# define DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback __attribute__((deprecated))
#else
# define DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback __declspec(deprecated)
#endif

namespace cuttofo_lbot_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct MoveToPreparePose_Feedback_
{
  using Type = MoveToPreparePose_Feedback_<ContainerAllocator>;

  explicit MoveToPreparePose_Feedback_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->current_phase = "";
      this->progress = 0.0f;
      this->position_error_mm = 0.0;
    }
  }

  explicit MoveToPreparePose_Feedback_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : current_phase(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->current_phase = "";
      this->progress = 0.0f;
      this->position_error_mm = 0.0;
    }
  }

  // field types and members
  using _current_phase_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _current_phase_type current_phase;
  using _progress_type =
    float;
  _progress_type progress;
  using _position_error_mm_type =
    double;
  _position_error_mm_type position_error_mm;
  using _current_joints_type =
    std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>>;
  _current_joints_type current_joints;

  // setters for named parameter idiom
  Type & set__current_phase(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->current_phase = _arg;
    return *this;
  }
  Type & set__progress(
    const float & _arg)
  {
    this->progress = _arg;
    return *this;
  }
  Type & set__position_error_mm(
    const double & _arg)
  {
    this->position_error_mm = _arg;
    return *this;
  }
  Type & set__current_joints(
    const std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>> & _arg)
  {
    this->current_joints = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback_<ContainerAllocator> *;
  using ConstRawPtr =
    const cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_Feedback
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveToPreparePose_Feedback_ & other) const
  {
    if (this->current_phase != other.current_phase) {
      return false;
    }
    if (this->progress != other.progress) {
      return false;
    }
    if (this->position_error_mm != other.position_error_mm) {
      return false;
    }
    if (this->current_joints != other.current_joints) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveToPreparePose_Feedback_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveToPreparePose_Feedback_

// alias to use template instance with default allocator
using MoveToPreparePose_Feedback =
  cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace cuttofo_lbot_interfaces


// Include directives for member types
// Member 'goal_id'
#include "unique_identifier_msgs/msg/detail/uuid__struct.hpp"
// Member 'goal'
#include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request __attribute__((deprecated))
#else
# define DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request __declspec(deprecated)
#endif

namespace cuttofo_lbot_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct MoveToPreparePose_SendGoal_Request_
{
  using Type = MoveToPreparePose_SendGoal_Request_<ContainerAllocator>;

  explicit MoveToPreparePose_SendGoal_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal_id(_init),
    goal(_init)
  {
    (void)_init;
  }

  explicit MoveToPreparePose_SendGoal_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal_id(_alloc, _init),
    goal(_alloc, _init)
  {
    (void)_init;
  }

  // field types and members
  using _goal_id_type =
    unique_identifier_msgs::msg::UUID_<ContainerAllocator>;
  _goal_id_type goal_id;
  using _goal_type =
    cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal_<ContainerAllocator>;
  _goal_type goal;

  // setters for named parameter idiom
  Type & set__goal_id(
    const unique_identifier_msgs::msg::UUID_<ContainerAllocator> & _arg)
  {
    this->goal_id = _arg;
    return *this;
  }
  Type & set__goal(
    const cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal_<ContainerAllocator> & _arg)
  {
    this->goal = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Request
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveToPreparePose_SendGoal_Request_ & other) const
  {
    if (this->goal_id != other.goal_id) {
      return false;
    }
    if (this->goal != other.goal) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveToPreparePose_SendGoal_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveToPreparePose_SendGoal_Request_

// alias to use template instance with default allocator
using MoveToPreparePose_SendGoal_Request =
  cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace cuttofo_lbot_interfaces


// Include directives for member types
// Member 'stamp'
#include "builtin_interfaces/msg/detail/time__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response __attribute__((deprecated))
#else
# define DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response __declspec(deprecated)
#endif

namespace cuttofo_lbot_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct MoveToPreparePose_SendGoal_Response_
{
  using Type = MoveToPreparePose_SendGoal_Response_<ContainerAllocator>;

  explicit MoveToPreparePose_SendGoal_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : stamp(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->accepted = false;
    }
  }

  explicit MoveToPreparePose_SendGoal_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : stamp(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->accepted = false;
    }
  }

  // field types and members
  using _accepted_type =
    bool;
  _accepted_type accepted;
  using _stamp_type =
    builtin_interfaces::msg::Time_<ContainerAllocator>;
  _stamp_type stamp;

  // setters for named parameter idiom
  Type & set__accepted(
    const bool & _arg)
  {
    this->accepted = _arg;
    return *this;
  }
  Type & set__stamp(
    const builtin_interfaces::msg::Time_<ContainerAllocator> & _arg)
  {
    this->stamp = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_SendGoal_Response
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveToPreparePose_SendGoal_Response_ & other) const
  {
    if (this->accepted != other.accepted) {
      return false;
    }
    if (this->stamp != other.stamp) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveToPreparePose_SendGoal_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveToPreparePose_SendGoal_Response_

// alias to use template instance with default allocator
using MoveToPreparePose_SendGoal_Response =
  cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace cuttofo_lbot_interfaces

namespace cuttofo_lbot_interfaces
{

namespace action
{

struct MoveToPreparePose_SendGoal
{
  using Request = cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Request;
  using Response = cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal_Response;
};

}  // namespace action

}  // namespace cuttofo_lbot_interfaces


// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request __attribute__((deprecated))
#else
# define DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request __declspec(deprecated)
#endif

namespace cuttofo_lbot_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct MoveToPreparePose_GetResult_Request_
{
  using Type = MoveToPreparePose_GetResult_Request_<ContainerAllocator>;

  explicit MoveToPreparePose_GetResult_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal_id(_init)
  {
    (void)_init;
  }

  explicit MoveToPreparePose_GetResult_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal_id(_alloc, _init)
  {
    (void)_init;
  }

  // field types and members
  using _goal_id_type =
    unique_identifier_msgs::msg::UUID_<ContainerAllocator>;
  _goal_id_type goal_id;

  // setters for named parameter idiom
  Type & set__goal_id(
    const unique_identifier_msgs::msg::UUID_<ContainerAllocator> & _arg)
  {
    this->goal_id = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Request
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveToPreparePose_GetResult_Request_ & other) const
  {
    if (this->goal_id != other.goal_id) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveToPreparePose_GetResult_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveToPreparePose_GetResult_Request_

// alias to use template instance with default allocator
using MoveToPreparePose_GetResult_Request =
  cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace cuttofo_lbot_interfaces


// Include directives for member types
// Member 'result'
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response __attribute__((deprecated))
#else
# define DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response __declspec(deprecated)
#endif

namespace cuttofo_lbot_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct MoveToPreparePose_GetResult_Response_
{
  using Type = MoveToPreparePose_GetResult_Response_<ContainerAllocator>;

  explicit MoveToPreparePose_GetResult_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : result(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->status = 0;
    }
  }

  explicit MoveToPreparePose_GetResult_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : result(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->status = 0;
    }
  }

  // field types and members
  using _status_type =
    int8_t;
  _status_type status;
  using _result_type =
    cuttofo_lbot_interfaces::action::MoveToPreparePose_Result_<ContainerAllocator>;
  _result_type result;

  // setters for named parameter idiom
  Type & set__status(
    const int8_t & _arg)
  {
    this->status = _arg;
    return *this;
  }
  Type & set__result(
    const cuttofo_lbot_interfaces::action::MoveToPreparePose_Result_<ContainerAllocator> & _arg)
  {
    this->result = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_GetResult_Response
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveToPreparePose_GetResult_Response_ & other) const
  {
    if (this->status != other.status) {
      return false;
    }
    if (this->result != other.result) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveToPreparePose_GetResult_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveToPreparePose_GetResult_Response_

// alias to use template instance with default allocator
using MoveToPreparePose_GetResult_Response =
  cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace cuttofo_lbot_interfaces

namespace cuttofo_lbot_interfaces
{

namespace action
{

struct MoveToPreparePose_GetResult
{
  using Request = cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Request;
  using Response = cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult_Response;
};

}  // namespace action

}  // namespace cuttofo_lbot_interfaces


// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.hpp"
// Member 'feedback'
// already included above
// #include "cuttofo_lbot_interfaces/action/detail/move_to_prepare_pose__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage __attribute__((deprecated))
#else
# define DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage __declspec(deprecated)
#endif

namespace cuttofo_lbot_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct MoveToPreparePose_FeedbackMessage_
{
  using Type = MoveToPreparePose_FeedbackMessage_<ContainerAllocator>;

  explicit MoveToPreparePose_FeedbackMessage_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal_id(_init),
    feedback(_init)
  {
    (void)_init;
  }

  explicit MoveToPreparePose_FeedbackMessage_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal_id(_alloc, _init),
    feedback(_alloc, _init)
  {
    (void)_init;
  }

  // field types and members
  using _goal_id_type =
    unique_identifier_msgs::msg::UUID_<ContainerAllocator>;
  _goal_id_type goal_id;
  using _feedback_type =
    cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback_<ContainerAllocator>;
  _feedback_type feedback;

  // setters for named parameter idiom
  Type & set__goal_id(
    const unique_identifier_msgs::msg::UUID_<ContainerAllocator> & _arg)
  {
    this->goal_id = _arg;
    return *this;
  }
  Type & set__feedback(
    const cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback_<ContainerAllocator> & _arg)
  {
    this->feedback = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage_<ContainerAllocator> *;
  using ConstRawPtr =
    const cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__cuttofo_lbot_interfaces__action__MoveToPreparePose_FeedbackMessage
    std::shared_ptr<cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MoveToPreparePose_FeedbackMessage_ & other) const
  {
    if (this->goal_id != other.goal_id) {
      return false;
    }
    if (this->feedback != other.feedback) {
      return false;
    }
    return true;
  }
  bool operator!=(const MoveToPreparePose_FeedbackMessage_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MoveToPreparePose_FeedbackMessage_

// alias to use template instance with default allocator
using MoveToPreparePose_FeedbackMessage =
  cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace cuttofo_lbot_interfaces

#include "action_msgs/srv/cancel_goal.hpp"
#include "action_msgs/msg/goal_info.hpp"
#include "action_msgs/msg/goal_status_array.hpp"

namespace cuttofo_lbot_interfaces
{

namespace action
{

struct MoveToPreparePose
{
  /// The goal message defined in the action definition.
  using Goal = cuttofo_lbot_interfaces::action::MoveToPreparePose_Goal;
  /// The result message defined in the action definition.
  using Result = cuttofo_lbot_interfaces::action::MoveToPreparePose_Result;
  /// The feedback message defined in the action definition.
  using Feedback = cuttofo_lbot_interfaces::action::MoveToPreparePose_Feedback;

  struct Impl
  {
    /// The send_goal service using a wrapped version of the goal message as a request.
    using SendGoalService = cuttofo_lbot_interfaces::action::MoveToPreparePose_SendGoal;
    /// The get_result service using a wrapped version of the result message as a response.
    using GetResultService = cuttofo_lbot_interfaces::action::MoveToPreparePose_GetResult;
    /// The feedback message with generic fields which wraps the feedback message.
    using FeedbackMessage = cuttofo_lbot_interfaces::action::MoveToPreparePose_FeedbackMessage;

    /// The generic service to cancel a goal.
    using CancelGoalService = action_msgs::srv::CancelGoal;
    /// The generic message for the status of a goal.
    using GoalStatusMessage = action_msgs::msg::GoalStatusArray;
  };
};

typedef struct MoveToPreparePose MoveToPreparePose;

}  // namespace action

}  // namespace cuttofo_lbot_interfaces

#endif  // CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__MOVE_TO_PREPARE_POSE__STRUCT_HPP_
