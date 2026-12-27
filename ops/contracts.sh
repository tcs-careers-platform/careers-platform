#!/usr/bin/env bash
set -euo pipefail
source release.env
./ops/build.sh missing
for s in edge hiring assistant support; do
  key=${s^^}_IMAGE
  docker run --rm --network none "${!key}" python -c 'from backend.main import app;import json;print(json.dumps(app.openapi()))' | python3 ops/consumer.py "$s"
done
