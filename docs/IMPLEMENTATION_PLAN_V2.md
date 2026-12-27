# TCS Careers 2.0 | End-to-end implementation plan

**Version 2 · Proposed for review · No implementation or live integration authorized by this document**

[Original discovery plan](IMPLEMENTATION_PLAN.md) · [Integration settings with dummy values](.env.example) · [AI workflow catalogue](AI_WORKFLOWS.md)

## 1. What approval would cover

Build a mobile-first candidate experience and a shared hiring workspace for recruiters, hiring managers, interviewers, HR and administrators. Start with India, English and synthetic data. Design for multiple locales, time zones, business units and hiring programs. Include graduate drives, lateral hiring, internships, referrals, research roles and returnships. Validate each program's actual policies with its owner.

**The product test is simple.** Can a candidate apply once, see what happens next and finish joining without chasing updates? Can a recruiter move an application forward without copying data between screens? Every active case has an owner, a next step, a due date or review date, and a clear distinction between internal and candidate-visible information.

**Recommended first investment** is a complete, narrow hiring cycle for one fictional role, including a declined application and a successful hire. Prove it with AI and external services turned off. Then add high-volume campaigns, integrations and optional assistance. This makes the first review useful to both sides.

| Decision | Proposed default |
| --- | --- |
| Scope | Full recruitment through confirmed employee-system handoff and first-day readiness. Ongoing payroll, learning and performance management belong to the employee system. |
| Deployment | Independent, clearly marked demo first. No official branding claims, real applicants, live mail or hiring actions during the demo. |
| Delivery | Python FastAPI modular backend, Next.js web app and background workers. One shared design system, distinct role permissions. |
| Application ownership | Native workflow for synthetic demos. In production, choose one authoritative system for each requisition before opening it. |
| Intelligence | Automate routine work with ordinary software. Offer AI where it saves time or improves understanding. People own all hiring decisions. |
| Budget | Estimate staffing below. Vendor spend and infrastructure sizing depend on verified volumes, residency and procurement. No purchases proposed at approval. |

## 2. Design the experience around tasks

### Candidate

- **Home and discovery** — browse without signing in. Search by job ID or ordinary language. Offer paths by career stage, skill, location and program. Provide team stories, benefits, workplace accessibility, hiring steps, events, FAQs and recruitment-fraud help. Remember filters and scroll position on return.
- **Results and detail** — fast list view, saved searches, opt-in alerts and a three-role comparison. Show required versus preferred criteria, work pattern, compensation if approved, location, deadline with time zone, job ID, source and last update. Label unknowns. Demonstrate which filters would recover empty results before changing any.
- **Account and profile** — verify contact, recover account, link existing records after proof of ownership. Manage preferred name, contact details, education, projects, skills, experience, portfolio, availability, preferences, résumé versions and visibility. Support manual entry, import with review and a preview of exactly what the recruiter will see. Private preparation stays private.
- **Apply** — save a job before sign-in and return to it afterward. Ask only for missing role-specific information. Reuse confirmed facts and documents with permission. Show progress, last saved time, deadline, validation and a final review. Submit explicitly and issue one receipt with reference ID. Preserve a submitted snapshot when the profile changes.
- **My applications** — show current step, last confirmed update, expected next contact, action required, help and withdrawal. Allow correction requests, booking, assessment access, offers and joining tasks from the same timeline. Show a pending sync when necessary. Never imply a submission from a link click.
- **Inbox and settings** — searchable case threads, reminders, notification frequency, language, accessibility preferences, consent history, data export and deletion requests. Provide a private accommodations route and a human escalation option at every blocking step.

### Recruiter and hiring team

