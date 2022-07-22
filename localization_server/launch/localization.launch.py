import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node 
from launch.actions import DeclareLaunchArgument
from launch.substitutions import TextSubstitution

def generate_launch_description():
    
    nav2_yaml = os.path.join(get_package_share_directory('localization_server'), 'config', 'amcl_config.yaml')
    map_file = os.path.join(get_package_share_directory('map_server'), 'config', 'office_backroom.yaml')
    namespace = 'barista_1'

    # want to be able to user argument to change namespace from command line
    # namespace_arg = DeclareLaunchArgument("barista_namespace", default_value=TextSubstitution(text=namespace))

    return LaunchDescription([

        # namespace_arg,

        Node(
            package='nav2_map_server',
            # namespace=namespace,
            executable='map_server',
            name='map_server',
            output='screen',
            parameters=[{'use_sim_time': True}, 
                        {'yaml_filename':map_file},
                        {'topic_name': '/barista_1/map'}]
        ),
            
        Node(
            package='nav2_amcl',
            # namespace=namespace,
            executable='amcl',
            name='amcl',
            output='screen',
            parameters=[nav2_yaml]
        ),


        Node(
            package='nav2_lifecycle_manager',
            # namespace=namespace,
            executable='lifecycle_manager',
            name='lifecycle_manager_localization',
            output='screen',
            parameters=[{'use_sim_time': True},
                        {'autostart': True},
                        {'node_names': ['map_server', 'amcl']}]
        )
    ])
