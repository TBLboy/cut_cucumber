#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};



// Corresponds to dexbot_interfaces_tool__msg__ClassificationF1Score
/// 感知层指标消息
/// 水果分类F1分数

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ClassificationF1Score {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,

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
    pub fruit_class: std::string::String,

    /// 评估批次ID
    pub batch_id: std::string::String,

}



impl Default for ClassificationF1Score {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::ClassificationF1Score::default())
  }
}

impl rosidl_runtime_rs::Message for ClassificationF1Score {
  type RmwMsg = super::msg::rmw::ClassificationF1Score;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        true_positives: msg.true_positives,
        false_positives: msg.false_positives,
        false_negatives: msg.false_negatives,
        precision: msg.precision,
        recall: msg.recall,
        f1_score: msg.f1_score,
        fruit_class: msg.fruit_class.as_str().into(),
        batch_id: msg.batch_id.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
      true_positives: msg.true_positives,
      false_positives: msg.false_positives,
      false_negatives: msg.false_negatives,
      precision: msg.precision,
      recall: msg.recall,
      f1_score: msg.f1_score,
        fruit_class: msg.fruit_class.as_str().into(),
        batch_id: msg.batch_id.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      true_positives: msg.true_positives,
      false_positives: msg.false_positives,
      false_negatives: msg.false_negatives,
      precision: msg.precision,
      recall: msg.recall,
      f1_score: msg.f1_score,
      fruit_class: msg.fruit_class.to_string(),
      batch_id: msg.batch_id.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_tool__msg__EndToEndTime
/// 抓取执行层指标消息
/// 端到端执行时间

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct EndToEndTime {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,

    /// 接收抓取指令时刻 (纳秒时间戳)
    pub command_received_time_ns: i64,

    /// 机械臂复位/准备好下一次抓取时刻 (纳秒时间戳)
    pub ready_for_next_time_ns: i64,

    /// 端到端执行时间 (单位: s)
    pub execution_time_s: f64,

    /// 任务ID
    pub task_id: std::string::String,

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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::EndToEndTime::default())
  }
}

impl rosidl_runtime_rs::Message for EndToEndTime {
  type RmwMsg = super::msg::rmw::EndToEndTime;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        command_received_time_ns: msg.command_received_time_ns,
        ready_for_next_time_ns: msg.ready_for_next_time_ns,
        execution_time_s: msg.execution_time_s,
        task_id: msg.task_id.as_str().into(),
        perception_time_s: msg.perception_time_s,
        planning_time_s: msg.planning_time_s,
        execution_time_s_detail: msg.execution_time_s_detail,
        placement_time_s: msg.placement_time_s,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
      command_received_time_ns: msg.command_received_time_ns,
      ready_for_next_time_ns: msg.ready_for_next_time_ns,
      execution_time_s: msg.execution_time_s,
        task_id: msg.task_id.as_str().into(),
      perception_time_s: msg.perception_time_s,
      planning_time_s: msg.planning_time_s,
      execution_time_s_detail: msg.execution_time_s_detail,
      placement_time_s: msg.placement_time_s,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      command_received_time_ns: msg.command_received_time_ns,
      ready_for_next_time_ns: msg.ready_for_next_time_ns,
      execution_time_s: msg.execution_time_s,
      task_id: msg.task_id.to_string(),
      perception_time_s: msg.perception_time_s,
      planning_time_s: msg.planning_time_s,
      execution_time_s_detail: msg.execution_time_s_detail,
      placement_time_s: msg.placement_time_s,
    }
  }
}


// Corresponds to dexbot_interfaces_tool__msg__FruitLossRate
/// 抓取执行层指标消息
/// 水果损失率

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct FruitLossRate {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,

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
    pub start_time: builtin_interfaces::msg::Time,


    // This member is not documented.
    #[allow(missing_docs)]
    pub end_time: builtin_interfaces::msg::Time,

}



impl Default for FruitLossRate {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::FruitLossRate::default())
  }
}

