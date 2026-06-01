# generated from rosidl_generator_py/resource/_idl.py.em
# with input from cuttofo_skill_interfaces:action/ExecuteTofuPrepare.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_ExecuteTofuPrepare_Goal(type):
    """Metaclass of message 'ExecuteTofuPrepare_Goal'."""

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
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteTofuPrepare_Goal')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__execute_tofu_prepare__goal
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__execute_tofu_prepare__goal
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__execute_tofu_prepare__goal
            cls._TYPE_SUPPORT = module.type_support_msg__action__execute_tofu_prepare__goal
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__execute_tofu_prepare__goal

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


class ExecuteTofuPrepare_Goal(metaclass=Metaclass_ExecuteTofuPrepare_Goal):
    """Message class 'ExecuteTofuPrepare_Goal'."""

    __slots__ = [
        '_profile',
        '_use_vision',
        '_manual_target_pose',
        '_plane_angle_deg',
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
        '_fk_verify',
    ]

    _fields_and_field_types = {
        'profile': 'string',
        'use_vision': 'boolean',
        'manual_target_pose': 'geometry_msgs/Pose',
        'plane_angle_deg': 'double',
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
        'fk_verify': 'boolean',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Pose'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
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
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.profile = kwargs.get('profile', str())
        self.use_vision = kwargs.get('use_vision', bool())
        from geometry_msgs.msg import Pose
        self.manual_target_pose = kwargs.get('manual_target_pose', Pose())
        self.plane_angle_deg = kwargs.get('plane_angle_deg', float())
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
        self.fk_verify = kwargs.get('fk_verify', bool())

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
        if self.profile != other.profile:
            return False
        if self.use_vision != other.use_vision:
            return False
        if self.manual_target_pose != other.manual_target_pose:
            return False
        if self.plane_angle_deg != other.plane_angle_deg:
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
        if self.fk_verify != other.fk_verify:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def profile(self):
        """Message field 'profile'."""
        return self._profile

    @profile.setter
    def profile(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'profile' field must be of type 'str'"
        self._profile = value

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
    def fk_verify(self):
        """Message field 'fk_verify'."""
        return self._fk_verify

    @fk_verify.setter
    def fk_verify(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'fk_verify' field must be of type 'bool'"
        self._fk_verify = value


# Import statements for member types

# Member 'reached_joints'
import array  # noqa: E402, I100

# already imported above
# import builtins

# already imported above
# import math

# already imported above
# import rosidl_parser.definition


class Metaclass_ExecuteTofuPrepare_Result(type):
    """Metaclass of message 'ExecuteTofuPrepare_Result'."""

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
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteTofuPrepare_Result')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__execute_tofu_prepare__result
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__execute_tofu_prepare__result
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__execute_tofu_prepare__result
            cls._TYPE_SUPPORT = module.type_support_msg__action__execute_tofu_prepare__result
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__execute_tofu_prepare__result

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


class ExecuteTofuPrepare_Result(metaclass=Metaclass_ExecuteTofuPrepare_Result):
    """Message class 'ExecuteTofuPrepare_Result'."""

    __slots__ = [
        '_success',
        '_message',
        '_error_code',
        '_error_tag',
        '_stage_path',
        '_reached_tcp_pose',
        '_reached_joints',
        '_position_error_mm',
    ]

    _fields_and_field_types = {
        'success': 'boolean',
        'message': 'string',
        'error_code': 'int32',
        'error_tag': 'string',
        'stage_path': 'string',
        'reached_tcp_pose': 'geometry_msgs/Pose',
        'reached_joints': 'sequence<double>',
        'position_error_mm': 'double',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Pose'),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('double')),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.success = kwargs.get('success', bool())
        self.message = kwargs.get('message', str())
        self.error_code = kwargs.get('error_code', int())
        self.error_tag = kwargs.get('error_tag', str())
        self.stage_path = kwargs.get('stage_path', str())
        from geometry_msgs.msg import Pose
        self.reached_tcp_pose = kwargs.get('reached_tcp_pose', Pose())
        self.reached_joints = array.array('d', kwargs.get('reached_joints', []))
        self.position_error_mm = kwargs.get('position_error_mm', float())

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
        if self.message != other.message:
            return False
        if self.error_code != other.error_code:
            return False
        if self.error_tag != other.error_tag:
            return False
        if self.stage_path != other.stage_path:
            return False
        if self.reached_tcp_pose != other.reached_tcp_pose:
            return False
        if self.reached_joints != other.reached_joints:
            return False
        if self.position_error_mm != other.position_error_mm:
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

    @builtins.property
    def error_code(self):
        """Message field 'error_code'."""
        return self._error_code

    @error_code.setter
    def error_code(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'error_code' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'error_code' field must be an integer in [-2147483648, 2147483647]"
        self._error_code = value

    @builtins.property
    def error_tag(self):
        """Message field 'error_tag'."""
        return self._error_tag

    @error_tag.setter
    def error_tag(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'error_tag' field must be of type 'str'"
        self._error_tag = value

    @builtins.property
    def stage_path(self):
        """Message field 'stage_path'."""
        return self._stage_path

    @stage_path.setter
    def stage_path(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'stage_path' field must be of type 'str'"
        self._stage_path = value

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


class Metaclass_ExecuteTofuPrepare_Feedback(type):
    """Metaclass of message 'ExecuteTofuPrepare_Feedback'."""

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
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteTofuPrepare_Feedback')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__execute_tofu_prepare__feedback
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__execute_tofu_prepare__feedback
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__execute_tofu_prepare__feedback
            cls._TYPE_SUPPORT = module.type_support_msg__action__execute_tofu_prepare__feedback
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__execute_tofu_prepare__feedback

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class ExecuteTofuPrepare_Feedback(metaclass=Metaclass_ExecuteTofuPrepare_Feedback):
    """Message class 'ExecuteTofuPrepare_Feedback'."""

    __slots__ = [
        '_current_stage',
        '_progress',
        '_current_joints',
    ]

    _fields_and_field_types = {
        'current_stage': 'string',
        'progress': 'float',
        'current_joints': 'sequence<double>',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('double')),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.current_stage = kwargs.get('current_stage', str())
        self.progress = kwargs.get('progress', float())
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
        if self.current_stage != other.current_stage:
            return False
        if self.progress != other.progress:
            return False
        if self.current_joints != other.current_joints:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def current_stage(self):
        """Message field 'current_stage'."""
        return self._current_stage

    @current_stage.setter
    def current_stage(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'current_stage' field must be of type 'str'"
        self._current_stage = value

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


class Metaclass_ExecuteTofuPrepare_SendGoal_Request(type):
    """Metaclass of message 'ExecuteTofuPrepare_SendGoal_Request'."""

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
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteTofuPrepare_SendGoal_Request')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__execute_tofu_prepare__send_goal__request
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__execute_tofu_prepare__send_goal__request
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__execute_tofu_prepare__send_goal__request
            cls._TYPE_SUPPORT = module.type_support_msg__action__execute_tofu_prepare__send_goal__request
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__execute_tofu_prepare__send_goal__request

            from cuttofo_skill_interfaces.action import ExecuteTofuPrepare
            if ExecuteTofuPrepare.Goal.__class__._TYPE_SUPPORT is None:
                ExecuteTofuPrepare.Goal.__class__.__import_type_support__()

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


class ExecuteTofuPrepare_SendGoal_Request(metaclass=Metaclass_ExecuteTofuPrepare_SendGoal_Request):
    """Message class 'ExecuteTofuPrepare_SendGoal_Request'."""

    __slots__ = [
        '_goal_id',
        '_goal',
    ]

    _fields_and_field_types = {
        'goal_id': 'unique_identifier_msgs/UUID',
        'goal': 'cuttofo_skill_interfaces/ExecuteTofuPrepare_Goal',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['unique_identifier_msgs', 'msg'], 'UUID'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['cuttofo_skill_interfaces', 'action'], 'ExecuteTofuPrepare_Goal'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from unique_identifier_msgs.msg import UUID
        self.goal_id = kwargs.get('goal_id', UUID())
        from cuttofo_skill_interfaces.action._execute_tofu_prepare import ExecuteTofuPrepare_Goal
        self.goal = kwargs.get('goal', ExecuteTofuPrepare_Goal())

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
            from cuttofo_skill_interfaces.action._execute_tofu_prepare import ExecuteTofuPrepare_Goal
            assert \
                isinstance(value, ExecuteTofuPrepare_Goal), \
                "The 'goal' field must be a sub message of type 'ExecuteTofuPrepare_Goal'"
        self._goal = value


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_ExecuteTofuPrepare_SendGoal_Response(type):
    """Metaclass of message 'ExecuteTofuPrepare_SendGoal_Response'."""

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
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteTofuPrepare_SendGoal_Response')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__execute_tofu_prepare__send_goal__response
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__execute_tofu_prepare__send_goal__response
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__execute_tofu_prepare__send_goal__response
            cls._TYPE_SUPPORT = module.type_support_msg__action__execute_tofu_prepare__send_goal__response
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__execute_tofu_prepare__send_goal__response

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


class ExecuteTofuPrepare_SendGoal_Response(metaclass=Metaclass_ExecuteTofuPrepare_SendGoal_Response):
    """Message class 'ExecuteTofuPrepare_SendGoal_Response'."""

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


class Metaclass_ExecuteTofuPrepare_SendGoal(type):
    """Metaclass of service 'ExecuteTofuPrepare_SendGoal'."""

    _TYPE_SUPPORT = None

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteTofuPrepare_SendGoal')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._TYPE_SUPPORT = module.type_support_srv__action__execute_tofu_prepare__send_goal

            from cuttofo_skill_interfaces.action import _execute_tofu_prepare
            if _execute_tofu_prepare.Metaclass_ExecuteTofuPrepare_SendGoal_Request._TYPE_SUPPORT is None:
                _execute_tofu_prepare.Metaclass_ExecuteTofuPrepare_SendGoal_Request.__import_type_support__()
            if _execute_tofu_prepare.Metaclass_ExecuteTofuPrepare_SendGoal_Response._TYPE_SUPPORT is None:
                _execute_tofu_prepare.Metaclass_ExecuteTofuPrepare_SendGoal_Response.__import_type_support__()


class ExecuteTofuPrepare_SendGoal(metaclass=Metaclass_ExecuteTofuPrepare_SendGoal):
    from cuttofo_skill_interfaces.action._execute_tofu_prepare import ExecuteTofuPrepare_SendGoal_Request as Request
    from cuttofo_skill_interfaces.action._execute_tofu_prepare import ExecuteTofuPrepare_SendGoal_Response as Response

    def __init__(self):
        raise NotImplementedError('Service classes can not be instantiated')


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_ExecuteTofuPrepare_GetResult_Request(type):
    """Metaclass of message 'ExecuteTofuPrepare_GetResult_Request'."""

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
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteTofuPrepare_GetResult_Request')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__execute_tofu_prepare__get_result__request
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__execute_tofu_prepare__get_result__request
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__execute_tofu_prepare__get_result__request
            cls._TYPE_SUPPORT = module.type_support_msg__action__execute_tofu_prepare__get_result__request
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__execute_tofu_prepare__get_result__request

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


class ExecuteTofuPrepare_GetResult_Request(metaclass=Metaclass_ExecuteTofuPrepare_GetResult_Request):
    """Message class 'ExecuteTofuPrepare_GetResult_Request'."""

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


class Metaclass_ExecuteTofuPrepare_GetResult_Response(type):
    """Metaclass of message 'ExecuteTofuPrepare_GetResult_Response'."""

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
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteTofuPrepare_GetResult_Response')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__execute_tofu_prepare__get_result__response
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__execute_tofu_prepare__get_result__response
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__execute_tofu_prepare__get_result__response
            cls._TYPE_SUPPORT = module.type_support_msg__action__execute_tofu_prepare__get_result__response
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__execute_tofu_prepare__get_result__response

            from cuttofo_skill_interfaces.action import ExecuteTofuPrepare
            if ExecuteTofuPrepare.Result.__class__._TYPE_SUPPORT is None:
                ExecuteTofuPrepare.Result.__class__.__import_type_support__()

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class ExecuteTofuPrepare_GetResult_Response(metaclass=Metaclass_ExecuteTofuPrepare_GetResult_Response):
    """Message class 'ExecuteTofuPrepare_GetResult_Response'."""

    __slots__ = [
        '_status',
        '_result',
    ]

    _fields_and_field_types = {
        'status': 'int8',
        'result': 'cuttofo_skill_interfaces/ExecuteTofuPrepare_Result',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('int8'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['cuttofo_skill_interfaces', 'action'], 'ExecuteTofuPrepare_Result'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.status = kwargs.get('status', int())
        from cuttofo_skill_interfaces.action._execute_tofu_prepare import ExecuteTofuPrepare_Result
        self.result = kwargs.get('result', ExecuteTofuPrepare_Result())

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
            from cuttofo_skill_interfaces.action._execute_tofu_prepare import ExecuteTofuPrepare_Result
            assert \
                isinstance(value, ExecuteTofuPrepare_Result), \
                "The 'result' field must be a sub message of type 'ExecuteTofuPrepare_Result'"
        self._result = value


class Metaclass_ExecuteTofuPrepare_GetResult(type):
    """Metaclass of service 'ExecuteTofuPrepare_GetResult'."""

    _TYPE_SUPPORT = None

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteTofuPrepare_GetResult')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._TYPE_SUPPORT = module.type_support_srv__action__execute_tofu_prepare__get_result

            from cuttofo_skill_interfaces.action import _execute_tofu_prepare
            if _execute_tofu_prepare.Metaclass_ExecuteTofuPrepare_GetResult_Request._TYPE_SUPPORT is None:
                _execute_tofu_prepare.Metaclass_ExecuteTofuPrepare_GetResult_Request.__import_type_support__()
            if _execute_tofu_prepare.Metaclass_ExecuteTofuPrepare_GetResult_Response._TYPE_SUPPORT is None:
                _execute_tofu_prepare.Metaclass_ExecuteTofuPrepare_GetResult_Response.__import_type_support__()


class ExecuteTofuPrepare_GetResult(metaclass=Metaclass_ExecuteTofuPrepare_GetResult):
    from cuttofo_skill_interfaces.action._execute_tofu_prepare import ExecuteTofuPrepare_GetResult_Request as Request
    from cuttofo_skill_interfaces.action._execute_tofu_prepare import ExecuteTofuPrepare_GetResult_Response as Response

    def __init__(self):
        raise NotImplementedError('Service classes can not be instantiated')


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_ExecuteTofuPrepare_FeedbackMessage(type):
    """Metaclass of message 'ExecuteTofuPrepare_FeedbackMessage'."""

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
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteTofuPrepare_FeedbackMessage')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__execute_tofu_prepare__feedback_message
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__execute_tofu_prepare__feedback_message
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__execute_tofu_prepare__feedback_message
            cls._TYPE_SUPPORT = module.type_support_msg__action__execute_tofu_prepare__feedback_message
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__execute_tofu_prepare__feedback_message

            from cuttofo_skill_interfaces.action import ExecuteTofuPrepare
            if ExecuteTofuPrepare.Feedback.__class__._TYPE_SUPPORT is None:
                ExecuteTofuPrepare.Feedback.__class__.__import_type_support__()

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


class ExecuteTofuPrepare_FeedbackMessage(metaclass=Metaclass_ExecuteTofuPrepare_FeedbackMessage):
    """Message class 'ExecuteTofuPrepare_FeedbackMessage'."""

    __slots__ = [
        '_goal_id',
        '_feedback',
    ]

    _fields_and_field_types = {
        'goal_id': 'unique_identifier_msgs/UUID',
        'feedback': 'cuttofo_skill_interfaces/ExecuteTofuPrepare_Feedback',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['unique_identifier_msgs', 'msg'], 'UUID'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['cuttofo_skill_interfaces', 'action'], 'ExecuteTofuPrepare_Feedback'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from unique_identifier_msgs.msg import UUID
        self.goal_id = kwargs.get('goal_id', UUID())
        from cuttofo_skill_interfaces.action._execute_tofu_prepare import ExecuteTofuPrepare_Feedback
        self.feedback = kwargs.get('feedback', ExecuteTofuPrepare_Feedback())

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
            from cuttofo_skill_interfaces.action._execute_tofu_prepare import ExecuteTofuPrepare_Feedback
            assert \
                isinstance(value, ExecuteTofuPrepare_Feedback), \
                "The 'feedback' field must be a sub message of type 'ExecuteTofuPrepare_Feedback'"
        self._feedback = value


class Metaclass_ExecuteTofuPrepare(type):
    """Metaclass of action 'ExecuteTofuPrepare'."""

    _TYPE_SUPPORT = None

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteTofuPrepare')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._TYPE_SUPPORT = module.type_support_action__action__execute_tofu_prepare

            from action_msgs.msg import _goal_status_array
            if _goal_status_array.Metaclass_GoalStatusArray._TYPE_SUPPORT is None:
                _goal_status_array.Metaclass_GoalStatusArray.__import_type_support__()
            from action_msgs.srv import _cancel_goal
            if _cancel_goal.Metaclass_CancelGoal._TYPE_SUPPORT is None:
                _cancel_goal.Metaclass_CancelGoal.__import_type_support__()

            from cuttofo_skill_interfaces.action import _execute_tofu_prepare
            if _execute_tofu_prepare.Metaclass_ExecuteTofuPrepare_SendGoal._TYPE_SUPPORT is None:
                _execute_tofu_prepare.Metaclass_ExecuteTofuPrepare_SendGoal.__import_type_support__()
            if _execute_tofu_prepare.Metaclass_ExecuteTofuPrepare_GetResult._TYPE_SUPPORT is None:
                _execute_tofu_prepare.Metaclass_ExecuteTofuPrepare_GetResult.__import_type_support__()
            if _execute_tofu_prepare.Metaclass_ExecuteTofuPrepare_FeedbackMessage._TYPE_SUPPORT is None:
                _execute_tofu_prepare.Metaclass_ExecuteTofuPrepare_FeedbackMessage.__import_type_support__()


class ExecuteTofuPrepare(metaclass=Metaclass_ExecuteTofuPrepare):

    # The goal message defined in the action definition.
    from cuttofo_skill_interfaces.action._execute_tofu_prepare import ExecuteTofuPrepare_Goal as Goal
    # The result message defined in the action definition.
    from cuttofo_skill_interfaces.action._execute_tofu_prepare import ExecuteTofuPrepare_Result as Result
    # The feedback message defined in the action definition.
    from cuttofo_skill_interfaces.action._execute_tofu_prepare import ExecuteTofuPrepare_Feedback as Feedback

    class Impl:

        # The send_goal service using a wrapped version of the goal message as a request.
        from cuttofo_skill_interfaces.action._execute_tofu_prepare import ExecuteTofuPrepare_SendGoal as SendGoalService
        # The get_result service using a wrapped version of the result message as a response.
        from cuttofo_skill_interfaces.action._execute_tofu_prepare import ExecuteTofuPrepare_GetResult as GetResultService
        # The feedback message with generic fields which wraps the feedback message.
        from cuttofo_skill_interfaces.action._execute_tofu_prepare import ExecuteTofuPrepare_FeedbackMessage as FeedbackMessage

        # The generic service to cancel a goal.
        from action_msgs.srv._cancel_goal import CancelGoal as CancelGoalService
        # The generic message for get the status of a goal.
        from action_msgs.msg._goal_status_array import GoalStatusArray as GoalStatusMessage

    def __init__(self):
        raise NotImplementedError('Action classes can not be instantiated')
