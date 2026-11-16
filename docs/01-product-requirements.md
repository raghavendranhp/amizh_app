# Product requirements

Source: [Master specification](../platform/tnpsc-test-series-specification.md). Delivery sequence: [current plan](SPRINT_PLAN_CURRENT.md).

| Milestone | User outcome | Exit evidence |
| --- | --- | --- |
| Sprint 07 controlled pilot | An enrolled Group IV student takes a timed test and reviews released results | Staff grant → exam → result tested with Tamil content and reconnection |
| Sprint 09 paid MVP | A verified payment unlocks the same entitlement flow | Sandbox payment, replay and refund tested. Restore, peak-load and staging UI checks pass before live approval |
| Sprint 14 full V1 | Staff can manage and import content, review analytics and use AI draft assistance | Full regression across three roles, operations drills and rollout review |

Students can browse series, view their own enrollments, take available tests, see released feedback and access authorized materials. Teachers author assigned content and review imports. Super admins manage identities, taxonomy, publication, commerce, settings and audit. Tamil is the primary content language. English content and labels are supported. Courses display Coming Soon.

Ownership rules are in [permissions](05-role-permissions.md). Timing, scoring, releases and analytics are in [exam rules](06-test-engine-rules.md). Paid rollout and the broader V1 release are separate gates.
