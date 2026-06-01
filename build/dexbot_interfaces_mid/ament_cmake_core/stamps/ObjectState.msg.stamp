# ObjectState - 物体状态信息
# 设计原则：字段冗余，兼容多种算法

std_msgs/Header header

# 基础信息
uint32 id                           # 唯一物体ID
string class_id                     # 类别标识 (e.g., "strawberry", "banana")
float32 confidence                  # 识别置信度 (0.0-1.0)

# 位姿信息 (MUST)
geometry_msgs/Pose pose             # 6D位姿 (position + orientation)
geometry_msgs/Vector3 principal_axis  # 主轴方向 (长条物体)

# 视觉信息 (OPTIONAL)
sensor_msgs/Image mask_image        # 2D分割掩码
sensor_msgs/PointCloud2 point_cloud_fragment  # 局部点云

# 几何特征 (MAY)
float32[] geometric_features        # [半径, 长度, 宽度, 曲率, ...]
geometry_msgs/Point[] contact_points  # 推荐接触点

# 元数据
string algorithm_version            # 感知算法版本
float32 processing_time_ms          # 处理耗时
