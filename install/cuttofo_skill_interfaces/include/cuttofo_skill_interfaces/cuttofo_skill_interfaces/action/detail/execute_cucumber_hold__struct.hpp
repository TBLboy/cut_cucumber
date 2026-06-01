// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from cuttofo_skill_interfaces:action/ExecuteCucumberHold.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_SKILL_INTERFACES__ACTION__DETAIL__EXECUTE_CUCUMBER_HOLD__STRUCT_HPP_
#define CUTTOFO_SKILL_INTERFACES__ACTION__DETAIL__EXECUTE_CUCUMBER_HOLD__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_Goal __attribute__((deprecated))
#else
# define DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_Goal __declspec(deprecated)
#endif

namespace cuttofo_skill_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct ExecuteCucumberHold_Goal_
{
  using Type = ExecuteCucumberHold_Goal_<ContainerAllocator>;

  explicit ExecuteCucumberHold_Goal_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->profile = "";
      this->use_vision = false;
      this->timeout_s = 0.0;
    }
  }

  explicit ExecuteCucumberHold_Goal_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : profile(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->profile = "";
      this->use_vision = false;
      this->timeout_s = 0.0;
    }
  }

  // field types and members
  using _profile_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _profile_type profile;
  using _use_vision_type =
    bool;
  _use_vision_type use_vision;
  using _timeout_s_type =
    double;
  _timeout_s_type timeout_s;

  // setters for named parameter idiom
  Type & set__profile(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->profile = _arg;
    return *this;
  }
  Type & set__use_vision(
    const bool & _arg)
  {
    this->use_vision = _arg;
    return *this;
  }
  Type & set__timeout_s(
    const double & _arg)
  {
    this->timeout_s = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal_<ContainerAllocator> *;
  using ConstRawPtr =
    const cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_Goal
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_Goal
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const ExecuteCucumberHold_Goal_ & other) const
  {
    if (this->profile != other.profile) {
      return false;
    }
    if (this->use_vision != other.use_vision) {
      return false;
    }
    if (this->timeout_s != other.timeout_s) {
      return false;
    }
    return true;
  }
  bool operator!=(const ExecuteCucumberHold_Goal_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct ExecuteCucumberHold_Goal_

// alias to use template instance with default allocator
using ExecuteCucumberHold_Goal =
  cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace cuttofo_skill_interfaces


// Include directives for member types
// Member 'hold_point_right'
// Member 'hold_point_left'
#include "geometry_msgs/msg/detail/point__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_Result __attribute__((deprecated))
#else
# define DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_Result __declspec(deprecated)
#endif

namespace cuttofo_skill_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct ExecuteCucumberHold_Result_
{
  using Type = ExecuteCucumberHold_Result_<ContainerAllocator>;

  explicit ExecuteCucumberHold_Result_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : hold_point_right(_init),
    hold_point_left(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->message = "";
      this->error_code = 0l;
      this->error_tag = "";
      this->stage_path = "";
    }
  }

  explicit ExecuteCucumberHold_Result_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : message(_alloc),
    error_tag(_alloc),
    stage_path(_alloc),
    hold_point_right(_alloc, _init),
    hold_point_left(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->message = "";
      this->error_code = 0l;
      this->error_tag = "";
      this->stage_path = "";
    }
  }

  // field types and members
  using _success_type =
    bool;
  _success_type success;
  using _message_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _message_type message;
  using _error_code_type =
    int32_t;
  _error_code_type error_code;
  using _error_tag_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _error_tag_type error_tag;
  using _stage_path_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _stage_path_type stage_path;
  using _hold_point_right_type =
    geometry_msgs::msg::Point_<ContainerAllocator>;
  _hold_point_right_type hold_point_right;
  using _hold_point_left_type =
    geometry_msgs::msg::Point_<ContainerAllocator>;
  _hold_point_left_type hold_point_left;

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
  Type & set__error_code(
    const int32_t & _arg)
  {
    this->error_code = _arg;
    return *this;
  }
  Type & set__error_tag(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->error_tag = _arg;
    return *this;
  }
  Type & set__stage_path(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->stage_path = _arg;
    return *this;
  }
  Type & set__hold_point_right(
    const geometry_msgs::msg::Point_<ContainerAllocator> & _arg)
  {
    this->hold_point_right = _arg;
    return *this;
  }
  Type & set__hold_point_left(
    const geometry_msgs::msg::Point_<ContainerAllocator> & _arg)
  {
    this->hold_point_left = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result_<ContainerAllocator> *;
  using ConstRawPtr =
    const cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_Result
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_Result
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const ExecuteCucumberHold_Result_ & other) const
  {
    if (this->success != other.success) {
      return false;
    }
    if (this->message != other.message) {
      return false;
    }
    if (this->error_code != other.error_code) {
      return false;
    }
    if (this->error_tag != other.error_tag) {
      return false;
    }
    if (this->stage_path != other.stage_path) {
      return false;
    }
    if (this->hold_point_right != other.hold_point_right) {
      return false;
    }
    if (this->hold_point_left != other.hold_point_left) {
      return false;
    }
    return true;
  }
  bool operator!=(const ExecuteCucumberHold_Result_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct ExecuteCucumberHold_Result_

// alias to use template instance with default allocator
using ExecuteCucumberHold_Result =
  cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace cuttofo_skill_interfaces


#ifndef _WIN32
# define DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_Feedback __attribute__((deprecated))
#else
# define DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_Feedback __declspec(deprecated)
#endif

namespace cuttofo_skill_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct ExecuteCucumberHold_Feedback_
{
  using Type = ExecuteCucumberHold_Feedback_<ContainerAllocator>;

  explicit ExecuteCucumberHold_Feedback_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->current_stage = "";
      this->progress = 0.0f;
    }
  }

  explicit ExecuteCucumberHold_Feedback_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : current_stage(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->current_stage = "";
      this->progress = 0.0f;
    }
  }

  // field types and members
  using _current_stage_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _current_stage_type current_stage;
  using _progress_type =
    float;
  _progress_type progress;

  // setters for named parameter idiom
  Type & set__current_stage(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->current_stage = _arg;
    return *this;
  }
  Type & set__progress(
    const float & _arg)
  {
    this->progress = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback_<ContainerAllocator> *;
  using ConstRawPtr =
    const cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_Feedback
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_Feedback
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const ExecuteCucumberHold_Feedback_ & other) const
  {
    if (this->current_stage != other.current_stage) {
      return false;
    }
    if (this->progress != other.progress) {
      return false;
    }
    return true;
  }
  bool operator!=(const ExecuteCucumberHold_Feedback_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct ExecuteCucumberHold_Feedback_

// alias to use template instance with default allocator
using ExecuteCucumberHold_Feedback =
  cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace cuttofo_skill_interfaces


// Include directives for member types
// Member 'goal_id'
#include "unique_identifier_msgs/msg/detail/uuid__struct.hpp"
// Member 'goal'
#include "cuttofo_skill_interfaces/action/detail/execute_cucumber_hold__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Request __attribute__((deprecated))
#else
# define DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Request __declspec(deprecated)
#endif

namespace cuttofo_skill_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct ExecuteCucumberHold_SendGoal_Request_
{
  using Type = ExecuteCucumberHold_SendGoal_Request_<ContainerAllocator>;

  explicit ExecuteCucumberHold_SendGoal_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal_id(_init),
    goal(_init)
  {
    (void)_init;
  }

  explicit ExecuteCucumberHold_SendGoal_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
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
    cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal_<ContainerAllocator>;
  _goal_type goal;

  // setters for named parameter idiom
  Type & set__goal_id(
    const unique_identifier_msgs::msg::UUID_<ContainerAllocator> & _arg)
  {
    this->goal_id = _arg;
    return *this;
  }
  Type & set__goal(
    const cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal_<ContainerAllocator> & _arg)
  {
    this->goal = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Request
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Request
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const ExecuteCucumberHold_SendGoal_Request_ & other) const
  {
    if (this->goal_id != other.goal_id) {
      return false;
    }
    if (this->goal != other.goal) {
      return false;
    }
    return true;
  }
  bool operator!=(const ExecuteCucumberHold_SendGoal_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct ExecuteCucumberHold_SendGoal_Request_

// alias to use template instance with default allocator
using ExecuteCucumberHold_SendGoal_Request =
  cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace cuttofo_skill_interfaces


// Include directives for member types
// Member 'stamp'
#include "builtin_interfaces/msg/detail/time__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Response __attribute__((deprecated))
#else
# define DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Response __declspec(deprecated)
#endif

namespace cuttofo_skill_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct ExecuteCucumberHold_SendGoal_Response_
{
  using Type = ExecuteCucumberHold_SendGoal_Response_<ContainerAllocator>;

  explicit ExecuteCucumberHold_SendGoal_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : stamp(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->accepted = false;
    }
  }

  explicit ExecuteCucumberHold_SendGoal_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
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
    cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Response
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_SendGoal_Response
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const ExecuteCucumberHold_SendGoal_Response_ & other) const
  {
    if (this->accepted != other.accepted) {
      return false;
    }
    if (this->stamp != other.stamp) {
      return false;
    }
    return true;
  }
  bool operator!=(const ExecuteCucumberHold_SendGoal_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct ExecuteCucumberHold_SendGoal_Response_

// alias to use template instance with default allocator
using ExecuteCucumberHold_SendGoal_Response =
  cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace cuttofo_skill_interfaces

namespace cuttofo_skill_interfaces
{

namespace action
{

struct ExecuteCucumberHold_SendGoal
{
  using Request = cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request;
  using Response = cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response;
};

}  // namespace action

}  // namespace cuttofo_skill_interfaces


// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Request __attribute__((deprecated))
#else
# define DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Request __declspec(deprecated)
#endif

namespace cuttofo_skill_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct ExecuteCucumberHold_GetResult_Request_
{
  using Type = ExecuteCucumberHold_GetResult_Request_<ContainerAllocator>;

  explicit ExecuteCucumberHold_GetResult_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal_id(_init)
  {
    (void)_init;
  }

  explicit ExecuteCucumberHold_GetResult_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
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
    cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Request
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Request
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const ExecuteCucumberHold_GetResult_Request_ & other) const
  {
    if (this->goal_id != other.goal_id) {
      return false;
    }
    return true;
  }
  bool operator!=(const ExecuteCucumberHold_GetResult_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct ExecuteCucumberHold_GetResult_Request_

// alias to use template instance with default allocator
using ExecuteCucumberHold_GetResult_Request =
  cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Request_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace cuttofo_skill_interfaces


// Include directives for member types
// Member 'result'
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_cucumber_hold__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Response __attribute__((deprecated))
#else
# define DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Response __declspec(deprecated)
#endif

namespace cuttofo_skill_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct ExecuteCucumberHold_GetResult_Response_
{
  using Type = ExecuteCucumberHold_GetResult_Response_<ContainerAllocator>;

  explicit ExecuteCucumberHold_GetResult_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : result(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->status = 0;
    }
  }

  explicit ExecuteCucumberHold_GetResult_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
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
    cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result_<ContainerAllocator>;
  _result_type result;

  // setters for named parameter idiom
  Type & set__status(
    const int8_t & _arg)
  {
    this->status = _arg;
    return *this;
  }
  Type & set__result(
    const cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result_<ContainerAllocator> & _arg)
  {
    this->result = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Response
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_GetResult_Response
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const ExecuteCucumberHold_GetResult_Response_ & other) const
  {
    if (this->status != other.status) {
      return false;
    }
    if (this->result != other.result) {
      return false;
    }
    return true;
  }
  bool operator!=(const ExecuteCucumberHold_GetResult_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct ExecuteCucumberHold_GetResult_Response_

// alias to use template instance with default allocator
using ExecuteCucumberHold_GetResult_Response =
  cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace cuttofo_skill_interfaces

namespace cuttofo_skill_interfaces
{

namespace action
{

struct ExecuteCucumberHold_GetResult
{
  using Request = cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Request;
  using Response = cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response;
};

}  // namespace action

}  // namespace cuttofo_skill_interfaces


// Include directives for member types
// Member 'goal_id'
// already included above
// #include "unique_identifier_msgs/msg/detail/uuid__struct.hpp"
// Member 'feedback'
// already included above
// #include "cuttofo_skill_interfaces/action/detail/execute_cucumber_hold__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_FeedbackMessage __attribute__((deprecated))
#else
# define DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_FeedbackMessage __declspec(deprecated)
#endif

namespace cuttofo_skill_interfaces
{

namespace action
{

// message struct
template<class ContainerAllocator>
struct ExecuteCucumberHold_FeedbackMessage_
{
  using Type = ExecuteCucumberHold_FeedbackMessage_<ContainerAllocator>;

  explicit ExecuteCucumberHold_FeedbackMessage_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : goal_id(_init),
    feedback(_init)
  {
    (void)_init;
  }

  explicit ExecuteCucumberHold_FeedbackMessage_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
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
    cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback_<ContainerAllocator>;
  _feedback_type feedback;

  // setters for named parameter idiom
  Type & set__goal_id(
    const unique_identifier_msgs::msg::UUID_<ContainerAllocator> & _arg)
  {
    this->goal_id = _arg;
    return *this;
  }
  Type & set__feedback(
    const cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback_<ContainerAllocator> & _arg)
  {
    this->feedback = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage_<ContainerAllocator> *;
  using ConstRawPtr =
    const cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_FeedbackMessage
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__cuttofo_skill_interfaces__action__ExecuteCucumberHold_FeedbackMessage
    std::shared_ptr<cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const ExecuteCucumberHold_FeedbackMessage_ & other) const
  {
    if (this->goal_id != other.goal_id) {
      return false;
    }
    if (this->feedback != other.feedback) {
      return false;
    }
    return true;
  }
  bool operator!=(const ExecuteCucumberHold_FeedbackMessage_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct ExecuteCucumberHold_FeedbackMessage_

// alias to use template instance with default allocator
using ExecuteCucumberHold_FeedbackMessage =
  cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage_<std::allocator<void>>;

// constant definitions

}  // namespace action

}  // namespace cuttofo_skill_interfaces

#include "action_msgs/srv/cancel_goal.hpp"
#include "action_msgs/msg/goal_info.hpp"
#include "action_msgs/msg/goal_status_array.hpp"

namespace cuttofo_skill_interfaces
{

namespace action
{

struct ExecuteCucumberHold
{
  /// The goal message defined in the action definition.
  using Goal = cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal;
  /// The result message defined in the action definition.
  using Result = cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result;
  /// The feedback message defined in the action definition.
  using Feedback = cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback;

  struct Impl
  {
    /// The send_goal service using a wrapped version of the goal message as a request.
    using SendGoalService = cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal;
    /// The get_result service using a wrapped version of the result message as a response.
    using GetResultService = cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult;
    /// The feedback message with generic fields which wraps the feedback message.
    using FeedbackMessage = cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage;

    /// The generic service to cancel a goal.
    using CancelGoalService = action_msgs::srv::CancelGoal;
    /// The generic message for the status of a goal.
    using GoalStatusMessage = action_msgs::msg::GoalStatusArray;
  };
};

typedef struct ExecuteCucumberHold ExecuteCucumberHold;

}  // namespace action

}  // namespace cuttofo_skill_interfaces

#endif  // CUTTOFO_SKILL_INTERFACES__ACTION__DETAIL__EXECUTE_CUCUMBER_HOLD__STRUCT_HPP_
