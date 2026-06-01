// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_mid:msg/TableWorkspace.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__TABLE_WORKSPACE__STRUCT_HPP_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__TABLE_WORKSPACE__STRUCT_HPP_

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
# define DEPRECATED__dexbot_interfaces_mid__msg__TableWorkspace __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_mid__msg__TableWorkspace __declspec(deprecated)
#endif

namespace dexbot_interfaces_mid
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct TableWorkspace_
{
  using Type = TableWorkspace_<ContainerAllocator>;

  explicit TableWorkspace_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->valid = false;
      this->table_surface_z_m = 0.0;
      this->x_min_m = 0.0;
      this->x_max_m = 0.0;
      this->y_min_m = 0.0;
      this->y_max_m = 0.0;
    }
  }

  explicit TableWorkspace_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->valid = false;
      this->table_surface_z_m = 0.0;
      this->x_min_m = 0.0;
      this->x_max_m = 0.0;
      this->y_min_m = 0.0;
      this->y_max_m = 0.0;
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _valid_type =
    bool;
  _valid_type valid;
  using _table_surface_z_m_type =
    double;
  _table_surface_z_m_type table_surface_z_m;
  using _x_min_m_type =
    double;
  _x_min_m_type x_min_m;
  using _x_max_m_type =
    double;
  _x_max_m_type x_max_m;
  using _y_min_m_type =
    double;
  _y_min_m_type y_min_m;
  using _y_max_m_type =
    double;
  _y_max_m_type y_max_m;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__valid(
    const bool & _arg)
  {
    this->valid = _arg;
    return *this;
  }
  Type & set__table_surface_z_m(
    const double & _arg)
  {
    this->table_surface_z_m = _arg;
    return *this;
  }
  Type & set__x_min_m(
    const double & _arg)
  {
    this->x_min_m = _arg;
    return *this;
  }
  Type & set__x_max_m(
    const double & _arg)
  {
    this->x_max_m = _arg;
    return *this;
  }
  Type & set__y_min_m(
    const double & _arg)
  {
    this->y_min_m = _arg;
    return *this;
  }
  Type & set__y_max_m(
    const double & _arg)
  {
    this->y_max_m = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_mid::msg::TableWorkspace_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_mid::msg::TableWorkspace_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::msg::TableWorkspace_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::msg::TableWorkspace_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::msg::TableWorkspace_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::msg::TableWorkspace_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::msg::TableWorkspace_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::msg::TableWorkspace_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::msg::TableWorkspace_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::msg::TableWorkspace_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_mid__msg__TableWorkspace
    std::shared_ptr<dexbot_interfaces_mid::msg::TableWorkspace_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_mid__msg__TableWorkspace
    std::shared_ptr<dexbot_interfaces_mid::msg::TableWorkspace_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const TableWorkspace_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->valid != other.valid) {
      return false;
    }
    if (this->table_surface_z_m != other.table_surface_z_m) {
      return false;
    }
    if (this->x_min_m != other.x_min_m) {
      return false;
    }
    if (this->x_max_m != other.x_max_m) {
      return false;
    }
    if (this->y_min_m != other.y_min_m) {
      return false;
    }
    if (this->y_max_m != other.y_max_m) {
      return false;
    }
    return true;
  }
  bool operator!=(const TableWorkspace_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct TableWorkspace_

// alias to use template instance with default allocator
using TableWorkspace =
  dexbot_interfaces_mid::msg::TableWorkspace_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace dexbot_interfaces_mid

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__TABLE_WORKSPACE__STRUCT_HPP_
