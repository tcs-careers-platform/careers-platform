# TCS Careers 2.0 | Multi-repository implementation plan

**Version 3 · Proposal for review · No repository or runtime changes**

**Decision requested.** Adopt six repositories in stages, with five independently deployable applications and one repository for running and testing them together. Start with a single extraction of the assistant. Keep all seven portal URLs and the public job search. Preserve the current demo throughout migration.

Multiple engineers can work in one repository. Separate repositories are useful here because different teams will need different release schedules, access permissions and responsibilities. Two services are isolated only when one can change, deploy, fail and recover without corrupting the other's data or forcing an unrelated release.

## 1. What exists today

| Current implementation | Consequence for the migration |
| --- | --- |
| [Portal routing](app/[portal]/page.tsx), [workspace](app/workspace.tsx) and [staff screens](app/work.tsx) share one Next.js build. | Seven role experiences already exist. Splitting them seven ways would duplicate components and frequently coordinated changes. Assign feature owners inside the web repository first. |
| [Next.js configuration](next.config.mjs) forwards all API calls to one FastAPI process. [The browser client](app/ui.tsx) adds the portal name to each API path. | Keep a single origin. Change the upstream behind the proxy without changing links, login redirects or cookies. |
| [The backend](backend/main.py) returns a large state object and dispatches commands through cycle(). One SQLAlchemy records table stores unrelated record types. | Moving functions to different repositories alone would leave the database and release process coupled. Introduce explicit module interfaces and private data stores. |
| [Authentication](backend/auth.py) keeps sessions in process memory. Role names also identify users in the demo. | Move authentication once. Preserve simultaneous role sessions. Introduce stable user IDs before trying multiple candidates or recruiters. |
| [The assistant](backend/assist.py) receives job records read by the main process. [Support actions](backend/main.py) currently write tickets and notifications together. | Give the assistant a published catalog contract. Give support a private ticket store and reliable notification delivery. |

The project directory did not report a usable Git worktree during inspection. At kickoff, locate any existing upstream and history before initializing destinations. Do not presume the current folder or its ZIP is the authoritative repository.

## 2. Proposed repository and ownership map

Owners are responsibilities, not a staffing requirement. A small group can own several repositories. Name a primary reviewer and backup for each before the first merge.

| Repository | Accountable group | Owns and deploys | Private data |
| --- | --- | --- | --- |
| **careers-web** | Experience engineering | Next.js public site, portal directory, sign-in screens, all dashboards, shared components and generated browser client | No business database or provider secrets |
| **careers-edge** | Identity and platform | FastAPI browser gateway, portal sign-in, logout, session validation, request routing and temporary compatibility responses | Private session store, expiring login attempt counters and identity mappings |
| **careers-hiring** | Recruitment engineering | FastAPI profiles, catalog, requisitions, drives, applications, scheduling, decisions, offers, joining, in-app inbox and hiring audit | Hiring PostgreSQL database, private attachment storage and service-owned migrations |
| **careers-assistant** | AI engineering | FastAPI guidance, job retrieval, model adapters, prompt versions, evaluations, timeouts and local fallback | No persistent applicant data. Optional short-lived cache of public roles only |
| **careers-support** | Candidate operations engineering | FastAPI tickets, replies, assignment, resolution, escalation and support audit | Support PostgreSQL database and outgoing event records |
| **careers-platform** | Developer experience and release engineering | Local Compose stack, pinned release manifest, integration environments, cross-service browser tests, dashboards, runbooks and release automation | Deployment configuration and secret references only. No application database |

Keep each service's implementation, API schema, migrations, tests, container definition and deployment instructions together. The platform repository consumes released images. It does not import source code from sibling checkouts. Use the same Python tooling across FastAPI services without sharing domain models or an ORM package.

### Runtime architecture after migration

```mermaid
flowchart TB
    Browser[Public site and seven portals] --> Web[careers-web]
    Web -->|Same-origin API proxy| Edge[careers-edge]
    Edge --> Sessions[(Private sessions)]
    Edge --> Hiring[careers-hiring]
    Edge --> Support[careers-support]
    Edge --> AI[careers-assistant]
    AI -->|Read published jobs only| Hiring
    Hiring --> HDB[(Hiring database)]
    Support --> SDB[(Support database)]
    Support -->|Outbox relay| Queue[Durable notification queue]
    Queue -->|Deduplicating inbox consumer| Hiring
    AI -. Optional .-> Model[Approved model provider]
```

