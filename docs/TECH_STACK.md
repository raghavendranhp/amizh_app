# Technology inventory

The workspace has no package manifests or deployed application. Every entry is a planning choice. Major versions are listed where specified or proposed. Pin supported versions and commit dependency lockfiles in the introducing sprint. Confirm licenses, quotas, plan availability and actual charges before activating external services.

| Category | Technology and version | Purpose and rationale | Requirement / status | Alternatives | External cost exposure |
| --- | --- | --- | --- | --- | --- |
| Frontend framework | Next.js App Router on Node.js, TBD | Shared responsive portals and route layouts with the preferred frontend host | Mandatory per spec | React SPA with separate routing | Hosting and bandwidth |
| Frontend language | TypeScript, TBD | Strict typing for UI and API boundaries | Mandatory per spec | JavaScript with JSDoc | None for tooling |
| UI | Tailwind CSS and shadcn/ui, TBD | Shared tokens and reusable primitives across role portals | Mandatory per spec | CSS Modules and component primitives | None for tooling |
| Tamil typography | Noto Sans Tamil with system fallbacks, TBD | Tamil glyph coverage and legibility; pair with Inter for Latin UI | Proposed, replaceable | Noto Serif Tamil for long-form learning content; system stack | Font delivery bandwidth if self-hosted |
| Charts | Recharts, TBD | Student and staff trends with accessible tabular summaries | Proposed, replaceable | Chart.js, tables for simple metrics | None for tooling |
| API runtime | Python and FastAPI, TBD | Modular REST backend with OpenAPI | Mandatory per spec | Django REST Framework | Backend compute |
| Data access | SQLAlchemy 2.x with psycopg 3 proposed; Alembic, TBD | Typed data access, PostgreSQL driver and tracked migrations | ORM and migrations mandatory per spec; driver replaceable | asyncpg with a matching SQLAlchemy design | None for tooling |
| Validation | Pydantic, v2 proposed | Request, response and structured AI validation | Mandatory per spec | Dataclasses with separate validation | None for tooling |
| Database | PostgreSQL, major TBD; Supabase managed hosting | Transactions, relational constraints and reproducible local/staging DBs | PostgreSQL mandatory; host replaceable | Managed PostgreSQL elsewhere | Plan, storage, backup and connections |
| Authentication | Supabase Auth, service | Managed login, verification and recovery with local API authorization | Proposed, replaceable | App-managed JWT credentials | Active users, SMTP and optional OAuth setup |
| Object storage | Cloudflare R2, S3-compatible SDK TBD | Private uploads, signed downloads and original-file retention | R2-compatible required; SDK replaceable | Other S3-compatible private storage | Storage and request operations |
| Payments | Razorpay Orders and webhooks, service | India-focused checkout and backend-confirmed payments | Mandatory per spec | Evaluate alternatives only by change control | Transaction fees and applicable taxes |
| AI | Gemini behind LLMService, supported model TBD | Structured extraction, vision and teacher draft assistance | Initial provider specified; adapter replaceable | Other structured multimodal providers | Input/output and image processing usage |
| OCR | Tesseract with Tamil language data, benchmark candidate | Printed Tamil OCR fallback for image-first documents | Proposed, replaceable | Gemini Vision or managed document OCR | CPU/compute or paid fallback |
| Parsing | python-docx and PyMuPDF candidate, versions TBD | Native extraction for DOCX and text PDFs | Implementations replaceable; review PDF parser licensing before selection | pypdf for PDFs, direct OOXML parsing for limited cases | Possible PDF parser license or processing compute |
| Jobs | PostgreSQL job table + worker process, proposed | Durable processing without a separate broker initially | Proposed, replaceable | Managed queue, Redis-based queue | Worker compute and database load |
| Deployment | Docker Compose locally; Docker backend, Vercel frontend and Render backend | Reproducible development and lightweight managed hosting | Docker mandatory; hosts proposed from spec | Equivalent managed container/web hosts | Hosting, network and compute |
| Observability | Structured logs, request IDs and host metrics; optional Sentry | Diagnose exam, checkout and import failures with minimal operations overhead | Basic telemetry required; vendor optional | OpenTelemetry-compatible managed service | Retention, events and telemetry volume |
| Testing and quality | pytest, PostgreSQL test service, Playwright, ESLint, TypeScript compiler and Ruff | Real database concurrency, user journeys, lint and type/build checks | pytest mandated; other tools proposed | Vitest for targeted UI units, alternative Python lint tooling | CI minutes and runner storage |
| CI/CD | GitHub Actions | Gate lint, migration, tests and builds before release | Mandatory per spec | Provider-hosted CI if accepted in change control | Minutes and artifact retention |

Google sign-in remains optional. Redis, external email/push and native clients are future extension points. Review PWA installability and cache policy against the target browsers in Sprint 09.

## Sprint 01 manifest pins

These are declared direct versions. Transitive lockfiles and environment verification are pending.

| Area | Declared version |
| --- | --- |
| Web | Next.js/ESLint Next config 16.4.6, React/React DOM 19.2.7, TypeScript 5.9.3 |
| Design | Tailwind and Tailwind PostCSS 4.1.18, Radix Slot 1.2.3, CVA 0.7.1, Fontsource Inter 5.2.5 and Noto Sans Tamil 5.3.0 |
| Frontend checks | ESLint 9.39.2, Playwright 1.61.1 |
| Backend | FastAPI 0.135.1, Uvicorn 0.41.0, SQLAlchemy 2.0.48, Alembic 1.18.4, psycopg 3.3.3 |
| Validation and provider | Pydantic 2.12.5, pydantic-settings 2.13.1, email-validator 2.3.0, PyJWT 2.12.1, HTTPX 0.28.1 |
| Backend checks | pytest 8.4.2, Ruff 0.15.6, mypy 1.19.1, uv 0.10.10 for Docker and CI |
| Runtime targets | Node 22 LTS in CI, Python 3.12 container/CI, PostgreSQL 16, Supabase Auth managed service |

## Sprint 01 recovery host

Observed Python 3.11.9, pip 24.0, uv 0.10.10, Node 24.22.1 and Git 2.47.0.windows.2. npm, npx, pnpm, Yarn, Docker Compose and psql were unavailable. The declared dependency pins above were checked against source imports. Installed versions of application dependencies were not verified. CI now requires the npm and uv lockfiles rather than resolving new dependency versions.

### Local checkout recheck

The session still exposed Node 24.22.1, Python 3.11.9, uv 0.10.10, Git 2.47.0.windows.2, PowerShell 7.6.9 and GitHub CLI 2.97.0. npm/npx, Docker and psql were unavailable. No installed application dependency versions were verified.
