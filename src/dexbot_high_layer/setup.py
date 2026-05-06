from setuptools import find_packages, setup

package_name = 'dexbot_high_layer'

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
            "pick_place_action_client = dexbot_high_layer.pick_place_action_client:main",
            "slice_cucumber_slice_cycle_continuous_anchor_impedance = dexbot_high_layer.slice_cucumber.slice_cycle_continuous_anchor_impedance:main",
            "slice_cucumber_drag_hybrid_record = dexbot_high_layer.slice_cucumber.drag_hybrid_record:main",
            "slice_cucumber_reset_cut_and_home = dexbot_high_layer.slice_cucumber.reset_cut_and_home:main",
            "slice_cucumber_replay_joint_keyframes = dexbot_high_layer.slice_cucumber.replay_joint_keyframes:main",
            "slice_cucumber_direct_step_rt_shell = dexbot_high_layer.slice_cucumber.direct_step_rt_shell:main",
        ],
    },
)
