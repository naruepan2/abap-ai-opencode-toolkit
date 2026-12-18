# Plan: retire the `sap-gui` MCP, keep `sap-ui-automation`

Status: **draft, not executed** · 2026-12-18 · owner decision: one SAP UI MCP only

## Goal

Remove the `sap-gui` MCP entry and everything that treats it as a live driver, so
`sap-ui-automation` is the only SAP UI automation MCP. `sap-ui-automation` stays
disabled in the steady state (SAP on-demand) with `SAP_WRITE=off`.

Acceptance: `opencode mcp list` has no `sap-gui`; the tool catalog drops the
`sap-gui` namespace (61 tools); `sap-ui-automation` is still configured; registry 0
issues; no active rule names `sap-gui` as a live driver.

## Verified facts

- Entry: `mcp.sap-gui` in `~/.config/opencode/opencode.json`:
  `uvx mcp-sap-gui[screenshots]==0.6.3 --audit-log
  ~/.config/opencode/sap-gui-audit.jsonl`, `enabled: false`.
- **It is running right now** (2026-12-18): 5 processes started 13:37:50
  (`cmd` → `uvx` → `uv tool uvx` → `mcp-sap-gui.exe` → python), from the uv archive
  `...\uv\cache\archive-v0\gigc_GTNrGC0ct0R`. The audit log is 1,184,035 bytes and
  was last written 16:57 today (`sap_get_session_info`, `sap_list_connections`,
  DS4/900, `mcp_client: opencode 2.6.3`) — a picker toggle beats `enabled: false`,
  so another session is using it.
- Package location: uvx cache only (not a `uv tool`, not a global npm package);
  uv cache root `%LOCALAPPDATA%\uv\cache`.
- `sap-ui-automation` lives under `mcp.servers` with `disabled: true`,
  command `npx -y sap-ui-automation`, env `SAP_BROWSER=extension`, `SAP_WRITE=on`.
- Both entries drive SAP GUI; the workspace rule is: never both in one session.

## Decision gates (before any removal)

0. **No running process.** Today the `sap-gui` MCP is in active use by another
   session. Remove the entry only after the user finishes that work. Never kill an
   MCP process to force a reload: the namespace disappears for the rest of the session.
1. **Capability check.** `sap-ui-automation` must cover the UI work done today, or
   the loss is accepted in writing. Known `sap-gui`-first cases: SICF tree config,
   ALV grid read, selection-screen elements, custom toolbar button. Requires one
   SAP session with the user present.
2. **No active consumer.** No running session, automation or run references the
   `sap-gui` namespace.
3. **Audit log.** Archive or delete `sap-gui-audit.jsonl` (owner choice).
4. **Write posture.** Set `SAP_WRITE=off` in the `sap-ui-automation` entry before
   it is enabled for real work.

If gate 1 fails or is uncertain, the fallback is: keep the entry but leave it
`enabled: false` (current state) instead of removing it.

## Steps

- [ ] 1. Back up `opencode.json` to `opencode.json.bak-<date>`; keep a copy of the
      `sap-gui` entry block in this plan or the backup.
- [ ] 2. Capability check (gate 1): enable `sap-ui-automation` for one test
      session, list its tools, try the known cases, then disable it again.
- [ ] 3. Remove the whole `sap-gui` entry from `opencode.json` **only when no
      `mcp-sap-gui` process is running**.
- [ ] 4. Set `SAP_WRITE=off` in the `sap-ui-automation` entry (keep `disabled: true`).
- [ ] 5. Clear the uvx cache: `uv cache clean mcp-sap-gui` (only after step 3 and
      only if no other tool uses it).
- [ ] 6. Archive or delete the audit log (owner choice from gate 3).
- [ ] 7. Restart the opencode service daemon; verify `opencode mcp list` and the
      catalog (expect -61 tools, no `sap-gui` namespace).
- [ ] 8. `registry_check.py --refresh`, then `--check --brief` = 0 issues; commit.
- [ ] 9. Memory:
      - `tool-map.md`: remove `sap-gui` as a live driver; keep `sap-ui-automation`
        as the only GUI driver; keep the historical measure lines.
      - `sap-mcp-upgrade` state file: mark the `sap-gui` entry retired (keep history).
      - Knowledge domain `sap-gui.md`: **keep** (it is still valid SAP GUI knowledge
        for `sap-ui-automation`); update its header if it claims a specific MCP.
- [ ] 10. Rules and skill references:
      - `config/opencode-AGENTS.md` + live `AGENTS.md`: drop `sap-gui` from the
        never-enable list and replace the `sap-gui` work line with the
        `sap-ui-automation` equivalent (`SAP_WRITE=off`, one GUI driver).
      - `sap-mcp-upgrade` registry table: remove the `sap-gui` row (or mark retired).
      - `sap-program-register`: remove the `sap-gui` mention from its example text.
      - `opencode-backup`: check whether it is only a backup path list.
      - Vendor skills that name `sap-gui` (`sap-abap-reverse-engineering`,
        `sap-ui-automation-cli`): report only, never edit (D-25).
- [ ] 11. Close-out: `memory_check.py --brief`, `closeout.py`, `registry_check.py
      --check --brief`; commit the toolkit changes; push.

## Keep

- `knowledge/sap-gui.md` (general SAP GUI automation knowledge).
- Historical documents, reports, `CHANGELOG.md` rows and `Backup/` copies.

## Rollback

Restore the `opencode.json` backup, restart the daemon; uvx re-downloads the
package on the next launch. Registry changes revert with `git checkout`.

## Risks

- **Capability loss** if `sap-ui-automation` lacks a `sap-gui` feature (gate 1).
- Vendor skills that name `sap-gui` become stale and cannot be edited.
- `SAP_WRITE=on` in the `sap-ui-automation` entry is a write risk until changed.