- **Recruiter profile** — staff sign-in, verified identity, business unit, assigned teams, expertise, working hours, time zone, availability, contact signature, notification settings, backup recruiter and delegation expiry. Managers control scope and approval rights. Public contact shows only approved fields.
- **Today** — prioritize overdue commitments, pending approvals, candidates awaiting response, scheduling conflicts and failed deliveries. Open the relevant case in one click. Provide saved views, counts, due dates and an owner for each queue.
- **Requisition workspace** — clone an approved template, request headcount, define locations, criteria, stages, interview panel, compensation permissions and owners. Preview the public page, view changes, submit for approval, schedule publication, pause, close or reopen with history.
- **Pipeline** — accessible table and optional board with the same filters. Open a side panel for the submitted application, evidence, stage history, tasks, communications and internal notes. Preserve the queue after review. Default sort by due date and receipt time. Support reversible assignments, batch scheduling and reminders with recipient previews and per-record results.
- **Hiring manager and interviewer** — approve assigned requests, declare conflicts, accept slots, see only the necessary interview packet, use a structured rubric, save drafts and submit independent feedback before seeing peer notes. Debrief owners record reasons, decisions and follow-ups. Restrict compensation to authorized reviewers.
- **Talent relationships** — manage consent-bound talent pools, expiry, event registration, referral attribution and opt-out. Referrers share an invitation link and see only permitted acknowledgements. The candidate controls whether to apply.
- **HR and onboarding** — track approvals, offer versions, signatures, checks, joining dates, exceptions and handoff acknowledgements. Show the document or action blocking each case.

### Administration and support

Manage staff provisioning, scoped roles, temporary delegation, approval chains, job families, skill synonyms, business calendars, campaign rules, templates, translations, consent versions and retention schedules. Preview and approve policy changes with effective dates and rollback. Provide a support queue with masked identifiers, identity verification, case assignment, response targets and escalation. No unrestricted impersonation.

Monitor imports, webhook failures, stuck applications, notification bounces, accessibility feedback, service availability and AI quality. Separate platform administration from access to personal records. Require purpose, approval, expiry and an audit entry for exceptional access.

### Shared interaction standards

Use plain language, consistent status labels, responsive layouts and visible keyboard focus. Target WCAG 2.2 AA. Test with screen readers, zoom, keyboard-only input and reduced motion. Offer low-bandwidth pages, resumable uploads, inline errors with a summary, and a non-drag alternative to every board action. Autosave to the authenticated server after edits. Show unsaved changes during outages and reconcile conflicts on reconnect. Never put sensitive drafts in browser storage. Show local times alongside the official deadline zone.

## 3. Follow a hire from opening to joining

| Step | Owner and action | What the system guarantees |
| --- | --- | --- |
| 1. Plan | Hiring manager requests seats and budget. Recruiter defines stages and criteria. | Route approvals by unit and amount. Record reasons for changes. Prevent self-approval and publication of unapproved versions. |
| 2. Publish | Recruiter previews and releases the approved listing. | Publish once across configured channels, validate destination and deadline, index it, notify opted-in subscribers and expire it on time. |
| 3. Attract | Candidate arrives through search, event, referral or alert. | Preserve origin with consent, deduplicate invitations and avoid revealing application history to referrers. |
| 4. Apply | Candidate reviews disclosures, attachments and answers, then confirms. | Recheck opening and version at submission. Persist receipt, snapshot and first owner task atomically. A retry returns the original receipt. |
| 5. Review | Assigned recruiter checks evidence and requests clarification or records a decision. | Notify the candidate of actionable requests. Track response deadlines. Internal notes and accommodations never enter the public timeline. |
| 6. Assess | Coordinator invites the candidate when a stage requires a test. | Offer accessible arrangements, expiry and retry support. Confirm results from the provider. Route failures or disputed results to a human. |
| 7. Interview | Scheduler offers overlapping slots. Candidate confirms or reschedules. Panel submits feedback. | Temporary slot holds, conflict recheck, one active booking, time-zone conversion, reminders, cancellation recovery and overdue feedback tasks. |
| 8. Decide | Hiring team debriefs and records a reasoned outcome. | Verify required feedback and permissions. Handle hold, decline, alternate role invitation or offer request. A new role needs candidate agreement. |
| 9. Offer | HR prepares terms, obtains approvals and sends a versioned document. | Reserve headcount atomically. Only the current approved offer can be accepted. Support questions, negotiated revisions, extension, decline and expiry. |
| 10. Verify | Candidate consents to required checks and submits documents securely. | Track a provider reference and limited status. Route discrepancies to restricted HR review with a correction route. Configure order by program. |
| 11. Join | HR confirms start date, assigns onboarding tasks, requests employee creation and schedules induction. | Send minimum required data once. Reconcile acknowledgement, equipment and access tasks, joining confirmation, deferral or no-show. Escalate missing acknowledgements. |
| 12. Close | Recruiter reconciles seats, informs remaining applicants and closes the role. | Release unused reservations, retire listings, record communications, request optional feedback and apply retention rules. Keep talent-pool consent separate. |

