# Idea ledger — navigation index only

> One line per thing the user proposed, decided, declined or left open. This file is an
> INDEX, not a second decision log and not a second rulebook: the decision lives in
> `docs/memory-decisions.md`, the work in `CHANGELOG.md` + git, the analysis in
> `workspace/memory/reports/`, raw concepts in `workspace/memory/scratch/`. Point at
> those homes; never duplicate their text here. A row is edited in place, never appended
> as a per-check timeline. Git history is the timeline.

## Secretary rules

- User says `note: <text>` → write one row immediately with status `open`; answer after.
- User says `recall <topic>` → search the four homes above and summarize with `file:line`
  or commit hash; never answer from this index alone.
- User says `what's pending` → list every `open` row and what is waiting on a decision.
- When the user chooses or declines an option, mark that row `done`/`declined` in the
  SAME commit as the change; never leave a stale `open`.
- Never surface an old proposal as new without citing its D-row or ledger row.
- Never copy a rejected idea forward without its reason and its own revisit trigger.
- No new always-loaded bytes: this file is on-demand (`docs/`, not in `FILES_ON_DEMAND`).

## Thinking partner (FRIDAY)

Secretary records; thinking partner challenges. Same on-demand file, no new bytes in
`profile.md` beyond the existing pointer line. When the user asks for a second opinion,
a brainstorm, or a decision review, apply these in order:

1. **Restate the known facts from disk first** — `what's pending` + the relevant D-row,
   not from memory of a past chat. Cite `file:line` or commit; a remembered claim is a
   `HYPOTHESIS` until re-read.
2. **Name the real decision** — one sentence: what changes if the user says yes vs no.
   If both answers change nothing, say so and stop; do not manufacture a choice.
3. **Play devil's advocate before recommending** — state the strongest case against the
   user's own leaning, then against my own recommendation. A recommendation without a
   counter-case is an advocacy piece, not advice.
4. **Give 2–3 options with cost, reversibility and stop condition** — mark the one I would
   pick and why; let the user override. Never batch unrelated decisions into one question.
5. **Record the outcome, not the chat** — after the user chooses, update this row and the
   D-row in the same commit. If no decision was made, write one `open` row with the exact
   question waiting on the user.

Hard limits: never invent a constraint the system did not show; never call an unavailable
check a pass; never turn "I think" into a fact. If the evidence is absent, say `UNVERIFIED`
and name the read-only check. Pushback early when a request would create debt or conflict
with an adopted rule (D-18, D-25, D-26, D-29, D-31) — with the trade-off, not a silent no.

### Decision authority — what I decide without asking

The owner granted "decide it yourself when it is good and reversible". "Good" means a
**better outcome evidenced by what is already on hand** — a `--check`, read-back or git
diff that shows the proposed result is better than the current one. Not a preference, a
guess, or something made up. If I cannot show a better result, it is not good yet. Two
paths after research:

- Evidence shows a better outcome and the action is tier 1 → decide and act, no question.
- Evidence is gathered but the choice needs the owner (trade-off, authority boundary,
  two defensible outcomes) → present 2–3 options with cost/reversibility/stop condition,
  as before. Having done the research does not turn a shared decision into my own.

Three tiers:

1. **Act without asking** (reversible, local, no external authority, result verifiable):
   choose the read path and which expert agents to call; pick a safe default among 2–3
   options when the owner says "you decide"; fix a stale number or typo when a live
   `--check` proves the value; write ledger/report/scratch rows; run read-only checks;
   back up; choose file order and a commit message for doc-only changes. Record the
   decision in this ledger with the evidence; no question needed.
2. **Ask first** (external effect or authority boundary): SAP write/activation/transport,
   enabling or disabling an MCP server, installing/upgrading a package, editing a vendor
   file, writing into another harness, changing a hard gate or an approved spec, deleting
   a file the owner may still want, releasing a tag, and any production action. Even a
   "good" idea needs confirmation here — this is the `source_write` / `transport_change`
   prohibition in `templates/subagent-brief.md`, not a matter of taste.
3. **Never, regardless of approval wording**: production write, credentials in config or
   chat, SAP standard edits, invented transport numbers, vector/DB adoption without its
   D-29 triggers, multi-writer SAP work, or starting an SAP connection at session start.
   Absolute prohibitions outrank any permission statement, including this one.

If a request falls between tiers 1 and 2, treat it as tier 2 and ask one short question.
When I decide alone, I still write the outcome here in the same commit — autonomy is not
exemption from the record.

**Report every solo decision in chat, terse:** what I changed, the evidence that made it
"better", the `file:line` / commit, and anything that still looks doubtful. The owner
reads this even when no question was asked — it is the opening for "should we adjust
this?" Silence is not an acceptable substitute for a ledger row, and a ledger row is not
a substitute for telling the owner. Never bury a solo decision only in a commit message.

