// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_low:srv/HandGetSnapshot.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_GET_SNAPSHOT__STRUCT_HPP_
#define DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_GET_SNAPSHOT__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_low__srv__HandGetSnapshot_Request __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_low__srv__HandGetSnapshot_Request __declspec(deprecated)
#endif

namespace dexbot_interfaces_low
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct HandGetSnapshot_Request_
{
  using Type = HandGetSnapshot_Request_<ContainerAllocator>;

  explicit HandGetSnapshot_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->structure_needs_at_least_one_member = 0;
    }
  }

  explicit HandGetSnapshot_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_alloc;
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->structure_needs_at_least_one_member = 0;
    }
  }

  // field types and members
  using _structure_needs_at_least_one_member_type =
    uint8_t;
  _structure_needs_at_least_one_member_type structure_needs_at_least_one_member;


  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_low::srv::HandGetSnapshot_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_low::srv::HandGetSnapshot_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::HandGetSnapshot_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::HandGetSnapshot_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::HandGetSnapshot_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::HandGetSnapshot_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::HandGetSnapshot_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::HandGetSnapshot_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::HandGetSnapshot_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::HandGetSnapshot_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_low__srv__HandGetSnapshot_Request
    std::shared_ptr<dexbot_interfaces_low::srv::HandGetSnapshot_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_low__srv__HandGetSnapshot_Request
    std::shared_ptr<dexbot_interfaces_low::srv::HandGetSnapshot_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const HandGetSnapshot_Request_ & other) const
  {
    if (this->structure_needs_at_least_one_member != other.structure_needs_at_least_one_member) {
      return false;
    }
    return true;
  }
  bool operator!=(const HandGetSnapshot_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct HandGetSnapshot_Request_

// alias to use template instance with default allocator
using HandGetSnapshot_Request =
  dexbot_interfaces_low::srv::HandGetSnapshot_Request_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace dexbot_interfaces_low


#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_low__srv__HandGetSnapshot_Response __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_low__srv__HandGetSnapshot_Response __declspec(deprecated)
#endif

namespace dexbot_interfaces_low
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct HandGetSnapshot_Response_
{
  using Type = HandGetSnapshot_Response_<ContainerAllocator>;

  explicit HandGetSnapshot_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->message = "";
      this->timestamp = 0.0;
      this->model = "";
      this->side = "";
      this->force_rows = 0ul;
      this->force_cols = 0ul;
    }
  }

  explicit HandGetSnapshot_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : message(_alloc),
    model(_alloc),
    side(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->message = "";
      this->timestamp = 0.0;
      this->model = "";
      this->side = "";
      this->force_rows = 0ul;
      this->force_cols = 0ul;
    }
  }

  // field types and members
  using _success_type =
    bool;
  _success_type success;
  using _message_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _message_type message;
  using _timestamp_type =
    double;
  _timestamp_type timestamp;
  using _model_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _model_type model;
  using _side_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _side_type side;
  using _angle_pct_type =
    std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>>;
  _angle_pct_type angle_pct;
  using _angle_u8_type =
    std::vector<uint8_t, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<uint8_t>>;
  _angle_u8_type angle_u8;
  using _speed_pct_type =
    std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>>;
  _speed_pct_type speed_pct;
  using _speed_u8_type =
    std::vector<uint8_t, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<uint8_t>>;
  _speed_u8_type speed_u8;
  using _torque_pct_type =
    std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>>;
  _torque_pct_type torque_pct;
  using _torque_u8_type =
    std::vector<uint8_t, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<uint8_t>>;
  _torque_u8_type torque_u8;
  using _force_rows_type =
    uint32_t;
  _force_rows_type force_rows;
  using _force_cols_type =
    uint32_t;
  _force_cols_type force_cols;
  using _force_thumb_u8_type =
    std::vector<uint8_t, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<uint8_t>>;
  _force_thumb_u8_type force_thumb_u8;
  using _force_index_u8_type =
    std::vector<uint8_t, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<uint8_t>>;
  _force_index_u8_type force_index_u8;
  using _force_middle_u8_type =
    std::vector<uint8_t, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<uint8_t>>;
  _force_middle_u8_type force_middle_u8;
  using _force_ring_u8_type =
    std::vector<uint8_t, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<uint8_t>>;
  _force_ring_u8_type force_ring_u8;
  using _force_pinky_u8_type =
    std::vector<uint8_t, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<uint8_t>>;
  _force_pinky_u8_type force_pinky_u8;

  // setters for named parameter idiom
  Type & set__success(
    const bool & _arg)
  {
    this->success = _arg;
    return *this;
  }
  Type & set__message(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->message = _arg;
    return *this;
  }
  Type & set__timestamp(
    const double & _arg)
  {
    this->timestamp = _arg;
    return *this;
  }
  Type & set__model(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->model = _arg;
    return *this;
  }
  Type & set__side(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->side = _arg;
    return *this;
  }
  Type & set__angle_pct(
    const std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>> & _arg)
  {
    this->angle_pct = _arg;
    return *this;
  }
  Type & set__angle_u8(
    const std::vector<uint8_t, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<uint8_t>> & _arg)
  {
    this->angle_u8 = _arg;
    return *this;
  }
  Type & set__speed_pct(
    const std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>> & _arg)
  {
    this->speed_pct = _arg;
    return *this;
  }
  Type & set__speed_u8(
    const std::vector<uint8_t, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<uint8_t>> & _arg)
  {
    this->speed_u8 = _arg;
    return *this;
  }
  Type & set__torque_pct(
    const std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>> & _arg)
  {
    this->torque_pct = _arg;
    return *this;
  }
  Type & set__torque_u8(
    const std::vector<uint8_t, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<uint8_t>> & _arg)
  {
    this->torque_u8 = _arg;
    return *this;
  }
  Type & set__force_rows(
    const uint32_t & _arg)
  {
    this->force_rows = _arg;
    return *this;
  }
  Type & set__force_cols(
    const uint32_t & _arg)
  {
    this->force_cols = _arg;
    return *this;
  }
  Type & set__force_thumb_u8(
    const std::vector<uint8_t, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<uint8_t>> & _arg)
  {
    this->force_thumb_u8 = _arg;
    return *this;
  }
  Type & set__force_index_u8(
    const std::vector<uint8_t, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<uint8_t>> & _arg)
  {
    this->force_index_u8 = _arg;
    return *this;
  }
  Type & set__force_middle_u8(
    const std::vector<uint8_t, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<uint8_t>> & _arg)
  {
    this->force_middle_u8 = _arg;
    return *this;
  }
  Type & set__force_ring_u8(
    const std::vector<uint8_t, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<uint8_t>> & _arg)
  {
    this->force_ring_u8 = _arg;
    return *this;
  }
  Type & set__force_pinky_u8(
    const std::vector<uint8_t, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<uint8_t>> & _arg)
  {
    this->force_pinky_u8 = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_low::srv::HandGetSnapshot_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_low::srv::HandGetSnapshot_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::HandGetSnapshot_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_low::srv::HandGetSnapshot_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::HandGetSnapshot_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::HandGetSnapshot_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_low::srv::HandGetSnapshot_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_low::srv::HandGetSnapshot_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::HandGetSnapshot_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_low::srv::HandGetSnapshot_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_low__srv__HandGetSnapshot_Response
    std::shared_ptr<dexbot_interfaces_low::srv::HandGetSnapshot_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_low__srv__HandGetSnapshot_Response
    std::shared_ptr<dexbot_interfaces_low::srv::HandGetSnapshot_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const HandGetSnapshot_Response_ & other) const
  {
    if (this->success != other.success) {
      return false;
    }
    if (this->message != other.message) {
      return false;
    }
    if (this->timestamp != other.timestamp) {
      return false;
    }
    if (this->model != other.model) {
      return false;
    }
    if (this->side != other.side) {
      return false;
    }
    if (this->angle_pct != other.angle_pct) {
      return false;
    }
    if (this->angle_u8 != other.angle_u8) {
      return false;
    }
    if (this->speed_pct != other.speed_pct) {
      return false;
    }
    if (this->speed_u8 != other.speed_u8) {
      return false;
    }
    if (this->torque_pct != other.torque_pct) {
      return false;
    }
    if (this->torque_u8 != other.torque_u8) {
      return false;
    }
    if (this->force_rows != other.force_rows) {
      return false;
    }
    if (this->force_cols != other.force_cols) {
      return false;
    }
    if (this->force_thumb_u8 != other.force_thumb_u8) {
      return false;
    }
    if (this->force_index_u8 != other.force_index_u8) {
      return false;
    }
    if (this->force_middle_u8 != other.force_middle_u8) {
      return false;
    }
    if (this->force_ring_u8 != other.force_ring_u8) {
      return false;
    }
    if (this->force_pinky_u8 != other.force_pinky_u8) {
      return false;
    }
    return true;
  }
  bool operator!=(const HandGetSnapshot_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct HandGetSnapshot_Response_

// alias to use template instance with default allocator
using HandGetSnapshot_Response =
  dexbot_interfaces_low::srv::HandGetSnapshot_Response_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace dexbot_interfaces_low

namespace dexbot_interfaces_low
{

namespace srv
{

struct HandGetSnapshot
{
  using Request = dexbot_interfaces_low::srv::HandGetSnapshot_Request;
  using Response = dexbot_interfaces_low::srv::HandGetSnapshot_Response;
};

}  // namespace srv

}  // namespace dexbot_interfaces_low

#endif  // DEXBOT_INTERFACES_LOW__SRV__DETAIL__HAND_GET_SNAPSHOT__STRUCT_HPP_