impl rosidl_runtime_rs::Message for FruitLossRate {
  type RmwMsg = super::msg::rmw::FruitLossRate;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        total_fruits: msg.total_fruits,
        damaged_fruits: msg.damaged_fruits,
        crushed_fruits: msg.crushed_fruits,
        dropped_fruits: msg.dropped_fruits,
        loss_rate: msg.loss_rate,
        start_time: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Owned(msg.start_time)).into_owned(),
        end_time: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Owned(msg.end_time)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
      total_fruits: msg.total_fruits,
      damaged_fruits: msg.damaged_fruits,
      crushed_fruits: msg.crushed_fruits,
      dropped_fruits: msg.dropped_fruits,
      loss_rate: msg.loss_rate,
        start_time: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Borrowed(&msg.start_time)).into_owned(),
        end_time: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Borrowed(&msg.end_time)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      total_fruits: msg.total_fruits,
      damaged_fruits: msg.damaged_fruits,
      crushed_fruits: msg.crushed_fruits,
      dropped_fruits: msg.dropped_fruits,
      loss_rate: msg.loss_rate,
      start_time: builtin_interfaces::msg::Time::from_rmw_message(msg.start_time),
      end_time: builtin_interfaces::msg::Time::from_rmw_message(msg.end_time),
    }
  }
}


// Corresponds to dexbot_interfaces_tool__msg__GraspSuccessRate
/// 抓取执行层指标消息
/// 抓取成功率

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GraspSuccessRate {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,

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
    pub start_time: builtin_interfaces::msg::Time,


    // This member is not documented.
    #[allow(missing_docs)]
    pub end_time: builtin_interfaces::msg::Time,

}



impl Default for GraspSuccessRate {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::GraspSuccessRate::default())
  }
}

impl rosidl_runtime_rs::Message for GraspSuccessRate {
  type RmwMsg = super::msg::rmw::GraspSuccessRate;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        total_attempts: msg.total_attempts,
        successful_grasps: msg.successful_grasps,
        failed_grasps: msg.failed_grasps,
        missed_grasps: msg.missed_grasps,
        drops: msg.drops,
        damages: msg.damages,
        placement_errors: msg.placement_errors,
        success_rate: msg.success_rate,
        start_time: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Owned(msg.start_time)).into_owned(),
        end_time: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Owned(msg.end_time)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
      total_attempts: msg.total_attempts,
      successful_grasps: msg.successful_grasps,
      failed_grasps: msg.failed_grasps,
      missed_grasps: msg.missed_grasps,
      drops: msg.drops,
      damages: msg.damages,
      placement_errors: msg.placement_errors,
      success_rate: msg.success_rate,
        start_time: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Borrowed(&msg.start_time)).into_owned(),
        end_time: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Borrowed(&msg.end_time)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      total_attempts: msg.total_attempts,
      successful_grasps: msg.successful_grasps,
      failed_grasps: msg.failed_grasps,
      missed_grasps: msg.missed_grasps,
      drops: msg.drops,
      damages: msg.damages,
      placement_errors: msg.placement_errors,
      success_rate: msg.success_rate,
      start_time: builtin_interfaces::msg::Time::from_rmw_message(msg.start_time),
      end_time: builtin_interfaces::msg::Time::from_rmw_message(msg.end_time),
    }
  }
}


// Corresponds to dexbot_interfaces_tool__msg__PerceptionLatency
/// 感知层指标消息
/// 感知耗时

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PerceptionLatency {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,

    /// 图像捕获时刻 (纳秒时间戳)
    pub image_capture_time_ns: i64,

    /// 感知输出时刻 (纳秒时间戳)
    pub perception_output_time_ns: i64,

    /// 感知耗时 (单位: ms)
    pub latency_ms: f64,

    /// 处理的物体数量
    pub num_objects: i32,

    /// 帧ID
    pub frame_id: std::string::String,

}



impl Default for PerceptionLatency {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::PerceptionLatency::default())
  }
}

