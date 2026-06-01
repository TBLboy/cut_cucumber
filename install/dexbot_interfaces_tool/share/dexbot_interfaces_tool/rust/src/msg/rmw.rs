#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};


#[link(name = "dexbot_interfaces_tool__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__ClassificationF1Score() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_tool__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_tool__msg__ClassificationF1Score__init(msg: *mut ClassificationF1Score) -> bool;
    fn dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ClassificationF1Score>, size: usize) -> bool;
    fn dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ClassificationF1Score>);
    fn dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ClassificationF1Score>, out_seq: *mut rosidl_runtime_rs::Sequence<ClassificationF1Score>) -> bool;
}

// Corresponds to dexbot_interfaces_tool__msg__ClassificationF1Score
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// 感知层指标消息
/// 水果分类F1分数

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ClassificationF1Score {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,

    /// 真阳性数量
    pub true_positives: i32,

    /// 假阳性数量 (误报)
    pub false_positives: i32,

    /// 假阴性数量 (漏报)
    pub false_negatives: i32,

    /// 精确率 Precision = TP / (TP + FP)
    pub precision: f64,

    /// 召回率 Recall = TP / (TP + FN)
    pub recall: f64,

    /// F1分数 = 2 * (Precision * Recall) / (Precision + Recall)
    pub f1_score: f64,

    /// 水果类别
    pub fruit_class: rosidl_runtime_rs::String,

    /// 评估批次ID
    pub batch_id: rosidl_runtime_rs::String,

}



impl Default for ClassificationF1Score {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_tool__msg__ClassificationF1Score__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_tool__msg__ClassificationF1Score__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ClassificationF1Score {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__ClassificationF1Score__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ClassificationF1Score {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ClassificationF1Score where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_tool/msg/ClassificationF1Score";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__ClassificationF1Score() }
  }
}


#[link(name = "dexbot_interfaces_tool__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__EndToEndTime() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_tool__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_tool__msg__EndToEndTime__init(msg: *mut EndToEndTime) -> bool;
    fn dexbot_interfaces_tool__msg__EndToEndTime__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<EndToEndTime>, size: usize) -> bool;
    fn dexbot_interfaces_tool__msg__EndToEndTime__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<EndToEndTime>);
    fn dexbot_interfaces_tool__msg__EndToEndTime__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<EndToEndTime>, out_seq: *mut rosidl_runtime_rs::Sequence<EndToEndTime>) -> bool;
}

// Corresponds to dexbot_interfaces_tool__msg__EndToEndTime
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// 抓取执行层指标消息
/// 端到端执行时间

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct EndToEndTime {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,

    /// 接收抓取指令时刻 (纳秒时间戳)
    pub command_received_time_ns: i64,

    /// 机械臂复位/准备好下一次抓取时刻 (纳秒时间戳)
    pub ready_for_next_time_ns: i64,

    /// 端到端执行时间 (单位: s)
    pub execution_time_s: f64,

    /// 任务ID
    pub task_id: rosidl_runtime_rs::String,

    /// 阶段耗时分解 (可选)
    pub perception_time_s: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub planning_time_s: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub execution_time_s_detail: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub placement_time_s: f64,

}



impl Default for EndToEndTime {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_tool__msg__EndToEndTime__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_tool__msg__EndToEndTime__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for EndToEndTime {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__EndToEndTime__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__EndToEndTime__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__EndToEndTime__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for EndToEndTime {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for EndToEndTime where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_tool/msg/EndToEndTime";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__EndToEndTime() }
  }
}


#[link(name = "dexbot_interfaces_tool__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__FruitLossRate() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_tool__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_tool__msg__FruitLossRate__init(msg: *mut FruitLossRate) -> bool;
    fn dexbot_interfaces_tool__msg__FruitLossRate__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<FruitLossRate>, size: usize) -> bool;
    fn dexbot_interfaces_tool__msg__FruitLossRate__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<FruitLossRate>);
    fn dexbot_interfaces_tool__msg__FruitLossRate__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<FruitLossRate>, out_seq: *mut rosidl_runtime_rs::Sequence<FruitLossRate>) -> bool;
}

// Corresponds to dexbot_interfaces_tool__msg__FruitLossRate
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// 抓取执行层指标消息
/// 水果损失率

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct FruitLossRate {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,

    /// 总处理水果数量
    pub total_fruits: i32,

    /// 损坏水果数量
    pub damaged_fruits: i32,

    /// 损坏类型统计
    /// 抓烂
    pub crushed_fruits: i32,

    /// 摔坏
    pub dropped_fruits: i32,

    /// 水果损失率
    pub loss_rate: f64,

    /// 评估时间段
    pub start_time: builtin_interfaces::msg::rmw::Time,


    // This member is not documented.
    #[allow(missing_docs)]
    pub end_time: builtin_interfaces::msg::rmw::Time,

}



