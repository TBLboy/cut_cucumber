#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};


#[link(name = "dexbot_interfaces_mid__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__msg__EpisodeMetrics() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_mid__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_mid__msg__EpisodeMetrics__init(msg: *mut EpisodeMetrics) -> bool;
    fn dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<EpisodeMetrics>, size: usize) -> bool;
    fn dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<EpisodeMetrics>);
    fn dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<EpisodeMetrics>, out_seq: *mut rosidl_runtime_rs::Sequence<EpisodeMetrics>) -> bool;
}

// Corresponds to dexbot_interfaces_mid__msg__EpisodeMetrics
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// EpisodeMetrics - 单次抓取-放置的评估指标

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct EpisodeMetrics {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,

    /// 成功标志 (MUST)
    /// 抓取成功
    pub pick_success: bool,

    /// 放置成功
    pub place_success: bool,

    /// 失败码 (0=OK, 详见文档)
    pub failure_code: u16,

    /// 性能指标 (MUST)
    /// 执行耗时 (ms)
    pub execution_time_ms: f32,

    /// 峰值接触力 (N)
    pub peak_force: f32,

    /// 峰值加加速度 (m/s³)
    pub peak_jerk: f32,

    /// 精度指标 (OPTIONAL)
    /// 放置位置误差 (m)
    pub placement_error_m: f32,

    /// 放置角度误差 (rad)
    pub placement_error_rad: f32,

    /// 实验元数据
    /// 实验ID
    pub experiment_id: rosidl_runtime_rs::String,

    /// 使用的模板ID
    pub template_id: rosidl_runtime_rs::String,

    /// 水果类别
    pub fruit_class: rosidl_runtime_rs::String,

}



impl Default for EpisodeMetrics {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_mid__msg__EpisodeMetrics__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_mid__msg__EpisodeMetrics__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for EpisodeMetrics {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__EpisodeMetrics__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for EpisodeMetrics {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for EpisodeMetrics where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_mid/msg/EpisodeMetrics";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__msg__EpisodeMetrics() }
  }
}


#[link(name = "dexbot_interfaces_mid__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__msg__GraspCandidate() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_mid__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_mid__msg__GraspCandidate__init(msg: *mut GraspCandidate) -> bool;
    fn dexbot_interfaces_mid__msg__GraspCandidate__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<GraspCandidate>, size: usize) -> bool;
    fn dexbot_interfaces_mid__msg__GraspCandidate__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<GraspCandidate>);
    fn dexbot_interfaces_mid__msg__GraspCandidate__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<GraspCandidate>, out_seq: *mut rosidl_runtime_rs::Sequence<GraspCandidate>) -> bool;
}

// Corresponds to dexbot_interfaces_mid__msg__GraspCandidate
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// GraspCandidate - 抓取候选方案

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GraspCandidate {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,

    /// 抓取位姿 (MUST)
    /// 抓取位姿
    pub grasp_pose: geometry_msgs::msg::rmw::Pose,

    /// 接近方向 (法向量)
    pub approach_vector: geometry_msgs::msg::rmw::Vector3,

    /// 撤离方向
    pub retreat_vector: geometry_msgs::msg::rmw::Vector3,

    /// 力控参数 (OPTIONAL)
    /// 力控阈值 (N)
    pub force_threshold: f32,

    /// 夹爪张开宽度 (m)
    pub gripper_width: f32,

    /// 刚度系数
    pub stiffness: f32,

    /// 阻尼系数
    pub damping: f32,

    /// 接触预测 (OPTIONAL)
    /// 接触点预测
    pub contact_points: rosidl_runtime_rs::Sequence<geometry_msgs::msg::rmw::Point>,

    /// 元数据
    /// 使用的模板ID
    pub template_id: rosidl_runtime_rs::String,

    /// 抓取质量评分 (0.0-1.0)
    pub quality_score: f32,

}



impl Default for GraspCandidate {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_mid__msg__GraspCandidate__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_mid__msg__GraspCandidate__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for GraspCandidate {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__GraspCandidate__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__GraspCandidate__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__GraspCandidate__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for GraspCandidate {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for GraspCandidate where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_mid/msg/GraspCandidate";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__msg__GraspCandidate() }
  }
}


#[link(name = "dexbot_interfaces_mid__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__msg__GraspResult() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_mid__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_mid__msg__GraspResult__init(msg: *mut GraspResult) -> bool;
    fn dexbot_interfaces_mid__msg__GraspResult__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<GraspResult>, size: usize) -> bool;
    fn dexbot_interfaces_mid__msg__GraspResult__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<GraspResult>);
    fn dexbot_interfaces_mid__msg__GraspResult__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<GraspResult>, out_seq: *mut rosidl_runtime_rs::Sequence<GraspResult>) -> bool;
}

