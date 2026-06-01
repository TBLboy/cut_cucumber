// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_tool:msg/PerceptionLatency.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_LATENCY__BUILDER_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_LATENCY__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_tool/msg/detail/perception_latency__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_tool
{

namespace msg
{

namespace builder
{

class Init_PerceptionLatency_frame_id
{
public:
  explicit Init_PerceptionLatency_frame_id(::dexbot_interfaces_tool::msg::PerceptionLatency & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_tool::msg::PerceptionLatency frame_id(::dexbot_interfaces_tool::msg::PerceptionLatency::_frame_id_type arg)
  {
    msg_.frame_id = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PerceptionLatency msg_;
};

class Init_PerceptionLatency_num_objects
{
public:
  explicit Init_PerceptionLatency_num_objects(::dexbot_interfaces_tool::msg::PerceptionLatency & msg)
  : msg_(msg)
  {}
  Init_PerceptionLatency_frame_id num_objects(::dexbot_interfaces_tool::msg::PerceptionLatency::_num_objects_type arg)
  {
    msg_.num_objects = std::move(arg);
    return Init_PerceptionLatency_frame_id(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PerceptionLatency msg_;
};

class Init_PerceptionLatency_latency_ms
{
public:
  explicit Init_PerceptionLatency_latency_ms(::dexbot_interfaces_tool::msg::PerceptionLatency & msg)
  : msg_(msg)
  {}
  Init_PerceptionLatency_num_objects latency_ms(::dexbot_interfaces_tool::msg::PerceptionLatency::_latency_ms_type arg)
  {
    msg_.latency_ms = std::move(arg);
    return Init_PerceptionLatency_num_objects(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PerceptionLatency msg_;
};

class Init_PerceptionLatency_perception_output_time_ns
{
public:
  explicit Init_PerceptionLatency_perception_output_time_ns(::dexbot_interfaces_tool::msg::PerceptionLatency & msg)
  : msg_(msg)
  {}
  Init_PerceptionLatency_latency_ms perception_output_time_ns(::dexbot_interfaces_tool::msg::PerceptionLatency::_perception_output_time_ns_type arg)
  {
    msg_.perception_output_time_ns = std::move(arg);
    return Init_PerceptionLatency_latency_ms(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PerceptionLatency msg_;
};

class Init_PerceptionLatency_image_capture_time_ns
{
public:
  explicit Init_PerceptionLatency_image_capture_time_ns(::dexbot_interfaces_tool::msg::PerceptionLatency & msg)
  : msg_(msg)
  {}
  Init_PerceptionLatency_perception_output_time_ns image_capture_time_ns(::dexbot_interfaces_tool::msg::PerceptionLatency::_image_capture_time_ns_type arg)
  {
    msg_.image_capture_time_ns = std::move(arg);
    return Init_PerceptionLatency_perception_output_time_ns(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PerceptionLatency msg_;
};

class Init_PerceptionLatency_header
{
public:
  Init_PerceptionLatency_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_PerceptionLatency_image_capture_time_ns header(::dexbot_interfaces_tool::msg::PerceptionLatency::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_PerceptionLatency_image_capture_time_ns(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::PerceptionLatency msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_tool::msg::PerceptionLatency>()
{
  return dexbot_interfaces_tool::msg::builder::Init_PerceptionLatency_header();
}

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__PERCEPTION_LATENCY__BUILDER_HPP_
