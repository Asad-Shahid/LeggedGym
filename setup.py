from setuptools import find_packages
from distutils.core import setup

setup(name='g1_rl',
      version='0.0.1',
      author='Asad-Shahid',
      license="BSD-3-Clause",
      packages=find_packages(),
      description='Train humanoid to do stuffs with RL',
      install_requires=['isaacgym', 'rsl-rl', 'matplotlib', 'numpy==1.20', 'tensorboard', 'mujoco==3.2.3', 'pyyaml'])
