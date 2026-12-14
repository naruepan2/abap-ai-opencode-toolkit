# Ownership map — ours vs cloned

> Snapshot: 2026-12-14 · read-only scan of the installed skill roots on this machine.
> Purpose: know which agent/skill/command we may edit and which are vendor copies that stay read-only.
> Rule: never edit a vendor file in place (global `AGENTS.md`; D-25 in `docs/memory-decisions.md:69`).
> A vendor skill can still be **used**; ownership only decides who may change it.
> **Maintenance rule:** update this file in the same change whenever a skill, agent or
> command is added, removed, renamed or moved (any harness, any root), and re-date the
> snapshot. A stale map is worse than none.

## How this is classified

- **Ours (Pongg-owned):** the name is in `PERSONAL_SKILLS` in `scripts/registry_check.py`, or the agent file name contains `by-pongg`, or the command lives in `config/opencode-commands/`.
- **Cloned / vendor:** everything else found under the skill roots (`~/.config/opencode/skills`, `~/.agents/skills`, `~/.copilot/skills`, `~/.claude/skills`) or the agent roots.
- The script classification can lag: a newly installed skill is "vendor" until it is added to `PERSONAL_SKILLS`.

## Summary

| Area | Total | Ours | Cloned / vendor |
|---|---:|---:|---:|
| Skills · `~/.config/opencode/skills` | 22 | 9 | 13 |
| Skills · `~/.agents/skills` | 52 | 2 | 50 |
| Skills · `~/.copilot/skills` | 38 | 4 | 34 |
| Skills · `~/.claude/skills` | 25 | 0 | 25 |
| Agents · `~/.copilot/agents` | 18 | 5 | 13 |
| Agents · `~/.config/opencode/agents` | 9 | 2 | 7 |
| Commands · `config/opencode-commands` | 6 | 6 | 0 |

## Ours (editable, after approval)

### Skills
- `auto-abap-delivery` (opencode + agents roots)
- `senior-abap-development` (opencode + agents roots)
- `sap-auditor`, `sap-mcp-upgrade`, `sap-program-register`, `sap-program-unregister`, `sap-project-register`, `sap-project-unregister`, `sap-data-verify`
- `opencode-backup` (repo source; no installed copy found in the opencode root)

### Agents (`*-by-pongg`)
- Copilot: `abap-auto-delivery-by-pongg`, `abap-developer-by-pongg`, `sap-abap-reverse-engineer-by-pongg`, `sap-se38-report-tester-by-pongg`, `sap-st22-dump-analysis-by-pongg`
- OpenCode: `abap-auto-delivery-by-pongg`, `abap-developer-by-pongg`

### Commands
`auto-abap-delivery`, `opencode-backup`, `pingpong-help`, `pingpong-mode`, `pingpong-partner`, `pingpong-to-spec`

## Cloned / vendor (read-only)

### `~/.config/opencode/skills` (13)
`abap-runtime-analysis`, `abap-skills`, `sap-abap-reverse-engineering`, `sap-engineering`, `sap-fiori-guidelines`, `sap-log-reference`, `sap-odata-cli`, `sap-troubleshooting`, `sap-ui-automation`, `sap-ui-automation-cli`, `sap-ui-automation-setup`, `sap-ui-workflow-authoring`, `thai-humanizer`

