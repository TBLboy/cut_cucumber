// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from cuttofo_skill_interfaces:action/ExecuteCucumberHold.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_SKILL_INTERFACES__ACTION__DETAIL__EXECUTE_CUCUMBER_HOLD__BUILDER_HPP_
#define CUTTOFO_SKILL_INTERFACES__ACTION__DETAIL__EXECUTE_CUCUMBER_HOLD__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "cuttofo_skill_interfaces/action/detail/execute_cucumber_hold__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace cuttofo_skill_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteCucumberHold_Goal_timeout_s
{
public:
  explicit Init_ExecuteCucumberHold_Goal_timeout_s(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal & msg)
  : msg_(msg)
  {}
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal timeout_s(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal::_timeout_s_type arg)
  {
    msg_.timeout_s = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal msg_;
};

class Init_ExecuteCucumberHold_Goal_use_vision
{
public:
  explicit Init_ExecuteCucumberHold_Goal_use_vision(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal & msg)
  : msg_(msg)
  {}
  Init_ExecuteCucumberHold_Goal_timeout_s use_vision(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal::_use_vision_type arg)
  {
    msg_.use_vision = std::move(arg);
    return Init_ExecuteCucumberHold_Goal_timeout_s(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal msg_;
};

class Init_ExecuteCucumberHold_Goal_profile
{
public:
  Init_ExecuteCucumberHold_Goal_profile()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteCucumberHold_Goal_use_vision profile(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal::_profile_type arg)
  {
    msg_.profile = std::move(arg);
    return Init_ExecuteCucumberHold_Goal_use_vision(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Goal>()
{
  return cuttofo_skill_interfaces::action::builder::Init_ExecuteCucumberHold_Goal_profile();
}

}  // namespace cuttofo_skill_interfaces


namespace cuttofo_skill_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteCucumberHold_Result_hold_point_left
{
public:
  explicit Init_ExecuteCucumberHold_Result_hold_point_left(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result & msg)
  : msg_(msg)
  {}
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result hold_point_left(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result::_hold_point_left_type arg)
  {
    msg_.hold_point_left = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result msg_;
};

class Init_ExecuteCucumberHold_Result_hold_point_right
{
public:
  explicit Init_ExecuteCucumberHold_Result_hold_point_right(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result & msg)
  : msg_(msg)
  {}
  Init_ExecuteCucumberHold_Result_hold_point_left hold_point_right(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result::_hold_point_right_type arg)
  {
    msg_.hold_point_right = std::move(arg);
    return Init_ExecuteCucumberHold_Result_hold_point_left(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result msg_;
};

class Init_ExecuteCucumberHold_Result_stage_path
{
public:
  explicit Init_ExecuteCucumberHold_Result_stage_path(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result & msg)
  : msg_(msg)
  {}
  Init_ExecuteCucumberHold_Result_hold_point_right stage_path(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result::_stage_path_type arg)
  {
    msg_.stage_path = std::move(arg);
    return Init_ExecuteCucumberHold_Result_hold_point_right(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result msg_;
};

class Init_ExecuteCucumberHold_Result_error_tag
{
public:
  explicit Init_ExecuteCucumberHold_Result_error_tag(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result & msg)
  : msg_(msg)
  {}
  Init_ExecuteCucumberHold_Result_stage_path error_tag(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result::_error_tag_type arg)
  {
    msg_.error_tag = std::move(arg);
    return Init_ExecuteCucumberHold_Result_stage_path(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result msg_;
};

class Init_ExecuteCucumberHold_Result_error_code
{
public:
  explicit Init_ExecuteCucumberHold_Result_error_code(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result & msg)
  : msg_(msg)
  {}
  Init_ExecuteCucumberHold_Result_error_tag error_code(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result::_error_code_type arg)
  {
    msg_.error_code = std::move(arg);
    return Init_ExecuteCucumberHold_Result_error_tag(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result msg_;
};

class Init_ExecuteCucumberHold_Result_message
{
public:
  explicit Init_ExecuteCucumberHold_Result_message(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result & msg)
  : msg_(msg)
  {}
  Init_ExecuteCucumberHold_Result_error_code message(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result::_message_type arg)
  {
    msg_.message = std::move(arg);
    return Init_ExecuteCucumberHold_Result_error_code(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result msg_;
};

class Init_ExecuteCucumberHold_Result_success
{
public:
  Init_ExecuteCucumberHold_Result_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteCucumberHold_Result_message success(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_ExecuteCucumberHold_Result_message(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Result>()
{
  return cuttofo_skill_interfaces::action::builder::Init_ExecuteCucumberHold_Result_success();
}

}  // namespace cuttofo_skill_interfaces


namespace cuttofo_skill_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteCucumberHold_Feedback_progress
{
public:
  explicit Init_ExecuteCucumberHold_Feedback_progress(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback & msg)
  : msg_(msg)
  {}
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback progress(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback::_progress_type arg)
  {
    msg_.progress = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback msg_;
};

class Init_ExecuteCucumberHold_Feedback_current_stage
{
public:
  Init_ExecuteCucumberHold_Feedback_current_stage()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteCucumberHold_Feedback_progress current_stage(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback::_current_stage_type arg)
  {
    msg_.current_stage = std::move(arg);
    return Init_ExecuteCucumberHold_Feedback_progress(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_skill_interfaces::action::ExecuteCucumberHold_Feedback>()
{
  return cuttofo_skill_interfaces::action::builder::Init_ExecuteCucumberHold_Feedback_current_stage();
}

}  // namespace cuttofo_skill_interfaces


namespace cuttofo_skill_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteCucumberHold_SendGoal_Request_goal
{
public:
  explicit Init_ExecuteCucumberHold_SendGoal_Request_goal(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request & msg)
  : msg_(msg)
  {}
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request goal(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request::_goal_type arg)
  {
    msg_.goal = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request msg_;
};

class Init_ExecuteCucumberHold_SendGoal_Request_goal_id
{
public:
  Init_ExecuteCucumberHold_SendGoal_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteCucumberHold_SendGoal_Request_goal goal_id(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_ExecuteCucumberHold_SendGoal_Request_goal(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Request>()
{
  return cuttofo_skill_interfaces::action::builder::Init_ExecuteCucumberHold_SendGoal_Request_goal_id();
}

}  // namespace cuttofo_skill_interfaces


namespace cuttofo_skill_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteCucumberHold_SendGoal_Response_stamp
{
public:
  explicit Init_ExecuteCucumberHold_SendGoal_Response_stamp(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response & msg)
  : msg_(msg)
  {}
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response stamp(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response::_stamp_type arg)
  {
    msg_.stamp = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response msg_;
};

class Init_ExecuteCucumberHold_SendGoal_Response_accepted
{
public:
  Init_ExecuteCucumberHold_SendGoal_Response_accepted()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteCucumberHold_SendGoal_Response_stamp accepted(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response::_accepted_type arg)
  {
    msg_.accepted = std::move(arg);
    return Init_ExecuteCucumberHold_SendGoal_Response_stamp(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_skill_interfaces::action::ExecuteCucumberHold_SendGoal_Response>()
{
  return cuttofo_skill_interfaces::action::builder::Init_ExecuteCucumberHold_SendGoal_Response_accepted();
}

}  // namespace cuttofo_skill_interfaces


namespace cuttofo_skill_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteCucumberHold_GetResult_Request_goal_id
{
public:
  Init_ExecuteCucumberHold_GetResult_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Request goal_id(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Request>()
{
  return cuttofo_skill_interfaces::action::builder::Init_ExecuteCucumberHold_GetResult_Request_goal_id();
}

}  // namespace cuttofo_skill_interfaces


namespace cuttofo_skill_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteCucumberHold_GetResult_Response_result
{
public:
  explicit Init_ExecuteCucumberHold_GetResult_Response_result(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response & msg)
  : msg_(msg)
  {}
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response result(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response::_result_type arg)
  {
    msg_.result = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response msg_;
};

class Init_ExecuteCucumberHold_GetResult_Response_status
{
public:
  Init_ExecuteCucumberHold_GetResult_Response_status()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteCucumberHold_GetResult_Response_result status(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response::_status_type arg)
  {
    msg_.status = std::move(arg);
    return Init_ExecuteCucumberHold_GetResult_Response_result(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_skill_interfaces::action::ExecuteCucumberHold_GetResult_Response>()
{
  return cuttofo_skill_interfaces::action::builder::Init_ExecuteCucumberHold_GetResult_Response_status();
}

}  // namespace cuttofo_skill_interfaces


namespace cuttofo_skill_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteCucumberHold_FeedbackMessage_feedback
{
public:
  explicit Init_ExecuteCucumberHold_FeedbackMessage_feedback(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage & msg)
  : msg_(msg)
  {}
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage feedback(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage::_feedback_type arg)
  {
    msg_.feedback = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage msg_;
};

class Init_ExecuteCucumberHold_FeedbackMessage_goal_id
{
public:
  Init_ExecuteCucumberHold_FeedbackMessage_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteCucumberHold_FeedbackMessage_feedback goal_id(::cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_ExecuteCucumberHold_FeedbackMessage_feedback(msg_);
  }

private:
  ::cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_skill_interfaces::action::ExecuteCucumberHold_FeedbackMessage>()
{
  return cuttofo_skill_interfaces::action::builder::Init_ExecuteCucumberHold_FeedbackMessage_goal_id();
}

}  // namespace cuttofo_skill_interfaces

#endif  // CUTTOFO_SKILL_INTERFACES__ACTION__DETAIL__EXECUTE_CUCUMBER_HOLD__BUILDER_HPP_
