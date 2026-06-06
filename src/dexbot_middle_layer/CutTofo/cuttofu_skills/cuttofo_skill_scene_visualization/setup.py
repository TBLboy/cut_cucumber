import os
from glob import glob

from setuptools import find_packages, setup

package_name = "cuttofo_skill_scene_visualization"

def package_files(directory):
    paths = []
    for path, _, filenames in os.walk(directory):
        if not filenames:
            continue
        install_dir = os.path.join("share", package_name, path)
        paths.append((install_dir, [os.path.join(path, name) for name in filenames]))
    return paths

setup(
    name=package_name,
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        (os.path.join("share", package_name, "launch"), glob("launch/*.launch.py")),
        (os.path.join("share", package_name, "config"), glob("config/*.yaml")),
        (os.path.join("share", package_name, "rviz"), glob("rviz/*")),
    ] + package_files("description"),
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="kim",
    maintainer_email="2271600191@qq.com",
    description="Self-contained RViz visualization skill package for CutTofo.",
    license="Apache-2.0",
    entry_points={
        "console_scripts": [
            "scene_visualization_node = cuttofo_skill_scene_visualization.scene_visualization_node:main",
            "viz_hand_joint_bridge = cuttofo_skill_scene_visualization.viz_hand_joint_bridge:main",
        ],
    },
)
