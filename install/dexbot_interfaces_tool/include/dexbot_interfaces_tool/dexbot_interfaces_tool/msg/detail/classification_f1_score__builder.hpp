// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from dexbot_interfaces_tool:msg/ClassificationF1Score.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__CLASSIFICATION_F1_SCORE__BUILDER_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__CLASSIFICATION_F1_SCORE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "dexbot_interfaces_tool/msg/detail/classification_f1_score__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace dexbot_interfaces_tool
{

namespace msg
{

namespace builder
{

class Init_ClassificationF1Score_batch_id
{
public:
  explicit Init_ClassificationF1Score_batch_id(::dexbot_interfaces_tool::msg::ClassificationF1Score & msg)
  : msg_(msg)
  {}
  ::dexbot_interfaces_tool::msg::ClassificationF1Score batch_id(::dexbot_interfaces_tool::msg::ClassificationF1Score::_batch_id_type arg)
  {
    msg_.batch_id = std::move(arg);
    return std::move(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::ClassificationF1Score msg_;
};

class Init_ClassificationF1Score_fruit_class
{
public:
  explicit Init_ClassificationF1Score_fruit_class(::dexbot_interfaces_tool::msg::ClassificationF1Score & msg)
  : msg_(msg)
  {}
  Init_ClassificationF1Score_batch_id fruit_class(::dexbot_interfaces_tool::msg::ClassificationF1Score::_fruit_class_type arg)
  {
    msg_.fruit_class = std::move(arg);
    return Init_ClassificationF1Score_batch_id(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::ClassificationF1Score msg_;
};

class Init_ClassificationF1Score_f1_score
{
public:
  explicit Init_ClassificationF1Score_f1_score(::dexbot_interfaces_tool::msg::ClassificationF1Score & msg)
  : msg_(msg)
  {}
  Init_ClassificationF1Score_fruit_class f1_score(::dexbot_interfaces_tool::msg::ClassificationF1Score::_f1_score_type arg)
  {
    msg_.f1_score = std::move(arg);
    return Init_ClassificationF1Score_fruit_class(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::ClassificationF1Score msg_;
};

class Init_ClassificationF1Score_recall
{
public:
  explicit Init_ClassificationF1Score_recall(::dexbot_interfaces_tool::msg::ClassificationF1Score & msg)
  : msg_(msg)
  {}
  Init_ClassificationF1Score_f1_score recall(::dexbot_interfaces_tool::msg::ClassificationF1Score::_recall_type arg)
  {
    msg_.recall = std::move(arg);
    return Init_ClassificationF1Score_f1_score(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::ClassificationF1Score msg_;
};

class Init_ClassificationF1Score_precision
{
public:
  explicit Init_ClassificationF1Score_precision(::dexbot_interfaces_tool::msg::ClassificationF1Score & msg)
  : msg_(msg)
  {}
  Init_ClassificationF1Score_recall precision(::dexbot_interfaces_tool::msg::ClassificationF1Score::_precision_type arg)
  {
    msg_.precision = std::move(arg);
    return Init_ClassificationF1Score_recall(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::ClassificationF1Score msg_;
};

class Init_ClassificationF1Score_false_negatives
{
public:
  explicit Init_ClassificationF1Score_false_negatives(::dexbot_interfaces_tool::msg::ClassificationF1Score & msg)
  : msg_(msg)
  {}
  Init_ClassificationF1Score_precision false_negatives(::dexbot_interfaces_tool::msg::ClassificationF1Score::_false_negatives_type arg)
  {
    msg_.false_negatives = std::move(arg);
    return Init_ClassificationF1Score_precision(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::ClassificationF1Score msg_;
};

class Init_ClassificationF1Score_false_positives
{
public:
  explicit Init_ClassificationF1Score_false_positives(::dexbot_interfaces_tool::msg::ClassificationF1Score & msg)
  : msg_(msg)
  {}
  Init_ClassificationF1Score_false_negatives false_positives(::dexbot_interfaces_tool::msg::ClassificationF1Score::_false_positives_type arg)
  {
    msg_.false_positives = std::move(arg);
    return Init_ClassificationF1Score_false_negatives(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::ClassificationF1Score msg_;
};

class Init_ClassificationF1Score_true_positives
{
public:
  explicit Init_ClassificationF1Score_true_positives(::dexbot_interfaces_tool::msg::ClassificationF1Score & msg)
  : msg_(msg)
  {}
  Init_ClassificationF1Score_false_positives true_positives(::dexbot_interfaces_tool::msg::ClassificationF1Score::_true_positives_type arg)
  {
    msg_.true_positives = std::move(arg);
    return Init_ClassificationF1Score_false_positives(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::ClassificationF1Score msg_;
};

class Init_ClassificationF1Score_header
{
public:
  Init_ClassificationF1Score_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ClassificationF1Score_true_positives header(::dexbot_interfaces_tool::msg::ClassificationF1Score::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_ClassificationF1Score_true_positives(msg_);
  }

private:
  ::dexbot_interfaces_tool::msg::ClassificationF1Score msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::dexbot_interfaces_tool::msg::ClassificationF1Score>()
{
  return dexbot_interfaces_tool::msg::builder::Init_ClassificationF1Score_header();
}

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__CLASSIFICATION_F1_SCORE__BUILDER_HPP_
