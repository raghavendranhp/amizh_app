# AMIZH Academy sprint plan

Baseline proposed for approval on 16 November 2026. All sprints begin at `NOT_STARTED`. Preserve the initial file after review and record status or plan changes in the current file. This plan maps the [master TNPSC specification](../platform/tnpsc-test-series-specification.md) and [brand identity](../brand/core-identity.md) to independently reviewable increments.

## Repository baseline

The inspected workspace contains two READMEs, the master product specification and the brand identity. It has no application code, migrations, dependency manifests, Git metadata or separate master architecture document. The stack is proposed, not installed or verified. Sprint 00 reconciles any separately maintained architecture before approving the implementation contracts.

## Milestones and dependencies

- Controlled TNPSC pilot after Sprint 07. Authorized staff grant access. Students take a manually curated test and see released results.
- First usable paid MVP after Sprint 09. Sprint 08 adds sandbox-verified checkout. Sprint 09 gates live rollout on hosting, operations and release evidence.
- Full test-series V1 after Sprint 14. Courses remain Coming Soon. Sprint 00 designs Course → Module → Chapter → Content Item interfaces for VIDEO, PDF, LINK, ASSIGNMENT, ASSESSMENT and TEXT. Video is an external link. Course assessments reuse the Question Bank and Test Engine, separate from commercial series.
- Critical path is 00 → 01 → 02 → 03 → 04 → 05 → 06 → 07 → 08 → 09. The materials and import path is 09 → 10 → 11 → 12. Staff operations then depend on released analytics, payment events and import history.
- Routes below are proposed API contracts. Application routes use `/api/v1` unless noted. File paths are expected locations. Full documentation coverage follows the master specification §37.

## Workflow and review gates

1. Read the current plan, ADRs, stack and relevant contracts, inspect existing code and confirm dependencies. Start only the sprint explicitly authorized.
2. Implement backend and migrations for that sprint. Validate PostgreSQL constraints, authorization, ownership, error safety and idempotency where relevant. Keep routes transport-focused and business logic in services.
3. For frontend work, build each important page using realistic mock TNPSC data. Run the app and visually inspect desktop (about 1440 px), tablet (768 px) and mobile (390 px). Verify Tamil Unicode, navigation, typography, spacing, overflow, tables, forms, dialogs and dropdowns as applicable. Check loading, empty, error and validation states plus keyboard access, visible focus, semantic labels and contrast. Fix issues before attaching the real API, then repeat critical journeys against integrated data.
4. Run sprint-appropriate backend and frontend tests, lint, TypeScript checks and production builds. Test migrations on a clean database and a prior schema when applicable. Record outcomes and UI inspection evidence. A sprint with failing required checks cannot be completed.
5. Update docs and current status. Allowed values: NOT_STARTED, IN_PROGRESS, BLOCKED, COMPLETED, PARTIALLY_COMPLETED. Record meaningful deviations in [CHANGES.md](CHANGES.md), [DECISIONS.md](DECISIONS.md) and [TECH_STACK.md](TECH_STACK.md) as applicable.
6. Write a report using the [sprint report guide](sprint-reports/README.md). Stop and wait for the next explicit sprint instruction.

## Cross-sprint risk controls

| Risk | Gate |
| --- | --- |
| Identity and authorization | 01 verifies local account/role enforcement, 03–08 add ownership and entitlement checks, 09 reviews end-to-end boundaries. |
| Exam reliability and result privacy | 04 freezes published versions, 06 verifies concurrency and expiry, 07 verifies embargoes, 09 exercises peak exam traffic. |
| Payment integrity | 05 defines shared entitlement, 08 validates signed and idempotent lifecycle, 09 rehearses reconciliation and recovery. |
| Analytics accuracy | 07 validates student metrics, result release and denominators, 13 verifies scoped staff aggregates. |
| Tamil, uploads and AI | Tamil browser and UTF-8 checks each relevant sprint; 11–12 verify format detection, bounded processing and teacher review. |
| Deployment and operations | CI from 01, staging/restore/load gate in 09, full regression in 14. Size traffic tests for realistic simultaneous exam starts and autosaves rather than registered users alone. |

