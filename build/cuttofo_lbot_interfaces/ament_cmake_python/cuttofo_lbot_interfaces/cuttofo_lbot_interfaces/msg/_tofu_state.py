# generated from rosidl_generator_py/resource/_idl.py.em
# with input from cuttofo_lbot_interfaces:msg/TofuState.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

# Member 'extents'
import numpy  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_TofuState(type):
    """Metaclass of message 'TofuState'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
        'HEALTH_TRACKING': 0,
        'HEALTH_STALE': 1,
        'HEALTH_LOST': 2,
    }

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('cuttofo_lbot_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_lbot_interfaces.msg.TofuState')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__tofu_state
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__tofu_state
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__tofu_state
            cls._TYPE_SUPPORT = module.type_support_msg__msg__tofu_state
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__tofu_state

            from geometry_msgs.msg import Point
            if Point.__class__._TYPE_SUPPORT is None:
                Point.__class__.__import_type_support__()

            from geometry_msgs.msg import Pose
            if Pose.__class__._TYPE_SUPPORT is None:
                Pose.__class__.__import_type_support__()

            from geometry_msgs.msg import Vector3
            if Vector3.__class__._TYPE_SUPPORT is None:
                Vector3.__class__.__import_type_support__()

            from std_msgs.msg import Header
            if Header.__class__._TYPE_SUPPORT is None:
                Header.__class__.__import_type_support__()

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
            'HEALTH_TRACKING': cls.__constants['HEALTH_TRACKING'],
            'HEALTH_STALE': cls.__constants['HEALTH_STALE'],
            'HEALTH_LOST': cls.__constants['HEALTH_LOST'],
        }

    @property
    def HEALTH_TRACKING(self):
        """Message constant 'HEALTH_TRACKING'."""
        return Metaclass_TofuState.__constants['HEALTH_TRACKING']

    @property
    def HEALTH_STALE(self):
        """Message constant 'HEALTH_STALE'."""
        return Metaclass_TofuState.__constants['HEALTH_STALE']

    @property
    def HEALTH_LOST(self):
        """Message constant 'HEALTH_LOST'."""
        return Metaclass_TofuState.__constants['HEALTH_LOST']


class TofuState(metaclass=Metaclass_TofuState):
    """
    Message class 'TofuState'.

    Constants:
      HEALTH_TRACKING
      HEALTH_STALE
      HEALTH_LOST
    """

    __slots__ = [
        '_header',
        '_pose',
        '_extents',
        '_confidence',
        '_top_corners',
        '_edge_dir',
        '_tcp_target',
        '_top_y',
        '_health_state',
        '_last_update_age',
        '_stable_frames',
        '_source_status',
        '_lost_reason',
        '_is_valid',
        '_object_id',
    ]

    _fields_and_field_types = {
        'header': 'std_msgs/Header',
        'pose': 'geometry_msgs/Pose',
        'extents': 'float[3]',
        'confidence': 'float',
        'top_corners': 'sequence<geometry_msgs/Point>',
        'edge_dir': 'geometry_msgs/Vector3',
        'tcp_target': 'geometry_msgs/Point',
        'top_y': 'float',
        'health_state': 'uint8',
        'last_update_age': 'float',
        'stable_frames': 'uint32',
        'source_status': 'string',
        'lost_reason': 'string',
        'is_valid': 'boolean',
        'object_id': 'uint32',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['std_msgs', 'msg'], 'Header'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Pose'),  # noqa: E501
        rosidl_parser.definition.Array(rosidl_parser.definition.BasicType('float'), 3),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Point')),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Vector3'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Point'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint8'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint32'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint32'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from std_msgs.msg import Header
        self.header = kwargs.get('header', Header())
        from geometry_msgs.msg import Pose
        self.pose = kwargs.get('pose', Pose())
        if 'extents' not in kwargs:
            self.extents = numpy.zeros(3, dtype=numpy.float32)
        else:
            self.extents = kwargs.get('extents')
        self.confidence = kwargs.get('confidence', float())
        self.top_corners = kwargs.get('top_corners', [])
        from geometry_msgs.msg import Vector3
        self.edge_dir = kwargs.get('edge_dir', Vector3())
        from geometry_msgs.msg import Point
        self.tcp_target = kwargs.get('tcp_target', Point())
        self.top_y = kwargs.get('top_y', float())
        self.health_state = kwargs.get('health_state', int())
        self.last_update_age = kwargs.get('last_update_age', float())
        self.stable_frames = kwargs.get('stable_frames', int())
        self.source_status = kwargs.get('source_status', str())
        self.lost_reason = kwargs.get('lost_reason', str())
        self.is_valid = kwargs.get('is_valid', bool())
        self.object_id = kwargs.get('object_id', int())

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
        if self.pose != other.pose:
            return False
        if any(self.extents != other.extents):
            return False
        if self.confidence != other.confidence:
            return False
        if self.top_corners != other.top_corners:
            return False
        if self.edge_dir != other.edge_dir:
            return False
        if self.tcp_target != other.tcp_target:
            return False
        if self.top_y != other.top_y:
            return False
        if self.health_state != other.health_state:
            return False
        if self.last_update_age != other.last_update_age:
            return False
        if self.stable_frames != other.stable_frames:
            return False
        if self.source_status != other.source_status:
            return False
        if self.lost_reason != other.lost_reason:
            return False
        if self.is_valid != other.is_valid:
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
    def pose(self):
        """Message field 'pose'."""
        return self._pose

    @pose.setter
    def pose(self, value):
        if __debug__:
            from geometry_msgs.msg import Pose
            assert \
                isinstance(value, Pose), \
                "The 'pose' field must be a sub message of type 'Pose'"
        self._pose = value

    @builtins.property
    def extents(self):
        """Message field 'extents'."""
        return self._extents

    @extents.setter
    def extents(self, value):
        if isinstance(value, numpy.ndarray):
            assert value.dtype == numpy.float32, \
                "The 'extents' numpy.ndarray() must have the dtype of 'numpy.float32'"
            assert value.size == 3, \
                "The 'extents' numpy.ndarray() must have a size of 3"
            self._extents = value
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
                 len(value) == 3 and
                 all(isinstance(v, float) for v in value) and
                 all(not (val < -3.402823466e+38 or val > 3.402823466e+38) or math.isinf(val) for val in value)), \
                "The 'extents' field must be a set or sequence with length 3 and each value of type 'float' and each float in [-340282346600000016151267322115014000640.000000, 340282346600000016151267322115014000640.000000]"
        self._extents = numpy.array(value, dtype=numpy.float32)

    @builtins.property
    def confidence(self):
        """Message field 'confidence'."""
        return self._confidence

    @confidence.setter
    def confidence(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'confidence' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'confidence' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._confidence = value

    @builtins.property
    def top_corners(self):
        """Message field 'top_corners'."""
        return self._top_corners

    @top_corners.setter
    def top_corners(self, value):
        if __debug__:
            from geometry_msgs.msg import Point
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
                 all(isinstance(v, Point) for v in value) and
                 True), \
                "The 'top_corners' field must be a set or sequence and each value of type 'Point'"
        self._top_corners = value

    @builtins.property
    def edge_dir(self):
        """Message field 'edge_dir'."""
        return self._edge_dir

    @edge_dir.setter
    def edge_dir(self, value):
        if __debug__:
            from geometry_msgs.msg import Vector3
            assert \
                isinstance(value, Vector3), \
                "The 'edge_dir' field must be a sub message of type 'Vector3'"
        self._edge_dir = value

    @builtins.property
    def tcp_target(self):
        """Message field 'tcp_target'."""
        return self._tcp_target

    @tcp_target.setter
    def tcp_target(self, value):
        if __debug__:
            from geometry_msgs.msg import Point
            assert \
                isinstance(value, Point), \
                "The 'tcp_target' field must be a sub message of type 'Point'"
        self._tcp_target = value

    @builtins.property
    def top_y(self):
        """Message field 'top_y'."""
        return self._top_y

    @top_y.setter
    def top_y(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'top_y' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'top_y' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._top_y = value

    @builtins.property
    def health_state(self):
        """Message field 'health_state'."""
        return self._health_state

    @health_state.setter
    def health_state(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'health_state' field must be of type 'int'"
            assert value >= 0 and value < 256, \
                "The 'health_state' field must be an unsigned integer in [0, 255]"
        self._health_state = value

    @builtins.property
    def last_update_age(self):
        """Message field 'last_update_age'."""
        return self._last_update_age

    @last_update_age.setter
    def last_update_age(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'last_update_age' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'last_update_age' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._last_update_age = value

    @builtins.property
    def stable_frames(self):
        """Message field 'stable_frames'."""
        return self._stable_frames

    @stable_frames.setter
    def stable_frames(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'stable_frames' field must be of type 'int'"
            assert value >= 0 and value < 4294967296, \
                "The 'stable_frames' field must be an unsigned integer in [0, 4294967295]"
        self._stable_frames = value

    @builtins.property
    def source_status(self):
        """Message field 'source_status'."""
        return self._source_status

    @source_status.setter
    def source_status(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'source_status' field must be of type 'str'"
        self._source_status = value

    @builtins.property
    def lost_reason(self):
        """Message field 'lost_reason'."""
        return self._lost_reason

    @lost_reason.setter
    def lost_reason(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'lost_reason' field must be of type 'str'"
        self._lost_reason = value

    @builtins.property
    def is_valid(self):
        """Message field 'is_valid'."""
        return self._is_valid

    @is_valid.setter
    def is_valid(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'is_valid' field must be of type 'bool'"
        self._is_valid = value

    @builtins.property
    def object_id(self):
        """Message field 'object_id'."""
        return self._object_id

    @object_id.setter
    def object_id(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'object_id' field must be of type 'int'"
            assert value >= 0 and value < 4294967296, \
                "The 'object_id' field must be an unsigned integer in [0, 4294967295]"
        self._object_id = value
