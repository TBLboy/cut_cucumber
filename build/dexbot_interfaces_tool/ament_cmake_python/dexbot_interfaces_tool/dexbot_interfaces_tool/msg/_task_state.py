# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_tool:msg/TaskState.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_TaskState(type):
    """Metaclass of message 'TaskState'."""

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
                'dexbot_interfaces_tool.msg.TaskState')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__task_state
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__task_state
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__task_state
            cls._TYPE_SUPPORT = module.type_support_msg__msg__task_state
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__task_state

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


class TaskState(metaclass=Metaclass_TaskState):
    """Message class 'TaskState'."""

    __slots__ = [
        '_header',
        '_state',
        '_previous_state',
        '_state_entry_time',
        '_state_duration',
        '_detection_duration',
        '_grasp_planning_duration',
        '_grasp_execution_duration',
        '_place_planning_duration',
        '_place_execution_duration',
        '_task_id',
        '_object_id',
    ]

    _fields_and_field_types = {
        'header': 'std_msgs/Header',
        'state': 'string',
        'previous_state': 'string',
        'state_entry_time': 'builtin_interfaces/Time',
        'state_duration': 'double',
        'detection_duration': 'double',
        'grasp_planning_duration': 'double',
        'grasp_execution_duration': 'double',
        'place_planning_duration': 'double',
        'place_execution_duration': 'double',
        'task_id': 'string',
        'object_id': 'uint32',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['std_msgs', 'msg'], 'Header'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['builtin_interfaces', 'msg'], 'Time'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('uint32'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from std_msgs.msg import Header
        self.header = kwargs.get('header', Header())
        self.state = kwargs.get('state', str())
        self.previous_state = kwargs.get('previous_state', str())
        from builtin_interfaces.msg import Time
        self.state_entry_time = kwargs.get('state_entry_time', Time())
        self.state_duration = kwargs.get('state_duration', float())
        self.detection_duration = kwargs.get('detection_duration', float())
        self.grasp_planning_duration = kwargs.get('grasp_planning_duration', float())
        self.grasp_execution_duration = kwargs.get('grasp_execution_duration', float())
        self.place_planning_duration = kwargs.get('place_planning_duration', float())
        self.place_execution_duration = kwargs.get('place_execution_duration', float())
        self.task_id = kwargs.get('task_id', str())
        self.object_id = kwargs.get('object_id', int())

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
        if self.state != other.state:
            return False
        if self.previous_state != other.previous_state:
            return False
        if self.state_entry_time != other.state_entry_time:
            return False
        if self.state_duration != other.state_duration:
            return False
        if self.detection_duration != other.detection_duration:
            return False
        if self.grasp_planning_duration != other.grasp_planning_duration:
            return False
        if self.grasp_execution_duration != other.grasp_execution_duration:
            return False
        if self.place_planning_duration != other.place_planning_duration:
            return False
        if self.place_execution_duration != other.place_execution_duration:
            return False
        if self.task_id != other.task_id:
            return False
        if self.object_id != other.object_id:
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
    def previous_state(self):
        """Message field 'previous_state'."""
        return self._previous_state

    @previous_state.setter
    def previous_state(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'previous_state' field must be of type 'str'"
        self._previous_state = value

    @builtins.property
    def state_entry_time(self):
        """Message field 'state_entry_time'."""
        return self._state_entry_time

    @state_entry_time.setter
    def state_entry_time(self, value):
        if __debug__:
            from builtin_interfaces.msg import Time
            assert \
                isinstance(value, Time), \
                "The 'state_entry_time' field must be a sub message of type 'Time'"
        self._state_entry_time = value

    @builtins.property
    def state_duration(self):
        """Message field 'state_duration'."""
        return self._state_duration

    @state_duration.setter
    def state_duration(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'state_duration' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'state_duration' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._state_duration = value

    @builtins.property
    def detection_duration(self):
        """Message field 'detection_duration'."""
        return self._detection_duration

    @detection_duration.setter
    def detection_duration(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'detection_duration' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'detection_duration' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._detection_duration = value

    @builtins.property
    def grasp_planning_duration(self):
        """Message field 'grasp_planning_duration'."""
        return self._grasp_planning_duration

    @grasp_planning_duration.setter
    def grasp_planning_duration(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'grasp_planning_duration' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'grasp_planning_duration' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._grasp_planning_duration = value

    @builtins.property
    def grasp_execution_duration(self):
        """Message field 'grasp_execution_duration'."""
        return self._grasp_execution_duration

    @grasp_execution_duration.setter
    def grasp_execution_duration(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'grasp_execution_duration' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'grasp_execution_duration' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._grasp_execution_duration = value

    @builtins.property
    def place_planning_duration(self):
        """Message field 'place_planning_duration'."""
        return self._place_planning_duration

    @place_planning_duration.setter
    def place_planning_duration(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'place_planning_duration' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'place_planning_duration' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._place_planning_duration = value

    @builtins.property
    def place_execution_duration(self):
        """Message field 'place_execution_duration'."""
        return self._place_execution_duration

    @place_execution_duration.setter
    def place_execution_duration(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'place_execution_duration' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'place_execution_duration' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._place_execution_duration = value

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
    def object_id(self):
        """Message field 'object_id'."""
        return self._object_id

    @object_id.setter
    def object_id(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'object_id' field must be of type 'int'"
            assert value >= 0 and value < 4294967296, \
                "The 'object_id' field must be an unsigned integer in [0, 4294967295]"
        self._object_id = value