### High-volume campus and drive mode

Import approved campus and program data through a staged CSV preview with row-level validation, duplicate review and rollback. Support coordinator invitations, cohort registration, separate drive application, program-specific rules, capacity, waitlists, test windows, venue or remote instructions and batched scheduling. Publish a dated checklist and a dispute route. Treat missing evidence as unresolved. Dry-run changes against existing applications before publishing. Queue traffic spikes, display confirmed receipts and reconcile counts after each batch.

### Failure cases to demonstrate

- **Double submit or lost connection** — retry with the same key and let the candidate recover the receipt from their dashboard.
- **Role closes mid-draft** — preserve reusable answers, explain closure and offer alternatives without moving the application.
- **Panel cancels** — notify attendees, retain the stage and assign a replacement task. Avoid repeated time-zone entry.
- **Candidate withdraws** — confirm scope, preserve unrelated applications, cancel pending invitations and stop reminders. Escalate any unresolved external cancellation.
- **Two recruiters edit together** — reject stale writes, show the difference and allow retry. Never overwrite a decision silently.
- **External status contradicts local state** — preserve both events, label the last confirmed state and assign reconciliation. Never invent a resolution.

## 4. Workflow model and access

Keep separate state histories. A public timeline is an approved projection of these records. Each transition records actor, timestamp, previous and new version, reason, source, correlation ID and the next task.

| Record | Typical progression | Other outcomes |
| --- | --- | --- |
| Requisition | Draft → approval → open → filled → closed | Changes requested, paused, cancelled |
| Application | Draft → submitted → review → optional assessments/interviews → decision → offer → preboarding → joined | Clarification, hold with review date, withdrawn, declined, closed |
| Interview | Proposed → held slot → booked → completed → feedback received | Expired hold, cancelled, rescheduled, no-show |
| Offer | Draft → approval → issued → accepted | Superseded, declined, expired, revoked with authorization |
| Check | Consent pending → requested → in progress → reviewed | Correction requested, provider unavailable, cancelled |
| Joining | Tasks assigned → ready → handoff acknowledged → joined | Deferred, outstanding tasks, did not join |

**Access rules** combine role, organization, assignment, field sensitivity and current task. Enforce them server-side on reads, writes, downloads, exports, search and AI retrieval.

| Actor | Scope | Explicit boundary |
| --- | --- | --- |
| Candidate | Own profile, applications, messages and offers | No internal notes or other candidates |
| Recruiter | Assigned openings, submitted snapshots and communications | No private coaching, unrestricted talent search or permission changes |
| Hiring manager | Assigned requisitions, approvals and debriefs | No unrelated teams or self-approval |
| Interviewer | Time-limited packet and own feedback | No HR files, compensation or peer feedback before submission |
| HR / authorized approver | Assigned offers, checks and onboarding | Separate offer author from final approver |
| Campus coordinator / referrer | Authorized logistics or invitation acknowledgement | No private results or bulk applicant records |
| Support / admin / auditor | Masked case tools, configuration or read-only audit respectively | No applicant file access by default |

## 5. Engineering blueprint

Use a modular FastAPI application with separate workers. Keep workflow decisions and authorization in Python. Serve public pages with Next.js and TypeScript, use a shared accessible component library, Tailwind CSS and an OpenAPI-generated client. Deploy as containers. Start with Docker Compose locally and a managed container platform for staging and production.

