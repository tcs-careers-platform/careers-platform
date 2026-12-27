#!/usr/bin/env bash
set -euo pipefail
export STACK=test-$(date +%s)-$$ WEB_PORT=${TEST_PORT:-3400}
./ops/build.sh missing
cleanup(){
  ./stack down -v >".runtime/$STACK/cleanup.log" 2>&1 || echo "Cleanup incomplete for $STACK"
}
trap cleanup EXIT
./stack up -d --wait
node tests/smoke.mjs
node tests/journey.mjs
"${TEST_PYTHON:-.venv/bin/python}" -m pytest -q tests
"${TEST_PYTHON:-.venv/bin/python}" tests/resilience.py
