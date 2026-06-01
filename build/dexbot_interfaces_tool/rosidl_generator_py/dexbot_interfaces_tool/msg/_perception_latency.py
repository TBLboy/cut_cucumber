# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_tool:msg/PerceptionLatency.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_PerceptionLatency(type):
    """Metaclass of message 'PerceptionLatency'."""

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
                'dexbot_interfaces_tool.msg.PerceptionLatency')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__perception_latency
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__perception_latency
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__perception_latency
            cls._TYPE_SUPPORT = module.type_support_msg__msg__perception_latency
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__perception_latency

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


class PerceptionLatency(metaclass=Metaclass_PerceptionLatency):
    """Message class 'PerceptionLatency'."""

    __slots__ = [
        '_header',
        '_image_capture_time_ns',
        '_perception_output_time_ns',
        '_latency_ms',
        '_num_objects',
        '_frame_id',
    ]

    _fields_and_field_types = {
        'header': 'std_msgs/Header',
        'image_capture_time_ns': 'int64',
        'perception_output_time_ns': 'int64',
        'latency_ms': 'double',
        'num_objects': 'int32',
        'frame_id': 'string',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['std_msgs', 'msg'], 'Header'),  # noqa: E501
        rosidl_parser.definition.BasicType('int64'),  # noqa: E501
        rosidl_parser.definition.BasicType('int64'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from std_msgs.msg import Header
        self.header = kwargs.get('header', Header())
        self.image_capture_time_ns = kwargs.get('image_capture_time_ns', int())
        self.perception_output_time_ns = kwargs.get('perception_output_time_ns', int())
        self.latency_ms = kwargs.get('latency_ms', float())
        self.num_objects = kwargs.get('num_objects', int())
        self.frame_id = kwargs.get('frame_id', str())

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
        if self.image_capture_time_ns != other.image_capture_time_ns:
            return False
        if self.perception_output_time_ns != other.perception_output_time_ns:
            return False
        if self.latency_ms != other.latency_ms:
            return False
        if self.num_objects != other.num_objects:
            return False
        if self.frame_id != other.frame_id:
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
    def image_capture_time_ns(self):
        """Message field 'image_capture_time_ns'."""
        return self._image_capture_time_ns

    @image_capture_time_ns.setter
    def image_capture_time_ns(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'image_capture_time_ns' field must be of type 'int'"
            assert value >= -9223372036854775808 and value < 9223372036854775808, \
                "The 'image_capture_time_ns' field must be an integer in [-9223372036854775808, 9223372036854775807]"
        self._image_capture_time_ns = value

    @builtins.property
    def perception_output_time_ns(self):
        """Message field 'perception_output_time_ns'."""
        return self._perception_output_time_ns

    @perception_output_time_ns.setter
    def perception_output_time_ns(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'perception_output_time_ns' field must be of type 'int'"
            assert value >= -9223372036854775808 and value < 9223372036854775808, \
                "The 'perception_output_time_ns' field must be an integer in [-9223372036854775808, 9223372036854775807]"
        self._perception_output_time_ns = value

    @builtins.property
    def latency_ms(self):
        """Message field 'latency_ms'."""
        return self._latency_ms

    @latency_ms.setter
    def latency_ms(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'latency_ms' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'latency_ms' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._latency_ms = value

    @builtins.property
    def num_objects(self):
        """Message field 'num_objects'."""
        return self._num_objects

    @num_objects.setter
    def num_objects(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'num_objects' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'num_objects' field must be an integer in [-2147483648, 2147483647]"
        self._num_objects = value

    @builtins.property
    def frame_id(self):
        """Message field 'frame_id'."""
        return self._frame_id

    @frame_id.setter
    def frame_id(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'frame_id' field must be of type 'str'"
        self._frame_id = value
