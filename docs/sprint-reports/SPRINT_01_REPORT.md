# Sprint 01 — Platform Foundation and Identity

**Status** — PARTIALLY_COMPLETED  
**Sprint 00** — PARTIALLY_COMPLETED

## Scope delivered in source

- Next.js App Router, strict TypeScript, Tailwind CSS, shared shadcn-style button primitives and local Inter/Noto Sans Tamil font declarations. Sign In, Student Registration, Verification Pending/Confirm, Forgot Password, Reset Password, Session Continuation, Profile and Student, Teacher, Super Admin and User Management screens are in source. The three shells enforce backend-derived roles. Developer-only fixture pages cover profile, staff table, empty and failure states. The production logo remains pending.
- Next.js session routes cover signup, password sign-in, token-hash verification, logout, refresh and password recovery/update. The boundary checks the exact request origin on writes, sets HttpOnly cookies with Secure enabled in production and forwards provider tokens to FastAPI independently. Live provider flows were not exercised.
- FastAPI includes identity verification, user mapping, local role and active-state checks, scoped profile access, teacher provisioning and status changes, final Super Admin protection, an operator-only bootstrap and allowlisted audit metadata. Provider calls and database activity are separated from transport where practical.
- Alembic revision `0001_identity` creates `users` and `audit_log`, including unique provider subjects, role constraints, activity indexes and an audit actor foreign key. PostgreSQL execution is pending.
- API endpoints in source are `GET /health`, `GET /ready`, `GET /api/v1/auth/me`, `GET/PATCH /api/v1/users/me`, `GET /api/v1/users`, `POST /api/v1/users/teachers` and `PATCH /api/v1/users/{id}/status`.
- Added PostgreSQL and FastAPI Compose services, backend Dockerfile, environment examples, local setup and a GitHub Actions workflow. CI defines backend tests and lint/type checks, PostgreSQL migration round trip, frontend checks/build and Chromium journeys. The workflow has not run.

## Verification

| Check | Result |
| --- | --- |
| Node tests | 3 passed. Exact Origin checking, internal redirect allowlist and registration/reset validation. |
| Python syntax | Application, migration and tests byte-compiled. |
| Pytest | Collection blocked by missing PyJWT. Tests cover JWT validity/expiry, role escalation, owner-only profile, mapping, invitation, change audit and last-admin protection. An opt-in PostgreSQL test covers concurrent admin deactivation. |
| Python lint and types | Ruff and mypy unavailable. |
| Next.js lint, type checking, production build and Playwright | npm is unavailable and package registries did not resolve. Next.js could not start. |
| Compose and PostgreSQL migration | Docker, PostgreSQL and Alembic unavailable in this environment. |
| Dependency locks and Git | Top-level versions are pinned. npm could not generate its lock and uv could not resolve offline dependencies. Workspace has no Git metadata, so lockfile creation and commit acceptance remain pending. |

## Browser and Tamil acceptance

Attempted the mock-first Next.js launch with `npm run dev`. The command could not start because npm is absent and dependency downloads were unavailable. No application was available for browser inspection. Tamil mottos and sample strings exist in UTF-8, but glyph rendering, fonts, overflow, navigation and component states at 1440, 768 and 390 px remain unverified. Playwright tests are present but unrun. Profile editing and staff invitation/status controls remain disconnected pending the required mock-first visual review. The backend mutation contracts are in source.

## Changes, risks and next action

