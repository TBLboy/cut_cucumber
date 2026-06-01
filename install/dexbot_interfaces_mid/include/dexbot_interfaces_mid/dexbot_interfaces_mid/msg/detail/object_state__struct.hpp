// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from dexbot_interfaces_mid:msg/ObjectState.idl
// generated code does not contain a copyright notice

#ifndef DEXBOT_INTERFACES_MID__MSG__DETAIL__OBJECT_STATE__STRUCT_HPP_
#define DEXBOT_INTERFACES_MID__MSG__DETAIL__OBJECT_STATE__STRUCT_HPP_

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
// Member 'pose'
#include "geometry_msgs/msg/detail/pose__struct.hpp"
// Member 'principal_axis'
#include "geometry_msgs/msg/detail/vector3__struct.hpp"
// Member 'mask_image'
#include "sensor_msgs/msg/detail/image__struct.hpp"
// Member 'point_cloud_fragment'
#include "sensor_msgs/msg/detail/point_cloud2__struct.hpp"
// Member 'contact_points'
#include "geometry_msgs/msg/detail/point__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__dexbot_interfaces_mid__msg__ObjectState __attribute__((deprecated))
#else
# define DEPRECATED__dexbot_interfaces_mid__msg__ObjectState __declspec(deprecated)
#endif

namespace dexbot_interfaces_mid
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct ObjectState_
{
  using Type = ObjectState_<ContainerAllocator>;

  explicit ObjectState_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init),
    pose(_init),
    principal_axis(_init),
    mask_image(_init),
    point_cloud_fragment(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->id = 0ul;
      this->class_id = "";
      this->confidence = 0.0f;
      this->algorithm_version = "";
      this->processing_time_ms = 0.0f;
    }
  }

  explicit ObjectState_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init),
    class_id(_alloc),
    pose(_alloc, _init),
    principal_axis(_alloc, _init),
    mask_image(_alloc, _init),
    point_cloud_fragment(_alloc, _init),
    algorithm_version(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->id = 0ul;
      this->class_id = "";
      this->confidence = 0.0f;
      this->algorithm_version = "";
      this->processing_time_ms = 0.0f;
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _id_type =
    uint32_t;
  _id_type id;
  using _class_id_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _class_id_type class_id;
  using _confidence_type =
    float;
  _confidence_type confidence;
  using _pose_type =
    geometry_msgs::msg::Pose_<ContainerAllocator>;
  _pose_type pose;
  using _principal_axis_type =
    geometry_msgs::msg::Vector3_<ContainerAllocator>;
  _principal_axis_type principal_axis;
  using _mask_image_type =
    sensor_msgs::msg::Image_<ContainerAllocator>;
  _mask_image_type mask_image;
  using _point_cloud_fragment_type =
    sensor_msgs::msg::PointCloud2_<ContainerAllocator>;
  _point_cloud_fragment_type point_cloud_fragment;
  using _geometric_features_type =
    std::vector<float, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<float>>;
  _geometric_features_type geometric_features;
  using _contact_points_type =
    std::vector<geometry_msgs::msg::Point_<ContainerAllocator>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<geometry_msgs::msg::Point_<ContainerAllocator>>>;
  _contact_points_type contact_points;
  using _algorithm_version_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _algorithm_version_type algorithm_version;
  using _processing_time_ms_type =
    float;
  _processing_time_ms_type processing_time_ms;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__id(
    const uint32_t & _arg)
  {
    this->id = _arg;
    return *this;
  }
  Type & set__class_id(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->class_id = _arg;
    return *this;
  }
  Type & set__confidence(
    const float & _arg)
  {
    this->confidence = _arg;
    return *this;
  }
  Type & set__pose(
    const geometry_msgs::msg::Pose_<ContainerAllocator> & _arg)
  {
    this->pose = _arg;
    return *this;
  }
  Type & set__principal_axis(
    const geometry_msgs::msg::Vector3_<ContainerAllocator> & _arg)
  {
    this->principal_axis = _arg;
    return *this;
  }
  Type & set__mask_image(
    const sensor_msgs::msg::Image_<ContainerAllocator> & _arg)
  {
    this->mask_image = _arg;
    return *this;
  }
  Type & set__point_cloud_fragment(
    const sensor_msgs::msg::PointCloud2_<ContainerAllocator> & _arg)
  {
    this->point_cloud_fragment = _arg;
    return *this;
  }
  Type & set__geometric_features(
    const std::vector<float, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<float>> & _arg)
  {
    this->geometric_features = _arg;
    return *this;
  }
  Type & set__contact_points(
    const std::vector<geometry_msgs::msg::Point_<ContainerAllocator>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<geometry_msgs::msg::Point_<ContainerAllocator>>> & _arg)
  {
    this->contact_points = _arg;
    return *this;
  }
  Type & set__algorithm_version(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->algorithm_version = _arg;
    return *this;
  }
  Type & set__processing_time_ms(
    const float & _arg)
  {
    this->processing_time_ms = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    dexbot_interfaces_mid::msg::ObjectState_<ContainerAllocator> *;
  using ConstRawPtr =
    const dexbot_interfaces_mid::msg::ObjectState_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::msg::ObjectState_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<dexbot_interfaces_mid::msg::ObjectState_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::msg::ObjectState_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::msg::ObjectState_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      dexbot_interfaces_mid::msg::ObjectState_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<dexbot_interfaces_mid::msg::ObjectState_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::msg::ObjectState_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<dexbot_interfaces_mid::msg::ObjectState_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__dexbot_interfaces_mid__msg__ObjectState
    std::shared_ptr<dexbot_interfaces_mid::msg::ObjectState_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__dexbot_interfaces_mid__msg__ObjectState
    std::shared_ptr<dexbot_interfaces_mid::msg::ObjectState_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const ObjectState_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->id != other.id) {
      return false;
    }
    if (this->class_id != other.class_id) {
      return false;
    }
    if (this->confidence != other.confidence) {
      return false;
    }
    if (this->pose != other.pose) {
      return false;
    }
    if (this->principal_axis != other.principal_axis) {
      return false;
    }
    if (this->mask_image != other.mask_image) {
      return false;
    }
    if (this->point_cloud_fragment != other.point_cloud_fragment) {
      return false;
    }
    if (this->geometric_features != other.geometric_features) {
      return false;
    }
    if (this->contact_points != other.contact_points) {
      return false;
    }
    if (this->algorithm_version != other.algorithm_version) {
      return false;
    }
    if (this->processing_time_ms != other.processing_time_ms) {
      return false;
    }
    return true;
  }
  bool operator!=(const ObjectState_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct ObjectState_

// alias to use template instance with default allocator
using ObjectState =
  dexbot_interfaces_mid::msg::ObjectState_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace dexbot_interfaces_mid

#endif  // DEXBOT_INTERFACES_MID__MSG__DETAIL__OBJECT_STATE__STRUCT_HPP_
