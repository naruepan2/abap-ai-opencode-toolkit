---
name: senior-abap-development
description: Plan and develop SAP ABAP programs from requirements through verification, for classic ABAP and modern ABAP Cloud, Clean Core and RAP. Use for new or changed reports, SALV/ALV, classes, function modules, enhancements, CDS and RAP objects, or when choosing between classic and modern designs. For a multi-slice delivery run with durable state and UAT handoff use auto-abap-delivery instead.
---
# Senior ABAP Development

A practical development workflow for one object or one bounded change. Select the
simplest model that fits the requirement and the target system; modernization is
neither a reason to reject a valid classic solution nor a licence for legacy patterns
in new code.

## 1. Establish the request and the target

Identify new program, change to an existing object, explanation/review, or runtime
issue. For a runtime error or dump, start read-only from log evidence and claim
classes — read [references/bug-triage.md](references/bug-triage.md); intake alone
never authorizes a write. For development establish expected behavior, inputs,
outputs, authorization, error handling, data volume, execution context
(dialog/background/API), and acceptance checks. Ask only for requirements that
change the design; separate user requirements from assumptions and unresolved
decisions. Keep a short assumption register: assumption → why needed → impact if
false → validation.

For any SAP-connected operation, including reads, use the exact system and client the
user explicitly confirmed in this session. Reuse that confirmation for later work on
the same target; ask again only when it is missing, ambiguous, or changes. Workspace
roots, editor state, previous sessions, defaults, connection lists, and tool output do
not confirm a target. Offline review of supplied source needs no target.

Before create/edit/delete/activate or a live-data change, present one Pre-Flight:
confirmed system/client, operation, exact object scope, package/transport,
dependencies, validation plan, and risks. Wait for explicit approval. A recorded
pre-approval in a project or program `AGENTS.md` counts as that approval for the exact
scope it states — do not re-ask. Approval covers only that scope; reconfirm if any of
those fields changes.

## 2. Inspect before designing

For existing code read the target, its callers and dependencies first. Verify object
names, signatures, data elements, DDIC fields, released-API state and release
availability against the connected system, not memory. For a large object, read its
outline first and open only the units the change needs; never load a whole
multi-thousand-line include into context. Prefer reuse of a suitable
standard or custom capability or supported extension point when evidence shows it
fits. Keep SAP standard source unmodified.

Read [references/inspection.md](references/inspection.md) for the `DOC_EVIDENCE`
pre-check and for determining the release and effective ABAP language version before
selecting syntax or APIs.

## 3. Choose the right ABAP model

Select the simplest model that fits the requirement and the target system. Class-based
methods are the first choice for new logic; `FORM`/`PERFORM` is a documented fallback,
not a default.

Read [references/model-choice.md](references/model-choice.md) when choosing between a
classic report, SALV, ALV grid, class or function module, enhancement, Clean Core/ABAP
Cloud, or CDS/RAP, and for the Clean Core level rule. After the model is chosen, read
[references/cds-rap-design-checkpoints.md](references/cds-rap-design-checkpoints.md) for
CDS/RAP work and
[references/requirement-checks-by-program-type.md](references/requirement-checks-by-program-type.md)
when writing the plan or Pre-Flight scope.

Explain material trade-offs briefly. Ask for confirmation only for an unresolved
decision that changes scope, behavior, or deployment model.

## 4. Design and implement incrementally

Define object responsibilities, data flow, error behavior, authorization checks,
transaction boundaries and test strategy before writing code. Keep the change narrow
and compatible unless refactoring is explicitly in scope. Verify every referenced
object, field, API and signature before use. For existing objects treat observed
behavior, callers and public contracts as the regression baseline; prefer method-level
edits over replacing a whole object; inspect the diff and preserve unrelated edits.

For a material behavior change identify the highest useful test seam before coding and
say what it catches and misses. Prefer a focused failing regression test before the fix
when the environment supports it; work one behavior slice at a time. If the tooling
cannot provide a meaningful red test, use the strongest available syntax, unit,
integration or controlled manual check and disclose the gap.

For a measurable target (performance, data volume, number of round trips), freeze the
baseline measurement, target, same-environment method and invariants, maximum
attempts, and keep/revert rule before editing. Measure each attempt, keep only a
measured improvement, and revert regressions; never infer improvement from the code
alone. Stop when the target is reached or no justified hypothesis remains.

When ABAP Unit is selected, read [references/abap-unit.md](references/abap-unit.md) for
the naming, risk-level, setup and double rules.

For the specialist skill of a task read
[references/skill-routing.md](references/skill-routing.md).

## 5. Validate the result

For local source use an available linter. Look for a project-local `node_modules/.bin/abaplint`
first, then an existing command; if absent, ask before installing. Prefer a local dev
dependency, never download silently, and do not alter `abaplint.json` without approval.
Preserve the configured syntax version and rule IDs.

Format before evidence: read [references/formatting.md](references/formatting.md) before
formatting any ABAP file you write or patch.

Delivery rule: no ABAP change is delivery-ready without lint or syntax evidence. If no
linter is available, record the gap and the strongest alternative check; never report
unlinted code as clean.

For live objects read back the saved source/state, run syntax checks, then activate in
dependency order only after approval. Run ABAP Unit or the requested report/UI/integration
test when available; run ATC when relevant. Activation is not proof of behavioral
correctness. Record unavailable or unrun checks as `UNVERIFIED`, not passes. On failure
capture the exact diagnostic, inspect object state before retrying, and never replay a
write blindly.

Severity of findings follows impact; read
[references/severity.md](references/severity.md) when reporting findings. Keep the
linter's own rule ID and severity separate from this manual severity. For independent
review, `sap-auditor` sets audit depth by impact (R0–R4).

## 6. Report

Summarize the chosen design and why it fits the classic/modern model. For live changes
identify system/client, changed objects, active/inactive state, package/transport,
validation performed, results, and remaining risks. Separate observed system evidence
from assumptions, and never claim an unrun check or unverified behavior as successful.
