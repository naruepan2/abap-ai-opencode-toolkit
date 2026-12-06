---
description: Skill help — what a skill does and how to use it, read from its SKILL.md
---
If $ARGUMENTS names a skill or a topic, resolve it in `registries/skills.json`, then read that skill's `SKILL.md` (repo `config/opencode-skills/<name>/SKILL.md`, installed `~/.config/opencode/skills/<name>/SKILL.md`). Answer in Thai, terse, one table: purpose / how to invoke / steps and details / limits (vendor skills are read-only) / evidence `file:line`. Never invent usage; if a detail is not in `SKILL.md`, say `UNVERIFIED`.

If $ARGUMENTS is empty, ask the user one question first: `อยากให้ช่วยอธิบาย skill ไหนครับ? (พิมพ์ชื่อ skill หรือหัวข้อ)` — then wait. Show these example prompts only as hints; do not list the four skills yet:
- `/pingpong-help sap-auditor` — วิธี audit งานที่เสร็จแล้ว
- `/pingpong-help sap-program-register` — ขั้นตอนลงทะเบียนโปรแกรมใหม่
- `/pingpong-help sap-mcp-upgrade` — วิธี bump MCP pin
- `/pingpong-help sap-project-register` — วิธีสร้าง project ใหม่

When answering a named skill, end with one short `แนะนำต่อ:` line naming a related skill only if `SKILL.md` references it; otherwise omit. Do not dump all injected descriptions. This file stays a pointer — no duplicated rules, no new skill.
