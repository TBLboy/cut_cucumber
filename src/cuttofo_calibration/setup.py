from glob import glob
import os
from setuptools import find_packages, setup

package_name = 'cuttofo_calibration'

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
    description='cuttofo_calibration — hand-eye calibration GUI for xCore',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'calibration_gui = cuttofo_calibration.view.calibration_gui:main',
            'camera_intrinsics_calibrator = cuttofo_calibration.scripts.camera_intrinsics_calibrator:main',
            'charuco_handeye_capture = cuttofo_calibration.scripts.charuco_capture_node:main',
            'charuco_handeye_solver = cuttofo_calibration.scripts.charuco_handeye_solver:main',
        ],
    },
)
