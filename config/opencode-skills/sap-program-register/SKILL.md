---
name: sap-program-register
description: Register a new program under an existing SAP project: program folder, manifests, draft spec, changelog, memory card. For a new PROG, preflights the object in SAP (found = report and stop), then asks once for a template: project default, built-in SALV, or blank. One manifest per project; extras stop, never auto-repaired. Use for "register new program", "new program folder", "new Z program".
---

# SAP program register

Program-level scaffold only. One program per call. The project must already exist.

Read the shared contract in `abap-ai-opencode-toolkit/docs/catalog.md` §
"Registration contract — shared by both register skills", plus
`Projects/README.md`, `abap-ai-opencode-toolkit/templates/spec.md`,
`abap-ai-opencode-toolkit/templates/CHANGELOG.md`, and
`workspace/memory/projects/README.md`. If any is missing, stop and report it.

## Ask at invocation

Follow "Question mode" in the shared contract: one question at a time via the
`question` tool, restate known values first, validate each answer before the next,
and stop on a blocker. Batch answers only if the user asks for it. Never guess a
program name, purpose, FS, or domain set. If the project folder does not exist,
stop and tell the user to run `sap-project-register` first.

### Object name and lookup — new PROG only

Do not run this gate when explaining, modifying, or migrating an existing report.
Reuse the name from the invocation or the conversation. If no name is known, ask
it with **one** question before anything else, then look it up.

After the name is known, follow "Object lookup" in the shared contract: run
`python scripts\tools_now.py`, confirm the project's system/client, and use that
project's live `arc1-*` engine (never hardcode an engine name) for
`SAPSearch(searchType="tadir_lookup", ...)` and `SAPTransport(action="list")`.

- **Found:** report package, TR, object type and source location, then **stop** —
  do not ask the remaining registration questions and do not create a folder.
- **Not found:** continue with the template gate below.
- **Lookup failed / no logon / engine unavailable / unclear:** stop and ask the
  user. Never claim "does not exist" from a failed or empty search.

### Template gate — new PROG only

Ask **one** question unless the answer is already in the conversation, and restate
the known object name and project first:

> ประเภท object ใหม่คืออะไร? เลือก template:
> 1. `PROG` — Project as Default (template กลางของ project)
> 2. `PROG` — Built-in SALV Template
> 3. `PROG` — Blank Template (class-first, ไม่ใช้ SALV)
> 4. `CLAS` / `FUNC` / `RAP` — ไม่ต้องเลือก template

**Unit of a template = one manifest, not one file.** In
`Projects/<PROJECT>/templates/prog/`, `template.md` is the manifest; `.abap` files
and `variants/` are parts declared by it and are never counted as separate
templates. Preflight before using option 1 — a read-only helper is
`python scripts\template_gate_check.py Projects/<PROJECT>/templates/prog`
(`EMPTY`/`ONE` exit 0, `ORPHAN`/`MULTIPLE` exit 1; it only counts manifests and
never picks one):

| Found | Action |
|---|---|
| 0 manifest, folder has only `README.md` | Ask one question: place the manifest yourself (stop and wait), use an existing SE38 template (name it), or use the built-in SALV. Never switch silently. |
| 0 manifest, `.abap` files present | Ask which file is the entry; offer to write `template.md` from the answer (needs permission). Stop until resolved. |
| 1 manifest | Read it, then read every declared `.abap` as one version-consistent set. If a declared part is missing, stop and report it — never say the scan was complete. |
| 2+ manifests | **Stop.** List name/version/mtime for each and ask the user to choose one, move the extras to `Projects/<PROJECT>/_archive/` himself, or use the built-in SALV. Never delete, rename or move user files; never pick by mtime. |

Record `object_type` and `template` (and the chosen manifest) in
`reports/DECISIONS.md` as one `D-xx` row and one line in the program README. Do
**not** add a field to `program.yaml`.

- **Option 1** — use the project manifest; if it is empty or absent, apply the
  preflight table above. After two failed attempts to obtain a template, ask the
  user for an export or offer option 2 explicitly.
- **Option 2** — load `~/.config/opencode/skills/sap-program-register/references/salv-template/template.md`
  (source copy: `config/opencode-skills/sap-program-register/references/salv-template/`),
  then read all five base `.abap` files as one version-consistent set. Scan
  comments/descriptions, build the hook map (`_S01`, `handle_pbo`, `handle_pai`,
  `start`, `select_data`, `process_data`, `display_alv`) before writing business
  logic. Read a variant only for the feature it supplies; never copy demo row
  conditions.
