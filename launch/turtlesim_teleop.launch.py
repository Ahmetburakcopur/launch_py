from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(package='turtlesim',
             executable='turtlesim_node',
             name='ahmetburak'),
        Node(package='turtlesim',
             executable='turtle_teleop_key',
             name='copur',
             prefix='xterm -e'),
Node(package='motion_py',
             executable='temizlik',
             name='a1'),
    ])
