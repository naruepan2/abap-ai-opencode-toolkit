# Dynamic team and self-testing

## Team selection
- Risk 0-24: one coordinator using separate Developer, Tester, and Reviewer passes.
- Risk 25-54: Delivery Lead/Developer, Test Engineer, Independent Auditor.
- Risk 55-100: add Requirement Analyst, SAP/Clean Core Architect, Integration/Performance specialist, and developers by independent workstream, maximum seven active roles.
- One production object has exactly one writer. Auditor is read-only. Tester cannot weaken expected results.
- Go deep before fan-out: one coordinator verifies the result end-to-end first; only then split independent read-only checks. Encode a state rule (for example one writer per object) as a check or test, not only as prose.
- Team value = independent_workstreams + specialist_need + context_isolation + parallelism + independent_verification − coupling − merge_risk − shared_state_risk − token_cost. Pick the smallest topology with positive value: T0 single agent, T1 writer + read-only auditor, T2 writer + at most three read-only specialists + auditor. Multi-writer is never the default.

## Engineering loop
`Understand -> design tests -> characterize/reproduce -> implement minimum change -> syntax/activate -> focused tests -> [diagnose -> repair]* -> regression -> ATC -> audit -> evidence -> checkpoint`.

The bracketed cycle repeats only with new evidence: each repair starts in `DIAGNOSING` with a row in `repairs.jsonl` (see [state-machine-and-recovery.md](state-machine-and-recovery.md) § RUNNING), and the cycle ends when the check passes or a stop condition is reached.

Generate scenarios from acceptance criteria, invariants, object failure modes, dependencies, historical regression, malformed/boundary inputs. Include relevant empty, duplicate, missing master, invalid status, authorization, lock, partial success, currency/unit, date/time, precision/overflow, retry/idempotency, timeout, volume, commit/rollback, and legacy behavior cases.

Select ABAP OO, SQL, CDS, Function Module, AMDP, or RAP test doubles by dependency and release capability. Use deterministic fixtures; no productive mutation or real outbound call. An activation is not proof of correctness.

## Risk-based adversarial checks
After the normal checks, challenge assumptions without writing unapproved test data. Generate at most 3 highest-risk negative scenarios for a small task; more only when material risk justifies it. Destructive, production and external actions stay separately authorized.
- Classic: empty selection, duplicates, date boundaries, background execution, missing authorization, high row count, unexpected `sy-subrc`.
- RAP: invalid EML operation, validation failure, failed/reported handling, lock and concurrency, draft lifecycle if enabled, DCL/authorization, partial save, association cardinality.
- Integration: timeout, replay/idempotency, malformed payload, partial response, credential redaction.
- Modernization: filter/aggregation/total parity, user defaults, authorization, sort/format semantics.

For each scenario record: hypothesis, expected failure behavior, safe method, observed evidence, status. Distinguish a static prediction from an executed test. A single-agent adversarial checklist is sufficient when an independent audit adds little value.

Repair budget and counter precedence: [state-machine-and-recovery.md](state-machine-and-recovery.md) § Repair and budget.

## Optional, value-based unit tests
Unit tests are not a universal gate. `CLAS` with material logic gets them when value justifies cost (calculation, quantity/date/unit logic, regression-prone fix, boundary-heavy validation, reusable service). `PROG`/`FUNC`/`FUGR` shells do not require them; verify those boundaries with selection validation, foreground/background smoke, controlled execution, output cross-check, and ATC. Never infer "tests impossible" from the object type — check live runner/test-include capability and record `NOT_APPLICABLE` with compensating evidence when omitted.

When ABAP Unit is selected: use `ltc_`/`ltd_` prefixes, `RISK LEVEL` and `DURATION SHORT/MEDIUM/LONG`, and `FOR TESTING ... RAISING cx_static_check`; create the test environment in `class_setup`, clear doubles in `setup`, and destroy it in `class_teardown`. Prefer constructor injection; use `TEST-SEAM` only as a legacy bridge. These mechanics never override the value-based gate.

## Test result taxonomy
Classify every executed check as `ABAP_UNIT`, `SMOKE`, `INTEGRATION`, `SERVICE_RUNTIME`, `STATIC_REVIEW`, `MANUAL_OWNER_CONFIRMED`, or `DIAGNOSTIC_DRIVER`. A temporary diagnostic driver needs owner approval, a local/non-transportable package, cleanup, and must never be reported as ABAP Unit. Completion uses verification sufficiency (class-based design, required per-object checks, selected tests pass, boundary evidence complete, gaps mapped to UAT), not a fixed unit-test count.