impl Default for FruitLossRate {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_tool__msg__FruitLossRate__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_tool__msg__FruitLossRate__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for FruitLossRate {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__FruitLossRate__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__FruitLossRate__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__FruitLossRate__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for FruitLossRate {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for FruitLossRate where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_tool/msg/FruitLossRate";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__FruitLossRate() }
  }
}


#[link(name = "dexbot_interfaces_tool__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__GraspSuccessRate() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_tool__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_tool__msg__GraspSuccessRate__init(msg: *mut GraspSuccessRate) -> bool;
    fn dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<GraspSuccessRate>, size: usize) -> bool;
    fn dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<GraspSuccessRate>);
    fn dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<GraspSuccessRate>, out_seq: *mut rosidl_runtime_rs::Sequence<GraspSuccessRate>) -> bool;
}

// Corresponds to dexbot_interfaces_tool__msg__GraspSuccessRate
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// 抓取执行层指标消息
/// 抓取成功率

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GraspSuccessRate {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,

    /// 总尝试次数
    pub total_attempts: i32,

    /// 成功次数
    pub successful_grasps: i32,

    /// 失败次数
    pub failed_grasps: i32,

    /// 失败类型统计
    /// 空抓
    pub missed_grasps: i32,

    /// 掉落
    pub drops: i32,

    /// 损伤
    pub damages: i32,

    /// 放置偏差
    pub placement_errors: i32,

    /// 抓取成功率
    pub success_rate: f64,

    /// 评估时间段
    pub start_time: builtin_interfaces::msg::rmw::Time,


    // This member is not documented.
    #[allow(missing_docs)]
    pub end_time: builtin_interfaces::msg::rmw::Time,

}



impl Default for GraspSuccessRate {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_tool__msg__GraspSuccessRate__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_tool__msg__GraspSuccessRate__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for GraspSuccessRate {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__GraspSuccessRate__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for GraspSuccessRate {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for GraspSuccessRate where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_tool/msg/GraspSuccessRate";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__GraspSuccessRate() }
  }
}


#[link(name = "dexbot_interfaces_tool__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__PerceptionLatency() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_tool__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_tool__msg__PerceptionLatency__init(msg: *mut PerceptionLatency) -> bool;
    fn dexbot_interfaces_tool__msg__PerceptionLatency__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<PerceptionLatency>, size: usize) -> bool;
    fn dexbot_interfaces_tool__msg__PerceptionLatency__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<PerceptionLatency>);
    fn dexbot_interfaces_tool__msg__PerceptionLatency__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<PerceptionLatency>, out_seq: *mut rosidl_runtime_rs::Sequence<PerceptionLatency>) -> bool;
}

// Corresponds to dexbot_interfaces_tool__msg__PerceptionLatency
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// 感知层指标消息
/// 感知耗时

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PerceptionLatency {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,

    /// 图像捕获时刻 (纳秒时间戳)
    pub image_capture_time_ns: i64,

    /// 感知输出时刻 (纳秒时间戳)
    pub perception_output_time_ns: i64,

    /// 感知耗时 (单位: ms)
    pub latency_ms: f64,

    /// 处理的物体数量
    pub num_objects: i32,

    /// 帧ID
    pub frame_id: rosidl_runtime_rs::String,

}



impl Default for PerceptionLatency {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_tool__msg__PerceptionLatency__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_tool__msg__PerceptionLatency__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for PerceptionLatency {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__PerceptionLatency__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__PerceptionLatency__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__PerceptionLatency__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for PerceptionLatency {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for PerceptionLatency where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_tool/msg/PerceptionLatency";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__PerceptionLatency() }
  }
}


#[link(name = "dexbot_interfaces_tool__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__PerceptionOrientationError() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_tool__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_tool__msg__PerceptionOrientationError__init(msg: *mut PerceptionOrientationError) -> bool;
    fn dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<PerceptionOrientationError>, size: usize) -> bool;
    fn dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<PerceptionOrientationError>);
    fn dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<PerceptionOrientationError>, out_seq: *mut rosidl_runtime_rs::Sequence<PerceptionOrientationError>) -> bool;
}

// Corresponds to dexbot_interfaces_tool__msg__PerceptionOrientationError
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// 感知层指标消息
/// 姿态误差 (轴角表示)

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PerceptionOrientationError {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,

    /// 算法输出的旋转矩阵 (3x3, 行优先)
    pub predicted_rotation: [f64; 9],

    /// 真实旋转矩阵 (3x3, 行优先)
    pub ground_truth_rotation: [f64; 9],

    /// 姿态误差角 (单位: rad)
    pub orientation_error_rad: f64,

    /// 姿态误差角 (单位: degree)
    pub orientation_error_deg: f64,

    /// 物体ID
    pub object_id: rosidl_runtime_rs::String,

}



