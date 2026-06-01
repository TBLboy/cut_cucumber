# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_tool:msg/TrajectorySmoothness.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_TrajectorySmoothness(type):
    """Metaclass of message 'TrajectorySmoothness'."""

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
            module = import_type_support('dexbot_interfaces_tool')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'dexbot_interfaces_tool.msg.TrajectorySmoothness')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__trajectory_smoothness
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__trajectory_smoothness
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__trajectory_smoothness
            cls._TYPE_SUPPORT = module.type_support_msg__msg__trajectory_smoothness
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__trajectory_smoothness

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


class TrajectorySmoothness(metaclass=Metaclass_TrajectorySmoothness):
    """Message class 'TrajectorySmoothness'."""

    __slots__ = [
        '_header',
        '_jerk_rms',
        '_num_samples',
        '_sampling_interval_s',
        '_trajectory_id',
        '_max_jerk',
        '_mean_jerk',
    ]

    _fields_and_field_types = {
        'header': 'std_msgs/Header',
        'jerk_rms': 'double',
        'num_samples': 'int32',
        'sampling_interval_s': 'double',
        'trajectory_id': 'string',
        'max_jerk': 'double',
        'mean_jerk': 'double',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['std_msgs', 'msg'], 'Header'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from std_msgs.msg import Header
        self.header = kwargs.get('header', Header())
        self.jerk_rms = kwargs.get('jerk_rms', float())
        self.num_samples = kwargs.get('num_samples', int())
        self.sampling_interval_s = kwargs.get('sampling_interval_s', float())
        self.trajectory_id = kwargs.get('trajectory_id', str())
        self.max_jerk = kwargs.get('max_jerk', float())
        self.mean_jerk = kwargs.get('mean_jerk', float())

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
        if self.jerk_rms != other.jerk_rms:
            return False
        if self.num_samples != other.num_samples:
            return False
        if self.sampling_interval_s != other.sampling_interval_s:
            return False
        if self.trajectory_id != other.trajectory_id:
            return False
        if self.max_jerk != other.max_jerk:
            return False
        if self.mean_jerk != other.mean_jerk:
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
    def jerk_rms(self):
        """Message field 'jerk_rms'."""
        return self._jerk_rms

    @jerk_rms.setter
    def jerk_rms(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'jerk_rms' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'jerk_rms' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._jerk_rms = value

    @builtins.property
    def num_samples(self):
        """Message field 'num_samples'."""
        return self._num_samples

    @num_samples.setter
    def num_samples(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'num_samples' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'num_samples' field must be an integer in [-2147483648, 2147483647]"
        self._num_samples = value

    @builtins.property
    def sampling_interval_s(self):
        """Message field 'sampling_interval_s'."""
        return self._sampling_interval_s

    @sampling_interval_s.setter
    def sampling_interval_s(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'sampling_interval_s' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'sampling_interval_s' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._sampling_interval_s = value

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
    def max_jerk(self):
        """Message field 'max_jerk'."""
        return self._max_jerk

    @max_jerk.setter
    def max_jerk(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'max_jerk' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'max_jerk' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._max_jerk = value

    @builtins.property
    def mean_jerk(self):
        """Message field 'mean_jerk'."""
        return self._mean_jerk

    @mean_jerk.setter
    def mean_jerk(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'mean_jerk' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'mean_jerk' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._mean_jerk = value