// Corresponds to dexbot_interfaces_mid__msg__GraspResult
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// GraspResult - 抓取结果消息
/// 用于评估系统的观察者模式，核心节点发布此消息作为"契约"

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GraspResult {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,

    /// 抓取结果
    /// 抓取是否成功
    pub success: bool,

    /// 失败类型 (仅当success=false时有效)
    /// NONE, MISSED, DROP, DAMAGE, PLACEMENT
    pub failure_type: rosidl_runtime_rs::String,

    /// NONE: 成功
    /// MISSED: 空抓（爪子闭合时未抓到水果）
    /// DROP: 掉落（抓取过程中或运输过程中水果掉落）
    /// DAMAGE: 损伤（抓取力度过大导致水果被抓烂）
    /// PLACEMENT: 放置偏差（放置位姿偏差极大导致堆叠倒塌或滑出）
    /// 时间信息
    /// 抓取任务开始时间
    pub start_time: builtin_interfaces::msg::rmw::Time,

    /// 抓取任务结束时间
    pub end_time: builtin_interfaces::msg::rmw::Time,

    /// 位姿信息 (用于放置精度评估)
    /// 目标放置位姿
    pub target_pose: geometry_msgs::msg::rmw::Pose,

    /// 实际放置位姿
    pub actual_pose: geometry_msgs::msg::rmw::Pose,

    /// 元数据
    /// 任务ID
    pub task_id: rosidl_runtime_rs::String,

    /// 物体ID
    pub object_id: u32,

}



impl Default for GraspResult {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_mid__msg__GraspResult__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_mid__msg__GraspResult__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for GraspResult {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__GraspResult__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__GraspResult__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__GraspResult__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for GraspResult {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for GraspResult where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_mid/msg/GraspResult";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__msg__GraspResult() }
  }
}


#[link(name = "dexbot_interfaces_mid__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__msg__ObjectState() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_mid__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_mid__msg__ObjectState__init(msg: *mut ObjectState) -> bool;
    fn dexbot_interfaces_mid__msg__ObjectState__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ObjectState>, size: usize) -> bool;
    fn dexbot_interfaces_mid__msg__ObjectState__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ObjectState>);
    fn dexbot_interfaces_mid__msg__ObjectState__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ObjectState>, out_seq: *mut rosidl_runtime_rs::Sequence<ObjectState>) -> bool;
}

// Corresponds to dexbot_interfaces_mid__msg__ObjectState
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// ObjectState - 物体状态信息
/// 设计原则：字段冗余，兼容多种算法

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ObjectState {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,

    /// 基础信息
    /// 唯一物体ID
    pub id: u32,

    /// 类别标识 (e.g., "strawberry", "banana")
    pub class_id: rosidl_runtime_rs::String,

    /// 识别置信度 (0.0-1.0)
    pub confidence: f32,

    /// 位姿信息 (MUST)
    /// 6D位姿 (position + orientation)
    pub pose: geometry_msgs::msg::rmw::Pose,

    /// 主轴方向 (长条物体)
    pub principal_axis: geometry_msgs::msg::rmw::Vector3,

    /// 视觉信息 (OPTIONAL)
    /// 2D分割掩码
    pub mask_image: sensor_msgs::msg::rmw::Image,

    /// 局部点云
    pub point_cloud_fragment: sensor_msgs::msg::rmw::PointCloud2,

    /// 几何特征 (MAY)
    /// [半径, 长度, 宽度, 曲率, ...]
    pub geometric_features: rosidl_runtime_rs::Sequence<f32>,

    /// 推荐接触点
    pub contact_points: rosidl_runtime_rs::Sequence<geometry_msgs::msg::rmw::Point>,

    /// 元数据
    /// 感知算法版本
    pub algorithm_version: rosidl_runtime_rs::String,

    /// 处理耗时
    pub processing_time_ms: f32,

}



