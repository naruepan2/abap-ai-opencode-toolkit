# Workspace rules

This repository is the OpenCode toolkit: the scripts, templates and checks that
implement the AI teammate. The data they work on — memory, specs mirror, reports —
lives in `workspace/`, which is git-ignored and is the instance, not the toolkit.
`ABAP_WORKSPACE` moves the instance anywhere; `scripts/_paths.py` resolves it.

## Before creating or changing a program

Follow the four change-contract questions (spec + FS first, bug fix / extension /
CR, production sync, target) from the workspace `AGENTS.md`, and record the answers
in the project resume card (`FS`, `Change type`, `Production`, `Target`). For a CR do
the consumer impact analysis and transport order before coding; a diverged dev
object stops the work.

## Program files (spec + changelog)

- `spec.md` is per **program**: REQ / AC / approved deviations / open questions. The
  customer FS lives in `spec/source/`, is immutable, and is **never committed**.
  Read it once per session, then only the row in play. Template: `templates/spec.md`.
- `CHANGELOG.md` is one table row per deploy
  (`Ver | Date | TR | Scope | What changed | Verified`), kept for the life of the
  program. `Scope` prefixes `CL:` or `RAP:`. It covers the window SAP does not:
  version management snapshots a TR only when it is **released**. Stamp the TR
  the change actually used; never collapse rows at release. Pre-images live in
  git-ignored `.baseline/` through the open TR plus 30–90 days after release —
  SAP owns the exact diff.
- Before any write or activation follow `docs/catalog.md` §"Co-edit contract"
  and `docs/coedit-capabilities.md`: sync-on-touch, TR confirmation, mandatory
  `expected_source_hash` by the same engine, post-write read-back, and a **new**
  CHANGELOG row for an external edit. Per-object hashes live in
  `spec/coedit-state.json`, always with `engine` and `locator` — never compare
  hashes across engines. A stale local index is a reason to re-read SAP, not a
  reason to assume.
- `scripts/closeout.py` checks both (spec tables, changelog vs `implemented_version`);
  `scripts/specs_sync.py --write` mirrors spec + changelog into `workspace/specs/` -
  never the FS.
- Before the first ADT call run `python scripts/tools_now.py` (routing and posture:
  workspace `AGENTS.md` §MCP routing). **One object has one writer per session**;
  name the engine behind every fact. Details: `docs/mcp-orchestration.md`.

## Working rules

- A convention that only one project follows (naming, object prefixes, transport and
  client rules) goes in `Projects\<PROJECT>\AGENTS.md` §Conventions — not in the
  knowledge base, which is loaded without knowing which project is active. One
  program's decision goes in its `spec.md` (DEV/Q) or `reports/DECISIONS.md`.
- **Inbox + close-out:** finish with `python scripts\closeout.py`.
- **Long runs get a plan.** For a task with more than a few steps, copy
  `templates/plan.md` to the program folder as `plan-<task>.md` and get the plan
  approved once. It carries the goal, the acceptance test (= stop condition), the four
  contract answers, the approved scope, and ≤12 verifiable todos. The card points at it
  (`Plan:`). Pre-arming there is what lets a long run proceed without stopping at
  every write.
- **Checkpoint every todo.** Tick it with one line of evidence and update the card's
  Status / Next step. The plan file plus the digest is the resume point after a
  context reset.
- **A blocked step is a stop, not a retry.** Record `BLOCKED: <question>` in the plan,
  report once, and wait; never loop a gate.
- **Stop when** the acceptance test passes, two consecutive attempts fail, or the next
  step leaves the approved scope.
- Keep Copilot and OpenCode separate: this repository is the OpenCode side.
- Never commit credentials or customer data (see `SECURITY.md`).
- Never commit a path that exists only on this machine (`C:\...`, `D:\...`). Shipped
  files use repo-relative paths or `~`, because the repository is also the installer for
  the next machine; `closeout.py` reports a leak as an issue.
- Before a transport, run `python scripts/registry_check.py --check` for the full report.
