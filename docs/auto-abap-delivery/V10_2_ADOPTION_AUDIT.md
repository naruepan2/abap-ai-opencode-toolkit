# V10.2 adoption audit

> Date: 2026-12-25 · Status: implemented selectively, not an import.
>
> Source: the Auto ABAP Delivery V10.2 design-reference bundle, read in full (27 files,
> including a 106 KB transcript). It was treated as a read-only idea source and is not
> shipped or installed as-is. The bundle reports no live SAP test or token telemetry
> (`README.md`, `RESEARCH_AND_LIMITS.md`), so every quality/cost effect below is
> design-level until measured on the same fixtures.

## Classification

| V10.2 idea | Verdict | Toolkit home / evidence |
|---|---|---|
| Hard authority + approval binding | MERGE — the existing schema, validator and run-state cross-check are stronger | `assets/schemas/approval-package.schema.json`, `scripts/validate_approval.py`, `scripts/validate_run.py`; added only optional capability binding |
| Adaptive harness H0-H3 | MERGE as mapping, SKIP as a second taxonomy | `references/team-and-testing.md` H0-H3 line maps to the existing fast path and T0/T1/T2 |
| Progress / stop contract | ADD | `assets/templates/EXECUTION_PLAN.md` §Progress Contract; `references/state-machine-and-recovery.md` §Progress contract; `SKILL.md` steps 6/10 |
| Memory freshness / pruning | ADD lifecycle states on top of the existing caps and owner gate | `workspace/memory/README.md`, `templates/instance/memory/README.md`, `templates/instance/memory/knowledge/README.md`, `scripts/memory_check.py` |
| Compaction integrity | ADD | `assets/templates/CHECKPOINT.md`; `references/state-machine-and-recovery.md` §Checkpoint and compaction integrity; `references/qualification-fixtures.md` fixture `Compaction-resume`; `SKILL.md` steps 10/14 |
| Risk review R0-R4 | ADD | `references/team-and-testing.md` §Risk-based review depth |
| Optional bug triage | ADD (enrich the existing playbook) | `references/task-playbooks.md` §BUG_FIX triage |
| Controlled skill retirement / A-B | ADD retirement gate; existing A/B and parking policy kept | `docs/design.md` §Parking policy; `references/qualification-fixtures.md` §Framework evaluation (A/B) |
| Token / cache prefix + completion fields | MERGE | `SKILL.md` §Read and plan discipline; `assets/templates/TOKEN_TELEMETRY.json` (`completion`, `verification_coverage`); `assets/templates/RUN_EVIDENCE.md` |
| Model routing | SKIP | V10.2 itself makes it optional pending host support and benchmark evidence; neither exists here |
| Inspect-first adoption audit | DONE | this file |
| Attended human per-write-slice | MERGE via safer default | unqualified scope now defaults to `guided` (pauses after each slice); `standard` remains explicit opt-in |
| Wholesale bundling of the V10.2 prompt/state set | SKIP / RETIRE_CANDIDATE | the toolkit already has enforceable approval validation, run state, repair ledger, verification contract, qualification fixtures and guardrails; replacing them with prose would weaken controls |

## What changed

- **Attended Guided default for unqualified scope.** `guided` replaces `standard` as the
  system default in `SKILL.md`, `references/interaction-control.md`,
  `references/trust-and-qualification.md`, `scripts/init_run.py`, the qualification
  config/example/schema and the delivery agent's description/default. `standard` is
  still selectable; critical scope remains at least Controlled.
- **Progress contract.** A measurable task freezes baseline, target, same-environment
  method, invariants, threshold, max attempts, keep/revert and rollback before editing;
  each attempt measures and keeps or reverts; a progress score never overrides safety,
  approval or evidence gates.
- **Checkpoint and compaction integrity.** The new checkpoint template records frozen
  hashes, target/clients, write-set, evidence pointers, readback hashes with engine,
  pending tool intents, recovery state and budgets. On resume after compaction/restart
  it is validated against logs, run state, spec/contract and live SAP readback; any
  mismatch is `PAUSED_SAFE` with no write. No universal token threshold.
