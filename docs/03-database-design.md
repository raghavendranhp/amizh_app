# PostgreSQL design

Logical schema. The introducing sprint writes and validates Alembic migrations. Use UUID identifiers, UTF-8 text, UTC timestamptz, explicit foreign keys and integer paise for currency. Use exact numeric values for marks, with constraints on valid ranges. Prefer restrictive deletion and archive user/content data that historical records reference.

```mermaid
erDiagram
    USER ||--o{ ENROLLMENT : receives
    PRODUCT ||--o{ ENROLLMENT : grants
    TEST_SERIES ||--o| PRODUCT : lists
    TEST_SERIES ||--o{ TEST : contains
    TEST ||--o{ TEST_REVISION : versions
    TEST_REVISION ||--o{ ATTEMPT : pins
    USER ||--o{ ATTEMPT : starts
    ATTEMPT ||--o{ ATTEMPT_ITEM : orders
    ATTEMPT_ITEM ||--o| STUDENT_ANSWER : records
    QUESTION ||--o{ QUESTION_REVISION : versions
    QUESTION_REVISION ||--o{ TEST_ITEM : references
    TEST_REVISION ||--|{ TEST_ITEM : contains
    TEST_ITEM ||--o{ ATTEMPT_ITEM : snapshots
    PRODUCT ||--o{ PAYMENT_ORDER : purchased_as
    PAYMENT_ORDER ||--o{ PAYMENT : tracks
    PAYMENT ||--o| ENROLLMENT : funds
```

| Sprint | Tables and constraints |
| --- | --- |
| 01 | `users(id, auth_subject, role, display_name, active, timestamps)`. Unique auth subject and restricted role values. Audit holds actor, action, target type/id, timestamp, request ID and allowlisted metadata. Index actor/time and target/time. |
| 02 | `exams → subjects → units → chapters → topics`. Each child has a required parent and unique sibling slug. Index parent and archive state. Lock the published hierarchy against moves that alter historical classification. |
| 03 | `questions` owns staff scope and lifecycle. `question_revisions` holds version, primary topic, language, source, explanation, difficulty and provenance. `question_options` uses unique positions 1–4 per revision. Store the correct option as a revision-bound foreign key. Enforce exactly four options and one answer before approval under a transaction. Additional topic tags are relational and reporting defaults to primary topic. |
| 04 | `test_series`, `tests`, `test_revisions`, `test_items`. Revisions hold duration, availability, attempt limit, scoring, result policy and randomization. Test items reference immutable question revisions with unique positions and no duplicated questions per revision. Validate publication guarantees atomically. |
| 05 | `products` has a unique series link for TEST_SERIES, integer price, optional comparison price, currency and validity. `enrollments` stores user/product, validity, status and staff or payment source. Index user/product, time bounds and status. Idempotent grant keys and payment links prevent duplicate same-source grants. Multiple distinct active grants are valid. Entitlement is satisfied by any active grant in its half-open validity interval; staff and payment grants share the same model. |
| 06–07 | `attempts` stores student, test and revision, attempt number, state, clock fields, totals and score. Unique student/test/attempt number and one active attempt per student/test. `attempt_items` stores ordered references and option permutations. `student_answers` has unique attempt item, canonical selected option, sequence, answer time, awarded marks and correctness. Store release timestamp per test revision for manual release. Record security invalidation time, actor and reason with the audit entry. Enforce revision consistency across the attempt, test item and chosen option; index student, revision/state and terminal time. |
| 08 | `payment_orders` freezes user, product, price and currency. `payments` records distinct provider payment identifiers. `payment_events` has unique provider/account/environment/event ID, processing state and retry data. Link payment-funded grants uniquely by payment; deduplicate fulfilment per order. Retain independent refund records and provider IDs. |
| 10–12 | `materials` has required product scope and optional syllabus links. `import_batches`, `import_jobs`, `import_candidates`, and `import_pages` track private object keys, leases, provenance and outcomes. Unique candidate approval identity. |
| 13–14 | `notifications` unique per recipient/event, indexed by user/read state. Typed settings and AI usage metadata. Add aggregate indexes from measured query plans. |

Constrain monetary, chronological and cross-row ownership invariants at the database boundary where practical. For invariants across multiple rows use row locks and a single service transaction. Use database-clock reads after acquiring relevant locks for deadline decisions. Keep raw vendor payloads and audit JSON limited to justified diagnostic fields and retention controls. Rehearse upgrades and backups before live migrations.
