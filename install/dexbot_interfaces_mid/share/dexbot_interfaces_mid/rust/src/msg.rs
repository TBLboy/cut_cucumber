#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};



// Corresponds to dexbot_interfaces_mid__msg__EpisodeMetrics
/// EpisodeMetrics - 单次抓取-放置的评估指标

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct EpisodeMetrics {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,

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
    pub experiment_id: std::string::String,

    /// 使用的模板ID
    pub template_id: std::string::String,

    /// 水果类别
    pub fruit_class: std::string::String,

}



impl Default for EpisodeMetrics {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::EpisodeMetrics::default())
  }
}

impl rosidl_runtime_rs::Message for EpisodeMetrics {
  type RmwMsg = super::msg::rmw::EpisodeMetrics;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        pick_success: msg.pick_success,
        place_success: msg.place_success,
        failure_code: msg.failure_code,
        execution_time_ms: msg.execution_time_ms,
        peak_force: msg.peak_force,
        peak_jerk: msg.peak_jerk,
        placement_error_m: msg.placement_error_m,
        placement_error_rad: msg.placement_error_rad,
        experiment_id: msg.experiment_id.as_str().into(),
        template_id: msg.template_id.as_str().into(),
        fruit_class: msg.fruit_class.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
      pick_success: msg.pick_success,
      place_success: msg.place_success,
      failure_code: msg.failure_code,
      execution_time_ms: msg.execution_time_ms,
      peak_force: msg.peak_force,
      peak_jerk: msg.peak_jerk,
      placement_error_m: msg.placement_error_m,
      placement_error_rad: msg.placement_error_rad,
        experiment_id: msg.experiment_id.as_str().into(),
        template_id: msg.template_id.as_str().into(),
        fruit_class: msg.fruit_class.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      pick_success: msg.pick_success,
      place_success: msg.place_success,
      failure_code: msg.failure_code,
      execution_time_ms: msg.execution_time_ms,
      peak_force: msg.peak_force,
      peak_jerk: msg.peak_jerk,
      placement_error_m: msg.placement_error_m,
      placement_error_rad: msg.placement_error_rad,
      experiment_id: msg.experiment_id.to_string(),
      template_id: msg.template_id.to_string(),
      fruit_class: msg.fruit_class.to_string(),
    }
  }
}


// Corresponds to dexbot_interfaces_mid__msg__GraspCandidate
/// GraspCandidate - 抓取候选方案

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GraspCandidate {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,

    /// 抓取位姿 (MUST)
    /// 抓取位姿
    pub grasp_pose: geometry_msgs::msg::Pose,

    /// 接近方向 (法向量)
    pub approach_vector: geometry_msgs::msg::Vector3,

    /// 撤离方向
    pub retreat_vector: geometry_msgs::msg::Vector3,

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
    pub contact_points: Vec<geometry_msgs::msg::Point>,

    /// 元数据
    /// 使用的模板ID
    pub template_id: std::string::String,

    /// 抓取质量评分 (0.0-1.0)
    pub quality_score: f32,

}



impl Default for GraspCandidate {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::GraspCandidate::default())
  }
}

