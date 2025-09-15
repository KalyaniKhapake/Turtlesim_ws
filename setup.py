#!/usr/bin/env python3

from setuptools import setup

package_name = 'turtle_controller'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],  # This should be the folder containing __init__.py
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='kalyani',
    maintainer_email='kalyani@todo.todo',
    description='Custom ROS 2 Python nodes to control turtlesim',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'simple_mover = turtle_controller.simple_mover:main',
            'circle_drawer = turtle_controller.circle_drawer:main',
        ],
    },
)
