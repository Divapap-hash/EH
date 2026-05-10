#!/usr/bin/env bash

echo "=== OS Info ==="
lsb_release -a

echo
echo "=== Python ==="
python3 --version
pip3 --version

echo
echo "=== Docker ==="
docker --version
docker compose version

echo
echo "=== Git ==="
git --version

echo
echo "=== Nmap ==="
nmap --version | head -n 1

echo
echo "=== Project Folder ==="
pwd
tree -L 2
