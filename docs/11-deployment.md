# Deployment design

| Environment | Shape |
| --- | --- |
| Local | Docker Compose for FastAPI and PostgreSQL, Next.js local app, and isolated provider development credentials or test adapters. Document commands when scaffolded. |
| CI | GitHub Actions runs lint, strict type checks, pytest on PostgreSQL, migration verification and frontend production build. Browser tests enter with implemented pages. |
| Staging | Vercel web, Render container API, Supabase PostgreSQL/Auth and Razorpay sandbox. Add isolated private R2 and import worker when their sprints land. |
| Production | Separate credentials, domains and database. Apply approved migrations as a controlled release step. Deploy application revisions with rollback and health evidence. |

Use .env.example to show variable names without values. Keep DATABASE_URL, auth admin credentials, R2 credentials, Gemini keys and Razorpay secret/webhook secret in their consuming service. Set explicit app and API origins and session endpoints. Expose a minimal liveness route and readiness check without diagnostic internals. Keep request IDs and monitor latency, errors, DB pool use, expiring exam writes, webhook lag and job failures.

Launch gates include known-good staging migrations, a verified backup restore, test-mode payment reconciliation, rollback procedure, responsive PWA behavior, auth and privacy review, provider account readiness, and rollout approval. Use an agreed staging load scenario for simultaneous starts and periodic saves, with at least 100 concurrent pilot students as a proposed test point. Measure actual load and set thresholds before live rollout rather than inferring capacity from total registrations.
