# generated from rosidl_generator_py/resource/_idl.py.em
# with input from dexbot_interfaces_mid:msg/ObjectState.idl
# generated code does not contain a copyright notice


# Import statements for member types

# Member 'geometric_features'
import array  # noqa: E402, I100

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_ObjectState(type):
    """Metaclass of message 'ObjectState'."""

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
                'dexbot_interfaces_mid.msg.ObjectState')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__object_state
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__object_state
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__object_state
            cls._TYPE_SUPPORT = module.type_support_msg__msg__object_state
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__object_state

            from geometry_msgs.msg import Point
            if Point.__class__._TYPE_SUPPORT is None:
                Point.__class__.__import_type_support__()

            from geometry_msgs.msg import Pose
            if Pose.__class__._TYPE_SUPPORT is None:
                Pose.__class__.__import_type_support__()

            from geometry_msgs.msg import Vector3
            if Vector3.__class__._TYPE_SUPPORT is None:
                Vector3.__class__.__import_type_support__()

            from sensor_msgs.msg import Image
            if Image.__class__._TYPE_SUPPORT is None:
                Image.__class__.__import_type_support__()

            from sensor_msgs.msg import PointCloud2
            if PointCloud2.__class__._TYPE_SUPPORT is None:
                PointCloud2.__class__.__import_type_support__()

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


class ObjectState(metaclass=Metaclass_ObjectState):
    """Message class 'ObjectState'."""

    __slots__ = [
        '_header',
        '_id',
        '_class_id',
        '_confidence',
        '_pose',
        '_principal_axis',
        '_mask_image',
        '_point_cloud_fragment',
        '_geometric_features',
        '_contact_points',
        '_algorithm_version',
        '_processing_time_ms',
    ]

    _fields_and_field_types = {
        'header': 'std_msgs/Header',
        'id': 'uint32',
        'class_id': 'string',
        'confidence': 'float',
        'pose': 'geometry_msgs/Pose',
        'principal_axis': 'geometry_msgs/Vector3',
        'mask_image': 'sensor_msgs/Image',
        'point_cloud_fragment': 'sensor_msgs/PointCloud2',
        'geometric_features': 'sequence<float>',
        'contact_points': 'sequence<geometry_msgs/Point>',
        'algorithm_version': 'string',
        'processing_time_ms': 'float',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['std_msgs', 'msg'], 'Header'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint32'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Pose'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Vector3'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['sensor_msgs', 'msg'], 'Image'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['sensor_msgs', 'msg'], 'PointCloud2'),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('float')),  # noqa: E501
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
        self.id = kwargs.get('id', int())
        self.class_id = kwargs.get('class_id', str())
        self.confidence = kwargs.get('confidence', float())
        from geometry_msgs.msg import Pose
        self.pose = kwargs.get('pose', Pose())
        from geometry_msgs.msg import Vector3
        self.principal_axis = kwargs.get('principal_axis', Vector3())
        from sensor_msgs.msg import Image
        self.mask_image = kwargs.get('mask_image', Image())
        from sensor_msgs.msg import PointCloud2
        self.point_cloud_fragment = kwargs.get('point_cloud_fragment', PointCloud2())
        self.geometric_features = array.array('f', kwargs.get('geometric_features', []))
        self.contact_points = kwargs.get('contact_points', [])
        self.algorithm_version = kwargs.get('algorithm_version', str())
        self.processing_time_ms = kwargs.get('processing_time_ms', float())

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
        if self.id != other.id:
            return False
        if self.class_id != other.class_id:
            return False
        if self.confidence != other.confidence:
            return False
        if self.pose != other.pose:
            return False
        if self.principal_axis != other.principal_axis:
            return False
        if self.mask_image != other.mask_image:
            return False
        if self.point_cloud_fragment != other.point_cloud_fragment:
            return False
        if self.geometric_features != other.geometric_features:
            return False
        if self.contact_points != other.contact_points:
            return False
        if self.algorithm_version != other.algorithm_version:
            return False
        if self.processing_time_ms != other.processing_time_ms:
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

    @builtins.property  # noqa: A003
    def id(self):  # noqa: A003
        """Message field 'id'."""
        return self._id

    @id.setter  # noqa: A003
    def id(self, value):  # noqa: A003
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'id' field must be of type 'int'"
            assert value >= 0 and value < 4294967296, \
                "The 'id' field must be an unsigned integer in [0, 4294967295]"
        self._id = value

    @builtins.property
    def class_id(self):
        """Message field 'class_id'."""
        return self._class_id

    @class_id.setter
    def class_id(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'class_id' field must be of type 'str'"
        self._class_id = value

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
    def principal_axis(self):
        """Message field 'principal_axis'."""
        return self._principal_axis

    @principal_axis.setter
    def principal_axis(self, value):
        if __debug__:
            from geometry_msgs.msg import Vector3
            assert \
                isinstance(value, Vector3), \
                "The 'principal_axis' field must be a sub message of type 'Vector3'"
        self._principal_axis = value

    @builtins.property
    def mask_image(self):
        """Message field 'mask_image'."""
        return self._mask_image

    @mask_image.setter
    def mask_image(self, value):
        if __debug__:
            from sensor_msgs.msg import Image
            assert \
                isinstance(value, Image), \
                "The 'mask_image' field must be a sub message of type 'Image'"
        self._mask_image = value

    @builtins.property
    def point_cloud_fragment(self):
        """Message field 'point_cloud_fragment'."""
        return self._point_cloud_fragment

    @point_cloud_fragment.setter
    def point_cloud_fragment(self, value):
        if __debug__:
            from sensor_msgs.msg import PointCloud2
            assert \
                isinstance(value, PointCloud2), \
                "The 'point_cloud_fragment' field must be a sub message of type 'PointCloud2'"
        self._point_cloud_fragment = value

    @builtins.property
    def geometric_features(self):
        """Message field 'geometric_features'."""
        return self._geometric_features

    @geometric_features.setter
    def geometric_features(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'f', \
                "The 'geometric_features' array.array() must have the type code of 'f'"
            self._geometric_features = value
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
                "The 'geometric_features' field must be a set or sequence and each value of type 'float' and each float in [-340282346600000016151267322115014000640.000000, 340282346600000016151267322115014000640.000000]"
        self._geometric_features = array.array('f', value)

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
    def algorithm_version(self):
        """Message field 'algorithm_version'."""
        return self._algorithm_version

    @algorithm_version.setter
    def algorithm_version(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'algorithm_version' field must be of type 'str'"
        self._algorithm_version = value

    @builtins.property
    def processing_time_ms(self):
        """Message field 'processing_time_ms'."""
        return self._processing_time_ms

    @processing_time_ms.setter
    def processing_time_ms(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'processing_time_ms' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'processing_time_ms' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._processing_time_ms = value
