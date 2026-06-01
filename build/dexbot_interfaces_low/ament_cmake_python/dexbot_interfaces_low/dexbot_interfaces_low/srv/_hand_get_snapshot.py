# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_low:srv/HandGetSnapshot.idl
# generated code does not contain a copyright notice


# Import statements for member types

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_HandGetSnapshot_Request(type):
    """Metaclass of message 'HandGetSnapshot_Request'."""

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
            module = import_type_support('dexbot_interfaces_low')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'dexbot_interfaces_low.srv.HandGetSnapshot_Request')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__srv__hand_get_snapshot__request
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__srv__hand_get_snapshot__request
            cls._CONVERT_TO_PY = module.convert_to_py_msg__srv__hand_get_snapshot__request
            cls._TYPE_SUPPORT = module.type_support_msg__srv__hand_get_snapshot__request
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__srv__hand_get_snapshot__request

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class HandGetSnapshot_Request(metaclass=Metaclass_HandGetSnapshot_Request):
    """Message class 'HandGetSnapshot_Request'."""

    __slots__ = [
    ]

    _fields_and_field_types = {
    }

    SLOT_TYPES = (
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))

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
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)


# Import statements for member types

# Member 'angle_pct'
# Member 'angle_u8'
# Member 'speed_pct'
# Member 'speed_u8'
# Member 'torque_pct'
# Member 'torque_u8'
# Member 'force_thumb_u8'
# Member 'force_index_u8'
# Member 'force_middle_u8'
# Member 'force_ring_u8'
# Member 'force_pinky_u8'
import array  # noqa: E402, I100

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

# already imported above
# import rosidl_parser.definition