impl rosidl_runtime_rs::Message for PerceptionLatency {
  type RmwMsg = super::msg::rmw::PerceptionLatency;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        image_capture_time_ns: msg.image_capture_time_ns,
        perception_output_time_ns: msg.perception_output_time_ns,
        latency_ms: msg.latency_ms,
        num_objects: msg.num_objects,
        frame_id: msg.frame_id.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
      image_capture_time_ns: msg.image_capture_time_ns,
      perception_output_time_ns: msg.perception_output_time_ns,
      latency_ms: msg.latency_ms,
      num_objects: msg.num_objects,
        frame_id: msg.frame_id.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      image_capture_time_ns: msg.image_capture_time_ns,
      perception_output_time_ns: msg.perception_output_time_ns,
      latency_ms: msg.latency_ms,
      num_objects: msg.num_objects,
      frame_id: msg.frame_id.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_tool__msg__PerceptionOrientationError
/// 感知层指标消息
/// 姿态误差 (轴角表示)

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PerceptionOrientationError {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,

    /// 算法输出的旋转矩阵 (3x3, 行优先)
    pub predicted_rotation: [f64; 9],

    /// 真实旋转矩阵 (3x3, 行优先)
    pub ground_truth_rotation: [f64; 9],

    /// 姿态误差角 (单位: rad)
    pub orientation_error_rad: f64,

    /// 姿态误差角 (单位: degree)
    pub orientation_error_deg: f64,

    /// 物体ID
    pub object_id: std::string::String,

}



impl Default for PerceptionOrientationError {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::PerceptionOrientationError::default())
  }
}

impl rosidl_runtime_rs::Message for PerceptionOrientationError {
  type RmwMsg = super::msg::rmw::PerceptionOrientationError;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        predicted_rotation: msg.predicted_rotation,
        ground_truth_rotation: msg.ground_truth_rotation,
        orientation_error_rad: msg.orientation_error_rad,
        orientation_error_deg: msg.orientation_error_deg,
        object_id: msg.object_id.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
        predicted_rotation: msg.predicted_rotation,
        ground_truth_rotation: msg.ground_truth_rotation,
      orientation_error_rad: msg.orientation_error_rad,
      orientation_error_deg: msg.orientation_error_deg,
        object_id: msg.object_id.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      predicted_rotation: msg.predicted_rotation,
      ground_truth_rotation: msg.ground_truth_rotation,
      orientation_error_rad: msg.orientation_error_rad,
      orientation_error_deg: msg.orientation_error_deg,
      object_id: msg.object_id.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_tool__msg__PerceptionPositionError
/// 感知层指标消息
/// 物体中心位置误差

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PerceptionPositionError {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,

    /// 算法输出的物体中心坐标 (相机坐标系)
    pub predicted_position: geometry_msgs::msg::Point,

    /// 真实物体中心坐标 (相机坐标系)
    pub ground_truth_position: geometry_msgs::msg::Point,

    /// 位置误差 (欧氏距离, 单位: m)
    pub position_error: f64,

    /// 物体ID (用于追踪)
    pub object_id: std::string::String,

}



impl Default for PerceptionPositionError {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::PerceptionPositionError::default())
  }
}

impl rosidl_runtime_rs::Message for PerceptionPositionError {
  type RmwMsg = super::msg::rmw::PerceptionPositionError;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        predicted_position: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Owned(msg.predicted_position)).into_owned(),
        ground_truth_position: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Owned(msg.ground_truth_position)).into_owned(),
        position_error: msg.position_error,
        object_id: msg.object_id.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
        predicted_position: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Borrowed(&msg.predicted_position)).into_owned(),
        ground_truth_position: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Borrowed(&msg.ground_truth_position)).into_owned(),
      position_error: msg.position_error,
        object_id: msg.object_id.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      predicted_position: geometry_msgs::msg::Point::from_rmw_message(msg.predicted_position),
      ground_truth_position: geometry_msgs::msg::Point::from_rmw_message(msg.ground_truth_position),
      position_error: msg.position_error,
      object_id: msg.object_id.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_tool__msg__PlacementAccuracy
/// 抓取执行层指标消息
/// 放置精度

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct PlacementAccuracy {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,

    /// 目标位置
    pub target_position: geometry_msgs::msg::Point,

    /// 实际位置
    pub actual_position: geometry_msgs::msg::Point,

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
    pub task_id: std::string::String,

}



impl Default for PlacementAccuracy {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::PlacementAccuracy::default())
  }
}

