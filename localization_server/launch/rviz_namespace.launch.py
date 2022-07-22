
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():

    barista_namespace = '/barista_1/'


    return LaunchDescription([
        Node(
            package='rviz2',
            executable='rviz2',
            namespace= barista_namespace,
            name='rviz2',
            arguments=['-d', '~/kobuki_ros2_ws/src/workshop_naviation_project_solutions/map_server/rviz2/nav2_default_view.rviz'],
            parameters=[{'use_sim_time': False}],
            output='screen'),
    ])