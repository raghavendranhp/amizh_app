# Testing strategy

| Level | Coverage |
| --- | --- |
| Unit | Validation, authorization decisions, scoring, deterministic metrics, parser routing and payment state reducer |
| PostgreSQL integration | Migrations, uniqueness, ownership, attempt races, deadline boundaries, stale autosaves, payment fulfilment and retries |
| Provider contract | Supabase-issued test sessions, Razorpay sandbox webhook/payment records, private object links, and representative AI adapter responses |
| Browser | Mock-first and integrated role journeys with 1440, 768 and 390 px layouts, Tamil, keyboard/focus, navigation, forms, loading, empty, error and validation |
| Staging operations | Deployed smoke, signed webhook replay, backup restore, recovery drills and concurrent exam starts/autosaves |

Test anonymous, deactivated, cross-account, cross-scope and valid sessions. Use fake clocks for exact boundaries and real concurrent PostgreSQL transactions for lock-sensitive tests. Seed representative TNPSC Group IV Tamil and bilingual fixtures. Include explicit result-embargo tests of analytics and DTOs. Test import denial, malformed input and partial failures. Every sprint report identifies commands, evidence and gaps. Sprint 00 validates the consistency of planned contracts. Sprint 01 verifies duplicate callbacks, forged role metadata, unmapped staff, provider logout, CSRF, and a concurrent attempt to deactivate the last Super Admin. Runtime pytest, frontend lint/type/build and integrated browser runs begin with application code.
