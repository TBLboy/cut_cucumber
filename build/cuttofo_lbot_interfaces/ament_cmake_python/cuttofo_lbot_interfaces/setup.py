from setuptools import find_packages
from setuptools import setup

setup(
    name='cuttofo_lbot_interfaces',
    version='0.0.0',
    packages=find_packages(
        include=('cuttofo_lbot_interfaces', 'cuttofo_lbot_interfaces.*')),
)