Only the web entry point is exposed to browsers. The edge verifies sessions and routes requests. Each service verifies the calling workload and user permissions for its own resources. The platform repository provisions these connections and runs tests outside the request path.

### Why these boundaries

- **One web deployment initially.** Divide the web code into public, candidate, recruiter, manager, interviewer, HR, admin and support feature folders. Move reusable form controls, accessibility patterns and typography into a shared UI folder. Separate networking from UI components. Feature teams can merge changes independently under path ownership. They still share a web release. If release contention becomes measurable, split the public and candidate app from the staff app first, preserving URLs through path routing.
- **One owner for hiring transactions.** Drive application and submission, interview reservation and stage change, offer issuance and seat reservation, and joining and employee reference creation each need a single committed outcome. Keep these operations inside hiring with domain modules and explicit interfaces. Do not introduce distributed writes for them.
- **Independent optional work.** Model calls can be slow or unavailable. Support can have an outage. Neither should stop someone submitting an application. Keep document parsing out of the model service. Run file extraction in a restricted worker owned by hiring, with manual entry always available.
- **No catch-all shared repository.** Publish versioned clients and reusable infrastructure templates only when there is a consumer. Avoid a common release train for every Python change.

## 3. What isolation means in practice

| Boundary | Implementation | Proof required |
| --- | --- | --- |
| Source and build | One lockfile set, CI pipeline, owners, container image and independent version per deployable repository. | Build from a clean checkout with no sibling repositories mounted. |
| Process and network | Separate containers, CPU and memory limits, per-service connection pools, timeouts, private networking and allowed routes. | Saturate the assistant and stop support while submitting an application. |
| Data | One writer per record. Separate PostgreSQL databases and least-privilege credentials for hiring and support. A shared physical cluster is acceptable in development. No cross-database queries, shared volumes or direct writes. | A support process cannot read hiring tables. Restore one service's database without rewriting the other. |
| Identity | Edge owns the browser session. Remove untrusted identity headers, pass short-lived audience-specific identity using established identity libraries and authenticated service connections. Services check user, role, assignment and permitted fields. | Reject a candidate accessing a staff API, an expired session and valid staff users accessing another team's cases. |
| Configuration | Separate service templates and secret scopes. Only the assistant receives the model key. Only edge holds identity credentials. | Start the rest of the stack with no model configuration. Confirm no private values appear in browser assets, logs or CI artifacts. |
| Release | Promote an immutable tested image by digest. Each service has its own rollout, health checks and rollback. | Deploy a new assistant against the existing web, edge and hiring releases. Roll back only the assistant. |

Separate databases on the same cluster still share a failure domain. Record that limitation. Use separate infrastructure where recovery requirements justify it. Edge and hiring remain critical dependencies, so expose readiness checks, rehearse restore and keep optional calls out of their readiness checks.

### Identity and migration prerequisite

Today the demo uses role strings as user identifiers, job IDs as draft keys and a job-derived application reference. This works for one fictional candidate. It cannot safely represent two applicants for the same opening.

1. Create stable user, team and membership IDs. Preserve the selected portal separately from the authenticated user. Map existing synthetic identities explicitly. Preserve all existing public receipt IDs.
2. Generate independent IDs for new drafts and applications. Enforce uniqueness for the candidate and job according to the current one-application rule. Include the campaign ID only if policy allows repeat applications. Key registration by candidate and drive.
3. Store recruiter assignments and panel membership. Enforce access per opening and case. Keep coaching private and restrict HR-only fields. Filter reads and writes in the owning service even if the edge already checked the role.
4. Preserve the existing portal cookie paths and independent logout. Use a private shared session store for multiple edge replicas. Plan one announced sign-in reset when replacing in-memory sessions. Keep generated local accounts for demos only. Production identity requires an approved provider.

## 4. Contracts that let teams work in parallel

The service providing an API owns its OpenAPI document, examples, error model and compatibility tests in its own repository. Publish versioned artifacts for consumers. A frontend engineer can implement against examples while a backend engineer builds the handler. Edge owns the stable browser contract. Avoid exposing internal endpoints directly to the browser.