impl rosidl_runtime_rs::Message for GraspCandidate {
  type RmwMsg = super::msg::rmw::GraspCandidate;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        grasp_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Owned(msg.grasp_pose)).into_owned(),
        approach_vector: geometry_msgs::msg::Vector3::into_rmw_message(std::borrow::Cow::Owned(msg.approach_vector)).into_owned(),
        retreat_vector: geometry_msgs::msg::Vector3::into_rmw_message(std::borrow::Cow::Owned(msg.retreat_vector)).into_owned(),
        force_threshold: msg.force_threshold,
        gripper_width: msg.gripper_width,
        stiffness: msg.stiffness,
        damping: msg.damping,
        contact_points: msg.contact_points
          .into_iter()
          .map(|elem| geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Owned(elem)).into_owned())
          .collect(),
        template_id: msg.template_id.as_str().into(),
        quality_score: msg.quality_score,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
        grasp_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Borrowed(&msg.grasp_pose)).into_owned(),
        approach_vector: geometry_msgs::msg::Vector3::into_rmw_message(std::borrow::Cow::Borrowed(&msg.approach_vector)).into_owned(),
        retreat_vector: geometry_msgs::msg::Vector3::into_rmw_message(std::borrow::Cow::Borrowed(&msg.retreat_vector)).into_owned(),
      force_threshold: msg.force_threshold,
      gripper_width: msg.gripper_width,
      stiffness: msg.stiffness,
      damping: msg.damping,
        contact_points: msg.contact_points
          .iter()
          .map(|elem| geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Borrowed(elem)).into_owned())
          .collect(),
        template_id: msg.template_id.as_str().into(),
      quality_score: msg.quality_score,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      grasp_pose: geometry_msgs::msg::Pose::from_rmw_message(msg.grasp_pose),
      approach_vector: geometry_msgs::msg::Vector3::from_rmw_message(msg.approach_vector),
      retreat_vector: geometry_msgs::msg::Vector3::from_rmw_message(msg.retreat_vector),
      force_threshold: msg.force_threshold,
      gripper_width: msg.gripper_width,
      stiffness: msg.stiffness,
      damping: msg.damping,
      contact_points: msg.contact_points
          .into_iter()
          .map(geometry_msgs::msg::Point::from_rmw_message)
          .collect(),
      template_id: msg.template_id.to_string(),
      quality_score: msg.quality_score,
    }
  }
}


// Corresponds to dexbot_interfaces_mid__msg__GraspResult
/// GraspResult - 抓取结果消息
/// 用于评估系统的观察者模式，核心节点发布此消息作为"契约"

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GraspResult {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,

    /// 抓取结果
    /// 抓取是否成功
    pub success: bool,

    /// 失败类型 (仅当success=false时有效)
    /// NONE, MISSED, DROP, DAMAGE, PLACEMENT
    pub failure_type: std::string::String,

    /// NONE: 成功
    /// MISSED: 空抓（爪子闭合时未抓到水果）
    /// DROP: 掉落（抓取过程中或运输过程中水果掉落）
    /// DAMAGE: 损伤（抓取力度过大导致水果被抓烂）
    /// PLACEMENT: 放置偏差（放置位姿偏差极大导致堆叠倒塌或滑出）
    /// 时间信息
    /// 抓取任务开始时间
    pub start_time: builtin_interfaces::msg::Time,

    /// 抓取任务结束时间
    pub end_time: builtin_interfaces::msg::Time,

    /// 位姿信息 (用于放置精度评估)
    /// 目标放置位姿
    pub target_pose: geometry_msgs::msg::Pose,

    /// 实际放置位姿
    pub actual_pose: geometry_msgs::msg::Pose,

    /// 元数据
    /// 任务ID
    pub task_id: std::string::String,

    /// 物体ID
    pub object_id: u32,

}



impl Default for GraspResult {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::GraspResult::default())
  }
}

impl rosidl_runtime_rs::Message for GraspResult {
  type RmwMsg = super::msg::rmw::GraspResult;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        success: msg.success,
        failure_type: msg.failure_type.as_str().into(),
        start_time: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Owned(msg.start_time)).into_owned(),
        end_time: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Owned(msg.end_time)).into_owned(),
        target_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Owned(msg.target_pose)).into_owned(),
        actual_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Owned(msg.actual_pose)).into_owned(),
        task_id: msg.task_id.as_str().into(),
        object_id: msg.object_id,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
      success: msg.success,
        failure_type: msg.failure_type.as_str().into(),
        start_time: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Borrowed(&msg.start_time)).into_owned(),
        end_time: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Borrowed(&msg.end_time)).into_owned(),
        target_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Borrowed(&msg.target_pose)).into_owned(),
        actual_pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Borrowed(&msg.actual_pose)).into_owned(),
        task_id: msg.task_id.as_str().into(),
      object_id: msg.object_id,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      success: msg.success,
      failure_type: msg.failure_type.to_string(),
      start_time: builtin_interfaces::msg::Time::from_rmw_message(msg.start_time),
      end_time: builtin_interfaces::msg::Time::from_rmw_message(msg.end_time),
      target_pose: geometry_msgs::msg::Pose::from_rmw_message(msg.target_pose),
      actual_pose: geometry_msgs::msg::Pose::from_rmw_message(msg.actual_pose),
      task_id: msg.task_id.to_string(),
      object_id: msg.object_id,
    }
  }
}


