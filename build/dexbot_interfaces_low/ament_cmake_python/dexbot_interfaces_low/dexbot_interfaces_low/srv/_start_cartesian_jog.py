# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_low:srv/StartCartesianJog.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_StartCartesianJog_Request(type):
    """Metaclass of message 'StartCartesianJog_Request'."""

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
                'dexbot_interfaces_low.srv.StartCartesianJog_Request')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__srv__start_cartesian_jog__request
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__srv__start_cartesian_jog__request
            cls._CONVERT_TO_PY = module.convert_to_py_msg__srv__start_cartesian_jog__request
            cls._TYPE_SUPPORT = module.type_support_msg__srv__start_cartesian_jog__request
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__srv__start_cartesian_jog__request

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class StartCartesianJog_Request(metaclass=Metaclass_StartCartesianJog_Request):
    """Message class 'StartCartesianJog_Request'."""

    __slots__ = [
        '_axis',
        '_direction',
        '_step_mm',
        '_rate_hz',
        '_speed',
        '_use_orientation',
        '_z_floor',
    ]

    _fields_and_field_types = {
        'axis': 'string',
        'direction': 'int32',
        'step_mm': 'float',
        'rate_hz': 'float',
        'speed': 'float',
        'use_orientation': 'boolean',
        'z_floor': 'double',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.axis = kwargs.get('axis', str())
        self.direction = kwargs.get('direction', int())
        self.step_mm = kwargs.get('step_mm', float())
        self.rate_hz = kwargs.get('rate_hz', float())
        self.speed = kwargs.get('speed', float())
        self.use_orientation = kwargs.get('use_orientation', bool())
        self.z_floor = kwargs.get('z_floor', float())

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
        if self.axis != other.axis:
            return False
        if self.direction != other.direction:
            return False
        if self.step_mm != other.step_mm:
            return False
        if self.rate_hz != other.rate_hz:
            return False
        if self.speed != other.speed:
            return False
        if self.use_orientation != other.use_orientation:
            return False
        if self.z_floor != other.z_floor:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def axis(self):
        """Message field 'axis'."""
        return self._axis

    @axis.setter
    def axis(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'axis' field must be of type 'str'"
        self._axis = value

    @builtins.property
    def direction(self):
        """Message field 'direction'."""
        return self._direction

    @direction.setter
    def direction(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'direction' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'direction' field must be an integer in [-2147483648, 2147483647]"
        self._direction = value

    @builtins.property
    def step_mm(self):
        """Message field 'step_mm'."""
        return self._step_mm

    @step_mm.setter
    def step_mm(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'step_mm' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'step_mm' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._step_mm = value

    @builtins.property
    def rate_hz(self):
        """Message field 'rate_hz'."""
        return self._rate_hz

    @rate_hz.setter
    def rate_hz(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'rate_hz' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'rate_hz' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._rate_hz = value

    @builtins.property
    def speed(self):
        """Message field 'speed'."""
        return self._speed

    @speed.setter
    def speed(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'speed' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'speed' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._speed = value

    @builtins.property
    def use_orientation(self):
        """Message field 'use_orientation'."""
        return self._use_orientation

    @use_orientation.setter
    def use_orientation(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'use_orientation' field must be of type 'bool'"
        self._use_orientation = value

    @builtins.property
    def z_floor(self):
        """Message field 'z_floor'."""
        return self._z_floor

    @z_floor.setter
    def z_floor(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'z_floor' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'z_floor' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._z_floor = value


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_StartCartesianJog_Response(type):
    """Metaclass of message 'StartCartesianJog_Response'."""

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
                'dexbot_interfaces_low.srv.StartCartesianJog_Response')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__srv__start_cartesian_jog__response
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__srv__start_cartesian_jog__response
            cls._CONVERT_TO_PY = module.convert_to_py_msg__srv__start_cartesian_jog__response
            cls._TYPE_SUPPORT = module.type_support_msg__srv__start_cartesian_jog__response
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__srv__start_cartesian_jog__response

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class StartCartesianJog_Response(metaclass=Metaclass_StartCartesianJog_Response):
    """Message class 'StartCartesianJog_Response'."""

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


class Metaclass_StartCartesianJog(type):
    """Metaclass of service 'StartCartesianJog'."""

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
                'dexbot_interfaces_low.srv.StartCartesianJog')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._TYPE_SUPPORT = module.type_support_srv__srv__start_cartesian_jog

            from dexbot_interfaces_low.srv import _start_cartesian_jog
            if _start_cartesian_jog.Metaclass_StartCartesianJog_Request._TYPE_SUPPORT is None:
                _start_cartesian_jog.Metaclass_StartCartesianJog_Request.__import_type_support__()
            if _start_cartesian_jog.Metaclass_StartCartesianJog_Response._TYPE_SUPPORT is None:
                _start_cartesian_jog.Metaclass_StartCartesianJog_Response.__import_type_support__()


class StartCartesianJog(metaclass=Metaclass_StartCartesianJog):
    from dexbot_interfaces_low.srv._start_cartesian_jog import StartCartesianJog_Request as Request
    from dexbot_interfaces_low.srv._start_cartesian_jog import StartCartesianJog_Response as Response

    def __init__(self):
        raise NotImplementedError('Service classes can not be instantiated')
