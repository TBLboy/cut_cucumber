from setuptools import find_packages, setup

package_name = 'dexbot_toolbox'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='kim',
    maintainer_email='2271600191@qq.com',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "camera_viewer_node = dexbot_toolbox.visualization.camera_viewer_node:main",
            "metrics_publisher = dexbot_toolbox.metrics.metrics_publisher:main",
            "metrics_collector_node = dexbot_toolbox.metrics.metrics_collector_node:main",
            "end_to_end_time_observer = dexbot_toolbox.observers.end_to_end_time_observer:main",
            "grasp_success_observer = dexbot_toolbox.observers.grasp_success_observer:main",
            "perception_latency_observer = dexbot_toolbox.observers.perception_latency_observer:main",
            "placement_accuracy_observer = dexbot_toolbox.observers.placement_accuracy_observer:main",
            "trajectory_smoothness_observer = dexbot_toolbox.observers.trajectory_smoothness_observer:main",
            "move_to_xyz_node = dexbot_toolbox.goal_sender.send_cartesian_goal:main",
            "calibration_test_node = dexbot_toolbox.test_calibration:main",
            "aruco_detector_node = dexbot_toolbox.calibration.aruco_detector_node:main",
            "hand_eye_calibration_node = dexbot_toolbox.calibration.hand_eye_calibration_node:main",
            "hand_eye_static_tf_publisher = dexbot_toolbox.calibration.hand_eye_static_tf_publisher:main",
            "arm_hand_gui = dexbot_toolbox.gui.arm_hand_gui:main",
            "hand_eye_replay_gui = dexbot_toolbox.gui.hand_eye_replay_gui:main",
        ],
    },
)
