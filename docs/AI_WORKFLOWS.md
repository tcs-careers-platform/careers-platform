# Optional AI workflows for TCS Careers 2.0

[Return to the implementation plan](IMPLEMENTATION_PLAN_V2.md)

**Priorities** reflect proposed testing order. Pilot means evaluate in the controlled pilot. Later means a separate experiment after measuring demand. A candidate can complete every required task without a model, upload, microphone or chat. No login is needed for public help.

## 1. Candidate discovery and preparation

| ID | When assistance helps | Input → suggested output | Control or fallback | Timing |
| --- | --- | --- | --- | --- |
| C01 | Search in ordinary language | Query → editable filters for skills, experience, location and exclusions | Confirm ambiguities. Keep keyword and ID search. | Pilot |
| C02 | Discover related job titles | Query and approved taxonomy → semantic job results merged with lexical matches | Apply hard constraints in SQL. Offer exact search. | Pilot |
| C03 | Recover from zero results | Empty query results → synonym or nearby role suggestions | Show actual result counts before relaxing a filter. | Later |
| C04 | Navigate career paths | Declared interests and projects → possible job families with example openings | Browse the full category tree. No inferred personality. | Later |
| C05 | Understand a posting | Published description → plain-language summary, terms and responsibilities | Link every summary to the original section. | Pilot |
| C06 | Compare roles | Selected listings → differences in skills, location, schedules and growth themes | Show the raw field comparison and missing values. | Pilot |
| C07 | Build a profile | Approved résumé text → editable facts with evidence spans | Confirm individually or enter manually. | Pilot |
| C08 | Read scans | Opted-in image pages → text with uncertain regions marked | Review against source or type manually. | Later |
| C09 | Improve profile clarity | Selected project wording → clearer bullet drafts | Preserve dates, numbers and scope. Require an edit preview. | Later |
| C10 | Explain a match | Confirmed profile and listing → supported overlap and unknowns | Display requirements side by side. Never predict selection. | Pilot |
| C11 | Explore transferable skills | Selected experience → adjacent skills and roles to investigate | Candidate confirms any new skill explicitly. | Later |
| C12 | Prepare for a transition | Candidate-selected gap → short practice plan with approved learning links | Offer curated learning paths. | Later |
| C13 | Understand a drive | Published rules and deterministic check → explanation and next steps | Show criterion table. Escalate conflicting rules. | Pilot |
| C14 | Complete an application | Confirmed profile and form labels → proposed field mapping and missing information | Preview every change. Exact field reuse works without AI. | Later |
| C15 | Draft a statement | Candidate-selected facts and prompt → editable response outline | No invented achievements. User writes and submits. | Later |
| C16 | Get contextual help | Question and current page → answer from dated approved passages | Cite sources, abstain when unsupported and link support. | Pilot |
| C17 | Understand the next task | Authorized checklist and question → relevant instruction card | Render status and dates directly from records. | Later |
| C18 | Practice interviewing | Selected role and private answers → practice questions and evidence-based coaching | Text mode and static question bank. Private and unscored. | Later |
| C19 | Practice by voice | Explicitly recorded answer → editable transcript and optional playback | Text alternative, no voice or emotion assessment. | Later |
| C20 | Understand an offer | Candidate-selected clause and glossary → plain-language explanation | Show original wording and route questions to HR. No advice on acceptance. | Later |
| C21 | Personalize alerts | Saved preferences and new jobs → grouped digest with reasons | Standard saved searches, chosen frequency and unsubscribe. | Later |
| C22 | Get language help | Public page or support question → translated draft with glossary terms | Show original. Use reviewed translations for binding content. | Later |
| C23 | Report suspicious contact | Redacted message → highlighted requests for payment and official reporting steps | Always display official guidance. Never certify a message as genuine. | Later |
| C24 | Prepare for day one | Approved induction material and assigned tasks → personalized FAQ and checklist explanations | Authoritative task list and named coordinator remain visible. | Later |

## 2. Recruiter, manager and interviewer assistance

