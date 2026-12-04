from setuptools import find_packages, setup
import os
from glob import glob

# Nom du package ROS 2
package_name = 'my_teleop_joy'

setup(
    name=package_name,
    version='0.0.0',

    # Recherche automatiquement les packages Python
    packages=find_packages(exclude=['test']),

    # Indique les fichiers à installer
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),

        ('share/' + package_name, ['package.xml']),

        # Installation des fichiers launch
        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),
    ],

    install_requires=['setuptools'],
    zip_safe=True,

    maintainer='koffi-christian',
    maintainer_email='koffichristian458@gmail.com',

    description='Joystick teleoperation for turtlesim',
    license='Apache-2.0',

    tests_require=['pytest'],

    # Commande permettant de lancer notre nœud
    entry_points={
        'console_scripts': [
            'my_teleop_joy_node = my_teleop_joy.my_teleop_joy_node:main',
        ],
    },
)
