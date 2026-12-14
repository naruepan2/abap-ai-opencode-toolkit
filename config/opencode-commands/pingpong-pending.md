---
description: Pending digest — read-only list of what waits on the owner
---
Read-only; change nothing. Report one short table with a row per source, and say `none` when a source is empty or missing — never guess.

Collect from the active project only (the card named by the session digest; do not scan every project):
- Corrections inbox: open rows in `workspace/memory/corrections.md` (count and the oldest age).
- Plan blockers: `[~]` todos in the active program's `plan-*.md`, with the blocked question.
- Decision Inbox: `DEC-*` items in the active run folder or program folder, if any.
- Review Queue: `REV-*` items waiting for owner review, if any.
- Restart pending: entries with `restart_pending: true` in `~/.config/opencode/sap-mcp-upgrade-state.json`.
- Open questions: rows marked open in the program `spec.md` (count only).

End with the single most useful next action. If a source file does not exist, write `none (no <source> file)` instead of an error. Keep the whole answer under one screen.
