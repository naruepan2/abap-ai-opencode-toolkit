---
description: Pingpong to spec — manual, user-invoked only; refresh a program's technical spec from local files or SAP via ADT
---
Manual only — never auto-trigger from ordinary requests.
Every question below (program, scan source, create-new vs overwrite, save location) is asked through the **Question UI popup** (`question` tool), one question at a time, with short options, a recommended option first, and the explanation in the question text. Never ask these as plain chat text when the UI is available; if the UI is unavailable, fall back to plain text and say so.

If $ARGUMENTS does not name a program, ask `ต้องการสร้าง technical spec ของโปรแกรมไหนครับ?` and wait.

Resolve the program under `Projects/<PROJECT>/<PROGRAM>` by a targeted listing of `Projects`; never recursively scan `SAP Projects`. If the program has no `spec/` folder, create it. Find generated specs in `spec/` by frontmatter `generated_by: pingpong-to-spec`. If none exists, create one; if one or more exist, ask create-new vs overwrite. On overwrite, write over the chosen file. On create-new, default to `<program>_<YYYYMMDD>_<HHMMSS>.md`.

Ask the scan source with this explanation: **local files** = fast, offline, evidence is local `file:line`, but the copy may be stale versus the system; **SAP via ADT** = live source/DDIC, authoritative for system state, needs the user to name system + client, and is read-only. Suggest local for a first draft or routine refresh; suggest ADT before UAT/transport or when the document must reflect the live system. If the user chooses ADT, run `python scripts/tools_now.py` first, never enable a server at session start, and if local and ADT disagree, cite both and label the divergence `UNVERIFIED`.

Use the structure in `docs/auto-abap-delivery/UNIFIED-ABAP-TECHNICAL-SPEC-TEMPLATE.md`: keep only applicable sections, remove every `{{...}}` token and N/A filler, and label each statement `Verified Fact` / `Proposed Design` / `Assumption` / `Unknown`. Diagrams are optional (1-3 max) and only when they communicate structure, flow, data lineage or sequence more clearly than a table; every node and arrow must come from verified objects, mark proposed or assumed nodes `[Proposed]`/`[Assumption]`, never infer cardinality from naming, and keep the Mermaid source as the source of truth. Rendering is not validated here (no Mermaid CLI) and Appendix B is future publishing guidance only — do not convert. Read but never modify `CHANGELOG.md`, `reports/DECISIONS.md` and root `spec.md`; compare the newest CHANGELOG version with `implemented_version` in `spec.md` and report drift as `UNVERIFIED` without changing those files. Write Markdown only — no Word/PDF conversion.

Before writing, ask the save location: default `<program>/spec/` or a user-specified local path. Then write, read back, and report the path, the scan source used, and any drift found. This file stays a pointer — no duplicated rules, no new skill.
