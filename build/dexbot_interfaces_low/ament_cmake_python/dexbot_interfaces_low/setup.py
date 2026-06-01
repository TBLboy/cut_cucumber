from setuptools import find_packages
from setuptools import setup

setup(
    name='dexbot_interfaces_low',
    version='0.0.0',
    packages=find_packages(
        include=('dexbot_interfaces_low', 'dexbot_interfaces_low.*')),
)
