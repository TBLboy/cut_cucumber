# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_tool:msg/GraspSuccessRate.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_GraspSuccessRate(type):
    """Metaclass of message 'GraspSuccessRate'."""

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
                'dexbot_interfaces_tool.msg.GraspSuccessRate')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__grasp_success_rate
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__grasp_success_rate
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__grasp_success_rate
            cls._TYPE_SUPPORT = module.type_support_msg__msg__grasp_success_rate
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__grasp_success_rate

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


class GraspSuccessRate(metaclass=Metaclass_GraspSuccessRate):
    """Message class 'GraspSuccessRate'."""

    __slots__ = [
        '_header',
        '_total_attempts',
        '_successful_grasps',
        '_failed_grasps',
        '_missed_grasps',
        '_drops',
        '_damages',
        '_placement_errors',
        '_success_rate',
        '_start_time',
        '_end_time',
    ]

    _fields_and_field_types = {
        'header': 'std_msgs/Header',
        'total_attempts': 'int32',
        'successful_grasps': 'int32',
        'failed_grasps': 'int32',
        'missed_grasps': 'int32',
        'drops': 'int32',
        'damages': 'int32',
        'placement_errors': 'int32',
        'success_rate': 'double',
        'start_time': 'builtin_interfaces/Time',
        'end_time': 'builtin_interfaces/Time',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['std_msgs', 'msg'], 'Header'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['builtin_interfaces', 'msg'], 'Time'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['builtin_interfaces', 'msg'], 'Time'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from std_msgs.msg import Header
        self.header = kwargs.get('header', Header())
        self.total_attempts = kwargs.get('total_attempts', int())
        self.successful_grasps = kwargs.get('successful_grasps', int())
        self.failed_grasps = kwargs.get('failed_grasps', int())
        self.missed_grasps = kwargs.get('missed_grasps', int())
        self.drops = kwargs.get('drops', int())
        self.damages = kwargs.get('damages', int())
        self.placement_errors = kwargs.get('placement_errors', int())
        self.success_rate = kwargs.get('success_rate', float())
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
        if self.total_attempts != other.total_attempts:
            return False
        if self.successful_grasps != other.successful_grasps:
            return False
        if self.failed_grasps != other.failed_grasps:
            return False
        if self.missed_grasps != other.missed_grasps:
            return False
        if self.drops != other.drops:
            return False
        if self.damages != other.damages:
            return False
        if self.placement_errors != other.placement_errors:
            return False
        if self.success_rate != other.success_rate:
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
    def total_attempts(self):
        """Message field 'total_attempts'."""
        return self._total_attempts

    @total_attempts.setter
    def total_attempts(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'total_attempts' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'total_attempts' field must be an integer in [-2147483648, 2147483647]"
        self._total_attempts = value

    @builtins.property
    def successful_grasps(self):
        """Message field 'successful_grasps'."""
        return self._successful_grasps

    @successful_grasps.setter
    def successful_grasps(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'successful_grasps' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'successful_grasps' field must be an integer in [-2147483648, 2147483647]"
        self._successful_grasps = value

    @builtins.property
    def failed_grasps(self):
        """Message field 'failed_grasps'."""
        return self._failed_grasps

    @failed_grasps.setter
    def failed_grasps(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'failed_grasps' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'failed_grasps' field must be an integer in [-2147483648, 2147483647]"
        self._failed_grasps = value

    @builtins.property
    def missed_grasps(self):
        """Message field 'missed_grasps'."""
        return self._missed_grasps

    @missed_grasps.setter
    def missed_grasps(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'missed_grasps' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'missed_grasps' field must be an integer in [-2147483648, 2147483647]"
        self._missed_grasps = value

    @builtins.property
    def drops(self):
        """Message field 'drops'."""
        return self._drops

    @drops.setter
    def drops(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'drops' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'drops' field must be an integer in [-2147483648, 2147483647]"
        self._drops = value

    @builtins.property
    def damages(self):
        """Message field 'damages'."""
        return self._damages

    @damages.setter
    def damages(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'damages' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'damages' field must be an integer in [-2147483648, 2147483647]"
        self._damages = value

    @builtins.property
    def placement_errors(self):
        """Message field 'placement_errors'."""
        return self._placement_errors

    @placement_errors.setter
    def placement_errors(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'placement_errors' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'placement_errors' field must be an integer in [-2147483648, 2147483647]"
        self._placement_errors = value

    @builtins.property
    def success_rate(self):
        """Message field 'success_rate'."""
        return self._success_rate

    @success_rate.setter
    def success_rate(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'success_rate' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'success_rate' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._success_rate = value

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
