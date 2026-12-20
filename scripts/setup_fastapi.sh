#!/bin/bash
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$ROOT/vendor"
git -c core.autocrlf=false clone --depth 1 --branch 0.168.3 https://github.com/fastapi/fastapi "$ROOT/vendor/fastapi"
docker build -t circumeval-box "$ROOT/docker"
docker build -f "$ROOT/docker/Dockerfile.fastapi" -t circumeval-fastapi "$ROOT/vendor/fastapi"
