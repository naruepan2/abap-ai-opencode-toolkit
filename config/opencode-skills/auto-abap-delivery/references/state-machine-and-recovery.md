# State machine and recovery

Top-level: `DRAFT -> AWAITING_APPROVAL -> QUEUED -> STARTING -> RUNNING -> VERIFYING_FINAL -> READY_FOR_UAT`.
Exceptional: `BLOCKED`, `PAUSING -> PAUSED`, `RECOVERING`, `FAILED_SAFE`, `CANCELLED`, `SUPERSEDED`.

RUNNING substates: DISCOVERING, ANALYZING_IMPACT, PLANNING_TEAM, DESIGNING_TESTS, IMPLEMENTING_SLICE, ACTIVATING, TESTING_FOCUSED, DIAGNOSING, REPAIRING, TESTING_REGRESSION, RUNNING_ATC, AUDITING, DOCUMENTING, BUILDING_UAT_PACK, REPOSITORY_RECONCILIATION, BUILDING_POST_RUN_EVIDENCE, REPAIRING_EVIDENCE.

`DIAGNOSING` runs before every `REPAIRING`. It records one append-only row in `repairs.jsonl` in the run folder (`attempt`, slice id, object, error `signature`, `hypothesis`, evidence used, classification `proven|empirical|unresolved`, outcome `confirmed|falsified`). The signature is the check name plus the first stable line of its message. A repair of the same signature twice requires a new hypothesis backed by new evidence; an identical hypothesis is never retried.

`REPOSITORY_RECONCILIATION`: after an uncertain/failed create or activation, persist intent, read TADIR/source/active-inactive/lock/package, classify `ABSENT`/`PARTIAL`/`GHOST`/`ACTIVE`/`INACTIVE`, then cleanup or Decision Inbox; retry only after reconciliation. `BUILDING_POST_RUN_EVIDENCE` uses a frozen source/object inventory; a failed evidence-consistency gate enters `REPAIRING_EVIDENCE` and never advances to `READY_FOR_UAT`.

Persist transition actor/reason/time, command ID, spec revision, before/after hashes, evidence IDs, and lease fencing token. Accept side effects only with active lease, matching token, correct SID/client, matching hashes, allowed object/action, valid TR/lock, and no blocking decision.

After restart: acquire new fencing token; load append-only logs; rediscover tools/identity; identify in-flight command; reconcile source, active/inactive version, lock, TR and evidence against SAP; classify replay safety; persist recovery report; resume only from a legal state.

Replay: reads/tests without side effects may repeat. Source write requires hash reconciliation. Activation requires active/inactive reconciliation. External sends, postings, commit/mass updates never replay without idempotency proof and are normally outside this skill.

Retry budget by failure class: deterministic syntax/unit failures have a small bounded budget after evidence; environment/auth/timeouts get at most one or two after a capability re-check; ambiguous business behaviour, irreversible actions, transport/release and production get zero autonomous retries. This budget never overrides tier-3 absolutes; exhaustion means `BLOCKED`, not wider permission.

Before restoring or replaying a source, read the object's version history through ADT and diff the candidate version against the current source; restore only as a forward write under CAS.

## State-changing call contract
For every create/edit/activate, persist an `action_contract`: `command_id`, `intended_object`, `intended_action`, preconditions (source hash, SID/client, transport/lock), expected postconditions, and `reconciliation_required`. A success message is a claim; read back source, active/inactive state, object inventory and postconditions before accepting it. Per-type postconditions are in [repository-reliability.md](repository-reliability.md).

## Review states
Add `REVIEW_PENDING`, `REVIEWING`, and `RECONFIGURING`. Review approvals are revisioned evidence snapshots and become stale when source, dependency, spec, target, profile, or evidence changes. Recovery must restore open reviews and revalidate their snapshot before applying an answer.

## Repair and budget

Repair counters apply in this order, first match wins: (1) the same error signature twice with no new evidence, (2) three repairs in one slice, (3) two consecutive repairs that did not reduce the diagnostic count without new evidence. A repair of the same signature twice requires a new hypothesis backed by new evidence; an identical hypothesis is never retried. The signature is defined in § RUNNING.

Token/time budget: warn at 80% of the approved budget in the run digest; hard stop at 100%. Never widen a budget to finish a slice.

An exhausted repair or time budget ends in a named legal state, not in continued work: `BLOCKED_OWNER_DECISION` (with a Decision Inbox item) when the next step needs an owner decision, `BLOCKED_TOOLING` when access or capability is missing, `PAUSED_SAFE` when the run can stop safely and wait, `FAILED_SAFE` only when no safe resume exists. The run reopens in `RUNNING.DIAGNOSING` when new evidence arrives (an owner answer, a changed capability, resolved drift) - never by repeating the same action.

## Progress contract

For a measurable outcome (performance, parity/migration, optimization) freeze a progress
contract in the execution plan before the first change: measured baseline, target,
same-environment/data-scope measurement method, invariants, pass threshold, max attempts,
keep/revert rule, and rollback. Write `N/A` when no measurable target exists.

Each attempt is: hypothesis -> smallest change -> readback -> measure against the contract
-> keep only when target and invariants both hold, otherwise revert to baseline. Stop when
the target is met, no new justified hypothesis remains, attempts are exhausted,
approval/spec drifts, the client is wrong, a lock conflicts, the budget is spent, or safety
is at risk.

Never infer improvement from generated code, a different environment/dataset, or a claimed
number without a measurement. A progress score never overrides a safety, approval, or
evidence gate. When one slice stops, unaffected slices continue only if they remain inside
the approved scope; a safety, target or approval stop blocks the whole run.

## Checkpoint and compaction integrity

Write a checkpoint (`assets/templates/CHECKPOINT.md`) in the run `checkpoints/` folder at
every safe point and before a context reset or compaction; chat history is not checkpoint
storage. It records the goal, spec and verification-contract hashes, SID and clients, frozen
package/object set and write-set, slice, open decisions/reviews, last readback hashes with
engine, pending tool intents, recovery state, budgets/stop conditions, evidence pointers and
`Resume integrity`.

After compaction, restart or handoff, validate the restored summary/checkpoint against
persisted logs, `run-state.json`, frozen spec/contract and live SAP readback before any
write. A missing, truncated or mismatched field sets `Resume integrity: MISMATCH` and
enters `PAUSED_SAFE` with no write; stale readback hashes are re-read, never trusted from the
summary. Set `Resume integrity: VERIFIED` with evidence only after every field checks out.
No universal token threshold triggers a checkpoint: write one before the first write, after
each slice and before any long gap or restart. A summary is a claim, not evidence.
