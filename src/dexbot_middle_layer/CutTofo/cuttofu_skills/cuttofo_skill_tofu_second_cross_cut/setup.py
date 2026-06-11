import os
from glob import glob

from setuptools import find_packages, setup

package_name = "cuttofo_skill_tofu_second_cross_cut"

setup(
    name=package_name,
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        (os.path.join("share", package_name, "launch"), glob("launch/*.launch.py")),
        (os.path.join("share", package_name, "config"), glob("config/*.yaml")),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="kim",
    maintainer_email="2271600191@qq.com",
    description="CutTofo tofu second cross cut skill",
    license="Apache-2.0",
    entry_points={
        "console_scripts": [
            "tofu_second_cross_cut_node = cuttofo_skill_tofu_second_cross_cut.tofu_second_cross_cut_node:main",
            "debug_hook_lift = cuttofo_skill_tofu_second_cross_cut.debug_hook_lift:main",
            "debug_left_handoff = cuttofo_skill_tofu_second_cross_cut.debug_left_handoff:main",
            "capture_left_handoff_flange_pose = cuttofo_skill_tofu_second_cross_cut.capture_left_handoff_flange_pose:main",
        ],
    },
)
