import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    config = os.path.join(
        get_package_share_directory('dxl_control'),
        'config',
        'xl330_params.yaml'
    )
    controller = os.path.join(
        get_package_share_directory('dxl_control'),
        'config',
        'controller.yaml'

    )

    return LaunchDescription([
        Node(

            package='joy',
            executable='joy_node',
            parameters=[{'autorepeat_rate':20.0}],
            output='screen'

        ),
        Node(

            package='dxl_control',
            executable='enscriber',
            name='joy_commander',
            parameters=[controller],
            output='screen'
        ),

        Node(
            package='dxl_control',
            executable='xl330_controller',
            name='xl330_controller',
            parameters=[config],
            output='screen'
        )
    ])
