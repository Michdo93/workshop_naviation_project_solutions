import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    controller_yaml = os.path.join(get_package_share_directory('path_planner_server'), 'config', 'galactic_controller.yaml')
    planner_yaml = os.path.join(get_package_share_directory('path_planner_server'), 'config', 'galactic_planner_server.yaml')
    recovery_yaml = os.path.join(get_package_share_directory('path_planner_server'), 'config', 'bob.yaml')
    bt_navigator_yaml = os.path.join(get_package_share_directory('path_planner_server'), 'config', 'galactic_bt_navigator.yaml')
    default_bt_xml_path = os.path.join(get_package_share_directory('path_planner_server'), 'config', 'galactic_behavior.xml')
    waypoint_follower_yaml = os.path.join(get_package_share_directory('path_planner_server'), 'config', 'waypoint_follower.yaml')
    namespace = 'barista_1'

    remappings = [('barista_X/cmd_vel', 'barista_1/cmd_vel')]
    # remappings = [('map', 'barista_1/map')]


    return LaunchDescription([ 
        Node(
            package='nav2_controller',
            namespace=namespace,
            executable='controller_server',
            name='controller_server',
            output='screen',
            parameters=[controller_yaml],
            remappings=remappings
        ),
        
        Node(
            package='nav2_planner',
            namespace=namespace,
            executable='planner_server',
            name='planner_server',
            output='screen',
            parameters=[planner_yaml],
            remappings=remappings
        ),
         
        Node(
            package='nav2_recoveries',
            namespace=namespace,
            executable='recoveries_server',
            name='recoveries_server',
            parameters=[recovery_yaml],
            remappings=remappings,
            output='screen'
        ),
        
        # Node(
        #     package='nav2_waypoint_follower',
        #     namespace=namespace,
        #     executable='waypoint_follower',
        #     name='waypoint_follower',
        #     output='screen',
        #     parameters=[waypoint_follower_yaml]),

        Node(
            package='nav2_bt_navigator',
            namespace=namespace,
            executable='bt_navigator',
            name='bt_navigator',
            output='screen',
            parameters=[bt_navigator_yaml, {'default_nav_to_pose_bt_xml': default_bt_xml_path}],
            remappings=remappings
        ),

        Node(
            package='nav2_lifecycle_manager',
            namespace=namespace,
            executable='lifecycle_manager',
            name='lifecycle_manager_pathplanner',
            output='screen',
            parameters=[{'autostart': True},
                        {'node_names': ['controller_server', 'planner_server', 'recoveries_server', 'bt_navigator']}]
        )
    ])
