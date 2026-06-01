// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_mid:msg/GraspCandidate.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_CANDIDATE__BUILDER_HPP_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_CANDIDATE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_mid/msg/detail/grasp_candidate__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_mid
{

namespace msg
{

namespace builder
{

class Init_GraspCandidate_quality_score
{
public:
  explicit Init_GraspCandidate_quality_score(::dexbot_interfaces_mid::msg::GraspCandidate & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_mid::msg::GraspCandidate quality_score(::dexbot_interfaces_mid::msg::GraspCandidate::_quality_score_type arg)
  {
    msg_.quality_score = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspCandidate msg_;
};

class Init_GraspCandidate_template_id
{
public:
  explicit Init_GraspCandidate_template_id(::dexbot_interfaces_mid::msg::GraspCandidate & msg)
  : msg_(msg)
  {}
  Init_GraspCandidate_quality_score template_id(::dexbot_interfaces_mid::msg::GraspCandidate::_template_id_type arg)
  {
    msg_.template_id = std::move(arg);
    return Init_GraspCandidate_quality_score(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspCandidate msg_;
};

class Init_GraspCandidate_contact_points
{
public:
  explicit Init_GraspCandidate_contact_points(::dexbot_interfaces_mid::msg::GraspCandidate & msg)
  : msg_(msg)
  {}
  Init_GraspCandidate_template_id contact_points(::dexbot_interfaces_mid::msg::GraspCandidate::_contact_points_type arg)
  {
    msg_.contact_points = std::move(arg);
    return Init_GraspCandidate_template_id(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspCandidate msg_;
};

class Init_GraspCandidate_damping
{
public:
  explicit Init_GraspCandidate_damping(::dexbot_interfaces_mid::msg::GraspCandidate & msg)
  : msg_(msg)
  {}
  Init_GraspCandidate_contact_points damping(::dexbot_interfaces_mid::msg::GraspCandidate::_damping_type arg)
  {
    msg_.damping = std::move(arg);
    return Init_GraspCandidate_contact_points(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspCandidate msg_;
};

class Init_GraspCandidate_stiffness
{
public:
  explicit Init_GraspCandidate_stiffness(::dexbot_interfaces_mid::msg::GraspCandidate & msg)
  : msg_(msg)
  {}
  Init_GraspCandidate_damping stiffness(::dexbot_interfaces_mid::msg::GraspCandidate::_stiffness_type arg)
  {
    msg_.stiffness = std::move(arg);
    return Init_GraspCandidate_damping(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspCandidate msg_;
};

class Init_GraspCandidate_gripper_width
{
public:
  explicit Init_GraspCandidate_gripper_width(::dexbot_interfaces_mid::msg::GraspCandidate & msg)
  : msg_(msg)
  {}
  Init_GraspCandidate_stiffness gripper_width(::dexbot_interfaces_mid::msg::GraspCandidate::_gripper_width_type arg)
  {
    msg_.gripper_width = std::move(arg);
    return Init_GraspCandidate_stiffness(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspCandidate msg_;
};

class Init_GraspCandidate_force_threshold
{
public:
  explicit Init_GraspCandidate_force_threshold(::dexbot_interfaces_mid::msg::GraspCandidate & msg)
  : msg_(msg)
  {}
  Init_GraspCandidate_gripper_width force_threshold(::dexbot_interfaces_mid::msg::GraspCandidate::_force_threshold_type arg)
  {
    msg_.force_threshold = std::move(arg);
    return Init_GraspCandidate_gripper_width(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspCandidate msg_;
};

class Init_GraspCandidate_retreat_vector
{
public:
  explicit Init_GraspCandidate_retreat_vector(::dexbot_interfaces_mid::msg::GraspCandidate & msg)
  : msg_(msg)
  {}
  Init_GraspCandidate_force_threshold retreat_vector(::dexbot_interfaces_mid::msg::GraspCandidate::_retreat_vector_type arg)
  {
    msg_.retreat_vector = std::move(arg);
    return Init_GraspCandidate_force_threshold(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspCandidate msg_;
};

class Init_GraspCandidate_approach_vector
{
public:
  explicit Init_GraspCandidate_approach_vector(::dexbot_interfaces_mid::msg::GraspCandidate & msg)
  : msg_(msg)
  {}
  Init_GraspCandidate_retreat_vector approach_vector(::dexbot_interfaces_mid::msg::GraspCandidate::_approach_vector_type arg)
  {
    msg_.approach_vector = std::move(arg);
    return Init_GraspCandidate_retreat_vector(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspCandidate msg_;
};

class Init_GraspCandidate_grasp_pose
{
public:
  explicit Init_GraspCandidate_grasp_pose(::dexbot_interfaces_mid::msg::GraspCandidate & msg)
  : msg_(msg)
  {}
  Init_GraspCandidate_approach_vector grasp_pose(::dexbot_interfaces_mid::msg::GraspCandidate::_grasp_pose_type arg)
  {
    msg_.grasp_pose = std::move(arg);
    return Init_GraspCandidate_approach_vector(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspCandidate msg_;
};

class Init_GraspCandidate_header
{
public:
  Init_GraspCandidate_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_GraspCandidate_grasp_pose header(::dexbot_interfaces_mid::msg::GraspCandidate::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_GraspCandidate_grasp_pose(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::GraspCandidate msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_mid::msg::GraspCandidate>()
{
  return dexbot_interfaces_mid::msg::builder::Init_GraspCandidate_header();
}

}  // namespace dexbot_interfaces_mid

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__GRASP_CANDIDATE__BUILDER_HPP_