impl Default for PerceptionOrientationError {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_tool__msg__PerceptionOrientationError__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_tool__msg__PerceptionOrientationError__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for PerceptionOrientationError {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__PerceptionOrientationError__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for PerceptionOrientationError {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for PerceptionOrientationError where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_tool/msg/PerceptionOrientationError";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__PerceptionOrientationError() }
  }
}


#[link(name = "dexbot_interfaces_tool__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__PerceptionPositionError() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_tool__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_tool__msg__PerceptionPositionError__init(msg: *mut PerceptionPositionError) -> bool;
    fn dexbot_interfaces_tool__msg__PerceptionPositionError__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<PerceptionPositionError>, size: usize) -> bool;
    fn dexbot_interfaces_tool__msg__PerceptionPositionError__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<PerceptionPositionError>);
    fn dexbot_interfaces_tool__msg__PerceptionPositionError__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<PerceptionPositionError>, out_seq: *mut rosidl_runtime_rs::Sequence<PerceptionPositionError>) -> bool;
}

// Corresponds to dexbot_interfaces_tool__msg__PerceptionPositionError
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// 感知层指标消息
/// 物体中心位置误差

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PerceptionPositionError {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,

    /// 算法输出的物体中心坐标 (相机坐标系)
    pub predicted_position: geometry_msgs::msg::rmw::Point,

    /// 真实物体中心坐标 (相机坐标系)
    pub ground_truth_position: geometry_msgs::msg::rmw::Point,

    /// 位置误差 (欧氏距离, 单位: m)
    pub position_error: f64,

    /// 物体ID (用于追踪)
    pub object_id: rosidl_runtime_rs::String,

}



impl Default for PerceptionPositionError {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_tool__msg__PerceptionPositionError__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_tool__msg__PerceptionPositionError__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for PerceptionPositionError {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__PerceptionPositionError__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__PerceptionPositionError__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__PerceptionPositionError__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for PerceptionPositionError {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for PerceptionPositionError where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_tool/msg/PerceptionPositionError";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__PerceptionPositionError() }
  }
}


#[link(name = "dexbot_interfaces_tool__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__PlacementAccuracy() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_tool__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_tool__msg__PlacementAccuracy__init(msg: *mut PlacementAccuracy) -> bool;
    fn dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<PlacementAccuracy>, size: usize) -> bool;
    fn dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<PlacementAccuracy>);
    fn dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<PlacementAccuracy>, out_seq: *mut rosidl_runtime_rs::Sequence<PlacementAccuracy>) -> bool;
}

// Corresponds to dexbot_interfaces_tool__msg__PlacementAccuracy
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// 抓取执行层指标消息
/// 放置精度

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PlacementAccuracy {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,

    /// 目标位置
    pub target_position: geometry_msgs::msg::rmw::Point,

    /// 实际位置
    pub actual_position: geometry_msgs::msg::rmw::Point,

    /// 位置误差 (单位: m)
    pub position_error_m: f64,

    /// 目标角度 (绕Z轴, 单位: rad)
    pub target_angle_rad: f64,

    /// 实际角度 (绕Z轴, 单位: rad)
    pub actual_angle_rad: f64,

    /// 角度误差 (单位: rad)
    pub angle_error_rad: f64,

    /// 角度误差 (单位: degree)
    pub angle_error_deg: f64,

    /// 是否达标 (根据阈值判定)
    pub meets_threshold: bool,

    /// 任务ID
    pub task_id: rosidl_runtime_rs::String,

}



impl Default for PlacementAccuracy {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_tool__msg__PlacementAccuracy__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_tool__msg__PlacementAccuracy__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for PlacementAccuracy {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__PlacementAccuracy__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for PlacementAccuracy {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for PlacementAccuracy where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_tool/msg/PlacementAccuracy";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__PlacementAccuracy() }
  }
}


#[link(name = "dexbot_interfaces_tool__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__SystemStability() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_tool__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_tool__msg__SystemStability__init(msg: *mut SystemStability) -> bool;
    fn dexbot_interfaces_tool__msg__SystemStability__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<SystemStability>, size: usize) -> bool;
    fn dexbot_interfaces_tool__msg__SystemStability__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<SystemStability>);
    fn dexbot_interfaces_tool__msg__SystemStability__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<SystemStability>, out_seq: *mut rosidl_runtime_rs::Sequence<SystemStability>) -> bool;
}

// Corresponds to dexbot_interfaces_tool__msg__SystemStability
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// 抓取执行层指标消息
/// 系统稳定性 (MTBF)

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct SystemStability {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,

    /// 总运行时间 (单位: 小时)
    pub total_runtime_hours: f64,

    /// 故障次数 (需要人工介入)
    pub num_failures: i32,

    /// 平均无故障时间 MTBF (单位: 小时)
    pub mtbf_hours: f64,

    /// 干预频率 (每小时)
    pub intervention_frequency: f64,

    /// 故障类型统计
    pub software_crashes: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub hardware_failures: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub emergency_stops: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub manual_resets: i32,

    /// 评估时间段
    pub start_time: builtin_interfaces::msg::rmw::Time,


    // This member is not documented.
    #[allow(missing_docs)]
    pub end_time: builtin_interfaces::msg::rmw::Time,

}



