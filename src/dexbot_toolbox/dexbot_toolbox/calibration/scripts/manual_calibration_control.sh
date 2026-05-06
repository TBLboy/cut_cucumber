#!/bin/bash
# 手动标定控制脚本
# 使用方法: ./manual_calibration_control.sh

echo "=== 手动标定控制脚本 ==="
echo "确保在另一个终端中已启动标定launch文件:"
echo "ros2 launch dexbot_bringup calibration_manual_withUI.launch.py robot_ip:=192.168.2.84 arm_type:=left"
echo "（或先 'source config/robot_defaults.env' 后省略 robot_ip 参数）"
echo ""

# 启动标定
echo "启动标定..."
ros2 service call /calibration/start_calibration std_srvs/srv/Trigger

# 等待用户输入
while true; do
    echo ""
    echo "输入命令:"
    echo "  s    - 开始标定并开启机械臂拖动"
    echo "  enter- 记录当前姿势并停止机械臂拖动"
    echo "  d    - 删除最后一条记录"
    echo "  q    - 退出标定并计算结果"
    echo "  exit - 退出脚本"
    read -p "命令: " cmd

    case $cmd in
        s)
            echo "发布 's' 命令并开启拖动..."
            ros2 topic pub -1 /calibration/manual_command std_msgs/msg/String "data: 's'"
            sleep 0.5
            ros2 service call /calibration/enable_drag std_srvs/srv/SetBool "data: true"
            ;;
        enter|"")
            echo "发布 'enter' 命令并停止拖动..."
            ros2 topic pub -1 /calibration/manual_command std_msgs/msg/String "data: 'enter'"
            sleep 0.5
            ros2 service call /calibration/enable_drag std_srvs/srv/SetBool "data: false"
            ;;
        d)
            echo "发布 'd' 命令..."
            ros2 topic pub -1 /calibration/manual_command std_msgs/msg/String "data: 'd'"
            ;;
        q)
            echo "发布 'q' 命令并退出..."
            ros2 topic pub -1 /calibration/manual_command std_msgs/msg/String "data: 'q'"
            break
            ;;
        exit)
            echo "退出脚本..."
            break
            ;;
        *)
            echo "未知命令: $cmd"
            ;;
    esac
done

echo "标定控制脚本结束"