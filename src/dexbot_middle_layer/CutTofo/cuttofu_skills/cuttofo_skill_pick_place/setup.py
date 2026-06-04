import os
from glob import glob

from setuptools import find_packages, setup

package_name = "cuttofo_skill_pick_place"

setup(
    name=package_name,
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        (os.path.join("share", package_name, "launch"), glob("launch/*.launch.py")),
        (os.path.join("share", package_name, "config"), glob("config/*.yaml")),
        (os.path.join("share", package_name, "config"), glob("config/*.json")),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="kim",
    maintainer_email="2271600191@qq.com",
    description="CutTofo pick-and-place skill: left arm picks small ingredients → plate",
    license="Apache-2.0",
    entry_points={
        "console_scripts": [
            "pick_place_node = cuttofo_skill_pick_place.pick_place_node:main",
        ],
    },
)