impl Default for SystemStability {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_tool__msg__SystemStability__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_tool__msg__SystemStability__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for SystemStability {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__SystemStability__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__SystemStability__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__SystemStability__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for SystemStability {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for SystemStability where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_tool/msg/SystemStability";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__SystemStability() }
  }
}


#[link(name = "dexbot_interfaces_tool__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__TaskState() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_tool__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_tool__msg__TaskState__init(msg: *mut TaskState) -> bool;
    fn dexbot_interfaces_tool__msg__TaskState__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<TaskState>, size: usize) -> bool;
    fn dexbot_interfaces_tool__msg__TaskState__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<TaskState>);
    fn dexbot_interfaces_tool__msg__TaskState__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<TaskState>, out_seq: *mut rosidl_runtime_rs::Sequence<TaskState>) -> bool;
}

// Corresponds to dexbot_interfaces_tool__msg__TaskState
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// TaskState - 任务状态消息
/// 用于评估系统的观察者模式，跟踪pick-place任务的状态转换

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct TaskState {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,

    /// 任务状态
    /// IDLE, DETECTING, PLANNING_GRASP, GRASPING, LIFTING, PLANNING_PLACE, PLACING, COMPLETED, FAILED
    pub state: rosidl_runtime_rs::String,

    /// 前一个状态
    pub previous_state: rosidl_runtime_rs::String,

    /// 状态转换时间
    /// 进入当前状态的时间
    pub state_entry_time: builtin_interfaces::msg::rmw::Time,

    /// 当前状态持续时间 (秒)
    pub state_duration: f64,

    /// 各阶段耗时统计 (秒)
    /// 检测阶段耗时
    pub detection_duration: f64,

    /// 抓取规划耗时
    pub grasp_planning_duration: f64,

    /// 抓取执行耗时
    pub grasp_execution_duration: f64,

    /// 放置规划耗时
    pub place_planning_duration: f64,

    /// 放置执行耗时
    pub place_execution_duration: f64,

    /// 元数据
    /// 任务ID
    pub task_id: rosidl_runtime_rs::String,

    /// 物体ID
    pub object_id: u32,

}



impl Default for TaskState {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_tool__msg__TaskState__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_tool__msg__TaskState__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for TaskState {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__TaskState__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__TaskState__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__TaskState__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for TaskState {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for TaskState where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_tool/msg/TaskState";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__TaskState() }
  }
}


#[link(name = "dexbot_interfaces_tool__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__TrajectorySmoothness() -> *const std::ffi::c_void;
}

#[link(name = "dexbot_interfaces_tool__rosidl_generator_c")]
extern "C" {
    fn dexbot_interfaces_tool__msg__TrajectorySmoothness__init(msg: *mut TrajectorySmoothness) -> bool;
    fn dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<TrajectorySmoothness>, size: usize) -> bool;
    fn dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<TrajectorySmoothness>);
    fn dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<TrajectorySmoothness>, out_seq: *mut rosidl_runtime_rs::Sequence<TrajectorySmoothness>) -> bool;
}

// Corresponds to dexbot_interfaces_tool__msg__TrajectorySmoothness
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// 抓取执行层指标消息
/// 机械臂轨迹平滑度

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct TrajectorySmoothness {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,

    /// 加加速度 RMS 值 (单位: m/s^3)
    pub jerk_rms: f64,

    /// 轨迹采样点数量
    pub num_samples: i32,

    /// 采样时间间隔 (单位: s)
    pub sampling_interval_s: f64,

    /// 轨迹ID
    pub trajectory_id: rosidl_runtime_rs::String,

    /// 最大加加速度 (单位: m/s^3)
    pub max_jerk: f64,

    /// 平均加加速度 (单位: m/s^3)
    pub mean_jerk: f64,

}



impl Default for TrajectorySmoothness {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !dexbot_interfaces_tool__msg__TrajectorySmoothness__init(&mut msg as *mut _) {
        panic!("Call to dexbot_interfaces_tool__msg__TrajectorySmoothness__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for TrajectorySmoothness {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { dexbot_interfaces_tool__msg__TrajectorySmoothness__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for TrajectorySmoothness {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for TrajectorySmoothness where Self: Sized {
  const TYPE_NAME: &'static str = "dexbot_interfaces_tool/msg/TrajectorySmoothness";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__dexbot_interfaces_tool__msg__TrajectorySmoothness() }
  }
}