[CHG-004](../CHANGES.md#change-id-chg-004) carries Sprint 00 visual verification into this sprint as a mandatory acceptance gate. ADR-012 through ADR-014 were preserved. The deployment architecture and role policy are unchanged. CI uses registry resolution until genuine transitive lockfiles can be generated. Provider callback behavior, invitation retry behavior, logout/token rotation and the schema remain runtime verification risks. No browser findings were available to fix.

Resume Sprint 01 in a Git checkout with npm, reachable package registries, Docker/PostgreSQL, Chromium and an isolated Supabase project. Generate and commit both lockfiles, run the mock-first browser review, connect the pending UI writes, then repeat the browser review with the integrated app and execute the full CI suite. Keep both sprints partially completed until the mandatory evidence is recorded. Sprint 02 remains NOT_STARTED.

## Verification recovery pass

**Result** — Sprint 00 and Sprint 01 remain PARTIALLY_COMPLETED. Sprint 02 remains NOT_STARTED.

| Category | Exact check or evidence | Result |
| --- | --- | --- |
| B — Local tooling | `python --version`, `python -m pip --version`, `node --version`, `uv --version`, `git --version` | Python 3.11.9, pip 24.0, Node 24.22.1, uv 0.10.10, Git 2.47.0.windows.2. npm, npx, pnpm, yarn, Docker and psql were not on PATH. npm config/ping and Docker Compose version could not run. |
| C — Registry | `python -m pip index versions PyJWT --timeout 5 --retries 0` and HEAD requests to npm and PyPI | pip returned no distribution. Both registry host requests failed DNS resolution (curl exit 6). No dependencies or transitive lockfiles were generated. |
| D — Provider configuration | Presence checks for root `.env`, frontend `.env.local` and Supabase process variables | None supplied. LIVE SUPABASE PROVIDER verification not run. The backend LOCAL CONTRACT suite is also unverified because pytest could not collect. |
| E — Runtime | PostgreSQL/Compose and Next.js start prerequisites | No available PostgreSQL target was identified, and Next.js dependencies were unavailable. No migration execution, runtime pages, Playwright or visual Tamil evidence. Mock-first visual review remains required before connecting the three pending profile/staff controls. |
| Repository | `git rev-parse --show-toplevel` | No Git metadata. No history was initialized or changed. |

Executed `python -m compileall -q app tests alembic` successfully and `node --test frontend/tests/identity.test.mjs` with 3 passing tests. `python -m pytest -q` exited 2 during collection because `jwt` and `sqlalchemy` were unavailable. `python -m ruff check app tests alembic` and `python -m mypy app` could not run. npm lint, strict TypeScript and production build remain unrun.

Static checks compared backend and frontend imports with their manifests, including `PyJWT[crypto]==2.12.1`. Package managers, dependency pins and architecture remain unchanged. No application defect was confirmed by the checks that could run. Added PostgreSQL assertions for the migrated tables, foreign key, indexes, duplicate provider subject rejection, invalid role rejection and active defaults, plus an API safe-error regression test. These new tests were byte-compiled but could not execute here.

The [verification runner](../../scripts/verify-sprint-01.ps1) passed PowerShell parsing and stopped at the missing npm preflight during execution. It supports lock generation, locked dependency installs, PostgreSQL migration and integration checks, lint/types/build and Playwright. The workflow commands were inspected statically and now require `npm ci` and `uv sync --locked`. GitHub Actions was not run. Manual browser and live provider checks remain separate acceptance evidence. See [local verification setup](../../README.md#verify-sprint-01-from-a-clean-checkout).

## Local checkout verification attempt

The session was attached to `D:\AMIZH_ACADEMY`. `git rev-parse --show-toplevel` returned “not a git repository” and `.git` was absent. No alternate AMIZH-named checkout was found in the checked common locations. The Git CLI was present, but there was no checkout or remote on which to trigger hosted CI.

- Observed Node 24.22.1, Python 3.11.9, uv 0.10.10, Git 2.47.0.windows.2, PowerShell 7.6.9 and GitHub CLI 2.97.0. npm, npx, Docker and psql were unavailable. Playwright dependencies and a Chromium cache were absent.
- Registry probes to npm and PyPI timed out with curl exit 28. The supplied network allowlist excludes both registry hosts. `npm ping` could not run without npm. Neither dependency tree nor lockfile was available or generated.
- `pwsh -NoProfile -File scripts/verify-sprint-01.ps1` exited 1 at `Required tool unavailable: npm`. The disposable PostgreSQL migration and integration checks could not run.
- `node --test frontend/tests/identity.test.mjs` passed all three tests. Python byte-compilation passed. `python -m pytest -q` exited 2 at collection because PyJWT and SQLAlchemy were unavailable. Ruff, mypy, frontend lint, strict TypeScript, the production build and Playwright remain unverified.
- No Supabase development environment or process configuration was present. Live authentication and role flows, runtime browser inspection and Tamil shaping remain unverified. Profile, teacher invitation and account status controls remain gated on mock-first visual review.

No application source, dependency pins, architecture, or Git history changed. Sprint 00 and Sprint 01 remain PARTIALLY_COMPLETED. Sprint 02 remains NOT_STARTED.
