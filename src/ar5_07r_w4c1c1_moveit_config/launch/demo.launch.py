"""MoveIt 2 demo: ros2_control (mock hardware), move_group, RViz2."""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import TimerAction
from launch_ros.actions import Node
from moveit_configs_utils import MoveItConfigsBuilder


def generate_launch_description():
    moveit_config = (
        MoveItConfigsBuilder('ar5_07r_w4c1c1', package_name='ar5_07r_w4c1c1_moveit_config')
        .robot_description(file_path='config/ar5_07r_w4c1c1.urdf.xacro')
        .robot_description_semantic(file_path='config/ar5_07r_w4c1c1.srdf')
        .robot_description_kinematics(file_path='config/kinematics.yaml')
        .joint_limits(file_path='config/joint_limits.yaml')
        .trajectory_execution(file_path='config/moveit_controllers.yaml')
        .planning_pipelines(pipelines=['ompl'])
        .to_moveit_configs()
    )

    ros2_controllers_path = os.path.join(
        get_package_share_directory('ar5_07r_w4c1c1_moveit_config'),
        'config',
        'ros2_controllers.yaml',
    )

    ros2_control_node = Node(
        package='controller_manager',
        executable='ros2_control_node',
        parameters=[
            moveit_config.robot_description,
            ros2_controllers_path,
        ],
        output='both',
    )

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='both',
        parameters=[moveit_config.robot_description],
    )

    run_move_group = Node(
        package='moveit_ros_move_group',
        executable='move_group',
        output='screen',
        parameters=[moveit_config.to_dict()],
    )

    rviz_cfg = os.path.join(
        get_package_share_directory('ar5_07r_w4c1c1_moveit_config'),
        'rviz',
        'moveit.rviz',
    )

    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='log',
        arguments=['-d', rviz_cfg],
        parameters=[
            moveit_config.robot_description,
            moveit_config.robot_description_semantic,
            moveit_config.planning_pipelines,
            moveit_config.robot_description_kinematics,
        ],
    )

    joint_state_broadcaster_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=[
            'joint_state_broadcaster',
            '--controller-manager',
            '/controller_manager',
        ],
    )

    arm_controller_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=[
            'ar5_arm_controller',
            '--controller-manager',
            '/controller_manager',
        ],
    )

    delayed_spawners = TimerAction(
        period=3.0,
        actions=[joint_state_broadcaster_spawner, arm_controller_spawner],
    )

    return LaunchDescription(
        [
            ros2_control_node,
            robot_state_publisher,
            run_move_group,
            rviz_node,
            delayed_spawners,
        ]
    )
