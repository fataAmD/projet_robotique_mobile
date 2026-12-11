import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

from launch_ros.actions import Node


def generate_launch_description():

    gazebo_launch = os.path.join(
        get_package_share_directory('turtlebot3_gazebo'),
        'launch',
        'turtlebot3_world.launch.py'
    )

    pkg = get_package_share_directory('robmob_launch')

    teleop_cfg = os.path.join(pkg, 'config', 'teleop_xbox.yaml')

    rviz_cfg = os.path.join(pkg, 'rviz', 'teleop.rviz')

    return LaunchDescription([

        DeclareLaunchArgument(
            'rviz',
            default_value='true'
        ),

        # Gazebo avec TurtleBot3 Burger
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(gazebo_launch)
        ),

        # Manette Xbox
        Node(
            package='joy',
            executable='joy_node',
            name='joy_node',
            output='screen'
        ),

        # Conversion des commandes joystick en Twist
        Node(
            package='teleop_twist_joy',
            executable='teleop_node',
            name='teleop_twist_joy_node',
            parameters=[teleop_cfg],
            remappings=[
                ('cmd_vel', '/cmd_vel')
            ],
            output='screen'
        ),

        # RViz
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            arguments=['-d', rviz_cfg] if os.path.exists(rviz_cfg) else [],
            condition=IfCondition(LaunchConfiguration('rviz')),
            output='screen'
        ),

    ])