impl Default for ObjectState {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_mid__msg__ObjectState__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_mid__msg__ObjectState__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ObjectState {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__ObjectState__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__ObjectState__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__ObjectState__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ObjectState {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ObjectState where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_mid/msg/ObjectState";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__msg__ObjectState() }
  }
}


#[link(name = "dexbot_interfaces_mid__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__msg__ObjectStateArray() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_mid__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_mid__msg__ObjectStateArray__init(msg: *mut ObjectStateArray) -> bool;
    fn dexbot_interfaces_mid__msg__ObjectStateArray__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ObjectStateArray>, size: usize) -> bool;
    fn dexbot_interfaces_mid__msg__ObjectStateArray__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ObjectStateArray>);
    fn dexbot_interfaces_mid__msg__ObjectStateArray__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ObjectStateArray>, out_seq: *mut rosidl_runtime_rs::Sequence<ObjectStateArray>) -> bool;
}

// Corresponds to dexbot_interfaces_mid__msg__ObjectStateArray
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// ObjectStateArray - 多物体状态数组

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ObjectStateArray {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,


    // This member is not documented.
    #[allow(missing_docs)]
    pub objects: rosidl_runtime_rs::Sequence<super::super::msg::rmw::ObjectState>,

}



impl Default for ObjectStateArray {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_mid__msg__ObjectStateArray__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_mid__msg__ObjectStateArray__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ObjectStateArray {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__ObjectStateArray__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__ObjectStateArray__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__ObjectStateArray__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ObjectStateArray {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ObjectStateArray where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_mid/msg/ObjectStateArray";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__msg__ObjectStateArray() }
  }
}


#[link(name = "dexbot_interfaces_mid__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__msg__ObstacleBox() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_mid__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_mid__msg__ObstacleBox__init(msg: *mut ObstacleBox) -> bool;
    fn dexbot_interfaces_mid__msg__ObstacleBox__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ObstacleBox>, size: usize) -> bool;
    fn dexbot_interfaces_mid__msg__ObstacleBox__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ObstacleBox>);
    fn dexbot_interfaces_mid__msg__ObstacleBox__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ObstacleBox>, out_seq: *mut rosidl_runtime_rs::Sequence<ObstacleBox>) -> bool;
}

// Corresponds to dexbot_interfaces_mid__msg__ObstacleBox
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// 基座 Body_Base_link 下与坐标轴对齐的长方体避障区域（AABB）

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ObstacleBox {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,


    // This member is not documented.
    #[allow(missing_docs)]
    pub valid: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub min_x_m: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub max_x_m: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub min_y_m: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub max_y_m: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub min_z_m: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub max_z_m: f64,

}



impl Default for ObstacleBox {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_mid__msg__ObstacleBox__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_mid__msg__ObstacleBox__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ObstacleBox {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__ObstacleBox__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__ObstacleBox__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__ObstacleBox__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ObstacleBox {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ObstacleBox where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_mid/msg/ObstacleBox";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__msg__ObstacleBox() }
  }
}


#[link(name = "dexbot_interfaces_mid__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__msg__TableWorkspace() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_mid__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_mid__msg__TableWorkspace__init(msg: *mut TableWorkspace) -> bool;
    fn dexbot_interfaces_mid__msg__TableWorkspace__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<TableWorkspace>, size: usize) -> bool;
    fn dexbot_interfaces_mid__msg__TableWorkspace__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<TableWorkspace>);
    fn dexbot_interfaces_mid__msg__TableWorkspace__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<TableWorkspace>, out_seq: *mut rosidl_runtime_rs::Sequence<TableWorkspace>) -> bool;
}

// Corresponds to dexbot_interfaces_mid__msg__TableWorkspace
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// 基座系下桌面工作区（监控节点由 table 分割 + 深度估计后下发）

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct TableWorkspace {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,


    // This member is not documented.
    #[allow(missing_docs)]
    pub valid: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub table_surface_z_m: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub x_min_m: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub x_max_m: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub y_min_m: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub y_max_m: f64,

}



impl Default for TableWorkspace {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_mid__msg__TableWorkspace__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_mid__msg__TableWorkspace__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for TableWorkspace {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__TableWorkspace__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__TableWorkspace__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_mid__msg__TableWorkspace__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for TableWorkspace {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for TableWorkspace where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_mid/msg/TableWorkspace";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_mid__msg__TableWorkspace() }
  }
}


