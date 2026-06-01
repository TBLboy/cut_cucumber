// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_tool:msg/ClassificationF1Score.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_TOOL__MSG__DETAIL__CLASSIFICATION_F1_SCORE__STRUCT_HPP_
#define DEXBOT_INTERFACES_TOOL__MSG__DETAIL__CLASSIFICATION_F1_SCORE__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_tool__msg__ClassificationF1Score __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_tool__msg__ClassificationF1Score __declspec(deprecated)
#endif

namespace dexbot_interfaces_tool
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct ClassificationF1Score_
{
  using Type = ClassificationF1Score_<ContainerAllocator>;

  explicit ClassificationF1Score_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->true_positives = 0l;
      this->false_positives = 0l;
      this->false_negatives = 0l;
      this->precision = 0.0;
      this->recall = 0.0;
      this->f1_score = 0.0;
      this->fruit_class = "";
      this->batch_id = "";
    }
  }

  explicit ClassificationF1Score_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    fruit_class(_alloc),
    batch_id(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->true_positives = 0l;
      this->false_positives = 0l;
      this->false_negatives = 0l;
      this->precision = 0.0;
      this->recall = 0.0;
      this->f1_score = 0.0;
      this->fruit_class = "";
      this->batch_id = "";
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _true_positives_type =
    int32_t;
  _true_positives_type true_positives;
  using _false_positives_type =
    int32_t;
  _false_positives_type false_positives;
  using _false_negatives_type =
    int32_t;
  _false_negatives_type false_negatives;
  using _precision_type =
    double;
  _precision_type precision;
  using _recall_type =
    double;
  _recall_type recall;
  using _f1_score_type =
    double;
  _f1_score_type f1_score;
  using _fruit_class_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _fruit_class_type fruit_class;
  using _batch_id_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _batch_id_type batch_id;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__true_positives(
    const int32_t & _arg)
  {
    this->true_positives = _arg;
    return *this;
  }
  Type & set__false_positives(
    const int32_t & _arg)
  {
    this->false_positives = _arg;
    return *this;
  }
  Type & set__false_negatives(
    const int32_t & _arg)
  {
    this->false_negatives = _arg;
    return *this;
  }
  Type & set__precision(
    const double & _arg)
  {
    this->precision = _arg;
    return *this;
  }
  Type & set__recall(
    const double & _arg)
  {
    this->recall = _arg;
    return *this;
  }
  Type & set__f1_score(
    const double & _arg)
  {
    this->f1_score = _arg;
    return *this;
  }
  Type & set__fruit_class(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->fruit_class = _arg;
    return *this;
  }
  Type & set__batch_id(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->batch_id = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_tool::msg::ClassificationF1Score_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_tool::msg::ClassificationF1Score_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::ClassificationF1Score_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_tool::msg::ClassificationF1Score_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::ClassificationF1Score_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::ClassificationF1Score_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_tool::msg::ClassificationF1Score_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_tool::msg::ClassificationF1Score_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::ClassificationF1Score_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_tool::msg::ClassificationF1Score_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_tool__msg__ClassificationF1Score
    std::shared_ptr<dexbot_interfaces_tool::msg::ClassificationF1Score_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_tool__msg__ClassificationF1Score
    std::shared_ptr<dexbot_interfaces_tool::msg::ClassificationF1Score_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const ClassificationF1Score_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->true_positives != other.true_positives) {
      return false;
    }
    if (this->false_positives != other.false_positives) {
      return false;
    }
    if (this->false_negatives != other.false_negatives) {
      return false;
    }
    if (this->precision != other.precision) {
      return false;
    }
    if (this->recall != other.recall) {
      return false;
    }
    if (this->f1_score != other.f1_score) {
      return false;
    }
    if (this->fruit_class != other.fruit_class) {
      return false;
    }
    if (this->batch_id != other.batch_id) {
      return false;
    }
    return true;
  }
  bool operator!=(const ClassificationF1Score_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct ClassificationF1Score_

// alias to use template instance with default allocator
using ClassificationF1Score =
  dexbot_interfaces_tool::msg::ClassificationF1Score_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace dexbot_interfaces_tool

#endif  // DEXBOT_INTERFACES_TOOL__MSG__DETAIL__CLASSIFICATION_F1_SCORE__STRUCT_HPP_
