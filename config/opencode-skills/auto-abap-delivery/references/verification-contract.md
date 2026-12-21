# Verification contract

Create before `APPROVE AND START` from
[../assets/templates/VERIFICATION_CONTRACT.md](../assets/templates/VERIFICATION_CONTRACT.md);
freeze its hash with the spec and target in the approval package
(`verification_contract_sha256`).

Each requirement row needs: VC id, business outcome, scope/object, precondition,
expected result, verification method, tool and permission, evidence path, status, and a
fallback or manual owner.

Status vocabulary (the same as the per-object matrix in
[evidence-and-uat.md](evidence-and-uat.md)): `PASS`, `FINDINGS`, `NOT_REPORTED`,
`NOT_SUPPORTED`, `NOT_RUN`, `STALE`, plus `MANUAL` for owner-confirmed manual checks.
Activation alone never proves business completion.

Examples (test only the relevant items):
- RAP: CDS/BDEF activation; EML validation rejection; unauthorized update rejected;
  lock conflict; readback persistence; service UI test only if published under
  separate authority.
- Classic SALV: selection filters; no-data result; authorization; foreground/background;
  no mutation; ALV totals and labels.

Reapproval is required when acceptance outcomes or verification authority change
materially. On failure record the root cause and a bounded alternate method; never
silently weaken the pass criteria. The final report lists every VC id with current SAP
evidence, timestamp, SID/client and limitations.
