# API design

Business routes use /api/v1. GET /health and /ready expose minimal liveness and readiness. FastAPI publishes OpenAPI. Restrict interactive documentation in production. Use Bearer access tokens and DTOs shaped for the caller. Identity and roles come from backend dependencies. Use UUID paths, bounded filters, stable ordering and cursor pagination for growing lists.

| Sprint | Main routes and audience |
| --- | --- |
| 01 | GET /auth/me; GET/PATCH /users/me; GET /users and POST /users/teachers, PATCH /users/{id}/status for admins. Credential, recovery and verification flows use Supabase Auth through the web boundary. |
| 02 | GET /syllabus/tree for staff; GET/POST /syllabus/{level}, PATCH /syllabus/{level}/{id} with admin-only mutations; level is an explicit five-value allowlist. |
| 03–04 | GET/POST /questions, GET/PATCH /questions/{id}, POST /questions/{id}/transitions; GET/POST /tests and /test-series, GET/PATCH per resource, POST publish/unpublish. Staff authoring is owner- or assignment-scoped. Publication and unpublication, including question transitions to/from PUBLISHED, are Super Admin only. |
| 05 | GET /products and /products/{id}; GET /enrollments/me and /enrollments/me/{id}/tests for available/upcoming test metadata; GET/POST /admin/products, PATCH /admin/products/{id}; GET/POST /admin/enrollments and POST /admin/enrollments/{id}/revoke. |
| 06–07 | POST /tests/{id}/attempts; GET /attempts/{id}; PUT /attempts/{id}/answers; POST /attempts/{id}/submit; GET /attempts/{id}/result; POST /tests/{id}/release-results with the revision ID and POST /attempts/{id}/invalidate for Super Admins; GET /analytics/me and /analytics/me/topics. |
| 08 | POST /payments/orders; GET /payments/{id} for caller-owned checkout status; GET /payments/me; POST /payments/razorpay/webhook using signature authentication; GET /admin/payments. |
| 10–12 | GET/POST /materials, PATCH /materials/{id}, POST /materials/{id}/download-link; GET/POST /imports, GET /imports/{id}, PATCH /imports/{id}/candidates/{candidate_id}, POST /imports/{id}/review-actions for scoped bulk actions. |
| 13–14 | GET /analytics/teacher and /analytics/admin; GET /teacher/students; GET /audit; GET/PATCH /settings; GET /notifications, PATCH /notifications/{id}; POST /ai/generations and GET /ai/generations/{id}. |

Return stable error codes with safe messages, request ID and field errors. Use 401 for missing/invalid authentication, 403 for role restrictions, 404 for hidden objects, 409 for conflicting state, 422 for validation and 429 for throttling. Use 202 for durable queued work. Deactivated users fail protected requests even if their access token is still valid.

Require idempotency keys on order creation and attempt start, scoped to actor, route and target with request fingerprint. A different payload under the same key gets 409. Save answers with per-item versions. An exact replay returns the stored accepted version; stale or conflicting input returns 409. An active student may resume their own non-invalidated attempt before its deadline even if entitlement is lost; the enrollment gate applies to new attempts. The invalidation route requires a reason and an audit record. Final submission returns the same terminal receipt on retry. Webhook acknowledgement is separate from processing. Responses before result release never include answer secrets. Protected and payment responses use no-store.

## Sprint 01 identity lifecycle

Use the provider subject as the unique local lookup key. Create a local STUDENT mapping idempotently only for a verified, eligible public signup. Never derive application roles from editable provider metadata. Staff are pre-provisioned by Super Admins via the managed invitation flow. A provider account lacking its intended staff mapping has no staff privileges. Retry incomplete invitations without promoting a student mapping or leaving elevated access. The initial Super Admin is bound to a verified provider subject by an operator-only bootstrap command, with an audited local write and no public bootstrap route.

GET /auth/me returns application identity, role and active account profile context for an active user. PATCH /users/me accepts only self-service fields such as display name. Browser sign-in, refresh, logout and callback stay at the Next.js boundary. Backend role and active-state enforcement applies on each protected REST request. Prevent deactivation of the last active Super Admin within the same transaction as the status change.