| ID | When assistance helps | Input → suggested output | Control or fallback | Timing |
| --- | --- | --- | --- | --- |
| R01 | Open a requisition | Approved intake notes → structured role draft and unresolved questions | Manager confirms scope, seats and budget manually. | Pilot |
| R02 | Write a listing | Approved role facts → accessible job description draft | Compare changes to template. Human publication only. | Pilot |
| R03 | Check listing quality | Draft → jargon, contradictions and potentially exclusionary wording with suggested edits | Editor reviews against an approved checklist. | Pilot |
| R04 | Normalize skills | Job description → proposed skill aliases and required/preferred split | Taxonomy owner approves new mappings. | Later |
| R05 | Detect duplicate postings | Role text and IDs → possible duplicates with differences | No automatic merge. Keep exact ID checks. | Later |
| R06 | Plan a hiring drive | Approved campaign brief → checklist, draft FAQ and missing-policy questions | Owner configures actual dates, criteria and capacity. | Later |
| R07 | Read a submitted application | Authorized snapshot → factual project and employment summary with source links | Show original alongside. No candidate rank, score or verdict. | Pilot |
| R08 | Clarify missing evidence | Submitted fields and explicit requirements → neutral clarification questions | Recruiter checks the file first. No negative inference. | Later |
| R09 | Prepare interviews | Job competencies and rubric → consistent question bank with follow-ups | Panel approves questions. Use a common core per role. | Pilot |
| R10 | Prepare a panel packet | Authorized application excerpts and interview focus → concise agenda | Exclude protected and unrelated information. Use standard packet on failure. | Later |
| R11 | Organize interview notes | Interviewer's own notes → rubric headings and evidence references | Interviewer edits and submits. Never generate ratings. | Later |
| R12 | Prepare a debrief | Submitted feedback after access unlock → attributed agreements and differences | Preserve dissent and originals. Humans decide and record reasons. | Later |
| R13 | Draft correspondence | Selected approved event and template → personalized draft | Lock dates, names, links and outcomes. Preview before sending. | Pilot |
| R14 | Understand a long thread | Authorized messages → commitments, unanswered questions and references | Open original thread. Never change a due date from extracted text. | Later |
| R15 | Coordinate scheduling | Candidate reply → suggested availability and time zone | Confirm ambiguous dates. Calendar service rechecks slots. | Later |
| R16 | Prepare a handover | Assigned open tasks → case digest for an authorized delegate | Validate assignment and expiry first. Standard queue remains available. | Later |
| R17 | Review offer wording | Approved terms and draft → mismatched clauses or missing sections | Deterministic amount and version checks remain mandatory. HR approves. | Later |
| R18 | Prepare outreach | Approved campaign and role → copy variants for opted-in recipients | Recruiter selects audience and approves sends. No inferred personal targeting. | Later |
| R19 | Plan interviewer capacity | Aggregated queue, historic stage duration and availability → demand ranges | Show assumptions and compare to calendar capacity. No individual predictions. | Later |
| R20 | Prepare onboarding support | Approved joining instructions → role-specific welcome draft and FAQ | HR reviews. Task ownership stays in the workflow engine. | Later |

## 3. Administration, content and operations

