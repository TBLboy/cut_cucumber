# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_low:msg/TrajectoryCommand.idl
# generated code does not contain a copyright notice


# Import statements for member types

# Member 'timestamps'
# Member 'positions'
# Member 'velocities'
# Member 'accelerations'
import array  # noqa: E402, I100

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_TrajectoryCommand(type):
    """Metaclass of message 'TrajectoryCommand'."""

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
                'dexbot_interfaces_low.msg.TrajectoryCommand')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__trajectory_command
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__trajectory_command
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__trajectory_command
            cls._TYPE_SUPPORT = module.type_support_msg__msg__trajectory_command
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__trajectory_command

            from std_msgs.msg import Header
            if Header.__class__._TYPE_SUPPORT is None:
                Header.__class__.__import_type_support__()

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class TrajectoryCommand(metaclass=Metaclass_TrajectoryCommand):
    """Message class 'TrajectoryCommand'."""

    __slots__ = [
        '_header',
        '_timestamps',
        '_positions',
        '_velocities',
        '_accelerations',
        '_speed_scaling',
        '_force_control_enabled',
        '_force_threshold',
        '_trajectory_id',
        '_num_joints',
        '_num_points',
    ]

    _fields_and_field_types = {
        'header': 'std_msgs/Header',
        'timestamps': 'sequence<double>',
        'positions': 'sequence<double>',
        'velocities': 'sequence<double>',
        'accelerations': 'sequence<double>',
        'speed_scaling': 'float',
        'force_control_enabled': 'boolean',
        'force_threshold': 'float',
        'trajectory_id': 'string',
        'num_joints': 'uint32',
        'num_points': 'uint32',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['std_msgs', 'msg'], 'Header'),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('double')),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('double')),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('double')),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('double')),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('uint32'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint32'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from std_msgs.msg import Header
        self.header = kwargs.get('header', Header())
        self.timestamps = array.array('d', kwargs.get('timestamps', []))
        self.positions = array.array('d', kwargs.get('positions', []))
        self.velocities = array.array('d', kwargs.get('velocities', []))
        self.accelerations = array.array('d', kwargs.get('accelerations', []))
        self.speed_scaling = kwargs.get('speed_scaling', float())
        self.force_control_enabled = kwargs.get('force_control_enabled', bool())
        self.force_threshold = kwargs.get('force_threshold', float())
        self.trajectory_id = kwargs.get('trajectory_id', str())
        self.num_joints = kwargs.get('num_joints', int())
        self.num_points = kwargs.get('num_points', int())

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
        if self.header != other.header:
            return False
        if self.timestamps != other.timestamps:
            return False
        if self.positions != other.positions:
            return False
        if self.velocities != other.velocities:
            return False
        if self.accelerations != other.accelerations:
            return False
        if self.speed_scaling != other.speed_scaling:
            return False
        if self.force_control_enabled != other.force_control_enabled:
            return False
        if self.force_threshold != other.force_threshold:
            return False
        if self.trajectory_id != other.trajectory_id:
            return False
        if self.num_joints != other.num_joints:
            return False
        if self.num_points != other.num_points:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def header(self):
        """Message field 'header'."""
        return self._header

    @header.setter
    def header(self, value):
        if __debug__:
            from std_msgs.msg import Header
            assert \
                isinstance(value, Header), \
                "The 'header' field must be a sub message of type 'Header'"
        self._header = value

    @builtins.property
    def timestamps(self):
        """Message field 'timestamps'."""
        return self._timestamps

    @timestamps.setter
    def timestamps(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'd', \
                "The 'timestamps' array.array() must have the type code of 'd'"
            self._timestamps = value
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
                "The 'timestamps' field must be a set or sequence and each value of type 'float' and each double in [-179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000, 179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000]"
        self._timestamps = array.array('d', value)

    @builtins.property
    def positions(self):
        """Message field 'positions'."""
        return self._positions

    @positions.setter
    def positions(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'd', \
                "The 'positions' array.array() must have the type code of 'd'"
            self._positions = value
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
                "The 'positions' field must be a set or sequence and each value of type 'float' and each double in [-179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000, 179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000]"
        self._positions = array.array('d', value)

    @builtins.property
    def velocities(self):
        """Message field 'velocities'."""
        return self._velocities

    @velocities.setter
    def velocities(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'd', \
                "The 'velocities' array.array() must have the type code of 'd'"
            self._velocities = value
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
                "The 'velocities' field must be a set or sequence and each value of type 'float' and each double in [-179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000, 179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000]"
        self._velocities = array.array('d', value)

    @builtins.property
    def accelerations(self):
        """Message field 'accelerations'."""
        return self._accelerations

    @accelerations.setter
    def accelerations(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'd', \
                "The 'accelerations' array.array() must have the type code of 'd'"
            self._accelerations = value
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
                "The 'accelerations' field must be a set or sequence and each value of type 'float' and each double in [-179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000, 179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000]"
        self._accelerations = array.array('d', value)

    @builtins.property
    def speed_scaling(self):
        """Message field 'speed_scaling'."""
        return self._speed_scaling

    @speed_scaling.setter
    def speed_scaling(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'speed_scaling' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'speed_scaling' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._speed_scaling = value

    @builtins.property
    def force_control_enabled(self):
        """Message field 'force_control_enabled'."""
        return self._force_control_enabled

    @force_control_enabled.setter
    def force_control_enabled(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'force_control_enabled' field must be of type 'bool'"
        self._force_control_enabled = value

    @builtins.property
    def force_threshold(self):
        """Message field 'force_threshold'."""
        return self._force_threshold

    @force_threshold.setter
    def force_threshold(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'force_threshold' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'force_threshold' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._force_threshold = value

    @builtins.property
    def trajectory_id(self):
        """Message field 'trajectory_id'."""
        return self._trajectory_id

    @trajectory_id.setter
    def trajectory_id(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'trajectory_id' field must be of type 'str'"
        self._trajectory_id = value

    @builtins.property
    def num_joints(self):
        """Message field 'num_joints'."""
        return self._num_joints

    @num_joints.setter
    def num_joints(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'num_joints' field must be of type 'int'"
            assert value >= 0 and value < 4294967296, \
                "The 'num_joints' field must be an unsigned integer in [0, 4294967295]"
        self._num_joints = value

    @builtins.property
    def num_points(self):
        """Message field 'num_points'."""
        return self._num_points

    @num_points.setter
    def num_points(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'num_points' field must be of type 'int'"
            assert value >= 0 and value < 4294967296, \
                "The 'num_points' field must be an unsigned integer in [0, 4294967295]"
        self._num_points = value
