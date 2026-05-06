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
            "sam3_detector_node = dexbot_middle_layer.sam3_detector_node:main",
            "pose_estimator_node = dexbot_middle_layer.pose_estimator_node:main",
            "pick_place_action_server = dexbot_middle_layer.pick_place_action_server:main",
            "xcore_move_to_xyz_node = dexbot_middle_layer.xcore_goal_sender.send_cartesian_goal:main",
        ],
    },
)
