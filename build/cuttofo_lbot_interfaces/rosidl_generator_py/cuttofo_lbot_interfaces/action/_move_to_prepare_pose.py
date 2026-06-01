# generated from rosidl_generator_py/resource/_idl.py.em
# with input from cuttofo_lbot_interfaces:action/MoveToPreparePose.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_MoveToPreparePose_Goal(type):
    """Metaclass of message 'MoveToPreparePose_Goal'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
    }

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('cuttofo_lbot_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_lbot_interfaces.action.MoveToPreparePose_Goal')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__move_to_prepare_pose__goal
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__move_to_prepare_pose__goal
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__move_to_prepare_pose__goal
            cls._TYPE_SUPPORT = module.type_support_msg__action__move_to_prepare_pose__goal
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__move_to_prepare_pose__goal

            from geometry_msgs.msg import Pose
            if Pose.__class__._TYPE_SUPPORT is None:
                Pose.__class__.__import_type_support__()

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class MoveToPreparePose_Goal(metaclass=Metaclass_MoveToPreparePose_Goal):
    """Message class 'MoveToPreparePose_Goal'."""

    __slots__ = [
        '_plane_angle_deg',
        '_use_vision',
        '_manual_target_pose',
        '_offset_a',
        '_vertical_offset',
        '_edge_align',
        '_timeout_s',
        '_candidate_count',
        '_preview_steps',
        '_cut_depth',
        '_safety_margin_deg',
        '_joint_speed',
        '_arrival_tolerance_deg',
        '_arrival_timeout_s',
        '_staged_motion_enable',
        '_staged_via_progress',
        '_staged_orientation_slerp',
        '_staged_zone_mm',
    ]

    _fields_and_field_types = {
        'plane_angle_deg': 'double',
        'use_vision': 'boolean',
        'manual_target_pose': 'geometry_msgs/Pose',
        'offset_a': 'double',
        'vertical_offset': 'double',
        'edge_align': 'boolean',
        'timeout_s': 'double',
        'candidate_count': 'int32',
        'preview_steps': 'int32',
        'cut_depth': 'double',
        'safety_margin_deg': 'double',
        'joint_speed': 'double',
        'arrival_tolerance_deg': 'double',
        'arrival_timeout_s': 'double',
        'staged_motion_enable': 'boolean',
        'staged_via_progress': 'double',
        'staged_orientation_slerp': 'double',
        'staged_zone_mm': 'int32',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Pose'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.plane_angle_deg = kwargs.get('plane_angle_deg', float())
        self.use_vision = kwargs.get('use_vision', bool())
        from geometry_msgs.msg import Pose
        self.manual_target_pose = kwargs.get('manual_target_pose', Pose())
        self.offset_a = kwargs.get('offset_a', float())
        self.vertical_offset = kwargs.get('vertical_offset', float())
        self.edge_align = kwargs.get('edge_align', bool())
        self.timeout_s = kwargs.get('timeout_s', float())
        self.candidate_count = kwargs.get('candidate_count', int())
        self.preview_steps = kwargs.get('preview_steps', int())
        self.cut_depth = kwargs.get('cut_depth', float())
        self.safety_margin_deg = kwargs.get('safety_margin_deg', float())
        self.joint_speed = kwargs.get('joint_speed', float())
        self.arrival_tolerance_deg = kwargs.get('arrival_tolerance_deg', float())
        self.arrival_timeout_s = kwargs.get('arrival_timeout_s', float())
        self.staged_motion_enable = kwargs.get('staged_motion_enable', bool())
        self.staged_via_progress = kwargs.get('staged_via_progress', float())
        self.staged_orientation_slerp = kwargs.get('staged_orientation_slerp', float())
        self.staged_zone_mm = kwargs.get('staged_zone_mm', int())

    def __repr__(self):
        typename = self.__class__.__module__.split('.')
        typename.pop()
        typename.append(self.__class__.__name__)
        args = []
        for s, t in zip(self.__slots__, self.SLOT_TYPES):
            field = getattr(self, s)
            fieldstr = repr(field)
            # We use Python array type for fields that can be directly stored
            # in them, and "normal" sequences for everything else.  If it is
            # a type that we store in an array, strip off the 'array' portion.
            if (
                isinstance(t, rosidl_parser.definition.AbstractSequence) and
                isinstance(t.value_type, rosidl_parser.definition.BasicType) and
                t.value_type.typename in ['float', 'double', 'int8', 'uint8', 'int16', 'uint16', 'int32', 'uint32', 'int64', 'uint64']
            ):
                if len(field) == 0:
                    fieldstr = '[]'
                else:
                    assert fieldstr.startswith('array(')
                    prefix = "array('X', "
                    suffix = ')'
                    fieldstr = fieldstr[len(prefix):-len(suffix)]
            args.append(s[1:] + '=' + fieldstr)
        return '%s(%s)' % ('.'.join(typename), ', '.join(args))

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
        if self.plane_angle_deg != other.plane_angle_deg:
            return False
        if self.use_vision != other.use_vision:
            return False
        if self.manual_target_pose != other.manual_target_pose:
            return False
        if self.offset_a != other.offset_a:
            return False
        if self.vertical_offset != other.vertical_offset:
            return False
        if self.edge_align != other.edge_align:
            return False
        if self.timeout_s != other.timeout_s:
            return False
        if self.candidate_count != other.candidate_count:
            return False
        if self.preview_steps != other.preview_steps:
            return False
        if self.cut_depth != other.cut_depth:
            return False
        if self.safety_margin_deg != other.safety_margin_deg:
            return False
        if self.joint_speed != other.joint_speed:
            return False
        if self.arrival_tolerance_deg != other.arrival_tolerance_deg:
            return False
        if self.arrival_timeout_s != other.arrival_timeout_s:
            return False
        if self.staged_motion_enable != other.staged_motion_enable:
            return False
        if self.staged_via_progress != other.staged_via_progress:
            return False
        if self.staged_orientation_slerp != other.staged_orientation_slerp:
            return False
        if self.staged_zone_mm != other.staged_zone_mm:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def plane_angle_deg(self):
        """Message field 'plane_angle_deg'."""
        return self._plane_angle_deg

    @plane_angle_deg.setter
    def plane_angle_deg(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'plane_angle_deg' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'plane_angle_deg' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._plane_angle_deg = value

    @builtins.property
    def use_vision(self):
        """Message field 'use_vision'."""
        return self._use_vision

    @use_vision.setter
    def use_vision(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'use_vision' field must be of type 'bool'"
        self._use_vision = value

    @builtins.property
    def manual_target_pose(self):
        """Message field 'manual_target_pose'."""
        return self._manual_target_pose

    @manual_target_pose.setter
    def manual_target_pose(self, value):
        if __debug__:
            from geometry_msgs.msg import Pose
            assert \
                isinstance(value, Pose), \
                "The 'manual_target_pose' field must be a sub message of type 'Pose'"
        self._manual_target_pose = value

    @builtins.property
    def offset_a(self):
        """Message field 'offset_a'."""
        return self._offset_a

    @offset_a.setter
    def offset_a(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'offset_a' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'offset_a' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._offset_a = value

    @builtins.property
    def vertical_offset(self):
        """Message field 'vertical_offset'."""
        return self._vertical_offset

    @vertical_offset.setter
    def vertical_offset(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'vertical_offset' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'vertical_offset' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._vertical_offset = value

    @builtins.property
    def edge_align(self):
        """Message field 'edge_align'."""
        return self._edge_align

    @edge_align.setter
    def edge_align(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'edge_align' field must be of type 'bool'"
        self._edge_align = value

    @builtins.property
    def timeout_s(self):
        """Message field 'timeout_s'."""
        return self._timeout_s

    @timeout_s.setter
    def timeout_s(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'timeout_s' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'timeout_s' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._timeout_s = value

    @builtins.property
    def candidate_count(self):
        """Message field 'candidate_count'."""
        return self._candidate_count

    @candidate_count.setter
    def candidate_count(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'candidate_count' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'candidate_count' field must be an integer in [-2147483648, 2147483647]"
        self._candidate_count = value

    @builtins.property
    def preview_steps(self):
        """Message field 'preview_steps'."""
        return self._preview_steps

    @preview_steps.setter
    def preview_steps(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'preview_steps' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'preview_steps' field must be an integer in [-2147483648, 2147483647]"
        self._preview_steps = value

    @builtins.property
    def cut_depth(self):
        """Message field 'cut_depth'."""
        return self._cut_depth

    @cut_depth.setter
    def cut_depth(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'cut_depth' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'cut_depth' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._cut_depth = value

    @builtins.property
    def safety_margin_deg(self):
        """Message field 'safety_margin_deg'."""
        return self._safety_margin_deg

    @safety_margin_deg.setter
    def safety_margin_deg(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'safety_margin_deg' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'safety_margin_deg' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._safety_margin_deg = value

    @builtins.property
    def joint_speed(self):
        """Message field 'joint_speed'."""
        return self._joint_speed

    @joint_speed.setter
    def joint_speed(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'joint_speed' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'joint_speed' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._joint_speed = value

    @builtins.property
    def arrival_tolerance_deg(self):
        """Message field 'arrival_tolerance_deg'."""
        return self._arrival_tolerance_deg

    @arrival_tolerance_deg.setter
    def arrival_tolerance_deg(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'arrival_tolerance_deg' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'arrival_tolerance_deg' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._arrival_tolerance_deg = value

    @builtins.property
    def arrival_timeout_s(self):
        """Message field 'arrival_timeout_s'."""
        return self._arrival_timeout_s

    @arrival_timeout_s.setter
    def arrival_timeout_s(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'arrival_timeout_s' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'arrival_timeout_s' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._arrival_timeout_s = value

    @builtins.property
    def staged_motion_enable(self):
        """Message field 'staged_motion_enable'."""
        return self._staged_motion_enable

    @staged_motion_enable.setter
    def staged_motion_enable(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'staged_motion_enable' field must be of type 'bool'"
        self._staged_motion_enable = value

    @builtins.property
    def staged_via_progress(self):
        """Message field 'staged_via_progress'."""
        return self._staged_via_progress

    @staged_via_progress.setter
    def staged_via_progress(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'staged_via_progress' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'staged_via_progress' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._staged_via_progress = value

    @builtins.property
    def staged_orientation_slerp(self):
        """Message field 'staged_orientation_slerp'."""
        return self._staged_orientation_slerp

    @staged_orientation_slerp.setter
    def staged_orientation_slerp(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'staged_orientation_slerp' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'staged_orientation_slerp' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._staged_orientation_slerp = value

    @builtins.property
    def staged_zone_mm(self):
        """Message field 'staged_zone_mm'."""
        return self._staged_zone_mm

    @staged_zone_mm.setter
    def staged_zone_mm(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'staged_zone_mm' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'staged_zone_mm' field must be an integer in [-2147483648, 2147483647]"
        self._staged_zone_mm = value


# Import statements for member types

# Member 'reached_joints'
import array  # noqa: E402, I100

# already imported above
# import builtins

# already imported above
# import math

# already imported above
# import rosidl_parser.definition


class Metaclass_MoveToPreparePose_Result(type):
    """Metaclass of message 'MoveToPreparePose_Result'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
    }

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('cuttofo_lbot_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_lbot_interfaces.action.MoveToPreparePose_Result')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__move_to_prepare_pose__result
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__move_to_prepare_pose__result
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__move_to_prepare_pose__result
            cls._TYPE_SUPPORT = module.type_support_msg__action__move_to_prepare_pose__result
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__move_to_prepare_pose__result

            from geometry_msgs.msg import Pose
            if Pose.__class__._TYPE_SUPPORT is None:
                Pose.__class__.__import_type_support__()

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class MoveToPreparePose_Result(metaclass=Metaclass_MoveToPreparePose_Result):
    """Message class 'MoveToPreparePose_Result'."""

    __slots__ = [
        '_success',
        '_reached_tcp_pose',
        '_reached_joints',
        '_position_error_mm',
        '_message',
    ]

    _fields_and_field_types = {
        'success': 'boolean',
        'reached_tcp_pose': 'geometry_msgs/Pose',
        'reached_joints': 'sequence<double>',
        'position_error_mm': 'double',
        'message': 'string',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Pose'),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('double')),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.success = kwargs.get('success', bool())
        from geometry_msgs.msg import Pose
        self.reached_tcp_pose = kwargs.get('reached_tcp_pose', Pose())
        self.reached_joints = array.array('d', kwargs.get('reached_joints', []))
        self.position_error_mm = kwargs.get('position_error_mm', float())
        self.message = kwargs.get('message', str())

    def __repr__(self):
        typename = self.__class__.__module__.split('.')
        typename.pop()
        typename.append(self.__class__.__name__)
        args = []
        for s, t in zip(self.__slots__, self.SLOT_TYPES):
            field = getattr(self, s)
            fieldstr = repr(field)
            # We use Python array type for fields that can be directly stored
            # in them, and "normal" sequences for everything else.  If it is
            # a type that we store in an array, strip off the 'array' portion.
            if (
                isinstance(t, rosidl_parser.definition.AbstractSequence) and
                isinstance(t.value_type, rosidl_parser.definition.BasicType) and
                t.value_type.typename in ['float', 'double', 'int8', 'uint8', 'int16', 'uint16', 'int32', 'uint32', 'int64', 'uint64']
            ):
                if len(field) == 0:
                    fieldstr = '[]'
                else:
                    assert fieldstr.startswith('array(')
                    prefix = "array('X', "
                    suffix = ')'
                    fieldstr = fieldstr[len(prefix):-len(suffix)]
            args.append(s[1:] + '=' + fieldstr)
        return '%s(%s)' % ('.'.join(typename), ', '.join(args))

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
        if self.success != other.success:
            return False
        if self.reached_tcp_pose != other.reached_tcp_pose:
            return False
        if self.reached_joints != other.reached_joints:
            return False
        if self.position_error_mm != other.position_error_mm:
            return False
        if self.message != other.message:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def success(self):
        """Message field 'success'."""
        return self._success

    @success.setter
    def success(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'success' field must be of type 'bool'"
        self._success = value

    @builtins.property
    def reached_tcp_pose(self):
        """Message field 'reached_tcp_pose'."""
        return self._reached_tcp_pose

    @reached_tcp_pose.setter
    def reached_tcp_pose(self, value):
        if __debug__:
            from geometry_msgs.msg import Pose
            assert \
                isinstance(value, Pose), \
                "The 'reached_tcp_pose' field must be a sub message of type 'Pose'"
        self._reached_tcp_pose = value

    @builtins.property
    def reached_joints(self):
        """Message field 'reached_joints'."""
        return self._reached_joints

    @reached_joints.setter
    def reached_joints(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'd', \
                "The 'reached_joints' array.array() must have the type code of 'd'"
            self._reached_joints = value
            return
        if __debug__:
            from collections.abc import Sequence
            from collections.abc import Set
            from collections import UserList
            from collections import UserString
            assert \
                ((isinstance(value, Sequence) or
                  isinstance(value, Set) or
                  isinstance(value, UserList)) and
                 not isinstance(value, str) and
                 not isinstance(value, UserString) and
                 all(isinstance(v, float) for v in value) and
                 all(not (val < -1.7976931348623157e+308 or val > 1.7976931348623157e+308) or math.isinf(val) for val in value)), \
                "The 'reached_joints' field must be a set or sequence and each value of type 'float' and each double in [-179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000, 179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000]"
        self._reached_joints = array.array('d', value)

    @builtins.property
    def position_error_mm(self):
        """Message field 'position_error_mm'."""
        return self._position_error_mm

    @position_error_mm.setter
    def position_error_mm(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'position_error_mm' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'position_error_mm' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._position_error_mm = value

    @builtins.property
    def message(self):
        """Message field 'message'."""
        return self._message

    @message.setter
    def message(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'message' field must be of type 'str'"
        self._message = value


# Import statements for member types

# Member 'current_joints'
# already imported above
# import array

# already imported above
# import builtins

# already imported above
# import math

# already imported above
# import rosidl_parser.definition


class Metaclass_MoveToPreparePose_Feedback(type):
    """Metaclass of message 'MoveToPreparePose_Feedback'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
    }

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('cuttofo_lbot_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_lbot_interfaces.action.MoveToPreparePose_Feedback')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__move_to_prepare_pose__feedback
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__move_to_prepare_pose__feedback
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__move_to_prepare_pose__feedback
            cls._TYPE_SUPPORT = module.type_support_msg__action__move_to_prepare_pose__feedback
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__move_to_prepare_pose__feedback

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class MoveToPreparePose_Feedback(metaclass=Metaclass_MoveToPreparePose_Feedback):
    """Message class 'MoveToPreparePose_Feedback'."""

    __slots__ = [
        '_current_phase',
        '_progress',
        '_position_error_mm',
        '_current_joints',
    ]

    _fields_and_field_types = {
        'current_phase': 'string',
        'progress': 'float',
        'position_error_mm': 'double',
        'current_joints': 'sequence<double>',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('double')),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.current_phase = kwargs.get('current_phase', str())
        self.progress = kwargs.get('progress', float())
        self.position_error_mm = kwargs.get('position_error_mm', float())
        self.current_joints = array.array('d', kwargs.get('current_joints', []))

    def __repr__(self):
        typename = self.__class__.__module__.split('.')
        typename.pop()
        typename.append(self.__class__.__name__)
        args = []
        for s, t in zip(self.__slots__, self.SLOT_TYPES):
            field = getattr(self, s)
            fieldstr = repr(field)
            # We use Python array type for fields that can be directly stored
            # in them, and "normal" sequences for everything else.  If it is
            # a type that we store in an array, strip off the 'array' portion.
            if (
                isinstance(t, rosidl_parser.definition.AbstractSequence) and
                isinstance(t.value_type, rosidl_parser.definition.BasicType) and
                t.value_type.typename in ['float', 'double', 'int8', 'uint8', 'int16', 'uint16', 'int32', 'uint32', 'int64', 'uint64']
            ):
                if len(field) == 0:
                    fieldstr = '[]'
                else:
                    assert fieldstr.startswith('array(')
                    prefix = "array('X', "
                    suffix = ')'
                    fieldstr = fieldstr[len(prefix):-len(suffix)]
            args.append(s[1:] + '=' + fieldstr)
        return '%s(%s)' % ('.'.join(typename), ', '.join(args))

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
        if self.current_phase != other.current_phase:
            return False
        if self.progress != other.progress:
            return False
        if self.position_error_mm != other.position_error_mm:
            return False
        if self.current_joints != other.current_joints:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def current_phase(self):
        """Message field 'current_phase'."""
        return self._current_phase

    @current_phase.setter
    def current_phase(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'current_phase' field must be of type 'str'"
        self._current_phase = value

    @builtins.property
    def progress(self):
        """Message field 'progress'."""
        return self._progress

    @progress.setter
    def progress(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'progress' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'progress' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._progress = value

    @builtins.property
    def position_error_mm(self):
        """Message field 'position_error_mm'."""
        return self._position_error_mm

    @position_error_mm.setter
    def position_error_mm(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'position_error_mm' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'position_error_mm' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._position_error_mm = value

    @builtins.property
    def current_joints(self):
        """Message field 'current_joints'."""
        return self._current_joints

    @current_joints.setter
    def current_joints(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'd', \
                "The 'current_joints' array.array() must have the type code of 'd'"
            self._current_joints = value
            return
        if __debug__:
            from collections.abc import Sequence
            from collections.abc import Set
            from collections import UserList
            from collections import UserString
            assert \
                ((isinstance(value, Sequence) or
                  isinstance(value, Set) or
                  isinstance(value, UserList)) and
                 not isinstance(value, str) and
                 not isinstance(value, UserString) and
                 all(isinstance(v, float) for v in value) and
                 all(not (val < -1.7976931348623157e+308 or val > 1.7976931348623157e+308) or math.isinf(val) for val in value)), \
                "The 'current_joints' field must be a set or sequence and each value of type 'float' and each double in [-179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000, 179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000]"
        self._current_joints = array.array('d', value)


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_MoveToPreparePose_SendGoal_Request(type):
    """Metaclass of message 'MoveToPreparePose_SendGoal_Request'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
    }

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('cuttofo_lbot_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_lbot_interfaces.action.MoveToPreparePose_SendGoal_Request')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__move_to_prepare_pose__send_goal__request
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__move_to_prepare_pose__send_goal__request
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__move_to_prepare_pose__send_goal__request
            cls._TYPE_SUPPORT = module.type_support_msg__action__move_to_prepare_pose__send_goal__request
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__move_to_prepare_pose__send_goal__request

            from cuttofo_lbot_interfaces.action import MoveToPreparePose
            if MoveToPreparePose.Goal.__class__._TYPE_SUPPORT is None:
                MoveToPreparePose.Goal.__class__.__import_type_support__()

            from unique_identifier_msgs.msg import UUID
            if UUID.__class__._TYPE_SUPPORT is None:
                UUID.__class__.__import_type_support__()

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class MoveToPreparePose_SendGoal_Request(metaclass=Metaclass_MoveToPreparePose_SendGoal_Request):
    """Message class 'MoveToPreparePose_SendGoal_Request'."""

    __slots__ = [
        '_goal_id',
        '_goal',
    ]

    _fields_and_field_types = {
        'goal_id': 'unique_identifier_msgs/UUID',
        'goal': 'cuttofo_lbot_interfaces/MoveToPreparePose_Goal',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['unique_identifier_msgs', 'msg'], 'UUID'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['cuttofo_lbot_interfaces', 'action'], 'MoveToPreparePose_Goal'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from unique_identifier_msgs.msg import UUID
        self.goal_id = kwargs.get('goal_id', UUID())
        from cuttofo_lbot_interfaces.action._move_to_prepare_pose import MoveToPreparePose_Goal
        self.goal = kwargs.get('goal', MoveToPreparePose_Goal())

    def __repr__(self):
        typename = self.__class__.__module__.split('.')
        typename.pop()
        typename.append(self.__class__.__name__)
        args = []
        for s, t in zip(self.__slots__, self.SLOT_TYPES):
            field = getattr(self, s)
            fieldstr = repr(field)
            # We use Python array type for fields that can be directly stored
            # in them, and "normal" sequences for everything else.  If it is
            # a type that we store in an array, strip off the 'array' portion.
            if (
                isinstance(t, rosidl_parser.definition.AbstractSequence) and
                isinstance(t.value_type, rosidl_parser.definition.BasicType) and
                t.value_type.typename in ['float', 'double', 'int8', 'uint8', 'int16', 'uint16', 'int32', 'uint32', 'int64', 'uint64']
            ):
                if len(field) == 0:
                    fieldstr = '[]'
                else:
                    assert fieldstr.startswith('array(')
                    prefix = "array('X', "
                    suffix = ')'
                    fieldstr = fieldstr[len(prefix):-len(suffix)]
            args.append(s[1:] + '=' + fieldstr)
        return '%s(%s)' % ('.'.join(typename), ', '.join(args))

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
        if self.goal_id != other.goal_id:
            return False
        if self.goal != other.goal:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def goal_id(self):
        """Message field 'goal_id'."""
        return self._goal_id

    @goal_id.setter
    def goal_id(self, value):
        if __debug__:
            from unique_identifier_msgs.msg import UUID
            assert \
                isinstance(value, UUID), \
                "The 'goal_id' field must be a sub message of type 'UUID'"
        self._goal_id = value

    @builtins.property
    def goal(self):
        """Message field 'goal'."""
        return self._goal

    @goal.setter
    def goal(self, value):
        if __debug__:
            from cuttofo_lbot_interfaces.action._move_to_prepare_pose import MoveToPreparePose_Goal
            assert \
                isinstance(value, MoveToPreparePose_Goal), \
                "The 'goal' field must be a sub message of type 'MoveToPreparePose_Goal'"
        self._goal = value


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_MoveToPreparePose_SendGoal_Response(type):
    """Metaclass of message 'MoveToPreparePose_SendGoal_Response'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
    }

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('cuttofo_lbot_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_lbot_interfaces.action.MoveToPreparePose_SendGoal_Response')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__move_to_prepare_pose__send_goal__response
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__move_to_prepare_pose__send_goal__response
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__move_to_prepare_pose__send_goal__response
            cls._TYPE_SUPPORT = module.type_support_msg__action__move_to_prepare_pose__send_goal__response
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__move_to_prepare_pose__send_goal__response

            from builtin_interfaces.msg import Time
            if Time.__class__._TYPE_SUPPORT is None:
                Time.__class__.__import_type_support__()

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class MoveToPreparePose_SendGoal_Response(metaclass=Metaclass_MoveToPreparePose_SendGoal_Response):
    """Message class 'MoveToPreparePose_SendGoal_Response'."""

    __slots__ = [
        '_accepted',
        '_stamp',
    ]

    _fields_and_field_types = {
        'accepted': 'boolean',
        'stamp': 'builtin_interfaces/Time',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['builtin_interfaces', 'msg'], 'Time'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.accepted = kwargs.get('accepted', bool())
        from builtin_interfaces.msg import Time
        self.stamp = kwargs.get('stamp', Time())

    def __repr__(self):
        typename = self.__class__.__module__.split('.')
        typename.pop()
        typename.append(self.__class__.__name__)
        args = []
        for s, t in zip(self.__slots__, self.SLOT_TYPES):
            field = getattr(self, s)
            fieldstr = repr(field)
            # We use Python array type for fields that can be directly stored
            # in them, and "normal" sequences for everything else.  If it is
            # a type that we store in an array, strip off the 'array' portion.
            if (
                isinstance(t, rosidl_parser.definition.AbstractSequence) and
                isinstance(t.value_type, rosidl_parser.definition.BasicType) and
                t.value_type.typename in ['float', 'double', 'int8', 'uint8', 'int16', 'uint16', 'int32', 'uint32', 'int64', 'uint64']
            ):
                if len(field) == 0:
                    fieldstr = '[]'
                else:
                    assert fieldstr.startswith('array(')
                    prefix = "array('X', "
                    suffix = ')'
                    fieldstr = fieldstr[len(prefix):-len(suffix)]
            args.append(s[1:] + '=' + fieldstr)
        return '%s(%s)' % ('.'.join(typename), ', '.join(args))

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
        if self.accepted != other.accepted:
            return False
        if self.stamp != other.stamp:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def accepted(self):
        """Message field 'accepted'."""
        return self._accepted

    @accepted.setter
    def accepted(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'accepted' field must be of type 'bool'"
        self._accepted = value

    @builtins.property
    def stamp(self):
        """Message field 'stamp'."""
        return self._stamp

    @stamp.setter
    def stamp(self, value):
        if __debug__:
            from builtin_interfaces.msg import Time
            assert \
                isinstance(value, Time), \
                "The 'stamp' field must be a sub message of type 'Time'"
        self._stamp = value


class Metaclass_MoveToPreparePose_SendGoal(type):
    """Metaclass of service 'MoveToPreparePose_SendGoal'."""

    _TYPE_SUPPORT = None

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('cuttofo_lbot_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_lbot_interfaces.action.MoveToPreparePose_SendGoal')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._TYPE_SUPPORT = module.type_support_srv__action__move_to_prepare_pose__send_goal

            from cuttofo_lbot_interfaces.action import _move_to_prepare_pose
            if _move_to_prepare_pose.Metaclass_MoveToPreparePose_SendGoal_Request._TYPE_SUPPORT is None:
                _move_to_prepare_pose.Metaclass_MoveToPreparePose_SendGoal_Request.__import_type_support__()
            if _move_to_prepare_pose.Metaclass_MoveToPreparePose_SendGoal_Response._TYPE_SUPPORT is None:
                _move_to_prepare_pose.Metaclass_MoveToPreparePose_SendGoal_Response.__import_type_support__()


class MoveToPreparePose_SendGoal(metaclass=Metaclass_MoveToPreparePose_SendGoal):
    from cuttofo_lbot_interfaces.action._move_to_prepare_pose import MoveToPreparePose_SendGoal_Request as Request
    from cuttofo_lbot_interfaces.action._move_to_prepare_pose import MoveToPreparePose_SendGoal_Response as Response

    def __init__(self):
        raise NotImplementedError('Service classes can not be instantiated')


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_MoveToPreparePose_GetResult_Request(type):
    """Metaclass of message 'MoveToPreparePose_GetResult_Request'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
    }

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('cuttofo_lbot_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_lbot_interfaces.action.MoveToPreparePose_GetResult_Request')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__move_to_prepare_pose__get_result__request
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__move_to_prepare_pose__get_result__request
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__move_to_prepare_pose__get_result__request
            cls._TYPE_SUPPORT = module.type_support_msg__action__move_to_prepare_pose__get_result__request
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__move_to_prepare_pose__get_result__request

            from unique_identifier_msgs.msg import UUID
            if UUID.__class__._TYPE_SUPPORT is None:
                UUID.__class__.__import_type_support__()

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class MoveToPreparePose_GetResult_Request(metaclass=Metaclass_MoveToPreparePose_GetResult_Request):
    """Message class 'MoveToPreparePose_GetResult_Request'."""

    __slots__ = [
        '_goal_id',
    ]

    _fields_and_field_types = {
        'goal_id': 'unique_identifier_msgs/UUID',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['unique_identifier_msgs', 'msg'], 'UUID'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from unique_identifier_msgs.msg import UUID
        self.goal_id = kwargs.get('goal_id', UUID())

    def __repr__(self):
        typename = self.__class__.__module__.split('.')
        typename.pop()
        typename.append(self.__class__.__name__)
        args = []
        for s, t in zip(self.__slots__, self.SLOT_TYPES):
            field = getattr(self, s)
            fieldstr = repr(field)
            # We use Python array type for fields that can be directly stored
            # in them, and "normal" sequences for everything else.  If it is
            # a type that we store in an array, strip off the 'array' portion.
            if (
                isinstance(t, rosidl_parser.definition.AbstractSequence) and
                isinstance(t.value_type, rosidl_parser.definition.BasicType) and
                t.value_type.typename in ['float', 'double', 'int8', 'uint8', 'int16', 'uint16', 'int32', 'uint32', 'int64', 'uint64']
            ):
                if len(field) == 0:
                    fieldstr = '[]'
                else:
                    assert fieldstr.startswith('array(')
                    prefix = "array('X', "
                    suffix = ')'
                    fieldstr = fieldstr[len(prefix):-len(suffix)]
            args.append(s[1:] + '=' + fieldstr)
        return '%s(%s)' % ('.'.join(typename), ', '.join(args))

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
        if self.goal_id != other.goal_id:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def goal_id(self):
        """Message field 'goal_id'."""
        return self._goal_id

    @goal_id.setter
    def goal_id(self, value):
        if __debug__:
            from unique_identifier_msgs.msg import UUID
            assert \
                isinstance(value, UUID), \
                "The 'goal_id' field must be a sub message of type 'UUID'"
        self._goal_id = value


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_MoveToPreparePose_GetResult_Response(type):
    """Metaclass of message 'MoveToPreparePose_GetResult_Response'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
    }

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('cuttofo_lbot_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_lbot_interfaces.action.MoveToPreparePose_GetResult_Response')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__move_to_prepare_pose__get_result__response
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__move_to_prepare_pose__get_result__response
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__move_to_prepare_pose__get_result__response
            cls._TYPE_SUPPORT = module.type_support_msg__action__move_to_prepare_pose__get_result__response
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__move_to_prepare_pose__get_result__response

            from cuttofo_lbot_interfaces.action import MoveToPreparePose
            if MoveToPreparePose.Result.__class__._TYPE_SUPPORT is None:
                MoveToPreparePose.Result.__class__.__import_type_support__()

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class MoveToPreparePose_GetResult_Response(metaclass=Metaclass_MoveToPreparePose_GetResult_Response):
    """Message class 'MoveToPreparePose_GetResult_Response'."""

    __slots__ = [
        '_status',
        '_result',
    ]

    _fields_and_field_types = {
        'status': 'int8',
        'result': 'cuttofo_lbot_interfaces/MoveToPreparePose_Result',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('int8'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['cuttofo_lbot_interfaces', 'action'], 'MoveToPreparePose_Result'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.status = kwargs.get('status', int())
        from cuttofo_lbot_interfaces.action._move_to_prepare_pose import MoveToPreparePose_Result
        self.result = kwargs.get('result', MoveToPreparePose_Result())

    def __repr__(self):
        typename = self.__class__.__module__.split('.')
        typename.pop()
        typename.append(self.__class__.__name__)
        args = []
        for s, t in zip(self.__slots__, self.SLOT_TYPES):
            field = getattr(self, s)
            fieldstr = repr(field)
            # We use Python array type for fields that can be directly stored
            # in them, and "normal" sequences for everything else.  If it is
            # a type that we store in an array, strip off the 'array' portion.
            if (
                isinstance(t, rosidl_parser.definition.AbstractSequence) and
                isinstance(t.value_type, rosidl_parser.definition.BasicType) and
                t.value_type.typename in ['float', 'double', 'int8', 'uint8', 'int16', 'uint16', 'int32', 'uint32', 'int64', 'uint64']
            ):
                if len(field) == 0:
                    fieldstr = '[]'
                else:
                    assert fieldstr.startswith('array(')
                    prefix = "array('X', "
                    suffix = ')'
                    fieldstr = fieldstr[len(prefix):-len(suffix)]
            args.append(s[1:] + '=' + fieldstr)
        return '%s(%s)' % ('.'.join(typename), ', '.join(args))

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
        if self.status != other.status:
            return False
        if self.result != other.result:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def status(self):
        """Message field 'status'."""
        return self._status

    @status.setter
    def status(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'status' field must be of type 'int'"
            assert value >= -128 and value < 128, \
                "The 'status' field must be an integer in [-128, 127]"
        self._status = value

    @builtins.property
    def result(self):
        """Message field 'result'."""
        return self._result

    @result.setter
    def result(self, value):
        if __debug__:
            from cuttofo_lbot_interfaces.action._move_to_prepare_pose import MoveToPreparePose_Result
            assert \
                isinstance(value, MoveToPreparePose_Result), \
                "The 'result' field must be a sub message of type 'MoveToPreparePose_Result'"
        self._result = value


class Metaclass_MoveToPreparePose_GetResult(type):
    """Metaclass of service 'MoveToPreparePose_GetResult'."""

    _TYPE_SUPPORT = None

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('cuttofo_lbot_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_lbot_interfaces.action.MoveToPreparePose_GetResult')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._TYPE_SUPPORT = module.type_support_srv__action__move_to_prepare_pose__get_result

            from cuttofo_lbot_interfaces.action import _move_to_prepare_pose
            if _move_to_prepare_pose.Metaclass_MoveToPreparePose_GetResult_Request._TYPE_SUPPORT is None:
                _move_to_prepare_pose.Metaclass_MoveToPreparePose_GetResult_Request.__import_type_support__()
            if _move_to_prepare_pose.Metaclass_MoveToPreparePose_GetResult_Response._TYPE_SUPPORT is None:
                _move_to_prepare_pose.Metaclass_MoveToPreparePose_GetResult_Response.__import_type_support__()


class MoveToPreparePose_GetResult(metaclass=Metaclass_MoveToPreparePose_GetResult):
    from cuttofo_lbot_interfaces.action._move_to_prepare_pose import MoveToPreparePose_GetResult_Request as Request
    from cuttofo_lbot_interfaces.action._move_to_prepare_pose import MoveToPreparePose_GetResult_Response as Response

    def __init__(self):
        raise NotImplementedError('Service classes can not be instantiated')


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_MoveToPreparePose_FeedbackMessage(type):
    """Metaclass of message 'MoveToPreparePose_FeedbackMessage'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
    }

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('cuttofo_lbot_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_lbot_interfaces.action.MoveToPreparePose_FeedbackMessage')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__move_to_prepare_pose__feedback_message
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__move_to_prepare_pose__feedback_message
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__move_to_prepare_pose__feedback_message
            cls._TYPE_SUPPORT = module.type_support_msg__action__move_to_prepare_pose__feedback_message
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__move_to_prepare_pose__feedback_message

            from cuttofo_lbot_interfaces.action import MoveToPreparePose
            if MoveToPreparePose.Feedback.__class__._TYPE_SUPPORT is None:
                MoveToPreparePose.Feedback.__class__.__import_type_support__()

            from unique_identifier_msgs.msg import UUID
            if UUID.__class__._TYPE_SUPPORT is None:
                UUID.__class__.__import_type_support__()

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class MoveToPreparePose_FeedbackMessage(metaclass=Metaclass_MoveToPreparePose_FeedbackMessage):
    """Message class 'MoveToPreparePose_FeedbackMessage'."""

    __slots__ = [
        '_goal_id',
        '_feedback',
    ]

    _fields_and_field_types = {
        'goal_id': 'unique_identifier_msgs/UUID',
        'feedback': 'cuttofo_lbot_interfaces/MoveToPreparePose_Feedback',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['unique_identifier_msgs', 'msg'], 'UUID'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['cuttofo_lbot_interfaces', 'action'], 'MoveToPreparePose_Feedback'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from unique_identifier_msgs.msg import UUID
        self.goal_id = kwargs.get('goal_id', UUID())
        from cuttofo_lbot_interfaces.action._move_to_prepare_pose import MoveToPreparePose_Feedback
        self.feedback = kwargs.get('feedback', MoveToPreparePose_Feedback())

    def __repr__(self):
        typename = self.__class__.__module__.split('.')
        typename.pop()
        typename.append(self.__class__.__name__)
        args = []
        for s, t in zip(self.__slots__, self.SLOT_TYPES):
            field = getattr(self, s)
            fieldstr = repr(field)
            # We use Python array type for fields that can be directly stored
            # in them, and "normal" sequences for everything else.  If it is
            # a type that we store in an array, strip off the 'array' portion.
            if (
                isinstance(t, rosidl_parser.definition.AbstractSequence) and
                isinstance(t.value_type, rosidl_parser.definition.BasicType) and
                t.value_type.typename in ['float', 'double', 'int8', 'uint8', 'int16', 'uint16', 'int32', 'uint32', 'int64', 'uint64']
            ):
                if len(field) == 0:
                    fieldstr = '[]'
                else:
                    assert fieldstr.startswith('array(')
                    prefix = "array('X', "
                    suffix = ')'
                    fieldstr = fieldstr[len(prefix):-len(suffix)]
            args.append(s[1:] + '=' + fieldstr)
        return '%s(%s)' % ('.'.join(typename), ', '.join(args))

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
        if self.goal_id != other.goal_id:
            return False
        if self.feedback != other.feedback:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def goal_id(self):
        """Message field 'goal_id'."""
        return self._goal_id

    @goal_id.setter
    def goal_id(self, value):
        if __debug__:
            from unique_identifier_msgs.msg import UUID
            assert \
                isinstance(value, UUID), \
                "The 'goal_id' field must be a sub message of type 'UUID'"
        self._goal_id = value

    @builtins.property
    def feedback(self):
        """Message field 'feedback'."""
        return self._feedback

    @feedback.setter
    def feedback(self, value):
        if __debug__:
            from cuttofo_lbot_interfaces.action._move_to_prepare_pose import MoveToPreparePose_Feedback
            assert \
                isinstance(value, MoveToPreparePose_Feedback), \
                "The 'feedback' field must be a sub message of type 'MoveToPreparePose_Feedback'"
        self._feedback = value


class Metaclass_MoveToPreparePose(type):
    """Metaclass of action 'MoveToPreparePose'."""

    _TYPE_SUPPORT = None

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('cuttofo_lbot_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_lbot_interfaces.action.MoveToPreparePose')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._TYPE_SUPPORT = module.type_support_action__action__move_to_prepare_pose

            from action_msgs.msg import _goal_status_array
            if _goal_status_array.Metaclass_GoalStatusArray._TYPE_SUPPORT is None:
                _goal_status_array.Metaclass_GoalStatusArray.__import_type_support__()
            from action_msgs.srv import _cancel_goal
            if _cancel_goal.Metaclass_CancelGoal._TYPE_SUPPORT is None:
                _cancel_goal.Metaclass_CancelGoal.__import_type_support__()

            from cuttofo_lbot_interfaces.action import _move_to_prepare_pose
            if _move_to_prepare_pose.Metaclass_MoveToPreparePose_SendGoal._TYPE_SUPPORT is None:
                _move_to_prepare_pose.Metaclass_MoveToPreparePose_SendGoal.__import_type_support__()
            if _move_to_prepare_pose.Metaclass_MoveToPreparePose_GetResult._TYPE_SUPPORT is None:
                _move_to_prepare_pose.Metaclass_MoveToPreparePose_GetResult.__import_type_support__()
            if _move_to_prepare_pose.Metaclass_MoveToPreparePose_FeedbackMessage._TYPE_SUPPORT is None:
                _move_to_prepare_pose.Metaclass_MoveToPreparePose_FeedbackMessage.__import_type_support__()


class MoveToPreparePose(metaclass=Metaclass_MoveToPreparePose):

    # The goal message defined in the action definition.
    from cuttofo_lbot_interfaces.action._move_to_prepare_pose import MoveToPreparePose_Goal as Goal
    # The result message defined in the action definition.
    from cuttofo_lbot_interfaces.action._move_to_prepare_pose import MoveToPreparePose_Result as Result
    # The feedback message defined in the action definition.
    from cuttofo_lbot_interfaces.action._move_to_prepare_pose import MoveToPreparePose_Feedback as Feedback

    class Impl:

        # The send_goal service using a wrapped version of the goal message as a request.
        from cuttofo_lbot_interfaces.action._move_to_prepare_pose import MoveToPreparePose_SendGoal as SendGoalService
        # The get_result service using a wrapped version of the result message as a response.
        from cuttofo_lbot_interfaces.action._move_to_prepare_pose import MoveToPreparePose_GetResult as GetResultService
        # The feedback message with generic fields which wraps the feedback message.
        from cuttofo_lbot_interfaces.action._move_to_prepare_pose import MoveToPreparePose_FeedbackMessage as FeedbackMessage

        # The generic service to cancel a goal.
        from action_msgs.srv._cancel_goal import CancelGoal as CancelGoalService
        # The generic message for get the status of a goal.
        from action_msgs.msg._goal_status_array import GoalStatusArray as GoalStatusMessage

    def __init__(self):
        raise NotImplementedError('Action classes can not be instantiated')
