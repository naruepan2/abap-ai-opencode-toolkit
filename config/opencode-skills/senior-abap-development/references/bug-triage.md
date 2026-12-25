# Runtime bug triage

Read when the request is a runtime error, dump, wrong output or unexplained failure
(`SKILL.md` §1). Intake alone never authorizes a write: the Pre-Flight and approval in
§1 still apply before any change.

1. **Read-only evidence first.** Confirm the target system/client, failing
   program/transaction, user and time window. Prefer logs before source blame: ST22
   dump (`sap-st22-dump-analysis` when available), SLG1, job log or gateway/OData log;
   then the source and its callers. Record the exact evidence and its timestamp; if a
   source is unavailable, say so and fall back to static analysis.
2. **Classify each claim.** `VERIFIED` the evidence points at it · `INFERRED` reasoned
   from code but not reproduced · `UNKNOWN` cannot check now. Never present an
   inference as the root cause.
3. **Reproduce or characterize.** Reproduce in the approved environment, or state the
   exact condition under which the failure occurs and what was checked. If
   reproduction is unsafe or impossible, say so.
4. **Fix narrowly.** Propose a fix only after the claim is classified, then run the
   normal Pre-Flight, approval and fresh-read + hash before writing. The fix addresses
   the cause with the smallest change — do not rewrite the symptom.
5. **Verify.** Run the regression test, the negative case and read-back per §5; report
   the claim classes and record anything not run as `UNVERIFIED`.
