# TCS Careers 2.0 implementation plan

**Proposal for an independent, India-first prototype** · Python and FastAPI · English first, mobile first

## 1. Product promise

Within three minutes, a visitor should be able to find a plausible opportunity, understand why it fits, and identify the correct next step. Measure this with timed usability tests. Keep browsing free of account and résumé requirements.

Build one discovery experience for graduates, experienced professionals and people returning to work. Give candidates control over what they share. Keep official hiring systems authoritative for applications and decisions.

### Why these journeys matter

- TCS lists several career paths, including Rebegin and Research. Offer these as optional starting points and allow candidates to switch paths without starting over. [TCS India Careers](https://www.tcs.com/careers/india)
- The published NQT example separates registration from applying for a drive. Show each step, the relevant campaign dates, and how to check completion. Never reuse a previous cohort's rules as current policy. [NQT instructions and FAQ](https://www.tcs.com/careers/india/tcs-all-india-nqt-hiring)
- TCS directs candidates to look up certain openings by job ID in iBegin. Preserve that ID across the handoff, with a copy button and instructions when a direct link is unavailable. [Rebegin job codes](https://www.tcs.com/careers/india/rebegin-job-codes)
- Show the no-payment warning and official verification route beside each application action. [TCS recruitment fraud guidance](https://www.tcs.com/careers/india/recruitment-fraud-alert)

These observations come from public pages. Internal APIs, traffic volumes, permissions and user pain points still need validation. Label the demo as unofficial, use synthetic records, and keep submissions simulated. Use approved feeds and branding before public launch.

## 2. What a candidate sees

**Home and search.** Lead with a plain-language search field, example queries, and visible filters. Show opportunities as roles or hiring drives. Each result shows location, experience or cohort, closing date if known, and source freshness. Keep search state in the URL for ordinary filters. Keep private profile data out of URLs.

**Opportunity page.** Put the next action, job ID, dates and required criteria first. Separate preferred skills. Include an expandable explanation of matches, missing information, and sources. Allow side-by-side comparison of three opportunities.

**My career.** Start with local bookmarks. Add opt-in accounts for saved profiles, alerts and a checklist. Distinguish saved, visited official site, self-reported application and verified status. A click never counts as a submission.

**Help and trust.** Offer contextual help on every step, links to the official source and a human support route. Preserve a complete keyboard-accessible path without chat, file upload or AI.

### Demo scenarios

| Visitor | Interaction | Expected outcome |
| --- | --- | --- |
| Graduate | “I finish my degree next year. Which drives can I apply to?” | Ask for the actual graduation year and qualification, compare against dated rules, explain registration and drive application separately. |
| Experienced engineer | “Three years in Python and SQL, Pune or Hyderabad, no night shifts.” | Show editable filters, distinguish confirmed daytime roles from unknown schedules, explain matches and retain the job ID. |
| Returning professional | “I worked in testing before a break. How can I move into automation?” | Offer mainstream roles and optional returnship information, map testing experience to requirements and suggest a practice project. Never penalize the break. |
| Candidate with a suspicious offer | “Someone wants a deposit for my interview.” | Immediately show the official no-payment notice and verification link. Never ask for the offer letter or claim to validate it. |

## 3. AI workflows in delivery order

### A. Search that understands intent

1. Detect exact job IDs first. For natural language, request typed fields for locations, skills, experience, work preferences and exclusions. Validate with Pydantic against known values. Render editable filter chips. Ask a short question only when ambiguity materially changes results.
2. Apply explicit constraints and publication dates in SQL. Keep unknown values out of confirmed matches. Offer a separate group for incomplete data. Never silently relax a constraint.
3. Retrieve by PostgreSQL full-text search and pgvector similarity over approved job text. Merge ranked lists with reciprocal rank fusion. Compare against keyword search on the same test queries.
4. Explain each result with matched requirements and profile evidence. Use templates first. If the model times out, keep keyword search, filters and exact ID lookup available. When nothing matches, show which single filter change would recover results and let the user choose.

### B. Résumé to editable career profile

Opt-in upload → quarantine and scan → isolated PDF/DOCX text extraction → remove contact details → extract skills, projects and dates with source spans → candidate review → save confirmed fields only. Offer manual entry for scans, parsing failures and anyone who declines AI.

Show “Python appears in your billing project” with the supporting line. Treat unmentioned skills as unknown. Never infer protected traits, seniority from age, or experience from overlapping dates. Do not use names, school prestige, photos or career gaps for ranking. Keep private evidence out of the shared job index.

### C. Role comparison and preparation

Compare confirmed skills to required and preferred criteria independently. Link each claim to a posting field and a confirmed profile fact. Generate a short learning plan or practice interview from gaps the candidate selects. Use practice feedback only for the candidate. Never invent qualifications, predict selection odds or share practice responses with recruiters.

### D. Hiring-drive guide and careers assistant

Maintain versioned rules per campaign with an owner, effective dates and source. Evaluate each criterion in Python as met, unmet or unknown. Show the reason and where to confirm it. Missing or conflicting rules trigger official guidance. Never block access based on a recommendation.

For questions, retrieve approved passages by country, campaign, language and validity date. Generate answers with passage IDs, validate citations and render links from the source registry. If sources conflict or expire, abstain and offer support. Fetch personal status only through an authenticated, user-scoped service. Keep status text deterministic.

### E. Recruiter and content tools

After the candidate pilot, let editors import listings, review extracted requirements, flag duplicate or contradictory postings, and draft clearer descriptions. Show a diff and require explicit approval to publish. Use aggregate zero-result searches to identify missing synonyms. Exclude automated candidate ranking, rejection and hiring decisions from scope.

## 4. Architecture and ownership

Start with one modular FastAPI application and a separate Python worker. Keep one database and one release pipeline until load tests justify splitting services.

| Component | Proposed implementation | Responsibility |
| --- | --- | --- |
| Web | Next.js, TypeScript, Tailwind CSS | Server-rendered listings, responsive forms, accessible comparison and streaming help |
| API | FastAPI, Pydantic, SQLAlchemy, Alembic | Validation, permissions, business rules, OpenAPI client contract |
| Data | PostgreSQL, full-text indexes, pgvector | Opportunities, rules, profiles, source versions, retrieval |
| Background jobs | Redis and Celery | Imports, document processing, embeddings, expiry checks and alerts |
| Files and identity | Private S3-compatible storage, OIDC | Temporary uploads, candidate and editor access |
| AI | Python interfaces for generation and embeddings | Structured output, model routing, timeouts, prompt versions, usage limits |
| Operations | Docker Compose, CI, OpenTelemetry | Local setup, migrations, tests, latency and cost monitoring |

Use a deterministic test provider in CI and an approved model endpoint for live AI evaluation. Keep provider credentials server-side. Embed only changed content, cache public results by source version, and cap generation per session. Keep the main search response independent of generated explanations.

### Data and integration contracts

- **Catalog** stores opportunity ID, external ID, type, region, skills, location, dates, status, source URL, last verification time and version. Separate campaign rules and source passages reference that version.
- **Candidate** stores consent records, confirmed profile facts, saved opportunities and checklist events. Isolate documents and private facts by owner. Keep a separate publication audit log.
- **Adapters** expose catalog import, official destination and optional verified status. Start with fixtures. Later use approved feeds, destination allowlists and authenticated status integrations where available. Never collect third-party passwords.
- **Sync** upserts by source and external ID. Validate records before publishing, quarantine conflicts, expire closed items and alert owners on stale feeds. Recheck availability at handoff. Disable stale actions and show the source when freshness cannot be verified.

| API under /api/v1 | Contract |
| --- | --- |
| POST /search, GET /opportunities/{id} | Interpreted filters, paginated results, evidence and source version |
| POST /drives/{id}/check | Criterion outcomes and next steps, no persistent profile required |
| POST /documents, GET /documents/{id}, DELETE /documents/{id} | Asynchronous extraction, owner-only review and removal |
| PUT /me/profile, PUT /me/saved/{id} | Confirmed facts and idempotent saves |
| POST /compare, POST /assistant | Evidence-based comparison and cited answers |
| GET /opportunities/{id}/handoff | Verified destination or simulated instructions, no submission |
| POST /admin/imports, POST /admin/opportunities/{id}/publish | Editor review and audited publication |

## 5. Delivery sequence

Indicative estimates assume two full-stack engineers, one AI/backend engineer and part-time design, QA and content support. Re-estimate after discovery. External approvals and production integrations have separate lead times.

| Phase | Time | Deliverable and exit test |
| --- | --- | --- |
| Discovery | Week 1 | Interview candidates across all three paths and a hiring operations owner. Prototype mobile journeys, confirm data ownership, define relevance judgments and baseline task times. |
| Working demo | Weeks 2–3 | Seed catalog, ship search, details, filters, drive checklist and simulated handoff. Demonstrate both graduate and experienced journeys with AI disabled. |
| Intelligent discovery | Weeks 4–5 | Add intent parsing, hybrid retrieval, explanations and comparison. Pass relevance and constraint tests before enabling by default. |
| Private pilot | Weeks 6–7 | Add sign-in, consent, résumé review, saved roles, preparation and cited help. Pass deletion, access isolation and unsupported-answer tests. |
| Operational pilot | Weeks 8–9 | Add editor review, feed monitoring and audit history. Run mobile usability, accessibility, load and recovery tests. Use synthetic data until approved for real users. |
| Production | Approval dependent | Validate official integrations, retention, incident ownership and peak capacity. Release gradually with feature flags and a tested rollback. |

Defer multilingual rollout, proactive alerts, verified status sync and new regions until content owners, translations, consent and integration contracts are ready. Prioritize languages using pilot demand.

## 6. Pilot gates and measurement

These are proposed acceptance targets. Record the baseline before tuning and keep a separate held-out test set.

| Question | Test and proposed gate |
| --- | --- |
| Can visitors finish? | At least 8 of 10 usability participants find a suitable opportunity and identify the correct next step within three minutes. Report by journey. |
| Does AI improve search? | On 100 judged queries, improve top-five ranking quality (nDCG@5) by 10% relative to keyword search. Require zero explicit constraint violations and perfect exact-ID retrieval on fixtures. |
| Are answers trustworthy? | Review 100 questions including expired drives, conflicts and unanswerable cases. Require at least 95% supported answers on answerable cases, no invented dates or statuses, and abstention on all unsupported critical questions. |
| Is extraction useful? | On 30 synthetic résumés, target 95% precision for extracted skills. Track recall and correction rate. Require evidence for every suggestion and confirmation before saving. |
| Does the portal remain usable? | Target p95 under 500 ms for standard search at 50 requests/second on 10,000 synthetic listings. Test model outages, worker retries and slow mobile connections. Size production separately. |
| Is access equitable? | Test keyboard and screen-reader journeys against WCAG 2.2 AA. Compare equivalent synthetic profiles with changed names and career breaks. Investigate any ranking differences before release. |

Instrument search, zero results, detail opens, saves, corrections, help escalation and handoffs without raw query or résumé content. Track model cost per successful discovery and time to first useful result. Measure completed applications only with verified downstream evidence.

### Non-negotiable pilot controls

- Obtain consent before processing private documents. Default to deleting originals after extraction and enforce a 24-hour cleanup for abandoned uploads. Verify deletion across derived records. Confirm production retention and provider terms before using real data.
- Treat documents and retrieved text as untrusted data. Restrict assistant tools to read-only operations, validate outputs, and test malicious embedded instructions. Keep publishing and application actions outside model control.
- Test owner isolation, role permissions, file size and type limits, rate limits, redacted logs and recovery from failed imports. Assign an owner for stale content and a switch to disable each AI feature independently.

## 7. First implementation backlog

1. Create apps/web, services/api, services/worker, fixtures and evals. Add Compose, environment template, health checks, migrations and CI.
2. Seed 50 fictional roles and four drives, including expired records, missing schedules and duplicate IDs. Add a source registry and deterministic date fixtures.
3. Build the keyword baseline and detail API with tests for expiry, exact IDs, pagination and exclusions. Capture 20 example queries before tuning.
4. Ship mobile search, filters, opportunity details and local saves. Preserve state when navigating back.
5. Implement campaign checks and simulated handoff. Test that registration and application remain separate and no external submission occurs.
6. Add the first AI experiment behind a flag. Parse the Pune/Hyderabad query into editable filters and compare results with the baseline. Show the fallback by disabling the provider during the demo.

**First demo sign-off** requires a fresh local startup, passing API and browser tests, both core journeys on mobile, clear prototype labeling and a recorded comparison of AI-assisted and standard search.
