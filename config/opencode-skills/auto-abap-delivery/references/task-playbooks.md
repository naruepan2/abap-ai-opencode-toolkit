# Task playbooks

Read after read-only preflight and before the detailed grill (SKILL steps 1-2). Pick one
primary playbook from the request, the objects and the current system; for uncertain
intent investigate first. A playbook is a routing definition, not a new agent or skill.
Load only its references.

| Intent | Primary playbook | Required checks | Completion |
|---|---|---|---|
| INVESTIGATE | repository/source tracing | reproducible findings, provenance, unknowns | evidence-based explanation, no SAP write |
| BUG_FIX | reproduce -> root cause -> minimal fix | failing baseline, positive fix, negative/regression | defect no longer reproducible |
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