### `~/.agents/skills` (50)
`alv-to-rap-converter`, `analyze-chat-session`, `bootstrap-system-context`, `caveman`, `codebase-design`, `convert-ui5-to-fiori-elements`, `create-arc1-extension`, `debug-slow-sql`, `domain-modeling`, `explain-abap-code`, `generate-abap-unit-test`, `generate-analytics-star-schema`, `generate-cds-analytical-query`, `generate-cds-unit-test`, `generate-rap-logic`, `generate-rap-service`, `generate-rap-service-researched`, `grill-with-docs`, `grilling`, `improve-codebase-architecture`, `migrate-custom-code`, `migrate-segw-to-rap`, `modernize-ui5-app`, `orca-cli`, `orca-computer-use`, `orchestration`, `pingpong-help`, `pingpong-to-spec`, `ponytail`, `ponytail-review`, `research`, `sap-abap`, `sap-abap-cds`, `sap-abap-reverse-engineering`, `sap-clean-core-atc`, `sap-migration-dossier`, `sap-object-documenter`, `sap-se38-report-tester`, `sap-st22-dump-analysis`, `sap-transport-overview`, `sap-transport-review`, `sap-ui-automation`, `sap-ui-automation-cli`, `sap-ui-automation-setup`, `sap-ui-workflow-authoring`, `sap-unused-code`, `sapui5`, `setup-abap-mirror`, `skill-version-scan`, `writing-for-agents`

### `~/.copilot/skills` (34)
`abap-debugging`, `abap-development`, `abap-runtime-analysis`, `abap-testing-quality`, `alv-to-rap-converter`, `arc-1-add-sap-system`, `capture-lesson`, `cds-development`, `clean-core-decision-gates`, `clean-core-extensibility`, `kit-backup`, `long-task-control`, `mcp-surface-audit`, `pingpong-help`, `pingpong-mode`, `pingpong-partner`, `pingpong-to-spec`, `rap-development`, `rap-lifecycle`, `rap-service-delivery`, `sap-abap-reverse-engineering`, `sap-adam-external-debug`, `sap-evidence-audit`, `sap-new-program`, `sap-new-project`, `sap-new-record`, `sap-sdlc-orchestration`, `sap-standard-api-analysis`, `sap-transport-release`, `sap-ui-automation`, `sap-ui-automation-cli`, `sap-ui-automation-setup`, `sap-ui-workflow-authoring`, `sap-webgui-fallback`

### `~/.claude/skills` (25)
`analyze-chat-session`, `bootstrap-system-context`, `convert-ui5-to-fiori-elements`, `create-arc1-extension`, `debug-slow-sql`, `explain-abap-code`, `generate-abap-unit-test`, `generate-analytics-star-schema`, `generate-cds-analytical-query`, `generate-cds-unit-test`, `generate-rap-logic`, `generate-rap-service`, `generate-rap-service-researched`, `migrate-custom-code`, `migrate-segw-to-rap`, `modernize-ui5-app`, `ponytail`, `ponytail-review`, `sap-clean-core-atc`, `sap-migration-dossier`, `sap-object-documenter`, `sap-transport-overview`, `sap-transport-review`, `sap-unused-code`, `setup-abap-mirror`

### Agent files (vendor)
- Copilot: `abap-developer`, `abap-runtime-debugger`, `hana-cloud-hdi-specialist`, `rap-service-developer`, `sap-advanced-event-mesh-administrator`, `sap-btp-infrastructure-admin`, `sap-bw-datasphere-migration-specialist`, `sap-datasphere-developer`, `sap-devops-observability-specialist`, `sap-integration-architect`, `sap-integration-developer`, `sap-process-automation-developer`, `sap-solution-architect`
- OpenCode: `abap-developer`, `abap-runtime-debugger`, `hana-cloud-hdi-specialist`, `rap-service-developer`, `sap-integration-architect`, `sap-integration-developer`, `sap-solution-architect`

## Notes

- **Derivative `pingpong-*` skills** under `~/.agents/skills` and `~/.copilot/skills` are copies of our commands. They are not in `PERSONAL_SKILLS`, so the scan lists them as vendor; treat them as ours, but the canonical source is `config/opencode-commands/` and they should not be edited in place without approval.
- **Repo vs installed:** `config/opencode-skills/` in the repository holds our 10 sources; the installed roots are copies. Edit the repo copy, then sync the installed copy (they can drift).
- **Other harnesses:** Copilot/Claude/agents copies stay separate by D-25. Do not copy between roots to "unify".
- **MCP servers** are configured entries, not cloned files; they are out of scope for this map.
