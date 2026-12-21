# Inspection details

Moved from `SKILL.md` §2. Read when inspecting an object before designing.

## Documentation pre-check

When no target is connected yet — or before a write that depends on release/API state — use
`sap-abap-docs` (`sap_get_object_details`, `abap_feature_matrix`) as a `DOC_EVIDENCE`
pre-check, then re-verify against the connected system; public-cloud classification is not
on-prem evidence.

## Release and language version

Determine the actual release and effective ABAP language version before selecting
syntax or APIs. In multi-root or ADT virtual workspaces use SAP-aware tools for live
objects; do not treat virtual object paths as local files.