| Layer | Proposed implementation |
| --- | --- |
| Accounts and sessions | Separate OIDC clients for staff and candidates, staff MFA, secure server sessions, CSRF protection, revocation and audited role changes |
| Data | PostgreSQL, SQLAlchemy, Alembic, database constraints, scoped queries and row-level policies for sensitive records |
| Search | Exact job ID, indexed filters and full-text search first. Optional pgvector on published content. Keep unpublished and private content separate. |
| Jobs and events | Celery and Redis for work queues and caching. PostgreSQL transaction outbox, scheduler, retry policy, failed-job queue and replay console |
| Files | Private S3-compatible buckets, quarantine, validation, malware scanning, isolated parsing, expiring authorized downloads and deletion jobs |
| Operations | OpenTelemetry, structured redacted logs, metrics, trace IDs, error alerts, backups and restore drills |
| Tests | pytest, API schema and adapter contract tests, Playwright journeys, automated accessibility checks, manual assistive technology sessions and load tests |

### Domain boundaries and representative endpoints

Use /api/v1, opaque IDs, UTC timestamps, cursor pagination, field-level validation errors and consistent request IDs. Commands require authorization and an expected record version. Use idempotency keys for submissions, bookings, offers, deliveries and handoffs.

| Module and records | Examples |
| --- | --- |
| Identity, team memberships, profile versions, consent, delegates | GET /me, PATCH /me/profile, POST /teams/{id}/delegations |
| Requisitions, seats, approvals, listing versions, drives, criteria | POST /requisitions, POST /requisitions/{id}/approve, POST /jobs/search, POST /drives/{id}/check |
| Documents, referrals, pools, drafts, snapshots, application events | POST /documents, PUT /drafts/{id}, POST /drafts/{id}/submit, GET /me/applications |
| Assignments, cases, stage tasks, decisions, communications | GET /work-queue, POST /applications/{id}/decisions, POST /threads/{id}/messages |
| Assessment attempts, availability, holds, bookings, rubrics | POST /assessments, POST /slots/{id}/hold, POST /interviews, POST /interviews/{id}/feedback |
| Offers, revisions, approvals, checks, joining tasks, HR receipts | POST /offers/{id}/issue, POST /offers/{id}/accept, POST /checks, POST /hires/{id}/handoff |
| Admin, analytics, audit, integrations, privacy requests | POST /imports/preview, GET /reports/funnel, GET /audit, POST /privacy/requests, POST /webhooks/{provider} |
| Optional AI | POST /assist/{workflow}, GET /assist/runs/{id}, DELETE /assist/runs/{id} |

**Example transaction.** On submit, lock the draft, verify ownership and deadline, enforce the program's duplicate policy, store the immutable snapshot, create the recruiter task and enqueue a receipt event in one transaction. Return the reference immediately. A worker delivers the notification and records delivery. A failed email leaves the receipt visible and creates a retry task. In external mode, show pending until the authoritative system acknowledges.

**Routine automation** handles reminders, time-zone calculations, deadline countdowns, slot matching, stage prerequisites, template filling, expiry and approved follow-ups. Recheck current state before sending. Cancel obsolete reminders, respect quiet hours and subscriptions, group low-priority updates and surface delivery failures. Preview batch recipients and exclude withdrawn cases. Require individual human decisions for offer, rejection and selection.

## 6. Integrations and placeholder credentials

[.env.example](.env.example) is a proposed server-side contract. All secrets are dummy values. No accounts, keys or provider access are assumed. Build a typed interface, a local simulator, a production adapter and shared contract tests for each approved integration. Local setup generates ephemeral development secrets and uses only local services. Production startup must reject mock auth, placeholder secrets, dummy endpoints and missing required values for enabled services. Disabled integrations need no credentials.

