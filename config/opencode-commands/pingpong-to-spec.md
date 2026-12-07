---
description: Pingpong to spec — manual, user-invoked only; refresh a program's technical spec from local files or SAP via ADT
---
Manual only — never auto-trigger from ordinary requests. If $ARGUMENTS does not name a program, ask one question: `ต้องการสร้าง technical spec ของโปรแกรมไหนครับ?` — then wait.

Resolve the program under `Projects/<PROJECT>/<PROGRAM>` by a targeted listing of `Projects`; never recursively scan `SAP Projects`. If the program has no `spec/` folder, create it. Find generated specs in `spec/` by frontmatter `generated_by: pingpong-to-spec`. If none exists, create one; if one or more exist, ask create-new vs overwrite. On overwrite, write over the chosen file. On create-new, default to `<program>_<YYYYMMDD>_<HHMMSS>.md`.

Ask one question about the scan source, with this explanation: **local files** = fast, offline, evidence is local `file:line`, but the copy may be stale versus the system; **SAP via ADT** = live source/DDIC, authoritative for system state, needs the user to name system + client, and is read-only. Suggest local for a first draft or routine refresh; suggest ADT before UAT/transport or when the document must reflect the live system. If the user chooses ADT, run `python scripts/tools_now.py` first, never enable a server at session start, and if local and ADT disagree, cite both and label the divergence `UNVERIFIED`.

Use the structure in `docs/auto-abap-delivery/UNIFIED-ABAP-TECHNICAL-SPEC-TEMPLATE.md`: keep only applicable sections, remove every `{{...}}` token and N/A filler, and label each statement `Verified Fact` / `Proposed Design` / `Assumption` / `Unknown`. Read but never modify `CHANGELOG.md`, `reports/DECISIONS.md` and root `spec.md`; compare the newest CHANGELOG version with `implemented_version` in `spec.md` and report drift as `UNVERIFIED` without changing those files. Write Markdown only — no Word/PDF conversion.

Before writing, ask one question about the save location: default `<program>/spec/` or a user-specified local path. Then write, read back, and report the path, the scan source used, and any drift found. This file stays a pointer — no duplicated rules, no new skill.
