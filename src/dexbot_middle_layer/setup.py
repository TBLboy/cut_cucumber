from setuptools import find_packages, setup

package_name = 'dexbot_middle_layer'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/dexbot_middle_layer/CutTofo', [
            'CutTofo/config/cut_tofu_phase3_sequence.json',
        ]),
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
            # ── Base nodes ──
            "sam3_detector_node = dexbot_middle_layer.sam3_detector_node:main",
            "pose_estimator_node = dexbot_middle_layer.pose_estimator_node:main",
            "pick_place_action_server = dexbot_middle_layer.pick_place_action_server:main",
            "xcore_move_to_xyz_node = dexbot_middle_layer.xcore_goal_sender.send_cartesian_goal:main",
            # ── CutTofo: follow / execution nodes ──
            "object_follow_tcp_node = CutTofo.ros.demo_follow_tcp_node:main",
            "xcore_follow_tcp_node = CutTofo.ros.xcore_follow_tcp_node:main",
            "xcore_follow_tcp_chain_node = CutTofo.ros.xcore_follow_tcp_chain_node:main",
            "xcore_follow_tcp_chain_node_new = CutTofo.ros.xcore_follow_tcp_chain_node_new:main",
            "xcore_follow_tcp_chain_node_movej = CutTofo.ros.xcore_follow_tcp_chain_node_movej:main",
            "xcore_follow_phase1_node = CutTofo.ros.xcore_follow_phase1_node:main",
            # ── CutTofo: monitor / coordination nodes ──
            "object_monitor_node = CutTofo.ros.demo_monitor_node:main",
            "xcore_monitor_node = CutTofo.ros.xcore_monitor_node:main",
            "xcore_monitor_handle_chain_node = CutTofo.ros.xcore_monitor_node:main",
            "xcore_monitor_handle_sequence_node = CutTofo.ros.xcore_monitor_handle_sequence_node:main",
            "xcore_monitor_phase1_node = CutTofo.ros.xcore_monitor_phase1_node:main",
            "cut_tofu_object_recognition_node = CutTofo.ros.cut_tofu_object_recognition_node:main",
            "xcore_monitor_handle_sequence_node_parallel = CutTofo.ros.xcore_monitor_handle_sequence_node_parallel:main",
            "xcore_follow_tcp_chain_node_parallel = CutTofo.ros.xcore_follow_tcp_chain_node_parallel:main",
            # ── CutTofo: demo / utility nodes ──
            "demo_xcore_movel = CutTofo.ros.demo_xcore_movel:main",
            "demo_xcore_movej = CutTofo.ros.demo_xcore_movej:main",
            "demo_xcore_rotate_pos_y_tcp = CutTofo.ros.demo_xcore_rotate_pos_y_tcp:main",
            "demo_xcore_rotate_elbow_range = CutTofo.ros.demo_xcore_rotate_elbow_range:main",
            "read_xcore_current_pose_6d = CutTofo.ros.read_xcore_current_pose_6d:main",
            "demo_ar5_left_tcp_y_ground_angle = CutTofo.ros.demo_ar5_left_tcp_y_ground_angle:main",
        ],
    },
)
