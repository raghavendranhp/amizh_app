# Change control

The initial plan is the historical baseline. Preserve it after approval. Update the current plan and log meaningful changes to architecture, scope, ordering, schema, APIs, libraries, deployment, security, cost or workflow before implementing them. Update the decision log for architecture changes and the technology inventory for stack changes. Identify affected future sprints. Routine fixes, formatting, renames and trivial refactors are excluded.

## Change ID: CHG-001

**Date** — 16 November 2026  
**Sprint** — Baseline proposal for Sprint 00

### Original Plan

Master specification §38 places document import before test authoring, products and enrollments after the attempt engine, and most deployment work in the final phase.

### Changed Plan

Create the product and enrollment boundary before the attempt engine. Validate the manually curated paid path in staging before expanding staff content tooling. Split native parsing and review from scan and handwriting support. Keep full-release hardening as a later gate.

### Reason for Change

The attempt engine can enforce the real entitlement contract from its first release. Manual authoring provides a usable test-series pilot while import accuracy and processing cost are measured separately.

### Impact

| Area | Impact |
| --- | --- |
| Frontend | Student test-taking and checkout arrive ahead of teacher imports. |
| Backend | Entitlements are reusable by attempts, payments and materials. |
| Database | Product and enrollment migrations precede attempts; payment adds provider linkage later. |
| APIs | Pilot entitlement is available before attempts; checkout augments the same model. |
| Deployment | Staging, restore and load evidence gate paid release in Sprint 09. |
| Security | Access controls are exercised early; upload isolation and content review remain mandatory in 10–12. |
| Cost | Initial rollout can run without AI processing spend. |
| Future sprints | 04–09 prioritize the exam and payment path; 10–14 retain the original V1 features. |

### Technologies / Tools Affected

Existing stack choices are retained. Razorpay is integrated after staff-granted pilot access, and Gemini enters on the import path.

### Decision Status

ACCEPTED

## Template for subsequent entries

Use a new CHG identifier, date and sprint. Record Original Plan, Changed Plan, Reason for Change, Impact on frontend/backend/database/APIs/deployment/security/cost/future sprints, Technologies / Tools Affected (original and replacement), and one Decision Status from PROPOSED, ACCEPTED, IMPLEMENTED or REVERTED.

## Change ID: CHG-002

**Date** — 16 November 2026  
**Sprint** — 00

### Original Plan

Sprint 01 defined provider sessions and backend authorization, with browser transport left open.

### Changed Plan

The design selects a same-origin Next.js server boundary for browser sessions. FastAPI still independently verifies provider Bearer tokens and owns local authorization. Native clients retain the versioned REST contract.

### Reason for Change

Keep browser session handling at one origin while retaining independently authorized APIs and limiting browser exposure of provider credentials.

### Impact

| Area | Impact |
| --- | --- |
| Frontend | Next.js owns web session transport and forwards permitted business requests. |
| Backend | FastAPI retains all token validation and resource policies. |
| Database | No change. |
| APIs | Web transport boundary added; business routes remain versioned. |
| Deployment | Vercel runtime needs provider and API configuration. |
| Security | Cookie-authenticated writes require origin/CSRF enforcement; validate authenticated cache behavior. |
| Cost | No additional vendor. Measure Next.js function usage in staging. |
| Future sprints | Sprint 01 implements sessions, Sprint 09 verifies deployed origins and PWA caching. |

### Technologies / Tools Affected

Next.js and Supabase Auth retained. Browser transport uses Next.js server routes.

### Decision Status

ACCEPTED

## Change ID: CHG-003

**Date** — 16 November 2026  
**Sprint** — 00 closure

### Original Plan

ADR-013 allowed explicit security invalidation. The original API inventory had no invalidation action, and the resume and release contracts did not specify the ownership and revision details consistently.

### Changed Plan

Document a Super Admin-only attempt invalidation action with a required reason and audit record. Make manual release revision-specific. Clarify continuation after ordinary entitlement loss, exact autosave replays, shared grant evaluation and publication permissions.

### Reason for Change

Make approved authorization and exam lifecycle rules enforceable and testable across design documents.

### Impact

| Area | Impact |
| --- | --- |
| Frontend | Distinguish an invalidated attempt from an attempt whose enrollment expired. |
| Backend | Guard and audit invalidation; enforce revision-specific results and stable save retries. |
| Database | Persist invalidation actor/time/reason and protect revision consistency. |
| APIs | Add a scoped invalidation action and specify revision ID for release. |
| Deployment and cost | No platform or provider changes. |
| Security | Retain owner-only exam access and explicit privileged security controls. |
| Future sprints | 03–04 enforce publication rights, 05 applies shared grants, 06–07 implement and test exam actions, 08 and 10 reuse grant checks. |

### Technologies / Tools Affected

No replacements.

### Decision Status

ACCEPTED

## Change ID: CHG-004

**Date** — 16 November 2026  
**Sprint** — 01

### Original Plan

Sprint 00 visual verification was a dependency of Sprint 01.

### Changed Plan

Proceed with the approved Sprint 01 architecture. Carry the outstanding browser review into Sprint 01 as a mandatory live-application acceptance gate. Close Sprint 00 only when the required runtime review evidence is recorded.

### Reason for Change

Sprint 00 architecture was approved while its browser service prevented visual acceptance. The runtime application will provide the required evidence for the same design foundation.

### Impact

Frontend acceptance must cover Sign In, Registration, all three role shells, Profile and Staff/User Management at approximately 1440, 768 and 390 px, including Tamil rendering and component states. No backend, database, API, deployment, security or provider change is introduced. Sprint 02 continues to depend on Sprint 01 completion.

### Technologies / Tools Affected

No replacements.

### Decision Status

ACCEPTED
