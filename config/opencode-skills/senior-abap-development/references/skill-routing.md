# Specialist skill routing

Moved from `SKILL.md` §4. Read when a task needs a specialist skill.

Load only the guidance the task needs (availability varies by host; disclose gaps):
`sap-abap` (language/SQL/OO/EML/DDIC/ABAP Unit), `sap-abap-cds`, `sap-clean-core-atc`,
`generate-rap-service` or `generate-rap-service-researched`, `generate-rap-logic`,
`generate-abap-unit-test`, `sap-se38-report-tester`, `sap-abap-reverse-engineering`,
`explain-abap-code`, `ponytail` and `ponytail-review`. For a dump or runtime failure,
start with `sap-st22-dump-analysis` (ST22) and `abap-runtime-analysis` where available,
following [bug-triage.md](bug-triage.md). For performance, verify the target database
first, then use `debug-slow-sql`, following the progress rule in `SKILL.md` §4. For
factual SAP lookups follow the `DOC_EVIDENCE` pre-check in §2 (docs MCP before general
web search). For a multi-slice run hand off to `auto-abap-delivery`.
