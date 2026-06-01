// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_mid:msg/ObjectState.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__OBJECT_STATE__BUILDER_HPP_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__OBJECT_STATE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_mid/msg/detail/object_state__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_mid
{

namespace msg
{

namespace builder
{

class Init_ObjectState_processing_time_ms
{
public:
  explicit Init_ObjectState_processing_time_ms(::dexbot_interfaces_mid::msg::ObjectState & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_mid::msg::ObjectState processing_time_ms(::dexbot_interfaces_mid::msg::ObjectState::_processing_time_ms_type arg)
  {
    msg_.processing_time_ms = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObjectState msg_;
};

class Init_ObjectState_algorithm_version
{
public:
  explicit Init_ObjectState_algorithm_version(::dexbot_interfaces_mid::msg::ObjectState & msg)
  : msg_(msg)
  {}
  Init_ObjectState_processing_time_ms algorithm_version(::dexbot_interfaces_mid::msg::ObjectState::_algorithm_version_type arg)
  {
    msg_.algorithm_version = std::move(arg);
    return Init_ObjectState_processing_time_ms(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObjectState msg_;
};

class Init_ObjectState_contact_points
{
public:
  explicit Init_ObjectState_contact_points(::dexbot_interfaces_mid::msg::ObjectState & msg)
  : msg_(msg)
  {}
  Init_ObjectState_algorithm_version contact_points(::dexbot_interfaces_mid::msg::ObjectState::_contact_points_type arg)
  {
    msg_.contact_points = std::move(arg);
    return Init_ObjectState_algorithm_version(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObjectState msg_;
};

class Init_ObjectState_geometric_features
{
public:
  explicit Init_ObjectState_geometric_features(::dexbot_interfaces_mid::msg::ObjectState & msg)
  : msg_(msg)
  {}
  Init_ObjectState_contact_points geometric_features(::dexbot_interfaces_mid::msg::ObjectState::_geometric_features_type arg)
  {
    msg_.geometric_features = std::move(arg);
    return Init_ObjectState_contact_points(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObjectState msg_;
};

class Init_ObjectState_point_cloud_fragment
{
public:
  explicit Init_ObjectState_point_cloud_fragment(::dexbot_interfaces_mid::msg::ObjectState & msg)
  : msg_(msg)
  {}
  Init_ObjectState_geometric_features point_cloud_fragment(::dexbot_interfaces_mid::msg::ObjectState::_point_cloud_fragment_type arg)
  {
    msg_.point_cloud_fragment = std::move(arg);
    return Init_ObjectState_geometric_features(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObjectState msg_;
};

class Init_ObjectState_mask_image
{
public:
  explicit Init_ObjectState_mask_image(::dexbot_interfaces_mid::msg::ObjectState & msg)
  : msg_(msg)
  {}
  Init_ObjectState_point_cloud_fragment mask_image(::dexbot_interfaces_mid::msg::ObjectState::_mask_image_type arg)
  {
    msg_.mask_image = std::move(arg);
    return Init_ObjectState_point_cloud_fragment(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObjectState msg_;
};

class Init_ObjectState_principal_axis
{
public:
  explicit Init_ObjectState_principal_axis(::dexbot_interfaces_mid::msg::ObjectState & msg)
  : msg_(msg)
  {}
  Init_ObjectState_mask_image principal_axis(::dexbot_interfaces_mid::msg::ObjectState::_principal_axis_type arg)
  {
    msg_.principal_axis = std::move(arg);
    return Init_ObjectState_mask_image(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObjectState msg_;
};

class Init_ObjectState_pose
{
public:
  explicit Init_ObjectState_pose(::dexbot_interfaces_mid::msg::ObjectState & msg)
  : msg_(msg)
  {}
  Init_ObjectState_principal_axis pose(::dexbot_interfaces_mid::msg::ObjectState::_pose_type arg)
  {
    msg_.pose = std::move(arg);
    return Init_ObjectState_principal_axis(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObjectState msg_;
};

class Init_ObjectState_confidence
{
public:
  explicit Init_ObjectState_confidence(::dexbot_interfaces_mid::msg::ObjectState & msg)
  : msg_(msg)
  {}
  Init_ObjectState_pose confidence(::dexbot_interfaces_mid::msg::ObjectState::_confidence_type arg)
  {
    msg_.confidence = std::move(arg);
    return Init_ObjectState_pose(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObjectState msg_;
};

class Init_ObjectState_class_id
{
public:
  explicit Init_ObjectState_class_id(::dexbot_interfaces_mid::msg::ObjectState & msg)
  : msg_(msg)
  {}
  Init_ObjectState_confidence class_id(::dexbot_interfaces_mid::msg::ObjectState::_class_id_type arg)
  {
    msg_.class_id = std::move(arg);
    return Init_ObjectState_confidence(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObjectState msg_;
};

class Init_ObjectState_id
{
public:
  explicit Init_ObjectState_id(::dexbot_interfaces_mid::msg::ObjectState & msg)
  : msg_(msg)
  {}
  Init_ObjectState_class_id id(::dexbot_interfaces_mid::msg::ObjectState::_id_type arg)
  {
    msg_.id = std::move(arg);
    return Init_ObjectState_class_id(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObjectState msg_;
};

class Init_ObjectState_header
{
public:
  Init_ObjectState_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ObjectState_id header(::dexbot_interfaces_mid::msg::ObjectState::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_ObjectState_id(msg_);
  }

private:
  ::dexbot_interfaces_mid::msg::ObjectState msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_mid::msg::ObjectState>()
{
  return dexbot_interfaces_mid::msg::builder::Init_ObjectState_header();
}

}  // namespace dexbot_interfaces_mid

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__OBJECT_STATE__BUILDER_HPP_
