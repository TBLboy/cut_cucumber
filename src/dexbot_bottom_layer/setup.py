from setuptools import find_packages, setup

package_name = 'dexbot_bottom_layer'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    include_package_data=False,
    package_data={
        'dexbot_bottom_layer.lbot_catch.arm_api.Python.lbot': [
            'libs/**/*.so',
            'libs/**/*.so.*',
        ],
    },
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
            "lbot_controller_node = dexbot_bottom_layer.lbot_controller_node:main",
            "xcore_controller_node = dexbot_bottom_layer.xcore_controller_node:main",
            "hand_bridge_node = dexbot_bottom_layer.hand_bridge_node:main",
            "camera_node = dexbot_bottom_layer.camera_node:main",
            "motion_planner_node = dexbot_bottom_layer.motion_planner_node:main",
        ],
    },
)