| Capability and settings prefix | Local behavior | Live behavior and recovery |
| --- | --- | --- |
| Candidate and staff identity, CANDIDATE_OIDC / STAFF_OIDC | Seeded local identities for each role | Approved issuers, account recovery, role mapping and deprovisioning. Fail closed if identity cannot be verified. |
| Catalog and applicant tracking, ATS | Fictional job feed and status simulator | Approved feed, write API or official handoff. Reconcile IDs and versions. Queue conflicts for operations. |
| Secure files, OBJECT_STORE / MALWARE_SCAN | MinIO and ClamAV | Private object storage and approved scanner. Keep unscanned files quarantined. |
| Email and text, EMAIL / SMS | Local outbox and simulated bounces | Approved sender and delivery callbacks. Keep inbox available and retry transient failures. |
| Scheduling and video, CALENDAR / MEETING | Fake calendars, slot conflicts and dummy meeting links | Free/busy lookup, invitation updates and authorized meeting creation. Allow manual scheduling and venue entry. |
| Testing, ASSESSMENT | Sample assessment and simulated completion | Provider invitation, accommodations, attempt status and verified results. Manual review if delayed. |
| Signature, ESIGN | Watermarked simulated offer and test acknowledgement | Version-bound signing and receipts. Use an approved manual process on outage. |
| Checks, VERIFICATION | Synthetic statuses and discrepancies | Consent-bound requests and restricted results. HR reviews exceptions. |
| Employee records, HRIS | Simulated employee ID and acknowledgement | Deduplicated creation, reconciliation and exception handling. Never mark joined solely from an outbound request. |
| AI, AI / EMBEDDING / SPEECH | Disabled by default, fixture outputs for UI tests | Approved models behind a server gateway, model-specific budgets and independent disable switches. |
| Monitoring, OTEL | Local collector | Redacted telemetry to the approved backend. Buffer briefly and alert on gaps. |

**Three application modes** must be explicit for each opening.

1. **Native** runs the full workflow in this portal. Use for the demo and only where formally authorized in production.
2. **Connected** mirrors an approved applicant tracking system (ATS). Define the owner of each field, mapping, permitted writes and acknowledgement rules before activation.
3. **Handoff** provides a verified destination, copyable job ID and instructions. Show external status only if verified. Keep self-reported progress clearly separate.

