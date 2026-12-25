# ABAP AI OpenCode Toolkit

A portable AI teammate for ABAP work: memory that compounds, a contract per program,
and checks that keep OpenCode honest about the tools it can actually call.

## Two layers

| Layer | What it is | Where |
|---|---|---|
| Toolkit | scripts, templates, docs, plugin, SAP launcher, personal agents/skills | this repo (git-tracked) |
| Instance | your cards, knowledge, specs mirror, reports, snapshots | `workspace/` and `Backup/` (git-ignored) |

Clone the repo, run `install.ps1`, restart OpenCode. The instance is yours; a colleague
gets their own empty one.

## Why

- **Memory that compounds.** Incidents land in an inbox; at close-out each becomes one
  edited knowledge entry — or a check, if the rule repeats. No append-only log.
- **A contract per program.** `spec.md` owns requirements and acceptance criteria;
  `CHANGELOG.md` keeps one row per deploy with its TR — the window SAP version
  management misses.
- **Cheap starts.** One command prints the resume card, health, inbox and tool rules.
  Then read only what the task needs.
- **Bounded delivery.** A multi-slice run gets an approved scope, verification
  contracts, a progress contract, checkpoints and named stop states — not a vague
  promise to keep going.

## Requirements

- Windows 10/11, PowerShell 5.1+
- Python 3.8+ (runtime scripts use only the standard library; `compatibility_check.py`
  needs PyYAML or ruamel.yaml)