| Existing surface | Proposed owner and replacement |
| --- | --- |
| /api/public/jobs | Edge forwards to hiring GET /v1/jobs with filters and pagination. Only public fields leave hiring. |
| /api/{portal}/login and /logout | Edge keeps both browser routes and validates the selected portal. |
| /api/{portal}/state | Edge temporarily adapts existing data. Replace with smaller reads such as /me, /jobs, /applications, /tickets and /notifications. Avoid loading every service for every dashboard. |
| /api/{portal}/action | Replace generic commands incrementally with typed routes. Examples include POST /v1/applications, POST /v1/interviews/{id}/book and POST /v1/offers/{id}/issue in hiring, plus POST /v1/tickets and POST /v1/tickets/{id}/replies in support. |
| /api/{portal}/assist | Edge forwards to assistant POST /v1/assist. Assistant reads only published job summaries. Check the feature flag before forwarding. |
| /api/{portal}/extract, /calendar/{ref} and /imports | Hiring owns the workflows and verifies permission before processing, export or import. |

**Write rules.** Supply a request ID, an idempotency key for repeatable commands and an expected record version for edits. Persist the outcome and key in the owning database. Replaying an identical submission returns the original receipt. Reusing its key for a different payload returns a conflict. After a timeout, look up the outcome before retrying. Never send an ambiguous write to both the legacy and new service.

**Async rules.** Use a durable queue for support-to-inbox notifications when support splits. In the same transaction as the reply, insert an outgoing event. A relay publishes until acknowledged. The inbox consumer stores the event ID and notification atomically, then acknowledges. Retry temporary failures, quarantine repeated failures and provide an audited replay command. Preserve per-ticket ordering through a version number. The inbox contains a link and a generic update, while the private reply stays in support.

Example event payload for a contract fixture

```json
{
  "id": "evt_demo_014",
  "type": "support.ticket.replied.v1",
  "ticket_id": "ticket_demo_09",
  "recipient_id": "user_demo_02",
  "version": 3,
  "occurred_at": "2026-01-12T10:00:00Z",
  "correlation_id": "req_demo_121"
}
```

**Compatibility.** Publish additive changes first. Test the new provider against current and previous supported consumers. Move consumers independently, observe remaining old-route traffic, then remove deprecated fields only when consumers have moved and the rollback window has closed. Breaking changes need a parallel version and a migration owner. Store client versions in lockfiles.

## 5. Migration sequence

Estimates assume three parallel workstreams with shared QA and platform support. They are planning ranges for the local system, not a production release commitment. Re-estimate after the first extraction.

| Phase | Indicative duration | Work and exit condition |
| --- | --- | --- |
| 0. Baseline | 2–3 days | Verify Git provenance, choose repository host and permission groups, capture the seven portal journeys, API fixtures, timing and database counts. Test restoration from a local snapshot. Record a release baseline. |
| 1. Split development ownership | 1 week | Create careers-web, careers-hiring and careers-platform from reviewed source allowlists. Initially hiring hosts the legacy FastAPI app. Preserve history where available. Replace the hardcoded proxy destination with configuration. Split web feature folders and backend command handlers without changing behavior. All three repos pass independent checks. |
| 2. First extraction | 1 week | Create careers-assistant from assist.py and guide.py. Implement the published catalog client, local fallback and compatibility adapter in the legacy API. Test the service with fake and disabled model providers. Prove independent deployment, outage and rollback. **Review here before adding more services.** |
| 3. Identity and edge | 1–2 weeks | Introduce stable IDs and resource ownership. Migrate demo references. Create careers-edge, move auth.py and portal adaptation, configure sessions and route direct calls to the assistant. Prevent bypass of the edge. Test two candidates on one job and simultaneous tabs for all seven roles. |
| 4. Support extraction | 1–2 weeks | Create careers-support, migrate ticket data, introduce the notification queue and replayable consumer, separate dashboard reads and verify ticket-only permissions. Prove support can be stopped without blocking hiring. |
| 5. Stabilize | 1 week | Remove unused legacy handlers after rollback windows, enforce dependency rules, rehearse failure recovery, document service ownership and run the complete hiring journey on pinned images. |

### Data cutover and rollback

- Inventory every record type, ID, version, timestamp, ownership field and reference. Keep schema migration and service extraction separate where possible. First move data behind internal repositories, then switch storage.
- For the local demo, use a short write freeze for affected records. Snapshot and verify restore. Backfill into the destination, reconcile counts by stage, IDs, seat balances, bookings, ticket replies and application histories. Shadow **reads only** and compare authorized results.
- Switch routing to one writer. Disable legacy writes for the migrated capability. Keep the old dataset read-only for the agreed rollback window. Monitor mismatches and failed events.
- Before new writes, rollback can restore the old route. After new writes, prefer rolling back the binary against the compatible new database. To restore legacy ownership, pause writes, export and reconcile the delta including pending events, then reopen exactly one writer. Stop if reconciliation fails. Never revert to a stale snapshot over accepted applications.

