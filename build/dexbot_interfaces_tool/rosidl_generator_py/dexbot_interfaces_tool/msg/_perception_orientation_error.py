# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_tool:msg/PerceptionOrientationError.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

# Member 'predicted_rotation'
# Member 'ground_truth_rotation'
import numpy  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_PerceptionOrientationError(type):
    """Metaclass of message 'PerceptionOrientationError'."""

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
                'dexbot_interfaces_tool.msg.PerceptionOrientationError')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__perception_orientation_error
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__perception_orientation_error
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__perception_orientation_error
            cls._TYPE_SUPPORT = module.type_support_msg__msg__perception_orientation_error
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__perception_orientation_error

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


class PerceptionOrientationError(metaclass=Metaclass_PerceptionOrientationError):
    """Message class 'PerceptionOrientationError'."""

    __slots__ = [
        '_header',
        '_predicted_rotation',
        '_ground_truth_rotation',
        '_orientation_error_rad',
        '_orientation_error_deg',
        '_object_id',
    ]

    _fields_and_field_types = {
        'header': 'std_msgs/Header',
        'predicted_rotation': 'double[9]',
        'ground_truth_rotation': 'double[9]',
        'orientation_error_rad': 'double',
        'orientation_error_deg': 'double',
        'object_id': 'string',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['std_msgs', 'msg'], 'Header'),  # noqa: E501
        rosidl_parser.definition.Array(rosidl_parser.definition.BasicType('double'), 9),  # noqa: E501
        rosidl_parser.definition.Array(rosidl_parser.definition.BasicType('double'), 9),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from std_msgs.msg import Header
        self.header = kwargs.get('header', Header())
        if 'predicted_rotation' not in kwargs:
            self.predicted_rotation = numpy.zeros(9, dtype=numpy.float64)
        else:
            self.predicted_rotation = kwargs.get('predicted_rotation')
        if 'ground_truth_rotation' not in kwargs:
            self.ground_truth_rotation = numpy.zeros(9, dtype=numpy.float64)
        else:
            self.ground_truth_rotation = kwargs.get('ground_truth_rotation')
        self.orientation_error_rad = kwargs.get('orientation_error_rad', float())
        self.orientation_error_deg = kwargs.get('orientation_error_deg', float())
        self.object_id = kwargs.get('object_id', str())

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
        if any(self.predicted_rotation != other.predicted_rotation):
            return False
        if any(self.ground_truth_rotation != other.ground_truth_rotation):
            return False
        if self.orientation_error_rad != other.orientation_error_rad:
            return False
        if self.orientation_error_deg != other.orientation_error_deg:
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
    def predicted_rotation(self):
        """Message field 'predicted_rotation'."""
        return self._predicted_rotation

    @predicted_rotation.setter
    def predicted_rotation(self, value):
        if isinstance(value, numpy.ndarray):
            assert value.dtype == numpy.float64, \
                "The 'predicted_rotation' numpy.ndarray() must have the dtype of 'numpy.float64'"
            assert value.size == 9, \
                "The 'predicted_rotation' numpy.ndarray() must have a size of 9"
            self._predicted_rotation = value
            return
        if __debug__:
            from collections.abc import Sequence
            from collections.abc import Set
            from collections import UserList
            from collections import UserString
            assert \
                ((isinstance(value, Sequence) or
                  isinstance(value, Set) or
                  isinstance(value, UserList)) and
                 not isinstance(value, str) and
                 not isinstance(value, UserString) and
                 len(value) == 9 and
                 all(isinstance(v, float) for v in value) and
                 all(not (val < -1.7976931348623157e+308 or val > 1.7976931348623157e+308) or math.isinf(val) for val in value)), \
                "The 'predicted_rotation' field must be a set or sequence with length 9 and each value of type 'float' and each double in [-179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000, 179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000]"
        self._predicted_rotation = numpy.array(value, dtype=numpy.float64)

    @builtins.property
    def ground_truth_rotation(self):
        """Message field 'ground_truth_rotation'."""
        return self._ground_truth_rotation

    @ground_truth_rotation.setter
    def ground_truth_rotation(self, value):
        if isinstance(value, numpy.ndarray):
            assert value.dtype == numpy.float64, \
                "The 'ground_truth_rotation' numpy.ndarray() must have the dtype of 'numpy.float64'"
            assert value.size == 9, \
                "The 'ground_truth_rotation' numpy.ndarray() must have a size of 9"
            self._ground_truth_rotation = value
            return
        if __debug__:
            from collections.abc import Sequence
            from collections.abc import Set
            from collections import UserList
            from collections import UserString
            assert \
                ((isinstance(value, Sequence) or
                  isinstance(value, Set) or
                  isinstance(value, UserList)) and
                 not isinstance(value, str) and
                 not isinstance(value, UserString) and
                 len(value) == 9 and
                 all(isinstance(v, float) for v in value) and
                 all(not (val < -1.7976931348623157e+308 or val > 1.7976931348623157e+308) or math.isinf(val) for val in value)), \
                "The 'ground_truth_rotation' field must be a set or sequence with length 9 and each value of type 'float' and each double in [-179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000, 179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000]"
        self._ground_truth_rotation = numpy.array(value, dtype=numpy.float64)

    @builtins.property
    def orientation_error_rad(self):
        """Message field 'orientation_error_rad'."""
        return self._orientation_error_rad

    @orientation_error_rad.setter
    def orientation_error_rad(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'orientation_error_rad' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'orientation_error_rad' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._orientation_error_rad = value

    @builtins.property
    def orientation_error_deg(self):
        """Message field 'orientation_error_deg'."""
        return self._orientation_error_deg

    @orientation_error_deg.setter
    def orientation_error_deg(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'orientation_error_deg' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'orientation_error_deg' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._orientation_error_deg = value

    @builtins.property
    def object_id(self):
        """Message field 'object_id'."""
        return self._object_id

    @object_id.setter
    def object_id(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'object_id' field must be of type 'str'"
        self._object_id = value
