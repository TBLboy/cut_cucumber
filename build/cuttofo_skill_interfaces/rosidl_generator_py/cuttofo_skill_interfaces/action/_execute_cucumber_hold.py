# generated from rosidl_generator_py/resource/_idl.py.em
# with input from cuttofo_skill_interfaces:action/ExecuteCucumberHold.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_ExecuteCucumberHold_Goal(type):
    """Metaclass of message 'ExecuteCucumberHold_Goal'."""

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
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteCucumberHold_Goal')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__execute_cucumber_hold__goal
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__execute_cucumber_hold__goal
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__execute_cucumber_hold__goal
            cls._TYPE_SUPPORT = module.type_support_msg__action__execute_cucumber_hold__goal
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__execute_cucumber_hold__goal

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class ExecuteCucumberHold_Goal(metaclass=Metaclass_ExecuteCucumberHold_Goal):
    """Message class 'ExecuteCucumberHold_Goal'."""

    __slots__ = [
        '_profile',
        '_use_vision',
        '_timeout_s',
    ]

    _fields_and_field_types = {
        'profile': 'string',
        'use_vision': 'boolean',
        'timeout_s': 'double',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.profile = kwargs.get('profile', str())
        self.use_vision = kwargs.get('use_vision', bool())
        self.timeout_s = kwargs.get('timeout_s', float())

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
        if self.profile != other.profile:
            return False
        if self.use_vision != other.use_vision:
            return False
        if self.timeout_s != other.timeout_s:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def profile(self):
        """Message field 'profile'."""
        return self._profile

    @profile.setter
    def profile(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'profile' field must be of type 'str'"
        self._profile = value

    @builtins.property
    def use_vision(self):
        """Message field 'use_vision'."""
        return self._use_vision

    @use_vision.setter
    def use_vision(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'use_vision' field must be of type 'bool'"
        self._use_vision = value

    @builtins.property
    def timeout_s(self):
        """Message field 'timeout_s'."""
        return self._timeout_s

    @timeout_s.setter
    def timeout_s(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'timeout_s' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'timeout_s' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._timeout_s = value


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_ExecuteCucumberHold_Result(type):
    """Metaclass of message 'ExecuteCucumberHold_Result'."""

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
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteCucumberHold_Result')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__execute_cucumber_hold__result
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__execute_cucumber_hold__result
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__execute_cucumber_hold__result
            cls._TYPE_SUPPORT = module.type_support_msg__action__execute_cucumber_hold__result
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__execute_cucumber_hold__result

            from geometry_msgs.msg import Point
            if Point.__class__._TYPE_SUPPORT is None:
                Point.__class__.__import_type_support__()

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class ExecuteCucumberHold_Result(metaclass=Metaclass_ExecuteCucumberHold_Result):
    """Message class 'ExecuteCucumberHold_Result'."""

    __slots__ = [
        '_success',
        '_message',
        '_error_code',
        '_error_tag',
        '_stage_path',
        '_hold_point_right',
        '_hold_point_left',
    ]

    _fields_and_field_types = {
        'success': 'boolean',
        'message': 'string',
        'error_code': 'int32',
        'error_tag': 'string',
        'stage_path': 'string',
        'hold_point_right': 'geometry_msgs/Point',
        'hold_point_left': 'geometry_msgs/Point',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('int32'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Point'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Point'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.success = kwargs.get('success', bool())
        self.message = kwargs.get('message', str())
        self.error_code = kwargs.get('error_code', int())
        self.error_tag = kwargs.get('error_tag', str())
        self.stage_path = kwargs.get('stage_path', str())
        from geometry_msgs.msg import Point
        self.hold_point_right = kwargs.get('hold_point_right', Point())
        from geometry_msgs.msg import Point
        self.hold_point_left = kwargs.get('hold_point_left', Point())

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
        if self.error_code != other.error_code:
            return False
        if self.error_tag != other.error_tag:
            return False
        if self.stage_path != other.stage_path:
            return False
        if self.hold_point_right != other.hold_point_right:
            return False
        if self.hold_point_left != other.hold_point_left:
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
    def error_code(self):
        """Message field 'error_code'."""
        return self._error_code

    @error_code.setter
    def error_code(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'error_code' field must be of type 'int'"
            assert value >= -2147483648 and value < 2147483648, \
                "The 'error_code' field must be an integer in [-2147483648, 2147483647]"
        self._error_code = value

    @builtins.property
    def error_tag(self):
        """Message field 'error_tag'."""
        return self._error_tag

    @error_tag.setter
    def error_tag(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'error_tag' field must be of type 'str'"
        self._error_tag = value

    @builtins.property
    def stage_path(self):
        """Message field 'stage_path'."""
        return self._stage_path

    @stage_path.setter
    def stage_path(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'stage_path' field must be of type 'str'"
        self._stage_path = value

    @builtins.property
    def hold_point_right(self):
        """Message field 'hold_point_right'."""
        return self._hold_point_right

    @hold_point_right.setter
    def hold_point_right(self, value):
        if __debug__:
            from geometry_msgs.msg import Point
            assert \
                isinstance(value, Point), \
                "The 'hold_point_right' field must be a sub message of type 'Point'"
        self._hold_point_right = value

    @builtins.property
    def hold_point_left(self):
        """Message field 'hold_point_left'."""
        return self._hold_point_left

    @hold_point_left.setter
    def hold_point_left(self, value):
        if __debug__:
            from geometry_msgs.msg import Point
            assert \
                isinstance(value, Point), \
                "The 'hold_point_left' field must be a sub message of type 'Point'"
        self._hold_point_left = value


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import math

# already imported above
# import rosidl_parser.definition


class Metaclass_ExecuteCucumberHold_Feedback(type):
    """Metaclass of message 'ExecuteCucumberHold_Feedback'."""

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
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteCucumberHold_Feedback')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__execute_cucumber_hold__feedback
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__execute_cucumber_hold__feedback
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__execute_cucumber_hold__feedback
            cls._TYPE_SUPPORT = module.type_support_msg__action__execute_cucumber_hold__feedback
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__execute_cucumber_hold__feedback

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class ExecuteCucumberHold_Feedback(metaclass=Metaclass_ExecuteCucumberHold_Feedback):
    """Message class 'ExecuteCucumberHold_Feedback'."""

    __slots__ = [
        '_current_stage',
        '_progress',
    ]

    _fields_and_field_types = {
        'current_stage': 'string',
        'progress': 'float',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.current_stage = kwargs.get('current_stage', str())
        self.progress = kwargs.get('progress', float())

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
        if self.current_stage != other.current_stage:
            return False
        if self.progress != other.progress:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def current_stage(self):
        """Message field 'current_stage'."""
        return self._current_stage

    @current_stage.setter
    def current_stage(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'current_stage' field must be of type 'str'"
        self._current_stage = value

    @builtins.property
    def progress(self):
        """Message field 'progress'."""
        return self._progress

    @progress.setter
    def progress(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'progress' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'progress' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._progress = value


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_ExecuteCucumberHold_SendGoal_Request(type):
    """Metaclass of message 'ExecuteCucumberHold_SendGoal_Request'."""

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
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteCucumberHold_SendGoal_Request')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__execute_cucumber_hold__send_goal__request
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__execute_cucumber_hold__send_goal__request
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__execute_cucumber_hold__send_goal__request
            cls._TYPE_SUPPORT = module.type_support_msg__action__execute_cucumber_hold__send_goal__request
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__execute_cucumber_hold__send_goal__request

            from cuttofo_skill_interfaces.action import ExecuteCucumberHold
            if ExecuteCucumberHold.Goal.__class__._TYPE_SUPPORT is None:
                ExecuteCucumberHold.Goal.__class__.__import_type_support__()

            from unique_identifier_msgs.msg import UUID
            if UUID.__class__._TYPE_SUPPORT is None:
                UUID.__class__.__import_type_support__()

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class ExecuteCucumberHold_SendGoal_Request(metaclass=Metaclass_ExecuteCucumberHold_SendGoal_Request):
    """Message class 'ExecuteCucumberHold_SendGoal_Request'."""

    __slots__ = [
        '_goal_id',
        '_goal',
    ]

    _fields_and_field_types = {
        'goal_id': 'unique_identifier_msgs/UUID',
        'goal': 'cuttofo_skill_interfaces/ExecuteCucumberHold_Goal',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['unique_identifier_msgs', 'msg'], 'UUID'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['cuttofo_skill_interfaces', 'action'], 'ExecuteCucumberHold_Goal'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from unique_identifier_msgs.msg import UUID
        self.goal_id = kwargs.get('goal_id', UUID())
        from cuttofo_skill_interfaces.action._execute_cucumber_hold import ExecuteCucumberHold_Goal
        self.goal = kwargs.get('goal', ExecuteCucumberHold_Goal())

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
        if self.goal_id != other.goal_id:
            return False
        if self.goal != other.goal:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def goal_id(self):
        """Message field 'goal_id'."""
        return self._goal_id

    @goal_id.setter
    def goal_id(self, value):
        if __debug__:
            from unique_identifier_msgs.msg import UUID
            assert \
                isinstance(value, UUID), \
                "The 'goal_id' field must be a sub message of type 'UUID'"
        self._goal_id = value

    @builtins.property
    def goal(self):
        """Message field 'goal'."""
        return self._goal

    @goal.setter
    def goal(self, value):
        if __debug__:
            from cuttofo_skill_interfaces.action._execute_cucumber_hold import ExecuteCucumberHold_Goal
            assert \
                isinstance(value, ExecuteCucumberHold_Goal), \
                "The 'goal' field must be a sub message of type 'ExecuteCucumberHold_Goal'"
        self._goal = value


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_ExecuteCucumberHold_SendGoal_Response(type):
    """Metaclass of message 'ExecuteCucumberHold_SendGoal_Response'."""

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
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteCucumberHold_SendGoal_Response')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__execute_cucumber_hold__send_goal__response
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__execute_cucumber_hold__send_goal__response
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__execute_cucumber_hold__send_goal__response
            cls._TYPE_SUPPORT = module.type_support_msg__action__execute_cucumber_hold__send_goal__response
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__execute_cucumber_hold__send_goal__response

            from builtin_interfaces.msg import Time
            if Time.__class__._TYPE_SUPPORT is None:
                Time.__class__.__import_type_support__()

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class ExecuteCucumberHold_SendGoal_Response(metaclass=Metaclass_ExecuteCucumberHold_SendGoal_Response):
    """Message class 'ExecuteCucumberHold_SendGoal_Response'."""

    __slots__ = [
        '_accepted',
        '_stamp',
    ]

    _fields_and_field_types = {
        'accepted': 'boolean',
        'stamp': 'builtin_interfaces/Time',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['builtin_interfaces', 'msg'], 'Time'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.accepted = kwargs.get('accepted', bool())
        from builtin_interfaces.msg import Time
        self.stamp = kwargs.get('stamp', Time())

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
        if self.accepted != other.accepted:
            return False
        if self.stamp != other.stamp:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def accepted(self):
        """Message field 'accepted'."""
        return self._accepted

    @accepted.setter
    def accepted(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'accepted' field must be of type 'bool'"
        self._accepted = value

    @builtins.property
    def stamp(self):
        """Message field 'stamp'."""
        return self._stamp

    @stamp.setter
    def stamp(self, value):
        if __debug__:
            from builtin_interfaces.msg import Time
            assert \
                isinstance(value, Time), \
                "The 'stamp' field must be a sub message of type 'Time'"
        self._stamp = value


class Metaclass_ExecuteCucumberHold_SendGoal(type):
    """Metaclass of service 'ExecuteCucumberHold_SendGoal'."""

    _TYPE_SUPPORT = None

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteCucumberHold_SendGoal')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._TYPE_SUPPORT = module.type_support_srv__action__execute_cucumber_hold__send_goal

            from cuttofo_skill_interfaces.action import _execute_cucumber_hold
            if _execute_cucumber_hold.Metaclass_ExecuteCucumberHold_SendGoal_Request._TYPE_SUPPORT is None:
                _execute_cucumber_hold.Metaclass_ExecuteCucumberHold_SendGoal_Request.__import_type_support__()
            if _execute_cucumber_hold.Metaclass_ExecuteCucumberHold_SendGoal_Response._TYPE_SUPPORT is None:
                _execute_cucumber_hold.Metaclass_ExecuteCucumberHold_SendGoal_Response.__import_type_support__()


class ExecuteCucumberHold_SendGoal(metaclass=Metaclass_ExecuteCucumberHold_SendGoal):
    from cuttofo_skill_interfaces.action._execute_cucumber_hold import ExecuteCucumberHold_SendGoal_Request as Request
    from cuttofo_skill_interfaces.action._execute_cucumber_hold import ExecuteCucumberHold_SendGoal_Response as Response

    def __init__(self):
        raise NotImplementedError('Service classes can not be instantiated')


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_ExecuteCucumberHold_GetResult_Request(type):
    """Metaclass of message 'ExecuteCucumberHold_GetResult_Request'."""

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
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteCucumberHold_GetResult_Request')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__execute_cucumber_hold__get_result__request
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__execute_cucumber_hold__get_result__request
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__execute_cucumber_hold__get_result__request
            cls._TYPE_SUPPORT = module.type_support_msg__action__execute_cucumber_hold__get_result__request
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__execute_cucumber_hold__get_result__request

            from unique_identifier_msgs.msg import UUID
            if UUID.__class__._TYPE_SUPPORT is None:
                UUID.__class__.__import_type_support__()

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class ExecuteCucumberHold_GetResult_Request(metaclass=Metaclass_ExecuteCucumberHold_GetResult_Request):
    """Message class 'ExecuteCucumberHold_GetResult_Request'."""

    __slots__ = [
        '_goal_id',
    ]

    _fields_and_field_types = {
        'goal_id': 'unique_identifier_msgs/UUID',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['unique_identifier_msgs', 'msg'], 'UUID'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from unique_identifier_msgs.msg import UUID
        self.goal_id = kwargs.get('goal_id', UUID())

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
        if self.goal_id != other.goal_id:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def goal_id(self):
        """Message field 'goal_id'."""
        return self._goal_id

    @goal_id.setter
    def goal_id(self, value):
        if __debug__:
            from unique_identifier_msgs.msg import UUID
            assert \
                isinstance(value, UUID), \
                "The 'goal_id' field must be a sub message of type 'UUID'"
        self._goal_id = value


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_ExecuteCucumberHold_GetResult_Response(type):
    """Metaclass of message 'ExecuteCucumberHold_GetResult_Response'."""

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
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteCucumberHold_GetResult_Response')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__execute_cucumber_hold__get_result__response
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__execute_cucumber_hold__get_result__response
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__execute_cucumber_hold__get_result__response
            cls._TYPE_SUPPORT = module.type_support_msg__action__execute_cucumber_hold__get_result__response
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__execute_cucumber_hold__get_result__response

            from cuttofo_skill_interfaces.action import ExecuteCucumberHold
            if ExecuteCucumberHold.Result.__class__._TYPE_SUPPORT is None:
                ExecuteCucumberHold.Result.__class__.__import_type_support__()

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class ExecuteCucumberHold_GetResult_Response(metaclass=Metaclass_ExecuteCucumberHold_GetResult_Response):
    """Message class 'ExecuteCucumberHold_GetResult_Response'."""

    __slots__ = [
        '_status',
        '_result',
    ]

    _fields_and_field_types = {
        'status': 'int8',
        'result': 'cuttofo_skill_interfaces/ExecuteCucumberHold_Result',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('int8'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['cuttofo_skill_interfaces', 'action'], 'ExecuteCucumberHold_Result'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.status = kwargs.get('status', int())
        from cuttofo_skill_interfaces.action._execute_cucumber_hold import ExecuteCucumberHold_Result
        self.result = kwargs.get('result', ExecuteCucumberHold_Result())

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
        if self.status != other.status:
            return False
        if self.result != other.result:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def status(self):
        """Message field 'status'."""
        return self._status

    @status.setter
    def status(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'status' field must be of type 'int'"
            assert value >= -128 and value < 128, \
                "The 'status' field must be an integer in [-128, 127]"
        self._status = value

    @builtins.property
    def result(self):
        """Message field 'result'."""
        return self._result

    @result.setter
    def result(self, value):
        if __debug__:
            from cuttofo_skill_interfaces.action._execute_cucumber_hold import ExecuteCucumberHold_Result
            assert \
                isinstance(value, ExecuteCucumberHold_Result), \
                "The 'result' field must be a sub message of type 'ExecuteCucumberHold_Result'"
        self._result = value


class Metaclass_ExecuteCucumberHold_GetResult(type):
    """Metaclass of service 'ExecuteCucumberHold_GetResult'."""

    _TYPE_SUPPORT = None

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteCucumberHold_GetResult')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._TYPE_SUPPORT = module.type_support_srv__action__execute_cucumber_hold__get_result

            from cuttofo_skill_interfaces.action import _execute_cucumber_hold
            if _execute_cucumber_hold.Metaclass_ExecuteCucumberHold_GetResult_Request._TYPE_SUPPORT is None:
                _execute_cucumber_hold.Metaclass_ExecuteCucumberHold_GetResult_Request.__import_type_support__()
            if _execute_cucumber_hold.Metaclass_ExecuteCucumberHold_GetResult_Response._TYPE_SUPPORT is None:
                _execute_cucumber_hold.Metaclass_ExecuteCucumberHold_GetResult_Response.__import_type_support__()


class ExecuteCucumberHold_GetResult(metaclass=Metaclass_ExecuteCucumberHold_GetResult):
    from cuttofo_skill_interfaces.action._execute_cucumber_hold import ExecuteCucumberHold_GetResult_Request as Request
    from cuttofo_skill_interfaces.action._execute_cucumber_hold import ExecuteCucumberHold_GetResult_Response as Response

    def __init__(self):
        raise NotImplementedError('Service classes can not be instantiated')


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_ExecuteCucumberHold_FeedbackMessage(type):
    """Metaclass of message 'ExecuteCucumberHold_FeedbackMessage'."""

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
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteCucumberHold_FeedbackMessage')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__action__execute_cucumber_hold__feedback_message
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__action__execute_cucumber_hold__feedback_message
            cls._CONVERT_TO_PY = module.convert_to_py_msg__action__execute_cucumber_hold__feedback_message
            cls._TYPE_SUPPORT = module.type_support_msg__action__execute_cucumber_hold__feedback_message
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__action__execute_cucumber_hold__feedback_message

            from cuttofo_skill_interfaces.action import ExecuteCucumberHold
            if ExecuteCucumberHold.Feedback.__class__._TYPE_SUPPORT is None:
                ExecuteCucumberHold.Feedback.__class__.__import_type_support__()

            from unique_identifier_msgs.msg import UUID
            if UUID.__class__._TYPE_SUPPORT is None:
                UUID.__class__.__import_type_support__()

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class ExecuteCucumberHold_FeedbackMessage(metaclass=Metaclass_ExecuteCucumberHold_FeedbackMessage):
    """Message class 'ExecuteCucumberHold_FeedbackMessage'."""

    __slots__ = [
        '_goal_id',
        '_feedback',
    ]

    _fields_and_field_types = {
        'goal_id': 'unique_identifier_msgs/UUID',
        'feedback': 'cuttofo_skill_interfaces/ExecuteCucumberHold_Feedback',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.NamespacedType(['unique_identifier_msgs', 'msg'], 'UUID'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['cuttofo_skill_interfaces', 'action'], 'ExecuteCucumberHold_Feedback'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        from unique_identifier_msgs.msg import UUID
        self.goal_id = kwargs.get('goal_id', UUID())
        from cuttofo_skill_interfaces.action._execute_cucumber_hold import ExecuteCucumberHold_Feedback
        self.feedback = kwargs.get('feedback', ExecuteCucumberHold_Feedback())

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
        if self.goal_id != other.goal_id:
            return False
        if self.feedback != other.feedback:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def goal_id(self):
        """Message field 'goal_id'."""
        return self._goal_id

    @goal_id.setter
    def goal_id(self, value):
        if __debug__:
            from unique_identifier_msgs.msg import UUID
            assert \
                isinstance(value, UUID), \
                "The 'goal_id' field must be a sub message of type 'UUID'"
        self._goal_id = value

    @builtins.property
    def feedback(self):
        """Message field 'feedback'."""
        return self._feedback

    @feedback.setter
    def feedback(self, value):
        if __debug__:
            from cuttofo_skill_interfaces.action._execute_cucumber_hold import ExecuteCucumberHold_Feedback
            assert \
                isinstance(value, ExecuteCucumberHold_Feedback), \
                "The 'feedback' field must be a sub message of type 'ExecuteCucumberHold_Feedback'"
        self._feedback = value


class Metaclass_ExecuteCucumberHold(type):
    """Metaclass of action 'ExecuteCucumberHold'."""

    _TYPE_SUPPORT = None

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('cuttofo_skill_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'cuttofo_skill_interfaces.action.ExecuteCucumberHold')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._TYPE_SUPPORT = module.type_support_action__action__execute_cucumber_hold

            from action_msgs.msg import _goal_status_array
            if _goal_status_array.Metaclass_GoalStatusArray._TYPE_SUPPORT is None:
                _goal_status_array.Metaclass_GoalStatusArray.__import_type_support__()
            from action_msgs.srv import _cancel_goal
            if _cancel_goal.Metaclass_CancelGoal._TYPE_SUPPORT is None:
                _cancel_goal.Metaclass_CancelGoal.__import_type_support__()

            from cuttofo_skill_interfaces.action import _execute_cucumber_hold
            if _execute_cucumber_hold.Metaclass_ExecuteCucumberHold_SendGoal._TYPE_SUPPORT is None:
                _execute_cucumber_hold.Metaclass_ExecuteCucumberHold_SendGoal.__import_type_support__()
            if _execute_cucumber_hold.Metaclass_ExecuteCucumberHold_GetResult._TYPE_SUPPORT is None:
                _execute_cucumber_hold.Metaclass_ExecuteCucumberHold_GetResult.__import_type_support__()
            if _execute_cucumber_hold.Metaclass_ExecuteCucumberHold_FeedbackMessage._TYPE_SUPPORT is None:
                _execute_cucumber_hold.Metaclass_ExecuteCucumberHold_FeedbackMessage.__import_type_support__()


class ExecuteCucumberHold(metaclass=Metaclass_ExecuteCucumberHold):

    # The goal message defined in the action definition.
    from cuttofo_skill_interfaces.action._execute_cucumber_hold import ExecuteCucumberHold_Goal as Goal
    # The result message defined in the action definition.
    from cuttofo_skill_interfaces.action._execute_cucumber_hold import ExecuteCucumberHold_Result as Result
    # The feedback message defined in the action definition.
    from cuttofo_skill_interfaces.action._execute_cucumber_hold import ExecuteCucumberHold_Feedback as Feedback

    class Impl:

        # The send_goal service using a wrapped version of the goal message as a request.
        from cuttofo_skill_interfaces.action._execute_cucumber_hold import ExecuteCucumberHold_SendGoal as SendGoalService
        # The get_result service using a wrapped version of the result message as a response.
        from cuttofo_skill_interfaces.action._execute_cucumber_hold import ExecuteCucumberHold_GetResult as GetResultService
        # The feedback message with generic fields which wraps the feedback message.
        from cuttofo_skill_interfaces.action._execute_cucumber_hold import ExecuteCucumberHold_FeedbackMessage as FeedbackMessage

        # The generic service to cancel a goal.
        from action_msgs.srv._cancel_goal import CancelGoal as CancelGoalService
        # The generic message for get the status of a goal.
        from action_msgs.msg._goal_status_array import GoalStatusArray as GoalStatusMessage

    def __init__(self):
        raise NotImplementedError('Action classes can not be instantiated')
