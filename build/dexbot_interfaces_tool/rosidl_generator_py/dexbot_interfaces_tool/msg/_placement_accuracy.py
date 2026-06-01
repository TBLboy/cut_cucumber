# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_tool:msg/PlacementAccuracy.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_PlacementAccuracy(type):
    """Metaclass of message 'PlacementAccuracy'."""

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
                'dexbot_interfaces_tool.msg.PlacementAccuracy')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__placement_accuracy
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__placement_accuracy
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__placement_accuracy
            cls._TYPE_SUPPORT = module.type_support_msg__msg__placement_accuracy
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__placement_accuracy

            from geometry_msgs.msg import Point
            if Point.__class__._TYPE_SUPPORT is None:
                Point.__class__.__import_type_support__()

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


class PlacementAccuracy(metaclass=Metaclass_PlacementAccuracy):
    """Message class 'PlacementAccuracy'."""

    __slots__ = [
        '_header',
        '_target_position',
        '_actual_position',
        '_position_error_m',
        '_target_angle_rad',
        '_actual_angle_rad',
        '_angle_error_rad',
        '_angle_error_deg',
        '_meets_threshold',
        '_task_id',
    ]

    _fields_and_field_types = {
        'header': 'std_msgs/Header',
        'target_position': 'geometry_msgs/Point',
        'actual_position': 'geometry_msgs/Point',
        'position_error_m': 'double',
        'target_angle_rad': 'double',
        'actual_angle_rad': 'double',
        'angle_error_rad': 'double',
        'angle_error_deg': 'double',
        'meets_threshold': 'boolean',
        'task_id': 'string',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['std_msgs', 'msg'], 'Header'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Point'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Point'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from std_msgs.msg import Header
        self.header = kwargs.get('header', Header())
        from geometry_msgs.msg import Point
        self.target_position = kwargs.get('target_position', Point())
        from geometry_msgs.msg import Point
        self.actual_position = kwargs.get('actual_position', Point())
        self.position_error_m = kwargs.get('position_error_m', float())
        self.target_angle_rad = kwargs.get('target_angle_rad', float())
        self.actual_angle_rad = kwargs.get('actual_angle_rad', float())
        self.angle_error_rad = kwargs.get('angle_error_rad', float())
        self.angle_error_deg = kwargs.get('angle_error_deg', float())
        self.meets_threshold = kwargs.get('meets_threshold', bool())
        self.task_id = kwargs.get('task_id', str())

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
        if self.target_position != other.target_position:
            return False
        if self.actual_position != other.actual_position:
            return False
        if self.position_error_m != other.position_error_m:
            return False
        if self.target_angle_rad != other.target_angle_rad:
            return False
        if self.actual_angle_rad != other.actual_angle_rad:
            return False
        if self.angle_error_rad != other.angle_error_rad:
            return False
        if self.angle_error_deg != other.angle_error_deg:
            return False
        if self.meets_threshold != other.meets_threshold:
            return False
        if self.task_id != other.task_id:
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
    def target_position(self):
        """Message field 'target_position'."""
        return self._target_position

    @target_position.setter
    def target_position(self, value):
        if __debug__:
            from geometry_msgs.msg import Point
            assert \
                isinstance(value, Point), \
                "The 'target_position' field must be a sub message of type 'Point'"
        self._target_position = value

    @builtins.property
    def actual_position(self):
        """Message field 'actual_position'."""
        return self._actual_position

    @actual_position.setter
    def actual_position(self, value):
        if __debug__:
            from geometry_msgs.msg import Point
            assert \
                isinstance(value, Point), \
                "The 'actual_position' field must be a sub message of type 'Point'"
        self._actual_position = value

    @builtins.property
    def position_error_m(self):
        """Message field 'position_error_m'."""
        return self._position_error_m

    @position_error_m.setter
    def position_error_m(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'position_error_m' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'position_error_m' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._position_error_m = value

    @builtins.property
    def target_angle_rad(self):
        """Message field 'target_angle_rad'."""
        return self._target_angle_rad

    @target_angle_rad.setter
    def target_angle_rad(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'target_angle_rad' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'target_angle_rad' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._target_angle_rad = value

    @builtins.property
    def actual_angle_rad(self):
        """Message field 'actual_angle_rad'."""
        return self._actual_angle_rad

    @actual_angle_rad.setter
    def actual_angle_rad(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'actual_angle_rad' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'actual_angle_rad' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._actual_angle_rad = value

    @builtins.property
    def angle_error_rad(self):
        """Message field 'angle_error_rad'."""
        return self._angle_error_rad

    @angle_error_rad.setter
    def angle_error_rad(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'angle_error_rad' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'angle_error_rad' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._angle_error_rad = value

    @builtins.property
    def angle_error_deg(self):
        """Message field 'angle_error_deg'."""
        return self._angle_error_deg

    @angle_error_deg.setter
    def angle_error_deg(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'angle_error_deg' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'angle_error_deg' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._angle_error_deg = value

    @builtins.property
    def meets_threshold(self):
        """Message field 'meets_threshold'."""
        return self._meets_threshold

    @meets_threshold.setter
    def meets_threshold(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'meets_threshold' field must be of type 'bool'"
        self._meets_threshold = value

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
