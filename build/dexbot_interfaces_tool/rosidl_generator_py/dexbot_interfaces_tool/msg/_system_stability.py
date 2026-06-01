# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_tool:msg/SystemStability.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_SystemStability(type):
    """Metaclass of message 'SystemStability'."""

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
                'dexbot_interfaces_tool.msg.SystemStability')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__system_stability
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__system_stability
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__system_stability
            cls._TYPE_SUPPORT = module.type_support_msg__msg__system_stability
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__system_stability

            from builtin_interfaces.msg import Time
            if Time.__class__._TYPE_SUPPORT is None:
                Time.__class__.__import_type_support__()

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


class SystemStability(metaclass=Metaclass_SystemStability):
    """Message class 'SystemStability'."""

    __slots__ = [
        '_header',
        '_total_runtime_hours',
        '_num_failures',
        '_mtbf_hours',
        '_intervention_frequency',
        '_software_crashes',
        '_hardware_failures',
        '_emergency_stops',
        '_manual_resets',
        '_start_time',
        '_end_time',
    ]

    _fields_and_field_types = {
        'header': 'std_msgs/Header',
        'total_runtime_hours': 'double',
        'num_failures': 'int32',
        'mtbf_hours': 'double',
        'intervention_frequency': 'double',
        'software_crashes': 'int32',
        'hardware_failures': 'int32',
        'emergency_stops': 'int32',
        'manual_resets': 'int32',
        'start_time': 'builtin_interfaces/Time',
        'end_time': 'builtin_interfaces/Time',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['std_msgs', 'msg'], 'Header'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['builtin_interfaces', 'msg'], 'Time'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['builtin_interfaces', 'msg'], 'Time'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from std_msgs.msg import Header
        self.header = kwargs.get('header', Header())
        self.total_runtime_hours = kwargs.get('total_runtime_hours', float())
        self.num_failures = kwargs.get('num_failures', int())
        self.mtbf_hours = kwargs.get('mtbf_hours', float())
        self.intervention_frequency = kwargs.get('intervention_frequency', float())
        self.software_crashes = kwargs.get('software_crashes', int())
        self.hardware_failures = kwargs.get('hardware_failures', int())
        self.emergency_stops = kwargs.get('emergency_stops', int())
        self.manual_resets = kwargs.get('manual_resets', int())
        from builtin_interfaces.msg import Time
        self.start_time = kwargs.get('start_time', Time())
        from builtin_interfaces.msg import Time
        self.end_time = kwargs.get('end_time', Time())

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
        if self.total_runtime_hours != other.total_runtime_hours:
            return False
        if self.num_failures != other.num_failures:
            return False
        if self.mtbf_hours != other.mtbf_hours:
            return False
        if self.intervention_frequency != other.intervention_frequency:
            return False
        if self.software_crashes != other.software_crashes:
            return False
        if self.hardware_failures != other.hardware_failures:
            return False
        if self.emergency_stops != other.emergency_stops:
            return False
        if self.manual_resets != other.manual_resets:
            return False
        if self.start_time != other.start_time:
            return False
        if self.end_time != other.end_time:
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
    def total_runtime_hours(self):
        """Message field 'total_runtime_hours'."""
        return self._total_runtime_hours

    @total_runtime_hours.setter
    def total_runtime_hours(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'total_runtime_hours' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'total_runtime_hours' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._total_runtime_hours = value

    @builtins.property
    def num_failures(self):
        """Message field 'num_failures'."""
        return self._num_failures

    @num_failures.setter
    def num_failures(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'num_failures' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'num_failures' field must be an integer in [-2147483648, 2147483647]"
        self._num_failures = value

    @builtins.property
    def mtbf_hours(self):
        """Message field 'mtbf_hours'."""
        return self._mtbf_hours

    @mtbf_hours.setter
    def mtbf_hours(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'mtbf_hours' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'mtbf_hours' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._mtbf_hours = value

    @builtins.property
    def intervention_frequency(self):
        """Message field 'intervention_frequency'."""
        return self._intervention_frequency

    @intervention_frequency.setter
    def intervention_frequency(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'intervention_frequency' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'intervention_frequency' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._intervention_frequency = value

    @builtins.property
    def software_crashes(self):
        """Message field 'software_crashes'."""
        return self._software_crashes

    @software_crashes.setter
    def software_crashes(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'software_crashes' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'software_crashes' field must be an integer in [-2147483648, 2147483647]"
        self._software_crashes = value

    @builtins.property
    def hardware_failures(self):
        """Message field 'hardware_failures'."""
        return self._hardware_failures

    @hardware_failures.setter
    def hardware_failures(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'hardware_failures' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'hardware_failures' field must be an integer in [-2147483648, 2147483647]"
        self._hardware_failures = value

    @builtins.property
    def emergency_stops(self):
        """Message field 'emergency_stops'."""
        return self._emergency_stops

    @emergency_stops.setter
    def emergency_stops(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'emergency_stops' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'emergency_stops' field must be an integer in [-2147483648, 2147483647]"
        self._emergency_stops = value

    @builtins.property
    def manual_resets(self):
        """Message field 'manual_resets'."""
        return self._manual_resets

    @manual_resets.setter
    def manual_resets(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'manual_resets' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'manual_resets' field must be an integer in [-2147483648, 2147483647]"
        self._manual_resets = value

    @builtins.property
    def start_time(self):
        """Message field 'start_time'."""
        return self._start_time

    @start_time.setter
    def start_time(self, value):
        if __debug__:
            from builtin_interfaces.msg import Time
            assert \
                isinstance(value, Time), \
                "The 'start_time' field must be a sub message of type 'Time'"
        self._start_time = value

    @builtins.property
    def end_time(self):
        """Message field 'end_time'."""
        return self._end_time

    @end_time.setter
    def end_time(self, value):
        if __debug__:
            from builtin_interfaces.msg import Time
            assert \
                isinstance(value, Time), \
                "The 'end_time' field must be a sub message of type 'Time'"
        self._end_time = value
