#!/usr/bin/env bash
set -euo pipefail
source release.env
for service in hiring assistant support edge web; do
  key=${service^^}_IMAGE
  image=${!key}
  if [[ $1 == missing ]] && docker image inspect "$image" >/dev/null 2>&1; then continue; fi
  if [[ -d ../careers-$service ]]; then
    docker build -t "$image" "../careers-$service"
  elif [[ $image == */*@sha256:* ]]; then
    docker pull "$image"
  else
    echo "Missing ../careers-$service checkout or released $image" >&2
    exit 1
  fi
done
