# System architecture

One Next.js web application hosts role-specific route groups. A FastAPI modular monolith is the authority for application policy, persistence and transactions. Web clients use a same-origin Next.js server boundary for authenticated calls, which keeps session credentials in Secure, HttpOnly cookies in production and forwards the provider access token to the versioned API. A future native client can call the same API using a Bearer token. FastAPI verifies tokens independently.

```mermaid
flowchart TD
    Web["Next.js role portals"] --> API["FastAPI modular monolith"]
    Web --> Auth["Supabase Auth"]
    API --> Auth
    API --> DB["PostgreSQL"]
    API --> Files["Private R2 objects"]
    API --> Pay["Razorpay"]
    Worker["Import and scheduled jobs"] --> DB
    Worker --> Files
    Worker --> AI["Gemini adapter"]
```

| Module boundary | Owns | Dependencies |
| --- | --- | --- |
| auth, users, roles, audit | Identity mapping, active-state and policy checks, audit writes | Auth provider and PostgreSQL |
| syllabus, questions | Exam taxonomy, MCQ validation, ownership and revisions | Users and audit |
| tests, test_series | Test assembly, schedule, publication and frozen configurations | Syllabus, questions and audit |
| products, enrollments, payments | Catalog, time-bound grants, provider reconciliation | Series, users and audit |
| attempts, analytics | Attempt lifecycle, score, result visibility and metrics | Published tests, entitlements and users |
| materials, imports, ai | Private files, parsing, review and provider-assisted drafts | R2, syllabus and question bank |
| notifications, settings | In-app delivery and validated operational configuration | Domain events and audit |

Routers validate transport data and call services. Services enforce policy and own transaction boundaries. Repositories provide scoped queries. Cross-module writes use service methods in one local transaction where invariants span modules. External I/O occurs outside long transactions. Durable jobs and event records bridge crash boundaries. The import worker reuses application modules and is deployed separately only when introduced.

Use typed Python and strict TypeScript, request IDs, structured errors and pagination. Persist audit in the transaction for identity, content, publication and payment state changes. Use private app database credentials, a distinct migration role and provider-specific adapters. See [schema](03-database-design.md), [API](04-api-design.md) and [security](10-security.md).
