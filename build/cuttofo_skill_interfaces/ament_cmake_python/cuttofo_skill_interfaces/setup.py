from setuptools import find_packages
from setuptools import setup

setup(
    name='cuttofo_skill_interfaces',
    version='0.1.0',
    packages=find_packages(
        include=('cuttofo_skill_interfaces', 'cuttofo_skill_interfaces.*')),
)
