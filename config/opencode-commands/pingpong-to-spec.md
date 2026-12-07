---
description: Pingpong to spec — manually scan a program's local objects and write spec/TECHNICAL-SPEC.md
---
Manual only. If $ARGUMENTS does not name a program, ask one question: `ต้องการสร้าง technical spec ของโปรแกรมไหนครับ?` — then wait.

Resolve the program under `Projects/<PROJECT>/<PROGRAM>` by a targeted listing of `Projects`; never recursively scan `SAP Projects`. If the program has no `spec/` folder, create it before writing. Check `spec/TECHNICAL-SPEC.md`: if it exists, ask whether to create a new file or overwrite it. Never overwrite `spec.md` — that file is the REQ/AC contract (`templates/spec.md:18-24`).

Scan that program's local source/artifacts only (ABAP includes, DDIC/JSON/XML, dumps, scripts). Do not connect to SAP and do not read another program unless the user names it. Write clean Markdown: purpose/scope, object inventory, data structures, dependencies, processing flow, error/retry semantics, and evidence with `file:line`. Label anything not verified from files as `UNVERIFIED`. The file is for later conversion to Word/PDF; do not attempt conversion here (`pandoc` is not on PATH).

Before writing, ask one question about the save location: default `<program>/spec/TECHNICAL-SPEC.md` or a user-specified local path. Then write, read back, and report the path. This file stays a pointer — no duplicated rules, no new skill.