// Corresponds to dexbot_interfaces_mid__msg__ObjectState
/// ObjectState - 物体状态信息
/// 设计原则：字段冗余，兼容多种算法

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ObjectState {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,

    /// 基础信息
    /// 唯一物体ID
    pub id: u32,

    /// 类别标识 (e.g., "strawberry", "banana")
    pub class_id: std::string::String,

    /// 识别置信度 (0.0-1.0)
    pub confidence: f32,

    /// 位姿信息 (MUST)
    /// 6D位姿 (position + orientation)
    pub pose: geometry_msgs::msg::Pose,

    /// 主轴方向 (长条物体)
    pub principal_axis: geometry_msgs::msg::Vector3,

    /// 视觉信息 (OPTIONAL)
    /// 2D分割掩码
    pub mask_image: sensor_msgs::msg::Image,

    /// 局部点云
    pub point_cloud_fragment: sensor_msgs::msg::PointCloud2,

    /// 几何特征 (MAY)
    /// [半径, 长度, 宽度, 曲率, ...]
    pub geometric_features: Vec<f32>,

    /// 推荐接触点
    pub contact_points: Vec<geometry_msgs::msg::Point>,

    /// 元数据
    /// 感知算法版本
    pub algorithm_version: std::string::String,

    /// 处理耗时
    pub processing_time_ms: f32,

}



impl Default for ObjectState {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::ObjectState::default())
  }
}

impl rosidl_runtime_rs::Message for ObjectState {
  type RmwMsg = super::msg::rmw::ObjectState;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        id: msg.id,
        class_id: msg.class_id.as_str().into(),
        confidence: msg.confidence,
        pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Owned(msg.pose)).into_owned(),
        principal_axis: geometry_msgs::msg::Vector3::into_rmw_message(std::borrow::Cow::Owned(msg.principal_axis)).into_owned(),
        mask_image: sensor_msgs::msg::Image::into_rmw_message(std::borrow::Cow::Owned(msg.mask_image)).into_owned(),
        point_cloud_fragment: sensor_msgs::msg::PointCloud2::into_rmw_message(std::borrow::Cow::Owned(msg.point_cloud_fragment)).into_owned(),
        geometric_features: msg.geometric_features.into(),
        contact_points: msg.contact_points
          .into_iter()
          .map(|elem| geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Owned(elem)).into_owned())
          .collect(),
        algorithm_version: msg.algorithm_version.as_str().into(),
        processing_time_ms: msg.processing_time_ms,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
      id: msg.id,
        class_id: msg.class_id.as_str().into(),
      confidence: msg.confidence,
        pose: geometry_msgs::msg::Pose::into_rmw_message(std::borrow::Cow::Borrowed(&msg.pose)).into_owned(),
        principal_axis: geometry_msgs::msg::Vector3::into_rmw_message(std::borrow::Cow::Borrowed(&msg.principal_axis)).into_owned(),
        mask_image: sensor_msgs::msg::Image::into_rmw_message(std::borrow::Cow::Borrowed(&msg.mask_image)).into_owned(),
        point_cloud_fragment: sensor_msgs::msg::PointCloud2::into_rmw_message(std::borrow::Cow::Borrowed(&msg.point_cloud_fragment)).into_owned(),
        geometric_features: msg.geometric_features.as_slice().into(),
        contact_points: msg.contact_points
          .iter()
          .map(|elem| geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Borrowed(elem)).into_owned())
          .collect(),
        algorithm_version: msg.algorithm_version.as_str().into(),
      processing_time_ms: msg.processing_time_ms,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      id: msg.id,
      class_id: msg.class_id.to_string(),
      confidence: msg.confidence,
      pose: geometry_msgs::msg::Pose::from_rmw_message(msg.pose),
      principal_axis: geometry_msgs::msg::Vector3::from_rmw_message(msg.principal_axis),
      mask_image: sensor_msgs::msg::Image::from_rmw_message(msg.mask_image),
      point_cloud_fragment: sensor_msgs::msg::PointCloud2::from_rmw_message(msg.point_cloud_fragment),
      geometric_features: msg.geometric_features
          .into_iter()
          .collect(),
      contact_points: msg.contact_points
          .into_iter()
          .map(geometry_msgs::msg::Point::from_rmw_message)
          .collect(),
      algorithm_version: msg.algorithm_version.to_string(),
      processing_time_ms: msg.processing_time_ms,
    }
  }
}


