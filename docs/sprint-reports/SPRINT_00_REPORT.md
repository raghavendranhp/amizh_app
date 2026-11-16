# Sprint 00 — Architecture and Design Foundation

**Closure review** — 16 November 2026  
**Status** — PARTIALLY_COMPLETED

## Approved

- ADR-012 and CHG-002: same-origin Next.js sessions with Secure, HttpOnly cookies and independent FastAPI Bearer verification, active-state, role and object checks.
- ADR-013: frozen exam content and server deadlines, exact scoring, idempotent submission, late-answer rejection, continuation through ordinary entitlement changes and audited security invalidation.
- ADR-014: teachers manage authored or assigned resources and have limited student visibility within assigned series. Publication, unpublication and result release remain Super Admin responsibilities.
- CHG-001: catalog and enrollment before attempts, a manually curated controlled pilot before payments, and OCR/AI expansion after the core exam flow. Existing sprint order satisfies the decision.

## Contract consistency and readiness

Architecture, API, permissions, schema and security agree on the session and authorization split. CHG-003 records the invalidation endpoint, revision-scoped release, and clarifications for retry and scope. Enrollment, payment, attempts and materials share one grant model. Active exam continuation has its own approved eligibility rule. Courses stay Coming Soon with no active course migrations in V1.

Sprint 01 has a documented scaffold, auth provider, verified-subject identity mapping and provisioning flow, role checks, profile and staff routes, admin bootstrap, migrations, CI, local setup and shell acceptance requirements. There is no remaining design decision blocking its technical scope. Actual provider credentials, signing configuration and application tests will be verified in that sprint. Under the current dependency, Sprint 01 is not cleared to start while Sprint 00 visual acceptance remains open. Sprint 01 was not started.

## Brand and visual review

Source review verified the exact English and Tamil mottos, teal and neutral design tokens aligned with the documented brand, Tamil language tagging, sample exam data and three role shells. The static mockup includes sample cards, status, table and form treatments. The approved production logo remains pending and the mockup shows the academy name in text.

The in-app browser open and browser availability check both timed out during service initialization. Earlier attempts were blocked by loopback access, headless rendering and Windows browser URL detection. No render was observed in this closure review. At 1440, 768 and 390 px, all three shells still require visual verification of hierarchy, spacing, typography, Tamil glyph shaping/readability, overflow, touch targets and card, form, table and status treatments. This stays a Sprint 00 acceptance blocker (option A). The earlier separate architecture document is still unavailable and can be reconciled if supplied.

## Verification and scope

Checked document links, recorded statuses, sprint dependency order, the immutable initial plan checksum, prototype JavaScript syntax and exact UTF-8 brand strings. No runtime pages, backend code, API endpoints or migrations were created. Runtime checks belong to the introducing sprint. The report supersedes the earlier Sprint 00 approval status.

## Sprint 01 carry-forward

[CHG-004](../CHANGES.md#change-id-chg-004) authorized Sprint 01 to begin and made the outstanding visual verification a mandatory runtime acceptance gate. Sprint 00 remains PARTIALLY_COMPLETED until Sprint 01 records the browser evidence. See the [Sprint 01 report](SPRINT_01_REPORT.md).