The public [TCS drive instructions](https://www.tcs.com/careers/india/tcs-all-india-nqt-hiring) and [iBegin job lookup guidance](https://www.tcs.com/careers/india/rebegin-job-codes) inform the demo journeys. They establish no API access. Treat live destinations, eligibility criteria and dates as owner-managed data. Link to [official fraud guidance](https://www.tcs.com/careers/india/recruitment-fraud-alert) beside application and offer actions.

**Integration operations.** Store live secrets in a deployment secret manager. Scope per environment and adapter, rotate independently and never expose them to the browser. Settings in the template are illustrative until the provider contract is known. Authenticate callbacks using provider-supported verification, reject replays, deduplicate event IDs, handle late events, cap retries with backoff and reconcile periodically. A failed provider must leave a visible owner task. Test timeout, duplicate, revoked access, malformed payload and recovery for each adapter.

## 7. Privacy, reliability and rollout

- Map each field to purpose, visibility, lawful handling, retention owner and deletion path before real data. Separate optional AI processing, marketing, talent pools, accessibility arrangements and submitted records. Confirm jurisdiction-specific requirements with privacy and HR reviewers.
- Encrypt records and backups. Separate check documents and compensation from ordinary application data. Keep raw résumés, transcripts, secrets and contact data out of analytics and traces. Require scoped, audited exports with expiry. Test access revocation and cross-team isolation.
- Delete temporary extraction copies after review or after 24 hours of abandonment by default. Govern submitted files separately. Route correction, export and erasure requests through identity verification, documented retention exceptions and downstream cleanup. Reapply deletions after restoring backups.
- Use separate local, test, staging and production environments. Run lint, type checks, migration rehearsal, dependency and secret checks, tests and build verification in CI. Use backward-compatible schema changes, feature flags, staged releases and rollback rehearsals.
- Import existing data only from approved exports. Profile quality, map IDs and statuses, dry-run duplicates, reconcile counts and sample histories. Freeze writes or capture deltas during cutover. Assign one writer per record. Revert routing and reconcile pending events if cutover fails.
- Designate hiring operations for stalled cases, content owners for expired rules, IT for incidents, privacy staff for access requests and engineering for failed integrations. Prepare outage banners, support scripts, escalation contacts and a recovery checklist. Proposed recovery targets are 15 minutes of data loss maximum and four hours to restore, subject to infrastructure validation.

## 8. Measure value before expanding

Instrument the journey with pseudonymous IDs and stage timestamps. Report conversion from verified events, distinguish external handoffs, suppress small cohorts and segment by program, device and channel. Track median and p90 time in each stage, overdue work, scheduling effort, missed interviews, offer outcomes, joining rates, support contacts and cost per completed application. Never optimize solely for application volume.

| Proposed pilot gate | Verification |
| --- | --- |
| Find a suitable opportunity and next step in three minutes | At least 8 of 10 participants in each core journey, including mobile users |
| Returning applicant finishes in under five minutes | Median timed test for an ordinary role with a complete profile, excluding third-party assessments |
| Recruiters spend 30% less time coordinating interviews | Compare equivalent cases with manual baseline, include reschedules and failed bookings |
| A candidate can always recover progress | Browser tests for refresh, device switch, repeated submit, email failure, expired session and conflicting edits |
| No duplicate receipts, bookings, seats or employee records | Concurrent and replay tests, including worker crashes and delayed callbacks |
| Core tasks remain accessible and independent of AI | Manual keyboard and screen-reader tests, mobile and slow-network tests, complete hire with model services disabled |
| Search and submission stay responsive | Proposed p95 below 500 ms for standard search and one second for native submission at 50 searches and 10 submissions per second on 10,000 jobs. Run a separate drive spike test after confirming demand. |
| Privacy and recovery work | No unresolved critical access defects, restore drill, deletion verification, redacted telemetry and role-by-role negative tests |

## 9. Delivery and review points

Indicative schedule for two frontend engineers, two backend engineers, one QA engineer, a designer and shared product, AI, platform, HR and privacy support. Re-estimate after discovery. These are cumulative milestones for a controlled pilot. Provider approvals, migration scale and production rollout can extend the schedule.

| Weeks | Deliverable | Review evidence |
| --- | --- | --- |
| 1–2 | Validate journeys with graduates, experienced and returning candidates, recruiters and HR. Map policies, volumes, ownership and baseline metrics. | Clickable mobile and desktop prototypes, data map, role matrix and signed-off workflow examples |
| 3–6 | Local stack, profiles, permissions, one requisition, apply, review, interview, offer, joining and audit with simulated providers | Walk one successful hire and one decline through all role views without AI |
| 7–10 | Full candidate portal, discovery, drives, referrals, bulk operations, inbox, support, admin and content tools | Demonstrate campus surge, withdrawal, correction, failed import and reassignment |
| 11–14 | Calendar, assessment, offer, verification, employee handoff and ATS adapter contracts. Build approved live sandbox connections where available. | Reconcile duplicate and delayed callbacks, failed deliveries and unavailable providers. Mark simulator-only connections explicitly. |
| 15–17 | Pilot optional AI workflows from the catalogue, analytics and localized content tooling | Compare task time, errors and accessibility with assistance on and off. Keep unproven features disabled. |
| 18–20 | Performance, access review, migration and rollback rehearsal, training and controlled pilot | Readiness report, runbooks, support owners and a go/no-go decision |
| After pilot | Remaining AI experiments, additional programs, languages and regional releases | Prioritize by measured benefit, local content readiness, vendor access and user feedback |

### First review script after approval

1. Sign in as a recruiter, complete a profile and submit a fictional opening. A different user approves it.
2. On a phone, discover the role, save a draft, resume and submit twice under a simulated network failure. Verify one receipt and one recruiter task.
3. Review the application, request a correction, schedule an interview, simulate a conflict and submit panel feedback. Verify that a second team cannot see the record.
4. Issue a revised offer and confirm the earlier version cannot be accepted. Complete simulated checks, hand off once and confirm the joining timeline.
5. Run a second application through a human decline. Inspect the candidate message, restricted decision record, audit history and dashboard counts.
6. Repeat critical steps with AI unavailable and external delivery disabled. The candidate still reaches the same outcome.

**Approval boundary.** Approval of this plan starts discovery and the synthetic build. Live access, real applicant data, official publishing, vendor spending and production deployment remain separate decisions. Before the pilot, confirm the system of record, staffing, expected peak volumes, identity providers, policy owners, languages and operating regions.
