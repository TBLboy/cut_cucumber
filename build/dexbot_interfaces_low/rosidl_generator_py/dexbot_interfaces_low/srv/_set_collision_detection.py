# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_low:srv/SetCollisionDetection.idl
# generated code does not contain a copyright notice


# Import statements for member types

# Member 'sensitivity'
import array  # noqa: E402, I100

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_SetCollisionDetection_Request(type):
    """Metaclass of message 'SetCollisionDetection_Request'."""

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
                'dexbot_interfaces_low.srv.SetCollisionDetection_Request')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__srv__set_collision_detection__request
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__srv__set_collision_detection__request
            cls._CONVERT_TO_PY = module.convert_to_py_msg__srv__set_collision_detection__request
            cls._TYPE_SUPPORT = module.type_support_msg__srv__set_collision_detection__request
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__srv__set_collision_detection__request

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class SetCollisionDetection_Request(metaclass=Metaclass_SetCollisionDetection_Request):
    """Message class 'SetCollisionDetection_Request'."""

    __slots__ = [
        '_enable',
        '_fallback',
        '_sensitivity',
        '_behaviour',
    ]

    _fields_and_field_types = {
        'enable': 'boolean',
        'fallback': 'float',
        'sensitivity': 'sequence<float>',
        'behaviour': 'string',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('float')),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.enable = kwargs.get('enable', bool())
        self.fallback = kwargs.get('fallback', float())
        self.sensitivity = array.array('f', kwargs.get('sensitivity', []))
        self.behaviour = kwargs.get('behaviour', str())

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
        if self.enable != other.enable:
            return False
        if self.fallback != other.fallback:
            return False
        if self.sensitivity != other.sensitivity:
            return False
        if self.behaviour != other.behaviour:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def enable(self):
        """Message field 'enable'."""
        return self._enable

    @enable.setter
    def enable(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'enable' field must be of type 'bool'"
        self._enable = value

    @builtins.property
    def fallback(self):
        """Message field 'fallback'."""
        return self._fallback

    @fallback.setter
    def fallback(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'fallback' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'fallback' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._fallback = value

    @builtins.property
    def sensitivity(self):
        """Message field 'sensitivity'."""
        return self._sensitivity

    @sensitivity.setter
    def sensitivity(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'f', \
                "The 'sensitivity' array.array() must have the type code of 'f'"
            self._sensitivity = value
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
                 all(not (val < -3.402823466e+38 or val > 3.402823466e+38) or math.isinf(val) for val in value)), \
                "The 'sensitivity' field must be a set or sequence and each value of type 'float' and each float in [-340282346600000016151267322115014000640.000000, 340282346600000016151267322115014000640.000000]"
        self._sensitivity = array.array('f', value)

    @builtins.property
    def behaviour(self):
        """Message field 'behaviour'."""
        return self._behaviour

    @behaviour.setter
    def behaviour(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'behaviour' field must be of type 'str'"
        self._behaviour = value


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_SetCollisionDetection_Response(type):
    """Metaclass of message 'SetCollisionDetection_Response'."""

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
                'dexbot_interfaces_low.srv.SetCollisionDetection_Response')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__srv__set_collision_detection__response
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__srv__set_collision_detection__response
            cls._CONVERT_TO_PY = module.convert_to_py_msg__srv__set_collision_detection__response
            cls._TYPE_SUPPORT = module.type_support_msg__srv__set_collision_detection__response
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__srv__set_collision_detection__response

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class SetCollisionDetection_Response(metaclass=Metaclass_SetCollisionDetection_Response):
    """Message class 'SetCollisionDetection_Response'."""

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


class Metaclass_SetCollisionDetection(type):
    """Metaclass of service 'SetCollisionDetection'."""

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
                'dexbot_interfaces_low.srv.SetCollisionDetection')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._TYPE_SUPPORT = module.type_support_srv__srv__set_collision_detection

            from dexbot_interfaces_low.srv import _set_collision_detection
            if _set_collision_detection.Metaclass_SetCollisionDetection_Request._TYPE_SUPPORT is None:
                _set_collision_detection.Metaclass_SetCollisionDetection_Request.__import_type_support__()
            if _set_collision_detection.Metaclass_SetCollisionDetection_Response._TYPE_SUPPORT is None:
                _set_collision_detection.Metaclass_SetCollisionDetection_Response.__import_type_support__()


class SetCollisionDetection(metaclass=Metaclass_SetCollisionDetection):
    from dexbot_interfaces_low.srv._set_collision_detection import SetCollisionDetection_Request as Request
    from dexbot_interfaces_low.srv._set_collision_detection import SetCollisionDetection_Response as Response

    def __init__(self):
        raise NotImplementedError('Service classes can not be instantiated')
