# generated from
# rosidl_cmake/cmake/template/rosidl_cmake_export_typesupport_targets.cmake.in

set(_exported_typesupport_targets
  "__rosidl_generator_c:cuttofo_skill_interfaces__rosidl_generator_c;__rosidl_typesupport_fastrtps_c:cuttofo_skill_interfaces__rosidl_typesupport_fastrtps_c;__rosidl_generator_cpp:cuttofo_skill_interfaces__rosidl_generator_cpp;__rosidl_typesupport_fastrtps_cpp:cuttofo_skill_interfaces__rosidl_typesupport_fastrtps_cpp;__rosidl_typesupport_introspection_c:cuttofo_skill_interfaces__rosidl_typesupport_introspection_c;__rosidl_typesupport_c:cuttofo_skill_interfaces__rosidl_typesupport_c;__rosidl_typesupport_introspection_cpp:cuttofo_skill_interfaces__rosidl_typesupport_introspection_cpp;__rosidl_typesupport_cpp:cuttofo_skill_interfaces__rosidl_typesupport_cpp;__rosidl_generator_py:cuttofo_skill_interfaces__rosidl_generator_py")

# populate cuttofo_skill_interfaces_TARGETS_<suffix>
if(NOT _exported_typesupport_targets STREQUAL "")
  # loop over typesupport targets
  foreach(_tuple ${_exported_typesupport_targets})
    string(REPLACE ":" ";" _tuple "${_tuple}")
    list(GET _tuple 0 _suffix)
    list(GET _tuple 1 _target)

    set(_target "cuttofo_skill_interfaces::${_target}")
    if(NOT TARGET "${_target}")
      # the exported target must exist
      message(WARNING "Package 'cuttofo_skill_interfaces' exports the typesupport target '${_target}' which doesn't exist")
    else()
      list(APPEND cuttofo_skill_interfaces_TARGETS${_suffix} "${_target}")
    endif()
  endforeach()
endif()
