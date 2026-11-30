# Workspace rules

This repository is the OpenCode toolkit: the scripts, templates and checks that
implement the AI teammate. The data they work on — memory, specs mirror, reports —
lives in `workspace/`, which is git-ignored and is the instance, not the toolkit.
`ABAP_WORKSPACE` moves the instance anywhere; `scripts/_paths.py` resolves it.

## Before creating or changing a program — the change contract

Ask these four questions and **wait for the answers** before the first edit. They are
cheap now and expensive later.

| Question | Why it changes the direction |
|---|---|
| **Read the program `spec.md` and the FS it points at.** | The spec is the requirement; no spec → write one from `templates/spec.md`; no FS → say so and propose a one-page FS for approval. Never invent the requirement. |
| **Bug fix, feature extension, or change request?** | Bug fix → reproduce with evidence, smallest patch, no refactor. Extension → design the delta, keep existing behaviour and objects compatible. CR → impact analysis over every consumer, then the transport order. |
| **Is it live on production? Is the dev object in sync?** | Live → the dev source must be compared with the production version first; plan regression and the transport path; never test on production. Diverged → stop and report. |
| **Target: system, client, transport?** | A write without a target is not a change, it is an accident. |

Record the four answers in the project resume card (`FS`, `Change type`, `Production`,
`Target`). If any answer is unknown, that is the first task — not the code.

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
- Before the first ADT call, run `python scripts/tools_now.py`; it prints the live
  servers and the posture each launcher armed (writes, transport, data, sql, package
  ceiling). Any number of readers may share an object, but **one object has one writer
  per session**: a second engine writes it only after the first is done and the object
  is re-read. Concurrent writes collide on the ADT lock (423); sequential ones lose an
  update silently. Name the engine and tool behind every fact; two engines that
  disagree are reading different versions. Details: `docs/mcp-orchestration.md`.
- SAP secrets: env -> Windows Credential Manager (`store-sap-secret.ps1`) -> dialog;
  never in `opencode.json`. A 401 means re-store, not retry.

## Working rules

- **Session start is one call.** Run `python scripts/session_context.py` and pick a
  tier: `light` (question/analysis → digest only), `task` (code, file, or SAP work
  → digest + the project card + the project's knowledge domains), `deep` (new
  project, incident, design → digest + every memory file). Details and the write
  rules live in `workspace/memory/README.md`; do not re-read a file the digest shows
  is not needed.
- A convention that only one project follows (naming, object prefixes, transport and
  client rules) goes in `Projects\<PROJECT>\AGENTS.md` §Conventions — not in the
  knowledge base, which is loaded without knowing which project is active. One
  program's decision goes in its `spec.md` (DEV/Q) or `reports/DECISIONS.md`.
- The digest runs the registry and memory checks. If it reports an **issue**, show
  the short summary and propose a fix. Warnings (a new asset, a stale date, an idle
  on-demand server, a domain at its cap) need a human decision, not a turn.
- **During work:** log an incident in `workspace/memory/corrections.md` (the inbox),
  one row of at most 240 characters, status `open`, the moment it happens.
- **At close-out, consolidate — one outcome per open row:** merge it into
  `workspace/memory/knowledge/<domain>.md` (`Seen +1`), add a new entry, promote it to an
  `AGENTS.md` line or a skill, or drop it as a one-off. Set the row `drained`, then
  update the project resume card. One batched edit per file, no re-read. Finish with
  `python scripts/closeout.py` — it checks the inbox, the card, the plan and the
  knowledge dates, and blocks only on something broken.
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
- Do not create a new log: the knowledge base grows by **editing** entries, not by
  appending rows. A rule that repeats belongs in a check, not in prose.
- Do not edit vendor agents or skills. Only `*-by-pongg` files and newly created
  personal skills may be edited, and only after approval.
- Keep Copilot and OpenCode separate: this repository is the OpenCode side.
- Never commit or push credentials or customer data. See `SECURITY.md`.
- Never commit a path that exists only on this machine (`C:\...`, `D:\...`). Shipped
  files use repo-relative paths or `~`, because the repository is also the installer for
  the next machine; `closeout.py` reports a leak as an issue.
- Prefer evidence over guesses: if something is unknown, say so and propose a
  read-only check.
- Before a significant write or a transport, run
  `python scripts/registry_check.py --check` for the full report; `--refresh` only
  after installing a new skill, agent, or MCP server.
