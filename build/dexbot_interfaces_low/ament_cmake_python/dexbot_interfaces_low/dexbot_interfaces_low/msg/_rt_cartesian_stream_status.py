# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_low:msg/RtCartesianStreamStatus.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_RtCartesianStreamStatus(type):
    """Metaclass of message 'RtCartesianStreamStatus'."""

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
                'dexbot_interfaces_low.msg.RtCartesianStreamStatus')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__rt_cartesian_stream_status
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__rt_cartesian_stream_status
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__rt_cartesian_stream_status
            cls._TYPE_SUPPORT = module.type_support_msg__msg__rt_cartesian_stream_status
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__rt_cartesian_stream_status

            from geometry_msgs.msg import Pose
            if Pose.__class__._TYPE_SUPPORT is None:
                Pose.__class__.__import_type_support__()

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


class RtCartesianStreamStatus(metaclass=Metaclass_RtCartesianStreamStatus):
    """Message class 'RtCartesianStreamStatus'."""

    __slots__ = [
        '_header',
        '_active',
        '_state',
        '_use_impedance',
        '_position_only',
        '_timed_out',
        '_timeout_ms',
        '_last_target_age_ms',
        '_target_pose',
        '_message',
    ]

    _fields_and_field_types = {
        'header': 'std_msgs/Header',
        'active': 'boolean',
        'state': 'string',
        'use_impedance': 'boolean',
        'position_only': 'boolean',
        'timed_out': 'boolean',
        'timeout_ms': 'uint32',
        'last_target_age_ms': 'double',
        'target_pose': 'geometry_msgs/Pose',
        'message': 'string',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['std_msgs', 'msg'], 'Header'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint32'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Pose'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from std_msgs.msg import Header
        self.header = kwargs.get('header', Header())
        self.active = kwargs.get('active', bool())
        self.state = kwargs.get('state', str())
        self.use_impedance = kwargs.get('use_impedance', bool())
        self.position_only = kwargs.get('position_only', bool())
        self.timed_out = kwargs.get('timed_out', bool())
        self.timeout_ms = kwargs.get('timeout_ms', int())
        self.last_target_age_ms = kwargs.get('last_target_age_ms', float())
        from geometry_msgs.msg import Pose
        self.target_pose = kwargs.get('target_pose', Pose())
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
        if self.header != other.header:
            return False
        if self.active != other.active:
            return False
        if self.state != other.state:
            return False
        if self.use_impedance != other.use_impedance:
            return False
        if self.position_only != other.position_only:
            return False
        if self.timed_out != other.timed_out:
            return False
        if self.timeout_ms != other.timeout_ms:
            return False
        if self.last_target_age_ms != other.last_target_age_ms:
            return False
        if self.target_pose != other.target_pose:
            return False
        if self.message != other.message:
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
    def active(self):
        """Message field 'active'."""
        return self._active

    @active.setter
    def active(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'active' field must be of type 'bool'"
        self._active = value

    @builtins.property
    def state(self):
        """Message field 'state'."""
        return self._state

    @state.setter
    def state(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'state' field must be of type 'str'"
        self._state = value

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
    def position_only(self):
        """Message field 'position_only'."""
        return self._position_only

    @position_only.setter
    def position_only(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'position_only' field must be of type 'bool'"
        self._position_only = value

    @builtins.property
    def timed_out(self):
        """Message field 'timed_out'."""
        return self._timed_out

    @timed_out.setter
    def timed_out(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'timed_out' field must be of type 'bool'"
        self._timed_out = value

    @builtins.property
    def timeout_ms(self):
        """Message field 'timeout_ms'."""
        return self._timeout_ms

    @timeout_ms.setter
    def timeout_ms(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'timeout_ms' field must be of type 'int'"
            assert value >= 0 and value < 4294967296, \
                "The 'timeout_ms' field must be an unsigned integer in [0, 4294967295]"
        self._timeout_ms = value

    @builtins.property
    def last_target_age_ms(self):
        """Message field 'last_target_age_ms'."""
        return self._last_target_age_ms

    @last_target_age_ms.setter
    def last_target_age_ms(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'last_target_age_ms' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'last_target_age_ms' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._last_target_age_ms = value

    @builtins.property
    def target_pose(self):
        """Message field 'target_pose'."""
        return self._target_pose

    @target_pose.setter
    def target_pose(self, value):
        if __debug__:
            from geometry_msgs.msg import Pose
            assert \
                isinstance(value, Pose), \
                "The 'target_pose' field must be a sub message of type 'Pose'"
        self._target_pose = value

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
