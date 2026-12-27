# Careers platform

This repository runs the five applications as a single local experience. It also owns cross-service verification, database handoff, monitoring commands and the release record. **Local demo only.** Keep applicant data fictional. The original plans under docs record design history and may refer to the old source layout.

## First run

Install Docker with Compose, GNU Make, Python 3 and Bash. Check out the six repositories as siblings named careers-web, careers-edge, careers-hiring, careers-support, careers-assistant and careers-platform. Run the following inside careers-platform.

```bash
make up
make status
```

[Open the portal directory](http://127.0.0.1:3000/portals) or [browse jobs](http://127.0.0.1:3000/). The sole published port is loopback 3000. The old direct API on 8000 is intentionally private. FastAPI contracts live in each provider's contracts/openapi.json.

Passwords and stack keys are generated once in .runtime/demo. Read .runtime/demo/.local-accounts.json locally. For the second candidate use the candidate2 entry and substitute its email on the Candidate sign-in form. Keep the working directory private. Sessions are portal-scoped and live in the identity database. Use separate browser profiles for two applicants sharing the Candidate portal. In this demo each staff role has a single seeded identity.

Use make down to stop without deleting the volumes. Never remove .runtime for an existing stack. The database initialization passwords in stack.env must match the existing volumes. Starting with a different STACK value creates a distinct project and data directory. Always use a different WEB_PORT when running two stacks simultaneously.

## Team workflow

| Task | Command |
| --- | --- |
| Start an isolated preview with local assistant changes | `make dev SERVICE=assistant` |
| Build all five application images from their own contexts | `make build` |
| Follow one service | `make logs SERVICE=hiring` |
| Stop the development preview | `STACK=dev make down` |
| Prepare Python and browser test dependencies | `make setup` |
| Verify the API surface of released images | `make test-contracts` |
| Check sign-in, browser proxy and viewport sizes | `make smoke` |
| Run a fresh hiring cycle and failure tests | `make test-journey` |
| Back up hiring and support | `make backup` |

The dev target builds the chosen service as a local development image and starts a separate preview at [port 3100](http://127.0.0.1:3100/portals). Rerun after changes. It does not live-reload source files. For web hot reload use npm run dev in careers-web with EDGE_URL configured to a developer gateway. Do not expose internal services publicly.

For tests use Node 24, Python 3.12 with venv and Google Chrome. The full journey starts a unique disposable project at port 3400 by default, then removes only that project's temporary containers and volumes. Override TEST_PORT if required. The tests submit synthetic applications through the real edge. They do not intercept API calls. The outage checks stop the assistant, support and relay, verify continued submission, replay a queued event and restart the gateway. The smoke test does not create applications.

The release manifest pins local image tags. The exact Git revisions and verified Docker image IDs for this machine are in verified-images.txt. A fresh machine can build missing images from sibling sources. After an organization and registry are configured, use immutable registry references in release.env. Only the chosen image needs to change for a service release. The support API and relay use the same artifact. Replace the example team handles in CODEOWNERS and configure protected branches and required checks when hosting. No Git remotes, registry, cloud resources or external delivery were configured.

For changes, branch in the owning repo. Publish compatible schema additions before changing consumers. Regenerate contracts and run provider tests. Build the image under a new tag, verify it against the other released services, then change the platform manifest through review. Do not rebuild a released tag in place for promotion. Local image IDs can differ after a rebuild. CI definitions check the source and package images. Remote integration is a manual workflow requiring registry references and pull access.

## Runtime and operations

- **Web** forwards /api requests to edge on the front network. Only the gateway receives session cookies. The gateway issues audience-bound service tokens with a 45-second lifetime. Each service checks authorization. A separate key permits the relay to submit inbox events.
- **Hiring** owns its PostgreSQL instance, optimistic versions, submitted snapshots and transactional seat and booking checks. Public job cards expose selected fields. The old browser state and action contracts remain adapters during the internal API transition. Submission, booking and offer issuance route to explicit typed endpoints. Profiles, intake, requisitions and pipeline updates have separate handlers.
- **Support** owns a separate PostgreSQL instance and a durable outbox. The queue is a database table, so a separate message broker is unnecessary at this scale. The relay retries with backoff, preserves per-ticket order and quarantines after 12 attempts. The consumer records the event ID atomically with the notification. Inspect `./stack logs relay` and inspect pending counts with `./stack exec support-db psql -U postgres -c "select status,count(*) from outbox group by status"`. After fixing the cause, request a replay with `./stack exec relay python -m backend.relay EVENT_ID`. Check the log and confirm one inbox entry.
- **Assistant** can read the published catalog without database access. It runs locally by default. For optional live generation, set AI_ENABLED, AI_MODEL, AI_BASE_URL and AI_API_KEY in the private stack.env, then run make up. Only the assistant gets the key. Keep sensitive information out of model inputs.
- **Identity** stores sessions separately from the other two databases. The demo uses private local account files, no production SSO. To reset a test user's password, update the private file, restart edge and revoke existing sessions for that user in the session store.
- **Operations** use make status, per-service /health checks and make logs. The gateway assigns X-Request-ID and forwards it to providers. There is no hosted monitoring, external mail, provider integration or formal security certification. Database containers are dedicated per service, but the demo uses their bootstrap accounts. Before real use, provision least-privilege runtime roles, managed secrets, enterprise authentication, encrypted transport, capacity testing and centralized telemetry.

## Migrating an older SQLite installation

This machine has already been migrated. Never re-import over a running stack. On a new target, stop the old writer and run from careers-platform with an unused STACK name. Use absolute paths for both legacy inputs.

```bash
export STACK=imported WEB_PORT=3500
export LEGACY_ACCOUNTS=/path/to/private/.local-accounts.json
make migrate SOURCE=/path/to/frozen/careers.db
echo REQUIRE_IMPORT=1 >> .runtime/imported/stack.env
make up
```

The migration opens the old file read-only, runs SQLite backup and integrity checks, then supplies each service with only its partition on standard input. Each CLI compares all normalized record IDs, versions and payloads against the destination before commit. No private file enters the image. If one partition fails, keep the new services stopped until both verify. Previously imported matching records are accepted. Divergent records stop the migration.

## Recovery

1. To roll back only application code, use the previous compatible release manifest or the previously verified image ID. Preserve the databases. Recreate only the affected service, check health and rerun the browser smoke test. Recreate the relay too for a support release.
2. For a coordinated backup, stop writers using `./stack stop web edge relay support hiring`. Run make backup, protect the output under .runtime and copy the credentials separately to secured storage. Restart with make up. The identity store is disposable and users sign in again on a clean restore.
3. Restore to **empty** databases under a new STACK name and a different port. Start only the three databases with `./stack up -d --wait hiring-db support-db identity-db`. For each of hiring and support run `./stack exec -T SERVICE-db pg_restore --exit-on-error --no-owner -U postgres -d postgres < /path/to/SERVICE.dump`, substituting the actual service name. Verify counts, histories, reserved seats and pending events. Start the recovered stack, smoke test, then switch traffic.
4. The retired SQLite snapshot is a pre-cutover reference only. Reopening it after new writes would lose those changes. Reconcile any outstanding updates first. There is no automatic reverse migration to the monolith.
