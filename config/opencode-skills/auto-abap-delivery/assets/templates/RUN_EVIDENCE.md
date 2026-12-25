# Run Evidence

## Run and Approval Identity
## Objects, Source Hashes and Activation
## Per-object Syntax/ATC/AUnit
## Runtime and Client Evidence
## Reconciliation and Repair
## Manual Gaps
## Metrics (measure, never infer)
Provider-reported tokens per phase (see `assets/templates/TOKEN_TELEMETRY.json`):
input_uncached / input_cached / cache_write / output / reasoning, plus subagent_total,
tool_calls, retry_calls, wall_seconds and cost. `completion` is verified slices over
planned slices; `verification_coverage` is contract checks with evidence over required
checks.
Also: p95 latency, owner interrupts, repair loops, duplicate writes, stale evidence
accepted, verified slices completed, escaped defects, time-to-UAT, VC pass rate and
safety violations. Cached input still occupies context capacity and counts against the
budget even when the provider discounts it.
Unknown is `NOT_REPORTED`, never zero. Character counts go in a separate line -
characters are not tokens.
## Completion State
## Learning Candidates
