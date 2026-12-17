from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(package='turtlesim',
             executable='turtlesim_node',
             name='kt1'),
        Node(package='turtlesim',
             executable='turtle_teleop_key',
             name='kt2',
             
    ])
