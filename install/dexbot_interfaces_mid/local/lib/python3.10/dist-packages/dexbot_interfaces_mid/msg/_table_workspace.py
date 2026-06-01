# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_mid:msg/TableWorkspace.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_TableWorkspace(type):
    """Metaclass of message 'TableWorkspace'."""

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
                'dexbot_interfaces_mid.msg.TableWorkspace')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__table_workspace
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__table_workspace
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__table_workspace
            cls._TYPE_SUPPORT = module.type_support_msg__msg__table_workspace
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__table_workspace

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


class TableWorkspace(metaclass=Metaclass_TableWorkspace):
    """Message class 'TableWorkspace'."""

    __slots__ = [
        '_header',
        '_valid',
        '_table_surface_z_m',
        '_x_min_m',
        '_x_max_m',
        '_y_min_m',
        '_y_max_m',
    ]

    _fields_and_field_types = {
        'header': 'std_msgs/Header',
        'valid': 'boolean',
        'table_surface_z_m': 'double',
        'x_min_m': 'double',
        'x_max_m': 'double',
        'y_min_m': 'double',
        'y_max_m': 'double',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['std_msgs', 'msg'], 'Header'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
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
        self.table_surface_z_m = kwargs.get('table_surface_z_m', float())
        self.x_min_m = kwargs.get('x_min_m', float())
        self.x_max_m = kwargs.get('x_max_m', float())
        self.y_min_m = kwargs.get('y_min_m', float())
        self.y_max_m = kwargs.get('y_max_m', float())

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
        if self.table_surface_z_m != other.table_surface_z_m:
            return False
        if self.x_min_m != other.x_min_m:
            return False
        if self.x_max_m != other.x_max_m:
            return False
        if self.y_min_m != other.y_min_m:
            return False
        if self.y_max_m != other.y_max_m:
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
    def table_surface_z_m(self):
        """Message field 'table_surface_z_m'."""
        return self._table_surface_z_m

    @table_surface_z_m.setter
    def table_surface_z_m(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'table_surface_z_m' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'table_surface_z_m' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._table_surface_z_m = value

    @builtins.property
    def x_min_m(self):
        """Message field 'x_min_m'."""
        return self._x_min_m

    @x_min_m.setter
    def x_min_m(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'x_min_m' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'x_min_m' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._x_min_m = value

    @builtins.property
    def x_max_m(self):
        """Message field 'x_max_m'."""
        return self._x_max_m

    @x_max_m.setter
    def x_max_m(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'x_max_m' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'x_max_m' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._x_max_m = value

    @builtins.property
    def y_min_m(self):
        """Message field 'y_min_m'."""
        return self._y_min_m

    @y_min_m.setter
    def y_min_m(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'y_min_m' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'y_min_m' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._y_min_m = value

    @builtins.property
    def y_max_m(self):
        """Message field 'y_max_m'."""
        return self._y_max_m

    @y_max_m.setter
    def y_max_m(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'y_max_m' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'y_max_m' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._y_max_m = value
