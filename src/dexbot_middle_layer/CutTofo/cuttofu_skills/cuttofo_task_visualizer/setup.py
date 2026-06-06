import os
from glob import glob

from setuptools import find_packages, setup

package_name = "cuttofo_task_visualizer"


def package_tree(directory: str):
    entries = []
    for root, _, files in os.walk(directory):
        if not files:
            continue
        install_dir = os.path.join("share", package_name, root)
        paths = [os.path.join(root, name) for name in files]
        entries.append((install_dir, paths))
    return entries

setup(
    name=package_name,
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        (os.path.join("share", package_name, "launch"), glob("launch/*.launch.py")),
        (os.path.join("share", package_name, "config"), glob("config/*.yaml")),
    ]
    + package_tree("rviz")
    + package_tree("urdf"),
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="kim",
    maintainer_email="2271600191@qq.com",
    description="CutTofo generic task visualizer (complete display: RViz + robot model + markers)",
    license="Apache-2.0",
    entry_points={
        "console_scripts": [
            "task_visualizer_node = cuttofo_task_visualizer.task_visualizer_node:main",
            "viz_hand_joint_bridge = cuttofo_task_visualizer.viz_hand_joint_bridge:main",
            "joint_state_gui = cuttofo_task_visualizer.joint_state_gui:main",
        ],
    },
)
