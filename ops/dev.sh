#!/usr/bin/env bash
set -euo pipefail
case "${1:-}" in web|edge|hiring|support|assistant) ;; *) echo "Choose SERVICE=web|edge|hiring|support|assistant"; exit 2;; esac
export STACK=dev WEB_PORT=${DEV_PORT:-3100}
./ops/build.sh missing
docker build -t "careers-v3/$1:dev" "../careers-$1"
export "${1^^}_IMAGE=careers-v3/$1:dev"
./stack up -d --wait
echo "Development preview http://127.0.0.1:$WEB_PORT"
