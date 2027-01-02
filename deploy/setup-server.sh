#!/usr/bin/env bash
# Run once on a new Ubuntu server:  bash setup-server.sh
set -euo pipefail

echo "1/3 Installing Docker"
sudo apt-get update
sudo apt-get install -y docker.io docker-compose-v2
sudo systemctl enable --now docker
sudo usermod -aG docker "$USER"

echo "2/3 Adding 2 GB of swap, because the server has only 1 GB of memory"
if [ ! -f /swapfile ]; then
  sudo fallocate -l 2G /swapfile
  sudo chmod 600 /swapfile
  sudo mkswap /swapfile
  sudo swapon /swapfile
  echo "/swapfile none swap sw 0 0" | sudo tee -a /etc/fstab
fi

echo "3/3 Creating the tracechain folder"
mkdir -p ~/tracechain

echo "Done. Close this window and connect again, so that Docker works without sudo."
