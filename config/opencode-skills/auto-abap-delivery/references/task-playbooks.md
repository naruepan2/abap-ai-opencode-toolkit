# Task playbooks

Read after read-only preflight and before the detailed grill (SKILL steps 1-2). Pick one
primary playbook from the request, the objects and the current system; for uncertain
intent investigate first. A playbook is a routing definition, not a new agent or skill.
Load only its references.

| Intent | Primary playbook | Required checks | Completion |
|---|---|---|---|
| INVESTIGATE | repository/source tracing | reproducible findings, provenance, unknowns | evidence-based explanation, no SAP write |
| BUG_FIX | triage -> reproduce -> root cause -> minimal fix | defect evidence class, failing baseline, positive fix, negative/regression | defect no longer reproducible |
| NEW_CLASSIC | design -> implement -> validate | syntax/activation, ATC as applicable, ABAP Unit, runtime, auth | accepted behavior |
| NEW_RAP | contract -> CDS/BDEF/behavior/service | activation chain, EML, authorization, lock, draft where used | service behavior evidenced |
| ALV_TO_RAP | legacy inventory -> parity map -> RAP | field/filter/action parity, totals, authorization, data semantics | approved parity and exceptions |
| REFACTOR | baseline -> bounded change | behavioral equivalence, regression, performance where relevant | no observable regression |
| PERFORMANCE | measure -> hypothesis -> change -> remeasure | representative data, same environment, SQL trace where allowed | threshold met or limitation reported |
| INTEGRATION | contract -> adapter -> error handling | payload, retries, idempotency, authorization, failures | contract tests pass |
| DOCUMENTATION | inspect source -> trace facts | source-to-claim links, assumptions | reviewed technical spec |
| FRAMEWORK_EVAL | baseline vs candidate | same tasks, environment, model, independent evaluation | measured report |

Add a secondary profile only for an impacted dimension: security, performance,
migration, background, transport. Map the playbook to a delivery profile (A-D) in
[methodology-resolution.md](methodology-resolution.md) before object design.

## BUG_FIX triage

- **Intake:** capture the incident/ticket, observed vs expected behavior, first-seen time, system/client and reproduction hint. Intake alone does not authorize an SAP write.
- **Evidence first (read-only):** locate the failing object and collect logs/traces without production mutation — dump (`ST22`), application log (`SLG1`), gateway/OData error log, SQL trace or profiler where allowed, job log/spool as applicable. Choose log sources through the existing `sap-log-reference` skill and name the exact log and line.
- **Classify:** `VERIFIED` (reproduced or directly observed), `INFERRED` (source/log supports but not reproduced), `UNKNOWN` (evidence missing) — never present inference as reproduction.
- **Freeze:** reproduction steps, root cause hypothesis, minimal-fix scope, verification contract and approval before editing.
- **Fix and prove:** smallest fix; positive fix, negative/regression checks, readback; handoff with residual unknowns. If reproduction is blocked, report `BLOCKED_TOOLING` or `READY_FOR_MANUAL_TEST`, not a guessed fix.
