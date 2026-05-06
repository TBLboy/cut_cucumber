cmake_minimum_required(VERSION 3.8)
project(ar5_dual_arm_bringup)

find_package(ament_cmake REQUIRED)

install(DIRECTORY launch urdf rviz
  DESTINATION share/${PROJECT_NAME}
)

install(PROGRAMS scripts/dual_joint_state_merge.py
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
