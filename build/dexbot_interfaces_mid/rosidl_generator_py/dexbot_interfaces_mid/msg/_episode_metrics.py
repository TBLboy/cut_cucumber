# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_mid:msg/EpisodeMetrics.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_EpisodeMetrics(type):
    """Metaclass of message 'EpisodeMetrics'."""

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
                'dexbot_interfaces_mid.msg.EpisodeMetrics')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__episode_metrics
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__episode_metrics
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__episode_metrics
            cls._TYPE_SUPPORT = module.type_support_msg__msg__episode_metrics
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__episode_metrics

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


class EpisodeMetrics(metaclass=Metaclass_EpisodeMetrics):
    """Message class 'EpisodeMetrics'."""

    __slots__ = [
        '_header',
        '_pick_success',
        '_place_success',
        '_failure_code',
        '_execution_time_ms',
        '_peak_force',
        '_peak_jerk',
        '_placement_error_m',
        '_placement_error_rad',
        '_experiment_id',
        '_template_id',
        '_fruit_class',
    ]

    _fields_and_field_types = {
        'header': 'std_msgs/Header',
        'pick_success': 'boolean',
        'place_success': 'boolean',
        'failure_code': 'uint16',
        'execution_time_ms': 'float',
        'peak_force': 'float',
        'peak_jerk': 'float',
        'placement_error_m': 'float',
        'placement_error_rad': 'float',
        'experiment_id': 'string',
        'template_id': 'string',
        'fruit_class': 'string',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['std_msgs', 'msg'], 'Header'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint16'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from std_msgs.msg import Header
        self.header = kwargs.get('header', Header())
        self.pick_success = kwargs.get('pick_success', bool())
        self.place_success = kwargs.get('place_success', bool())
        self.failure_code = kwargs.get('failure_code', int())
        self.execution_time_ms = kwargs.get('execution_time_ms', float())
        self.peak_force = kwargs.get('peak_force', float())
        self.peak_jerk = kwargs.get('peak_jerk', float())
        self.placement_error_m = kwargs.get('placement_error_m', float())
        self.placement_error_rad = kwargs.get('placement_error_rad', float())
        self.experiment_id = kwargs.get('experiment_id', str())
        self.template_id = kwargs.get('template_id', str())
        self.fruit_class = kwargs.get('fruit_class', str())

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
        if self.pick_success != other.pick_success:
            return False
        if self.place_success != other.place_success:
            return False
        if self.failure_code != other.failure_code:
            return False
        if self.execution_time_ms != other.execution_time_ms:
            return False
        if self.peak_force != other.peak_force:
            return False
        if self.peak_jerk != other.peak_jerk:
            return False
        if self.placement_error_m != other.placement_error_m:
            return False
        if self.placement_error_rad != other.placement_error_rad:
            return False
        if self.experiment_id != other.experiment_id:
            return False
        if self.template_id != other.template_id:
            return False
        if self.fruit_class != other.fruit_class:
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
    def pick_success(self):
        """Message field 'pick_success'."""
        return self._pick_success

    @pick_success.setter
    def pick_success(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'pick_success' field must be of type 'bool'"
        self._pick_success = value

    @builtins.property
    def place_success(self):
        """Message field 'place_success'."""
        return self._place_success

    @place_success.setter
    def place_success(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'place_success' field must be of type 'bool'"
        self._place_success = value

    @builtins.property
    def failure_code(self):
        """Message field 'failure_code'."""
        return self._failure_code

    @failure_code.setter
    def failure_code(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'failure_code' field must be of type 'int'"
            assert value >= 0 and value < 65536, \
                "The 'failure_code' field must be an unsigned integer in [0, 65535]"
        self._failure_code = value

    @builtins.property
    def execution_time_ms(self):
        """Message field 'execution_time_ms'."""
        return self._execution_time_ms

    @execution_time_ms.setter
    def execution_time_ms(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'execution_time_ms' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'execution_time_ms' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._execution_time_ms = value

    @builtins.property
    def peak_force(self):
        """Message field 'peak_force'."""
        return self._peak_force

    @peak_force.setter
    def peak_force(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'peak_force' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'peak_force' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._peak_force = value

    @builtins.property
    def peak_jerk(self):
        """Message field 'peak_jerk'."""
        return self._peak_jerk

    @peak_jerk.setter
    def peak_jerk(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'peak_jerk' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'peak_jerk' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._peak_jerk = value

    @builtins.property
    def placement_error_m(self):
        """Message field 'placement_error_m'."""
        return self._placement_error_m

    @placement_error_m.setter
    def placement_error_m(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'placement_error_m' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'placement_error_m' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._placement_error_m = value

    @builtins.property
    def placement_error_rad(self):
        """Message field 'placement_error_rad'."""
        return self._placement_error_rad

    @placement_error_rad.setter
    def placement_error_rad(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'placement_error_rad' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'placement_error_rad' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._placement_error_rad = value

    @builtins.property
    def experiment_id(self):
        """Message field 'experiment_id'."""
        return self._experiment_id

    @experiment_id.setter
    def experiment_id(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'experiment_id' field must be of type 'str'"
        self._experiment_id = value

    @builtins.property
    def template_id(self):
        """Message field 'template_id'."""
        return self._template_id

    @template_id.setter
    def template_id(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'template_id' field must be of type 'str'"
        self._template_id = value

    @builtins.property
    def fruit_class(self):
        """Message field 'fruit_class'."""
        return self._fruit_class

    @fruit_class.setter
    def fruit_class(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'fruit_class' field must be of type 'str'"
        self._fruit_class = value
