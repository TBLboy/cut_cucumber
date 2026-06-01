#!/usr/bin/env bash
# 将闭源 nvidia-driver-580 切换为 open 内核模块（PCI 10de:2f04 必需）
set -euo pipefail

if [[ "${EUID:-$(id -u)}" -ne 0 ]]; then
  echo "请用 root 运行: sudo bash $0"
  exit 1
fi

export DEBIAN_FRONTEND=noninteractive

echo "==> 当前内核: $(uname -r)"
echo "==> 当前 nvidia 包:"
dpkg -l 'nvidia-driver-*' 2>/dev/null | awk '/^ii/ {print $2, $3}' || true
echo "==> nvidia-smi (切换前):"
nvidia-smi 2>&1 || true

echo "==> apt update ..."
apt-get update -qq

echo "==> 安装 nvidia-driver-580-open（与 580 同版本，open 内核模块）..."
apt-get install -y nvidia-driver-580-open

echo "==> DKMS 状态:"
dkms status 2>/dev/null | grep -i nvidia || true

echo ""
echo "==> 完成。必须重启后生效:"
echo "    sudo reboot"
echo ""
echo "重启后验证:"
echo "    nvidia-smi"
echo "    python3 -c \"import torch; print('cuda', torch.cuda.is_available())\""
