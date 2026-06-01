# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_tool:msg/EndToEndTime.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_EndToEndTime(type):
    """Metaclass of message 'EndToEndTime'."""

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
                'dexbot_interfaces_tool.msg.EndToEndTime')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__end_to_end_time
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__end_to_end_time
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__end_to_end_time
            cls._TYPE_SUPPORT = module.type_support_msg__msg__end_to_end_time
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__end_to_end_time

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


class EndToEndTime(metaclass=Metaclass_EndToEndTime):
    """Message class 'EndToEndTime'."""

    __slots__ = [
        '_header',
        '_command_received_time_ns',
        '_ready_for_next_time_ns',
        '_execution_time_s',
        '_task_id',
        '_perception_time_s',
        '_planning_time_s',
        '_execution_time_s_detail',
        '_placement_time_s',
    ]

    _fields_and_field_types = {
        'header': 'std_msgs/Header',
        'command_received_time_ns': 'int64',
        'ready_for_next_time_ns': 'int64',
        'execution_time_s': 'double',
        'task_id': 'string',
        'perception_time_s': 'double',
        'planning_time_s': 'double',
        'execution_time_s_detail': 'double',
        'placement_time_s': 'double',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['std_msgs', 'msg'], 'Header'),  # noqa: E501
        rosidl_parser.definition.BasicType('int64'),  # noqa: E501
        rosidl_parser.definition.BasicType('int64'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from std_msgs.msg import Header
        self.header = kwargs.get('header', Header())
        self.command_received_time_ns = kwargs.get('command_received_time_ns', int())
        self.ready_for_next_time_ns = kwargs.get('ready_for_next_time_ns', int())
        self.execution_time_s = kwargs.get('execution_time_s', float())
        self.task_id = kwargs.get('task_id', str())
        self.perception_time_s = kwargs.get('perception_time_s', float())
        self.planning_time_s = kwargs.get('planning_time_s', float())
        self.execution_time_s_detail = kwargs.get('execution_time_s_detail', float())
        self.placement_time_s = kwargs.get('placement_time_s', float())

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
        if self.command_received_time_ns != other.command_received_time_ns:
            return False
        if self.ready_for_next_time_ns != other.ready_for_next_time_ns:
            return False
        if self.execution_time_s != other.execution_time_s:
            return False
        if self.task_id != other.task_id:
            return False
        if self.perception_time_s != other.perception_time_s:
            return False
        if self.planning_time_s != other.planning_time_s:
            return False
        if self.execution_time_s_detail != other.execution_time_s_detail:
            return False
        if self.placement_time_s != other.placement_time_s:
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
    def command_received_time_ns(self):
        """Message field 'command_received_time_ns'."""
        return self._command_received_time_ns

    @command_received_time_ns.setter
    def command_received_time_ns(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'command_received_time_ns' field must be of type 'int'"
            assert value >= -9223372036854775808 and value < 9223372036854775808, \
                "The 'command_received_time_ns' field must be an integer in [-9223372036854775808, 9223372036854775807]"
        self._command_received_time_ns = value

    @builtins.property
    def ready_for_next_time_ns(self):
        """Message field 'ready_for_next_time_ns'."""
        return self._ready_for_next_time_ns

    @ready_for_next_time_ns.setter
    def ready_for_next_time_ns(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'ready_for_next_time_ns' field must be of type 'int'"
            assert value >= -9223372036854775808 and value < 9223372036854775808, \
                "The 'ready_for_next_time_ns' field must be an integer in [-9223372036854775808, 9223372036854775807]"
        self._ready_for_next_time_ns = value

    @builtins.property
    def execution_time_s(self):
        """Message field 'execution_time_s'."""
        return self._execution_time_s

    @execution_time_s.setter
    def execution_time_s(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'execution_time_s' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'execution_time_s' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._execution_time_s = value

    @builtins.property
    def task_id(self):
        """Message field 'task_id'."""
        return self._task_id

    @task_id.setter
    def task_id(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'task_id' field must be of type 'str'"
        self._task_id = value

    @builtins.property
    def perception_time_s(self):
        """Message field 'perception_time_s'."""
        return self._perception_time_s

    @perception_time_s.setter
    def perception_time_s(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'perception_time_s' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'perception_time_s' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._perception_time_s = value

    @builtins.property
    def planning_time_s(self):
        """Message field 'planning_time_s'."""
        return self._planning_time_s

    @planning_time_s.setter
    def planning_time_s(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'planning_time_s' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'planning_time_s' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._planning_time_s = value

    @builtins.property
    def execution_time_s_detail(self):
        """Message field 'execution_time_s_detail'."""
        return self._execution_time_s_detail

    @execution_time_s_detail.setter
    def execution_time_s_detail(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'execution_time_s_detail' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'execution_time_s_detail' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._execution_time_s_detail = value

    @builtins.property
    def placement_time_s(self):
        """Message field 'placement_time_s'."""
        return self._placement_time_s

    @placement_time_s.setter
    def placement_time_s(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'placement_time_s' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'placement_time_s' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._placement_time_s = value
