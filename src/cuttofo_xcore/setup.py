import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'cuttofo_xcore'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'config'),
            glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='tbl',
    maintainer_email='tbl@todo.todo',
    description='xCore tofu cutting: perception-to-motion Phase 2 pipeline',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'tofu_state_node = cuttofo_xcore.tofu_state_node:main',
            'knife_prepare_action_server = cuttofo_xcore.knife_prepare_action_server:main',
            'tofu_cut_coordinator_node = cuttofo_xcore.tofu_cut_coordinator_node:main',
            'execute_prepare_pose = cuttofo_xcore.execute_prepare_pose:main',
            'viz_hand_joint_bridge = cuttofo_xcore.viz_hand_joint_bridge:main',
            'tofu_visualizer_node = cuttofo_xcore.tofu_visualizer_node:main',
            'calibrate_tcp_offset = cuttofo_xcore.calibrate_tcp_offset:main',
            'phase1_monitor_node = cuttofo_xcore.phase1_monitor_node:main',
            'phase1_grab_lifecycle_node = cuttofo_xcore.phase1_grab_lifecycle_node:main',
            'phase_manager_node = cuttofo_xcore.phase_manager_node:main',
            'knife_cut_action_server = cuttofo_xcore.knife_cut_action_server:main',
        ],
    },
)