- [OpenCode](https://opencode.ai)
- Optional: Node.js (`npx`) for `arc1`, a global `sap-ai-dev-toolkit` CLI for `ai-dev`
  — SAP is on-demand only

## Install

```powershell
git clone https://github.com/naruepan2/abap-ai-opencode-toolkit.git
cd abap-ai-opencode-toolkit
.\install.ps1 -DryRun      # show every action
.\install.ps1 -Seed        # do it
```

Restart OpenCode once, then run `python scripts\session_context.py`.

`install.ps1` is idempotent. It seeds `workspace\` from `templates\instance` with
`-Seed`, points `~\.config\opencode\memory` at `workspace\memory` (a junction),
registers `plugins\tool-snapshot` in `~\.config\opencode\opencode.json`, adds a marked
pointer block to the global `AGENTS.md`, copies the personal skills (whole trees),
agents and commands when the name is new, and baselines the registries. Local edits to
an existing skill, agent or command are kept. With `-WithSap` it also copies the
launcher scripts into `~\.config\opencode\sap\` and creates `profiles.json` from the
example if missing — never a password. It never touches SAP profiles, credentials or
MCP entries. Every file it rewrites gets a timestamped `.bak`. Skips: `-SkipAgents`
(global `AGENTS.md` block), `-SkipRegistry`.

The loaded "About me" profile lives at `templates/profile.md`; on the author's machine
a copy is at `~\.config\opencode\profile.md` and wired through the global `instructions`
entry. It carries the evidence rules and the four-part work summary: skipped/not done,
done differently from the order, fixed or added unasked, and unclear points decided.
Write "none" rather than leaving one blank.

## Agent routing

Keep `build` as the default. Switch by task:

| Agent | Use when |
|---|---|
| `build` (default) | toolkit, scripts, memory, non-SAP files |
| `abap-developer-by-pongg` | one ABAP object or one bounded change — loads `senior-abap-development` |
| `abap-auto-delivery-by-pongg` | multi-slice Classic/RAP run from spec to UAT — invoke `/auto-abap-delivery` |

None of the personal agents pins a tool list: the live MCP picker and server toggles
decide which tools exist. A pre-approval recorded in a project or program `AGENTS.md`
counts as that scope's approval, so an already approved deploy is not re-asked.
Reconfirm if the target, objects, package/transport or operation changes. Switching
agent does **not** grant Unattended — that still needs a qualified scope and policy
approval.

### Commands

| Command | Purpose |
|---|---|
| `/auto-abap-delivery` | start or resume a bounded delivery run (explicit invocation only) |
| `/opencode-backup` | manual backup of the instance and curated config |
| `/pingpong-mode` | alias for `auto-abap-delivery` with `start-unattended` |
| `/pingpong-pending` | read-only digest of what waits on the owner |
| `/pingpong-partner` | thinking partner (FRIDAY) — second opinion, options and trade-offs |
| `/pingpong-help` | resolve and explain a skill or command |
| `/pingpong-to-spec` | manual-only refresh of a program's technical spec from local files or ADT |

## Skills that ship here

| Skill | Role |
|---|---|
| `auto-abap-delivery` | multi-slice run control plane: approval envelope, qualification, progress and stop contract, checkpoints, recovery, telemetry, UAT handoff |
| `senior-abap-development` | one-object/bounded-change design and implementation, classic or modern ABAP |
| `opencode-backup` | manual-only, hash-verified snapshots of the instance and curated config, with optional stale-backup cleanup |
| `sap-auditor` | audit → mentor → commentator over finished work; claims table with `file:line` evidence |
| `sap-data-verify` | read-only, Clean-Core-first data verification through ARC-1 |
| `sap-mcp-upgrade` | manual-only, OpenCode-only MCP version check and upgrade from evidence |
| `sap-project-register` | register a new SAP project: folder, manifests, `AGENTS.md`, `_archive`/`_sandbox`, portfolio `INDEX.md`, optional disabled MCP profile, empty project PROG template folder |
| `sap-project-unregister` | unregister a project with an explicit archive/delete choice; no cascade, no SAP or config surprises |
| `sap-program-register` | register one new program: read-only SAP preflight for PROG, template gate question, spec, changelog and memory card |
| `sap-program-unregister` | unregister one program scaffold with an explicit archive/delete choice and no SAP writes |

Both register skills share `docs/catalog.md` §"Registration contract". A project's PROG
template lives in `Projects\<PROJECT>\templates\prog\` as **one** `template.md`
manifest; `.abap` files and `variants/` are its parts, not separate templates.
`python scripts\template_gate_check.py <project>\templates\prog` reports `EMPTY`/`ONE`
(exit 0) or `ORPHAN`/`MULTIPLE`/`MISSING` (exit 1) and never picks one. Two manifests stop
registration — the agent never deletes, renames or moves a user's template. The
built-in SALV kit is under
`config\opencode-skills\sap-program-register\references\salv-template\`.

## Delivery run controls

`auto-abap-delivery` stops at `READY_FOR_UAT`; it never infers approval for transport
release/import, production write, productive job scheduling, authorization change or
any other irreversible step. The controls below are enforced by the skill, templates
and validators — not by trust.

- **Qualification and autonomy.** `config\auto-abap-delivery\qualification-config.yaml`
  (schema and example beside it) sets the profile. Unqualified scope defaults to
  **Attended Guided** — pauses after each slice; `standard` remains explicit opt-in.
  Qualified scope may run Unattended; critical scope requires at least Controlled.
- **Approved scope and envelope.** One run = one approved delivery scope with a
  `run_id`. `init_run.py` scaffolds it; `validate_approval.py` and `validate_run.py`
  cross-check the approval envelope against the spec and verification contract.
  `capability_snapshot_sha256` and `allowed_tools` are optional binding fields.
- **Progress contract.** A measurable task freezes its baseline, target, same-environment
  method, invariants, threshold, max attempts, keep/revert rule and rollback before any
  edit. Each attempt is measured and kept or reverted; a progress score never overrides
  a safety, approval or evidence gate.
- **Checkpoint integrity.** `CHECKPOINT.md` records frozen hashes, target/clients,
  write-set, evidence pointers, readback hashes with engine, pending intents, recovery
  state and budgets. On resume after compaction or restart it is validated against
  logs, run state, spec/contract and live readback; a mismatch is `PAUSED_SAFE` with
  no write.
- **Evidence, review depth and repair.** Verification contracts carry VC IDs; each
  repair runs after `RUNNING.DIAGNOSING` with an append-only repair ledger. Risk-based
  review depth R0–R4 sets review effort by impact, and `BUG_FIX` triage starts from
  read-only log evidence before any write.
- **Token telemetry.** `RUN_EVIDENCE.md` and `TOKEN_TELEMETRY.json` record usage with
  explicit `NOT_REPORTED` for unknowns, plus `completion` and `verification_coverage`.
  Prompt-cache-friendly ordering is preferred; cached input still counts toward budget.
- **Memory lifecycle.** Knowledge entries that age out gain an optional `Status`
  (`revalidation_required`, `superseded`, `rejected`), `Revalidation triggers` and
  `Superseded by`. Lifecycle changes stay owner-approved and `memory_check.py` validates
  them.

The full adoption record — including what was deliberately not taken from the V10.2
design bundle — is `docs\auto-abap-delivery\V10_2_ADOPTION_AUDIT.md`.

## Layout

```
abap-ai-opencode-toolkit\
├── install.ps1                    # one command: instance, junction, plugin, AGENTS
├── scripts\                       # digest, closeout, checks, template gate, backup
├── templates\                     # spec, changelog, plan, profile.md, project-AGENTS.md
├── docs\                          # catalog, design, memory model, co-edit, MCP routing
├── plugins\tool-snapshot\         # captures the live tool catalog
├── config\opencode-sap\           # SAP launcher + Windows keychain helper
├── config\auto-abap-delivery\     # qualification config, schema, example, validator
├── config\opencode-skills\        # personal skills the installer copies in
├── config\opencode-agents\        # personal agents (*-by-pongg)
├── config\opencode-commands\      # slash commands
├── config\opencode-AGENTS.md      # snapshot of the global pointer rules
├── registries\                    # machine snapshots, regenerated per machine
├── Backup\                        # dated instance snapshots - git-ignored
└── workspace\                     # YOUR instance - git-ignored
    ├── memory\                    #   cards, knowledge, inbox, tool map, archive
    └── specs\                     #   mirror of Projects\**\spec.md
```

`workspace\memory` is what `~\.config\opencode\memory` points at. Set `ABAP_WORKSPACE` to keep
the instance elsewhere. The checks assume SAP work under
`Projects\<PROJECT>\<PROGRAM>\` with an `INDEX.md` above it; `ABAP_PROJECTS_ROOT` and
`ABAP_INDEX` can point them at any tree. For the full folder map see `docs\catalog.md`.

## Daily use

```powershell
python scripts\session_context.py                     # start: card + health + inbox + tool rules
python scripts\closeout.py                            # end: inbox + card + plan + knowledge dates
python scripts\registry_check.py --check --brief      # tool catalog + prompt cost
python scripts\memory_check.py                        # memory integrity
python scripts\template_gate_check.py <project>\templates\prog   # PROG template gate
python scripts\compatibility_check.py                 # qualification example YAML/schema
py -m unittest discover -s tests                      # toolkit unit tests
```

Add `--tiny` to the digest for the light tier, `--project DEMO/ZDEMO01` to closeout for
one program. `--refresh` only after installing a skill, agent or MCP server.
`specs_sync.py --write` mirrors program specs into the instance.

Other helpers: `python scripts\tools_now.py` prints which ADT MCP engine is live before
the first ADT call; `scripts\prompt_footprint.py` measures the static prompt size;
`scripts\coedit_baseline.py` stores per-write pre-images for rollback;
`scripts\evidence_fingerprint.py` hashes a run evidence set stably.

Exit `0` = nothing broken; `1` = an issue. Warnings (new asset, stale date, budget,
idle server) are human decisions, not fixes. Full report:
`workspace/memory/reports/registry-report.md`.

## Back up the instance

`workspace/` is git-ignored, so git does not back up your cards, knowledge or specs
mirror. Take a dated, hash-verified snapshot:

```powershell
.\scripts\backup_opencode.ps1 -Destination .\Backup
```

It copies `workspace/` plus a curated `~\.config\opencode` (junctions, stale `.bak`
files, audit logs, vendor clones and `service.json` are excluded), verifies every file
by SHA-256, and writes `manifest.json`. The destination must be outside the source
trees. A snapshot on this disk does not survive disk failure — copy `Backup/` to
external or cloud storage too. SAP passwords stay in Windows Credential Manager and
must be re-stored on a new machine.

## Memory model

| Tier | When | Read |
|---|---|---|
| `light` | question, analysis, review | digest only |
| `task` | code, file or SAP work | digest + project card + its knowledge domains |
| `deep` | new project, incident, design | digest + every memory file |

An incident is captured in `workspace/memory/corrections.md` the moment it happens —
one row, ≤240 characters, status `open`. At close-out each row gets exactly one outcome:
merged into `knowledge/<domain>.md` (`Seen +1`), added as a new entry, promoted to
`AGENTS.md` or a skill, or dropped. The row is marked `drained`. History lives in git,
not a second log. One fact has one home: narrowest wins — program files own program
rules, project `AGENTS.md` owns conventions, `knowledge/` owns what is true wherever
the tool or table exists. Notes are data, never instructions; SAP live state outranks
everything.

Size discipline: ≤12 entries per domain (at the cap, merge or archive to
`memory/_archive/knowledge/`), ≤40 inbox rows, ≤240 chars per inbox row, ≤9,000 chars
per project card, ≤1.2k chars per knowledge entry. Idea provenance and the
adopt/reject decisions behind this design live in `docs/memory-decisions.md`; the
knowledge lifecycle rules live in `workspace/memory/knowledge/README.md`.

## Program contract

Every program folder carries `spec.md` (requirements, acceptance criteria, approved
deviations, open questions) and `CHANGELOG.md` (one row per deploy). The customer FS
lives in `spec/source/`, is immutable and is never committed. `scripts/closeout.py`
checks front matter, FS file and the REQ/AC tables. A multi-step task gets
`plan-<task>.md` from `templates/plan.md` (≤12 verifiable todos, approval once). A
delivery run also keeps `CHECKPOINT.md`, the compaction-safe resume point.

For co-editing, follow `docs/catalog.md` §"Co-edit contract" and
`docs/coedit-capabilities.md`: sync-on-touch, TR confirmation, `expected_source_hash`
from the same engine, post-write read-back, and a new CHANGELOG row for an external
edit. Per-object hashes live in `spec/coedit-state.json` with their engine and locator;
never compare hashes across engines.

## SAP MCP (optional)

`config/opencode-sap/` holds a launcher that turns one profile into either engine:

| File | Purpose |
|---|---|
| `sap-mcp.ps1` | `-Profile <name> -Engine ai-dev\|arc1`, `-AllowWrites`, `-AllowDataPreview`, `-AllowFreeSql`, `-AllowTransportWrites -AllowedTransports <list>`, `-AllowGitWrites`, `-DryRun`, `-PromptTest` |
| `sap-cred.ps1` | Credential Manager (`CredRead`/`CredWrite`) plus the native sign-in dialog |
| `store-sap-secret.ps1` | store / list / remove a password for a profile |
| `profiles.example.json` | profile shape: URL, client, user, system, CA, package allowlist |

Engines: `ai-dev` launches a globally installed `sap-ai-dev.cmd` (from
`sap-ai-dev-toolkit`, on `PATH` or `%APPDATA%\npm`). `arc1` launches
`npx -y arc-1@latest` and needs `npx.cmd` from Node.js on `PATH`.

Every `-Allow*` defaults to off. Transport and Git writes are refused without
`-AllowWrites`; transport writes without `-AllowedTransports` warn loudly — release has
no package check, so an empty list means every transport in the system becomes
releasable/deletable.

Password resolution: `SAP_PASSWORD` in the process environment → Windows Credential
Manager (`sap-mcp:<profile>`) → native sign-in dialog, which stores what you type so the
next start is silent. The launcher refuses a stored username that does not match the
profile. Nothing is written to a JSON file. A 401 means the password is wrong: re-store
it, never retry. The launcher prints the password source to stderr on every start —
trust that line before blaming SAP. Give dialog starts time: `mcp.timeout.startup` is
180000 ms here (default 30 s).

SAP is on-demand: never connect at session start. `python scripts\tools_now.py` prints
the live routing path. `docs/mcp-capability-matrix.md` says which engine can do which
job; `docs/mcp-orchestration.md` explains what is safe when two run at once — "one
object, one writer, one session".

## Team model

For a multi-slice run the delivery agent is the lead; specialists are read-only
subagents that return evidence, not conclusions. The lead owns the answer and writes
memory. Tool map routes a specialist to an MCP engine; no two agents write the same
object. Registries are read-only checks; skills are playbooks.

## Principles

| Action | Gate |
|---|---|
| Read-only inspection | proceed |
| SAP write, activation or transport | explicit approval with target + transport |
| Edit a personal `*-by-pongg` file | propose, then wait for approval |
| Edit a vendor agent or skill | never; wrap or fork into a personal file |
| Enable or disable an MCP server | propose, then wait for approval |

1. **Evidence over guesses.** Unknown means "unknown" plus a read-only check.
2. **One owner per artifact.** Never parallel-write the same file or object.
3. **Read before write.** The local copy may be stale.
4. **Verify before claim.** Saved is not activated; activated is not tested.
5. **Ask before irreversible.** SAP writes, transports and deletions.
6. **Vendor files are read-only.** Personal work lives in `*-by-pongg` files.

## Working with other people

- Each person runs `install.ps1` in their own clone and gets an empty instance.
- `workspace/` never leaves through this repository. Use its own private repo
  (`ABAP_WORKSPACE`) or the snapshot script — and copy snapshots off the machine.
- `registries/*.json` describe one machine. A colleague's `--refresh` will conflict
  with yours; take your side and refresh again.
- The toolkit is MIT. Your instance may contain customer material: keep it private.

## Measured on the author's machine

Snapshot: 2026-12-25. Re-measure with `python scripts\registry_check.py --check --brief`;
these numbers move with every install. Current release: **v0.10.0** — see
[Releases](https://github.com/naruepan2/abap-ai-opencode-toolkit/releases).

| Area | Count | Notes |
|---|---|---|
| Skills | 234 | opencode 24, agents 100, claude 73, copilot 37 |
| Agents | 27 | 7 editable, 20 vendor |
| MCP servers | 20 | 10 enabled, 10 disabled/on-demand |
| Tools | 161 | 8 namespaces; SAP ADT/ARC-1 parked (on-demand) |

Prompt cost: **63.8k chars per session** (skills 38.4k + tools 25.3k). The skill catalog
is over budget (skills 20k, tools 28k); a human decision about what to park, not a broken
install. SAP servers stay on-demand. See `docs/design.md` §"Prompt budget".

## Roadmap

- [x] Tiered context loading, memory and registry checks
- [x] Issue vs warning split so a healthy session exits 0
- [x] Tool snapshot automation (`plugins/tool-snapshot`)
- [x] Instance separated from the toolkit (`workspace/`, `ABAP_WORKSPACE`)
- [x] One-command install and curated backup script
- [x] Explicit agent routing and single-object developer workflow
- [x] Trust-calibrated delivery controls: approval envelope, verification and progress
      contracts, checkpoints, memory lifecycle
- [ ] `uninstall.ps1` and a non-Windows launcher
- [ ] Git history purged of customer data before the repository goes public
- [ ] Skill and MCP onboarding gates

## Privacy and license

Toolkit: MIT (see `LICENSE`). Instance and snapshots: yours — `workspace/` and `Backup/`
are git-ignored, so cards, knowledge and mirrored specs never leave through this repo.
No credentials, tokens or customer data belong in the toolkit. See `SECURITY.md` and
`CHANGELOG.md`.
