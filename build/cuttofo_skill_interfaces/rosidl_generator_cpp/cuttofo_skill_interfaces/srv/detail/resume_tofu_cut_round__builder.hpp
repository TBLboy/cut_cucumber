// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from cuttofo_skill_interfaces:srv/ResumeTofuCutRound.idl
// generated code does not contain a copyright notice

#ifndef CUTTOFO_SKILL_INTERFACES__SRV__DETAIL__RESUME_TOFU_CUT_ROUND__BUILDER_HPP_
#define CUTTOFO_SKILL_INTERFACES__SRV__DETAIL__RESUME_TOFU_CUT_ROUND__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "cuttofo_skill_interfaces/srv/detail/resume_tofu_cut_round__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace cuttofo_skill_interfaces
{

namespace srv
{

namespace builder
{

class Init_ResumeTofuCutRound_Request_round_index
{
public:
  Init_ResumeTofuCutRound_Request_round_index()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Request round_index(::cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Request::_round_index_type arg)
  {
    msg_.round_index = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Request>()
{
  return cuttofo_skill_interfaces::srv::builder::Init_ResumeTofuCutRound_Request_round_index();
}

}  // namespace cuttofo_skill_interfaces


namespace cuttofo_skill_interfaces
{

namespace srv
{

namespace builder
{

class Init_ResumeTofuCutRound_Response_message
{
public:
  explicit Init_ResumeTofuCutRound_Response_message(::cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Response & msg)
  : msg_(msg)
  {}
  ::cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Response message(::cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Response::_message_type arg)
  {
    msg_.message = std::move(arg);
    return std::move(msg_);
  }

private:
  ::cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Response msg_;
};

class Init_ResumeTofuCutRound_Response_accepted
{
public:
  Init_ResumeTofuCutRound_Response_accepted()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ResumeTofuCutRound_Response_message accepted(::cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Response::_accepted_type arg)
  {
    msg_.accepted = std::move(arg);
    return Init_ResumeTofuCutRound_Response_message(msg_);
  }

private:
  ::cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::cuttofo_skill_interfaces::srv::ResumeTofuCutRound_Response>()
{
  return cuttofo_skill_interfaces::srv::builder::Init_ResumeTofuCutRound_Response_accepted();
}

}  // namespace cuttofo_skill_interfaces

#endif  // CUTTOFO_SKILL_INTERFACES__SRV__DETAIL__RESUME_TOFU_CUT_ROUND__BUILDER_HPP_
