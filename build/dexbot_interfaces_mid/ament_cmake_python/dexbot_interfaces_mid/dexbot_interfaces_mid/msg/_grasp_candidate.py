# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_mid:msg/GraspCandidate.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_GraspCandidate(type):
    """Metaclass of message 'GraspCandidate'."""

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
                'dexbot_interfaces_mid.msg.GraspCandidate')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__grasp_candidate
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__grasp_candidate
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__grasp_candidate
            cls._TYPE_SUPPORT = module.type_support_msg__msg__grasp_candidate
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__grasp_candidate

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
        }


class GraspCandidate(metaclass=Metaclass_GraspCandidate):
    """Message class 'GraspCandidate'."""

    __slots__ = [
        '_header',
        '_grasp_pose',
        '_approach_vector',
        '_retreat_vector',
        '_force_threshold',
        '_gripper_width',
        '_stiffness',
        '_damping',
        '_contact_points',
        '_template_id',
        '_quality_score',
    ]

    _fields_and_field_types = {
        'header': 'std_msgs/Header',
        'grasp_pose': 'geometry_msgs/Pose',
        'approach_vector': 'geometry_msgs/Vector3',
        'retreat_vector': 'geometry_msgs/Vector3',
        'force_threshold': 'float',
        'gripper_width': 'float',
        'stiffness': 'float',
        'damping': 'float',
        'contact_points': 'sequence<geometry_msgs/Point>',
        'template_id': 'string',
        'quality_score': 'float',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['std_msgs', 'msg'], 'Header'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Pose'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Vector3'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Vector3'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Point')),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from std_msgs.msg import Header
        self.header = kwargs.get('header', Header())
        from geometry_msgs.msg import Pose
        self.grasp_pose = kwargs.get('grasp_pose', Pose())
        from geometry_msgs.msg import Vector3
        self.approach_vector = kwargs.get('approach_vector', Vector3())
        from geometry_msgs.msg import Vector3
        self.retreat_vector = kwargs.get('retreat_vector', Vector3())
        self.force_threshold = kwargs.get('force_threshold', float())
        self.gripper_width = kwargs.get('gripper_width', float())
        self.stiffness = kwargs.get('stiffness', float())
        self.damping = kwargs.get('damping', float())
        self.contact_points = kwargs.get('contact_points', [])
        self.template_id = kwargs.get('template_id', str())
        self.quality_score = kwargs.get('quality_score', float())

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
        if self.grasp_pose != other.grasp_pose:
            return False
        if self.approach_vector != other.approach_vector:
            return False
        if self.retreat_vector != other.retreat_vector:
            return False
        if self.force_threshold != other.force_threshold:
            return False
        if self.gripper_width != other.gripper_width:
            return False
        if self.stiffness != other.stiffness:
            return False
        if self.damping != other.damping:
            return False
        if self.contact_points != other.contact_points:
            return False
        if self.template_id != other.template_id:
            return False
        if self.quality_score != other.quality_score:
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
    def grasp_pose(self):
        """Message field 'grasp_pose'."""
        return self._grasp_pose

    @grasp_pose.setter
    def grasp_pose(self, value):
        if __debug__:
            from geometry_msgs.msg import Pose
            assert \
                isinstance(value, Pose), \
                "The 'grasp_pose' field must be a sub message of type 'Pose'"
        self._grasp_pose = value

    @builtins.property
    def approach_vector(self):
        """Message field 'approach_vector'."""
        return self._approach_vector

    @approach_vector.setter
    def approach_vector(self, value):
        if __debug__:
            from geometry_msgs.msg import Vector3
            assert \
                isinstance(value, Vector3), \
                "The 'approach_vector' field must be a sub message of type 'Vector3'"
        self._approach_vector = value

    @builtins.property
    def retreat_vector(self):
        """Message field 'retreat_vector'."""
        return self._retreat_vector

    @retreat_vector.setter
    def retreat_vector(self, value):
        if __debug__:
            from geometry_msgs.msg import Vector3
            assert \
                isinstance(value, Vector3), \
                "The 'retreat_vector' field must be a sub message of type 'Vector3'"
        self._retreat_vector = value

    @builtins.property
    def force_threshold(self):
        """Message field 'force_threshold'."""
        return self._force_threshold

    @force_threshold.setter
    def force_threshold(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'force_threshold' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'force_threshold' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._force_threshold = value

    @builtins.property
    def gripper_width(self):
        """Message field 'gripper_width'."""
        return self._gripper_width

    @gripper_width.setter
    def gripper_width(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'gripper_width' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'gripper_width' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._gripper_width = value

    @builtins.property
    def stiffness(self):
        """Message field 'stiffness'."""
        return self._stiffness

    @stiffness.setter
    def stiffness(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'stiffness' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'stiffness' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._stiffness = value

    @builtins.property
    def damping(self):
        """Message field 'damping'."""
        return self._damping

    @damping.setter
    def damping(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'damping' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'damping' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._damping = value

    @builtins.property
    def contact_points(self):
        """Message field 'contact_points'."""
        return self._contact_points

    @contact_points.setter
    def contact_points(self, value):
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
                "The 'contact_points' field must be a set or sequence and each value of type 'Point'"
        self._contact_points = value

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
    def quality_score(self):
        """Message field 'quality_score'."""
        return self._quality_score

    @quality_score.setter
    def quality_score(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'quality_score' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'quality_score' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._quality_score = value
