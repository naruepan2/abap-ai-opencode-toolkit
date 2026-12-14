---
description: Skill/command help — what it does and how to use it, read from its SKILL.md or command file
---
If $ARGUMENTS names a skill, resolve it in `registries/skills.json`, then read that skill's `SKILL.md` (repo `config/opencode-skills/<name>/SKILL.md`, installed `~/.config/opencode/skills/<name>/SKILL.md`). The registry can be stale: if the name is not listed, find it by scanning the known roots in order `~/.config/opencode/skills`, `~/.agents/skills`, `~/.copilot/skills`, `~/.claude/skills`, then the repo `config/opencode-skills`. State the owner in the answer: `Pongg` (editable only after approval) or `vendor` (read-only) — never edit a skill while explaining it. If it names a command (for example `pingpong-to-spec`, `pingpong-mode`, `pingpong-partner`), read `config/opencode-commands/<name>.md` instead. Answer in Thai, terse, one table: purpose / how to invoke / steps and details / limits / owner / evidence `file:line`. Never invent usage; if a detail is not in the source file, say `UNVERIFIED`. If the named skill or command cannot be found, reply with `kind: not_found`, a one-sentence hint naming the roots you checked, and the next action (for example: install it or pass the exact name).

If $ARGUMENTS is empty, ask the user one question first: `อยากให้ช่วยอธิบาย skill หรือ command ไหนครับ?` — then wait. Show these example prompts only as hints; do not list the four skills yet:
- `/pingpong-help sap-auditor` — วิธี audit งานที่เสร็จแล้ว
- `/pingpong-help sap-program-register` — ขั้นตอนลงทะเบียนโปรแกรมใหม่
- `/pingpong-help sap-mcp-upgrade` — วิธี bump MCP pin
- `/pingpong-help sap-project-register` — วิธีสร้าง project ใหม่
- `/pingpong-help pingpong-to-spec` — วิธี refresh technical spec แบบ manual (local/ADT)

When answering a named skill or command, end with one short `แนะนำต่อ:` line naming a related skill/command only if the source file references it; otherwise omit. Do not dump all injected descriptions. This file stays a pointer — no duplicated rules, no new skill.