- **Memory lifecycle.** Optional `Status` (`revalidation_required`, `superseded`,
  `rejected`; omitted while valid), `Revalidation triggers` and `Superseded by`.
  Release/tool/config drift marks old evidence for revalidation without deleting it;
  lifecycle changes stay owner-approved and `memory_check.py` warns on pending
  revalidation, rejects unknown status.
- **Risk-based review depth and topology record.** R0-R4 sets review depth/authority by
  impact (not code length); topology, risk band and R-level are recorded with reasons
  before approval. R4 impact requires human owner approval and separate authority.
- **BUG_FIX triage.** Intake alone does not authorize a write; read-only log evidence
  (`ST22`, `SLG1`, gateway/OData log, trace/profiler where allowed), claim class
  `VERIFIED`/`INFERRED`/`UNKNOWN`, frozen reproduction/contract/approval, then smallest
  fix with regression and readback.
- **Optional approval binding.** `capability_snapshot_sha256` and `allowed_tools` are
  optional approval-package fields validated by `validate_approval.py` and documented
  in `references/capability-and-intake.md`.
- **Telemetry/cache notes.** Provider-cache-friendly prefix discipline; cached input
  still counts toward context/budget; telemetry adds `completion` and
  `verification_coverage`; unknowns remain `NOT_REPORTED`.

## Not adopted

- No wholesale install of the V10.2 bundle, prompts or 4-file skill layout.
- No second H0-H3 control plane; H0-H3 is a mapping over the existing fast path and
  T0/T1/T2 team model.
- No model routing (no host support or benchmark evidence yet).
- No fixed 400K token compaction threshold (V10.2 also rejects a universal threshold).
- No replacement of the existing approval validator, state machine, repair ledger,
  verification contract, guardrails or interaction levels.
- No numeric token/quality claim from the V10.2 bundle.

## Verification (this session)

- `py -m unittest discover -s tests`: 29 tests OK (added optional capability-field
  tests, init-run default tests and memory lifecycle tests).
- `validate_qualification_config.py` on `qualification-config.yaml` and
  `qualification-config.example.yaml`: valid; `compatibility_check.py`: valid.
- `validate_approval.py assets/templates/APPROVAL_PACKAGE.json --allow-placeholder`:
  valid.
- `registry_check.py --check --brief`: 0 issues, 6 warnings (pre-existing prompt/skill
  budget warnings).
- `memory_check.py --brief`: 0 issues, 8 warnings (the 8th is the
  `salesforce interface.md` card-size warning; that file was not touched by this change).

## Transfer to other by-pongg skills (2026-12-25)

The bundle was re-read for the remaining by-pongg skills. Only concepts that were
missing and fit an existing owner moved:

- `senior-abap-development`: `references/bug-triage.md` (read-only log-first triage,
  `VERIFIED`/`INFERRED`/`UNKNOWN` claim classes, intake is not write approval)
  referenced from §1; measurable-target progress rule in §4; `sap-auditor` pointer
  for R0–R4 in §5; dump/performance routing in `references/skill-routing.md`.
- `sap-auditor`: §Depth by impact (R0–R4) — same levels as
  `auto-abap-delivery` §Risk-based review depth, scoped to audit evidence.
- `sap-mcp-upgrade`: `Add a new MCP entry` checks for an existing capability first.
- Not transferred: model routing, H0–H3 control plane, checkpoint/compaction and
  memory lifecycle (owned by `auto-abap-delivery` / memory README), the full
  verification-contract status set, and token telemetry fields.
- Incidental drift fix: `sap-data-verify` Appendix L said ARC-1 does not launch via
  `npx -y arc-1@latest` and counted five SAP entries; updated to the current launcher
  and config state (checked 2026-12-25).

Verified: 29 unit tests OK; `registry_check.py --check --brief` 0 issues (same 6
pre-existing warnings); repo and installed `~/.config/opencode/skills` copies
hash-equal after `--refresh`.

## Rollback

All changes are in the toolkit git history. Revert the adoption commit, restore the live
`~/.config/opencode/skills/auto-abap-delivery/` copy and agent file from the pre-change
hash, and run `registry_check.py --refresh` once. The new template and tests are
plain files; removal is safe because no runtime script requires `CHECKPOINT.md` to exist.