impl rosidl_runtime_rs::Message for PlacementAccuracy {
  type RmwMsg = super::msg::rmw::PlacementAccuracy;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        target_position: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Owned(msg.target_position)).into_owned(),
        actual_position: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Owned(msg.actual_position)).into_owned(),
        position_error_m: msg.position_error_m,
        target_angle_rad: msg.target_angle_rad,
        actual_angle_rad: msg.actual_angle_rad,
        angle_error_rad: msg.angle_error_rad,
        angle_error_deg: msg.angle_error_deg,
        meets_threshold: msg.meets_threshold,
        task_id: msg.task_id.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
        target_position: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Borrowed(&msg.target_position)).into_owned(),
        actual_position: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Borrowed(&msg.actual_position)).into_owned(),
      position_error_m: msg.position_error_m,
      target_angle_rad: msg.target_angle_rad,
      actual_angle_rad: msg.actual_angle_rad,
      angle_error_rad: msg.angle_error_rad,
      angle_error_deg: msg.angle_error_deg,
      meets_threshold: msg.meets_threshold,
        task_id: msg.task_id.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      target_position: geometry_msgs::msg::Point::from_rmw_message(msg.target_position),
      actual_position: geometry_msgs::msg::Point::from_rmw_message(msg.actual_position),
      position_error_m: msg.position_error_m,
      target_angle_rad: msg.target_angle_rad,
      actual_angle_rad: msg.actual_angle_rad,
      angle_error_rad: msg.angle_error_rad,
      angle_error_deg: msg.angle_error_deg,
      meets_threshold: msg.meets_threshold,
      task_id: msg.task_id.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_tool__msg__SystemStability
/// 抓取执行层指标消息
/// 系统稳定性 (MTBF)

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct SystemStability {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,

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
    pub start_time: builtin_interfaces::msg::Time,


    // This member is not documented.
    #[allow(missing_docs)]
    pub end_time: builtin_interfaces::msg::Time,

}



impl Default for SystemStability {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::SystemStability::default())
  }
}

impl rosidl_runtime_rs::Message for SystemStability {
  type RmwMsg = super::msg::rmw::SystemStability;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        total_runtime_hours: msg.total_runtime_hours,
        num_failures: msg.num_failures,
        mtbf_hours: msg.mtbf_hours,
        intervention_frequency: msg.intervention_frequency,
        software_crashes: msg.software_crashes,
        hardware_failures: msg.hardware_failures,
        emergency_stops: msg.emergency_stops,
        manual_resets: msg.manual_resets,
        start_time: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Owned(msg.start_time)).into_owned(),
        end_time: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Owned(msg.end_time)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
      total_runtime_hours: msg.total_runtime_hours,
      num_failures: msg.num_failures,
      mtbf_hours: msg.mtbf_hours,
      intervention_frequency: msg.intervention_frequency,
      software_crashes: msg.software_crashes,
      hardware_failures: msg.hardware_failures,
      emergency_stops: msg.emergency_stops,
      manual_resets: msg.manual_resets,
        start_time: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Borrowed(&msg.start_time)).into_owned(),
        end_time: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Borrowed(&msg.end_time)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      total_runtime_hours: msg.total_runtime_hours,
      num_failures: msg.num_failures,
      mtbf_hours: msg.mtbf_hours,
      intervention_frequency: msg.intervention_frequency,
      software_crashes: msg.software_crashes,
      hardware_failures: msg.hardware_failures,
      emergency_stops: msg.emergency_stops,
      manual_resets: msg.manual_resets,
      start_time: builtin_interfaces::msg::Time::from_rmw_message(msg.start_time),
      end_time: builtin_interfaces::msg::Time::from_rmw_message(msg.end_time),
    }
  }
}


// Corresponds to dexbot_interfaces_tool__msg__TaskState
/// TaskState - 任务状态消息
/// 用于评估系统的观察者模式，跟踪pick-place任务的状态转换

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct TaskState {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,

    /// 任务状态
    /// IDLE, DETECTING, PLANNING_GRASP, GRASPING, LIFTING, PLANNING_PLACE, PLACING, COMPLETED, FAILED
    pub state: std::string::String,

    /// 前一个状态
    pub previous_state: std::string::String,

    /// 状态转换时间
    /// 进入当前状态的时间
    pub state_entry_time: builtin_interfaces::msg::Time,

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
    pub task_id: std::string::String,

    /// 物体ID
    pub object_id: u32,

}



