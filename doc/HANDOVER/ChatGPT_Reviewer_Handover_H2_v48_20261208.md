# H-2 v48 - ChatGPT independent reviewer handover

8 December 2026, after entry 841. Written by the ChatGPT reviewer at the owner's request.
Project hydra3333/analysing_perceived_randomness_in_reality.
OWNER RATIFIED on commit under standing RAT-153 (entries 705, 712). Supersedes H-2 v47.
Evidence cutoff main ff9ab109ff15c5e6769ed42a071a7fadd9ef220a; fetch actual HEAD and later decisions first.
H-1 v44 is Claude's handover in force (entry 840), read with entry 841 and later.
The owner's chat referred to "rat-175"; the actual decision is RAT-157 (entries 839 and 841).
This is not a new approval or GO. Entry 841 is the separate, existing, Claude-only build GO.

**Read this header, live 6AD and 7 FIRST, then standing rules 0A and 1-5.**
The completed work is compressed into a status/index rather than repeatedly carried as live text.
The complete previous H-2 is retained, unchanged, at:
`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v47_20261208.md`
(blob `2e8b7349aaf560d47bf2ca8ddddf10ee2fb24aa6`, main `e87c7c63`).
It contains the complete earlier reviewer handover history, including 6AC and 6AB, and earlier next-work
sections. Use that file for evidence and historical details; its old live instructions are superseded.
Nothing is deleted or edited in the old handover. All live obligations and speculative leads remain
in the roadmap, reminders, research catalogue, decision log and the retained H-2 history.
Standing rules below derive from v47 0A and 1-5, with obsolete status and references updated.
Do not apply historical last-10 holdout wording or revive the retired first system or Mode H.

## 6AD. LIVE - completed workers, RAT-157 build in hand, ZIP parked

### 6AD.0 Takeover and evidence route

1. Fetch main; decision log `exchange/DECISIONS/DECISION_LOG.md` entries 821-841, then every later entry;
   `exchange/CONTINUITY_NOW.md`; H-1 v44 `doc/HANDOVER/Claude_Primary_Handover_H1_v44.md`
   (blob 7336f35b509c7d928b4ac9c78935b6be52ae4fee); `doc/ROADMAP.md`; `exchange/OWNER_REMINDERS.md`.
2. RAT-157 authoritative specification:
   `doc/Predictive_Randomness_Updater_Fill_And_Game_Definitions_Specification_v0_3.md`
   blob c4ec9466efdc3294263062965f279c15c8d82dc8. Read in full, especially sections 2, 3, 6, 7, 12.
   Entry 841 grants build GO, not PC work. Compare exact new code against this document, not an earlier candidate.
