---
name: sap-project-register
description: Register a new SAP project in the OpenCode workspace: project folder, manifests, README/AGENTS, archive/sandbox, portfolio INDEX, optional disabled MCP profile, and an empty project-wide PROG template folder (one template.md manifest). Use for "register new project", "onboard project". Asks for every unknown; never creates a program, deploys, or connects to SAP.
---

# SAP project register

Project-level scaffold only. One project per call. No program folder.

Read the shared contract in `abap-ai-opencode-toolkit/docs/catalog.md` §
"Registration contract — shared by both register skills", plus
`Projects/README.md` and `config/opencode-sap/profiles.example.json`.
If any is missing, stop and report it.

## Ask at invocation

Follow "Question mode" in the shared contract: one question at a time via the
`question` tool, restate known values first, validate each answer before the next,
and stop on a blocker. Batch answers only if the user asks for it. Never guess a
SID, URL, destination, test client, or allowed packages. Do not ask for a TR or an
owner: no program or SAP object exists yet, and owner is not a registration input.
Write `transport: none`. Get explicit permission before writing outside the current
project.

## Create — `Projects/<PROJECT>/`

Only when the folder does not exist. If it exists, switch to §Verify or repair
below instead of scaffolding twice (and use `sap-program-register` for a program
inside it).

- `README.md` — System, Code client, Test client, Transport (`none`), and a Programs
  list (empty at first). Use `Projects/README.md` §"Project README template".
- `AGENTS.md` — scope, System table, empty Programs section, §Conventions with
  "add with date and decision; ask, do not infer", §Deploy "not yet approved",
  §Session start. Copy `abap-ai-opencode-toolkit/templates/project-AGENTS.md`
  — a dedicated project template. Do **not** copy `templates/AGENTS.md`: that file
  is a pointer with three fenced blocks (global, program, project).
- `project.yaml` — `project`, `system`, `code_client`, `test_client`,
  `allowed_packages` (so the program skill can decide about a TR),
  `transport: none`, `archive: _archive`, `sandbox: _sandbox`, `scope: project`.
- `_archive/README.md`, `_sandbox/README.md` — one line each. No shared
  archive/sandbox under `Projects`.
- `templates/prog/README.md` — the project-wide PROG template folder. Create it
  with the README only; ask **one** question: "มี PROG template กลางของ project ไหม?".
  If yes, the user places one manifest (`template.md`) plus its `.abap` parts here.
  If no, leave the folder empty — the program skill falls back to the built-in SALV.
  Never copy a template in, never choose one for the user, and never create an
  empty `template.md`. Record the answer and the folder path in the project
  README and `AGENTS.md` §Conventions with a date.

## INDEX and MCP profile

- Add the project row to the portfolio `INDEX.md` at `<portfolio>/INDEX.md`.
- For a new system only: add `<project>-<client>` to
  `~/.config/opencode/sap/profiles.json` using `profiles.example.json`; fields
  `url`, `client`, `user`, `system_id`, `destination`, `language`, `tls_ca`,
  `allowed_packages`. No password field.
- For each chosen engine add one **disabled** entry to
  `~/.config/opencode/opencode.json` using the existing `sap-mcp.ps1` shape:
  `-Profile <project>-<client> -Engine ai-dev` or `-Engine arc1`,
  `"enabled": false`.
- Run `python scripts\registry_check.py --refresh` in the toolkit repo, then
  `--check --brief`. Tell the user to store the password himself only when he wants
  to use the profile.
- To use the profile later: set `"enabled": true` in `opencode.json` **by editing the
  file**, store the secret with `store-sap-secret.ps1`, then restart the service
  daemon. Toggling the switch in the OpenCode UI changes the running daemon's state
  only — it is not written back to the file and is lost on restart. Do not enable
  during registration.

## Verify or repair an existing project

Read-only first. Report one table (`item | expected | found`) for:

- `project.yaml`: `project`, `system`, `code_client`, `test_client`,
  `allowed_packages`, `transport`, `archive`, `sandbox`, `scope`. Report a missing
  `allowed_packages` and a legacy `owner` or non-`none` project transport; never
  add or drop a field without approval.
- `README.md`: System table and Programs list. `AGENTS.md`: Scope, System,
  Programs, Conventions, Deploy, Session start.
- `_archive/README.md`, `_sandbox/README.md`, `templates/prog/README.md`, and the
  project row in portfolio `INDEX.md`.

Repair only the rows the user approves, one at a time; keep every other byte.
Never rename the project folder or rewrite a program's manifest here. After a
repair run `registry_check.py --refresh` and `closeout.py`.

## Verify

```powershell
python scripts\closeout.py
python scripts\registry_check.py --check --brief
```

Registry 0 issues. No program was created; no SAP object was touched. Report the
exact files written and say: next step is `sap-program-register` for each program.

## Stop

Any blank answer, existing folder, missing permission, unresolved domain, or a
request to deploy/connect during registration.
