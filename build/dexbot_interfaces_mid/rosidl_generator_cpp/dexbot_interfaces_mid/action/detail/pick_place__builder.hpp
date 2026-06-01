// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_mid:action/PickPlace.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__ACTION__DETAIL__PICK_PLACE__BUILDER_HPP_
#define DEXBOT_INTERFACES_MID__ACTION__DETAIL__PICK_PLACE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_mid/action/detail/pick_place__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_mid
{

namespace action
{

namespace builder
{

class Init_PickPlace_Goal_speed_scaling
{
public:
  explicit Init_PickPlace_Goal_speed_scaling(::dexbot_interfaces_mid::action::PickPlace_Goal & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_mid::action::PickPlace_Goal speed_scaling(::dexbot_interfaces_mid::action::PickPlace_Goal::_speed_scaling_type arg)
  {
    msg_.speed_scaling = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_Goal msg_;
};

class Init_PickPlace_Goal_experiment_id
{
public:
  explicit Init_PickPlace_Goal_experiment_id(::dexbot_interfaces_mid::action::PickPlace_Goal & msg)
  : msg_(msg)
  {}
  Init_PickPlace_Goal_speed_scaling experiment_id(::dexbot_interfaces_mid::action::PickPlace_Goal::_experiment_id_type arg)
  {
    msg_.experiment_id = std::move(arg);
    return Init_PickPlace_Goal_speed_scaling(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_Goal msg_;
};

class Init_PickPlace_Goal_place_pose
{
public:
  explicit Init_PickPlace_Goal_place_pose(::dexbot_interfaces_mid::action::PickPlace_Goal & msg)
  : msg_(msg)
  {}
  Init_PickPlace_Goal_experiment_id place_pose(::dexbot_interfaces_mid::action::PickPlace_Goal::_place_pose_type arg)
  {
    msg_.place_pose = std::move(arg);
    return Init_PickPlace_Goal_experiment_id(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_Goal msg_;
};

class Init_PickPlace_Goal_grasp_candidate
{
public:
  explicit Init_PickPlace_Goal_grasp_candidate(::dexbot_interfaces_mid::action::PickPlace_Goal & msg)
  : msg_(msg)
  {}
  Init_PickPlace_Goal_place_pose grasp_candidate(::dexbot_interfaces_mid::action::PickPlace_Goal::_grasp_candidate_type arg)
  {
    msg_.grasp_candidate = std::move(arg);
    return Init_PickPlace_Goal_place_pose(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_Goal msg_;
};

class Init_PickPlace_Goal_header
{
public:
  Init_PickPlace_Goal_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_PickPlace_Goal_grasp_candidate header(::dexbot_interfaces_mid::action::PickPlace_Goal::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_PickPlace_Goal_grasp_candidate(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_Goal msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_mid::action::PickPlace_Goal>()
{
  return dexbot_interfaces_mid::action::builder::Init_PickPlace_Goal_header();
}

}  // namespace dexbot_interfaces_mid


namespace dexbot_interfaces_mid
{

namespace action
{

namespace builder
{

class Init_PickPlace_Result_message
{
public:
  explicit Init_PickPlace_Result_message(::dexbot_interfaces_mid::action::PickPlace_Result & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_mid::action::PickPlace_Result message(::dexbot_interfaces_mid::action::PickPlace_Result::_message_type arg)
  {
    msg_.message = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_Result msg_;
};

class Init_PickPlace_Result_metrics
{
public:
  explicit Init_PickPlace_Result_metrics(::dexbot_interfaces_mid::action::PickPlace_Result & msg)
  : msg_(msg)
  {}
  Init_PickPlace_Result_message metrics(::dexbot_interfaces_mid::action::PickPlace_Result::_metrics_type arg)
  {
    msg_.metrics = std::move(arg);
    return Init_PickPlace_Result_message(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_Result msg_;
};

class Init_PickPlace_Result_success
{
public:
  Init_PickPlace_Result_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_PickPlace_Result_metrics success(::dexbot_interfaces_mid::action::PickPlace_Result::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_PickPlace_Result_metrics(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_Result msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_mid::action::PickPlace_Result>()
{
  return dexbot_interfaces_mid::action::builder::Init_PickPlace_Result_success();
}

}  // namespace dexbot_interfaces_mid


namespace dexbot_interfaces_mid
{

namespace action
{

namespace builder
{

class Init_PickPlace_Feedback_current_force
{
public:
  explicit Init_PickPlace_Feedback_current_force(::dexbot_interfaces_mid::action::PickPlace_Feedback & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_mid::action::PickPlace_Feedback current_force(::dexbot_interfaces_mid::action::PickPlace_Feedback::_current_force_type arg)
  {
    msg_.current_force = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_Feedback msg_;
};

class Init_PickPlace_Feedback_progress
{
public:
  explicit Init_PickPlace_Feedback_progress(::dexbot_interfaces_mid::action::PickPlace_Feedback & msg)
  : msg_(msg)
  {}
  Init_PickPlace_Feedback_current_force progress(::dexbot_interfaces_mid::action::PickPlace_Feedback::_progress_type arg)
  {
    msg_.progress = std::move(arg);
    return Init_PickPlace_Feedback_current_force(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_Feedback msg_;
};

class Init_PickPlace_Feedback_current_phase
{
public:
  Init_PickPlace_Feedback_current_phase()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_PickPlace_Feedback_progress current_phase(::dexbot_interfaces_mid::action::PickPlace_Feedback::_current_phase_type arg)
  {
    msg_.current_phase = std::move(arg);
    return Init_PickPlace_Feedback_progress(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_Feedback msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_mid::action::PickPlace_Feedback>()
{
  return dexbot_interfaces_mid::action::builder::Init_PickPlace_Feedback_current_phase();
}

}  // namespace dexbot_interfaces_mid


namespace dexbot_interfaces_mid
{

namespace action
{

namespace builder
{

class Init_PickPlace_SendGoal_Request_goal
{
public:
  explicit Init_PickPlace_SendGoal_Request_goal(::dexbot_interfaces_mid::action::PickPlace_SendGoal_Request & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_mid::action::PickPlace_SendGoal_Request goal(::dexbot_interfaces_mid::action::PickPlace_SendGoal_Request::_goal_type arg)
  {
    msg_.goal = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_SendGoal_Request msg_;
};

class Init_PickPlace_SendGoal_Request_goal_id
{
public:
  Init_PickPlace_SendGoal_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_PickPlace_SendGoal_Request_goal goal_id(::dexbot_interfaces_mid::action::PickPlace_SendGoal_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_PickPlace_SendGoal_Request_goal(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_SendGoal_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_mid::action::PickPlace_SendGoal_Request>()
{
  return dexbot_interfaces_mid::action::builder::Init_PickPlace_SendGoal_Request_goal_id();
}

}  // namespace dexbot_interfaces_mid


namespace dexbot_interfaces_mid
{

namespace action
{

namespace builder
{

class Init_PickPlace_SendGoal_Response_stamp
{
public:
  explicit Init_PickPlace_SendGoal_Response_stamp(::dexbot_interfaces_mid::action::PickPlace_SendGoal_Response & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_mid::action::PickPlace_SendGoal_Response stamp(::dexbot_interfaces_mid::action::PickPlace_SendGoal_Response::_stamp_type arg)
  {
    msg_.stamp = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_SendGoal_Response msg_;
};

class Init_PickPlace_SendGoal_Response_accepted
{
public:
  Init_PickPlace_SendGoal_Response_accepted()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_PickPlace_SendGoal_Response_stamp accepted(::dexbot_interfaces_mid::action::PickPlace_SendGoal_Response::_accepted_type arg)
  {
    msg_.accepted = std::move(arg);
    return Init_PickPlace_SendGoal_Response_stamp(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_SendGoal_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_mid::action::PickPlace_SendGoal_Response>()
{
  return dexbot_interfaces_mid::action::builder::Init_PickPlace_SendGoal_Response_accepted();
}

}  // namespace dexbot_interfaces_mid


namespace dexbot_interfaces_mid
{

namespace action
{

namespace builder
{

class Init_PickPlace_GetResult_Request_goal_id
{
public:
  Init_PickPlace_GetResult_Request_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::dexbot_interfaces_mid::action::PickPlace_GetResult_Request goal_id(::dexbot_interfaces_mid::action::PickPlace_GetResult_Request::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_GetResult_Request msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_mid::action::PickPlace_GetResult_Request>()
{
  return dexbot_interfaces_mid::action::builder::Init_PickPlace_GetResult_Request_goal_id();
}

}  // namespace dexbot_interfaces_mid


namespace dexbot_interfaces_mid
{

namespace action
{

namespace builder
{

class Init_PickPlace_GetResult_Response_result
{
public:
  explicit Init_PickPlace_GetResult_Response_result(::dexbot_interfaces_mid::action::PickPlace_GetResult_Response & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_mid::action::PickPlace_GetResult_Response result(::dexbot_interfaces_mid::action::PickPlace_GetResult_Response::_result_type arg)
  {
    msg_.result = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_GetResult_Response msg_;
};

class Init_PickPlace_GetResult_Response_status
{
public:
  Init_PickPlace_GetResult_Response_status()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_PickPlace_GetResult_Response_result status(::dexbot_interfaces_mid::action::PickPlace_GetResult_Response::_status_type arg)
  {
    msg_.status = std::move(arg);
    return Init_PickPlace_GetResult_Response_result(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_GetResult_Response msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_mid::action::PickPlace_GetResult_Response>()
{
  return dexbot_interfaces_mid::action::builder::Init_PickPlace_GetResult_Response_status();
}

}  // namespace dexbot_interfaces_mid


namespace dexbot_interfaces_mid
{

namespace action
{

namespace builder
{

class Init_PickPlace_FeedbackMessage_feedback
{
public:
  explicit Init_PickPlace_FeedbackMessage_feedback(::dexbot_interfaces_mid::action::PickPlace_FeedbackMessage & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_mid::action::PickPlace_FeedbackMessage feedback(::dexbot_interfaces_mid::action::PickPlace_FeedbackMessage::_feedback_type arg)
  {
    msg_.feedback = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_FeedbackMessage msg_;
};

class Init_PickPlace_FeedbackMessage_goal_id
{
public:
  Init_PickPlace_FeedbackMessage_goal_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_PickPlace_FeedbackMessage_feedback goal_id(::dexbot_interfaces_mid::action::PickPlace_FeedbackMessage::_goal_id_type arg)
  {
    msg_.goal_id = std::move(arg);
    return Init_PickPlace_FeedbackMessage_feedback(msg_);
  }

private:
  ::dexbot_interfaces_mid::action::PickPlace_FeedbackMessage msg_;
};

}  // namespace builder

}  // namespace action

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_mid::action::PickPlace_FeedbackMessage>()
{
  return dexbot_interfaces_mid::action::builder::Init_PickPlace_FeedbackMessage_goal_id();
}

}  // namespace dexbot_interfaces_mid

#endif  // DEXBOT_INTERFACES_MID__ACTION__DETAIL__PICK_PLACE__BUILDER_HPP_
