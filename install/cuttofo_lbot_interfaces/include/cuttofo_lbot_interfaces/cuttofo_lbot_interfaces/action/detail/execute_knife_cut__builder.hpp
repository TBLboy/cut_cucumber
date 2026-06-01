// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from cuttofo_lbot_interfaces:action/ExecuteKnifeCut.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__EXECUTE_KNIFE_CUT__BUILDER_HPP_
#define CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__EXECUTE_KNIFE_CUT__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "cuttofo_lbot_interfaces/action/detail/execute_knife_cut__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace cuttofo_lbot_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteKnifeCut_Goal_phase_name
{
public:
  Init_ExecuteKnifeCut_Goal_phase_name()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Goal phase_name(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Goal::_phase_name_type arg)
  {
    msg_.phase_name = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Goal msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Goal>()
{
  return cuttofo_lbot_interfaces::action::builder::Init_ExecuteKnifeCut_Goal_phase_name();
}

}  // namespace cuttofo_lbot_interfaces


namespace cuttofo_lbot_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteKnifeCut_Result_elapsed_s
{
public:
  explicit Init_ExecuteKnifeCut_Result_elapsed_s(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result & msg)
  : msg_(msg)
  {}
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result elapsed_s(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result::_elapsed_s_type arg)
  {
    msg_.elapsed_s = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result msg_;
};

class Init_ExecuteKnifeCut_Result_executed_waypoints
{
public:
  explicit Init_ExecuteKnifeCut_Result_executed_waypoints(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result & msg)
  : msg_(msg)
  {}
  Init_ExecuteKnifeCut_Result_elapsed_s executed_waypoints(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result::_executed_waypoints_type arg)
  {
    msg_.executed_waypoints = std::move(arg);
    return Init_ExecuteKnifeCut_Result_elapsed_s(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result msg_;
};

class Init_ExecuteKnifeCut_Result_message
{
public:
  explicit Init_ExecuteKnifeCut_Result_message(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result & msg)
  : msg_(msg)
  {}
  Init_ExecuteKnifeCut_Result_executed_waypoints message(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result::_message_type arg)
  {
    msg_.message = std::move(arg);
    return Init_ExecuteKnifeCut_Result_executed_waypoints(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result msg_;
};

class Init_ExecuteKnifeCut_Result_success
{
public:
  Init_ExecuteKnifeCut_Result_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteKnifeCut_Result_message success(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_ExecuteKnifeCut_Result_message(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Result>()
{
  return cuttofo_lbot_interfaces::action::builder::Init_ExecuteKnifeCut_Result_success();
}

}  // namespace cuttofo_lbot_interfaces


namespace cuttofo_lbot_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteKnifeCut_Feedback_waypoint_count
{
public:
  explicit Init_ExecuteKnifeCut_Feedback_waypoint_count(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback & msg)
  : msg_(msg)
  {}
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback waypoint_count(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback::_waypoint_count_type arg)
  {
    msg_.waypoint_count = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback msg_;
};

class Init_ExecuteKnifeCut_Feedback_waypoint_index
{
public:
  explicit Init_ExecuteKnifeCut_Feedback_waypoint_index(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback & msg)
  : msg_(msg)
  {}
  Init_ExecuteKnifeCut_Feedback_waypoint_count waypoint_index(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback::_waypoint_index_type arg)
  {
    msg_.waypoint_index = std::move(arg);
    return Init_ExecuteKnifeCut_Feedback_waypoint_count(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback msg_;
};

class Init_ExecuteKnifeCut_Feedback_progress
{
public:
  explicit Init_ExecuteKnifeCut_Feedback_progress(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback & msg)
  : msg_(msg)
  {}
  Init_ExecuteKnifeCut_Feedback_waypoint_index progress(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback::_progress_type arg)
  {
    msg_.progress = std::move(arg);
    return Init_ExecuteKnifeCut_Feedback_waypoint_index(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback msg_;
};

class Init_ExecuteKnifeCut_Feedback_current_phase
{
public:
  Init_ExecuteKnifeCut_Feedback_current_phase()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteKnifeCut_Feedback_progress current_phase(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback::_current_phase_type arg)
  {
    msg_.current_phase = std::move(arg);
    return Init_ExecuteKnifeCut_Feedback_progress(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_Feedback>()
{
  return cuttofo_lbot_interfaces::action::builder::Init_ExecuteKnifeCut_Feedback_current_phase();
}

}  // namespace cuttofo_lbot_interfaces


namespace cuttofo_lbot_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteKnifeCut_SendGoal_Request_goal
{
public:
  explicit Init_ExecuteKnifeCut_SendGoal_Request_goal(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Request & msg)
  : msg_(msg)
  {}
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Request goal(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Request::_goal_type arg)
  {
    msg_.goal = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Request msg_;
};

class Init_ExecuteKnifeCut_SendGoal_Request_goal_id
{
public:
  Init_ExecuteKnifeCut_SendGoal_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteKnifeCut_SendGoal_Request_goal goal_id(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_ExecuteKnifeCut_SendGoal_Request_goal(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Request>()
{
  return cuttofo_lbot_interfaces::action::builder::Init_ExecuteKnifeCut_SendGoal_Request_goal_id();
}

}  // namespace cuttofo_lbot_interfaces


namespace cuttofo_lbot_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteKnifeCut_SendGoal_Response_stamp
{
public:
  explicit Init_ExecuteKnifeCut_SendGoal_Response_stamp(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Response & msg)
  : msg_(msg)
  {}
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Response stamp(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Response::_stamp_type arg)
  {
    msg_.stamp = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Response msg_;
};

class Init_ExecuteKnifeCut_SendGoal_Response_accepted
{
public:
  Init_ExecuteKnifeCut_SendGoal_Response_accepted()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteKnifeCut_SendGoal_Response_stamp accepted(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Response::_accepted_type arg)
  {
    msg_.accepted = std::move(arg);
    return Init_ExecuteKnifeCut_SendGoal_Response_stamp(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_SendGoal_Response>()
{
  return cuttofo_lbot_interfaces::action::builder::Init_ExecuteKnifeCut_SendGoal_Response_accepted();
}

}  // namespace cuttofo_lbot_interfaces


namespace cuttofo_lbot_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteKnifeCut_GetResult_Request_goal_id
{
public:
  Init_ExecuteKnifeCut_GetResult_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Request goal_id(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Request>()
{
  return cuttofo_lbot_interfaces::action::builder::Init_ExecuteKnifeCut_GetResult_Request_goal_id();
}

}  // namespace cuttofo_lbot_interfaces


namespace cuttofo_lbot_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteKnifeCut_GetResult_Response_result
{
public:
  explicit Init_ExecuteKnifeCut_GetResult_Response_result(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Response & msg)
  : msg_(msg)
  {}
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Response result(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Response::_result_type arg)
  {
    msg_.result = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Response msg_;
};

class Init_ExecuteKnifeCut_GetResult_Response_status
{
public:
  Init_ExecuteKnifeCut_GetResult_Response_status()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteKnifeCut_GetResult_Response_result status(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Response::_status_type arg)
  {
    msg_.status = std::move(arg);
    return Init_ExecuteKnifeCut_GetResult_Response_result(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_GetResult_Response>()
{
  return cuttofo_lbot_interfaces::action::builder::Init_ExecuteKnifeCut_GetResult_Response_status();
}

}  // namespace cuttofo_lbot_interfaces


namespace cuttofo_lbot_interfaces
{

namespace action
{

namespace builder
{

class Init_ExecuteKnifeCut_FeedbackMessage_feedback
{
public:
  explicit Init_ExecuteKnifeCut_FeedbackMessage_feedback(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_FeedbackMessage & msg)
  : msg_(msg)
  {}
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_FeedbackMessage feedback(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_FeedbackMessage::_feedback_type arg)
  {
    msg_.feedback = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_FeedbackMessage msg_;
};

class Init_ExecuteKnifeCut_FeedbackMessage_goal_id
{
public:
  Init_ExecuteKnifeCut_FeedbackMessage_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ExecuteKnifeCut_FeedbackMessage_feedback goal_id(::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_FeedbackMessage::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_ExecuteKnifeCut_FeedbackMessage_feedback(msg_);
  }

private:
  ::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_FeedbackMessage msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_lbot_interfaces::action::ExecuteKnifeCut_FeedbackMessage>()
{
  return cuttofo_lbot_interfaces::action::builder::Init_ExecuteKnifeCut_FeedbackMessage_goal_id();
}

}  // namespace cuttofo_lbot_interfaces

#endif  // CUTTOFO_LBOT_INTERFACES__ACTION__DETAIL__EXECUTE_KNIFE_CUT__BUILDER_HPP_