// Corresponds to dexbot_interfaces_mid__msg__ObjectStateArray
/// ObjectStateArray - 多物体状态数组

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ObjectStateArray {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,


    // This member is not documented.
    #[allow(missing_docs)]
    pub objects: Vec<super::msg::ObjectState>,

}



impl Default for ObjectStateArray {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::ObjectStateArray::default())
  }
}

impl rosidl_runtime_rs::Message for ObjectStateArray {
  type RmwMsg = super::msg::rmw::ObjectStateArray;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        objects: msg.objects
          .into_iter()
          .map(|elem| super::msg::ObjectState::into_rmw_message(std::borrow::Cow::Owned(elem)).into_owned())
          .collect(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
        objects: msg.objects
          .iter()
          .map(|elem| super::msg::ObjectState::into_rmw_message(std::borrow::Cow::Borrowed(elem)).into_owned())
          .collect(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      objects: msg.objects
          .into_iter()
          .map(super::msg::ObjectState::from_rmw_message)
          .collect(),
    }
  }
}


// Corresponds to dexbot_interfaces_mid__msg__ObstacleBox
/// 基座 Body_Base_link 下与坐标轴对齐的长方体避障区域（AABB）

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ObstacleBox {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,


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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::ObstacleBox::default())
  }
}

impl rosidl_runtime_rs::Message for ObstacleBox {
  type RmwMsg = super::msg::rmw::ObstacleBox;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        valid: msg.valid,
        min_x_m: msg.min_x_m,
        max_x_m: msg.max_x_m,
        min_y_m: msg.min_y_m,
        max_y_m: msg.max_y_m,
        min_z_m: msg.min_z_m,
        max_z_m: msg.max_z_m,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
      valid: msg.valid,
      min_x_m: msg.min_x_m,
      max_x_m: msg.max_x_m,
      min_y_m: msg.min_y_m,
      max_y_m: msg.max_y_m,
      min_z_m: msg.min_z_m,
      max_z_m: msg.max_z_m,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      valid: msg.valid,
      min_x_m: msg.min_x_m,
      max_x_m: msg.max_x_m,
      min_y_m: msg.min_y_m,
      max_y_m: msg.max_y_m,
      min_z_m: msg.min_z_m,
      max_z_m: msg.max_z_m,
    }
  }
}


// Corresponds to dexbot_interfaces_mid__msg__TableWorkspace
/// 基座系下桌面工作区（监控节点由 table 分割 + 深度估计后下发）

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct TableWorkspace {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,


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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::TableWorkspace::default())
  }
}

impl rosidl_runtime_rs::Message for TableWorkspace {
  type RmwMsg = super::msg::rmw::TableWorkspace;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        valid: msg.valid,
        table_surface_z_m: msg.table_surface_z_m,
        x_min_m: msg.x_min_m,
        x_max_m: msg.x_max_m,
        y_min_m: msg.y_min_m,
        y_max_m: msg.y_max_m,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
      valid: msg.valid,
      table_surface_z_m: msg.table_surface_z_m,
      x_min_m: msg.x_min_m,
      x_max_m: msg.x_max_m,
      y_min_m: msg.y_min_m,
      y_max_m: msg.y_max_m,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      valid: msg.valid,
      table_surface_z_m: msg.table_surface_z_m,
      x_min_m: msg.x_min_m,
      x_max_m: msg.x_max_m,
      y_min_m: msg.y_min_m,
      y_max_m: msg.y_max_m,
    }
  }
}