impl Default for TaskState {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::TaskState::default())
  }
}

impl rosidl_runtime_rs::Message for TaskState {
  type RmwMsg = super::msg::rmw::TaskState;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        state: msg.state.as_str().into(),
        previous_state: msg.previous_state.as_str().into(),
        state_entry_time: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Owned(msg.state_entry_time)).into_owned(),
        state_duration: msg.state_duration,
        detection_duration: msg.detection_duration,
        grasp_planning_duration: msg.grasp_planning_duration,
        grasp_execution_duration: msg.grasp_execution_duration,
        place_planning_duration: msg.place_planning_duration,
        place_execution_duration: msg.place_execution_duration,
        task_id: msg.task_id.as_str().into(),
        object_id: msg.object_id,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
        state: msg.state.as_str().into(),
        previous_state: msg.previous_state.as_str().into(),
        state_entry_time: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Borrowed(&msg.state_entry_time)).into_owned(),
      state_duration: msg.state_duration,
      detection_duration: msg.detection_duration,
      grasp_planning_duration: msg.grasp_planning_duration,
      grasp_execution_duration: msg.grasp_execution_duration,
      place_planning_duration: msg.place_planning_duration,
      place_execution_duration: msg.place_execution_duration,
        task_id: msg.task_id.as_str().into(),
      object_id: msg.object_id,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      state: msg.state.to_string(),
      previous_state: msg.previous_state.to_string(),
      state_entry_time: builtin_interfaces::msg::Time::from_rmw_message(msg.state_entry_time),
      state_duration: msg.state_duration,
      detection_duration: msg.detection_duration,
      grasp_planning_duration: msg.grasp_planning_duration,
      grasp_execution_duration: msg.grasp_execution_duration,
      place_planning_duration: msg.place_planning_duration,
      place_execution_duration: msg.place_execution_duration,
      task_id: msg.task_id.to_string(),
      object_id: msg.object_id,
    }
  }
}


// Corresponds to dexbot_interfaces_tool__msg__TrajectorySmoothness
/// 抓取执行层指标消息
/// 机械臂轨迹平滑度

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct TrajectorySmoothness {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,

    /// 加加速度 RMS 值 (单位: m/s^3)
    pub jerk_rms: f64,

    /// 轨迹采样点数量
    pub num_samples: i32,

    /// 采样时间间隔 (单位: s)
    pub sampling_interval_s: f64,

    /// 轨迹ID
    pub trajectory_id: std::string::String,

    /// 最大加加速度 (单位: m/s^3)
    pub max_jerk: f64,

    /// 平均加加速度 (单位: m/s^3)
    pub mean_jerk: f64,

}



impl Default for TrajectorySmoothness {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::TrajectorySmoothness::default())
  }
}

impl rosidl_runtime_rs::Message for TrajectorySmoothness {
  type RmwMsg = super::msg::rmw::TrajectorySmoothness;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        jerk_rms: msg.jerk_rms,
        num_samples: msg.num_samples,
        sampling_interval_s: msg.sampling_interval_s,
        trajectory_id: msg.trajectory_id.as_str().into(),
        max_jerk: msg.max_jerk,
        mean_jerk: msg.mean_jerk,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
      jerk_rms: msg.jerk_rms,
      num_samples: msg.num_samples,
      sampling_interval_s: msg.sampling_interval_s,
        trajectory_id: msg.trajectory_id.as_str().into(),
      max_jerk: msg.max_jerk,
      mean_jerk: msg.mean_jerk,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      jerk_rms: msg.jerk_rms,
      num_samples: msg.num_samples,
      sampling_interval_s: msg.sampling_interval_s,
      trajectory_id: msg.trajectory_id.to_string(),
      max_jerk: msg.max_jerk,
      mean_jerk: msg.mean_jerk,
    }
  }
}


