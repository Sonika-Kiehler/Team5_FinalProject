from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'dxl_control'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='sonika-kiehler',
    maintainer_email='sonika586@gmail.com',
    description='Team5_FinalProject',
    license='Apache-2.0',
    entry_points={
        'console_scripts': ['xl330_controller = dxl_control.xl330_controller:main', 'enscriber = dxl_control.enscriber:main'
        ],
    },
)
