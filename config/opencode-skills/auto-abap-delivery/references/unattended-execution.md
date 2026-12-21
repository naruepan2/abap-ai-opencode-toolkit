# Unattended execution

Use `approve once, run to gate`. Freeze spec hash, target, package/TR/task, object scope, actions, data/external policies, checks, budgets, stop conditions, notification policy, `READY_FOR_UAT` target and `write mode` (`direct` | `comment-proposal`).

Continue silently when reversible, in scope/envelope, evidence-backed, and free of business ambiguity or production/irreversible effects. Defer non-blocking warnings and successful repairs to the final report.

`write mode` is fixed at approval — never ask for it mid-run or per write. A developer
review is either the pre-chosen `comment-proposal` path or the UAT/manual-test gate, not an
extra question inside the run.

Interrupt only for completion or a genuine decision boundary: scope/spec change, irreversible action, target mismatch, unresolved drift/lock, API/architecture trade-off, exhausted budget, missing tool/access, security/privacy/LUW blocker, or expired lease.

Default run budget: 8 hours, 500 tool calls, 3 repairs per slice, 2 repeats of the same error, 7 agents, 3 parallel read tracks, 100 preview rows. These are defaults; honor approved project values.

Use start, blocked, and completion notifications only unless the owner opts into a digest. Autonomous development ends before UAT and production.

## Three-lane queue
1. Complete independently: read-only research, local drafts, approved reversible development and tests.
2. Prepare for the human: service publication, transport, authorization exceptions, material spec change.
3. Do not start: unclear target, unqualified tool, production or destructive work.

## Budget semantics
Warn at 80% of the approved token/time budget in the run digest; hard stop at 100%. Never widen a budget to finish a slice, and never repeat an identical failed action - a repair is a new evidence-backed hypothesis.

An exhausted repair budget ends in a named legal state, not in continued work: `BLOCKED_OWNER_DECISION` (with a Decision Inbox item) when the next step needs an owner decision, `BLOCKED_TOOLING` when access or capability is missing, `PAUSED_SAFE` when the run can stop safely and wait, `FAILED_SAFE` only when no safe resume exists. The run reopens in `RUNNING.DIAGNOSING` when new evidence arrives (an owner answer, a changed capability, resolved drift) - never by repeating the same action.



## Interaction compatibility
Unattended is the default execution mode and has `review_level: not_applicable`. It uses Decision Inbox only for genuine authority boundaries. A user request to switch to attended must apply at a reconciled safe checkpoint through `RECONFIGURING`; do not interrupt an atomic SAP operation.
