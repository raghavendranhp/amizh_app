# TNPSC Test Series Platform

The [platform specification](tnpsc-test-series-specification.md) defines the first release of the AMIZH Academy online test-series platform. It covers a mobile-first, Tamil-first student portal, role-based tools for teachers and administrators, and a modular monolith that can support online courses later.

## Requirements index

| Area | Specification sections |
| --- | --- |
| Product scope, roles, stack, and architecture | [§§1–4](tnpsc-test-series-specification.md#1-product-goal) |
| Syllabus hierarchy, question bank, and manual authoring | [§§5–7](tnpsc-test-series-specification.md#5-tnpsc-syllabus-hierarchy) |
| Document import, teacher review, and AI service | [§§8–10](tnpsc-test-series-specification.md#8-ai-assisted-question-import) |
| Tests, test series, products, and enrollments | [§§11–13](tnpsc-test-series-specification.md#11-test-entity) |
| Attempts, test security, and result release | [§§14–17](tnpsc-test-series-specification.md#14-test-attempt-engine) |
| Student and teacher analytics and question statistics | [§§18–20](tnpsc-test-series-specification.md#18-student-analytics-dashboard) |
| Study materials, future courses, and Razorpay payments | [§§21–23](tnpsc-test-series-specification.md#21-study-materials) |
| Portal navigation and language support | [§§24–27](tnpsc-test-series-specification.md#24-admin-portal) |
| Notifications, audit logs, database, and APIs | [§§28–31](tnpsc-test-series-specification.md#28-notifications) |
| Testing, reliability, performance, deployment, and CI/CD | [§§32–36](tnpsc-test-series-specification.md#32-testing) |
| Planned documentation, implementation phases, and coding standards | [§§37–40](tnpsc-test-series-specification.md#37-documentation) |

## Before implementation

The specification’s [first task](tnpsc-test-series-specification.md#40-first-task) calls for an architecture proposal, PostgreSQL schema and Mermaid ER diagram, role-permission matrix, primary API routes, business rules, security risks, and a phased implementation plan. The planned engineering documentation belongs in `docs/` when development begins. Phase 1 covers project setup, database, authentication, and roles.