class Metaclass_HandGetSnapshot_Response(type):
    """Metaclass of message 'HandGetSnapshot_Response'."""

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
            module = import_type_support('dexbot_interfaces_low')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'dexbot_interfaces_low.srv.HandGetSnapshot_Response')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__srv__hand_get_snapshot__response
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__srv__hand_get_snapshot__response
            cls._CONVERT_TO_PY = module.convert_to_py_msg__srv__hand_get_snapshot__response
            cls._TYPE_SUPPORT = module.type_support_msg__srv__hand_get_snapshot__response
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__srv__hand_get_snapshot__response

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class HandGetSnapshot_Response(metaclass=Metaclass_HandGetSnapshot_Response):
    """Message class 'HandGetSnapshot_Response'."""

    __slots__ = [
        '_success',
        '_message',
        '_timestamp',
        '_model',
        '_side',
        '_angle_pct',
        '_angle_u8',
        '_speed_pct',
        '_speed_u8',
        '_torque_pct',
        '_torque_u8',
        '_force_rows',
        '_force_cols',
        '_force_thumb_u8',
        '_force_index_u8',
        '_force_middle_u8',
        '_force_ring_u8',
        '_force_pinky_u8',
    ]

    _fields_and_field_types = {
        'success': 'boolean',
        'message': 'string',
        'timestamp': 'double',
        'model': 'string',
        'side': 'string',
        'angle_pct': 'sequence<double>',
        'angle_u8': 'sequence<uint8>',
        'speed_pct': 'sequence<double>',
        'speed_u8': 'sequence<uint8>',
        'torque_pct': 'sequence<double>',
        'torque_u8': 'sequence<uint8>',
        'force_rows': 'uint32',
        'force_cols': 'uint32',
        'force_thumb_u8': 'sequence<uint8>',
        'force_index_u8': 'sequence<uint8>',
        'force_middle_u8': 'sequence<uint8>',
        'force_ring_u8': 'sequence<uint8>',
        'force_pinky_u8': 'sequence<uint8>',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('double')),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('uint8')),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('double')),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('uint8')),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('double')),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('uint8')),  # noqa: E501
        rosidl_parser.definition.BasicType('uint32'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint32'),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('uint8')),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('uint8')),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('uint8')),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('uint8')),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('uint8')),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.success = kwargs.get('success', bool())
        self.message = kwargs.get('message', str())
        self.timestamp = kwargs.get('timestamp', float())
        self.model = kwargs.get('model', str())
        self.side = kwargs.get('side', str())
        self.angle_pct = array.array('d', kwargs.get('angle_pct', []))
        self.angle_u8 = array.array('B', kwargs.get('angle_u8', []))
        self.speed_pct = array.array('d', kwargs.get('speed_pct', []))
        self.speed_u8 = array.array('B', kwargs.get('speed_u8', []))
        self.torque_pct = array.array('d', kwargs.get('torque_pct', []))
        self.torque_u8 = array.array('B', kwargs.get('torque_u8', []))
        self.force_rows = kwargs.get('force_rows', int())
        self.force_cols = kwargs.get('force_cols', int())
        self.force_thumb_u8 = array.array('B', kwargs.get('force_thumb_u8', []))
        self.force_index_u8 = array.array('B', kwargs.get('force_index_u8', []))
        self.force_middle_u8 = array.array('B', kwargs.get('force_middle_u8', []))
        self.force_ring_u8 = array.array('B', kwargs.get('force_ring_u8', []))
        self.force_pinky_u8 = array.array('B', kwargs.get('force_pinky_u8', []))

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
        if self.success != other.success:
            return False
        if self.message != other.message:
            return False
        if self.timestamp != other.timestamp:
            return False
        if self.model != other.model:
            return False
        if self.side != other.side:
            return False
        if self.angle_pct != other.angle_pct:
            return False
        if self.angle_u8 != other.angle_u8:
            return False
        if self.speed_pct != other.speed_pct:
            return False
        if self.speed_u8 != other.speed_u8:
            return False
        if self.torque_pct != other.torque_pct:
            return False
        if self.torque_u8 != other.torque_u8:
            return False
        if self.force_rows != other.force_rows:
            return False
        if self.force_cols != other.force_cols:
            return False
        if self.force_thumb_u8 != other.force_thumb_u8:
            return False
        if self.force_index_u8 != other.force_index_u8:
            return False
        if self.force_middle_u8 != other.force_middle_u8:
            return False
        if self.force_ring_u8 != other.force_ring_u8:
            return False
        if self.force_pinky_u8 != other.force_pinky_u8:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def success(self):
        """Message field 'success'."""
        return self._success

    @success.setter
    def success(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'success' field must be of type 'bool'"
        self._success = value

    @builtins.property
    def message(self):
        """Message field 'message'."""
        return self._message

    @message.setter
    def message(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'message' field must be of type 'str'"
        self._message = value

    @builtins.property
    def timestamp(self):
        """Message field 'timestamp'."""
        return self._timestamp

    @timestamp.setter
    def timestamp(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'timestamp' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'timestamp' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._timestamp = value

    @builtins.property
    def model(self):
        """Message field 'model'."""
        return self._model

    @model.setter
    def model(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'model' field must be of type 'str'"
        self._model = value

    @builtins.property
    def side(self):
        """Message field 'side'."""
        return self._side

    @side.setter
    def side(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'side' field must be of type 'str'"
        self._side = value

    @builtins.property
    def angle_pct(self):
        """Message field 'angle_pct'."""
        return self._angle_pct

    @angle_pct.setter
    def angle_pct(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'd', \
                "The 'angle_pct' array.array() must have the type code of 'd'"
            self._angle_pct = value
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
                 all(isinstance(v, float) for v in value) and
                 all(not (val < -1.7976931348623157e+308 or val > 1.7976931348623157e+308) or math.isinf(val) for val in value)), \
                "The 'angle_pct' field must be a set or sequence and each value of type 'float' and each double in [-179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000, 179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000]"
        self._angle_pct = array.array('d', value)

    @builtins.property
    def angle_u8(self):
        """Message field 'angle_u8'."""
        return self._angle_u8

    @angle_u8.setter
    def angle_u8(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'B', \
                "The 'angle_u8' array.array() must have the type code of 'B'"
            self._angle_u8 = value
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
                 all(isinstance(v, int) for v in value) and
                 all(val >= 0 and val < 256 for val in value)), \
                "The 'angle_u8' field must be a set or sequence and each value of type 'int' and each unsigned integer in [0, 255]"
        self._angle_u8 = array.array('B', value)

    @builtins.property
    def speed_pct(self):
        """Message field 'speed_pct'."""
        return self._speed_pct

    @speed_pct.setter
    def speed_pct(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'd', \
                "The 'speed_pct' array.array() must have the type code of 'd'"
            self._speed_pct = value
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
                 all(isinstance(v, float) for v in value) and
                 all(not (val < -1.7976931348623157e+308 or val > 1.7976931348623157e+308) or math.isinf(val) for val in value)), \
                "The 'speed_pct' field must be a set or sequence and each value of type 'float' and each double in [-179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000, 179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000]"
        self._speed_pct = array.array('d', value)

    @builtins.property
    def speed_u8(self):
        """Message field 'speed_u8'."""
        return self._speed_u8

    @speed_u8.setter
    def speed_u8(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'B', \
                "The 'speed_u8' array.array() must have the type code of 'B'"
            self._speed_u8 = value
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
                 all(isinstance(v, int) for v in value) and
                 all(val >= 0 and val < 256 for val in value)), \
                "The 'speed_u8' field must be a set or sequence and each value of type 'int' and each unsigned integer in [0, 255]"
        self._speed_u8 = array.array('B', value)

    @builtins.property
    def torque_pct(self):
        """Message field 'torque_pct'."""
        return self._torque_pct

    @torque_pct.setter
    def torque_pct(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'd', \
                "The 'torque_pct' array.array() must have the type code of 'd'"
            self._torque_pct = value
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
                 all(isinstance(v, float) for v in value) and
                 all(not (val < -1.7976931348623157e+308 or val > 1.7976931348623157e+308) or math.isinf(val) for val in value)), \
                "The 'torque_pct' field must be a set or sequence and each value of type 'float' and each double in [-179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000, 179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000]"
        self._torque_pct = array.array('d', value)

    @builtins.property
    def torque_u8(self):
        """Message field 'torque_u8'."""
        return self._torque_u8

    @torque_u8.setter
    def torque_u8(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'B', \
                "The 'torque_u8' array.array() must have the type code of 'B'"
            self._torque_u8 = value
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
                 all(isinstance(v, int) for v in value) and
                 all(val >= 0 and val < 256 for val in value)), \
                "The 'torque_u8' field must be a set or sequence and each value of type 'int' and each unsigned integer in [0, 255]"
        self._torque_u8 = array.array('B', value)

    @builtins.property
    def force_rows(self):
        """Message field 'force_rows'."""
        return self._force_rows

    @force_rows.setter
    def force_rows(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'force_rows' field must be of type 'int'"
            assert value >= 0 and value < 4294967296, \
                "The 'force_rows' field must be an unsigned integer in [0, 4294967295]"
        self._force_rows = value

    @builtins.property
    def force_cols(self):
        """Message field 'force_cols'."""
        return self._force_cols

    @force_cols.setter
    def force_cols(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'force_cols' field must be of type 'int'"
            assert value >= 0 and value < 4294967296, \
                "The 'force_cols' field must be an unsigned integer in [0, 4294967295]"
        self._force_cols = value

    @builtins.property
    def force_thumb_u8(self):
        """Message field 'force_thumb_u8'."""
        return self._force_thumb_u8

    @force_thumb_u8.setter
    def force_thumb_u8(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'B', \
                "The 'force_thumb_u8' array.array() must have the type code of 'B'"
            self._force_thumb_u8 = value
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
                 all(isinstance(v, int) for v in value) and
                 all(val >= 0 and val < 256 for val in value)), \
                "The 'force_thumb_u8' field must be a set or sequence and each value of type 'int' and each unsigned integer in [0, 255]"
        self._force_thumb_u8 = array.array('B', value)

    @builtins.property
    def force_index_u8(self):
        """Message field 'force_index_u8'."""
        return self._force_index_u8

    @force_index_u8.setter
    def force_index_u8(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'B', \
                "The 'force_index_u8' array.array() must have the type code of 'B'"
            self._force_index_u8 = value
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
                 all(isinstance(v, int) for v in value) and
                 all(val >= 0 and val < 256 for val in value)), \
                "The 'force_index_u8' field must be a set or sequence and each value of type 'int' and each unsigned integer in [0, 255]"
        self._force_index_u8 = array.array('B', value)

    @builtins.property
    def force_middle_u8(self):
        """Message field 'force_middle_u8'."""
        return self._force_middle_u8

    @force_middle_u8.setter
    def force_middle_u8(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'B', \
                "The 'force_middle_u8' array.array() must have the type code of 'B'"
            self._force_middle_u8 = value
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
                 all(isinstance(v, int) for v in value) and
                 all(val >= 0 and val < 256 for val in value)), \
                "The 'force_middle_u8' field must be a set or sequence and each value of type 'int' and each unsigned integer in [0, 255]"
        self._force_middle_u8 = array.array('B', value)

    @builtins.property
    def force_ring_u8(self):
        """Message field 'force_ring_u8'."""
        return self._force_ring_u8

    @force_ring_u8.setter
    def force_ring_u8(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'B', \
                "The 'force_ring_u8' array.array() must have the type code of 'B'"
            self._force_ring_u8 = value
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
                 all(isinstance(v, int) for v in value) and
                 all(val >= 0 and val < 256 for val in value)), \
                "The 'force_ring_u8' field must be a set or sequence and each value of type 'int' and each unsigned integer in [0, 255]"
        self._force_ring_u8 = array.array('B', value)

    @builtins.property
    def force_pinky_u8(self):
        """Message field 'force_pinky_u8'."""
        return self._force_pinky_u8

    @force_pinky_u8.setter
    def force_pinky_u8(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'B', \
                "The 'force_pinky_u8' array.array() must have the type code of 'B'"
            self._force_pinky_u8 = value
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
                 all(isinstance(v, int) for v in value) and
                 all(val >= 0 and val < 256 for val in value)), \
                "The 'force_pinky_u8' field must be a set or sequence and each value of type 'int' and each unsigned integer in [0, 255]"
        self._force_pinky_u8 = array.array('B', value)


class Metaclass_HandGetSnapshot(type):
    """Metaclass of service 'HandGetSnapshot'."""

    _TYPE_SUPPORT = None

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('dexbot_interfaces_low')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'dexbot_interfaces_low.srv.HandGetSnapshot')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._TYPE_SUPPORT = module.type_support_srv__srv__hand_get_snapshot

            from dexbot_interfaces_low.srv import _hand_get_snapshot
            if _hand_get_snapshot.Metaclass_HandGetSnapshot_Request._TYPE_SUPPORT is None:
                _hand_get_snapshot.Metaclass_HandGetSnapshot_Request.__import_type_support__()
            if _hand_get_snapshot.Metaclass_HandGetSnapshot_Response._TYPE_SUPPORT is None:
                _hand_get_snapshot.Metaclass_HandGetSnapshot_Response.__import_type_support__()


class HandGetSnapshot(metaclass=Metaclass_HandGetSnapshot):
    from dexbot_interfaces_low.srv._hand_get_snapshot import HandGetSnapshot_Request as Request
    from dexbot_interfaces_low.srv._hand_get_snapshot import HandGetSnapshot_Response as Response

    def __init__(self):
        raise NotImplementedError('Service classes can not be instantiated')
