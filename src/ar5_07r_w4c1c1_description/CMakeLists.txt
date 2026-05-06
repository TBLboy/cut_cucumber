cmake_minimum_required(VERSION 3.8)
project(ar5_07r_w4c1c1_description)

find_package(ament_cmake REQUIRED)

install(DIRECTORY launch urdf meshes rviz
  DESTINATION share/${PROJECT_NAME}
)

install(PROGRAMS scripts/ar5_joint_state_remap.py
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
