#!/usr/bin/env bash
# can_diag.sh — 一次性诊断 can0 + PEAK PCAN-USB + O6 手
# 用法： sudo bash tools/can_diag.sh
# 这个脚本不改任何 Python 代码，只收集证据并给出结论。

set -u

IFACE="${IFACE:-can0}"
BITRATE="${BITRATE:-1000000}"
SEND_COUNT="${SEND_COUNT:-50}"
SEND_INTERVAL_S="${SEND_INTERVAL_S:-0.01}"
CAPTURE_SECS="${CAPTURE_SECS:-4}"

bold() { printf "\033[1m%s\033[0m\n" "$*"; }
sec()  { printf "\n\033[1;36m==== %s ====\033[0m\n" "$*"; }
ok()   { printf "\033[1;32m[OK]\033[0m %s\n" "$*"; }
warn() { printf "\033[1;33m[WARN]\033[0m %s\n" "$*"; }
bad()  { printf "\033[1;31m[FAIL]\033[0m %s\n" "$*"; }

if [[ $EUID -ne 0 ]]; then
  bad "必须用 sudo 运行：sudo bash tools/can_diag.sh"
  exit 1
fi

command -v candump >/dev/null || { bad "缺 can-utils：sudo apt install can-utils"; exit 1; }
command -v cansend >/dev/null || { bad "缺 can-utils：sudo apt install can-utils"; exit 1; }

sec "0. 杀掉占用 $IFACE 的用户进程"
for pat in arm_hand_gui xcore_controller linkerbot; do
  if pgrep -f "$pat" >/dev/null; then
    warn "killing: $pat"
    pkill -9 -f "$pat" || true
  fi
done
ok "no user process on $IFACE"

sec "1. USB & 驱动"
lsusb | grep -iE "PEAK|0c72" || warn "没发现 PEAK VID 0x0c72；但可能是别的 USB-CAN"
lsmod | grep -E "peak_usb|can_raw|can_dev" || warn "驱动没加载 — 尝试 modprobe peak_usb"

sec "2. 重置 $IFACE 到干净参数"
ip link set "$IFACE" down 2>/dev/null || true
if ! ip link set "$IFACE" type can \
        bitrate "$BITRATE" \
        restart-ms 100 \
        berr-reporting on \
        loopback off \
        listen-only off \
        one-shot off; then
  bad "ip link set type can 失败 — 设备可能掉了，重新插拔 USB"
  exit 2
fi
ip link set "$IFACE" txqueuelen 1000
ip link set "$IFACE" up
ok "$IFACE 已 up @ $BITRATE"
ip -details link show "$IFACE" | sed -n '1,5p'

sec "3. 基线统计（发前）"
ip -s link show "$IFACE" | tail -n +3

CAPLOG=$(mktemp)
sec "4. 后台抓包 ${CAPTURE_SECS}s（带错误帧）"
( timeout "${CAPTURE_SECS}"s candump -t d -e "$IFACE" > "$CAPLOG" 2>&1 ) &
CAP_PID=$!
sleep 0.3

sec "5. 发 $SEND_COUNT 帧测试数据（ID=0x001，间隔 ${SEND_INTERVAL_S}s）"
for ((i=0; i<SEND_COUNT; i++)); do
  cansend "$IFACE" 001#11.22.33.44.55.66.77.88 || true
  sleep "$SEND_INTERVAL_S"
done

wait "$CAP_PID" 2>/dev/null || true

sec "6. 抓包结果（前 30 行）"
head -n 30 "$CAPLOG" || true

sec "7. 事后统计"
AFTER=$(ip -s -details link show "$IFACE")
echo "$AFTER" | sed -n '1,6p'
echo "$AFTER" | sed -n '7,$p'

TX_ERR=$(echo "$AFTER" | awk '/TX:/{getline; print $3}')
TX_DROP=$(echo "$AFTER" | awk '/TX:/{getline; print $4}')
RX_PKT=$(echo "$AFTER" | awk '/RX:/{getline; print $2}')
BUSERR=$(echo "$AFTER" | awk '/re-started/{getline; print $2}')
STATE=$(echo "$AFTER" | grep -oE "can state [A-Z-]+" | awk '{print $3}')

RX_LINES_NORM=$(grep -cE "^[[:space:]]*$IFACE[[:space:]]+[0-9A-Fa-f]+" "$CAPLOG" 2>/dev/null || echo 0)
RX_LINES_ERR=$(grep -c "ERRORFRAME" "$CAPLOG" 2>/dev/null || echo 0)

sec "8. 自动结论"
printf "  state=%s  tx_errors=%s  tx_dropped=%s  rx_pkt=%s  bus_errors=%s\n" \
       "$STATE" "$TX_ERR" "$TX_DROP" "$RX_PKT" "$BUSERR"
printf "  candump: 正常帧行=%s  ERRORFRAME=%s\n" "$RX_LINES_NORM" "$RX_LINES_ERR"
echo

if [[ "$STATE" == "BUS-OFF" ]]; then
  bad "总线已 BUS-OFF：对端几乎确定没上线或波特率严重不匹配。先检查手端上电与波特率 (1Mbps)。"
elif [[ "${RX_LINES_ERR:-0}" -gt 0 ]]; then
  bad "看到 ERRORFRAME：物理层问题。优先检查 CAN_H/CAN_L 是否接反、终端电阻 120Ω×2、共地、屏蔽。"
elif [[ "${TX_ERR:-0}" -gt 0 || "${BUSERR:-0}" -gt 0 ]]; then
  bad "tx_errors / bus-errors 非零：无 ACK 或错帧。最常见是波特率不匹配或对端未上电。请把手端波特率确认为 1Mbps。"
elif [[ "${RX_LINES_NORM:-0}" -le "$SEND_COUNT" && "${RX_PKT:-0}" -eq 0 ]]; then
  warn "TX 有 ACK（计数器干净），但没收到任何设备主动帧。"
  echo "  解释：O6 只在被请求/被设置时才回帧，它不会主动 broadcast。"
  echo "  这不是故障。只要 tx_errors=0 就说明总线通。"
  ok "物理层 + 波特率 + ACK 都 OK。"
  echo
  echo "  之前 GUI 报 'Transmit buffer full' 是软件突发打爆了 qdisc："
  echo "  - can0 qlen 默认 10，SDK 同步发 burst => dropped 涨、python-can 立即 raise。"
  echo "  - 现在 qlen=1000，只要不重启接口，后续跑 GUI 应该正常。"
  echo
  echo "  验证：再跑一次 GUI，连接左手 O6。若仍报错，把下面数据发我："
  echo "    ip -s -details link show $IFACE"
  echo "    （以及 $CAPLOG 的前 50 行）"
else
  ok "收到 $RX_LINES_NORM 条正常帧，总线通信正常。可以直接跑 GUI。"
fi

sec "9. 建议的开机固化（可选）"
cat <<EOF
# 简单做法：把下面 4 行包一下在开机脚本或 ~/.bash_aliases（需要 sudo 免密）：
sudo ip link set $IFACE down
sudo ip link set $IFACE type can bitrate $BITRATE restart-ms 100 berr-reporting on loopback off listen-only off one-shot off
sudo ip link set $IFACE txqueuelen 1000
sudo ip link set $IFACE up
EOF

echo
echo "抓包日志： $CAPLOG"
