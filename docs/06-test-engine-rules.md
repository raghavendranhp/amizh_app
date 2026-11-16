# Test engine rules

A student starts within the half-open availability interval and holds a current enrollment for the series. Verify publication, entitlement and attempt limit in the start transaction. An active attempt is resumed by its active owner unless security-invalidated, without rechecking enrollment or consuming another attempt; a new attempt consumes one slot at creation, including when it expires. Persist question and option order and stable canonical option identifiers. Freeze the published question revisions and test configuration.

Compute expires_at as the earlier of start time plus duration and the test window close if configured. Compare authoritative UTC time after lock acquisition. An answer or submission at expires_at is late. An ordinary window close, loss of the last valid entitlement or unpublish prevents new starts; an otherwise valid active attempt continues to its existing deadline. An explicit account deactivation or security invalidation immediately blocks access. A refund or staff revocation that removes the last valid grant prevents new starts and study-material access, while an existing attempt can finish unless security-invalidated.

| State | Transition |
| --- | --- |
| ACTIVE | Owner may resume or save newer answer versions until the deadline. Valid final submit may include latest answers in the same transaction. Evaluate per-item save versions and return the stored version on an exact replay. A stale or conflicting version receives 409. |
| SUBMITTED | Return the same submission receipt on retry. Reject further answer writes. |
| EXPIRED | Finalize using only answers already committed. A periodic reconciliation job and eligible reads reconcile expired rows idempotently. |
| INVALIDATED | Privileged security intervention is audited. Exclude from results and analytics by policy. |

Use exact decimal marks. Correct earns configured marks, wrong subtracts the configured penalty, unanswered earns zero. Keep the raw signed score; percentage is score divided by positive max marks and may be negative. Round percentages for display only. Reject stale autosaves and show last acknowledged server state on refresh; an unacknowledged offline answer is still pending.

Release modes are immediate after terminal scoring, after a configured test window closes, or after explicit admin release for the revision. Publication validates that after-window results have a close time. Protect keys, score and breakdown through the same release predicate on every route. Ranking stays hidden until a comparable released cohort and tie policy are approved.

Analytics use released terminal attempts. Accuracy is correct divided by answered. Display insufficient data below five answered questions per category; default thresholds are strong at 75% or higher, average at 50% up to 75%, and weak below 50%. Classify using exact values before display rounding. Primary topic determines rollup; subject/unit/chapter inherit that topic. Separate completed test counts from attempt counts; show pending eligible tests without a terminal attempt. Label any sparse or zero denominator explicitly.
