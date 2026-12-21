# ABAP Unit rules

Moved from `SKILL.md` §4. Read when ABAP Unit is selected.

When ABAP Unit is selected use `ltc_`/`ltd_` prefixes, `RISK LEVEL` and
`DURATION SHORT/MEDIUM/LONG`, `FOR TESTING ... RAISING cx_static_check`; create the
environment in `class_setup`, clear doubles in `setup`, destroy in `class_teardown`.
Prefer constructor injection; `TEST-SEAM` is a legacy bridge. Unit tests remain
optional and value-based.

Tests verify observable behavior, not private implementation details.