| ID | When assistance helps | Input → suggested output | Control or fallback | Timing |
| --- | --- | --- | --- | --- |
| A01 | Route support tickets | Redacted request → topic and proposed team | Candidate can select a queue. Urgent escalation remains available. | Pilot |
| A02 | Draft support responses | Ticket and approved articles → cited reply draft | Agent verifies and sends. Use canned replies otherwise. | Later |
| A03 | Maintain guidance | Approved source versions → changed dates, conflicts and stale answers | Content owner resolves and republishes. Expiry checks run independently. | Pilot |
| A04 | Improve search | Aggregated failed searches → synonym and content-gap proposals | Review samples with privacy filtering. Test changes before release. | Later |
| A05 | Import catalogs | Staged file headers and sample schema → mapping proposals | Validate rows and dry-run before a human commits. | Later |
| A06 | Understand funnel delays | Aggregated stage metrics → highlighted bottlenecks and possible causes to investigate | Link to source charts and display uncertainty. No personnel scoring. | Later |
| A07 | Ask analytics questions | Question → approved metric and filter selection | Use allowlisted reports with scope checks and small-group suppression. No model-authored SQL. | Later |
| A08 | Learn from feedback | Redacted voluntary survey comments → recurring themes with counts | Review anonymized samples. No individual sentiment profiling. | Later |
| A09 | Improve accessibility | Public content → alt-text and simpler copy proposals | Human review plus manual accessibility testing. | Later |
| A10 | Assist incident triage | Redacted error categories and runbooks → likely affected journeys and checklist | On-call staff validate and execute recovery. | Later |
| A11 | Monitor model quality | Aggregated corrections and unsupported claims → drift report | Fixed thresholds and human review control rollback. | Later |
| A12 | Test workflow changes | Synthetic role and policy examples → proposed boundary cases and multilingual fixtures | Engineers verify expected outcomes before adding tests. | Later |

## 4. How the first workflows run

**Search example.** A visitor enters “Python roles in Pune or Hyderabad, three years of experience, no night shifts.” Parse into validated fields, keeping both cities as alternatives. Resolve job IDs before calling a model. Apply location, experience and shift constraints, then combine full-text and semantic results. Keep unverified schedules separate. If interpretation fails, keep the original text visible and offer manual filters. Do not imply exclusions were enforced until confirmed.

**Résumé example.** A candidate opts in to extraction. Scan the file, parse in isolation, remove unnecessary identifiers and extract each value with a document version and source offsets. Validate dates and overlapping intervals in Python. Present uncertain fields for correction. Save only accepted facts. Share only the chosen submitted snapshot with assigned staff. Discard temporary copies according to the retention policy.

**Policy example.** A graduate asks whether registration completes the process. Retrieve current approved passages for their region, program and cohort. Render the exact recorded stage separately. Cite each policy step and show the next available action. If the campaign is missing or two sources conflict, provide the official route and create a content review task without exposing the candidate's question.

**Recruiter example.** An assigned recruiter opens a submitted application. Retrieve only the permitted snapshot. Return factual bullets with evidence anchors. Drop any unsupported bullet and display the original. Keep user corrections attached to that version only. The model cannot change stage, send a message or write a hiring recommendation.

## 5. Shared controls and evaluation

1. Each workflow declares its permitted inputs, user scope, output schema, prompt version, timeout, retention, cost ceiling and non-AI fallback. Check permission before retrieval and again before displaying cached results. Keep private outputs isolated by user, record version and purpose.
2. Treat retrieved text as data. Use read-only tools with fixed contracts. Validate citations, field values and links server-side. Escape rendered output. Reject unsupported commands, invented credentials, fabricated facts and unapproved destinations.
3. Avoid automated screening, inferred demographics, personality or emotion analysis, facial or voice scoring, candidate rankings, predicted acceptance or attrition, compensation recommendations and automatic decisions. Never use private coaching, support or accommodation records for hiring.
4. Run normal forms and search independently. Cancel slow optional calls, provide visible fallback, cap retries and rate-limit by workflow. Log model version, latency, cost, validation outcome and user edits without raw private content. Disable each feature independently.
5. Before enabling a workflow, compare task time, error rate and completion against the non-AI flow. Proposed value gate is a 15% reduction in median task time or a 10% relative improvement in task success with no increase in critical errors. Include keyboard, mobile and low-bandwidth trials. Retire features that add friction.
6. Use held-out fixtures for model changes. Start with 100 judged searches, 100 policy questions, 30 synthetic résumés and 30 application summaries. Require perfect exact-ID retrieval, zero explicit constraint violations, at least 95% precision on extracted skills, and no unsupported critical dates, statuses or hiring claims in the test set. Test expired policies, missing evidence, altered names, career breaks, malicious document text, cross-team access and model outages.
7. Require approved provider retention, processing location and data-use terms before sending private inputs. Compare candidate-visible quality and recruiter effort after launch. Roll back on unauthorized disclosures, critical fabrications or regression in completion.