## Sprint 00 – Architecture and Design Foundation

**Status** `PARTIALLY_COMPLETED`

- **Goal** — Confirm the system contracts and launch scope before scaffolding.
- **Business purpose** — Give each sprint a reviewable contract and avoid rework on access, scoring and payments.
- **Features included** — Architecture, schema and Mermaid ERD, role matrix, API contracts, course interfaces, brand review and release gates.
- **Backend work** — Define module boundaries, ownership checks, transaction boundaries and the audit contract.
- **Frontend work** — Review the shared design system and mock navigation for all three roles.
- **Database changes** — Specify entities, keys, state transitions and migration order.
- **APIs required** — Specify versioned routes, errors, auth and idempotency in the API design.
- **UI/UX pages** — Navigation and component mockups for student, teacher and admin.
- **AI/OCR work** — Define fixtures, format routing and provider abstraction.
- **Security considerations** — Review trust boundaries, privacy, secrets, uploads and abuse cases.
- **Tests required** — Review route-to-role coverage, schema invariants, failure scenarios and Tamil samples.
- **Dependencies** — None. Reconcile a separately maintained master architecture if supplied.
- **Deliverables** — Architecture, database, API, permissions, security, test strategy and future courses documents plus approved design system.
- **Definition of Done** — Contracts reviewed, launch gates defined and conflicting assumptions resolved.
- **Risks** — Separate architecture unavailable, unresolved provider or business rules.
- **Expected files/modules** — docs/01–13 planning documents, docs/DESIGN_SYSTEM.md.