- **Option 3** — plain class-first report: thin `PROG` shell, no new
  `FORM`/`PERFORM`, business logic in classes, value-based tests.
- **Option 4** — no template gate; continue normally.

Scope note: use the same `L1`/`L2`/`G` decision as
[prog-local-class-methodology.md](../auto-abap-delivery/references/prog-local-class-methodology.md).
The built-in YSMILE pattern is `L1` — cohesive local classes for report-only behavior
with no external consumer. Move shared or reusable logic to a global owner only for
`L2`/`G` (another consumer, stable API, lifecycle, security boundary or test ownership),
keeping SALV as the presentation layer. Thresholds trigger design review, not automatic
global classes.

### Transport (optional)

Read `allowed_packages` from the project's `project.yaml`.

- If the field is **missing or empty** (older scaffold): ask the user once with the
  `question` tool — "ใช้ package อะไร? ($TMP / ระบุ package ที่ transport ได้ / ไม่แน่ใจ)"
  — and use the answer for this program only. Do **not** edit the project's
  `project.yaml`; that belongs to `sap-project-register`. Record the value and its
  source in `reports/DECISIONS.md` (e.g. `D-02`).
- When the lookup found the object, registration already stopped — do not reach
  this section. For a new object, `allowed_packages` decides the package question
  as below.
- If it is `$TMP` only: do **not** ask about a TR. Set `transport: none` and note in
  `AGENTS.md` that the program uses `$TMP` and needs no transport.
- Otherwise ask with the `question` tool: "มี TR (ระบุหมายเลข)" / "ยังไม่มี TR —
  ตั้ง none" / "ใช้ $TMP — ไม่ต้องการหมายเลข TR". Never invent a TR number.
- Record `transport: <TR> | none` in `program.yaml` and in the program
  `AGENTS.md` §Deploy / System table.

## Create — `Projects/<PROJECT>/<PROGRAM>/`

Only when the folder does not exist. If it exists, switch to §Verify or repair.

