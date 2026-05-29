import os
from glob import glob

from setuptools import find_packages, setup

package_name = "cuttofo_skill_handle_approach"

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
    description="CutTofo phase-1 handle approach skill",
    license="Apache-2.0",
    entry_points={
        "console_scripts": [
            "handle_approach_node = cuttofo_skill_handle_approach.handle_approach_node:main",
        ],
    },
)
