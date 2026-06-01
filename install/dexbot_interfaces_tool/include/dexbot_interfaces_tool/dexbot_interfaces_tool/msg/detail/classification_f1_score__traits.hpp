// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from dexbot_interfaces_tool:msg/ClassificationF1Score.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__CLASSIFICATION_F1_SCORE__TRAITS_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__CLASSIFICATION_F1_SCORE__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "dexbot_interfaces_tool/msg/detail/classification_f1_score__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"

namespace dexbot_interfaces_tool
{

namespace msg
{

inline void to_flow_style_yaml(
  const ClassificationF1Score & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: true_positives
  {
    out << "true_positives: ";
    rosidl_generator_traits::value_to_yaml(msg.true_positives, out);
    out << ", ";
  }

  // member: false_positives
  {
    out << "false_positives: ";
    rosidl_generator_traits::value_to_yaml(msg.false_positives, out);
    out << ", ";
  }

  // member: false_negatives
  {
    out << "false_negatives: ";
    rosidl_generator_traits::value_to_yaml(msg.false_negatives, out);
    out << ", ";
  }

  // member: precision
  {
    out << "precision: ";
    rosidl_generator_traits::value_to_yaml(msg.precision, out);
    out << ", ";
  }

  // member: recall
  {
    out << "recall: ";
    rosidl_generator_traits::value_to_yaml(msg.recall, out);
    out << ", ";
  }

  // member: f1_score
  {
    out << "f1_score: ";
    rosidl_generator_traits::value_to_yaml(msg.f1_score, out);
    out << ", ";
  }

  // member: fruit_class
  {
    out << "fruit_class: ";
    rosidl_generator_traits::value_to_yaml(msg.fruit_class, out);
    out << ", ";
  }

  // member: batch_id
  {
    out << "batch_id: ";
    rosidl_generator_traits::value_to_yaml(msg.batch_id, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ClassificationF1Score & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: header
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "header:\n";
    to_block_style_yaml(msg.header, out, indentation + 2);
  }

  // member: true_positives
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "true_positives: ";
    rosidl_generator_traits::value_to_yaml(msg.true_positives, out);
    out << "\n";
  }

  // member: false_positives
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "false_positives: ";
    rosidl_generator_traits::value_to_yaml(msg.false_positives, out);
    out << "\n";
  }

  // member: false_negatives
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "false_negatives: ";
    rosidl_generator_traits::value_to_yaml(msg.false_negatives, out);
    out << "\n";
  }

  // member: precision
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "precision: ";
    rosidl_generator_traits::value_to_yaml(msg.precision, out);
    out << "\n";
  }

  // member: recall
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "recall: ";
    rosidl_generator_traits::value_to_yaml(msg.recall, out);
    out << "\n";
  }

  // member: f1_score
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "f1_score: ";
    rosidl_generator_traits::value_to_yaml(msg.f1_score, out);
    out << "\n";
  }

  // member: fruit_class
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "fruit_class: ";
    rosidl_generator_traits::value_to_yaml(msg.fruit_class, out);
    out << "\n";
  }

  // member: batch_id
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "batch_id: ";
    rosidl_generator_traits::value_to_yaml(msg.batch_id, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ClassificationF1Score & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace msg

}  // namespace dexbot_interfaces_tool

namespace rosidl_generator_traits
{

[[deprecated("use dexbot_interfaces_tool::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const dexbot_interfaces_tool::msg::ClassificationF1Score & msg,
  std::ostream & out, size_t indentation = 0)
{
  dexbot_interfaces_tool::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use dexbot_interfaces_tool::msg::to_yaml() instead")]]
inline std::string to_yaml(const dexbot_interfaces_tool::msg::ClassificationF1Score & msg)
{
  return dexbot_interfaces_tool::msg::to_yaml(msg);
}

template<>
inline const char * data_type<dexbot_interfaces_tool::msg::ClassificationF1Score>()
{
  return "dexbot_interfaces_tool::msg::ClassificationF1Score";
}

template<>
inline const char * name<dexbot_interfaces_tool::msg::ClassificationF1Score>()
{
  return "dexbot_interfaces_tool/msg/ClassificationF1Score";
}

template<>
struct has_fixed_size<dexbot_interfaces_tool::msg::ClassificationF1Score>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<dexbot_interfaces_tool::msg::ClassificationF1Score>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<dexbot_interfaces_tool::msg::ClassificationF1Score>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__CLASSIFICATION_F1_SCORE__TRAITS_HPP_