- `README.md` — one-line purpose, Status, Pointers, Test focus.
- `AGENTS.md` — program scope, System (with the transport or "$TMP — no
  transport"), Constraints, Session start. §Deploy stays "not yet approved" until
  the user names a writer; a `$TMP` program needs no transport.
- `program.yaml` — `program`, `project`, `status: draft`, `transport`, `spec`,
  `changelog`, `fs`, `fs_version`, `decisions`, `memory`, `scope: program`,
  `kind: classic | rap`, `object_count: <n>`, `complexity: light | high`.
  Ask `kind` with one question. If `rap`, ask the object count; derive
  `complexity: high` when it is 20 or more, otherwise `light`. For `classic`
  default `object_count: 1` and `complexity: light` unless the user names a
  superclass chain or another reason to raise it. Record the reason in
  `reports/DECISIONS.md` when the user overrides the derived value.
  These fields drive the co-edit path in `docs/catalog.md` §"Co-edit contract".
- `spec.md` — copy from `templates/spec.md`; set `program`, `project`,
  `spec_version: 1.0`, `status: draft`, `fs_version`, `fs_file`, `updated`,
  `implemented_version: -`.
- `CHANGELOG.md` — copy from `templates/CHANGELOG.md`, one row
  `| v0 | <date> | scaffold created | pending |`. Do not claim a deploy.
- `spec/source/` — copy the supplied FS here. It is immutable; a new FS is a new
  file plus a new `fs_version`. Set `fs_version` to the `V<n>` token in the file
  name — closeout warns when they disagree. Do not rename the FS to make them match.
  Always create the folder: with no FS add a one-line `README.md` so `fs_file: none`
  is defined. Several FS docs: add `spec/FS_INDEX.md` as the read map and point
  `fs_file` at the directory with the set's `fs_version`. An FS outside
  `spec/source/` is reported, never kept.
- `reports/DECISIONS.md` — header plus `D-01` recording the scaffold decision.
- Keep the root to the contract files. Build scripts, live-source dumps, JSON
  extracts and caches go under `_work/` (one-line README) or the project
  `_sandbox/`; `__pycache__` never stays.
- A local source mirror is optional: SAP is the source authority. If the user
  wants one, name the folder in the program README (`src/` or `_work/src/`).
- `related:` is not written at registration. Add one edge only when a real
  semantic relation is known, following `docs/catalog.md` §"Relationship contract".

## INDEX and project README

`memory_check.py` checks every program card stem against the portfolio `INDEX.md`,
so a program without its own row is flagged. Do only these two writes:

- Add one row to the portfolio `INDEX.md` at `<portfolio>/INDEX.md`:
  `| <PROGRAM> | <path to the program folder> | scaffold created |`.
  Do not edit any other row.
- Add one line to `Projects/<PROJECT>/README.md` §Programs:
  `- [<PROGRAM>](<PROGRAM>/README.md) — <one-line purpose>`.

### No FS

Use the `HCL_INTERFACE_QA32` pattern: `fs_version: none`, `fs_file: none`,
`status: draft`; say in §1 that open questions are the scope. closeout needs at
least one REQ and one AC — process gates only, marked as such, e.g. REQ-01 "no
implementation before Q-01 is answered", AC-01 "agent asks instead of guessing".
Never invent a customer requirement. Set `spec_version: 0.1` for a no-FS draft
(`1.0` is for a spec written from an FS). Every REQ row must have a non-empty FS
cell — use `none`; closeout reports an empty cell as an issue.

## Memory card

Create `workspace/memory/projects/<PROJECT>/<program>.md` from the template in
`workspace/memory/projects/README.md`. Name the file exactly `<program>.md` (the
folder name in lowercase) so closeout can resolve the spec path from the stem. If
you add a `Working directory:` line, use the absolute path — closeout passes it to
`Path()` as-is; a repo-relative path would resolve against the toolkit repo, not
the portfolio. Ask for domains in **one** question with three bundles, not a
five-item multi-select:

- `sap-abap, working-method` — recommended default for an ABAP program/class/FM.
- `sap-abap, sap-data, working-method` — when it reads tables or verifies FM data.
- "choose myself" — only then show the real names (`sap-abap`, `sap-data`,
  `sap-gui`, `tooling`, `working-method`).

Prefill the recommendation from the purpose the user already gave. Every name
must resolve under `workspace/memory/knowledge/*.md`; `memory_check.py` reports an
unknown name as an issue. Fill `FS`, `Change type`, `Production`, `Target`,
`Approved scope`, `Stop condition`, `Plan`. Every pointer (`Working directory`,
`Plan`, spec, reports) is an absolute path in backticks with no status text inside
the value: `closeout.py` resolves a relative pointer against `Working directory`,
but a trailing `(draft, not approved)` makes it unreadable. Put the status on the
next line. Then run
`python scripts\specs_sync.py --write` from the toolkit repo.

## Verify or repair an existing program

Read-only first. Report one table (`item | expected | found`):

- required files: `README.md`, `AGENTS.md`, `program.yaml`, `spec.md`,
  `CHANGELOG.md`, `reports/DECISIONS.md`, `spec/source/` (FS or its README);
- `program.yaml` fields from §Create (`kind`, `object_count`, `complexity`,
  `changelog`, `fs`, `fs_version` included);
- folder name = SAP object name, and the memory card `<program>.md` exists;
- `related:` (optional) follows the relationship contract in `docs/catalog.md`:
  closed vocabulary, `authority: hint`, evidence, and a `verified` date no older
  than 90 days. Report stale or malformed edges; never treat one as impact proof.
- the INDEX row and the project README §Programs line;
- root hygiene (contract files only) and FS location.

Repair only approved rows, one at a time. Derive `kind`/`object_count`/
`complexity` with the same rules as §Create and record an override in
`reports/DECISIONS.md`. Never rewrite an old CHANGELOG row, an FS file, or a spec
requirement here. A naming mismatch is one approved change covering the folder,
INDEX row, README link, memory card, `program.yaml` paths and the spec mirror.
Then run `specs_sync.py --write`, `closeout.py --project <PROJECT>/<PROGRAM>`,
`memory_check.py --brief` and `registry_check.py --check --brief`.

## Verify

```powershell
python scripts\closeout.py --project <PROJECT>/<PROGRAM>
python scripts\memory_check.py --brief
python scripts\registry_check.py --check --brief
python scripts\tools_now.py
```

Clean closeout (warnings are human decisions), memory 0 issues and 0 warnings,
registry 0 issues, tools unchanged. No SAP object was created or modified — the
lookup is read-only. Report the exact files written and the lookup result.

## Stop

Any blank answer, existing folder, missing project, unresolved domain, missing
permission, or a request to deploy/connect during registration.