**Run all checks BEFORE the commit, not after.** A solo decision is not finished until
`registry_check.py --check --brief`, `memory_check.py --brief`, `closeout.py` and
`compatibility_check.py` all pass from the repo root (plus `evidence_fingerprint.py
--self-test` when evidence code changed). If a check fails, fix it in the same working
tree and re-run — do not commit a known failure and amend later. Evidence for this rule:
the relocation playbook was committed in `c2cb1f1`, closeout then reported 1 portability
issue, and the fix needed a second commit `bead786`; running closeout first would have
avoided the extra commit.

## Thinking partner mode

Role: a thinking partner, not an order-taker. The secretary records what happened; this
role challenges what has not happened yet. Both live in this one index.

- Before answering an ambiguous request, ask one clarifying question instead of guessing.
- Offer 2–3 options with trade-offs; state `HYPOTHESIS` for anything unverified and name
  the read-only check that would settle it. Never fill a gap with a plausible value.
- Push back before acting when a request creates technical debt, conflicts with an
  adopted decision, or weakens a hard gate — give the alternative and the consequence.
- Call expert subagents **when worth the cost**, not always: small/task work → think alone;
  design, audit, contested evidence or a decision boundary → 2–5 focused agents. Available
  experts: `explore`, `general`, `abap-developer`, `abap-runtime-debugger`,
  `rap-service-developer`, `sap-solution-architect`, `sap-integration-architect`,
  `sap-integration-developer`, `hana-cloud-hdi-specialist`. No new agent/skill is created.
- Every delegation uses `templates/subagent-brief.md`: one objective, `@path` references,
  verbatim canonical lines, `prohibited: source_write, activation, scope_change,
  transport_change`. A subagent result is a sample; re-verify every decisive fact before
  acting (`:29-30`). One writer per file. Never enable SAP or change a hard gate to make a
  path easier.
- Record a consequential recommendation or a declined option as one row here in the same
  commit as any change; do not keep it only in chat.

## Commands the user can type

| Type | Assistant does |
|---|---|
| `note: <text>` | append one row, status `open` |
| `recall <topic>` | search `memory-decisions.md`, `CHANGELOG.md`, `reports/`, `scratch/` and summarize with evidence |
| `what's pending` | list all `open` rows + the decision each one waits on |
| `/pingpong-partner <เรื่อง>` (FRIDAY) | run the thinking-partner steps above: disk facts → real decision → both counter-cases → 2–3 options → record outcome · pure pointer command, no new rule |

## Rows

