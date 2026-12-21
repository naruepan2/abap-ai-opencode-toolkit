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