## 6. How multiple people contribute

| Workstream | First independent pull requests | Coordination point |
| --- | --- | --- |
| Web | Extract candidate dashboard, recruiter queue and shared UI. Replace untyped calls feature by feature. | Pin edge examples and verify the public and signed-in navigation. |
| Hiring and identity | Separate cycle() into typed handlers, add stable IDs and ownership checks, publish public catalog schema. | Agree on identity fields and catalog responses before consumers integrate. |
| Platform and assistance | Build Compose profiles, baseline browser tests, assistant container, fixtures and fallback paths. | Publish a tested image manifest and exercise the assistant outage. |

**Daily workflow.** Use short-lived branches, protected main branches, path-based CODEOWNERS, required checks and review by someone other than the author. Use one tracking issue for a cross-repository change and link the provider, consumer and deployment pull requests. No shared long-lived integration branch.

**Example.** To add a support ticket priority, the support owner first publishes an optional field and example. The web owner can build the queue against the example. Edge tolerates older responses without priority. Platform tests a mixed-version stack before enabling the control. Hiring and assistant require no release.

**Local development.** The platform repository supplies a manifest of known-good images, synthetic fixtures and service-specific environment templates. Proposed commands below are deliverables for implementation. The existing ./run.sh remains the working launcher today.

| Proposed command | Expected behavior |
| --- | --- |
| make up | Boot the pinned demo with one browser origin on port 3000, health checks, local accounts and no external credentials. |
| make dev SERVICE=web | Run only the web checkout from source and use pinned backend images. |
| make dev SERVICE=assistant | Run the assistant from source against public catalog fixtures or a pinned hiring API. |
| make test-contracts | Verify provider schemas and consumer examples across the selected versions. |
| make test-journey | Run the real gateway and services with a disposable database, independent portal sessions and synthetic records. |
| make down | Stop containers while preserving local data. Provide a separate explicit command for resetting disposable fixtures. |

**Repository hygiene.** Never copy the whole working directory. Exclude .env, .local-accounts.json, databases, credential files, generated archives, virtual environments, node_modules, build output and unreviewed screenshots. Review historical content before publishing history. Keep real credentials out of Git and the shared Compose manifest. Do not publish repositories or choose an organization without the owner's direction.

## 7. Build, release and verification

Each repository runs formatting, type or schema checks, unit tests, dependency and secret scans and an isolated build on pull requests. Backend repositories also test migrations against PostgreSQL, permissions and contract compatibility. Publish immutable images after merge. The platform pipeline tests the proposed image with the currently deployed versions, promotes the same digest after staging checks and records the last working combination.

Use request and event correlation IDs across services. Monitor submission latency, duplicate receipts, unauthorized access, pending notifications, queue age, service errors and assistant timeouts. Never put résumé text, passwords or private replies in logs. Each owner maintains a failure runbook and rollback procedure.

| Acceptance test | Required result |
| --- | --- |
| Build and release isolation | Each application builds without sibling source. Releasing assistant changes only the assistant image. |
| Role isolation | All seven tabs remain signed in independently. Signing out of Candidate leaves Recruiter active. Another candidate cannot read the first candidate's record. |
| Optional dependency failure | With support, assistant and the queue unavailable, search, application submission and authorized hiring steps still succeed. Pending notifications recover once. |
| Concurrent writes | Two candidates can apply to one opening. Duplicate retries yield one receipt each. Two attempts to reserve the last seat or same slot produce exactly one winner. |
| Privacy | Interviewers cannot read offer terms or personal contact data. Assistant credentials cannot read private profiles. Support cannot query hiring tables. |
| Migration and rollback | Counts and histories reconcile, including withdrawals, accepted offers and unpublished roles. Reverting after a new write preserves that write. |
| Journey regression | Port the existing [API tests](tests/test_portal.py), [seven-tab smoke test](tests/smoke.mjs) and [hiring journey](tests/journey.mjs). Replace the journey's direct temporary API override with an isolated full stack behind the real edge. Verify mobile drive registration, review, booking, offer and joining. |

## 8. Recommended approval scope

Approve **phases 0–2 first**. The checkpoint is four repositories, independently owned web and backend builds, a repeatable local stack and an assistant that can fail or roll back while a candidate still applies. Keep the remaining two repositories in the target design. Create them when their migration begins.

Revisit further splits only with evidence of deployment contention, privacy requirements, load or operational ownership. Candidate and staff frontends, notification delivery or scheduling may eventually warrant separate release cycles. A count of portals alone is not a reason to add services.