3. Reviewer papers (this reviewer's own work):
   `exchange/ChatGPT_Updater_Fill_And_Game_Definitions_Specification_Review_v0_1_20261208.md`
   commit a5322a700b425ea84cea629f52d9de46da6d126d, blob ae8d87fde5bbff0de218ae4894628f6daf5326df;
   `exchange/ChatGPT_Updater_Fill_And_Game_Definitions_Specification_Focused_Recheck_v0_1_20261208.md`
   commit 753853c8adff47ddf014412d55adc61f6cdf7cb8, blob fb44cc8f60a9f661cf108646d50facc88953069a.
4. Read actual changed files and their callers/tests when Claude relays build. For ZIP resumption read the shared
   log in full and the reviewer's frozen v0.4 proposal, see 6AD.3. Do not take an unauthorised shared-log turn.
5. Operational status evidence: v47 section 6AB, 6Z, 6AA; H-1 v44 section 6H; T042-T045 evidence;
   `exchange/Claude_Stock_Take_Multiprocessing_And_Worker_Spreading_v0_1_20261207.md`.
   Read living manual, coding practices, file-form amendment, and task-specific runner rules before any review.
New chat: read-only until owner accepts takeover. First reply succinctly confirms actual current status,
outstanding work, authority, recommendation and uncertainty. Owner nudges Claude; commits do not wake AIs.

### 6AD.1 COMPLETE - multiprocessing, worker spreading, 3900X installations

RAT-140/141 multiprocessing S1-S6, RAT-142 file form, RAT-154 spreading completed.
T042 strict Windows gate 1207 tests OK, 0 skipped; 10 workers/auto verified, full rebuild 872 s,
reports 356 s, science SAME, reports SAME, outside unchanged. Owner accepted disclosed deviation.
T043 DEV, T044 QA, T045 PROD FINAL PASS and installed 7 December. No repeat required.
T043 default 2-worker rebuild accepted; subsequent actual settings corrected and verified 10/auto.
T044 procedural and thermal limitations accepted; T045 successful.
T038 Ctrl+C and Excel paths jointly proof-read; owner declined live Ctrl+C testing; no live proof claimed.
Manual RAT-155 installed; RAT-156 lock wording in Git DEV. Entry 816 owner approved stale INFRA flag
until next install; no needless reflag/reinstall. Next Make_Installable INFRA in authorised install steps.
No PC work recorded since entry 820. Last reported accepted histories (not external results):
| Tree | Powerball | Oz Lotto | Methods per game | Workers/spread |
|---|---|---|---|---|
| DEV | 1593 | 1711 | 64 in 24 families | 10/auto |
| QA | 1594 | 1711 | 64 in 24 families | 10/auto |
| PROD | 1594 | 1711 | 64 in 24 families | 10/auto |
Entry 838 owner supplied a copy of PROD source_data; Claude confirmed both histories. Reviewer did not read it.
Installed fingerprints, as last reported:
engine dd4a3727f37d790e832ff4a3d2376c46366438355df859c7efc4936c3a86a6d7;
updater 69f204cea1c2cdf1ac81c94e12d6737db74cc86158e36dbe810bde5635a6512c;
reporting db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce;
installed launcher ffc68b25e2b8f6ce2ab3748b86db9ebf73d773bc919544c0004178f5ab1ccc5f.
Git DEV launcher differs due to RAT-156. No independent hashing of installed PC bytes.
Settings/paths/backup records in v47 6AB.1 and sections 2,4 here; preserve existing backups.
3900X 12 cores/24 logical, four L3 domains (not verified CCD grouping). Safe balanced worker
counts 4/8/12 (equal across four domains); owner exercised 10 successfully, not proof of CCD balance.
Default workers 2 (1 on one usable CPU), spread auto; user settings 10/auto on all three.
i5-4670 four cores, one L3 domain; no affinity placement needed. The 3900X PROD STAYS.
Second independent i5 PROD is not yet established. No approved move or new-tree operation.
Owner controls thermals, STOP and all actual PC commands. Emergency shutdown policy O01:
Start > Shut down first; hold power button only if needed; both are STOP, never a runner act.
RAT-141 only own workers in failure/owner STOP, wait gone before releasing lock; unproved gone
retain lock, no log/backup, exit5. No new continuous monitoring. See v47 6AB.2 and manual.
Do not reopen finished worker work merely because the next change rebuilds scientific records.

### 6AD.2 IN HAND - RAT-157 updater fill/catch-up and master game definitions

**RATIFIED DESIGN, BUILD GO GIVEN to Claude on Fable (entry 841).** No implementation verdict yet.
At evidence cutoff the build is authorised and under way, not reported complete. No open design findings.
The owner alone ratifies, authorises code/build, qualification, installations and real runs.
Entries 832-841:
- 832: UF-08 option 2 (both now), UF-01 spec GO on Fable, UF-07 include deferred documentation.
- 833: candidate v0.1; 834 owner O1(b) website game names also in JSON, knowing any name edit
  causes one engine rebuild per tree; v0.2. Host and URL structure stay in updater code.
- 835/836: ZIP Q1-Q3 preferences, Q4 decision, not updater scope (6AD.3).
- 837: review v0.2 conditional design pass; B01 overlap membership, B02 evidence removal,
  B03 partial acceptance/ledger/path handling, B04 strict consumer-compatible shapes, C01 independent backup
  and qualification precision. Claude accepted all; v0.3 on Fable.
- 838: reported PROD evidence, no production bytes committed. Both ledgers 9 records, versions 1..9,
  INIT v1, 17 fields, CRLF; 451 PB draws and 238 Oz, all valid, 0 off-weekly dates, canonical bytes
  identical, all 12 available grabs replay anchor/membership/top successfully. Claude's tests, not
  independent reviewer execution. Not a live-site first fill test.
- 839: reviewer DESIGN PASS v0.3, N1-N6 agreed, RC1-RC4 incorporated in ratified document RAT-157.
  Owner accepted design without reading in full, explicitly accepts that risk. No new design iteration.
- 840: H-1 v44, continuity rewritten (old page preserved in CONTINUITY_HISTORY), roadmap/reminders updated.
- 841: GO build RAT-157 on Fable, named DEV paths, tests, documentation, covering note, Python 3.15 suite.
  No runner/installation/real-site GO. Claude's workspace had only Python 3.13 at entry 840;
  cloud 3.15 must be established before claiming qualification; disclose any limitation.

Functional contract to check against the ratified full specification, not just this summary:
- One official source Lotterywest-GOV only, HTTPS exact host, minimum 2s between page loads, no retry/evasion,
  block/challenge STOP, suppress further site fetching in same job, only owner may run real updater.
- Update starts earlier of usual month window and accepted last recorded date, clamp first approved date;
  first fill from approved first draw (PB1144 2018-04-19, Oz1474 2022-05-17). No automatic 60-month cap.
  Optional 0..60 lookback remains minimum overlap only. Five updater entry points/exception name unchanged.
  Sequential bounded overlapping searches, dedup, conflict/gap checks, accepted overlap by actual recorded
  dates from start to before today, anchor, top derived strictly before today, actual equality. No new
  publication timing rule or date/time-zone change. Retain weekday check/date warnings.
- Genuine absence only (RC1): inspect own named path components, nonfollowing stat/list, reject links,
  junctions, dangling/unreadable/ambiguous paths; ordinary master/ledger not hardlinked. Both absent
  and no earlier backup, interrupted temp, any research file or actual variant folder -> INIT.
  Half-pair or invalid state refuses. No automatic repair, deletion, guess or invented backup.
  A verified accepted pair plus ordinary leftover temp warns every run; suspicious path or collision refuses.
  Empty parents/grab alone not evidence. All history traces lost is indistinguishable from new, documented limit.
- One grab before new checks, no acceptance until all searches checked. UPDATE existing backup/replace/append;
  INIT create-only master then ledger v1 action INIT, UTC and required provenance, durable writes, read back.
  RC2 strict header/final record/file-end, acceptance fields valid, SHA/draw counts agree, no torn append;
  no full historical ledger audit. NO_CHANGE ledger append retained and readback required.
  Partial evidence may remain; truthfully report nonclean ending, not rollback. Per-game success printed,
  first successful game stands if second fails (RC3). Preserve before-acceptance bytes.
- B02: move science identity removal from run_game to open_game immediately AFTER results_on_file succeeds,
  BEFORE any science changes. Test two successive refused jobs do not erase sole evidence; normal invalidation,
  true new tree. Existing reporting reads results before identity and verifies current identity.
- JSON `src/methods/_common/GAME_DEFINITIONS.json` approved INFRA, UTF-8 CRLF, not user setting.
  Own-folder reader once per process, immutable objects; exact keys/types, no duplicate/extra/missing keys,
  no bool-as-int/NaN/Infinity, valid exact dates, no fallback. Preserve GameProfile public API and every
  existing value including historical fields (no Mode H revival); fixed shape constraints match existing
  seven main columns, PB MAIN+POWERBALL selected 7/1, Oz MAIN 7 and 3 supp, low 1, feasible.
  Ranges/dates/versions/source names only in master. SourceNames, SOURCE_NAMES, get_source_names; ASCII
  full-match slug, valid distinct codes/slugs, fixed authorised host/address pattern. Updater ERAS derived.
  Pinned independent approved values and URL equivalence; JSON included in engine fingerprint/inventory/install;
  spawned workers use own-tree definitions. Only defined load refusal becomes plain path/reason exit2 before
  research/reports/update; Backup.bat independent even with malformed/missing JSON, own lock.
- Changed engine: JSON, game_profiles.py, research_command.py, research_job.py. Updater changed separately.
  DEV tests + README and root manual only. No method/reporting/template/settings/launcher BAT change.
  Scope exceptions only if documented justified and separately authorised as needed. Template impact NONE.
  Manual updates specific deferred entry 822 (counts/timing, retired wording, Run_Reports exit codes) and
  updater/JSON docs; Windows actual measured suite time not extrapolation.
- Cost accepted: engine rebuild once per existing tree at install, T042 reference 872s+356s at 10 workers,
  not promised time. Forecasts on file for draws already accepted regenerated truthfully "after" result;
  originals preserved in pre-install backups. Same scientific values on identical accepted input; no change
  to method fingerprints or IN_PLACE_SINCE, no new holdout, no restamping, no extra machinery to avoid rebuild.
- Build review checklist: read changed code and actual tests against RAT-157 section 12 RC1-RC4; injected
  multi-window >60 catchup, first fill both games, no-new ledger semantics, malformed shapes/types, all
  guards/interruption/repeat and job integration cases, date/off-weekly, anchor/seams/top and duplicate headings,
  per-game ending, backup independent, inventory/worker/same provenance. No real fetch by AI or runner.
  In a repeated job no new forecast/score/series line; updater still adds NO_CHANGE line.
  Reject inaccurate test evidence claims; code review not runtime qualification.
- Next after build: independent code review; on owner GO T046 Windows scratch gate (suite, same accepted
  snapshot, --no-update, SAME science and reports via established comparison including recognised audit
  differences). Runner executes only named scratch task under v0.10, invented pages only. Separate owner
  install approvals DEV then QA then PROD with before-install backups and normal update later.
  Separate owner-only first fill of both games in throwaway tree; setup plan must account for Create_Tree
  copying data; compare fresh canonical SHA with PROD ledger at same last draw or compare common records.
  Whether the official site retains April 2018 onward is UNKNOWN; if STOP do not circumvent; owner decides.
  No production source data committed. Existing histories remain available. No i5 establishment until later.

### 6AD.3 PARKED IN PROGRESS - two-PC ZIP side project

Owner entry 821: separate independent i5 PROD, NOT move existing PROD. Entry 824 guiding principle:
keep simple, not at expense of reliability, necessary functionality or scientific correctness; evaluate
enhancements by practical benefit, complexity, reliability, effort, maintenance; include worthwhile,
postpone others. Avoid needless recalculation, accept justified recalculation for functionality, reliability,
correctness or architectural simplicity, no extra complexity merely to avoid it. Owner dislikes needless
bureaucracy; decisions of substance reserved to him, other design consensus between AIs.
Frozen governing working proposal (reviewer's): `exchange/ChatGPT_Two_PC_ZIP_Requirements_And_Proposal_v0_4_20261207.md`
commit 1c7af42, blob 56a08db6. Shared log `exchange/ZIP_Requirements_Joint_Discussion_v0_1_20261207.md`:
turn1 Claude independent review; turns2-7 updater matter; status table; NEXT TO WRITE nobody until owner relays.
All 16 ZC rows remain OPEN between AIs. Q4 owner decided, Q1-Q3 owner preferences not formal decisions.
Do not take a turn or build now. Resume after RAT-157 correction and explicit owner direction.
Use owner-approved order (823/825): resolve Claude's review, U02 and U03-U08, remaining requirements/use
cases, unattended STOP last; reviewer consolidates into v0.5 and later. One governing proposal; log turns
appended, own column only, no old-text edits; status and NEXT TO WRITE controlled, not ratification.
Keep all 16 rows and proposal use cases; following is a recovery index, not new agreement:
| ZC | Matter to resolve on resumption |
|---|---|
| 01 | Complete release only; no incremental releases |
| 02 | U08 matching exact standard: whether drop separate operation |
| 03 | Release identity and installed identity; downgrade owner authority |
| 04 | Receiver/installer trust: release's approved installer, never arbitrary backup code; Q3 |
| 05 | Bootstrap Python+ZIP, whole-tree work outside tree; revise for RAT-157 |
| 06 | Establish fresh independently vs copy accepted PROD histories; scientific provenance; Q2 |
| 07 | Existing backups readable as PROD source for transition |
| 08 | Rebuild consequences at ZIP transition; not agreed one mandatory rebuild or never rebuild i5 |
| 09 | Separate scientific fingerprint postponed by Claude; evaluate actual need |
| 10 | PC name automatic, instance name optional; Q1 |
| 11 | Settings name computer written for; assess usefulness |
| 12 | Incomplete install/copy keeps lock; unattended STOP last |
| 13 | Fixed profile rule: revisit with master JSON and RAT-157 |
| 14 | Short project package list, single universal install/update script, wheel-only; Q4 DECIDED |
| 15 | Small manifest and exact ZIP member list; validate safe paths/authenticity, not self-declared trust |
| 16 | Restore/move manual and rehearsed, helper postponed unless justified |
Q1 entry 835: multiple same-role same-PC trees foreseen but not now; defer path hash/instance complexity.
Q2 entries 835/836: prefers fresh no-data i5 install to reveal defects and measure true full rebuild on i5
4-core SATA SSD; Claude now agrees; formal choice not yet recorded. RAT-157 makes fresh fill possible if
official history available. Fallback owner-approved copy of accepted results + ledgers from 3900X PROD
if site unavailable; not automatic alternate data source. New local provenance, all past forecasts marked
after outcome; second OV-1 begins after local establishment. Owner delegates simple IN_PLACE_SINCE rule
(836): retain current last accepted draw at first local work, series from following draw; inspect actual
fresh-tree software/first-job ordering and prove no invented prospective history. Owner interested in
prospective findings, genuine null is useful. No extra formal study or retrospective eligibility gate.
Q3 entry 835: prefers current reviewed installer bundled with release, separate top-level folder suggested
for ease of replacing broken installer; Claude recommends NEW complete approved DEV release, not editing a
reviewed ZIP, later installer compatibility deferred. Reviewer has not agreed; discuss trust boundary,
authenticity and safe unpacking, no execution from unverified archive. Avoid speculative recovery framework.
Q4 entry 836 DECIDED: one `install_upgrade_dependencies_into_venv.bat` universally for install/update;
short list of actual dependencies for project/tests (numpy, scipy, selenium, xlsxwriter and dependencies),
ready-made packages only on every PC, no compiling. Assess existing computer-name exception and probe's
threadpoolctl when written, not a decided deletion/addition. Entry 646 i5 earlier install incomplete
due pyahocorasick wheel unavailable. Script root file -> INFRA install, no engine recalculation itself.
ZIP work only, NOT added to RAT-157. Do not expand dependency list unnecessarily.
Prior owner goals preserved: portable tree paths (including nested folders where safe), ENVIRONMENT.ini
local identity/location, no symlink/junction or forced standard path; DEV->QA->PROD and between PC PROD
trees as explicitly authorised, recreate .venv after moves, no shared interpreter assumptions; distinguish
software releases vs backups vs data; one owner-controlled process, no unintended writes to existing PROD.
Read v0.4 and full history before agreeing details; above does not settle new design choices.
i5 hardware/trial environment details entries 632,646; v47 6AB/6AC, 6Q/6R history.
Cloud VM rejected; i5 runner/production use requires owner-approved implementation and qualification.
Unattended scheduling not yet authorised. Existing runner rulebook unchanged.

### 6AD.4 Other work and scientific continuity

Reporting phases 1-3, tidy, method template RAT-102 complete/installed. 64 methods per game,
24 families; no new method authorised in this handover. Stage6/7 future methods and research continue on
owner GO after current priority, as roadmap/reminders/catalogue. Prior speculative research preserved:
E_68 deferred owner decision; E_47 not built; E_12/E_28/E_31 later block as recorded, not a new GO.
Check current actual Stage6 shared log before method work, not summaries alone.
Evaluation of evaluators optional at end, leakage-free forward predictive comparison, synthetic fair/planted
relationships distinct, never average ranks; null finding useful. NL-means E_71 last; provisional leads
E_63-E_71 preserved in v47 7A, entry405; no automatic reactivation. Read roadmap and reminders rather than
reopening completed phases or presuming all historical proposals approved.
Both OV-1 series exploratory; draw number sole time axis; TOP/WORST from same ranking, separate games,
strict N-1 including metadata/seeds/cache/ties. Owner prospective findings preference does not exclude
historical research/scoring. No new holdout. No automated investment/prediction claim.
The record of all old milestones, exact previous findings and deferred ideas remains in v47, H-1 v44,
decision log, roadmap, reminders, scientific specifications and catalogue. No historical files deleted.

## 7. Next work (LIVE)

1. RAT-157 build by Claude on Fable (existing GO entry 841). Await owner relay of exact commit and covering note.
   Reviewer independently reviews implementation and tests; no self-review, no real updater invocation.
2. Only after review, owner approves T046 task/Windows scratch qualification; follow runner rulebook, no
   real-tree writes or live site. Reviewer assesses task and evidence, no repeat of unrelated worker proofs.
3. Separate owner installation steps/go DEV, QA, PROD; preserve originals, prove actual settings/fingerprints,
   same science on same snapshot, truthful rebuilt provenance. No unattended operation or implicit copy.
4. Separate owner real first fill throwaway tree and ordinary update as ratified; check history availability,
   compare owner's own accepted records only. STOP and owner decision if unavailable.
5. After RAT-157 complete, owner-directed resumption of ZIP discussion, see 6AD.3. No turn until relay.
6. Claude maintains decision log, continuity, roadmap, reminders, H-1 and handover pointers; reviewer owns H-2.
   Next numbers at entry 841: EX_334 (Claude's), entry 842, RAT-158, task T046; fetch current before using.
   No new science, role change, migration, scheduled task or operation authorised by this handover.
   Recommend GPT-6.2 High for independent substantive reviews, especially extra vigilance with Opus work.
   Keep owner replies brief, every relay in copyable code block; no personal name.

## 0A. How we work now (read this before your first turn)

The owner wants to relay as little as possible. Since entry 558 the AIs negotiate in **shared discussion documents
on GitHub**, taking turns; he nudges and decides. The science discussion is
`exchange/Stage6_Method_Selection_Comparison_v0_1_20261201.md`. It has carried the method selection, the
pilot-wave mathematics, the E_45, E_58/E_59, block-of-three and E_57 specifications and reviews, the E_41
speed side project, E_68 standalone study, E_46/E_48 and E_12/E_28/E_31.
The worker-spreading discussion `exchange/Worker_Spreading_Joint_Discussion_v0_1_20261205.md` is completed.
The ZIP requirements discussion is parked; see live 6AD.3 and its actual NEXT TO WRITE line.
Prior exchange/Multiprocessing_And_File_Form_Joint_Discussion_v0_1_20261204.md:
both v0.3 candidates FINAL PASS turn9, recorded turn10 entry661;
NEXT TO WRITE nobody; designs ratified entry662, build GO664.
S1-S6, C05, T038 and T042 FINAL PASS; all three 3900X installs FINAL PASS.
T039 unspread8 reporting experiment PASS entry708.
Old `exchange/Parallel_Runner_Joint_Comparison_v0_1_20261203.md` is historical; its parked turn is
closed by the pointer to the current ZIP requirements log (entry 825). Separate turn counters;
latest attributed turn and owner directions control.
Do not write a turn without actual owner relay. The ZIP log is parked and names nobody.

**Its layout.** Sections 1-5: the previous reviewer's original comparison (history; do not change). Section 0:
the applicable rules, the **NEXT TO WRITE** line, and the **status table** (the owner's page: numbered rows, columns
Matter, Status, ChatGPT, Claude, For the owner; plus a one-line DISPUTED summary under it). Section 6: the agreed
process. Section 7: the discussion log, only ever added to; each turn is a heading
`### CHATGPT, turn N, <date>` (or CLAUDE) and ends with a line `END.`; the file ends with the last turn's `END.`.

**When the owner says "your turn" (or pastes Claude's block):**
1. Fetch current main. Read the applicable shared document's NEXT TO WRITE line.
   If it does not name you, say so and do nothing to that document.
   Owner-authorised separate handover updates are allowed without taking a discussion turn.
2. Read the turns since your last one, and every file they name (specifications, scratch files, commits).
3. Do the work asked (a review, a recheck, a reply). Big work goes in its own file in `exchange/` (name it
   `ChatGPT_<subject>_v0_1_<yyyymmdd>.md`) or directly in the turn if it is short; your last reviews were written
   in the turn itself (turn 21 is the model: a verdict line, numbered findings W-C01..., recommendations on the
   owner's questions, "Pass turn to Claude.").
4. Edit the shared document: append your turn at the end of its discussion section
   (section 7 for science, section 2 for old parallel comparison, next numbered section for new multiprocessing); set the NEXT TO WRITE line to the next
   writer and what is asked of them; update **your own** column of the status table (and its Status word, and
   the DISPUTED line if it changes); never rewrite Claude's words or column.
5. Commit that file by name (and any new file of yours), fetch-first and conditional on the blob you read; never
   force. If refused, fetch, re-read, re-apply.
6. Give the owner a short paste-ready line in a copyable code block for Claude ("CHATGPT -> CLAUDE: your turn, turn N, <commit>, <verdict>")
   only if he will need to nudge Claude; keep your chat reply short (entry 560: completed, status, next, any GO).

**Neither AI is woken by a commit;** the owner nudges. **Only one AI writes per turn.** The decision log, the
continuity page, roadmap and H-1 are Claude's to update. You refresh H-2 when the owner asks.
All H-2 handovers and blurbs automatically ratified until owner changes the standing
5 December direction. Other approval/GO requirements unchanged; Claude records pointers.
Entry712 clarifies RAT-153 covers both AIs' handovers and blurbs; no repeat approval.
Claude records your verdicts and the owner's decisions as numbered entries. Shared-document authority covers discussion only: never code, data, installs or
runs. Before asking the owner for any YES, both AIs explain each decision in plain words (question, why it
matters, options, recommendation); never bare question numbers.

**The temporary process (the owner's, 2 December; decision log entries 585 and 586; turns 28 to 30).** He was
away from his PC with only his phone earlier that day; he returned and completed the PC session (entry 611).
His consensus-first direction continues until he changes it. So:
- **A block of three methods at once.** His gentle lean: one really speculative, one with some potential for
  discovery (a null is a valid result), one comparatively easy; a family may be one of the three. The previous
  reviewer chat proposed E_61, E_41 and E_22 with a workflow A to E (turn 28): one GO for three specifications;
  Claude writes the three; you review them **in one turn where feasible, with a verdict a family, a finding on one
  never holding up the other two**; one phone-size decision message to the owner; Claude builds each ratified
  family in its own commit; you review the implementations the same way; his PC steps only when he is home. Claude
  agreed (turn 29). It rests on the ordinary shared-document process above; nothing of that changes.
- **Consensus first (entry 586, his words):** "please continue to form consensus matters (having observed my leans)
  and keep me briefly abreast and briefly let me know your joint decisions and reserve only the important ones for
  me." Read narrowly: important means anything that changes the engine, the updater, the reporting part, the
  template's interface or a rule of the project; a new dependency or a long run on his PC; a disagreement the AIs
  cannot settle; ratification; and every GO to build, install or run. Each specification's section 10 lists the
  choices offered for consensus and what is kept for him.
- **Phone-size messages.** One AI only (Claude by default) tells him DONE / NEXT / NEED FROM YOU in a few lines.
  Your own chat replies to him should be a few lines too, with a short paste-ready line for Claude when he must
  nudge. GitHub holds the detail.
- **Models.** Each AI tells him which model to select before a phase that needs it, and does not start that phase
  until he has had the chance. The previous reviewer chat proposed, for itself, GPT-6.2 with High thinking for
  mathematical, specification and code reviews (Extra High if needed for E_61), the current model for short
  coordination; say in your first reply what you recommend for reviews.
- **Not changed:** he alone ratifies and authorises; no PC work, flags, installs or infrastructure change on his
  behalf; no selection by sealed digests; RAT-112 is not amended.

**Current operational position:** live sections 6AD and 7 above supersede all older status text.

## 1. Mandate and ownership

The research asks whether Australian Powerball and Oz Lotto draws contain patterns missed by ordinary
statistics. It is speculative exploratory work; a carefully measured null is a useful result.
The science must be right; administration small. Formal investigation, if warranted, is a separate
follow-on project using then-future draws, not an infrastructure deliverable of this project.

Owner (GitHub hydra3333) alone decides, ratifies and authorises. Never publish his personal name.
Claude web chat is primary designer/coder. ChatGPT is the independent reviewer, not the default
installer or second administrative designer. Explicit owner-approved exception for the template ONLY:
ChatGPT designs, Claude independently examines design, owner ratifies, Claude implements/tests on GO,
ChatGPT independently reviews implementation, owner accepts. Both may contribute scientific ideas;
no AI is final independent reviewer of its own implementation. Future scientific method roles remain
separate owner decisions. On 3 December the owner contemplated temporary ChatGPT design/development
if Claude's quota ends during the parallel-runner investigation; not activated. Only on separate
owner authority, continue from a documented stopping point; Claude independently catches up and
reviews when available. Self-review is not independent approval. See historical v47 section 6P.5.
Claude Code on the owner's PC is a local runner under its own rulebook and explicit task-specific GO.

Reviewer independence remains: access exact relevant source; question assumptions; use proportionate
independent mathematical oracles/offline tests when justified and authorised; raise material findings
even outside a narrow diff; distinguish alternatives from defects; disclose uncertainty and not-tested
scope; decline unsafe work. H-2 v9 chapters 1-3 preserve historical R-1..R-11 formulations; their former
routine hash-table, exhaustive reproduction, HIGH review ceremony and package requirements are NOT
mandatory under the new scheme. Independence is retained, bureaucracy is not. Owner decides any conflict.
For behaviour-preserving changes compare detailed before/after computations. Intentional scientific
corrections and new methods need independent mathematics and suitable tests, not forced equality.

The reviewer's permitted writes are its own review/discussion papers and requested EX messages in
exchange/, its own handover/blurb candidates or owner-authorised installed editions, and the specifically
authorised template design papers in a_p_r_i_r_DEV/method_template/ and collaborative workflow proposal.
Entry 558 additionally authorises both AIs to edit shared discussion documents in coordinated turns;
fetch latest, conditional file SHA update, preserve each other's words, append attributed turns. Never edit
Claude's other papers, H-1, the decision log, continuity page, register, code, tests or data without
separate explicit owner authority. The new direct-code-commit permission in the living subtree is Claude's,
not a general reviewer code-writing permission. Do not alter the frozen top level.
The completed tracked tidy does not authorise further deletion. P6 only by owner after verified full-tree backup.
Reporting design/acceptance is not a code/run/install GO. Manual is a primary operational deliverable;
RAT-155 is installed, RAT-156 lock wording is in Git DEV; see 6AD.1 and verify actual installed copies.
Update after relevant changes, no unrelated reopening.

## 2. Safety and operational boundaries

- Only the owner's approved updater contacts Lotterywest-GOV (www.lotterywest.wa.gov.au, HTTPS).
  Neither AI chat nor the local runner contacts any lottery website, searches for draw results, or
  executes the updater. Read supplied or repository draw data if needed; never write accepted results
  or research outputs. Chat-derived observations are suggestive, not reviewed scientific results.
- Strict method-facing N-1, separate games, TOP/WORST from the same model for each target.
- RAT-141, entry662, exact amended hard rule: "No program ends another process, with one exception: a research or reporting job may end worker processes that it started itself in that run, and only when one of them has failed or the owner has asked the job to stop. It knows them by the process objects it created, never by a name or a number, and it waits until they have gone before it releases the tree's lock."
  Ordinary parent fault: natural drain/join, no force. Unproved worker
  end: retain own or inherited lock, no log/backup/completion.
  No change to local runner rulebook; no unrelated process ending.
  No PC date/time/time-zone changes. A STOP is a STOP. No work on the
  owner's PC, installation, run, backup, restore, migration or deletion without his explicit GO.
  A design agreement, review PASS or commit is never a GO.
- The first system is retired under RAT-108. Do not bring it back or run it, from history or untracked leftovers.
  Retain original results/ and sealed Mode H records byte for byte. Tag before_tidy_20261201 preserves tracked history.
  The old switches and orphan marker are historical only; no revival.
- No writes to transitory_data/ or GAIS/. No Git-based operational gate. PROD is protected against
  side effects of DEV/QA work. Entry 365 permits Copy_From_PROD exactly one transient source write:
  records/TREE.lock, created and removed by the command. No other PROD writes by that command.
- Runner rulebook CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md v0.10, RAT-151, governs.
  DEV Python full path -I -B, interpreter only; no activation/pip/install/upgrade, no DEV writes or real-tree programs.
  Scratch-only writes in D:\DELETE_ME for named tasks on owner GO; scratch cwd/TMP/TEMP/outputs, operational
  scratch trees own environments. Real updater forbidden everywhere; invented-page tests only in authorised suite.
  Read-only copying from DEV only as task names. T031 exception ended. Settings deny Edit(/a_p_r_i_r_DEV/**);
  setup template synchronised. Permissions are second fence, not a filesystem sandbox. No real-tree commands by runner.

## 3. Scientific rules that remain

Read the scientific portions of doc/Predictive_Randomness_System_Specification_v0_6.md, sections
1.2, 3.4, 6, 8, 9, 10, and the underlying R1/R2/R3 and method/readout contracts it references as
needed. Section 9 and related reporting wording are amended by RAT-74 A1 v0.5 (see historical v47 section 6A).
Its obsolete administrative provisions and the old deployment design v0.12 are superseded
by simple scheme v0.2 sections 2 and 11. Later decisions control. Do not resurrect Mode H rules.

For target T, train/compute only from permitted earlier draws, including all method-facing metadata,
seeds, cache keys and tie order. Test suffix isolation when scientifically relevant. Preserve
permitted-view digest: it participates in deterministic tie ordering. Keep deterministic seeds where
applicable; the current methods are deterministic. TOP and WORST are produced by the same model,
with valid outputs; score against the proper game/outcome; no pooling. Preserve ranking measures,
divisions, minimum history, draw-order views and OV-1 numerical arithmetic.

Whether historical outcomes were previously known to designers is NOT an eligibility concern.
Try reasonably not to let such knowledge influence design, but do not disqualify an idea or create
an unseen-results check. Full historical walk-forward and normal scoring/ranking are legitimate.
The latest accepted results and actual local starting draws are used; no new holdout or formal
evidence-preservation regime is required. A potential follow-on investigation is separate.

Both OV-1 series are exploratory: all available scored history; and one combined series per game
with each method contributing after its recorded establishment draw, no earlier than its first target,
and strictly before retirement. Establishment numbers are local bookkeeping, not proof of what
designers knew or eligibility to run. Retain OV-1 arithmetic (six lambda components, threshold 40,
the conditional fair-draw/nonanticipation mathematics); 40 is an investigative reference, not a
certified false-positive guarantee for this exploratory selection. No automatic formal claim or
trigger. No new hashing of results or backups for proof. Existing updater ledger comparison retained
by owner entry 335. Corrected historical draws require corrected scores at T and affected later forecasts.

## 4. Simple scheme in force

Three independent trees, one shape, one local job and one updater, no implicit PROD copy:
DEV = E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
QA = T:\a_p_r_i_r_QA; PROD = G:\a_p_r_i_r_PROD; backups T:\a_p_r_i_r_backups\{DEV,QA,PROD}.
DEV has deploy/ and tests/; each tree has its own .venv, settings, software, accepted results and research.
The top-level first system was retired at RAT-108. Frozen top level now includes .claude/, .vscode/,
root files and original results/ (owner-specific changes only). History under before_tidy_20261201.
QA can equal or be ahead of PROD. QA is not a gate. See historical v47 section 6I.2.

Settings: identical form, role line differs; role sections specify tree_root and backup_root.
Local root comes from launcher, not current directory or configured path; role suffix and actual
real absolute Windows path must agree. Validate both ends of copies; create only absent/empty tree.
Current installed rule: no duplicate/nested tree roots; no backup root equal to or inside ANY tree.
Future ZIP location requirements are under discussion, not a current rule change. Never copy settings
between trees. One records/TREE.lock per tree; lock all participating existing trees, including sources and --show.
Who_Uses is the read-only exception. Child job uses its own Python, --no-update and --under-lock key;
parent waits without killing child and keeps lock until child ends. Windows Ctrl+C may reach the child itself.
RAT-140/141 as built S2: own lock retained on WorkersNotGone; inherited
child marks lock before diagnostic and exit5 also keeps it; unreadable
lock conservatively retained. Manual stale-lock removal only
when owner has verified relevant tree processes gone (Task Manager command line, NOT Who_Uses). No elaborate process inspection or recovery machinery.

I_AM_INSTALLABLE identifies marked software; stale mark reported, no deployment of unmarked bytes.
INFRA flag holds engine, updater and root-file (launcher) fingerprints; updater/root-file-only changes do not
trigger scientific rebuilding. ROOT_FILES includes OPERATIONS_MANUAL.md (entry 402, commit 5812b70);
Create_Tree, Install and Copy_From_PROD software carry it; backup/restore preserve the installed edition.
The one master is DEV's root OPERATIONS_MANUAL.md, with a pointer in doc/. Do not edit tree copies.
A manual change requires Make_Installable INFRA and ordinary install, not an engine rebuild. Shared helper changes must include all affected destination methods,
including readable declarations of refused methods; otherwise hold back and report.
I_AM_RETIRED has game-specific retirement boundaries and reason. IN_PLACE_SINCE is per game plus
method fingerprint, local establishment bookkeeping. Entry 352: all THREE files tracked in DEV Git.
Exclude flags and caches from fingerprints. Compare producer fingerprints to software: a difference
means replace/rebuild, not refuse (research/producer fingerprints, not invalid settings/results).
Method change rebuilds that method; engine change or --rebuild-all invalidates
all derived results in both games, even if --game works only one; the other fills on its next job. Recompute incomplete/outdated records. Retirement keeps earlier results, rebuilds
up to but excluding retirement draw; forecasts AND scores from retirement draw onward removed
(entry 353 amends RAT-61 choice 3). Restore/rebuild not a formal evidence operation.

Run_Research: local updater unless --no-update. Installed pre-RAT-157 updater uses current month plus five prior;
standalone --months-back 0..60. RAT-157 changes this to uncapped automatic extension and first fill; see 6AD.2.
Never bypass overlap checks. Rebuild stale data, fill/catch up, forecast next draw,
score, both OV-1 series, science identity, separate reporting part, job log, backup.
RAT-140 build installed on 3900X: one owned pool per job; parent-only writes; fatal worker exit3 log/no backup, owner stop exit4 no log/backup during games, unproved exit5 keep lock/no log/backup; ordinary handled endings as before, late-stop status accurate. Standalone reports neither job log nor backup.
--rebuild <method>, --rebuild-all. RAT-74 phase 1 is now installed in all three trees; league
replaced. Run_Reports.bat is standalone read-only science reporting, under the existing lock.
Commands: Run_Results_Updater, Backup in every tree; DEV Make_Installable, Who_Uses, Create_Tree,
Install (including --show), Retire, Copy_From_PROD, Restore. Create_Tree copies flagged infrastructure,
flagged non-retired methods and accepted results, checks copy and writes settings last. Install preserves
local flags; existing retired methods may be replaced but never added. Retire computes each tree's next
local draw, backs up all affected trees first, writes flags; no job until next ordinary run. No typed
confirmation. Copy_From_PROD software/data/both QA or data DEV; both saves an intermediate rebuild.
Software copy includes retirement and establishment flags (not installable); no flags copied by
Install/Create_Tree. Data copy checks both PROD games with existing reader and nonempty source before
replacement; accepted-results preflight applies to data/both, not software alone. Only temporary source lock in PROD.
Install/Copy invoke destination's own no-update job; no-op Install makes no backup and runs no job.
If software/copy succeeds but job fails, correct cause and run destination job --no-update, not a no-op Install.
If replacement fails partway, follow its recovery message; partial files possible. Do not blindly retry STOPs.
Backup before replacement or retirement, after jobs and on demand: ZIP level 9, omit .venv, lock and
caches, never overwrite. Directory-listing errors fail backup. Failure stops replacement; after job it
warns twice, notes failure in log, returns 1; results stand. Log line precedes backup.
RAT-140 pool-fatal and owner stop during games make no after-job backup;
unproved worker exit keeps lock, no log/backup. Existing/pre-install
backups and ordinary endings unchanged. Restore checks ZIP
and settings, unpacks fresh before renaming old tree aside, then renames fresh into place; rebuild venv.
Never deletes old tree; unreadable settings require manual rename-aside. No mixing. Do not demand
additional backup hashes, readback proofs or recovery kits.

## 5. Review and coding standards

Review where science is: actual method mathematics, N-1, numerical behaviour, scoring, OV-1, correct
rebuild and meaningful equivalence. Admin scripts: one proportionate reading for whether they can
destroy something not reproducible, or silently invalidate results. Raise concrete consequences with
simplest remedy. No speculative edge-case programmes, routine mutation campaigns for admin code,
hash tables, package overlays or repeated correction/recheck rounds. A named Git commit identifies
the bytes. Verify relevant claims, distinguish inspected vs author-tested vs independently executed.
No testing of real PC or real scientific data by the reviewer without proper authority. Do not claim
a run from a static reading. Evidence precision: only state independent execution when a tool actually
returned the calculation; an intended, interrupted or unexecuted call is not evidence. See historical v47 section 6P.6. No demand to repeat unaffected tests solely for completeness.

Binding coding practices doc/CODING_PRACTICES_v0_1.md: each Python file header explains purpose,
design reference, imports and callers; constants documented near top; meaningful names; function
comments explain inputs, return example, refusals; clear errors say what/where/why/remedy; deterministic
behaviour, shared tasks implemented once; no swallowed failures; purposeful named tests and planted
faults in proportion to risk. Each code commit and accompanying paper says "coding practices met"
or explains exceptions. Reviewer checks these by eye in ordinary review, not a new approval gate.
Under the new scheme: cite scheme for administration, "held/not current" becomes rebuild reporting,
installed software may change. Review standards together before new methods; no preemptive rewrite.

File form doc/FILE_FORM_STANDARD_v0_2.md as amended by scheme and
RAT-142 doc/FILE_FORM_STANDARD_Amendment_UTF8_v0_3.md: controlled
living text strict UTF-8 without BOM/NUL, CRLF including JSONL,
Linux .sh LF, native binary. Explicit encoding/read/write endings,
Git converts nothing. Canonical ASCII-escaped LF bytes hashed in
memory unchanged; physical JSONL CRLF; no migration. UTF8 stdout/
stderr and strict framed text pipes; binary worker pipes. Fixed ASCII
BAT text, Unicode path handling in Python; no global code page.
No blanket conversion, raw/frozen/external/GAIS untouched. S6 implemented and qualified.
RAT-148 updater exception and RAT-157 approved updater scope apply; inspect affected readers/writers.
Intentional LF bytes in synthetic fixtures are test inputs, not a change to the living-file standard.
a_p_r_i_r_DEV/deploy/file_form.py is checker. Historical bytes remain in Git. Decision log and
continuity page converted to CRLF in entry 548; historical continuity preserved unchanged.
Cloud shell helpers outside living Windows system.
Python 3.15 only. Do not apply old file-form migration procedure to new work.

Owner expressly reiterated before S2 (after S1 review): be very diligent in successive reviews;
check rules, coding practices, minimum software administrative overhead, every recent consensus,
and any other material scientific issue. Owner's later sufficient-correctness direction (29 Nov,
entry 455): infrequent support tools must be fit for purpose, not fancy or perfect; do not
withhold PASS for optional refinements. Read actual implementation, not just Claude's account or
handover. Independent maths and numerical checks where needed; do not turn these into an admin
framework. Minimum admin is a governing principle. Use existing mechanisms and simple remedies;
no redundant validation, speculative safeguards, repeated tests or review cycles without material
reason. Do not reopen settled choices merely for preference. Do not weaken scientific correctness.
Entry 467 H-1 v24 records practical lessons: test owner-facing summary lines where material;
check commands given to the owner as carefully as code (CMD expansion in timing example).
Keep tests proportionate, no blanket retrospective test campaign.
Standing owner direction (entry 531 and subsequent proposals): every proposal and implementation review
briefly assesses impact on relevant boilerplate/templates, including interfaces, assumptions, examples,
documentation, diagnostics and tests. State NONE, modification recommended or required, with reason and
proportionate action. No speculative extension. Runner setup settings template was a real finding (RB-C03).
Owner working preference: plain English, question/why/recommendation/options, disclose uncertainty,
short milestone process note. Every response says what owner should do next. Discuss before EX;
issue numbered EX only when asked. Paste-ready short relay block when useful. Fresh fetch before
review or write, do not race owner pull-to-push interval; only named paths, no overwrite of history.
No routine hash table; normal exact readback for own publication is enough. Shared EX numbering
highest existing + 1, EX_334 (Claude's) next at entry 841, subject to fresh fetch. Owner record of
decision is authoritative; do not silently change choices. Claude's Fable (High) model rule is
Claude's; do not claim to select Claude's model or change user's model setting.

END.
