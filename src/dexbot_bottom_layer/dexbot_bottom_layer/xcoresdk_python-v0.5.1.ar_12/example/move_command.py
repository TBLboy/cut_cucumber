'''运动相关的示例'''
import time
import math
import locale

import sys
import setup_path
import platform

# 根据操作系统导入相应的模块
if platform.system() == 'Windows':
    from Release.windows import xCoreSDK_python
elif platform.system() == 'Linux':
    from Release.linux import xCoreSDK_python
else:
    raise ImportError("Unsupported operating system")

from log import print_log, print_separator
from datetime import timedelta

M_PI = math.pi

def dof(robot, ec):
    """获取机器人本体轴数。"""
    return len(robot.jointPos(ec))

def make_joint_impedance(joint_num: int):
    """按轴数生成阻抗参数。"""
    base = [500, 500, 500, 50, 50, 50, 50]
    return base[:joint_num]

def make_target_joint(robot, ec):
    """生成与当前机型轴数一致的目标点。"""
    joint_num = dof(robot, ec)
    target = robot.jointPos(ec)
    preset = [0.0, M_PI / 6, 0.0, M_PI / 3, 0.0, M_PI / 2, 0.0]
    for i in range(min(joint_num, len(preset))):
        target[i] = preset[i]
    return target

def create_robot_with_auto_type(remote_ip: str, local_ip: str):
    """自动匹配机器人实例类型，减少机型不符报错。"""
    candidate_names = ["xMateErProRobot", "xMateRobot", "xMateCr5Robot"]
    errors = []
    for cls_name in candidate_names:
        cls = getattr(xCoreSDK_python, cls_name, None)
        if cls is None:
            continue
        try:
            robot = cls(remote_ip, local_ip)
            probe_ec = {}
            info = robot.robotInfo(probe_ec)
            if probe_ec.get("ec", 0) != 0:
                raise RuntimeError(probe_ec.get("message", "探测失败"))
            print(f"matched robot class: {cls_name}, type: {info.type}")
            return robot
        except Exception as e:
            errors.append(f"{cls_name}: {e}")
    raise RuntimeError("无法匹配机器人实例类型:\n" + "\n".join(errors))

def move_op(robot, ec):
    print_separator("move_op", length=110)
    print(f"dof={dof(robot, ec)}")
    pre_op(robot, ec)
    calcFk(robot, ec)
    calcIk(robot, ec)
    param(robot, ec)     #测试通过
    moveJ(robot, ec)     #测试通过
    # moveL(robot, ec)    #测试通过
    # moveWait(robot, ec)
    # pause_and_continue(robot, ec)
    # print_move_info(get_move_info(robot, ec))
    # query_controller_log(robot, ec)
    # checkpath(robot, ec)
    robot.setNoneEventWatcher(xCoreSDK_python.Event.moveExecution,
                              ec)  # 结束时需要关闭监视器


def pre_op(robot, ec):
    '''预操作'''
    print_separator("pre_op", length=80)
    # 切换到自动模式并上电
    robot.setOperateMode(xCoreSDK_python.OperateMode.automatic, ec)
    print_log("setOperateMode", ec)
    #若程序运行时控制器已经是实时模式，需要先切换到非实时模式后再更改网络延迟阈值，否则不生效
    robot.setRtNetworkTolerance(20, ec)
    robot.setMotionControlMode(
        xCoreSDK_python.MotionControlMode.RtCommandMode, ec)
    print_log("setMotionControlMode", ec)
    robot.setPowerState(True, ec)
    print_log("setPowerState", ec)
    # 设置默认运动速度和转弯区
    # set_default_zone(robot, ec)
    # set_default_speed(robot, ec)
    # 可选：设置运动指令执行完成和错误信息回调
    # robot.setEventWatcher(xCoreSDK_python.Event.moveExecution, print_move_info,
    #                       ec)

def param(robot, ec):
    locale.setlocale(locale.LC_ALL, 'en_US.UTF-8')
    print_separator("param", length=80)
    rtCon = robot.getRtMotionController()
    #设置笛卡尔阻抗系数
    impedance_factor = [1200, 0, 100, 0, 0, 0]   #使用list单独定义参数，确保pybind11能正确识别
    rtCon.setCartesianImpedance(impedance_factor, ec)
    print_log("setCartesianImpedance", ec, ','.join(map(str, impedance_factor)))
    #设置X和Z方向3N的期望力
    DesiredTorque = [3, 0, 3, 0, 0, 0]
    rtCon.setCartesianImpedanceDesiredTorque(DesiredTorque, ec)
    print_log("setCartesianImpedance", ec, ','.join(map(str, DesiredTorque)))
    # 设置轴空间阻抗系数，轴数与机型一致
    jointImpedance = make_joint_impedance(dof(robot, ec))
    rtCon.setJointImpedance(jointImpedance, ec)
    print_log("jointImpedance", ec, ','.join(map(str, jointImpedance)))


