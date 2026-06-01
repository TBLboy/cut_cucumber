from setuptools import find_packages
from setuptools import setup

setup(
    name='dexbot_interfaces_mid',
    version='0.0.0',
    packages=find_packages(
        include=('dexbot_interfaces_mid', 'dexbot_interfaces_mid.*')),
)
