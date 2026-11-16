# AMIZH Academy

Tamil-first TNPSC test-series platform. The current scope is the account and platform foundation. See the [current sprint plan](docs/SPRINT_PLAN_CURRENT.md), [brand identity](brand/core-identity.md) and [master specification](platform/tnpsc-test-series-specification.md).

## Local setup

Install Docker with Compose v2, Node.js 22 LTS or later with npm, and a Supabase development project. Use a dedicated development project for authentication. The Compose database stores application identities and audit data separately from provider credentials.

1. Copy the root `.env.example` to `.env` and `frontend/.env.example` to `frontend/.env.local`. Set the local PostgreSQL password in both root variables. Put the Supabase URL and publishable key in both env files. Set the legacy Supabase service-role key only in the root file for admin identity lookup and teacher invitations. Keep the same `APP_ORIGIN` in both files and open the matching URL in the browser.
2. Configure Supabase for email/password signup with email confirmation enabled and asymmetric ES256 or RS256 signing. Set the local site URL and allowlist `http://localhost:3000/verify`. In the Supabase Confirm Signup, Invite User and Reset Password email templates link to the app's verification page using token hash. For local development, use these target URLs and replace the origin for deployed environments.

   | Template | Link target |
   | --- | --- |
   | Confirm Signup | `{{ .SiteURL }}/verify?token_hash={{ .TokenHash }}&type=signup` |
   | Invite User | `{{ .SiteURL }}/verify?token_hash={{ .TokenHash }}&type=invite` |
   | Reset Password | `{{ .SiteURL }}/verify?token_hash={{ .TokenHash }}&type=recovery` |

3. Start the database, apply the migration and start FastAPI.

   ```sh
   docker compose up -d db
   docker compose run --rm backend .venv/bin/alembic upgrade head
   docker compose up -d backend
   ```

4. Install and run Next.js.

   ```sh
   cd frontend
   npm install
   npm run dev
   ```

5. Open [API health](http://localhost:8000/health), [API readiness](http://localhost:8000/ready) and [sign-in](http://localhost:3000/sign-in). Readiness queries the migrated users table. The API exposes [OpenAPI](http://localhost:8000/docs) in development.

### Initial Super Admin

Create or select a verified account in the Supabase development project before signing in through the app. Copy its provider user UUID. From the root, bind the first Super Admin once.

```sh
docker compose run --rm backend .venv/bin/python -m app.bootstrap PROVIDER_USER_UUID "Admin name"
```

The command requires an unmapped verified identity and persists an audit record. A repeated run for the same active Super Admin is safe. Teacher invitations are initiated by a Super Admin through the API. The invitee confirms the email link and sets a password before signing in.

### Checks and UI preview

- Backend (in `backend/`, with Python 3.12 and uv installed): `uv sync --no-install-project`, `uv run pytest`, `uv run ruff check app tests alembic`, `uv run mypy app`. Use a disposable PostgreSQL database for upgrade, downgrade and re-upgrade checks.
- Frontend (in `frontend/`): `npm test`, `npm run lint`, `npm run typecheck`, `npm run build`. Run `npx playwright install chromium` and `npm run test:e2e` for browser checks.
- Enable `AMIZH_UI_PREVIEW=1` in local development only to visit `/preview/student`, `/preview/teacher`, `/preview/admin`, `/preview/profile`, `/preview/staff`, `/preview/staff-empty` and `/preview/staff-error`. This uses fixtures and cannot authenticate a user. Production preview routes return 404.
- Review fixture pages first, then the configured authentication flow and role pages. Profile and staff write controls await this visual review. Provisioning, status and profile mutation contracts are available on the separately authorized backend API.
- Lockfiles and end-to-end verification are tracked in the [Sprint 01 report](docs/sprint-reports/SPRINT_01_REPORT.md).

### Verify Sprint 01 from a clean checkout

Use PowerShell 7, Python with uv, and Node with npm. Follow the local setup above to start the Compose database. Create a separate disposable database from the repository root:

```powershell
docker compose exec db createdb -U amizh amizh_ci
$env:DATABASE_URL = 'postgresql+psycopg://amizh:YOUR_URL_ENCODED_LOCAL_PASSWORD@127.0.0.1:5432/amizh_ci'
pwsh -File scripts/verify-sprint-01.ps1 -PrepareLocks
```

Use the password configured for your local Compose database. The runner rejects databases with existing tables and runs an Alembic upgrade, downgrade and repeat upgrade. Use a fresh disposable database for each complete run. Generate and commit `backend/uv.lock` and `frontend/package-lock.json` once, then omit `-PrepareLocks`. CI requires both lockfiles.

The runner executes automated checks. For browser acceptance, turn on the development fixture views, run `npm run dev` from `frontend/`, and manually review the fixture layouts before enabling profile and staff writes. Then repeat the review with the integrated application at 1440, 768 and 390 px. Verify the exact Tamil motto, text shaping, navigation, focus and responsive states. Exercise live registration, email verification, sign-in, session, logout, recovery and inactive-account denial separately against the dedicated Supabase development project. Record both sets of evidence in the [Sprint 01 report](docs/sprint-reports/SPRINT_01_REPORT.md).
