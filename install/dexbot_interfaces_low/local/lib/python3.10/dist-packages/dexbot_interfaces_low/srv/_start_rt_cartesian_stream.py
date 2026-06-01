# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_low:srv/StartRtCartesianStream.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

# Member 'stiffness'
# Member 'desired_force'
import numpy  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_StartRtCartesianStream_Request(type):
    """Metaclass of message 'StartRtCartesianStream_Request'."""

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
                'dexbot_interfaces_low.srv.StartRtCartesianStream_Request')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__srv__start_rt_cartesian_stream__request
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__srv__start_rt_cartesian_stream__request
            cls._CONVERT_TO_PY = module.convert_to_py_msg__srv__start_rt_cartesian_stream__request
            cls._TYPE_SUPPORT = module.type_support_msg__srv__start_rt_cartesian_stream__request
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__srv__start_rt_cartesian_stream__request

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class StartRtCartesianStream_Request(metaclass=Metaclass_StartRtCartesianStream_Request):
    """Message class 'StartRtCartesianStream_Request'."""

    __slots__ = [
        '_use_impedance',
        '_position_only',
        '_timeout_ms',
        '_stiffness',
        '_desired_force',
    ]

    _fields_and_field_types = {
        'use_impedance': 'boolean',
        'position_only': 'boolean',
        'timeout_ms': 'uint32',
        'stiffness': 'double[6]',
        'desired_force': 'double[6]',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint32'),  # noqa: E501
        rosidl_parser.definition.Array(rosidl_parser.definition.BasicType('double'), 6),  # noqa: E501
        rosidl_parser.definition.Array(rosidl_parser.definition.BasicType('double'), 6),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.use_impedance = kwargs.get('use_impedance', bool())
        self.position_only = kwargs.get('position_only', bool())
        self.timeout_ms = kwargs.get('timeout_ms', int())
        if 'stiffness' not in kwargs:
            self.stiffness = numpy.zeros(6, dtype=numpy.float64)
        else:
            self.stiffness = kwargs.get('stiffness')
        if 'desired_force' not in kwargs:
            self.desired_force = numpy.zeros(6, dtype=numpy.float64)
        else:
            self.desired_force = kwargs.get('desired_force')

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
        if self.use_impedance != other.use_impedance:
            return False
        if self.position_only != other.position_only:
            return False
        if self.timeout_ms != other.timeout_ms:
            return False
        if any(self.stiffness != other.stiffness):
            return False
        if any(self.desired_force != other.desired_force):
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def use_impedance(self):
        """Message field 'use_impedance'."""
        return self._use_impedance

    @use_impedance.setter
    def use_impedance(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'use_impedance' field must be of type 'bool'"
        self._use_impedance = value

    @builtins.property
    def position_only(self):
        """Message field 'position_only'."""
        return self._position_only

    @position_only.setter
    def position_only(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'position_only' field must be of type 'bool'"
        self._position_only = value

    @builtins.property
    def timeout_ms(self):
        """Message field 'timeout_ms'."""
        return self._timeout_ms

    @timeout_ms.setter
    def timeout_ms(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'timeout_ms' field must be of type 'int'"
            assert value >= 0 and value < 4294967296, \
                "The 'timeout_ms' field must be an unsigned integer in [0, 4294967295]"
        self._timeout_ms = value

    @builtins.property
    def stiffness(self):
        """Message field 'stiffness'."""
        return self._stiffness

    @stiffness.setter
    def stiffness(self, value):
        if isinstance(value, numpy.ndarray):
            assert value.dtype == numpy.float64, \
                "The 'stiffness' numpy.ndarray() must have the dtype of 'numpy.float64'"
            assert value.size == 6, \
                "The 'stiffness' numpy.ndarray() must have a size of 6"
            self._stiffness = value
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
                 len(value) == 6 and
                 all(isinstance(v, float) for v in value) and
                 all(not (val < -1.7976931348623157e+308 or val > 1.7976931348623157e+308) or math.isinf(val) for val in value)), \
                "The 'stiffness' field must be a set or sequence with length 6 and each value of type 'float' and each double in [-179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000, 179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000]"
        self._stiffness = numpy.array(value, dtype=numpy.float64)

    @builtins.property
    def desired_force(self):
        """Message field 'desired_force'."""
        return self._desired_force

    @desired_force.setter
    def desired_force(self, value):
        if isinstance(value, numpy.ndarray):
            assert value.dtype == numpy.float64, \
                "The 'desired_force' numpy.ndarray() must have the dtype of 'numpy.float64'"
            assert value.size == 6, \
                "The 'desired_force' numpy.ndarray() must have a size of 6"
            self._desired_force = value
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
                 len(value) == 6 and
                 all(isinstance(v, float) for v in value) and
                 all(not (val < -1.7976931348623157e+308 or val > 1.7976931348623157e+308) or math.isinf(val) for val in value)), \
                "The 'desired_force' field must be a set or sequence with length 6 and each value of type 'float' and each double in [-179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000, 179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000]"
        self._desired_force = numpy.array(value, dtype=numpy.float64)


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_StartRtCartesianStream_Response(type):
    """Metaclass of message 'StartRtCartesianStream_Response'."""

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
                'dexbot_interfaces_low.srv.StartRtCartesianStream_Response')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__srv__start_rt_cartesian_stream__response
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__srv__start_rt_cartesian_stream__response
            cls._CONVERT_TO_PY = module.convert_to_py_msg__srv__start_rt_cartesian_stream__response
            cls._TYPE_SUPPORT = module.type_support_msg__srv__start_rt_cartesian_stream__response
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__srv__start_rt_cartesian_stream__response

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class StartRtCartesianStream_Response(metaclass=Metaclass_StartRtCartesianStream_Response):
    """Message class 'StartRtCartesianStream_Response'."""

    __slots__ = [
        '_success',
        '_message',
    ]

    _fields_and_field_types = {
        'success': 'boolean',
        'message': 'string',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.success = kwargs.get('success', bool())
        self.message = kwargs.get('message', str())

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


class Metaclass_StartRtCartesianStream(type):
    """Metaclass of service 'StartRtCartesianStream'."""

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
                'dexbot_interfaces_low.srv.StartRtCartesianStream')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._TYPE_SUPPORT = module.type_support_srv__srv__start_rt_cartesian_stream

            from dexbot_interfaces_low.srv import _start_rt_cartesian_stream
            if _start_rt_cartesian_stream.Metaclass_StartRtCartesianStream_Request._TYPE_SUPPORT is None:
                _start_rt_cartesian_stream.Metaclass_StartRtCartesianStream_Request.__import_type_support__()
            if _start_rt_cartesian_stream.Metaclass_StartRtCartesianStream_Response._TYPE_SUPPORT is None:
                _start_rt_cartesian_stream.Metaclass_StartRtCartesianStream_Response.__import_type_support__()


class StartRtCartesianStream(metaclass=Metaclass_StartRtCartesianStream):
    from dexbot_interfaces_low.srv._start_rt_cartesian_stream import StartRtCartesianStream_Request as Request
    from dexbot_interfaces_low.srv._start_rt_cartesian_stream import StartRtCartesianStream_Response as Response

    def __init__(self):
        raise NotImplementedError('Service classes can not be instantiated')
