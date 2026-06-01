# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_mid:msg/ObstacleBox.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_ObstacleBox(type):
    """Metaclass of message 'ObstacleBox'."""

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
            module = import_type_support('dexbot_interfaces_mid')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'dexbot_interfaces_mid.msg.ObstacleBox')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__obstacle_box
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__obstacle_box
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__obstacle_box
            cls._TYPE_SUPPORT = module.type_support_msg__msg__obstacle_box
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__obstacle_box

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


class ObstacleBox(metaclass=Metaclass_ObstacleBox):
    """Message class 'ObstacleBox'."""

    __slots__ = [
        '_header',
        '_valid',
        '_min_x_m',
        '_max_x_m',
        '_min_y_m',
        '_max_y_m',
        '_min_z_m',
        '_max_z_m',
    ]

    _fields_and_field_types = {
        'header': 'std_msgs/Header',
        'valid': 'boolean',
        'min_x_m': 'double',
        'max_x_m': 'double',
        'min_y_m': 'double',
        'max_y_m': 'double',
        'min_z_m': 'double',
        'max_z_m': 'double',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['std_msgs', 'msg'], 'Header'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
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
        self.valid = kwargs.get('valid', bool())
        self.min_x_m = kwargs.get('min_x_m', float())
        self.max_x_m = kwargs.get('max_x_m', float())
        self.min_y_m = kwargs.get('min_y_m', float())
        self.max_y_m = kwargs.get('max_y_m', float())
        self.min_z_m = kwargs.get('min_z_m', float())
        self.max_z_m = kwargs.get('max_z_m', float())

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
        if self.valid != other.valid:
            return False
        if self.min_x_m != other.min_x_m:
            return False
        if self.max_x_m != other.max_x_m:
            return False
        if self.min_y_m != other.min_y_m:
            return False
        if self.max_y_m != other.max_y_m:
            return False
        if self.min_z_m != other.min_z_m:
            return False
        if self.max_z_m != other.max_z_m:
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
    def valid(self):
        """Message field 'valid'."""
        return self._valid

    @valid.setter
    def valid(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'valid' field must be of type 'bool'"
        self._valid = value

    @builtins.property
    def min_x_m(self):
        """Message field 'min_x_m'."""
        return self._min_x_m

    @min_x_m.setter
    def min_x_m(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'min_x_m' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'min_x_m' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._min_x_m = value

    @builtins.property
    def max_x_m(self):
        """Message field 'max_x_m'."""
        return self._max_x_m

    @max_x_m.setter
    def max_x_m(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'max_x_m' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'max_x_m' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._max_x_m = value

    @builtins.property
    def min_y_m(self):
        """Message field 'min_y_m'."""
        return self._min_y_m

    @min_y_m.setter
    def min_y_m(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'min_y_m' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'min_y_m' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._min_y_m = value

    @builtins.property
    def max_y_m(self):
        """Message field 'max_y_m'."""
        return self._max_y_m

    @max_y_m.setter
    def max_y_m(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'max_y_m' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'max_y_m' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._max_y_m = value

    @builtins.property
    def min_z_m(self):
        """Message field 'min_z_m'."""
        return self._min_z_m

    @min_z_m.setter
    def min_z_m(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'min_z_m' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'min_z_m' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._min_z_m = value

    @builtins.property
    def max_z_m(self):
        """Message field 'max_z_m'."""
        return self._max_z_m

    @max_z_m.setter
    def max_z_m(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'max_z_m' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'max_z_m' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._max_z_m = value
