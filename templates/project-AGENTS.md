# <project> rules

Project memory lives in `memory/projects/<project>/<program>.md`. Read that card at
session start and update its resume card at session end. A long task gets
`plan-<task>.md` next to the program (`templates/plan.md`), pointed at by the card.

## System

| System | Code client | Test client | Destination | Allowed packages |
|---|---|---|---|---|
| <SID> | <client> | <client> | <destination> | <packages> |

## Programs

(empty at first — `sap-program-register` adds one row per program)

## Conventions

Rules every program in this project follows — naming prefixes, object types,
transport rules, client split. These are **this project's** rules, not SAP's: another
project may choose differently, so they are not in the shared knowledge base. Add
one with its date and the decision behind it; if a rule is missing, ask instead of
inferring it.

## Deploy

not yet approved — no writer named, no transport, no production write.

## Session start

1. Read `project.yaml`.
2. Read the active program's card and `spec.md`.
3. Confirm system/client and scope before any SAP call.
