SHELL := /bin/bash
SERVICES := web edge hiring assistant support
STACK ?= demo
WEB_PORT ?= 3000
export STACK WEB_PORT
include release.env
.PHONY: up build down dev test-journey test-contracts logs status smoke migrate setup backup
up:
	@./ops/build.sh missing
	./stack up -d --wait
	@echo "http://127.0.0.1:$(WEB_PORT)/portals"
build:
	@./ops/build.sh all
setup:
	npm ci
	python3 -m venv .venv
	.venv/bin/python -m pip install -r requirements.txt
dev:
	@./ops/dev.sh "$(SERVICE)"
down:
	./stack down
status:
	./stack ps
logs:
	./stack logs -f $(SERVICE)
smoke:
	node tests/smoke.mjs
test-contracts:
	@./ops/contracts.sh
test-journey:
	@./ops/test.sh
migrate:
	@test -f "$(SOURCE)" || { echo 'Set SOURCE to a frozen legacy SQLite database'; exit 1; }
	@./ops/build.sh missing
	./stack up -d --wait identity-db hiring-db support-db
	python3 ops/migrate.py "$(SOURCE)"
backup:
	@./ops/backup.sh
