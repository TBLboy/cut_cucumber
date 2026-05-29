import os
from glob import glob

from setuptools import find_packages, setup

package_name = "cuttofo_skill_cucumber_hold"

setup(
    name=package_name,
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        (os.path.join("share", package_name, "launch"), glob("launch/*.launch.py")),
        (os.path.join("share", package_name, "config"), glob("config/*.yaml")),
        (os.path.join("share", package_name, "mujoco_sim"), glob("../../toolbox/ar5_dual_arm_bringup/mujoco_sim/*.py")),
        (os.path.join("share", package_name, "mujoco_sim"), ["../../toolbox/ar5_dual_arm_bringup/mujoco_sim/AR5_dual_W4C1C1.urdf"]),
        (os.path.join("share", package_name, "mujoco_sim/launch"), glob("../../toolbox/ar5_dual_arm_bringup/mujoco_sim/launch/*.py")),
        (os.path.join("share", package_name, "mujoco_sim/config"), glob("../../toolbox/ar5_dual_arm_bringup/mujoco_sim/config/*.yaml")),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="kim",
    maintainer_email="2271600191@qq.com",
    description="CutTofo left-arm cucumber hold skill",
    license="Apache-2.0",
    entry_points={
        "console_scripts": [
            "cucumber_hold_node = cuttofo_skill_cucumber_hold.cucumber_hold_node:main",
            "mujoco_bridge_node = cuttofo_skill_cucumber_hold.mujoco_bridge_launcher:main",
        ],
    },
)