def calcFk(robot, ec):
    '''计算正解，关节角度->笛卡尔坐标'''
    print_separator("calcFk", length=80)
    # 使用当前关节角做正解，避免不同轴数机型参数长度不匹配
    start_angle = robot.jointPos(ec)  # 单位弧度
    robot_model = robot.model()
    toolset = xCoreSDK_python.Toolset()  #新建toolset
    cart_pose = robot_model.calcFk(start_angle, toolset, ec)
    print_log("calcFk", ec)
    print(f"elbow,{cart_pose.elbow}")
    print(f"hasElbow,{cart_pose.hasElbow}")
    print(f"confData,f{','.join(map(str,cart_pose.confData))}")
    print(f"external size,{len(cart_pose.external)}")
    print(f"trans,{','.join(map(str,cart_pose.trans))}")
    print(f"rpy,{','.join(map(str,cart_pose.rpy))}")
    print(f"pos,{','.join(map(str,cart_pose.pos))}")


def calcIk(robot, ec):
    '''计算逆解，笛卡尔坐标 -> 关节角度'''
    print_separator("calcIk", length=80)
    # 直接使用当前TCP位姿做逆解，保证点位可达且机型无关
    cur_pose = robot.posture(xCoreSDK_python.CoordinateType.endInRef, ec)
    cart_pos = xCoreSDK_python.CartesianPosition(cur_pose)
    robot_model = robot.model()
    toolset = xCoreSDK_python.Toolset()  #新建toolset
    joint_pos = robot_model.calcIk(cart_pos, toolset, ec)
    print_log("calcIk", ec, ','.join(map(str, joint_pos)))


def wait_robot(robot, ec):
    '''等待运动结束 - 通过查询机械臂是否处于运动中的方式'''
    print_separator("wait_robot", length=80)
    running = True
    while (running):
        time.sleep(0.1)
        st = robot.operationState(ec)
        if (st == xCoreSDK_python.OperationState.idle
                or st == xCoreSDK_python.OperationState.unknown):
            running = False
    print("move finished")




def moveJ(robot, ec):
    '''moveJ运动'''
    locale.setlocale(locale.LC_ALL, 'en_US.UTF-8')
    print_separator("moveJ", length=80)
    rtCon = robot.getRtMotionController()
    q_target = make_target_joint(robot, ec)    #单位弧度非角度
    rtCon.MoveJ(0.1, robot.jointPos(ec), q_target)
    robot.setMotionControlMode(
        xCoreSDK_python.MotionControlMode.NrtCommandMode, ec)    #关闭实时模式并下电
    robot.setOperateMode(xCoreSDK_python.OperateMode.manual, ec)
    robot.setPowerState(False, ec)


def moveL(robot, ec):
    '''moveJ运动'''
    locale.setlocale(locale.LC_ALL, 'en_US.UTF-8')
    print_separator("moveL", length=80)
    start = xCoreSDK_python.CartesianPosition()
    target = xCoreSDK_python.CartesianPosition()
    start.pos = [ -0.886632, -0.302095, 0.350175, 0.403645, -0.0847275, -0.638256, -0.765148, 0.312204, 0.454649, -0.708074, 0.540302, 0.989367, 0, 0, 0, 1 ]
    target.pos = [ -0.886632, -0.302095, 0.350175, 0.303645, -0.0847275, -0.638256, -0.765148, 0.0122041, 0.454649, -0.708074, 0.540302, 0.739367, 0, 0, 0, 1 ]
    rtCon = robot.getRtMotionController()
    q_target = make_target_joint(robot, ec)
    rtCon.MoveJ(0.1, robot.jointPos(ec), q_target)
    rtCon.MoveL(0.1, start, target)
    print_log("moveLStart", ec)


def main():
    locale.setlocale(locale.LC_ALL, 'en_US.UTF-8')  # 或 'C'
    try:
        ip = "192.168.2.90"
        robot = create_robot_with_auto_type(ip, "192.168.2.100")    # 实时模式分为主从两端，两个ip都要有，否则无法传输进行控制
        ec = {}
        move_op(robot, ec)
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
