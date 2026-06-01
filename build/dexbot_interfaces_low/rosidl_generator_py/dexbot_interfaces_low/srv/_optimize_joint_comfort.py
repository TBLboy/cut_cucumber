# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_low:srv/OptimizeJointComfort.idl
# generated code does not contain a copyright notice


# Import statements for member types

# Member 'margins_deg'
import array  # noqa: E402, I100

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_OptimizeJointComfort_Request(type):
    """Metaclass of message 'OptimizeJointComfort_Request'."""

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
                'dexbot_interfaces_low.srv.OptimizeJointComfort_Request')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__srv__optimize_joint_comfort__request
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__srv__optimize_joint_comfort__request
            cls._CONVERT_TO_PY = module.convert_to_py_msg__srv__optimize_joint_comfort__request
            cls._TYPE_SUPPORT = module.type_support_msg__srv__optimize_joint_comfort__request
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__srv__optimize_joint_comfort__request

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class OptimizeJointComfort_Request(metaclass=Metaclass_OptimizeJointComfort_Request):
    """Message class 'OptimizeJointComfort_Request'."""

    __slots__ = [
        '_margins_deg',
        '_max_iterations',
        '_learning_rate',
        '_weight_limit',
        '_weight_mid',
        '_weight_smooth',
        '_pose_tolerance_m',
        '_pose_tolerance_rad',
        '_speed',
        '_zone_mm',
        '_move',
    ]

    _fields_and_field_types = {
        'margins_deg': 'sequence<float>',
        'max_iterations': 'int32',
        'learning_rate': 'float',
        'weight_limit': 'float',
        'weight_mid': 'float',
        'weight_smooth': 'float',
        'pose_tolerance_m': 'float',
        'pose_tolerance_rad': 'float',
        'speed': 'float',
        'zone_mm': 'float',
        'move': 'boolean',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('float')),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.margins_deg = array.array('f', kwargs.get('margins_deg', []))
        self.max_iterations = kwargs.get('max_iterations', int())
        self.learning_rate = kwargs.get('learning_rate', float())
        self.weight_limit = kwargs.get('weight_limit', float())
        self.weight_mid = kwargs.get('weight_mid', float())
        self.weight_smooth = kwargs.get('weight_smooth', float())
        self.pose_tolerance_m = kwargs.get('pose_tolerance_m', float())
        self.pose_tolerance_rad = kwargs.get('pose_tolerance_rad', float())
        self.speed = kwargs.get('speed', float())
        self.zone_mm = kwargs.get('zone_mm', float())
        self.move = kwargs.get('move', bool())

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
        if self.margins_deg != other.margins_deg:
            return False
        if self.max_iterations != other.max_iterations:
            return False
        if self.learning_rate != other.learning_rate:
            return False
        if self.weight_limit != other.weight_limit:
            return False
        if self.weight_mid != other.weight_mid:
            return False
        if self.weight_smooth != other.weight_smooth:
            return False
        if self.pose_tolerance_m != other.pose_tolerance_m:
            return False
        if self.pose_tolerance_rad != other.pose_tolerance_rad:
            return False
        if self.speed != other.speed:
            return False
        if self.zone_mm != other.zone_mm:
            return False
        if self.move != other.move:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def margins_deg(self):
        """Message field 'margins_deg'."""
        return self._margins_deg

    @margins_deg.setter
    def margins_deg(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'f', \
                "The 'margins_deg' array.array() must have the type code of 'f'"
            self._margins_deg = value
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
                "The 'margins_deg' field must be a set or sequence and each value of type 'float' and each float in [-340282346600000016151267322115014000640.000000, 340282346600000016151267322115014000640.000000]"
        self._margins_deg = array.array('f', value)

    @builtins.property
    def max_iterations(self):
        """Message field 'max_iterations'."""
        return self._max_iterations

    @max_iterations.setter
    def max_iterations(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'max_iterations' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'max_iterations' field must be an integer in [-2147483648, 2147483647]"
        self._max_iterations = value

    @builtins.property
    def learning_rate(self):
        """Message field 'learning_rate'."""
        return self._learning_rate

    @learning_rate.setter
    def learning_rate(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'learning_rate' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'learning_rate' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._learning_rate = value

    @builtins.property
    def weight_limit(self):
        """Message field 'weight_limit'."""
        return self._weight_limit

    @weight_limit.setter
    def weight_limit(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'weight_limit' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'weight_limit' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._weight_limit = value

    @builtins.property
    def weight_mid(self):
        """Message field 'weight_mid'."""
        return self._weight_mid

    @weight_mid.setter
    def weight_mid(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'weight_mid' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'weight_mid' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._weight_mid = value

    @builtins.property
    def weight_smooth(self):
        """Message field 'weight_smooth'."""
        return self._weight_smooth

    @weight_smooth.setter
    def weight_smooth(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'weight_smooth' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'weight_smooth' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._weight_smooth = value

    @builtins.property
    def pose_tolerance_m(self):
        """Message field 'pose_tolerance_m'."""
        return self._pose_tolerance_m

    @pose_tolerance_m.setter
    def pose_tolerance_m(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'pose_tolerance_m' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'pose_tolerance_m' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._pose_tolerance_m = value

    @builtins.property
    def pose_tolerance_rad(self):
        """Message field 'pose_tolerance_rad'."""
        return self._pose_tolerance_rad

    @pose_tolerance_rad.setter
    def pose_tolerance_rad(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'pose_tolerance_rad' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'pose_tolerance_rad' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._pose_tolerance_rad = value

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
    def zone_mm(self):
        """Message field 'zone_mm'."""
        return self._zone_mm

    @zone_mm.setter
    def zone_mm(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'zone_mm' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'zone_mm' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._zone_mm = value

    @builtins.property
    def move(self):
        """Message field 'move'."""
        return self._move

    @move.setter
    def move(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'move' field must be of type 'bool'"
        self._move = value


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import math

# already imported above
# import rosidl_parser.definition


class Metaclass_OptimizeJointComfort_Response(type):
    """Metaclass of message 'OptimizeJointComfort_Response'."""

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
                'dexbot_interfaces_low.srv.OptimizeJointComfort_Response')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__srv__optimize_joint_comfort__response
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__srv__optimize_joint_comfort__response
            cls._CONVERT_TO_PY = module.convert_to_py_msg__srv__optimize_joint_comfort__response
            cls._TYPE_SUPPORT = module.type_support_msg__srv__optimize_joint_comfort__response
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__srv__optimize_joint_comfort__response

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class OptimizeJointComfort_Response(metaclass=Metaclass_OptimizeJointComfort_Response):
    """Message class 'OptimizeJointComfort_Response'."""

    __slots__ = [
        '_success',
        '_message',
        '_min_distance_before_deg',
        '_min_distance_after_deg',
        '_all_satisfied',
        '_iterations',
    ]

    _fields_and_field_types = {
        'success': 'boolean',
        'message': 'string',
        'min_distance_before_deg': 'float',
        'min_distance_after_deg': 'float',
        'all_satisfied': 'boolean',
        'iterations': 'int32',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.success = kwargs.get('success', bool())
        self.message = kwargs.get('message', str())
        self.min_distance_before_deg = kwargs.get('min_distance_before_deg', float())
        self.min_distance_after_deg = kwargs.get('min_distance_after_deg', float())
        self.all_satisfied = kwargs.get('all_satisfied', bool())
        self.iterations = kwargs.get('iterations', int())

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
        if self.min_distance_before_deg != other.min_distance_before_deg:
            return False
        if self.min_distance_after_deg != other.min_distance_after_deg:
            return False
        if self.all_satisfied != other.all_satisfied:
            return False
        if self.iterations != other.iterations:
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
    def min_distance_before_deg(self):
        """Message field 'min_distance_before_deg'."""
        return self._min_distance_before_deg

    @min_distance_before_deg.setter
    def min_distance_before_deg(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'min_distance_before_deg' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'min_distance_before_deg' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._min_distance_before_deg = value

    @builtins.property
    def min_distance_after_deg(self):
        """Message field 'min_distance_after_deg'."""
        return self._min_distance_after_deg

    @min_distance_after_deg.setter
    def min_distance_after_deg(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'min_distance_after_deg' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'min_distance_after_deg' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._min_distance_after_deg = value

    @builtins.property
    def all_satisfied(self):
        """Message field 'all_satisfied'."""
        return self._all_satisfied

    @all_satisfied.setter
    def all_satisfied(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'all_satisfied' field must be of type 'bool'"
        self._all_satisfied = value

    @builtins.property
    def iterations(self):
        """Message field 'iterations'."""
        return self._iterations

    @iterations.setter
    def iterations(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'iterations' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'iterations' field must be an integer in [-2147483648, 2147483647]"
        self._iterations = value


class Metaclass_OptimizeJointComfort(type):
    """Metaclass of service 'OptimizeJointComfort'."""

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
                'dexbot_interfaces_low.srv.OptimizeJointComfort')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._TYPE_SUPPORT = module.type_support_srv__srv__optimize_joint_comfort

            from dexbot_interfaces_low.srv import _optimize_joint_comfort
            if _optimize_joint_comfort.Metaclass_OptimizeJointComfort_Request._TYPE_SUPPORT is None:
                _optimize_joint_comfort.Metaclass_OptimizeJointComfort_Request.__import_type_support__()
            if _optimize_joint_comfort.Metaclass_OptimizeJointComfort_Response._TYPE_SUPPORT is None:
                _optimize_joint_comfort.Metaclass_OptimizeJointComfort_Response.__import_type_support__()


class OptimizeJointComfort(metaclass=Metaclass_OptimizeJointComfort):
    from dexbot_interfaces_low.srv._optimize_joint_comfort import OptimizeJointComfort_Request as Request
    from dexbot_interfaces_low.srv._optimize_joint_comfort import OptimizeJointComfort_Response as Response

    def __init__(self):
        raise NotImplementedError('Service classes can not be instantiated')