**Sprint review** — [Sprint 00 report](sprint-reports/SPRINT_00_REPORT.md). Architecture decisions and sequencing are accepted. See [CHG-001](CHANGES.md#change-id-chg-001), [CHG-002](CHANGES.md#change-id-chg-002), and [CHG-003](CHANGES.md#change-id-chg-003) for the approved sequence, session boundary and contract clarifications. Runtime visual verification carried to Sprint 01 as a mandatory acceptance gate under [CHG-004](CHANGES.md#change-id-chg-004). Sprint 00 stays partially completed until that evidence is recorded.

## Sprint 01 – Platform Foundation and Identity

**Status** `PARTIALLY_COMPLETED`

- **Goal** — Run the modular app locally with secure role-aware access.
- **Business purpose** — Give students and staff reliable account entry and controlled access.
- **Features included** — App scaffold, student registration, login/logout, profile, teacher provisioning and deactivation, basic audit.
- **Backend work** — Auth adapter, users, roles, auth dependencies, audit writer, health and CI checks.
- **Frontend work** — Shared shell and navigation by role, auth forms and protected layouts.
- **Database changes** — Users with unique external auth ID; constrained roles and active state; indexed audit entries.
- **APIs required** — GET /health and /ready; GET /auth/me; GET/PATCH /users/me; admin GET /users, POST /users/teachers and PATCH /users/{id}/status; provider auth flows via the accepted same-origin web boundary.
- **UI/UX pages** — Sign in, register, verify/recover account, profile, staff account management and role landing shells.
- **AI/OCR work** — None.
- **Security considerations** — Verify token issuer, audience, expiry and signature; enforce local role and active state; guard staff provisioning, avoid account enumeration and credential logging.
- **Tests required** — Auth lifecycle, deactivation, role and ownership denial, session expiry, migration smoke, CI build.
- **Dependencies** — 00.
- **Deliverables** — Runnable Compose stack, environment example, migrations, CI, bootstrap instructions.
- **Definition of Done** — Fresh checkout runs, student registration and backend role enforcement pass, CI checks and migrations pass, and the carried-forward runtime visual review covers Sign In, Registration, Student, Teacher and Super Admin shells, Profile and Staff/User Management at 1440, 768 and 390 px. Verify Tamil rendering and responsive component states. Record evidence in [the Sprint 01 report](sprint-reports/SPRINT_01_REPORT.md).
- **Risks** — Provider configuration, cross-origin sessions and admin bootstrap.
- **Expected files/modules** — frontend/app, backend/app/{auth,users,roles,audit}, backend/alembic, docker, scripts, .github/workflows.

**Verification recovery** — [Sprint 01 report](sprint-reports/SPRINT_01_REPORT.md) and [verification runner](../scripts/verify-sprint-01.ps1). Locked dependencies, PostgreSQL execution, provider testing and runtime visual verification remain open. The local checkout recheck still could not access Git metadata or the required runtime tools.

## Sprint 02 – TNPSC Syllabus

**Status** `NOT_STARTED`

- **Goal** — Manage the five-level TNPSC syllabus.
- **Business purpose** — Give questions, materials and analytics a consistent taxonomy.
- **Features included** — Exam, subject, unit, chapter, topic, search and archive.
- **Backend work** — Syllabus CRUD, hierarchical reads and Tamil label validation.
- **Frontend work** — Shared hierarchy picker and admin CRUD.
- **Database changes** — Five linked tables; sibling uniqueness, parent indexes and archive rules.
- **APIs required** — GET /syllabus/tree; GET/POST/PATCH /syllabus/{level} resources.
- **UI/UX pages** — Exam, Subject, Unit, Chapter and Topic screens.
- **AI/OCR work** — None.
- **Security considerations** — Admin writes; authorized teacher reads; prevent invalid reparenting and destructive cascades.
- **Tests required** — CRUD, Tamil round trips, duplicate siblings, invalid parent and unauthorized writes.
- **Dependencies** — 01.
- **Deliverables** — Syllabus management and Group IV fixtures.
- **Definition of Done** — Create and retrieve the full hierarchy; constraints hold and UI review passed.
- **Risks** — Inconsistent taxonomy and taxonomy edits after content use.
- **Expected files/modules** — backend/app/syllabus, backend/alembic, frontend/app/admin/syllabus.

## Sprint 03 – Manual Question Bank

**Status** `NOT_STARTED`

- **Goal** — Author and curate single-choice MCQs.
- **Business purpose** — Give teachers a usable question bank independently of AI imports.
- **Features included** — Author, preview, filter, tag, review, approve, publish and archive questions.
- **Backend work** — Question CRUD, revisioning, validation and audit.
- **Frontend work** — Question editor, preview and list using syllabus selectors.
- **Database changes** — Questions, revisions, ordered options, topic tags and indexes for scope and filters.
- **APIs required** — GET/POST /questions; GET/PATCH /questions/{id}; POST /questions/{id}/transitions.
- **UI/UX pages** — Teacher question list, editor and preview; admin question review.
- **AI/OCR work** — None.
- **Security considerations** — Teacher ownership or explicit scope; server-enforced lifecycle; answer keys in privileged responses only.
- **Tests required** — CRUD, Tamil, exactly four options and one answer, transitions, ownership and revision stability.
- **Dependencies** — 01–02.
- **Deliverables** — Usable curated Tamil and English question bank.
- **Definition of Done** — Teacher can preview and submit a valid MCQ and an authorized reviewer can publish it; audit verified.
- **Risks** — Ambiguous topic mapping and answer changes after use.
- **Expected files/modules** — backend/app/questions, backend/alembic, frontend/app/{teacher,admin}/questions.

## Sprint 04 – Test and Series Authoring

**Status** `NOT_STARTED`

- **Goal** — Publish scheduled series built from curated questions.
- **Business purpose** — Allow staff to assemble chapter, unit, combined and full mock tests.
- **Features included** — Test series, test assembly, schedules, marking, attempt limits, result release and publication.
- **Backend work** — Test and test_series services, validation, immutable published revisions and audit.
- **Frontend work** — Series editor, test builder, question picker, preview and publication controls.
- **Database changes** — Test series, tests, test revisions and ordered question-revision links.
- **APIs required** — GET/POST /test-series and /tests; GET/PATCH by ID; POST publish/unpublish actions.
- **UI/UX pages** — Staff test and series lists, editors, previews and publishing.
- **AI/OCR work** — None.
- **Security considerations** — Enforce author scope and admin publication; keep draft and answer key endpoints away from students.
- **Tests required** — Schedule and marks validation, unpublished content, frozen revision integrity and role checks.
- **Dependencies** — 03.
- **Deliverables** — Published TNPSC Group IV series with sample exams.
- **Definition of Done** — Published tests keep stable question revisions and scoring configuration; publication permissions verified.
- **Risks** — Post-publication edits and availability window ambiguity.
- **Expected files/modules** — backend/app/{tests,test_series}, backend/alembic, frontend/app/{teacher,admin}/{tests,test-series}.

## Sprint 05 – Product Catalog and Enrollment

**Status** `NOT_STARTED`

- **Goal** — Establish reliable entitlement before exam delivery.
- **Business purpose** — Enable a controlled pilot and separate commercial products from tests.
- **Features included** — Series listing and details, validity, staff pilot grants and enrollment visibility.
- **Backend work** — Products and enrollments modules; common entitlement dependency; audit staff grants.
- **Frontend work** — Student catalog and enrolled series; admin product and enrollment screens.
- **Database changes** — Products, test-series association, enrollments with validity and grant provenance; indexes and constraints.
- **APIs required** — GET /products; GET /products/{id}; GET /enrollments/me; admin product and pilot-grant routes.
- **UI/UX pages** — Test Series catalog/details, enrolled view, product and enrollment management.
- **AI/OCR work** — None.
- **Security considerations** — Admin-only grants; validate effective time, revoke access, use server-calculated validity.
- **Tests required** — Grant lifecycle, duplicate grants, entitlement expiry, cross-user denial and series isolation.
- **Dependencies** — 01, 04.
- **Deliverables** — Pilot enrollment and shared entitlement check.
- **Definition of Done** — Granted students get access for the correct series and dates; unauthorized users are rejected.
- **Risks** — Ambiguous validity policy and duplicate grants from future payments.
- **Expected files/modules** — backend/app/{products,enrollments}, backend/alembic, frontend/app/{student,admin}.

## Sprint 06 – Timed Test Attempt Engine

**Status** `NOT_STARTED`

- **Goal** — Run recoverable, server-timed online exams.
- **Business purpose** — Let enrolled students complete real tests despite refreshes or transient connectivity loss.
- **Features included** — Start, resume, timer, stable randomization, autosave, timeout, scoring and idempotent submission.
- **Backend work** — Transactional attempt lifecycle, server clock, expiry reconciliation and response schemas.
- **Frontend work** — My Tests and exam player, reconnect, save indicators, submit confirmation and expired state.
- **Database changes** — Attempts, snapshot ordering and question-level answers with uniqueness and concurrent-write controls.
- **APIs required** — POST /tests/{id}/attempts; GET /attempts/{id}; PUT /attempts/{id}/answers; POST /attempts/{id}/submit; Super Admin POST /attempts/{id}/invalidate with audited reason.
- **UI/UX pages** — My Tests, instructions, exam player and submission confirmation.
- **AI/OCR work** — None.
- **Security considerations** — Check entitlement at start and approved continuation policy; attempt ownership; never disclose keys; rate-limit writes.
- **Tests required** — Expiry boundaries, retry/out-of-order saves, concurrent starts/submits, negative marks, reconnect and key redaction.
- **Dependencies** — 04–05.
- **Deliverables** — Working enrolled exam flow and scoring fixtures.
- **Definition of Done** — Refresh and disconnect recover acknowledged answers; late writes rejected; duplicate submission has one terminal result.
- **Risks** — Race conditions, stale retries, clock drift and unsafe client persistence.
- **Expected files/modules** — backend/app/attempts, backend/alembic, frontend/app/student/{my-tests,attempts}.

## Sprint 07 – Results and Student Analytics

**Status** `NOT_STARTED`

- **Goal** — Show released results and actionable performance.
- **Business purpose** — Give pilot students feedback on readiness and weak areas.
- **Features included** — Release modes, answer review, topic breakdown, configured accuracy thresholds, trends, student home and Courses Coming Soon.
- **Backend work** — Results policy, student analytics queries and release event.
- **Frontend work** — Results, review, performance and student home with available/upcoming tests, Continue Test and topic metrics.
- **Database changes** — Manual release fields and aggregate query indexes; baseline SQL aggregates.
- **APIs required** — GET /attempts/{id}/result; Super Admin POST /tests/{id}/release-results with explicit revision ID; GET /analytics/me and /analytics/me/topics.
- **UI/UX pages** — Student results, answer review, performance, home, Courses Coming Soon and staff release controls.
- **AI/OCR work** — None. Topic classification is deterministic.
- **Security considerations** — Apply result-release rules to results, analytics and indirect leakage; only show own results.
- **Tests required** — All release modes, answer-key embargo, low sample sizes, thresholds and known scoring fixtures.
- **Dependencies** — 06.
- **Deliverables** — End-to-end usable controlled TNPSC pilot.
- **Definition of Done** — Student can take a test, receive released results and see validated performance trends.
- **Risks** — Misleading accuracy denominators, leakage through aggregates and inconsistent time zones.
- **Expected files/modules** — backend/app/{attempts,analytics}, backend/alembic, frontend/app/student.

## Sprint 08 – Razorpay Checkout and Reconciliation

**Status** `NOT_STARTED`

- **Goal** — Turn a valid payment into exactly one enrollment effect.
- **Business purpose** — Allow students to buy the TNPSC series without staff intervention.
- **Features included** — Checkout, pending/success/failure/refund, reconciliation and admin payment views.
- **Backend work** — Razorpay adapter, verified raw webhooks, idempotent handlers and refund policy.
- **Frontend work** — Checkout, payment status/retry, purchase history and admin payment details.
- **Database changes** — Orders, payments, webhook inbox, provider IDs and enrollment grants uniquely linked to payments.
- **APIs required** — POST /payments/orders; POST /payments/razorpay/webhook; GET /payments/{id}; GET /admin/payments.
- **UI/UX pages** — Checkout entry, pending/failure/success, payment history and admin payments.
- **AI/OCR work** — None.
- **Security considerations** — Validate signature, provider IDs, currency and amount; frontend success never grants access; redact logs.
- **Tests required** — Invalid signature, amount mismatch, duplicate/reordered events, refund, recovery and sandbox end-to-end.
- **Dependencies** — 05, 07.
- **Deliverables** — Verified paid pilot in sandbox and reconciliation instructions.
- **Definition of Done** — Verified captured payment grants entitlement once; refund and replay cases pass; public sales gated on 09.
- **Risks** — Payment state divergence, reconciliation gaps and refund access policy.
- **Expected files/modules** — backend/app/{payments,enrollments}, backend/alembic, frontend/app/{student,admin}.

## Sprint 09 – Staging and Paid MVP Readiness

**Status** `NOT_STARTED`

- **Goal** — Validate the manually curated paid product on the approved hosting stack.
- **Business purpose** — Make a small paid rollout supportable and reversible.
- **Features included** — Staging deployment, CI gates, migration/restore drills, telemetry and enrollment/test smoke.
- **Backend work** — Container deploy, configuration, operational metrics, reconciliation and incident runbooks.
- **Frontend work** — Deploy responsive web app; verify installability and network-only handling for protected exam traffic.
- **Database changes** — Apply migration chain to staging; verify restore and query indexes.
- **APIs required** — Existing MVP routes and health/readiness probes.
- **UI/UX pages** — Browser review of signup, catalog, checkout, exam and results at deployed origin.
- **AI/OCR work** — None.
- **Security considerations** — Review origin policy, secrets, PII, cache headers, authorization coverage and monitoring access.
- **Tests required** — Build, all regression tests, provider sandbox callback, restore, device checks and representative concurrent exam load.
- **Dependencies** — 07–08.
- **Deliverables** — Staging evidence, deployment runbook, paid MVP release checklist.
- **Definition of Done** — Approval gate passed with staging evidence; production use requires provider accounts and launch approval.
- **Risks** — Hosting cold starts, pooled connections, concurrency assumptions and payment/account readiness.
- **Expected files/modules** — .github/workflows, docker, backend/app/health, frontend/public, docs/11-deployment.md.

## Sprint 10 – Study Materials

**Status** `NOT_STARTED`

- **Goal** — Deliver private learning resources tied to enrollments.
- **Business purpose** — Let enrolled students access useful Tamil PDFs and images.
- **Features included** — Upload materials, syllabus tagging, list, archive and student download.
- **Backend work** — Materials service and private R2 adapter with bounded signed URLs.
- **Frontend work** — Staff upload/list and enrolled student material browser.
- **Database changes** — Material metadata, required product scope and optional syllabus links.
- **APIs required** — GET/POST /materials; PATCH /materials/{id}; POST /materials/{id}/download-link.
- **UI/UX pages** — Staff materials management and student Study Materials.
- **AI/OCR work** — None.
- **Security considerations** — Private bucket, content and size validation, product-scoped checks, short-lived links.
- **Tests required** — Unauthorized downloads, expired links, invalid file tests and Tamil names.
- **Dependencies** — 02, 05, 09.
- **Deliverables** — Enrollment-protected PDF and image library.
- **Definition of Done** — Only entitled students can obtain links; linked syllabus and archive behaviors verified.
- **Risks** — Sharing signed URLs, storage lifecycle and mistaken access from taxonomy only.
- **Expected files/modules** — backend/app/{materials,storage}, backend/alembic, frontend/app/{student,teacher,admin}/materials.

## Sprint 11 – Native Document Import and Review

**Status** `NOT_STARTED`

- **Goal** — Import questions from DOCX and text PDFs with teacher control.
- **Business purpose** — Reduce re-entry work for common worksheets.
- **Features included** — Private upload, batch status, extraction, edits and bulk review with approval to question bank.
- **Backend work** — Durable import jobs, native format routing, provider interface, normalize and validate candidates; transition retries safely.
- **Frontend work** — Teacher upload, progress, per-item review, warnings and bulk actions; admin import oversight.
- **Database changes** — Import batches, jobs, candidates and provenance links.
- **APIs required** — POST /imports; GET /imports and /imports/{id}; PATCH candidate; POST scoped review action.
- **UI/UX pages** — Upload, batch history, review workspace and admin import view.
- **AI/OCR work** — python-docx for DOCX, native PDF extraction and Gemini structured extraction for supported text.
- **Security considerations** — Restrict scope, limit size/page count, treat document instructions as untrusted, time-box jobs and prevent automatic publication.
- **Tests required** — Native fixtures, malformed structured output, retry, mixed validity, double approval and ownership.
- **Dependencies** — 03, 10.
- **Deliverables** — Native imports and review pipeline with evidence fixtures.
- **Definition of Done** — Teachers can review and approve valid questions exactly once; originals stay private and publication remains separate.
- **Risks** — Tamil PDF encoding, parser licensing, process isolation and extraction variability.
- **Expected files/modules** — backend/app/{imports,ai}, backend/alembic, frontend/app/{teacher,admin}/imports.

## Sprint 12 – Scans, Images and Handwritten Tamil

**Status** `NOT_STARTED`

- **Goal** — Extend the approved import pipeline to image-first sources.
- **Business purpose** — Support scanned and handwritten Tamil question papers with review.
- **Features included** — Scan detection, JPG/PNG, mixed PDFs, handwriting, page warnings and quality metrics.
- **Backend work** — Image normalization, OCR/vision adapter, per-page processing and usage tracking.
- **Frontend work** — Scan preview, unresolved fields, original page references and retry state.
- **Database changes** — Page provenance and provider usage metadata where required.
- **APIs required** — Extend Sprint 11 import routes and response schemas.
- **UI/UX pages** — Existing import upload and review pages with scan-specific states.
- **AI/OCR work** — Benchmark Tamil printed OCR and Gemini multimodal on a representative fixture set; route handwriting to vision.
- **Security considerations** — Bound pages/pixels, duration and spend; restrict provider-bound content; preserve teacher review.
- **Tests required** — Tamil fixtures including noisy and handwritten inputs, bad file limits, retries, budget and native routing regressions.
- **Dependencies** — 11.
- **Deliverables** — Measured extraction quality and assisted scan import.
- **Definition of Done** — Document benchmark limitations; every candidate requires teacher review and invalid candidates cannot be approved.
- **Risks** — Variable handwritten accuracy, per-page costs and provider data handling.
- **Expected files/modules** — backend/app/{imports,ai}, backend/alembic, frontend/app/{teacher,admin}/imports.

## Sprint 13 – Staff Operations, Analytics and Notifications

**Status** `NOT_STARTED`

- **Goal** — Give staff operational visibility and students timely updates.
- **Business purpose** — Reduce manual follow-up and identify teaching priorities.
- **Features included** — Teacher and admin dashboards, scoped student list, question stats, audit/settings and in-app notifications.
- **Backend work** — Teacher/admin aggregation, filters, notification events with deduplication and scheduled reminders.
- **Frontend work** — Dashboards, students, audit, settings and notifications, linked management areas.
- **Database changes** — Notification records, relevant analytics and audit indexes, validated settings.
- **APIs required** — GET /analytics/{teacher,admin}; GET /audit; GET/PATCH /settings; GET /notifications; PATCH read status.
- **UI/UX pages** — Teacher dashboard, students and analytics; admin dashboard, audit and settings; student notifications.
- **AI/OCR work** — None.
- **Security considerations** — Limit teacher visibility to authorized scope; prevent notification data leakage; restrict audit/settings.
- **Tests required** — Known aggregate fixtures, pagination, scope and isolation, duplicate notice prevention.
- **Dependencies** — 07–08, 10–12.
- **Deliverables** — Staff reporting and notifications for test publication, upcoming test, payment and result release.
- **Definition of Done** — Metrics match fixtures and all role restrictions and notification event tests pass.
- **Risks** — Scope ambiguity, expensive aggregates and incorrect completion denominator.
- **Expected files/modules** — backend/app/{analytics,notifications,audit,settings}, backend/alembic, frontend/app/{student,teacher,admin}.

## Sprint 14 – Teacher AI Tools and Full V1 Release

**Status** `NOT_STARTED`

- **Goal** — Add draft assistance and verify the complete release.
- **Business purpose** — Give teachers optional content assistance and close operational gaps before wider rollout.
- **Features included** — Generate questions, options, explanations and similar questions; classify topic and difficulty; full regression and launch review.
- **Backend work** — Extend LLM service, usage telemetry and quotas; finalize release runbooks and load checks.
- **Frontend work** — Teacher AI workspace and preview/apply workflow; final role-based navigation review.
- **Database changes** — Extend AI usage records only if needed after schema review.
- **APIs required** — POST /ai/generations and scoped status/result route; health and existing endpoints.
- **UI/UX pages** — Teacher AI Tools, draft preview and final review of all V1 pages.
- **AI/OCR work** — Gemini through provider interface; typed outputs, deadlines and bounded retries.
- **Security considerations** — Teacher-only and rate-limited; content reviewed before publishing; sensitive data and keys excluded from logs.
- **Tests required** — Provider fault injection, quota checks, no auto-publish, full role journeys, restoration and concurrency checks.
- **Dependencies** — 09, 12–13.
- **Deliverables** — Full test-series V1 and release evidence; course design ready for a separate initiative.
- **Definition of Done** — Full suite, build, migrations, monitored staging, browser checks and documented rollout approval all complete.
- **Risks** — Unreliable AI suggestions, budget spikes and operational readiness.
- **Expected files/modules** — backend/app/ai, frontend/app/teacher/ai-tools, .github/workflows, docs/sprint-reports.
