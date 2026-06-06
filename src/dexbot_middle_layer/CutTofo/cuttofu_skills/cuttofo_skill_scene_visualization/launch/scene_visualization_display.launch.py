from launch import LaunchDescription
from launch.actions import OpaqueFunction

from cuttofo_skill_scene_visualization.display_launch_helpers import (
    build_display_actions,
    launch_arguments,
)


def _setup(context, *args, **kwargs):
    return build_display_actions(context)


def generate_launch_description():
    return LaunchDescription(launch_arguments() + [OpaqueFunction(function=_setup)])