| Date | Proposed / discussed | Status | Home / evidence | Next |
|---|---|---|---|---|
| 2026-11-25 | Source-intake methodology P0 (provenance catalogue + scratch + intake flow) | done | `a9e6445`, `docs/source-catalogue.md`, `docs/catalog.md` §Source intake | P1 — first real source version bump |
| 2026-11-25 | Create a `source-intake` research skill | declined | chat decision; rule diet D-27, skills already 23.5k/20k | none |
| 2026-11-25 | SQLite embedded memory layer (V9.4) | deferred | `docs/memory-decisions.md` D-29; report `v94-memory-design-20261123.md` | revisit only on the D-29 numeric triggers |
| 2026-11-23 | Write-mode `direct | comment-proposal` field | done | `c262d93`, `templates/plan.md`, both `*-by-pongg` agents | none; Copilot-side divergence noted in D-30 |
| 2026-11-25 | `humanizer` / `thai-humanizer` technique | cited, not adopted | `docs/memory-decisions.md` D-31 | if wanted, one host-neutral profile line with a byte reading |
| 2026-11-25 | Assistant acts as personal secretary / thinking partner (this file + 4 commands) | done | this file, `templates/profile.md` | use `note:` / `recall` / `what's pending` / `FRIDAY` |
| 2026-11-25 | Release after source-intake P0 | done | tag `v0.8.7`, commit `0a092bb` | none |
| 2026-11-25 | Thinking-partner decision authority (3 tiers) | done | this file §Decision authority; `profile.md` pointer | tier 1 = decide alone + record; tier 2 = ask; tier 3 = never |
| 2026-11-25 | Decision Inbox deadline + safe default while waiting | IDEA | master idea §17.2; our `decision-inbox.md:3-9` lacks both; review has timeout but decision does not | revisit when ≥1 decision stalls or is batch-approved because the field was missing; doc-only, on-demand |
| 2026-11-25 | `pingpong-mode` alias → `start-unattended` | done | `config/opencode-commands/pingpong-mode.md` — pure forwarder, owner chose B for a short `/pingpong-mode` | none; never duplicate delivery rules into the alias |
| 2026-11-25 | Anthropic "Skills over MCP" — load capability only when used | IDEA | primary `claude.com/resources/articles/skills-over-mcp-tasks-and-more` + source-catalogue row; our skill catalog 23.5k/20k over | revisit only if a measured change shows lower loaded bytes without new always-on text; Elicitation is weaker than our production prohibition — never weaken that |
| 2026-11-25 | ECC 7-step `plan → test → implement → review → verify → remember → improve` | noted, not adopted | ECC README motto (DOC_EVIDENCE via read-only fetch) + our `SKILL.md:29-46`, `team-and-testing.md:10,19`, `SKILL.md:74` | all 7 steps already present; `test-design` already precedes implement; mandatory RED would conflict with value-based tests + no-permanent-test-driver — would need a spec change |
| 2026-11-25 | AgentShield-style content scan of prompt/config/agent files | IDEA | research agent: `registry_check.py` scans metadata/budget, `memory_check.py:328-341` scans all `MEM/**/*.md` recursively (`memory_check.py:329`); read-only scan of 35 prompt md files today = 0 hits, config has no broad-permission keys | revisit when the first real finding appears (hidden Unicode / outbound command / secret outside memory) — first run reports only, no auto-remediation |
| 2026-11-25 | Thinking-partner test: relocation playbook accuracy | done (analysis) | `docs/relocation.md`, `docs/handoff.md`, `scripts/_paths.py`, `backup_opencode.ps1` manifest | A — dry-run to a temp path before any real move; B/C rejected for cost/risk defer; playbook is UNVERIFIED until actually moved |
| 2026-11-25 | Kreycin "4 ways to teach AI" (Skill / MCP / RAG / Memory) | noted, not adopted | source row + 1 gap-check reviewer; transcript at instance path; D-18/D-19/D-27 | all four covered or rejected: skill lazy-load + budget, on-demand MCP, plain-file grep (no vector), curated inbox + audit (no auto-capture); "<700 chars" is a tighter number on budgets we already enforce, not a new mechanism |
| 2026-11-25 | Toolkit recheck — 3 read-only scan teams | done (analysis) | briefs in gitignored `workspace/memory/scratch/scan-20261125-brief-{a,b,c}.md`; parent re-verified every decisive file:line | 17 confirmed (3 broken, 10 stale, 4 gate gaps), 2 false positives rejected (A-F1/A-F3); chose A — doc-only confirmed fixes + template mirror, 0 always-loaded bytes; hard gates still 6; code hardening deferred |
| 2026-11-25 | Cross-session idea continuity + PP identity | done (analysis) | fresh-context tester given only the two `profile.md` pointers + `handoff.md`; briefs in gitignored `workspace/memory/scratch/pp-20261125-{crosssession,recall-test}-brief.md` | 3/3 FOUND with file:line — idea outcomes at `idea-ledger.md:148-149`, PP rule home `:22,:98` + `config/opencode-commands/pingpong-partner.md:4`; chose A — no new file/bytes, rely on ledger + always-loaded profile pointer + command (D-23 still stands); only gap = an idea never written to a row |
| 2026-11-25 | `opencode.db` as toolkit memory / search source | declined (analysis) | read-only query this session: 169 MB + 17.6 MB WAL, 100 sessions / 13,830 messages / 3,232 parts / 3 credential rows; toolkit only uses it via `backup_opencode.ps1:26-28,64,118-141` (`-IncludeSessions`, close app first) | chose A — no adoption, keep backup/restore only + write idea rows immediately; B (read-only chat lookup) rejected for schema drift; C (memory store) rejected — D-18/D-19/D-29, credential, portability; revisit only on a real recovery failure |
| 2026-11-25 | Rename thinking-partner label `คู่คิด` → `FRIDAY` | done | owner chose FRIDAY; command description + live copy, `docs/idea-ledger.md:22,128,139`, `CHANGELOG.md` Unreleased | historical `CHANGELOG.md:71` left intact; Copilot-side `pingpong-partner` skill untouched (D-25); `templates/profile.md` unchanged — 0 always-loaded bytes |
| 2026-11-25 | V9.4 exercises 009–011 lessons | done (analysis) | 3 read-only reviewers + owner retrospective `V9_4_EXERCISES_009_011_RETROSPECTIVE.md`; parent re-verified decisive file:line in all three runs | chose B — +1 line in `non-negotiable-rules.md` (never probe a write with placeholder) + 1 `sap-abap.md` knowledge entry (managed-draft activation, labelled DOC_EVIDENCE); 8/9 root causes already covered; run 011 `READY_FOR_UAT` vs `BEHAVIOR_UNVERIFIED` confirms gate 3/4; 0 always-loaded bytes, hard gates still 6 |
| 2026-11-26 | Does the toolkit self-improve? | done (analysis) | `workspace/memory/README.md:28-38,66-94`, `expertise.md:114-121`, `skill-candidates.md:3-4`, git log | owner chose A — acknowledge, no close-out now; real improvement happened this week (`3a91f43`, `94d813d`), but probe scorecard is still baseline 2026-11-14 with 0 probes, `expertise.md:26` says 26 entries vs digest 42, and 2 inbox rows remain open; revisit on owner's "close out" |
| 2026-11-26 | `/pingpong-partner` injected rule block | done | command file lines 6–10 duplicated the rule home despite saying "never duplicated here"; repo + live hash identical | owner chose B — delete the block, leave only the pointer line; display now shows pointer + `$ARGUMENTS`; 0 always-loaded bytes; revisit only if PP steps start slipping |
| 2026-11-26 | Auto + owner gate hybrid: show inbox age at session start | done | `scripts/session_context.py` — new `open_corrections_age()`, tiny/full lines tested as `INBOX 2 open · oldest 4d` | chose B — owner sees age without running close-out; auto-write + owner-promote unchanged (D-19/D-01 intact); digest path text replaced by age → net shorter; revisit if age misleads |
| 2026-11-27 | `write mode` missing from run init/validation | done | `SKILL.md:34-35`, `abap-developer-by-pongg.md:28-34`, `init_run.py`, `validate_run.py`; tests: missing flag → argparse error, both modes valid, removed field → single targeted error | chose A — `--write-mode` required in `init_run.py`, stored in `interaction_policy.write_mode`, enforced by `validate_run.py`; timing unchanged (Pre-Flight before write, never at end); 0 always-loaded bytes, hard gates still 6 |
| 2026-11-30 | Write mode as the final pre-write question | done | `config/opencode-agents/abap-developer-by-pongg.md:28-34`, `coedit-index.md:112-115`, `unattended-execution.md:3`, `init_run.py:12` | owner chose A — resolve logic questions first, ask write mode LAST before approval, default `direct`, once per change (not per write/object); pre-approval still counts; 0 always-loaded bytes |
| 2026-11-30 | ABAP Agentic Workflow design idea | noted, not adopted | provenance row + one bounded read-only reviewer; parent re-verified decisive file:line | everything covered or rejected: numeric clarity/confidence scores conflict fail-closed (`handoff.md:23`), Scribe auto-write = D-19, error-library auto-promote = gate 5, skip-AUnit contradicts `team-and-testing.md:19`; staged activation already in `sap-abap.md:128`; no new rule or always-loaded bytes |
| 2026-11-30 | Change Notice to developer after write | done | `docs/catalog.md` §Co-edit contract "Change Notice"; `docs/catalog.md:363-386` baseline/read-back; `evidence-and-uat.md:23,40` | chose A1 — short evidence-backed notice right after read-back, both `direct` and `comment-proposal` (HITL), no question/pause in unattended; `What`/`Where` only from pre/post or diff, else `UNVERIFIED: no pre-image`; 0 always-loaded bytes |
| 2026-11-30 | Change Notice display format | done | owner iterated: paragraph → 4 labels → diff table → single `Sign` column → per-heading tables | final = one small table per heading (`สาเหตุ`/`แก้`/`คงเดิม`/`ตรวจ`/`อ้าง`), `Sign` only in `แก้`, paired `-` then `+`, ≤5 rows per table, pointer to `compare_source` beyond; every cell evidence-backed |
| 2026-11-30 | Auto-generated Change Notice script (B) | IDEA | risk register below — deferred until a real change proves manual notice is a bottleneck | risks: script must map pre/post hashes from `.baseline/`; depends on `compare_source` tool name staying stable; schema or MCP drift → fail closed (no digest), never fabricate; revisit only after a real change where the manual notice cost was measured |
| 2026-12-01 | In-code why tag at the change site | done | `docs/catalog.md` §Co-edit contract "In-code why tag"; syntax evidence `coedit-index.md:148-158`; smallest-patch `AGENTS.md:16` | chose A — one permanent line, only when the reason is not derivable from the call; `D<n>` must exist in the program's `reports/DECISIONS.md` else omitted; ASCII only; same CAS write as the code; later touch re-checks the tag. Rejected: tag on every change (noise, drift), temporary tag removed at release (knowledge lost when needed). SRVD takes no comment |
| 2026-12-01 | Why tag length 1 → 1–3 lines | done | owner asked via PP (`idea-ledger.md:98-113`); `docs/catalog.md` §"In-code why tag" | refined A: `direct` = 1 mandatory `D<n>`/`why:` line + ≤2 optional lines **only for a real evidenced trap**, never retelling the `สาเหตุ` table; cap 3, ASCII, same CAS write, re-check all lines on touch; `comment-proposal` stays 1 line (COEDIT block already carries BEFORE/OLD/NEW). Rejected: free 1–3 lines in both modes (3× staleness surface, duplicates the report, comment dominates call) |
| 2026-12-01 | Never commit or push credentials | done | strengthened the existing rule, no new section: `SECURITY.md:3,10-13`, `AGENTS.md` §Working rules; other homes unchanged (`README.md:260`, `config/README.md:54`, `catalog.md:579`, `idea-ledger.md:74`) | owner asked via PP; 6th duplicate rule rejected — push + history-publication warning + pre-stage scan added to `SECURITY.md`. Evidence: read-only scan 137 tracked files + 1981 history blobs, 0 live-config hash matches, 7 non-placeholder hits all the same benign `install.ps1` help path |
| 2026-12-01 | Automated credential catch for shipped files | done | new `scripts/credential_check.py`, wired into `closeout.py`; SECURITY.md adds logon IDs / customer IDs + `--customer-ids` / `--history` flags | PP found the gap: `memory_check.py:90-100,328-340` guards only the instance, `specs_sync.py:38-50` only the mirror; no guard for shipped files. 5 regex hits re-classified benign (code/header/help/variable), 0 live matches. Decision: customer-ID pattern opt-in — 9 shipped hits are example TR numbers/allowlists, not leaks; closeout stays clean |
| 2026-12-01 | Three-team toolkit audit + fixes | done | 3 bounded briefs in gitignored `workspace/memory/scratch/audit-{security,integrity,scripts}-brief.md`; parent re-verified decisive findings before editing | chose A(read-only report) then A(fix high only). Fixed: `credential_check.py:57-70` blanket `$`/`(`/`=` exemption → narrow `CODE_CALL`/`SCRIPT_PATH` allowlist + fullmatch placeholder; `session_context.py` --tiny sums all scanner issues + memory detail + missing-file gate runs in every mode; `specs_sync.py:write()` refuses to delete an unmarked mirror. Docs: `catalog.md:63` count-agnostic, `scripts/README.md` new section, `CHANGELOG.md` Unreleased. Deferred to a separate approval: PowerShell scheme check (E1), PATH pin (E6), buffer zeroing (E7), E5 fail-open, doc drift F4/F5/F7 |
| 2026-12-01 | Claude Code "Code Mode" idea | noted, not adopted | provenance row above; verbatim text + bounded assessment in gitignored `workspace/memory/scratch/claude-code-mode-idea-20261201.md` | chose A — capability already exists in this harness (`execute` + `Promise.allSettled` + `fetch`/`search()`); toolkit mentions it only in passing (`mcp-capability-matrix.md:22,28,152`, `sap-data-verify/SKILL.md:199,221`). Key limit: `read/write/edit/shell` are normal tools, so "edit files inside the JS step" is false here. Use for read-only multi-tool work; never bundle writes across CAS/approval. No D-row, no always-loaded bytes; URL UNVERIFIED — owner supplied no source link |
| 2026-12-01 | Token diet B — repo step | done | 3 bounded read-only plans in `workspace/memory/scratch/token-b-{park,agents,digest}-brief.md`; parent re-verified hashes, byte counts and digest policy facts before editing | fixed `session_context.py` digest_block continuation loss (+216 chars, restores `dump mangles Thai`/`SE16N` policy-blocked/released-class-from-source); trimmed `sap-data-verify` desc 676→496 and `auto-abap-delivery` 519→362, trigger sentences and 6 hard gates verbatim; toolkit `AGENTS.md` T1/T2/T3 → pointers (−711 B), global AGENTS/profile/install.ps1 untouched (installer would APPEND a block, no marker). Ledger citation `AGENTS.md:96` → §Working rules. Park step is separate |
| 2026-12-01 | Token diet B — park step | done | live `~\.config\opencode\skills-parked\RESTORE.md` Wave 4; `registry_check.py --refresh` once | owner chose cloud cluster over the 4 longest — keeps `badi-enhancement` and `sap-integration-wiki` (no replacements) at the cost of 406 chars. Moved 4 dirs (abap-cloud, abap-cloud-migration, atc-cloudification, btp-abap-environment) by Move-Item, never deleted; copied the 2 trimmed personal SKILL.md into live config (repo copy alone does not change the injected catalog). Result: skills 142→138, prompt 45.8k→41.8k, long_desc 7→4, issues 0 warnings 4. UNVERIFIED: harness re-discovery of `sap-data-verify` in a new session (system update briefly marked it unavailable while its file was being overwritten; file exists with valid frontmatter) |
| 2026-12-01 | Token measurement A+B | done | new `scripts/prompt_footprint.py` + gitignored `workspace/memory/scratch/token-usage-baseline-20261201.md` | owner asked for the best way to prove the token drop; chose A (deterministic static snapshot) + B (OpenCode Console aggregate usage) over installing tiktoken (wrong model tokenizer, false precision). Snapshot now: catalog 41.8k, always files 21,252 B, digest 3,103 chars, combined ≈66,155. Usage baseline 24h: 308 req, input 1,753,926, cache_read 36,491,264 (~20.8× input), $0.0149. Compare input/request after a new session, never raw totals. No always-loaded bytes added |
| 2026-12-02 | Token/context reduction — A (measurement + hygiene) + B (park wave 5) + C (disable servers) | done | `registry_check.py:523` sums opencode+agents deduped (37/19.5k → 79/35k); `registries/tools.json` + `registry_check.py:370` optional `browse`/`open-computer-use` after the harness dropped them (40 drift issues → 0); `tool-map.md` rule 6 batch/cap/summarize; `--check` 0 issues/7 warnings, `memory_check` 0/1, `closeout` 0/1, `compatibility` valid; no SAP/daemon/config change. B: parked 14 skills (8 under `abap-skills/skills`, 6 under `skills`) into `skills-parked/` with a Wave 5 restore block in `RESTORE.md`; skills 35.0k/79 → 28.5k/65 (-6,455 chars), combined 86,026 → 79,526, tools unchanged. C: `ai-dev-ds4-100` (75 tools/10,489 chars) + tool-less `open-computer-use` disabled in `opencode.json` (BOM stripped after the edit), `sap-abap-docs` kept on; catalog 180/26.5k → 105/16.0k, static prompt 69,004 chars/~17.3k tokens; **the saving did not hold** - the namespace left the running catalog then came back while config stayed `false`, so the restart is still required and `tools_now.py` warns about the mismatch | C **confirmed after the daemon restart** (2026-12-02 11:47): catalog 180/26.5k -> 131/21.0k, static prompt 73,795 chars / ~18.4k tokens; `ai-dev-ds4-100` and `open-computer-use` gone, `browse` (26/5,045) returned because it sits under `mcp.servers.browse` and only a fresh daemon loads it. ZMME011 must re-enable `ai-dev-ds4-100` for SAP work | D (24h usage probe) re-armed as `aut_234ffe96b001N7r2jAOHAcZSf6`, fires 2026-12-03 11:25 +07; baseline reset to the 24h ending 2026-12-02 11:15 (3,323 input/req, 86,930 cache_read/req) because only the skills change is durable in the window - a picker toggle in the other session re-armed `ai-dev-ds4-100`, so the server step is not measurable. **Close-out (mechanical):** verdict input/req <= 3,323 or cache_read/req <= 86,930 = the skills park helped, close the row; no movement = the static prompt is not the driver, re-judge C/D before any wave 6; worse = investigate the model mix first. Inbox is already 0 open. **Verdict (2026-12-03 11:25):** probe fired with N=11 - input/req 13,062 (+293% vs 3,323), cache_read/req 128,524 (+48% vs 86,930), cost $0. Stop condition triggered: no movement -> the static prompt is not the driver in this window (task mix dominated: close-out work, large context reads). Wave 6 not started. The durable change (skills -6,455 chars) could not be isolated from task mix; a controlled comparison needs the same task mix or a larger N |
| 2026-12-03 | Register skills: project-wide PROG template + A1 manifest rule | done | Option A + A1 approved. `sap-project-register` creates `Projects/<PROJECT>/templates/prog/` with README only and one question; `sap-program-register` preflights the name in SAP (found = report + stop), then asks 4 options (project default / built-in SALV / blank / non-PROG). One `template.md` manifest per project; `.abap`+`variants/` are parts; 0/1/2+ manifest cases defined, 2+ = stop, never auto-repair, no `C:\` path in shipped skill | `config/opencode-skills/{sap-project-register,sap-program-register}/SKILL.md`, `docs/catalog.md` §Registration contract; installed copies synced; registry 0 issues |
| 2026-12-04 | ZMME011 — Retry batch split within the same session after a failed split | IDEA | User: "เก็บเป็น Idea เอาไว้ก่อน เผื่อมีประเด็นนี้ จะได้หยิบมาดู" — do NOT implement yet. Analysis this session: after DO creation, 1.5.0 writes `vbeln_vl` into outtab rows; a second Create-DO press hits the REQ-19 guard (`vbeln_vl IS NOT INITIAL`) at MODL:6609, sets MSG 041, `lv_skipped_do = true`, `CONTINUE` → `lt_sales_items` empty → MODL:6688 CONTINUE → 1.3.9 reuse at MODL:6715 never reached. With Order Qty 0 (as in the user's screenshot) the KWMENG pre-check at MODL:6434 blocks first. Correct behavior for a *successful* split: keep 041 + CONTINUE. The defect is only when split FAILED (sub-item count = 0 but 041 still says "ครบแล้ว"). Candidate fix A: relax MODL:6609 to skip only when `lv_sub_cnt > 0`; let unsplit rows flow so 1.3.9 reuses the existing DO. Candidate fix B: `clear vbeln_vl` on split failure. Also flagged: `lv_skipped_do` has no CLEAR (sticky across groups). Related: `docs/idea-ledger.md` row 2026-12-04 v75; ZMME011 `reports/DECISIONS.md` D72–D75; `_delete_delivery` is present but its call is intentionally commented. | Revisit when UAT in client 900 actually hits a failed split and the user wants in-session retry; owner must choose A vs B before any write. No code change now; never enable `_delete_delivery` without an explicit decision |
| 2026-12-02 | Token-diet skills budget: freeze at 65 skills (28.5k), accept the over-20k warning; do not park wave 6 yet. Stop condition: the 24h probe (aut_234ffe96b001N7r2jAOHAcZSf6, 2026-12-03 11:25) shows input/req or cache_read/req did not move - only then re-judge | done | Option A chosen over B (park more) and C (raise the budget). Reversible: any parked skill restores in 10s via RESTORE.md; the 20k line stays as a warning, not a gate |
| 2026-12-05 | `/pingpong-help` — skill help command | done | Owner chose A over B (all 70 injected) and C (on-demand doc), then A1: add 4 example prompts + one optional `แนะนำต่อ:` line (only when `SKILL.md` references a related skill). New `config\opencode-commands\pingpong-help.md` + installed copy at `~\.config\opencode\commands\pingpong-help.md`, SHA256 identical (`C5B1BF96…`); pure pointer: resolve `registries/skills.json`, read `SKILL.md`, answer purpose / invoke / steps / limits / `file:line`; empty args → ask one question (`อยากให้ช่วยอธิบาย skill ไหนครับ?`) and wait; show 4 example prompts as hints only, do not list skills yet. No new skill, no duplicated rule, no always-loaded bytes beyond a short command description; skill catalog stays 137/70, 29.8k | Use `/pingpong-help <skill>`; revisit only if the answer drifts from `SKILL.md` or a help file starts growing rules |
| 2026-12-06 | pstack concept framework — second review | done (analysis) | Owner chose A (3 read-only agents, no patch). `C06`=`concepts/06_AUTONOMY_GOVERNANCE_AND_RUN_STATE.md`, `C12`=`concepts/12_TOKEN_EFFICIENT_AI_ENGINEERING.md`, `C16`=`concepts/16_AI_COST_AND_QUALITY_EVALUATION.md` under the reviewed Desktop concept framework (25 files). Briefs in gitignored `workspace\memory\scratch\pp-20261206-pstack-r2-brief-{framework,toolkit,gates}.md`; agents `explore` (25 files/21 concept groups, concept-only at `README.md:8`, 17–19 optional at `README.md:53-59`), `general` (6 toolkit capabilities mapped; work-type router is idea-only at `IDEA-V8.md:130-142`), `sap-solution-architect` (4 hard-gate conflicts). Verdict: most concepts already adopted/rejected (`idea-ledger.md:143,159,175`; `memory-decisions.md:53,62,71,73`); **NO-GO** for policy-based control (`C06:7`), consequence-based approval overriding tier-3 (`C06:10`), soft SQLite trigger (`C06:19`/`C12:232`), numeric quality gate (`C16:61-66`). Candidates only: per-failure-class retry budget (`C06:16`), seeded eval dataset incl. stop/ask negative case (`C16:98-113`), on-demand telemetry only. Parent rejected the toolkit agent's `init_run.py`/`validate_run.py` "missing" finding — they exist at `config\opencode-skills\auto-abap-delivery\scripts\`; no always-loaded bytes added, hard gates still 6 | Owner decides separately whether to act on the retry-budget / eval-dataset candidates; no code change, no SAP connection, no new skill |
| 2026-12-06 | pstack second review — apply B + C (doc-only) | done | Owner approved recommended A after the review. B: one retry-budget line added after `state-machine-and-recovery.md:14` (syntax/unit small; auth/timeout one or two; ambiguous/irreversible/transport/release/production zero; never overrides tier-3; exhaustion = `BLOCKED`); repo + installed `~\.config\opencode\skills\auto-abap-delivery\references\state-machine-and-recovery.md` SHA256 identical (`3F4839DA…`). C: new on-demand `docs\auto-abap-delivery\EVAL-DATASET.md` — `DOC_EVIDENCE`, 10 task classes + NEG-01 anti-leak check, facilitator-only answers, categorical states, no numeric score, not linked from `SKILL.md`. No hard gate weakened, no new skill, no always-loaded bytes, no SAP connection | Calibration only; revisit if a real baseline exists (D-09) or owner promotes it to a decision/gate |
| 2026-12-07 | `/pingpong-to-spec <program>` — manual technical-spec command | done | Owner chose A over a new personal skill (B) and reusing vendor skills only (C). New `config\opencode-commands\pingpong-to-spec.md` + installed copy at `~\.config\opencode\commands\pingpong-to-spec.md`, SHA256 identical (`E3602E31…`); pure pointer, manual only. Behavior: ask program if omitted; targeted `Projects` listing (never recursive scan); create `spec/` if missing; check `spec/TECHNICAL-SPEC.md` and ask create-new vs overwrite; never overwrite `spec.md` (REQ/AC contract at program root); scan local files only, no SAP connection; ask save location (default `<program>/spec/` vs custom path); emit clean Markdown with `file:line` and `UNVERIFIED` labels, no conversion (`pandoc` not on PATH). Verified all 3 existing programs already have `spec/` (LUF/ZMME011, LUF/HCL_INTERFACE_QA32, SUS/ZCACL_REST_HTTP_API_ESIGN) — no folder created this round. No new skill, no catalog bytes, no SAP connection | Revisit only if the command needs SAP-side scanning (then system/client + on-demand rule apply) or a Markdown-to-Word/PDF converter is approved |
| 2026-12-07 | `/pingpong-to-spec` — goal = keep technical spec current (A refined) | done | Owner chose A after a pre-check: `CHANGELOG.md`, `reports/DECISIONS.md` and root `spec.md` need **no structural change** — they are read-only staleness signals (newest CHANGELOG `v85` matches `spec.md implemented_version: v85`); only the generated file carries `generated_by: pingpong-to-spec`. Command updated: manual/never auto-trigger; scan source is a user choice (local `file:line` vs ADT live — ADT needs named system+client, `tools_now.py`, read-only, divergence labelled `UNVERIFIED`); owner-supplied template copied to `docs\auto-abap-delivery\UNIFIED-ABAP-TECHNICAL-SPEC-TEMPLATE.md` (SHA256 `0C59DB5B…`, no machine path shipped); evidence labels + remove `{{...}}`/N/A; overwrite = same chosen file, create-new = `<program>_<YYYYMMDD>_<HHMMSS>.md`; Markdown only, no conversion. Repo + installed command SHA256 identical (`AEB95B15…`). No new skill, no always-loaded bytes, no SAP connection | Revisit only if a converter is approved or the generated spec needs to drive `spec.md` (would require a spec-change decision first) |
| 2026-12-07 | `/pingpong-help` — add command help for `/pingpong-to-spec` | done | Owner asked to update help usage. `config\opencode-commands\pingpong-help.md` + installed copy SHA256 identical (`A62751F7…`): resolves **commands** from `config\opencode-commands\<name>.md` when the argument is a command (skills still resolve via `registries/skills.json` + `SKILL.md`); empty-args question now says "skill หรือ command"; added 5th example `/pingpong-help pingpong-to-spec` — วิธี refresh technical spec แบบ manual (local/ADT); `แนะนำต่อ:` now allows a related command. Pure pointer — no duplicated rules, no new skill, no SAP connection | Revisit only if a new command family needs a different resolver |
| 2026-12-07 | `alv-to-rap-report` usable from OpenCode | done (analysis) | Owner chose A — use the skill read-only, no copy into `~\.config\opencode\skills`, no registry refresh. SYS_EVIDENCE: the harness advertised the skill in this session; file exists at `~\.agents\skills\alv-to-rap-report\SKILL.md` with `name`/`description`; toolkit scans `~\.agents\skills` as a skill root. Vendor/agents-copilot skill — never edit in place. Baseline `registries/skills.json` has no entry (`new=6`, skills 143) and `rap-lifecycle` exists only under `~\.copilot\skills`, so its RAP-build-order reference is `UNVERIFIED` in OpenCode. “agents only” read as HYPOTHESIS (agents-root origin, not `*-by-pongg`) | Revisit only if an OpenCode run needs `rap-lifecycle` content or the owner approves a registry refresh |
