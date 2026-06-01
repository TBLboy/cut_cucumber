# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_low:srv/MoveRtCartesianPath.idl
# generated code does not contain a copyright notice


# Import statements for member types

# Member 'stiffness'
import array  # noqa: E402, I100

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_MoveRtCartesianPath_Request(type):
    """Metaclass of message 'MoveRtCartesianPath_Request'."""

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
            module = import_type_support('dexbot_interfaces_low')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'dexbot_interfaces_low.srv.MoveRtCartesianPath_Request')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__srv__move_rt_cartesian_path__request
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__srv__move_rt_cartesian_path__request
            cls._CONVERT_TO_PY = module.convert_to_py_msg__srv__move_rt_cartesian_path__request
            cls._TYPE_SUPPORT = module.type_support_msg__srv__move_rt_cartesian_path__request
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__srv__move_rt_cartesian_path__request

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


class MoveRtCartesianPath_Request(metaclass=Metaclass_MoveRtCartesianPath_Request):
    """Message class 'MoveRtCartesianPath_Request'."""

    __slots__ = [
        '_waypoints',
        '_duration_s',
        '_speed_scale',
        '_max_linear_velocity',
        '_max_acceleration',
        '_max_angular_velocity',
        '_use_impedance',
        '_stiffness',
    ]

    _fields_and_field_types = {
        'waypoints': 'sequence<geometry_msgs/Pose>',
        'duration_s': 'double',
        'speed_scale': 'double',
        'max_linear_velocity': 'double',
        'max_acceleration': 'double',
        'max_angular_velocity': 'double',
        'use_impedance': 'boolean',
        'stiffness': 'sequence<double>',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Pose')),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('double')),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.waypoints = kwargs.get('waypoints', [])
        self.duration_s = kwargs.get('duration_s', float())
        self.speed_scale = kwargs.get('speed_scale', float())
        self.max_linear_velocity = kwargs.get('max_linear_velocity', float())
        self.max_acceleration = kwargs.get('max_acceleration', float())
        self.max_angular_velocity = kwargs.get('max_angular_velocity', float())
        self.use_impedance = kwargs.get('use_impedance', bool())
        self.stiffness = array.array('d', kwargs.get('stiffness', []))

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
        if self.waypoints != other.waypoints:
            return False
        if self.duration_s != other.duration_s:
            return False
        if self.speed_scale != other.speed_scale:
            return False
        if self.max_linear_velocity != other.max_linear_velocity:
            return False
        if self.max_acceleration != other.max_acceleration:
            return False
        if self.max_angular_velocity != other.max_angular_velocity:
            return False
        if self.use_impedance != other.use_impedance:
            return False
        if self.stiffness != other.stiffness:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def waypoints(self):
        """Message field 'waypoints'."""
        return self._waypoints

    @waypoints.setter
    def waypoints(self, value):
        if __debug__:
            from geometry_msgs.msg import Pose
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
                 all(isinstance(v, Pose) for v in value) and
                 True), \
                "The 'waypoints' field must be a set or sequence and each value of type 'Pose'"
        self._waypoints = value

    @builtins.property
    def duration_s(self):
        """Message field 'duration_s'."""
        return self._duration_s

    @duration_s.setter
    def duration_s(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'duration_s' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'duration_s' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._duration_s = value

    @builtins.property
    def speed_scale(self):
        """Message field 'speed_scale'."""
        return self._speed_scale

    @speed_scale.setter
    def speed_scale(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'speed_scale' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'speed_scale' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._speed_scale = value

    @builtins.property
    def max_linear_velocity(self):
        """Message field 'max_linear_velocity'."""
        return self._max_linear_velocity

    @max_linear_velocity.setter
    def max_linear_velocity(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'max_linear_velocity' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'max_linear_velocity' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._max_linear_velocity = value

    @builtins.property
    def max_acceleration(self):
        """Message field 'max_acceleration'."""
        return self._max_acceleration

    @max_acceleration.setter
    def max_acceleration(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'max_acceleration' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'max_acceleration' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._max_acceleration = value

    @builtins.property
    def max_angular_velocity(self):
        """Message field 'max_angular_velocity'."""
        return self._max_angular_velocity

    @max_angular_velocity.setter
    def max_angular_velocity(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'max_angular_velocity' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'max_angular_velocity' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._max_angular_velocity = value

    @builtins.property
    def use_impedance(self):
        """Message field 'use_impedance'."""
        return self._use_impedance

    @use_impedance.setter
    def use_impedance(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'use_impedance' field must be of type 'bool'"
        self._use_impedance = value

    @builtins.property
    def stiffness(self):
        """Message field 'stiffness'."""
        return self._stiffness

    @stiffness.setter
    def stiffness(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'd', \
                "The 'stiffness' array.array() must have the type code of 'd'"
            self._stiffness = value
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
                "The 'stiffness' field must be a set or sequence and each value of type 'float' and each double in [-179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000, 179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000]"
        self._stiffness = array.array('d', value)


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import math

# already imported above
# import rosidl_parser.definition


class Metaclass_MoveRtCartesianPath_Response(type):
    """Metaclass of message 'MoveRtCartesianPath_Response'."""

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
            module = import_type_support('dexbot_interfaces_low')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'dexbot_interfaces_low.srv.MoveRtCartesianPath_Response')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__srv__move_rt_cartesian_path__response
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__srv__move_rt_cartesian_path__response
            cls._CONVERT_TO_PY = module.convert_to_py_msg__srv__move_rt_cartesian_path__response
            cls._TYPE_SUPPORT = module.type_support_msg__srv__move_rt_cartesian_path__response
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__srv__move_rt_cartesian_path__response

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class MoveRtCartesianPath_Response(metaclass=Metaclass_MoveRtCartesianPath_Response):
    """Message class 'MoveRtCartesianPath_Response'."""

    __slots__ = [
        '_success',
        '_message',
        '_executed_steps',
        '_elapsed_s',
    ]

    _fields_and_field_types = {
        'success': 'boolean',
        'message': 'string',
        'executed_steps': 'int32',
        'elapsed_s': 'double',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.success = kwargs.get('success', bool())
        self.message = kwargs.get('message', str())
        self.executed_steps = kwargs.get('executed_steps', int())
        self.elapsed_s = kwargs.get('elapsed_s', float())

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
        if self.executed_steps != other.executed_steps:
            return False
        if self.elapsed_s != other.elapsed_s:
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
    def executed_steps(self):
        """Message field 'executed_steps'."""
        return self._executed_steps

    @executed_steps.setter
    def executed_steps(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'executed_steps' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'executed_steps' field must be an integer in [-2147483648, 2147483647]"
        self._executed_steps = value

    @builtins.property
    def elapsed_s(self):
        """Message field 'elapsed_s'."""
        return self._elapsed_s

    @elapsed_s.setter
    def elapsed_s(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'elapsed_s' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'elapsed_s' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._elapsed_s = value


class Metaclass_MoveRtCartesianPath(type):
    """Metaclass of service 'MoveRtCartesianPath'."""

    _TYPE_SUPPORT = None

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('dexbot_interfaces_low')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'dexbot_interfaces_low.srv.MoveRtCartesianPath')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._TYPE_SUPPORT = module.type_support_srv__srv__move_rt_cartesian_path

            from dexbot_interfaces_low.srv import _move_rt_cartesian_path
            if _move_rt_cartesian_path.Metaclass_MoveRtCartesianPath_Request._TYPE_SUPPORT is None:
                _move_rt_cartesian_path.Metaclass_MoveRtCartesianPath_Request.__import_type_support__()
            if _move_rt_cartesian_path.Metaclass_MoveRtCartesianPath_Response._TYPE_SUPPORT is None:
                _move_rt_cartesian_path.Metaclass_MoveRtCartesianPath_Response.__import_type_support__()


class MoveRtCartesianPath(metaclass=Metaclass_MoveRtCartesianPath):
    from dexbot_interfaces_low.srv._move_rt_cartesian_path import MoveRtCartesianPath_Request as Request
    from dexbot_interfaces_low.srv._move_rt_cartesian_path import MoveRtCartesianPath_Response as Response

    def __init__(self):
        raise NotImplementedError('Service classes can not be instantiated')
