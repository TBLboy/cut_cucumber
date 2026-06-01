// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_mid:action/PickPlace.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__ACTION__DETAIL__PICK_PLACE__STRUCT_HPP_
#define DEXBOT_INTERFACES_MID__ACTION__DETAIL__PICK_PLACE__STRUCT_HPP_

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
// Member 'grasp_candidate'
#include "dexbot_interfaces_mid/msg/detail/grasp_candidate__struct.hpp"
// Member 'place_pose'
#include "geometry_msgs/msg/detail/pose__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_mid__action__PickPlace_Goal __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_mid__action__PickPlace_Goal __declspec(deprecated)
#endif

namespace dexbot_interfaces_mid
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct PickPlace_Goal_
{
  using Type = PickPlace_Goal_<ContainerAllocator>;

  explicit PickPlace_Goal_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init),
    grasp_candidate(_init),
    place_pose(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->experiment_id = "";
      this->speed_scaling = 0.0f;
    }
  }

  explicit PickPlace_Goal_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    grasp_candidate(_alloc, _init),
    place_pose(_alloc, _init),
    experiment_id(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->experiment_id = "";
      this->speed_scaling = 0.0f;
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _grasp_candidate_type =
    dexbot_interfaces_mid::msg::GraspCandidate_<ContainerAllocator>;
  _grasp_candidate_type grasp_candidate;
  using _place_pose_type =
    geometry_msgs::msg::Pose_<ContainerAllocator>;
  _place_pose_type place_pose;
  using _experiment_id_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _experiment_id_type experiment_id;
  using _speed_scaling_type =
    float;
  _speed_scaling_type speed_scaling;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__grasp_candidate(
    const dexbot_interfaces_mid::msg::GraspCandidate_<ContainerAllocator> & _arg)
  {
    this->grasp_candidate = _arg;
    return *this;
  }
  Type & set__place_pose(
    const geometry_msgs::msg::Pose_<ContainerAllocator> & _arg)
  {
    this->place_pose = _arg;
    return *this;
  }
  Type & set__experiment_id(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->experiment_id = _arg;
    return *this;
  }
  Type & set__speed_scaling(
    const float & _arg)
  {
    this->speed_scaling = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_mid::action::PickPlace_Goal_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_mid::action::PickPlace_Goal_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_Goal_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_Goal_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::action::PickPlace_Goal_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::action::PickPlace_Goal_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::action::PickPlace_Goal_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::action::PickPlace_Goal_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::action::PickPlace_Goal_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::action::PickPlace_Goal_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_mid__action__PickPlace_Goal
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_Goal_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_mid__action__PickPlace_Goal
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_Goal_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const PickPlace_Goal_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->grasp_candidate != other.grasp_candidate) {
      return false;
    }
    if (this->place_pose != other.place_pose) {
      return false;
    }
    if (this->experiment_id != other.experiment_id) {
      return false;
    }
    if (this->speed_scaling != other.speed_scaling) {
      return false;
    }
    return true;
  }
  bool operator!=(const PickPlace_Goal_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct PickPlace_Goal_

// alias to use template instance with default allocator
using PickPlace_Goal =
  dexbot_interfaces_mid::action::PickPlace_Goal_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace dexbot_interfaces_mid


// Include directives for member types
// Member 'metrics'
#include "dexbot_interfaces_mid/msg/detail/episode_metrics__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_mid__action__PickPlace_Result __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_mid__action__PickPlace_Result __declspec(deprecated)
#endif

namespace dexbot_interfaces_mid
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct PickPlace_Result_
{
  using Type = PickPlace_Result_<ContainerAllocator>;

  explicit PickPlace_Result_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : metrics(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->message = "";
    }
  }

  explicit PickPlace_Result_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : metrics(_alloc, _init),
    message(_alloc)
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
  using _metrics_type =
    dexbot_interfaces_mid::msg::EpisodeMetrics_<ContainerAllocator>;
  _metrics_type metrics;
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
  Type & set__metrics(
    const dexbot_interfaces_mid::msg::EpisodeMetrics_<ContainerAllocator> & _arg)
  {
    this->metrics = _arg;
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
    dexbot_interfaces_mid::action::PickPlace_Result_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_mid::action::PickPlace_Result_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_Result_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_Result_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::action::PickPlace_Result_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::action::PickPlace_Result_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::action::PickPlace_Result_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::action::PickPlace_Result_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::action::PickPlace_Result_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::action::PickPlace_Result_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_mid__action__PickPlace_Result
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_Result_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_mid__action__PickPlace_Result
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_Result_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const PickPlace_Result_ & other) const
  {
    if (this->success != other.success) {
      return false;
    }
    if (this->metrics != other.metrics) {
      return false;
    }
    if (this->message != other.message) {
      return false;
    }
    return true;
  }
  bool operator!=(const PickPlace_Result_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct PickPlace_Result_

// alias to use template instance with default allocator
using PickPlace_Result =
  dexbot_interfaces_mid::action::PickPlace_Result_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace dexbot_interfaces_mid


#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_mid__action__PickPlace_Feedback __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_mid__action__PickPlace_Feedback __declspec(deprecated)
#endif

namespace dexbot_interfaces_mid
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct PickPlace_Feedback_
{
  using Type = PickPlace_Feedback_<ContainerAllocator>;

  explicit PickPlace_Feedback_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->current_phase = "";
      this->progress = 0.0f;
      this->current_force = 0.0f;
    }
  }

  explicit PickPlace_Feedback_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : current_phase(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->current_phase = "";
      this->progress = 0.0f;
      this->current_force = 0.0f;
    }
  }

  // field types and members
  using _current_phase_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _current_phase_type current_phase;
  using _progress_type =
    float;
  _progress_type progress;
  using _current_force_type =
    float;
  _current_force_type current_force;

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
  Type & set__current_force(
    const float & _arg)
  {
    this->current_force = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_mid::action::PickPlace_Feedback_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_mid::action::PickPlace_Feedback_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_Feedback_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_Feedback_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::action::PickPlace_Feedback_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::action::PickPlace_Feedback_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::action::PickPlace_Feedback_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::action::PickPlace_Feedback_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::action::PickPlace_Feedback_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::action::PickPlace_Feedback_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_mid__action__PickPlace_Feedback
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_Feedback_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_mid__action__PickPlace_Feedback
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_Feedback_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const PickPlace_Feedback_ & other) const
  {
    if (this->current_phase != other.current_phase) {
      return false;
    }
    if (this->progress != other.progress) {
      return false;
    }
    if (this->current_force != other.current_force) {
      return false;
    }
    return true;
  }
  bool operator!=(const PickPlace_Feedback_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct PickPlace_Feedback_

// alias to use template instance with default allocator
using PickPlace_Feedback =
  dexbot_interfaces_mid::action::PickPlace_Feedback_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace dexbot_interfaces_mid


// Include directives for member types
// Member 'goal_id'
#include "unique_identifier_msgs/msg/detail/uuid__struct.hpp"
// Member 'goal'
#include "dexbot_interfaces_mid/action/detail/pick_place__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_mid__action__PickPlace_SendGoal_Request __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_mid__action__PickPlace_SendGoal_Request __declspec(deprecated)
#endif

namespace dexbot_interfaces_mid
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct PickPlace_SendGoal_Request_
{
  using Type = PickPlace_SendGoal_Request_<ContainerAllocator>;

  explicit PickPlace_SendGoal_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal_id(_init),
    goal(_init)
  {
    (void)_init;
  }

  explicit PickPlace_SendGoal_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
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
    dexbot_interfaces_mid::action::PickPlace_Goal_<ContainerAllocator>;
  _goal_type goal;

  // setters for named parameter idiom
  Type & set__goal_id(
    const unique_identifier_msgs::msg::UUID_<ContainerAllocator> & _arg)
  {
    this->goal_id = _arg;
    return *this;
  }
  Type & set__goal(
    const dexbot_interfaces_mid::action::PickPlace_Goal_<ContainerAllocator> & _arg)
  {
    this->goal = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_mid::action::PickPlace_SendGoal_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_mid::action::PickPlace_SendGoal_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_SendGoal_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_SendGoal_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::action::PickPlace_SendGoal_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::action::PickPlace_SendGoal_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::action::PickPlace_SendGoal_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::action::PickPlace_SendGoal_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::action::PickPlace_SendGoal_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::action::PickPlace_SendGoal_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_mid__action__PickPlace_SendGoal_Request
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_SendGoal_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_mid__action__PickPlace_SendGoal_Request
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_SendGoal_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const PickPlace_SendGoal_Request_ & other) const
  {
    if (this->goal_id != other.goal_id) {
      return false;
    }
    if (this->goal != other.goal) {
      return false;
    }
    return true;
  }
  bool operator!=(const PickPlace_SendGoal_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct PickPlace_SendGoal_Request_

// alias to use template instance with default allocator
using PickPlace_SendGoal_Request =
  dexbot_interfaces_mid::action::PickPlace_SendGoal_Request_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace dexbot_interfaces_mid


// Include directives for member types
// Member 'stamp'
#include "builtin_interfaces/msg/detail/time__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_mid__action__PickPlace_SendGoal_Response __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_mid__action__PickPlace_SendGoal_Response __declspec(deprecated)
#endif

namespace dexbot_interfaces_mid
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct PickPlace_SendGoal_Response_
{
  using Type = PickPlace_SendGoal_Response_<ContainerAllocator>;

  explicit PickPlace_SendGoal_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : stamp(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->accepted = false;
    }
  }

  explicit PickPlace_SendGoal_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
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
    dexbot_interfaces_mid::action::PickPlace_SendGoal_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_mid::action::PickPlace_SendGoal_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_SendGoal_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_SendGoal_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::action::PickPlace_SendGoal_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::action::PickPlace_SendGoal_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::action::PickPlace_SendGoal_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::action::PickPlace_SendGoal_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::action::PickPlace_SendGoal_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::action::PickPlace_SendGoal_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_mid__action__PickPlace_SendGoal_Response
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_SendGoal_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_mid__action__PickPlace_SendGoal_Response
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_SendGoal_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const PickPlace_SendGoal_Response_ & other) const
  {
    if (this->accepted != other.accepted) {
      return false;
    }
    if (this->stamp != other.stamp) {
      return false;
    }
    return true;
  }
  bool operator!=(const PickPlace_SendGoal_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct PickPlace_SendGoal_Response_

// alias to use template instance with default allocator
using PickPlace_SendGoal_Response =
  dexbot_interfaces_mid::action::PickPlace_SendGoal_Response_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace dexbot_interfaces_mid

namespace dexbot_interfaces_mid
{

namespace action
{

struct PickPlace_SendGoal
{
  using Request = dexbot_interfaces_mid::action::PickPlace_SendGoal_Request;
  using Response = dexbot_interfaces_mid::action::PickPlace_SendGoal_Response;
};

}  // namespace action

}  // namespace dexbot_interfaces_mid


// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_mid__action__PickPlace_GetResult_Request __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_mid__action__PickPlace_GetResult_Request __declspec(deprecated)
#endif

namespace dexbot_interfaces_mid
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct PickPlace_GetResult_Request_
{
  using Type = PickPlace_GetResult_Request_<ContainerAllocator>;

  explicit PickPlace_GetResult_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal_id(_init)
  {
    (void)_init;
  }

  explicit PickPlace_GetResult_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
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
    dexbot_interfaces_mid::action::PickPlace_GetResult_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_mid::action::PickPlace_GetResult_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_GetResult_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_GetResult_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::action::PickPlace_GetResult_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::action::PickPlace_GetResult_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::action::PickPlace_GetResult_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::action::PickPlace_GetResult_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::action::PickPlace_GetResult_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::action::PickPlace_GetResult_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_mid__action__PickPlace_GetResult_Request
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_GetResult_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_mid__action__PickPlace_GetResult_Request
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_GetResult_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const PickPlace_GetResult_Request_ & other) const
  {
    if (this->goal_id != other.goal_id) {
      return false;
    }
    return true;
  }
  bool operator!=(const PickPlace_GetResult_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct PickPlace_GetResult_Request_

// alias to use template instance with default allocator
using PickPlace_GetResult_Request =
  dexbot_interfaces_mid::action::PickPlace_GetResult_Request_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace dexbot_interfaces_mid


// Include directives for member types
// Member 'result'
// already included above
// #include "dexbot_interfaces_mid/action/detail/pick_place__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_mid__action__PickPlace_GetResult_Response __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_mid__action__PickPlace_GetResult_Response __declspec(deprecated)
#endif

namespace dexbot_interfaces_mid
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct PickPlace_GetResult_Response_
{
  using Type = PickPlace_GetResult_Response_<ContainerAllocator>;

  explicit PickPlace_GetResult_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : result(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->status = 0;
    }
  }

  explicit PickPlace_GetResult_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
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
    dexbot_interfaces_mid::action::PickPlace_Result_<ContainerAllocator>;
  _result_type result;

  // setters for named parameter idiom
  Type & set__status(
    const int8_t & _arg)
  {
    this->status = _arg;
    return *this;
  }
  Type & set__result(
    const dexbot_interfaces_mid::action::PickPlace_Result_<ContainerAllocator> & _arg)
  {
    this->result = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_mid::action::PickPlace_GetResult_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_mid::action::PickPlace_GetResult_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_GetResult_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_GetResult_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::action::PickPlace_GetResult_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::action::PickPlace_GetResult_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::action::PickPlace_GetResult_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::action::PickPlace_GetResult_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::action::PickPlace_GetResult_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::action::PickPlace_GetResult_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_mid__action__PickPlace_GetResult_Response
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_GetResult_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_mid__action__PickPlace_GetResult_Response
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_GetResult_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const PickPlace_GetResult_Response_ & other) const
  {
    if (this->status != other.status) {
      return false;
    }
    if (this->result != other.result) {
      return false;
    }
    return true;
  }
  bool operator!=(const PickPlace_GetResult_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct PickPlace_GetResult_Response_

// alias to use template instance with default allocator
using PickPlace_GetResult_Response =
  dexbot_interfaces_mid::action::PickPlace_GetResult_Response_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace dexbot_interfaces_mid

namespace dexbot_interfaces_mid
{

namespace action
{

struct PickPlace_GetResult
{
  using Request = dexbot_interfaces_mid::action::PickPlace_GetResult_Request;
  using Response = dexbot_interfaces_mid::action::PickPlace_GetResult_Response;
};

}  // namespace action

}  // namespace dexbot_interfaces_mid


// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.hpp"
// Member 'feedback'
// already included above
// #include "dexbot_interfaces_mid/action/detail/pick_place__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_mid__action__PickPlace_FeedbackMessage __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_mid__action__PickPlace_FeedbackMessage __declspec(deprecated)
#endif

namespace dexbot_interfaces_mid
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct PickPlace_FeedbackMessage_
{
  using Type = PickPlace_FeedbackMessage_<ContainerAllocator>;

  explicit PickPlace_FeedbackMessage_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal_id(_init),
    feedback(_init)
  {
    (void)_init;
  }

  explicit PickPlace_FeedbackMessage_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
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
    dexbot_interfaces_mid::action::PickPlace_Feedback_<ContainerAllocator>;
  _feedback_type feedback;

  // setters for named parameter idiom
  Type & set__goal_id(
    const unique_identifier_msgs::msg::UUID_<ContainerAllocator> & _arg)
  {
    this->goal_id = _arg;
    return *this;
  }
  Type & set__feedback(
    const dexbot_interfaces_mid::action::PickPlace_Feedback_<ContainerAllocator> & _arg)
  {
    this->feedback = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_mid::action::PickPlace_FeedbackMessage_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_mid::action::PickPlace_FeedbackMessage_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_FeedbackMessage_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_FeedbackMessage_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::action::PickPlace_FeedbackMessage_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::action::PickPlace_FeedbackMessage_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::action::PickPlace_FeedbackMessage_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::action::PickPlace_FeedbackMessage_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::action::PickPlace_FeedbackMessage_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::action::PickPlace_FeedbackMessage_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_mid__action__PickPlace_FeedbackMessage
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_FeedbackMessage_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_mid__action__PickPlace_FeedbackMessage
    std::shared_ptr<dexbot_interfaces_mid::action::PickPlace_FeedbackMessage_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const PickPlace_FeedbackMessage_ & other) const
  {
    if (this->goal_id != other.goal_id) {
      return false;
    }
    if (this->feedback != other.feedback) {
      return false;
    }
    return true;
  }
  bool operator!=(const PickPlace_FeedbackMessage_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct PickPlace_FeedbackMessage_

// alias to use template instance with default allocator
using PickPlace_FeedbackMessage =
  dexbot_interfaces_mid::action::PickPlace_FeedbackMessage_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace dexbot_interfaces_mid

#include "action_msgs/srv/cancel_goal.hpp"
#include "action_msgs/msg/goal_info.hpp"
#include "action_msgs/msg/goal_status_array.hpp"

namespace dexbot_interfaces_mid
{

namespace action
{

struct PickPlace
{
  /// The goal message defined in the action definition.
  using Goal = dexbot_interfaces_mid::action::PickPlace_Goal;
  /// The result message defined in the action definition.
  using Result = dexbot_interfaces_mid::action::PickPlace_Result;
  /// The feedback message defined in the action definition.
  using Feedback = dexbot_interfaces_mid::action::PickPlace_Feedback;

  struct Impl
  {
    /// The send_goal service using a wrapped version of the goal message as a request.
    using SendGoalService = dexbot_interfaces_mid::action::PickPlace_SendGoal;
    /// The get_result service using a wrapped version of the result message as a response.
    using GetResultService = dexbot_interfaces_mid::action::PickPlace_GetResult;
    /// The feedback message with generic fields which wraps the feedback message.
    using FeedbackMessage = dexbot_interfaces_mid::action::PickPlace_FeedbackMessage;

    /// The generic service to cancel a goal.
    using CancelGoalService = action_msgs::srv::CancelGoal;
    /// The generic message for the status of a goal.
    using GoalStatusMessage = action_msgs::msg::GoalStatusArray;
  };
};

typedef struct PickPlace PickPlace;

}  // namespace action

}  // namespace dexbot_interfaces_mid

#endif  // DEXBOT_INTERFACES_MID__ACTION__DETAIL__PICK_PLACE__STRUCT_HPP_
