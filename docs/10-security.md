# Security design

| Boundary | Policy |
| --- | --- |
| Browser to Next.js | Same-origin application requests with secure, HTTP-only session cookies in production. Validate origin/CSRF on state-changing cookie-authenticated routes. Use TLS and strict redirect allowlists. |
| Client to FastAPI | Validate expected issuer, audience, subject, expiry and algorithm against configured asymmetric issuer keys. Handle key rotation with a bounded JWKS cache and fail closed on unverifiable tokens. Resolve role and active state from the application user record on every protected request. |
| Staff access | Deny by default and enforce explicit role and object scope. Require controlled staff provisioning, audited role/deactivation changes and operator-reviewed admin bootstrap. |
| Persistence | Least-privilege service and migration roles. Avoid exposing app schemas to public routes or provider data APIs. Validate schema and query constraints. |
| Exam | Ownership and time decisions on server, no keys before release, no-store protected content, idempotent submissions and limits on start/save requests. |
| Files | Private objects, permitted type checks, generated keys, size/decode limits, sandboxed parsing and short signed links after authorization. |
| Payment | Verify raw signed webhook body, match order amount and currency, deduplicate durable events and fulfilment, reconcile anomalies. |
| Provider secrets and logs | Per-environment secrets, no public browser credentials beyond provider-issued public identifiers, redact tokens, request bodies and payment details. Audit only allowlisted metadata. |

User-facing errors carry a request ID without stack traces or hidden object existence. Abuse controls apply to registration, login, imports, payment creation and exam writes. Review production CORS, content security policy and cache behavior before launch. Keep a data inventory and define production retention, export/deletion and backup policies before live activation. Use synthetic student and payment information for QA.

References: [Supabase JWT docs](https://supabase.com/docs/guides/auth/jwts) · [Razorpay webhook docs](https://razorpay.com/docs/webhooks/validate-test/) · [OWASP upload guidance](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
