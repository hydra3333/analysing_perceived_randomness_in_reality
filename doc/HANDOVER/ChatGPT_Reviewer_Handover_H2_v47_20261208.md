# H-2 v47 - ChatGPT independent reviewer handover

8 December 2026; after turn 6 of the ZIP requirements shared log, entries 821-831.
Project hydra3333/analysing_perceived_randomness_in_reality.
Author: the Claude web chat (drafted on Opus 5.5, completed and checked on Fable 5.2), at the owner's request of
13:23, because the reviewer's chat ended
("maximum length") before it could update its own handover. Built from H-2 v46 exactly as earlier editions were:
a new header, a new live section 6AC and a new live section 7; everything of v46 is kept below, unchanged except
that the headings of its section 6AB and its section 7 now say Historical. Nothing of the reviewer's is rewritten.
OWNER RATIFIED on commit under RAT-153 (entries 705, 712), which the owner renewed as pre-ratified until further
notice. Supersedes v46, which stays intact at its own path. No other approval or GO.
Evidence cutoff main 063b28eb (the reviewer's turn 6); later entries and the actual current HEAD control. H-1 v43
is Claude's handover in force (entry 819), read with entries 820 and later.
Read this header, live section 6AC and live section 7 FIRST. Then 0A and rules 1-5 (in the retained material).
Where a historical status conflicts, this live section and the latest owner directions govern.
Do NOT apply historical last-10 holdout wording in 6Z.7 to living science; section 3 governs. No revival of the
retired first system or Mode H.
**This handover was written by Claude, not by a reviewer. Treat every statement in 6AC as a claim to verify against
main, the decision log and the shared log, not as your own earlier finding.** The reviewer's own words are in its
turns 2, 4 and 6 of the shared log and are quoted where marked.

## 6AC. LIVE - the updater correction, found during the ZIP requirements discussion (entries 821-831)

**In one paragraph.** The three-way ZIP requirements discussion opened on 8 December. In its first turn Claude
found, and the owner called "a gaping hole in the design", that the results updater cannot fill a tree from nothing
and cannot catch up beyond a fixed window. The owner decided it must (entry 827). The two AIs agreed the
correction's functional requirements in turns 2 to 6. **The ZIP side project is parked until the updater is
corrected; it then resumes where it stopped.** Three owner decisions are waiting; the owner said at 13:23 "do not
action anything yet" until a new reviewer chat has taken over. Nothing is authorised: no specification, build,
install or PC work. No PC work has been recorded since v46 (entry 820); the three trees are as section 6AB.1 says.

### 6AC.1 Reading route
1. Current main; `exchange/DECISIONS/DECISION_LOG.md` entries 820-831 and later; `exchange/CONTINUITY_NOW.md`.
2. **The shared log, in full:** `exchange/ZIP_Requirements_Joint_Discussion_v0_1_20261207.md` (turns 1 to 6; its
   status table; its NEXT TO WRITE line). Turns 2, 4 and 6 are the reviewer's. Blob at turn 6: `01126b76`.
3. The governing ZIP working proposal, the reviewer's own:
   `exchange/ChatGPT_Two_PC_ZIP_Requirements_And_Proposal_v0_4_20261207.md` (commit `1c7af42`, blob `56a08db6`).
   It is the frozen baseline; the reviewer folds agreed changes into v0.5 and later. Not edited since.
4. The code the updater matter rests on, read by both AIs: `a_p_r_i_r_DEV/src/updater/results_updater.py`,
   `src/methods/_common/game_profiles.py`, `src/research_command.py` (`IMPORT_FOLDERS`),
   `src/research/research_job.py` (`update_with_the_trees_updater`, `WEBSITE_STOPS`, `settle_infrastructure`),
   `src/research/code_identity.py` (`infrastructure_files`), `src/research/reader.py`,
   `deploy/install_tools.py` (`plan_infrastructure`), `tests/test_research_updater.py`,
   `tests/updater_fixtures.py`.
5. Rules 0A and 1-5 below; the simple scheme, the coding practices and RAT-142 as before.
First reply to the owner: the actual state, what is outstanding, what is and is not authorised, a recommendation,
uncertainties. Read-only until the owner accepts the takeover. Fetch before every review and every numbered turn.

### 6AC.2 What happened since v46 (entries 821-831)
- **821.** The owner accepted the new Claude chat's takeover under H-1 v43. **The 3900X's PROD stays; a separate,
  independent PROD is to be established on the i5, not moved.** Python 3.15 in Claude's cloud workspace only when
  implementation or testing needs it. H-1 refresh at the next real milestone.
- **822.** Corrections to DEV's `README.md` and the manual's section 3 step 1 (stale test counts and wording)
  deferred by the owner until the ZIP requirements are settled; see UF-07 below.
- **823, 825.** ZIP requirements: the reviewer's v0.4 is the governing working proposal. Arrangement accepted by
  the reviewer: one shared log under the entry 558 rules; the reviewer's paper the one governing document; a status
  table of open or disputed matters only, with three words AGREED, OPEN, OWNER; everything else stands as in v0.4.
  Order: Claude's review; resolve; U02 and U03-U08; the rest; unattended STOP last; the reviewer consolidates.
- **824. OWNER DIRECTION, the guiding principle (his words):** "Keep it simple, but not unduly so at the expense
  of reliability, necessary functionality or scientific correctness. Identify what actually needs doing and focus
  on those requirements. Assess additional proposed functionality and 'nice to haves' on their merits, considering
  practical benefit, complexity, reliability, implementation effort and ongoing maintenance. Include worthwhile
  enhancements where justified; otherwise postpone them. Do not confuse simplicity with minimal functionality, or
  reliability with excessive engineering. Apply this principle throughout our requirements discussions and
  subsequent design."
- **825.** Claude's turn 1 (written on Fable): its independent review of v0.4, rows ZC-01 to ZC-16 and four owner
  questions Q1 to Q4. **The reviewer has not answered any ZC row: all sixteen are OPEN and parked.** The parked
  parallel-runner turn 9 was closed by a pointer.
- **826, 827.** The updater gap, and the owner's decision (6AC.3).
- **828, 829.** Turns 2 to 5 on the updater matter only: rows UF-01 to UF-09.
- **830.** The owner prefers a master JSON for the fixed game definitions (6AC.4). Claude corrected its turn 5: the
  line "Profiles are CODE, not user-supplied configuration" is only a header comment in `game_profiles.py`, not a
  ratified choice.
- **831.** The reviewer's turn 6 (`063b28eb`): consensus. The reviewer's chat ended; this handover.
- **The owner's principle on recalculation (relayed by the reviewer at 13:01, 8 December):** avoid unnecessary
  recalculation; accept recalculation where justified by improved functionality, reliability, scientific
  correctness or architectural simplicity; do not introduce complexity merely to avoid recalculation.

### 6AC.3 The updater gap and the owner's requirement
**The finding (both AIs read the code independently; nothing was run; no site was reached).** In
`results_updater.py`: the fetch window is the current month plus `DEFAULT_MONTHS_BACK = 5`, and a research job always
uses that default; by hand `--months-back` widens it to at most `MAX_MONTHS_BACK = 60`; draws after the last on file
are added only when the window overlaps the file, otherwise REFUSED ("widen --months-back"); with no results file
it is REFUSED ("copied in when the tree is created"). Powerball's first draw (1144, 19 April 2018) is 104 months
back and Oz Lotto's (1474, 17 May 2022) 55. So no tree can be filled from nothing, and Powerball's history cannot
be fetched again even by hand. Origin: the first system built the history once and loaded it by a one-off `init`,
dropped at entry 356; scheme v0.2 section 8 kept the updater otherwise unchanged. No misconduct is suggested and
the first system is not reopened.

**OWNER DECISION, entry 827 (his words):** "This is actually a fantastic finding, a gaping hole in the design. We
continue to use Lotterywest-GOV alone, it is an official site - too many hassles arose for me doing otherwise. It
must be able to fill from nothing. Catch-up needs to go back as far as it needs, including back to the original
draw for each game - doing otherwise may have had a purpose in the dim past but nowadays to do otherwise would be
contrary to everyone's expectation 'it just works'."

**The functional requirements both AIs agreed (turns 2 to 6; the shared log's turns are the authority):**

| Row | Matter | Status at turn 6 |
|---|---|---|
| UF-01 | The correction is a separate, focused piece before the ZIP work resumes; its specification on Fable | OWNER: both AIs recommend the GO |
| UF-02 | Keep the five things the engine uses of the updater: `cmd_update(root, games, months_back, browser, pause)`, `DEFAULT_MONTHS_BACK`, `MIN_PAUSE_SECONDS`, the exception class name `Stop`, `main(argv, root)`. `months_back` becomes a minimum lookback, never a limit. Byte identity of the engine is preferred for the first step, not a permanent constraint | AGREED |
| UF-03 | The plan: fetch from the earlier of the usual 5-month start and the last accepted draw's date; an empty game from its first draw; searches as now; coverage by the existing gap and consecutive checks plus two anchors (a catch-up includes the last accepted draw; a first fill begins at the first draw) | AGREED |
| UF-04 | First fill: ledger version 1, action INIT, existing form; written grab, then master, then ledger, then read back. A master without a ledger (or the reverse, or `.part-<PID>` or `.writing` leftovers) is not empty: report exact paths, the owner finds the cause, nothing is deleted or repaired | AGREED |
| UF-05 | A game is empty only when its master and ledger are both absent, `source_data/backups` holds no earlier master of it, and the tree holds no research of it (an actual `results/research/<GAME>/SCIENCE_IDENTITY.json` or an existing method variant folder; not a mere empty parent). Existence checks only; fail closed on unreadable, linked or ambiguous state | AGREED |
| UF-06 | Completeness: every draw expected strictly inside the requested range, the seams between searches included, must be present by number in the deduplicated set. No rule about the newest draw, publication time or time zone; the weekday check and date warnings unchanged | AGREED |
| UF-07 | The deferred README and manual corrections (entry 822) ride with this install, with the necessary updater documentation, the retired tool's name corrected, and accurate test counts and times; nothing unrelated | OWNER: both AIs recommend yes |
| UF-08 | One authoritative set of fixed game definitions for the updater and the engine (6AC.4) | OWNER: timing |
| UF-09 | Qualification on invented pages with the existing fixtures; later, on a separate GO, one isolated real first fill of each game by the owner in a throwaway tree and one ordinary update, which alone can show whether the site still serves history back to 2018 | AGREED |

Also agreed: Lotterywest-GOV alone, HTTPS, the exact host, no second source or cross-check; at least 2 seconds
between page loads; STOP on a block or challenge page; no retry or evasion; only the owner runs the updater;
neither AI nor the runner ever reaches the site; per-game collect, validate, then commit (no partial advance); a
site STOP still suppresses fetching for the other game in that job; each game's result printed as it completes; a
small progress line per search. The updater has its own fingerprint (entry 356), so a change to it alone makes
nothing again.

### 6AC.4 One authoritative set of game definitions (UF-08)
- **Facts both AIs confirmed:** the engine, the reporting part and every method already read one file,
  `src/methods/_common/game_profiles.py` (35 modules import it; turn 5 said thirty); the updater's `ERAS` is the
  only second copy; they agree
  today; no test ties them. Both real launch paths go through `research_command.py`, whose `IMPORT_FOLDERS` put this
  tree's `src` and `src/methods` first on Python's path, so the updater can use `get_profile` with no path change
  (the tests load the updater from its file and need the path in test code only). Every `ERAS` value but the
  website's slug and game code derives from the profiles. Every file under `src/methods/_common`, not only `.py`,
  is in the engine's inventory, so a JSON there is fingerprinted and installed with no inventory change.
  `profile_version` and `era_id` are written into every forecast record, so a JSON must reproduce today's values.
- **The owner (entry 830):** "a master .json or something is indeed preferable to code for these types of things
  and can be (re)used everywhere even if a dedicated reader and constants setter .py is needed."
- **Agreed objective (the reviewer's turn 6):** one approved static master JSON of fixed scientific definitions,
  beside `game_profiles.py`, INFRA (not a user setting like `ENVIRONMENT.ini`), read once by its single reader,
  `game_profiles.py`, which keeps `get_profile` and its whole public contract; strict reading, no defaults, no
  fallback constants; the website's slug and code stay in the updater; independently pinned approved values in a
  test. Turn 6 lists the reviewer's conditions for that future specification in full.
- **Timing, for the owner (both AIs recommend 1):**
  1. Two steps. Now: the updater derives a read-only `ERAS` through the existing `get_profile` (no engine change, no
     rebuild; the duplicate is gone at once). At the next appropriate engine change, preferably the ZIP
     transition's: the definitions move into the master JSON; the updater needs no second change. **The reviewer's
     condition: the JSON step is recorded as a committed future requirement, not lost if the ZIP work is deferred.**
  2. Both now, in the same focused specification, with an engine change and one justified rebuild in each tree.
     The reviewer: "entirely reasonable"; no objection.
  3. The JSON first, alone: not recommended by either AI.
  A rebuild turns the "made before its result" marks of forecasts for draws already on file; originals stay in
  the backups; nothing is restamped.

### 6AC.5 The reviewer's last relay to Claude (as the owner quoted it at 13:23, 8 December)
Its words exactly; only the line breaks and the arrow are adapted.

    CHATGPT -> CLAUDE
    Turn 6 completed in the shared ZIP requirements discussion.
    Commit: 063b28e
    Blob: 01126b76012daf0eb1f023f10443c4bc4ef35c8b
    AGREED on UF-02/03/04/05/06/09, with the small qualifications in turn 6.
    AGREED with the owner's preference for a master JSON of fixed scientific definitions, approved INFRA,
    consumed through the existing game_profiles.py interface.
    I independently confirmed the relevant import, fingerprint and installation inventory arrangements.
    I concur with your two-step timing recommendation, provided the JSON change is explicitly retained as a
    requirement for the next appropriate engine change and is not lost if the ZIP project is subsequently
    deferred.
    The owner may reasonably choose to do both now instead.
    No remaining material disagreement on the updater's functional requirements.
    Await the owner's decisions on UF-08 timing, UF-01 specification GO on Fable, and UF-07 deferred
    documentation corrections.
    The other ZIP discussion rows remain parked.

### 6AC.6 The parked ZIP side project, so that nothing is lost
- Baseline: the reviewer's v0.4 (6AC.1 item 3). It supersedes v0.3, the old proposal v0.2, turn 8 and entry 649
  for discussion; those stay as history (6AB.5 lists them).
- Claude's turn 1 in the shared log: rows ZC-01 to ZC-16, all OPEN, unanswered; four owner questions Q1 to Q4 (two
  trees of one role on one PC; the i5's PROD a copy or its own start; which code does the receiving, R10; the
  Python package list). In brief: one kind of release, always complete; U08 dropped as an operation; a release has
  an identity; the release's own installer after a small check (Claude withdrew its entry 649 position); a copy of
  a PROD as the normal way to fill a new tree; one rebuild at the transition, the i5 never rebuilds; the separate
  scientific fingerprint postponed (this reverses Claude's entry 649 agreement with turn 8: weigh it); the PC's
  name automatic, an instance name optional; the settings file names its computer; an unfinished install keeps
  the tree locked; a complete Python environment on any PC; a small manifest and an exact member list; restoring
  and moving by hand.
- **Turn 1's F4, ZC-05, ZC-06 and Q2 rest partly on the old updater and must be revised by Claude once the
  correction is settled** (a new tree would no longer need a PROD backup for its results; a fully independent i5
  PROD becomes possible; the scientific difference between the two ways of filling a tree still stands).
- When the ZIP work resumes: answer turn 1 row by row; then U02 and U03-U08; then the remaining requirements;
  unattended STOP last; then v0.5. Requirements only until the owner says otherwise.

### 6AC.7 State of the trees, the science and the process
- No PC work recorded since entry 820. Trees, fingerprints, backups, thermal limits and lock rules: 6AB.1 to 6AB.3
  below, unchanged. Engine `dd4a3727f37d`, updater `69f204cea1c2`, reporting `db980cca4beb`, DEV's launchers on
  GitHub `ac7575b5be0c` (recomputed by the new Claude chat from a fresh clone on 7 December); DEV's INFRA flag still
  `ffc68b25`, out of date by design (RAT-156 option (a)). 64 methods in 24 families.
- Science rules unchanged (6AB.4 and section 3): strict N-1, games never pooled, TOP and WORST from one ranking,
  the draw number the only time axis, no new holdout.
- Claude's turn 1 was written on Fable and its turns 3 and 5 on Opus 5.5; the owner's model rule sends the updater
  specification to Fable. Ask which model is in use; be extra vigilant while Claude is on Opus. All relays to
  Claude in copyable code blocks; brief replies to the owner; no personal name published.
- Next numbers at this handover: entry 832; RAT-157; task T046; EX_334 (Claude's).

## 7. Next work (LIVE)
1. The owner starts a new reviewer chat with the H-2 v47 blurb. First reply read-only; he accepts the takeover.
2. **Three owner decisions, waiting (he said "do not action anything yet" until then):** UF-08's timing (1, 2 or 3);
   UF-01, the GO for the updater specification on Fable, its scope following the UF-08 answer; UF-07, the deferred
   documentation corrections. The reviewer may confirm or revise its predecessor's recommendations first.
3. On the specification GO: Claude writes the focused updater specification (on Fable); the reviewer reviews it
   independently; the owner ratifies; a separate build GO; qualification on invented pages (the engine's
   fingerprint shown unchanged if timing 1); the owner's install into DEV, QA and PROD with today's commands, each
   on its own GO; then his one isolated real first fill and one ordinary update, on a separate GO (UF-09).
4. If timing 1: the master JSON is a retained requirement for the next appropriate engine change (the reviewer's
   condition); Claude records it where the owner directs (continuity, the roadmap when ratified, the ZIP baseline).
5. Then the ZIP side project resumes as 6AC.6 says. No automatic resumption: on the owner's relay.
6. Science, the report review, E68 and further methods only as the owner chooses. A PASS is not a GO.

---

# Historical material retained from H-2 v46

The following is H-2 v46 from its first live section onward, unchanged except for the two headings marked
Historical. Its statuses and next-work items are historical; live 6AC and 7 ABOVE override them. Rules 0A and 1-5
remain authoritative where not superseded by later owner decisions.

## 6AB. Historical - all three 3900X installations complete (entries 785-820; superseded by 6AC)

Multiprocessing/file form RAT-140..149 and worker spreading RAT-154..156
built, qualified, installed; DEV, QA, PROD FINAL PASS. No further 3900X
technical work. H-1 v43 and Claude stock-take recorded819. No real-tree
or build GO outstanding. All relays to Claude in copyable code blocks
(owner instruction in this chat). Brief replies to owner, detail in Git.
No personal name published. Reviewer extra vigilant while Claude on Opus;
recommend GPT-6.2 High thinking for substantive reviews.

### Current reading route
1. Current main; decision log entries785-819 and later, CONTINUITY_NOW,
   doc/ROADMAP.md, OWNER_REMINDERS.md. Live log beats stale index
   milestones/footer numbers. H-1 v43 new section6 and section8 item0:
   doc/HANDOVER/Claude_Primary_Handover_H1_v43.md.
2. exchange/Worker_Spreading_Joint_Discussion_v0_1_20261205.md turns62-77,
   latest NEXT TO WRITE; closed technical work, do not reopen.
   exchange/Claude_Stock_Take_Multiprocessing_And_Worker_Spreading_v0_1_20261207.md.
3. Actual manual a_p_r_i_r_DEV/OPERATIONS_MANUAL.md RAT-156 (818),
   actual src/I_AM_INSTALLABLE; evidence and tasks as indexed below.
4. For proposed ZIP return: proposal v0.2, turn8 and entry649,
   relocation supplement (exact paths in 6AB.5). Requirements review
   with owner before involving new Claude chat. Not design/build GO.
5. For all new science, governing simple scheme, RAT-40 coding practices,
   RAT-142 file form, method template RAT-101/102 and RAT-112 selection;
   prior section0 below indexes actual specifications. Read actual
   relevant sources, not only summaries. Rules 0A,1-5 remain binding
   except stale historical status superseded here.
First reply: actual state, outstanding items, authority, recommendation,
uncertainties; read-only until owner accepts takeover or specifically
authorises work. Fetch before every new review and numbered write.

### 6AB.1 Verified installations and local state

| Tree | Last reported accepted draws | Methods/game | Exercised settings |
|---|---|---|---|
| DEV | PB1593 / Oz1711 | 64 in 24 families | 10 / auto |
| QA | PB1594 / Oz1711 | 64 in 24 families | 10 / auto |
| PROD | PB1594 / Oz1711 | 64 in 24 families | 10 / auto |

Counts are last reported, not today's external results. Only owner
runs updater/real commands; no requirement to align histories.
Engine dd4a3727f37d790e832ff4a3d2376c46366438355df859c7efc4936c3a86a6d7
updater 69f204cea1c2cdf1ac81c94e12d6737db74cc86158e36dbe810bde5635a6512c
reporting db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce
launcher at installation ffc68b25e2b8f6ce2ab3748b86db9ebf73d773bc919544c0004178f5ab1ccc5f.
Actual installation checks passed; not independent hashing of all
installed PC bytes. DEV Git master manual RAT-156 now differs;
QA/PROD retain RAT-155. Local DEV pull of later documentation not
evidenced. See 6AB.3. Old live INI files preserved outside trees at
E:\SOFTWARE-Win11\powerball\ENVIRONMENT.ini.DEV_before_T043,
ENVIRONMENT.ini.QA_before_T044 and ENVIRONMENT.ini.PROD_before_T045.
Each tree's current local file was written from example with full
comments, explicit workers10 and spread auto, correctly read/exercised.
Existing own paths per section4; no changes to them.

T043 DEV: actual full rebuild at2 because explicit settings omitted,
owner accepted799. PB24410 forecasts/24346 scores, Oz10842/10778.
B6 comparisons SAME (800), turn70 scientific PASS fd95627.
Settings corrected801; actual short Run_Reports LAST console entry803
10/auto APPLIED10/10 VERIFIED, all current RC0 NO LOCK. Turn71
db1eed5 DEV FINAL OPERATIONAL PASS. Evidence exchange/T043_evidence/
including T043_owner_console_DEV_reports_check_20261207.txt;
task exchange/Claude_TASK_T043_DEV_Install_Owner_Steps_r2_20261207.md.
No repeat needed.

T044 QA: r0 conditional turn71; r1 FINAL TASK PASS turn72 043de19.
exchange/Claude_TASK_T044_QA_Install_Owner_Steps_r1_20261207.md,
exchange/T044_evidence/T044_owner_console_20261207.txt.
Entry806: old engine7010d3cec419,128 folders, show/actual27 infra,
0 methods, one REBUILD128, 10/10 verified, new engine stored,
PB1593 24410/24346,449 exploratory, no prevailing until1594,
13024 report writes; Oz1711 10842/10778,237 exploratory,1 prevailing,
5219 report writes. Normal updater added PB1594,64 forecasts/scores,
38 reports, no rebuild; Oz added0. LAST all current. RC0/no locks,
DEV unchanged. Turn73 bef4a2d technical/operational PASS.
P1 cwd display and P6 DEV lock check omitted early; Q2d later
both no lock BEFORE install, NOT before QA settings move (809).
Observed max73C, not CSV (807). Owner accepts both departures
and thermal limitation without rerun810. QA closed.

T045 PROD: r0 FINAL TASK PASS turn74 010588a.
exchange/Claude_TASK_T045_PROD_Install_Owner_Steps_r0_20261207.md,
exchange/T045_evidence/T045_owner_console_20261207.txt.
Entry812 all preflight gates met, old engine/128 folders,
show and actual27 infra/0 methods, before-install backup, own
held-lock child --no-update, REBUILD128 at10/auto, distinct positive
worker PIDs not job PID, stored new engine, RC0/no locks.
Same forecasts/scores/OV1 counts as QA; PB13022 writes vs QA13024,
DEV13026. Normal run added PB1594,64 forecasts/scores,38 reports;
Oz no change, no rebuild, LAST all current; RC0, all locks absent,
DEV tracked status unchanged. Turn75 ced9cc4 FINAL PASS.
ReportWriter.write_bytes counts physical writes only, skipping
already identical bytes. Report-write counts not inventories,
exact QA-PROD two-file cause unverified; not a software finding,
no repeat or comparator required. Optional bounded read-only
archive/REPORT_SETTINGS/made_times comparison only if owner wants.

Backups recorded in actual consoles: DEV on-demand
DEV_20261207_125045_on_demand.zip, after-job DEV_20261207_134420_after_job.zip;
QA_20261207_164245_before_install.zip, QA_20261207_170248_after_job.zip,
QA_20261207_171145_after_job.zip;
PROD_20261207_185435_before_install.zip, PROD_20261207_191456_after_job.zip,
PROD_20261207_201811_after_job.zip, under corresponding backup roots.
Owner later on-demand backups mentioned819, actual lines not supplied.
Preserve backups; no automatic deletion, migration or copy.

### 6AB.2 Qualification and limitations
T042 1207 tests all pass, STRICT PASS, 10 placed workers, RESULT SAME,
REPORTS SAME, AFTER ALL PASS, OUTSIDE UNCHANGED; rebuild872s, all
reports356s; T038 scratch launchers, Unicode path, own environment,
CMD redirection, inherited lock proved. See 6Z/6AA for exact reports.
Owner accepts disclosed gate deviations; no additional repeat tests.
10 on 3900X: cores0 6 3 9 1 7 4 10 2 8, L3 groups3 2 3 2;
Windows did NOT establish die pairing, UNVERIFIED by die. No exclusivity
of cores; auto uses available logical processors. 8 conservative, 12
supported but not recommended. i5 single L3, no placement,4 workers
recommended, C7 final acceptance deferred until actual establishment.
Fallback workers2 (1 on one usable CPU), auto default; max min(usable
logical CPUs,30). No continuous production sampling.
T042 recorded CCD0 80.5C CCD1 70.2C package power123W,4GHz held.
QA observed73C only, accepted810. PROD CSV
exchange/T045_evidence/3900X_2026_DEC_07_19h19_HWMonitor.csv
blob b7e40f4e, independently decoded turn75:2210 samples,0.5..1491s,
CCD0 78.5C,CCD1 68.5C,package75.875C, clocks3972.567..4003.952MHz
under load. Q3 attribution inferred from filename/duration/timing,
owner unsure (814), accepts provenance limitation816. No rerun.
No general thermal guarantee or claim of measured actual CCD mapping.
Thermal STOP at90C either CCD or earlier continuing climb. Owner only:
match current worker PID, never name/parent; safe Windows shutdown
if no worker matched, held power button last resort (757,769).
Ctrl+C once/wait, N to CMD prompt, actual ending clear; never during
Install/Copy/Restore. Final-build Ctrl+C/held Excel paths proof-read,
not run, accepted777-780. Second press residual; missing lock not
proof of gone workers. Contradicted handle or uncertainty ask first,
keep lock; follow RAT-156 manual sections8-9.
RAT-141 exact process-object ownership rule in section2; no other kill.
Runner rulebook v0.10 RAT-151, scratch-only on task-specific owner GO.

### 6AB.3 Documentation closure and intentionally stale flag
Owner option(a)816: corrected DEV repository only, no reflag/install
now. Turn76 bbc8828 example PASS, manual conditional M76-01..03;
turn77 99b60aa FINAL MANUAL PASS, all CLOSED, RAT-156 effective818.
Manual final blob249d3f87 (header status only after ef0f6e60 review).
Lock recovery: check relevant owner/job/worker PIDs and all participating
trees; no deletion if any ambiguity or contradicted handle, regardless
of exit code or KEPT line. Never kill to pass check. Interrupted Restore
ask first, no deletion. Only identified stale file in verified cwd,
check NO LOCK; follow printed recovery, not blind replay of install/copy.
Example INI blob1f1227f7 unchanged, comments only. No propagation of
example or edits of live INI comments by this change.
ROOT_FILES includes manual, not ENVIRONMENT.example.ini. GitHub DEV
launcher fingerprint ac7575b5be0c06f98919b17f02a7d1cf64d97441822c0a6da35bfe6c79bf1266
reported by Claude (818); reviewer checked dependency boundary, not
independently recalculated final numeric value. Flag afde996 still
ffc68b25 intentionally stale. At next authorised real install,
Make_Installable INFRA covers then-approved bytes, manual-only change
does not rebuild science. Unflagged infra is passed over, not promise
all method installs refuse. No reflag or install now. No code or
scientific template changes.

### 6AB.4 Process and science
Reviewer independently read actual full consoles/source and CSV;
distinguish static review, Claude's cloud tests and owner executions.
Useful lessons: both AIs missed manual/launcher fingerprint initially
(owner caught797); read actual inventory before asserting hashes.
Read back settings with program's own reader before dependent job
(DEV2-worker deviation799); gate displayed cwd before updater;
retain named thermal logs with explicit run/reset context; distinguish
physical writes from inventory; avoid retry/rebuild merely to fix
evidence gaps. Joint turns exposed meaningful safety issues without
reopening accepted science or requiring needless retests. Owner's
GO boundaries respected. This short note records reviewer view;
Claude's stock-take separately entry819. Do not treat handover as
independent new proof. Stage8 work done on3900X, C7 deferred.
Science: strict N-1 including metadata/seed/digest, separate games,
TOP/WORST from one frozen model, draw number only time axis;
two exploratory OV1 series, threshold40 investigative. No new
holdout in living scheme. Prevailing starts DEV1592/1709,
QA/PROD1594/1711. E68 RAT-127 separate study frozen starts
PB1594/Oz1712, build deferred; reassess prospective implications
before GO, never silently alter frozen starts. Other future methods,
stage1.5 and optional evaluator comparison as owner chooses.
No role reversal, no new science GO.

### 6AB.5 ZIP side project - requirements discussion proposed by owner
Owner now proposes after fresh Claude chat, discuss and agree ZIP
requirements; first reviewer/owner consolidate prior list before
involving Claude. This is exploratory requirements work, not
ratification of design or authority to build/install/migrate.
Read exchange/Claude_Two_PC_One_ZIP_Mechanism_Proposal_v0_2_20261203.md,
exchange/Parallel_Runner_Joint_Comparison_v0_1_20261203.md turn8,
exchange/ChatGPT_Two_PC_ZIP_Relocation_Requirement_v0_1_20261204.md,
entries643-646,649. Older SUBST/six paths/one-PROD/toolbox withdrawn.
Any role on either PC, arbitrary real local path depth, role suffix,
launcher-derived root and local settings, backup/transfer outside
tree, retain workers/spread. Recreate venv after move, update task
paths, scratch relocation acceptance for all roles. Two independent
PRODs, no network access by project, owner transfers ZIPs. DEV
software package to QA/PROD; PROD backup data to DEV, data/software/
both to QA, both only to other PROD; local settings preserved;
restore/bootstrap from outside target. Retirement intent in DEV
package, destination local next draw, repeat idempotent. PC origin
in ZIP and record provenance, don't restamp old lines or pool two
PRODs. R1 YES backup DEV on i5, R2 YES retirement, R3 NO new
comparator unless needed, R4 easy scratch comparison if feasible.
Turn8 TPC-01..09 CONDITIONAL proposal PASS, Claude turn9 parked649:
Q2 conservative full inventory/approval hash separate from versioned
science hash, include everything by default except narrow reviewed
plumbing exclusions, no silent restamp, one migration rebuild if
needed. Claude agrees and prefers NEVER execute archive code; trusted
local installed approved deploy code. TPC-03/04/05/07/08/09 agreement,
TPC-06 possible unattended-only STOP latch owner choice. Preserve
ZIP validation, explicit source/role, both-game recency, backup and
lock, safe local bootstrap, copy semantics, scientific identity,
provenance and existing multiprocessing. No dedicated comparison
tool unless needed. i5 venv test incomplete for unused package
(entry646); required four installed per author scan; clean dependency
procedure still to qualify. No repeat old R1..R4 questions.
Refresh old proposal against actual new code, don't assume old timing
or obsolete process rules. First owner requirements, then separate
consensus/specification, ratification and build/PC GOs. Do not take
turn9 without owner relay. No automatic migration or scheduled task.

## 7S. Historical next-work record at entry 820 (superseded by live section 7 above)
1. Owner considers/starts fresh Claude chat using H-1 v43 blurb.
   Claude records H-2 v46 and blurb pointers under standing RAT-153.
2. Owner/reviewer first review and consolidate ZIP requirements
   (6AB.5); owner decides activation and scope, then Claude turn9
   or new jointly agreed requirements document. No automatic spec,
   build, install or run GO. Earlier turn8 and entry649 preserved.
3. If owner authorises ZIP design, reconcile exact scope and remaining
   decisions (fingerprint migration, local installer/bootstrap,
   copy/restore, unattended STOP, origin, transition) with current
   code and new multiprocessing/RAT-156 manual. Review, ratify,
   separate build and operational qualification. i5 final acceptance
   when established. No re-run on 3900X for closed work.
4. Science, report review, E68 and future methods only owner chooses.
   No automatic role switch. Keep next numbers fresh. PASS is not GO.

---

# Historical material retained from H-2 v45

The following is the former detailed handover, with limited corrections
to live procedure wording. All former milestone statuses and next-work
sections are historical; live 6AB and 7 ABOVE override them. Rules
0A and 1-5 remain authoritative where not superseded by later owner
decisions. Previous editions retained unchanged at original Git paths.

## 0. Takeover and reading order

Read current main first, verify ratifications and later entries. This handover preserves
the evidence in prior editions and updates the live reading route, boundaries and next work.
Previous editions are unchanged. Historical paths removed in the tidy can be read
from tag before_tidy_20261201, via ARCHIVE_INDEX.md; do not restore or execute the
retired first system. Older handovers and former administrative designs are not authority.

Read in order:
1. This document, current HEAD and latest installed handovers.
2. exchange/Claude_The_Simple_Scheme_v0_2_20261126.md (entry 344); the owner's
   reframing in exchange/Claude_Comment_On_The_Owners_Reframing_Back_To_The_Research_v0_1_20261126.md.
3. exchange/DECISIONS/DECISION_LOG.md from entry 330 through latest; particularly
   550-784 (especially 738-784 and joint spreading turns 25-61),
   then all newer entries and shared discussion turns. Read exchange/CONTINUITY_NOW.md
   in full, doc/ROADMAP.md RAT-77, exchange/OWNER_REMINDERS.md.
   If the large decision log fetch returns empty, recover relevant entries from their
   exact commits' DECISION_LOG.md patches (as at the v29 takeover); disclose any gaps.
4. Latest ratified H-1: v42, ratified as committed under RAT-153, entry782,
   doc/HANDOVER/Claude_Primary_Handover_H1_v42.md (replaced v41); check later entries.
   H2 v43 superseded by v44 under standing RAT-153;
   Claude records pointers. Scope already clarified for both handovers.
   The archived continuity is history, not another NOW.
5. doc/CODING_PRACTICES_v0_1.md (RAT-40) and doc/FILE_FORM_STANDARD_v0_2.md
   (RAT-49), as amended by the simple scheme and RAT-142, doc/FILE_FORM_STANDARD_Amendment_UTF8_v0_3.md. Before actual new scientific
   methods both AIs reread RAT-40 and discuss minimal changes. Do not infer that
   stage 6 coding-practices discussion has happened from template acceptance.
6. a_p_r_i_r_DEV/README.md and OPERATIONS_MANUAL.md, master in DEV; doc/OPERATIONS_MANUAL.md
   pointer. Sections 0-10 and A-B for operations, C-D for research origins/inventory.
   Manual edition 3, RAT-84 plus RAT-90/97/98 and RAT-107 phase 3 words.
   Phase 3 installed in all three trees (entry 578). The updated manual (53 methods, with E_58,
   E_59, E_22, E_41, E_61, E_57) is installed in all three trees (entry 611).
   GitHub DEV manual/README now describe 64 variants; manual count and E12/E31 words corrected 207c983.
   All eleven additional variants and manual installed, entry648; S1 Windows full suite 1060 OK, entry672; S1-S6 complete, C05 real-data and Windows suite PASS; T038 remains.
   Read actual relevant code; follow any later installation records.
7. Reporting: RAT-74 doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md;
   RAT-80 doc/Predictive_Randomness_Reporting_Numbers_Worksheets_Addition_v0_4.md;
   RAT-92 doc/Predictive_Randomness_Reporting_Phase_2_Addition_v0_3.md with
   RAT-95 doc/Predictive_Randomness_Reporting_Phase_2_Amendment_A1_v0_2.md;
   RAT-105 doc/Predictive_Randomness_Reporting_Phase_3_Amendment_v0_2.md.
   R3 v0.5 section 17 governs measure definitions as amended. Phase 1 and 2
   implementation pointers and evidence are 6A-6H; phase 3 in 6I.1.
8. Accepted method template: a_p_r_i_r_DEV/method_template/README.md,
   METHOD_SPECIFICATION_TEMPLATE.md, RAT-101 v0.3 design and ledger there,
   implementation 71aa954/ffb92b7, entry 525 RAT-102. See 6H.2-6H.3.
   Old doc/METHOD_TEMPLATE removed under RAT-108; do not use it for new work.
9. RAT-108 tidy: exchange/Claude_Tree_Tidy_Inventory_And_Procedure_v0_3_20261201.md,
   exchange/Claude_Tree_Tidy_Removal_List_P1_v0_3_20261201.txt, ARCHIVE_INDEX.md,
   exchange/Claude_Tree_Tidy_P6_Leftovers_v0_1_20261201.md, entries 538-549.
   Runner CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md v0.10 RAT-151 (formerly v0.9 RAT-109), root settings
   and synchronised setup template. P6 completed (578); post-tidy full-project
   backup and USB copies verified (581). No remaining tidy task.
10. Current stage 6/7: exchange/Stage6_Method_Selection_Comparison_v0_1_20261201.md,
    section 0 turn/status and section 7 turns 28 onward, through the latest (28-38 the block of three,
    40-45 the E_41 speed side project, 44-53 E_57, 54-55 handover check,
    56-64 E_68 study, 65-66 PC session/GMP recommendation, 67-77 chaos pair,
    78-85 E12/E28/E31; see 6P); the table is an index,
    the turns and the log the record;
    doc/Method_Selection_Process_v1_0.md
    (RAT-112); doc/Predictive_Randomness_E45_Method_Specification_v0_2.md (RAT-113);
    doc/Predictive_Randomness_E58_E59_Method_Specification_v0_2.md (RAT-117, ratified);
    doc/Predictive_Randomness_E22_, _E41_, _E61_ and _E57_Method_Specification_v0_2.md (RAT-121 to RAT-124);
    the code src/methods/E_022, E_041, E_061, E_057 and their tests (d99e177, 516ec80, 3b63771, 14a0234);
    E_41's speed side project exchange/CLAUDE_WEB_TOOLS/e41_speed/ (turns 41-45, 65-66).
    E_68: doc/Predictive_Randomness_E68_Study_Specification_v0_2.md (RAT-127),
    including binding section 15; candidate and design note in exchange/, scratch
    exchange/CLAUDE_WEB_TOOLS/e68/ (invented draws only); review turns 58, 61, 63.
    Earlier E58/E59 scratch is in exchange/CLAUDE_WEB_TOOLS/e58_e59/. Read 6J-6K
    for mathematical background, 6L-6O for earlier reviews and PC baseline.
    Read 6P for latest method reviews; 6Z and 7 for CURRENT state and next work; 6Q-6Y are historical. Ratified chaos pair:
    doc/Predictive_Randomness_E46_E48_Method_Specification_v0_2.md (RAT-130/131);
    ratified next three: doc/Predictive_Randomness_E12_E28_E31_Method_Specification_v0_2.md
    (RAT-132/133/134). Original runner proposal (6P.5), historical investigation (6R):
    exchange/ChatGPT_Parallel_Research_Runner_Joint_Investigation_Proposal_v0_1_20261203.md.
11. Multiprocessing: read 6V (completed proof), 6W (historical), 6X and 7, ratified
    doc/Predictive_Randomness_Multiprocessing_Design_v0_3.md (RAT-140),
    doc/FILE_FORM_STANDARD_Amendment_UTF8_v0_3.md (RAT-142),
    RAT-141 exact words in entry662 and section2 below. Owner GO664,
    timing665, window removed674. Shared discussion turns1-10:
    exchange/Multiprocessing_And_File_Form_Joint_Discussion_v0_1_20261204.md.
    Read exact v0.3 design and turn9 gates; historical candidates
    and measurements in 6S. S1 static and Windows gate complete,
    REPORT_T033/T034 under CLAUDE_CODE_WORKING_FOLDER_TREE/outbox.
    S2 FINAL PASS static 9e3359e; 6T lists earlier correction/review files.
    S3/S3a 7be9cd8, S4 9fa3392, S5 d6738d5 FINAL PASS static;
    6U indexes review/correction papers, entry681 timing and C05.
    S6 FINAL PASS 0fa0374; RAT148/149/150/151; actual T035/T036/T037 reports
    and 344ff3d real-data verdict, T039 review 2ac5d27; T038 outstanding.
    See 6V, 6W and 6X. T039 actual REPORT_T039.md PASS entry708;
    owner decisions709-737, initial candidate exchange/Claude_Worker_Spreading_Specification_v0_1_20261205.md
    (not ratified), exchange/Worker_Spreading_Joint_Discussion_v0_1_20261205.md turns1-24.
    Then worker spreading after turn24: turns 25-44 and entries 738-763 (6Y): the probe v0.4,
    S_core, C8/C10/C12, the owner's decision751, the production specification v0.2-v0.4 (RAT-154,
    doc/Predictive_Randomness_Worker_Spreading_Specification_v0_4.md), the build 1765d51 and its
    covering note exchange/Claude_Worker_Spreading_Build_Covering_Note_v0_1_20261206.md, turn44.
    Then turns 45-61, entries764-784, live 6Z: b133e8d FINAL BUILD PASS,
    T042 Windows/real-data PASS, Ctrl+C/Excel proof-read, T038 r1 FINAL TASK PASS.
    Read current NEXT TO WRITE. No PC run or install authority.
    Earlier runner consensus and measurements: old exchange/
    Parallel_Runner_Joint_Comparison_v0_1_20261203.md turns 1-4,
    independent papers a3c6caa/a3f4b5b. Turns 5-8 ZIP history;
    Claude turn9 PARKED. Proposal exchange/
    Claude_Two_PC_One_ZIP_Mechanism_Proposal_v0_2_20261203.md
    (99e901a), review eba3d07; entry649. Relocation requirement d01f7d1; see 6U and 6Z.6. Parked until owner stock-take.
    Roles paper doc/ChatGPT_Proposed_Collaborative_New_Method_Workflow_v0_1_20261130.md
    (ed238116), five AI-roles papers and decisions as needed.
    No automatic role change or new GO.

First reply: actual current position, outstanding items, what is authorised, next
recommendation and uncertainties. Read only until owner accepts takeover or
specifically authorises work. No automatic tests, edits or commits.

## 0A. How we work now (read this before your first turn)

The owner wants to relay as little as possible. Since entry 558 the AIs negotiate in **shared discussion documents
on GitHub**, taking turns; he nudges and decides. The science discussion is
`exchange/Stage6_Method_Selection_Comparison_v0_1_20261201.md`. It has carried the method selection, the
pilot-wave mathematics, the E_45, E_58/E_59, block-of-three and E_57 specifications and reviews, the E_41
speed side project, E_68 standalone study, E_46/E_48 and E_12/E_28/E_31.
The active infrastructure discussion is
`exchange/Worker_Spreading_Joint_Discussion_v0_1_20261205.md`.
Historical status superseded by live 6AB; read current NEXT TO WRITE.
Prior exchange/Multiprocessing_And_File_Form_Joint_Discussion_v0_1_20261204.md:
both v0.3 candidates FINAL PASS turn9, recorded turn10 entry661;
NEXT TO WRITE nobody; designs ratified entry662, build GO664.
S1-S6, C05, T038 and T042 FINAL PASS; all three 3900X installs FINAL PASS.
T039 unspread8 reporting experiment PASS entry708.
Old `exchange/Parallel_Runner_Joint_Comparison_v0_1_20261203.md`
is parked (Claude turn9 owed for ZIP). Separate turn counters;
latest attributed turn and owner directions control.
Do not write a turn without actual owner relay.

**Its layout.** Sections 1-5: the previous reviewer's original comparison (history; do not change). Section 0:
the seven rules, the **NEXT TO WRITE** line, and the **status table** (the owner's page: numbered rows, columns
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

**Where we are exactly (entry784 and turn61, 7 December):**
S1-S6 FINAL PASS; C05 and T039 prior passes stand. Worker spreading
RAT-154 final build b133e8d FINAL PASS; T042 Windows1207/1207 and
strict gate, full real-data rebuild/report equivalence at 10/auto
FINAL TECHNICAL PASS. Owner accepted disclosed procedural deviation.
Ctrl+C/Excel proof-read complete, no live tests, residual risks
accepted by owner, no code changes. T038 part A r1 FINAL TASK PASS
(turn61); U01 agreed, separate run GO needed. Then manual/INFRA,
DEV, QA full normal run, PROD, owner's separate approvals. H-2 v44
and blurb pre-ratified. See 6Z and 7. ZIP parked; potential temporary
roles only after side project complete and explicit owner decision.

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
reviews when available. Self-review is not independent approval. See 6P.5.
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
phase 3 words RAT-107 installed in all three trees (578); verify current installed copies.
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
needed. Section 9 and related reporting wording are amended by RAT-74 A1 v0.5 (see 6A).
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
QA can equal or be ahead of PROD. QA is not a gate. See 6I.2.

Settings: identical form, role line differs; role sections specify tree_root and backup_root.
Local root comes from launcher, not current directory or configured path; role suffix and actual
real absolute Windows path must agree. Validate both ends of copies; create only absent/empty tree.
No duplicate/nested tree roots; no backup root equal to or inside ANY tree. Never copy settings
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

Run_Research: local updater unless --no-update (default window current month plus five prior; wider standalone
--months-back 0..60 if no overlap; do not bypass overlap checks), rebuild stale data, fill/catch up, forecast next draw,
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
returned the calculation; an intended, interrupted or unexecuted call is not evidence. See 6P.6. No demand to repeat unaffected tests solely for completeness.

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
No blanket conversion, raw/frozen/external/GAIS untouched. S6
implementation/proof pending, inspect every reader/writer and name
any proposed updater change to owner before touching.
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
highest existing + 1, currently EX_334 next (EX_333 last), subject to fresh fetch. Owner record of
decision is authoritative; do not silently change choices. Claude's Fable (High) model rule is
Claude's; do not claim to select Claude's model or change user's model setting.

## 6. Historical establishment baseline (entry 407, 28 November 2026)

Old design A/B/C accepted (EX_321/327/333) but never installed; set aside entry 330. Simple scheme agreed
344, direct Claude code commits to a_p_r_i_r_DEV approved 342. H-1 v17r1 RAT-64, H-2 v11 RAT-65.
Steps 1-4 complete. Work order 365 items 1-6 and the DEV wording-fix rebuild complete.
Item 7: QA and PROD established (400, 402). Manual edition 2 ratified and deployed (406-407).
Frozen top level retained pending tidy. No outstanding findings on the installed system.
At entry 407 the revised tidy candidate was next; entries 410-421 put reporting work first.
See sections 6A-6C for current position. No tidy ratification or GO yet.

Step 1: 4985468177213245ddd8c86c9e01579143417bba, living subtree copied.
Step 2: aedda2e; accepted/invented results SAME; 161 tests. RAT-61 choices with later amendments.
Corrections 57ca865 (354), owner approvals 356: global engine rebuild deletes absent-method results too,
obsolete reports removed, malformed IN_PLACE_SINCE repaired before reading status, retirement forecast
and score at boundary removed. Full exploratory OV-1 comparison added. Ordinary absent-method results
remain outside global rebuild and excluded from reports. All three flags tracked in DEV (352).
Updater excluded from engine fingerprint (356). No formal recheck requested.

Step 3: d4f01e0 (357), simplified local updater, original validation/ledger comparison retained,
Mode H removed. Reviewer accepted overall. Corrections 2ebbb11 (359): website Stop suppresses further
fetches in that job, both games continue on accepted local results if reader accepts; other failures
do not suppress other game's fetch; failure warning does not assert no results added; final URL
rechecked immediately before parse. Updater comparison SAME; 192 tests. Common entry and single lock
carried to 4a and addressed. Exact intended HTTPS host/accepted final URL checks are not a network
firewall against browser subrequests. No AI/local-runner real site contact.

Step 4a: 3effdbe (361), 213 tests, updater and engine comparisons SAME; accepted choices 362.
Reviewer reading: backup os.walk must raise listing errors, Make_Installable reads under lock,
Who_Uses read-only exception. All corrected e452f32 (363), 215 tests. No recheck requested.

Step 4b: 42bb082 (364), 270 tests, 15 planted faults caught, Linux child-process install test passed.
End-of-step-4 accepted-results comparison SAME: PB 15,118 forecasts and 15,078 scores, Oz 6,598 and
6,558, 40 methods each game; both OV-1 series line by line; 901 and 475 report files byte for byte.
Reviewer concurred with design and choices, four findings confirmed and corrected 068c93f (365):
F01 launcher installation-only fingerprint; F02 shared helper checks readable refused declarations;
F03 source preflight for both games and nonempty enumeration before removal; F04 Popen wait in steps
without kill on Ctrl+C, keep lock until child ends. Windows console Ctrl+C can reach child itself;
no command ends another process. README clarifies damaged-tree manual rename-aside and PROD lock.
277 tests, all four re-planted faults caught, no repeat full comparison requested. Owner approved
choices, source lock and reversed seeding work order at 17:33 (365).

Report wording: 168b896 and refinements 56cc3ec (366), accepted. RETIRED/method replace old wording.
Both OV-1 series exploratory, reference line 40, no error bound claimed. "Score (numerical lower
bound)", forecasts use permitted earlier-draw view, choices may depend on observed results, each
draw at most once; safeguards do not establish independence of method choices. 280 reported cloud
tests; reports-only comparison SAME (controlled experiment; never manually set operational fingerprint).
Above implementation evidence was author-reported cloud Linux; reviewer inspected named commits.

Handovers RAT-64/65 and rulebook v0.8 RAT-66 installed (367,370). T029-T031 tasks reviewed; corrections
4180ac2 (369). Scratch TMP/TEMP/PIP_CACHE_DIR and T031 interpreter exception agreed (366).
T029 STOPs: backslash deny patterns and escaped variants did not refuse; settings r2 installed (375)
adds four backslash-independent project-path patterns (*T:*a_p_r_i_r*, lower case and G: analogues).
Avoid bare *T:* (trailing :* syntax). All seven harmless probes refused; no broader protection claim.
Next STOP: inherited VIRTUAL_ENV; command-local subshell unset only, 7bfc772 (376-377); inherited
PATH may remain; scripts verify destination. Next STOP: test fixture CRLF/LF mismatch, 165d19f;
two fixture changes only, actual diff read. Reproduced by author with CRLF simulation; corrected
suite passed normally and simulated. Failed run: 276 passed, 1 failed, 3 skipped (379).

T029 PASS a0662da (380): 280 run, 277 passed, 3 expected skips (frozen reference absent), zero errors
or failures, exit 0; scratch own Python 3.15.2, 39 requirements; seven probes refused, temp empty,
no deviations. T030 PASS 607834e (382): all 31 steps, ten minutes, three scratch trees with invented
results and own venvs. Create_Tree QA/PROD, Install --show and actual child job under lock (no lock
left), stale flag, Backup, Retire all three and PROD job, Copy_From_PROD both (QA job zero forecasts
and scores), Restore (Windows rename aside, 563 files restored), three planted refusals, Who_Uses.
Reviewer accepts both, no repeats. Simulated Ctrl+C tests do not prove real console interruption
cannot reach the child.

DEV first fill (383): owner --no-update, 49 minutes, backup DEV_20261127_215052_after_job.zip.
PB through 1591: 15,118 forecasts, 15,078 scores; Oz through 1708: 6,598 / 6,558; 40 methods each.
40 IN_PLACE_SINCE files committed 62872f8, matching method fingerprints and both establishment draws
(1591/1708), zero form faults across 229 tracked DEV files.

T031 PASS 22ea440 (384): real DEV first fill copied by reading, fingerprint matched, frozen engine
filled in scratch, establishment aligned only in scratch, both rerun with real DEV Python 3.15.2,
numpy 2.5.5, --no-update. No REBUILD in new scratch tree. Twelve SAME lines and RESULT: SAME.
PB: 40 methods, 15,118 forecasts, 15,078 scores, second OV-1 41 lines (1551-1591), all-draws 447,
901 reports (2,710 declared wording replacements). Oz: 40, 6,598, 6,558, second OV-1 41 lines
(1668-1708), all-draws 234, 475 reports (1,432 replacements). Total 21,716 forecasts, 21,636 scores,
763 OV-1 lines, 1,376 reports matched with agreed normalisations. Reversed seeding saved a repeat
DEV computation; artificial alignment never written back. Owner accepted 385; reviewer accepted
reported evidence, not independently repeated. Equivalence of tested computations, not validation
of speculative hypotheses. Accepted runner deviations: unchanged background commands finish before
advancing; file tool for authorised report when guards refuse command text.

First real fetch by owner alone (386), 28 Nov 08:05: each game 24 overlapping matched, 2 added,
0 warnings, grabs kept, old masters backed up. PB now 1593, Oz 1710. Owner inspected files.
Normal DEV job 08:13-08:17 (387): both 26 matched, 0 added, 0 warnings, 80 forecasts and 80 scores
each, 2 series and 12 report files each, no REBUILD. Backup DEV_20261128_081745_after_job.zip.
Prevailing OV-1 PB 1592-1593, 0.983267352796; Oz 1709-1710, 0.997794221022; below reference 40.
These are real DEV establishment cohorts, not T031's 41-line aligned cohorts.

Owner noticed "worked through draw 1594 of 1593" (387). Reviewer independently read run_game and
complete_draw: next target included, scoring restricted to <= latest actual, wording defect only.
Owner chose immediate fix (388), before QA/PROD. Commit 8fce853: complete diff read (PASS,389);
one file, two lines, "processed target draw {draw} (results on file through {last_draw})".
No control-flow or scientific changes; 280 author-reported cloud tests pass. Engine fingerprint
changes, updater and method fingerprints unchanged. Normal rebuild mechanism, no exemptions,
no comparison campaign. DEV rebuild --no-update agreed (389), but owner ran ordinary job (393):
28 Nov 08:28-09:17, 49 min, updater 26 matched/0 added/0 warnings in each game, unchanged data.
One REBUILD, all 80 stored method results deleted and rebuilt; PB 15,198 forecasts / 15,158 scores
through 1593, Oz 6,678 / 6,638 through 1710; next targets 1594/1711. Corrected progress displayed.
Prevailing OV-1 unchanged to last digit (PB 1592-1593, 0.983267352796; Oz 1709-1710, 0.997794221022).
904/478 report files; DEV_20261128_091700_after_job.zip. All past forecasts now recomputed after
outcomes were on file, bookkeeping only. Owner git status clean (394); all 40 establishment flags
unchanged. Reviewer accepts reported outcome. No repeat rebuild or comparison needed.
H-2 v12 installed 436f05e9 (blurb e3b14c7a), RAT-67 entry 390; H-1 v18 RAT-68 entry 392.
At 5498e5a, 41 I_AM_INSTALLABLE flags (INFRA and 40 variants) committed. QA CREATED (396):
Create_Tree QA copied 157 software and 12 accepted-results files, settings last; own .venv
Python 3.15.2, numpy 2.5.5, 39 direct requirements. Owner chose an ordinary fetching first job.
QA first fill (399), 10:31-11:19, 48 min: PB 15,198 forecasts / 15,158 scores, Oz 6,678 / 6,638,
904/478 report files; accepted results through 1593/1710. Prevailing OV-1 starts 1594/1711,
no line yet (local establishment; C01). PB fetch 26 overlap matched, added 0, warnings 0.
Oz STOP: expected at least 26 headings, saw 0 after 15 seconds, not a block/challenge page.
No accepted Oz results changed; no more fetching in job; existing results used, warning repeated,
exit 1. Backup QA_20261128_111906_after_job.zip. Reviewer accepted science and safe failure
handling on reported evidence. One owner-authorised standalone retry at 11:22 (400): both games
26 matched, added 0, warnings 0. Record as transient fetch failure of UNKNOWN cause, not a proven
website fault. QA established. Do not repeat fill, change timeout, or add automatic retries.
For similar genuinely transient failure only, one standalone retry after pause; if new draws accepted,
run --no-update for catch-up, if unchanged and job complete nothing further; recurrence means stop
fetching and investigate. Other STOPs are not automatically retryable.

PROD CREATED and ESTABLISHED (402): owner Create_Tree PROD, settings written 11:25; own .venv from
plain CMD (Python 3.15.2, all 39 direct and 87 installed versions matched QA, Claude compared).
Ordinary first Run_Research job 11:31-12:19, both games 26 matched, 0 added, 0 warnings. No recurrence.
Same totals, reports, input endpoints and local prevailing start as QA. Backup
PROD_20261128_121921_after_job.zip; clean finish. Reviewer accepts reported evidence.
Work order item 7 complete. Routine: owner runs Run_Research.bat in PROD after each draw.
Do not repeat setup, first fills or comparison. No AI or runner contacts the lottery site.

Manual: owner requested how-to and full command reference (401); v0.1 independent review OM-C01-C16,
E01/E02 (exchange/ChatGPT_Operations_Manual_v0_1_Review_20261128.md), v0.2 focused check PASS subject
to R01-R05 (403-404); all corrected. RAT-70 edition 1 installed cc9977d; reviewer PASS on
5812b70: only ROOT_FILES in deploy/tree_parts.py and two tests changed; tests cover manual install,
edit, INFRA flag staleness, unchanged engine fingerprint/no REBUILD, new tree and PROD software copy.
282 tests reported PASS, pyflakes clean, file form 0 faults; reviewer read diff, did not run tests.
5e0e308 doc/ pointer and DEV README updated. No further implementation corrections requested.

Owner expanded research inventory and directed temporary numbers and NL-means LAST (405).
Reviewer draft 81b0280:
exchange/ChatGPT_Operations_Manual_Expanded_Research_Appendices_DRAFT_20261128.md.
RAT-71 (406) ratified edition 2; installed 2fc0899 at a_p_r_i_r_DEV/OPERATIONS_MANUAL.md.
1,685 lines, CRLF/ASCII, file form 0 faults. Claude verified word sequence identical to draft
apart from edition/status; sections 0-10, A/B byte-identical to edition 1. Appendix C expanded,
D preserves R1 section 4.7 and Methods A/B substantive proposals; historical material is not a
new operational obligation. Master is ratified, do not reopen it merely for review ceremony.

MANUAL DEPLOYED (407): owner Make_Installable INFRA, flag commit 16d2071; engine 75c7e6195c53...
unchanged, updater 69f204cea1c2..., root-file fingerprint 732181fc0cc3.... QA and PROD installs
each one infrastructure file, zero methods, backup before and after, --no-update job zero new
forecasts/scores/series/report files in both games, no REBUILD, clean Install finished. Backups:
QA_20261128_132158_before_install.zip, QA_20261128_132455_after_job.zip,
PROD_20261128_132504_before_install.zip, PROD_20261128_132809_after_job.zip.
At entry 407 all three trees held edition 2; now edition 3, see 6C. Minor observed wording "only the updater
or the launchers differ": broaden to root files when next changing deploy/, not a separate change.
No outstanding installed-system findings. Evidence: reviewer static inspection, accepted
author/runner/owner reports; not independent runtime execution.

## 6A. Reporting discussion and RAT-74: consensus record (entries 408-421)

RAT-72 H-1 v19 and RAT-73 H-2 v14 installed/agreed at entry 409. H-1 v20 candidate
now names the ratified design, entry 421; 387 lines, SHA-256
465cbd02da6084479d8e0178b8554dd5d5769d0dd35b59b6875286b0ce64328e.
RAT-75 ratified H-1 v20 at entry 422; RAT-76 ratified H-2 v15 at entry 424.
See section 6B for subsequent milestones; read current main before reviewing or writing.

Entry 410: owner's original ranking requirements not yet built in living system. Current league
orders TOP main hits alone. Owner wants all readouts, both barrels, all agreed measures and
clear legends. Reporting now precedes tidy. Entries 411-415: Claude proposal v0.1; reviewer
discussion v0.1 and v0.3 (46c54c6); Claude v0.2 and v0.4 (390361b); substantive consensus
entry 414; Claude final design v0.2 add50b6 and separate A1 candidate e7a600d.
Owner preferred one governing document. Reviewer merged both and focused corrections in
exchange/ChatGPT_Reporting_Design_And_Specification_Amendment_A1_CANDIDATE_v0_3_20261128.md
(3372e4b). Claude agreed all but initial migration scope, then owner decisions clarified it.
v0.4 9bf5ab8 (417); v0.5 30ec387 (419) settles endpoint-relative retirement, staleness,
coverage and workbook retention. Reviewer retrieved and compared v0.5 with v0.4, changes
only declared sections, PASS. Owner "I ratify it" 20:06, entry 421. Installed governing file:
doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md
at b50d220, 777 lines ASCII/CRLF, SHA-256
c0f6b1edc52512fb7d9d8e1d395346ab2723bffa2dde6a4d591795440d400f48.
Claude reports title/status only changed from candidate. Earlier candidates remain history,
not alternative authority. At entry 421 no implementation yet; see 6B for code plan and S1.
No reviewer independent runtime execution of reporting suite; owner proof, MEASURE and deployment completed (6C).

Core ratified design (read full A1 for precise definitions; this is a recovery index):
- Game-specific DRAW NUMBER only scientific time axis (MRD-12). Dates/times only
  operational/provenance, never windows, chart axes, recurrence, staleness. No pooled games.
- Separate src/reporting/ and reporting fingerprint, excluded from engine fingerprint;
  all printing moves there, no real forecast/score/OV-1 recomputation on report-only path.
  Research job computes science and both series then invokes reporting under same lock.
  Report-only validates installed engine/method producer fingerprints, accepted results,
  flags, stored science and series metadata via read-only checks. Refusal names what to fix;
  no automatic rebuild, no updater; no stale report represented as current. Writes only
  reports area (lock as existing scheme). Foreign uninstalled lists ignored, not corrupt
  installed inputs. Missing versus legitimate empty series distinct.
- TOP and WORST separate equally ranked tracks, same model for each target. Method-level
  MR5/MR10 and probability measures, and MR11 pair, not duplicated as two track tests.
  OWN_SET cumulative through endpoint T, first/last draw, n, gaps, LOW_N under 30, before/
  after-result-on-file, status. Current methods evaluated retrospectively over their
  available history, not a reconstruction of historical installation cohorts.
  Fixed-grid tag derived from expected targets/minimum history; outcome-dependent failures,
  missing expected scores, retirement at/before T or unverified selection flagged, figures
  still shown. No old administrative or holdout machinery. All results exploratory.
- Phase 1: MR0, MR1.RAW/Z, MR1-T, all MR4 exact/cumulative divisions, band 2-3 and any
  prize; MR7 MAIN and PB rate/raw excess/Z; MR17.SUM and EQ Powerball only. 16 default text
  sorts PB, 11 Oz; all measures/sorts computed even disabled. MR4.X.1/C.1 aliases, count
  distinct tests once. 23 tests per PB track, 16 Oz before directions; count actual
  applicable units dynamically. Both inclusive tails and separate sigmas, signed Z =
  max(0,isf(P_up))-max(0,isf(P_lo)); unrounded keys, true competition ties, undefined
  unranked. MR0 lexicographic then MR1 bits/draw; Z sorts raw excess secondary as A6.
  No p-value for MR1-T or descriptive order; MR0 side reference not whole-vector p-value.
  Zero wins need not yield neutral signed Z. Numerical log tails, no cancellation.
- MR1 exact in principle, down/up grid brackets BOTH observed and null scores: upper
  tail bounded by P(L >= u_obs), P(U >= l_obs); lower by P(U <= l_obs), P(L <= u_obs).
  Monotone signed Z bounds, show one Z when same two decimals else interval; finite
  midpoint including zero, finite endpoint if one infinite, no invented key if both
  unbounded. Overlaps incl nonadjacent tagged order not resolved; no false ties;
  demonstrable true ties allowed. Validate numerical bounds independently, benchmark,
  labelled R3 N1 fallback with uncertainty if impractical. C01 tightening and C02 numeric
  qualification in section 6B control the S2 implementation; benchmark is author evidence.
- MR17 SUM=M+B, main variance 392/425, PB .0475; main about 95.1 percent of variance.
  EQ=(M-1.4n)/sqrt(n*392/425)+(B-n/20)/sqrt(n*.0475), equal null variance contributions.
  k=sqrt(6272/323) irrational; exact integer boundary and inclusive conditional tail
  sum over b, P(B=b)*P(M>=m_obs+ceil((b_obs-b)*k)); lower analogous. Raw E distinct
  from signed tail Z. Fair fixed-grid reference, not proof of prediction.
- Yardsticks ideal independent median maximum illustrative, Bonferroni 0.05 scoped
  one/both ends and all implemented distinct applicable tests independent of switches;
  reference only, not guaranteed exploratory error bound or discovery. Dependence note.
- Text reading view fixed core including hits per draw/excess, last ten, prize counts,
  coverage, provenance, OV-1 start, tags; criterion details and enabled ranks; intro
  and full legend/worked example. Full rectangular CSV/XLSX all implemented applicable
  values and ranks incl off sorts. Phase 1 Rankings, Legends, Fair reference workbook.
  No Excel dependency at runtime except XlsxWriter package. Later charts native draw axes,
  detail pivot-ready, deterministic observations, no averaging ranks/p-values/sigmas.
- REPORT_SETTINGS.ini local per tree, distributed REPORT_SETTINGS.example.ini,
  absent defaults, unknown/invalid refuses. Install/copy never replace local settings;
  backup/restore keeps them. Switches sorts/formats only, not science or yardstick counts.
- Run_Reports.bat LAST / DRAW n / ALL [--workbooks], --game POWERBALL|OZLOTTO|BOTH
  as A2; no calendar alignment. Mixed-game and invalid/no-score endpoints in code plan.
  LAST initial migration removes old league files, makes latest only; then each newly
  scored draw, incl catch-up. ALL explicit recalculation every scored endpoint;
  once ALL establishes full text/CSV coverage maintain it, incl historical new scored
  endpoints; pending failures retry. Latest workbook rolling; explicit DRAW n and
  ALL --workbooks requests kept current; prior rolling latest removed unless requested.
  ALL without workbooks does not create every historical workbook. Owner deletion of
  reports folder resets LAST, does not touch science. No unsolicited delete.
- Actual staleness by endpoint T: engine/reporting/settings/tree changes; changed
  forecast/score/OV-1 line at/before T; relevant method added/removed/changed; retirement
  from R<=T. Later retirement/new draw/only later method targets do not invalidate
  earlier reports. Endpoint-relative status, cohort and tags. Conservative regeneration
  of MORE than stale is permitted if simplest and measured cost acceptable, never less.
  No elaborate dependency-tracking needed if cost fine. Copied PROD reports reconciled
  under destination settings/tree identity. Inventory survives rebuild/interruption;
  ENGINE CEASES deleting reports folder; reporting alone manages it. Invalid/disabled
  outputs removed, stale removed then remade; pending retained; locked Excel file left
  untouched and NOT CURRENT in made_times.csv with incomplete status. Refusal/currency
  honest even across interruptions; scientific results stand after report failure.
- Store prevailing OV-1 blocked reason and explicit no-block state bound to series/
  input identity. GameRecords.cutoff always None under simple scheme: do NOT persist
  or revive old cutoff/barrier. Preserve same-input old next-draw and OV-1 output before
  intended legend changes. New ranking CSV rectangular, provenance via columns/side metadata.
- One engine relocation change causes ordinary full scientific rebuild; prove each
  forecast scientific content/digest, scores, both OV-1 series, identities/targets/
  establishment equal, explicitly normalize only provenance/envelopes. Same-input moved
  printouts match; XLSX semantic equality not ZIP metadata science. Back up first.
  Rebuild loses active before-result-on-file status of older forecasts; acknowledged
  (entry 412), not a new preservation system. If mismatch, STOP equivalence and
  distinguish environment effects; old-code controlled rebuild only with separate GO.
  Subsequent reporting-only installs no scientific rebuild, unless later measure needs
  additional stored science (table separately). Existing infrastructure flag/install/
  copy/restore/verification accommodate separate reporting identity, no new install/copy/restore tool.
  Read-only compare_science_with_backup.py accepted in code-plan review; see 6B.
- Phase 2 promptly: MR16 (all events, exact intervals, threshold/power; dedup only
  identical events) and MR5 first; MR10/BOTTOM, MR11; workbook detail/highlights/charts.
  Phase 3 MR2,3,8,9,12,13,15 and native-probability MR6/14. R3 retained, no fake
  probabilities; approximate/unscheduled simulation caveats labelled. In-sample,
  other N1 uses, common set/start draw, Oz supplementary diagnostic deferred.
- MEASURE in DEV after ordinary job: LAST, ALL, ALL --workbooks separately; each game
  and MR1 included, measure actual time. Owner removes DEV reports folders and runs ALL
  without historical workbooks after third timing unless chooses to keep them; this is
  explicit owner action, not automatic deletion. If cost acceptable, ALL once each tree
  establishes intended coverage; otherwise agree finer rule before ALL. Route A
  DEV->QA->PROD or B DEV->PROD->copy both QA chosen by owner after DEV proof.
  RAT-77 as sequenced by entry 469: full stage 1.5 now; phases 2 and 3 afterwards,
  subject to genuine missing inputs, then focused review of additions/changes, backups/tidy.

Dependencies: owner d16fa7b added XlsxWriter to living
a_p_r_i_r_DEV/install_upgrade_dependencies_into_venv.bat (single APP_PACKAGES list),
renewed INFRA flag; scientific engine 75c7e6195c53... and updater 69f204cea1c2...
unchanged, root fingerprint changed to 550edc165b44.... Owner ran installer in all
three environments (entry 413). Per-user Python separate VERIFY passed 40 direct,
XlsxWriter 3.3.4. Owner assumes core versions unchanged as installations <1 day old.
Entry 414 records reviewer PyPI release-history support (NumPy 2.5.5, SciPy 1.18.1,
pandas 3.1.1, threadpoolctl 3.8.0, BLAKE3 1.0.11 all predate installs), not proof
of every installed environment; Claude/owner agree no further investigation unless
phase 1 equivalence differs. Actual versions in job logs; do not initiate package
upgrades. No code or scientific records modified by reviewer in reporting discussion.

## 6B. Reporting implementation foundations (entries 422-431; historical S1 record)

RAT-75 H-1 v20 installed 149aa18, entry 422. RAT-76 H-2 v15 installed by reviewer
9432053 (handover), 51d4d69 (blurb); entry 424 records ratification. RAT-77 ROADMAP.md
installed f2d346f, entry 427; reviewer independently read and PASS in full. Claude maintains
status; both handovers refer to roadmap. Stage 1.5 owner review all latest reports and all
workbook tabs, selected historical endpoints and interesting TOP/WORST performances; both AIs
help independently verify observations. No new administration or approval framework.

Code plan v0.1 (f21b657, entry 425): reviewer accepted five slices, one rebuild per tree,
MR1 grid 0.0001 bit in principle, conservative regeneration subject to MEASURE, permanent
read-only comparison tool. Five focused findings C01-C05. Claude v0.2 (304d6e1, entry 426)
accepted all; reviewer read actual v0.2, PASS for S1 on owner GO, three implementation
qualifications in entry 428. No further plan edition requested. Rehearsal of two extra
49-minute rebuilds dropped. The design governs the plan, subsequent decisions govern both.

Authoritative plan: exchange/Claude_Reporting_Code_Plan_v0_2_20261128.md. Five slices:
S1 move all existing saved printing; engine change once for installation, same bytes.
S2 laws, measures, sort registry and cumulative track table; no change to printouts.
S3 rankings TXT/CSV, settings, inventory, command modes, failures, timings; replaces league.
S4 workbook Rankings, Legends, Fair reference, RAT-80 Numbers worksheet; held-open handling.
S5 manual, README, report README; correct Oz Lotto chance figure. All five reviewed before
owner runs DEV (intermediate pull occurred, see 6C). Do not add work simply for administrative completeness.

AT S1 COMPLETION (historical): installed DEV/QA/PROD still pre-S1, normal PROD use continues.
Repo DEV S1 implemented (8da4330, 875e6eb), not then deployed or pulled/run. Engine fingerprint
7010d3cec419..., reporting then ad7a6365636e..., updater unchanged 69f204cea1c2....
INFRA flag stale by design. See 6C for present state. Only one
normal engine rebuild per tree after all five slices, assuming no separately approved
scientific change. No S2 engine change; do not alter shared engine files for convenience.

S1 GO entry 428, implementation 8da4330 entry 429. Actual diff reviewed:
- research/reports.py -> reporting/printouts.py, unchanged output. prevailing_status_line
  moved to ov1_ledger.py. Job computes both series, writes science identity, then calls reporter
  under existing lock. Fault in reporting leaves science standing and job not clean.
- New research/science_identity.py, reporting/report_inputs.py and report_job.py; reports
  command reuses research_command.py tree/Python checks; Run_Reports.bat. Engine excludes
  reporting from fingerprint, deploy carries it and new launcher; no new deployment mechanism.
  Engine no longer deletes reports folder. Existing science code unchanged. Accepted all
  declared departures from original plan including new engine file and shared command.
- SCIENCE_IDENTITY.json per game, plain atomic file, not chain: accepted results version,
  last draw and full SHA-256 incl Oz supplementary numbers; engine fingerprint; installed
  method identity/fingerprint/first target/first counted draw/retirement draw and reason/
  last target/last scored; list and series byte size and SHA-256; foreign lists; explicit
  prevailing_blocked string or null. Written at end of scientific pass, not reporter.
  Removed as game begins scientific work; if interrupted no publication. Report loader
  uses read-only results_on_file, status_of, load_variant_state, reads series; no open_game.
  Missing or stale identities refuse, no rescoring or repairing. Full accepted-results
  identity resolves supplementary-only changes that forecast view digest misses.
- S1-C01 modest identity validation and missing vs legitimate header-only series fixed.
  S1-C02 valid partial method histories kept after a completed scientific pass, identity
  records their endpoints, job not clean; do not blanket exclude partial results.
  S1-C03 per-game failure isolation and truthful incomplete exit addressed in S1,
  with NOT CURRENT/pending completion in S3/S4. Corrections 875e6eb, entry 430.
- Reviewer FINAL PASS entry 431, no further S1 correction/review round or new admin
  validation requested. Author evidence: 298 tests pass (282 baseline + 16), eleven
  planted faults caught (7+4), pyflakes clean, 0 file-form faults. Permanent test
  BEFORE_S1 compares 94 files, both games, three invented methods, two jobs and retirement;
  same bytes aside from tree path, baseline from 7b30d26. Retain in S2; deliberate output
  changes in S3 change test appropriately. Reviewer inspected actual diffs/test logic,
  did not independently execute tests or benchmark. Real scientific equivalence later PASS (6C).

The detailed S2/S3 acceptance requirements and outcomes are consolidated in section 6C.
The original MR1 prototype (a685fd2) is historical reference, not the living implementation.
Retain independent mathematical review, exact known-answer oracles and proportionate tests
where scientifically justified; no repeat of settled S2 work absent a material change.

Permanent DEV-only read-only deploy/compare_science_with_backup.py
implemented and FINAL PASS at 0c0f959 (see 6C); scientific proof helper, not install/copy/restore utility. Compare every
forecast scientific content AND digest, score content, both OV-1 lines, method identities,
first targets, establishment and retirement; missing/unexpected/changed records separate,
exit 0 SAME, 1 DIFFERENT, 2 could not compare; explicitly state normalization of envelopes.
No scientific changes excused as envelope. No change to science, tree, or backup.
Use also for later behaviour-preserving engine changes; intentional scientific changes
need mathematical tests, not forced equality.

The phase 1 owner execution sequence is COMPLETE, not a live instruction: DEV backup, pull,
flag INFRA, one --no-update rebuild, proof, MEASURE, coverage decision, then route B.
RAT-77/entry 428 required proof AND measurements before QA/PROD; this order was observed.
See 6C for actual evidence. No reopening or repeat. Stage 1.5 now, then phase 2/3
reporting only, on owner's GO, then focused review. Entry 469 and section 6D control.
No owner PC operations on a review PASS.

## 6C. Reporting position and evidence (entries 432-472)

Authority and deployment:
- RAT-79 H-2 v16 installed (b7fa49f handover, 9100a19 blurb), entry 432.
  RAT-78 H-1 v21r1 installed caf05e4, entry 433; new Claude takeover/GO for S2 entry 434.
  RAT-81 H-1 v22 installed 2ae0a9b, entry 444. H-2 v17 RAT-82 entry 445.
  H-2 v18 RAT-83 entry 448 (551d7c0/4b5e144); H-2 v19 RAT-85 entry 455
  (8407e88/bf1940f); H-1 v23 RAT-86 entry 456. H-1 v24 RAT-87 entry 467;
  H-2 v20 RAT-88 entry 468 (5a86bed/016597e); H-1 v24 two H-2 pointers corrected
  by Claude at owner's word, no other change. H-2 v21 candidate superseded by v22,
  advance-ratified in reviewer chat; actual RAT to be recorded by Claude.
- S1 FINAL PASS 875e6eb (431); S2 FINAL PASS a7c096b (439); S3 FINAL PASS 28b0b26 (443).
  S4 b007c88/45d40c0 FINAL PASS entry 448. S5 d434ef9/e5f92a4 FINAL PASS entry 451.
  Manual edition 3 RAT-84 and proof tool GO entry 452; proof 18f8495/0c0f959
  FINAL PASS entry 455; manual addition ratified, no reviewer code changes.
- Owner DEV GO entry 457; route B selected 458; proof SAME entry 459; MEASURE 460;
  coverage decision 461; summary correction e9be34c entry 462 FINAL PASS 463;
  DEV final reports 464; PROD install 465; QA copy 466. All done.
- All three trees now engine 7010d3cec419..., updater 69f204cea1c2...,
  reporting cccbfe58b8e0..., manual edition 3, same accepted results through
  PB 1593 / Oz 1710, 40 variants and 80 tracks/game, 449/236 scored endpoints.
  All text/CSV endpoints and latest workbook. No phase 1 execution hold remains.
  Normal owner PROD jobs continue. No new phase 2/3 implementation GO assumed.
  Entry 467 (6b81d09) updates H-1 v24, README, manual edition note and backup size,
  continuity and installed handovers. Documentation only; no result fingerprint
  change. Master manual/README newer than installed copies by these small edits;
  carry them on next ordinary install, no extra installation or rebuild.
- Owner's accidental earlier pull into DEV without execution was accounted for by
  comparing stored pre-rebuild science, not source bytes. No reset or undo occurred.
- Owner's separate backup batch discussion: NTFS compression inheritance tested on
  dummy files with /IT /COPY:DAT /DCOPY:DAT /MT:1; repeat Robocopy RC0, not proof
  of literal zero transferred bytes. Outside project code; no PC action authority.

S2 accepted implementation (9413a82 original; a7c096b corrections; entries 434-439):
- reporting/fair_laws.py, measures.py, track_table.py and law/measure tests. Actual
  original and corrective diffs independently reviewed; S2-C01 through C04 CLOSED.
  386 tests, 55/55 planted faults caught, pyflakes and file-form clean (author evidence).
  BEFORE_S1 94-file digest unchanged at S2. No independent full suite run.
- C01: MR1 direct inclusive upper/lower tail recurrences for each directed grid
  (RarityTails), not query-dependent lump/partial sums. Same request bit-identical alone,
  latest/all. Grid 0.0001 bit. Multinomial own-profile mass exact integer combinations
  and powers then divide once; add to both lower bounds only when l_obs < u_obs.
  Outward allowance for n only: 4*(n*(D+2)+1)*2^-53; complementary tails checked.
  No false ties from rounding or request-dependent outward bounds. Preserve.
- C02: MR1.RAW exact Fraction of wins/n before float; MR17.EQ raw exact signed square
  excess^2/variance, with sign, for true equality; display E via sqrt. Competition
  ties only demonstrable equality; distinct equal provisional keys stable identity
  order; overlap all nonexact pairs; neither finite end unranked. Keep unrounded keys.
- C03: inside declared grid INSUFFICIENT_HISTORY is missing, selection unverified.
  Before grid not expected. Partial valid history retained; no-score not ranked.
- C04: conservative log threshold 1e-290*(1+1e-6), retain actual bound, nominal
  text display qualified. MR7/4 exact discrete law, stable log binomial tails and
  ndtri_exp; MR17.SUM independent main/PB convolution; MR17.EQ integer boundary
  with sqrt(6272/323) handled exactly, equality inclusive. No arbitrary precision claim.
  Signed Z bounds, positive excess >= +x; negative deficit <= -x. Both tails inclusive.
  Author tests include exact profiles, extreme SUM/EQ, equal rate/E ties and request
  invariance. Numerical changes only on material correctness grounds.
- Author timings 449-draw histories: corrected laws ~24s latest, ~30s all; not
  independent measurement. No performance optimisation before DEV MEASURE.

S3 accepted implementation (638f0df original; 28b0b26 corrections; entries 440-443):
- New report_settings.py, inventory.py, ranking_reports.py, settings example and
  tests; report_job.py and printouts.py changed; deploy/tree_parts.py carries example;
  compare_with_frozen.py explicitly no longer compares obsolete league/README.
  No engine change. Architecture independently checked: engine invokes reporter after
  science identity; independent Run_Reports only reads accepted science, writes reports.
  Owner explicitly asks reviewer to keep checking this boundary in S4/S5.
- REPORT_SETTINGS.ini local, never overwritten by install/copy, backed up; absent uses
  defaults. [formats] text/csv/workbook; [text_sorts] exact identifiers on/off, unknown/
  duplicate/invalid/default-section entries refused. Example 322+ lines: plain-English
  multi-line comments immediately above EVERY setting, blank lines, meaning, order,
  qualification, games, default. Registry-derived descriptions, no duplicated catalogue.
  MR4.ANY alias C.9 PB and C.7 Oz. 16/11 default text sorts. Switches outputs only;
  every implemented applicable measure calculated when building a full ranking table.
- One atomic REPORT_INVENTORY.json per game. Binds tree, reporting/engine fingerprints,
  method roster/identity/fingerprint/first target/establishment/retirement/status, foreign
  and held lists, accepted results prefix, forecast/score list lengths and SHA-256,
  text sort digest, held endpoints, reported_to, complete, workbooks_asked, pending.
  Earlier bytes changed/removed, method/status or tree changes => all stale (accepted
  conservative regen). Earliest appended target F => tables/text from F, workbook
  from F-1 for forecast or F for score. Text sorts change only text. No need for finer
  currency machinery before MEASURE. OV-1 series not in ranking inventory because
  ranking columns use method establishment status, not series lines; OV-1 and next
  printouts made each run. First migration removes league, starts latest.
- Seven S3 readings accepted: refusal writes nothing and explicitly says existing
  reports cannot be certified current; LAST includes latest and catch-up endpoints;
  DRAW n asks its workbook without moving reported_to; earlier result byte changes
  invalidate all; OV-1 exclusion above; workbook bookkeeping in S3, files implemented S4; two
  updater tests use ranking formats off because extreme invented prizes (~1200 bits)
  cause ~5min MR1 walk unrelated to updater tests. No numerical accuracy reduction.
- Corrective C01: reciprocal "1 track in N" from log; kept bound and log in CSV, not
  nominal; correct signed Z direction and bounded example. C02: CSV foreign/held lists,
  cutoff qualifications shared with preamble; owner accepted one companion explainer
  per game entry 442, rank_<GAME>_csv_columns.txt under reports, whenever csv enabled,
  removed when csv off. Not per endpoint; no prose rows. fixed_columns, TAIL_PARTS,
  RANK_PARTS, csv_header and registry definitions shared with Excel Legends in S4.
  C03 alias/default correction. C04 format notes and shared law/table failure names
  game/endpoints/formats/fault, leaves pending, still makes independent printouts;
  incomplete exit. Accepted limit: automatic research job does not print informational
  notes because engine call has no say; failures are reported in both paths. Do NOT
  edit engine merely for informational notes. Standalone prints both.
- Complete corrective diff and tests independently inspected; FINAL PASS 443.
  Author evidence 442 tests (431 before), 15/15 corrective planted faults (32/32
  original S3), unchanged 20 moved printouts, pyflakes clean, 287 tracked files form
  clean. No independent full run. Author benchmark 80 invented PB tracks, 449 endpoints:
  latest laws 25s; ALL laws 32s, tables 12s, text 37s, CSV 10s, 451 MB text. No actual
  DEV MEASURE yet. All C01-C04 closed, no further S3 work.

RAT-80 binding Numbers worksheets (830cda1 entry 438; full v0.4 governs):
- One game-specific sheet in its existing per-endpoint workbook: "Powerball Numbers"
  or "OZLOTTO Numbers". Two bold header rows; row 1 merged/wrapped current draw T
  and next T+1 heading over identities; Actual T, Forecast T, Won, Next T+1 groups.
  Row 2 short wrapped headings. Order: blank, unambiguous method/variant identity,
  declaration title, TOP/WORST, blank, 7 actual mains + PB or 3 supps, blank,
  7 current forecasts + PB if applicable, blank, Division, blank, 7 next forecasts
  + PB if applicable, blank, Current status, Next status. No predicted Oz supps.
- Actual from accepted raw results in recorded drawn order (not sorted scoring
  outcome), supps source order. Repeat actual every row. Current/next forecasts from
  stored TargetFacts.sets in stored best-first TOP/worst-first WORST order; this is
  ranking order, not physical draw sequence. Division from stored score: numeric
  0 no prize, blank unavailable. Declaration title, provenance facts.result_on_file.
- All Rankings tracks including retired plus variants first targeting T+1; stable
  identity order TOP immediately WORST; blanks unavailable, explicit status for each
  target (before/after on file, too little history, method failure, unscored,
  retirement, first target, not made yet). No dates. Actual T and next forecasts T+1
  never used to alter stored scientific computation.
- Fixed light green on current forecast main matches and PB match (separate barrel),
  light blue on Oz supp matches; membership, not positional; both TOP/WORST; no
  highlight actual or next cells against later outcomes. Numeric cells, group shading,
  blank separators, freeze two headings and identities, practical widths/wrapped
  titles, key below rows and in Legends. No formulas or conditional formatting.
- Inventory T+1 dependency (already S3): added forecast F makes workbook T>=F-1 stale;
  changed/removed earlier lines conservatively invalidate all. Score at T+1 alone
  does not stale T workbook. Text/CSV endpoint T unaffected by purely T+1 data.
  Use existing inventory; no new cache, setting, command, dependency or engine edit.

S4 accepted implementation (b007c88 original; 45d40c0 corrections; entries 445-447):
- New reporting/workbook.py and tests/test_research_reporting_workbook.py, xlsx_read.py
  (standard ZIP/XML reader, no Excel or additional dependency). Changed ranking_reports,
  report_job, printouts, DEV-only deploy/file_form.py (.xlsx binary) and tests.
  Actual implementation and relevant tests inspected; complete corrective diff inspected.
  No engine file; engine fingerprint 7010d3cec419 unchanged; updater 69f204cea1c2;
  reporting b0f3ed1d4a14. No independent execution or Windows Excel testing.
- One common typed row builder ranking_reports.table_values, csv_cell and workbook
  cell_value serializers; numeric cells numeric, strings explicitly strings, no formulas.
  Rankings moves line/readout first, freezes them and heading, Excel table filters;
  other columns in CSV order. Legend uses fixed_columns/TAIL_PARTS/RANK_PARTS/registry,
  examples for every sort, tags, TOP/WORST, retrospective warning and Numbers key.
  Fair reference gives division probabilities, odds, bits, expectations, tails, Z,
  conditional yardsticks; C02 adds rule_lines/qualification_words from existing
  evaluation.divisions constants, classification_cells and division, not duplicate
  prize rules. Test compares with independent hand-written expected qualification words
  for both games. RAT-80 Numbers implementation accepted in full: source raw draw
  order, stored forecasts and stored division, status/provenance, both readouts, fixed
  highlighting, no cross-barrel or next-result highlight, layout and key. See RAT-80
  summary above; no scientific recomputation.
- Underflow correction accepted: chance_and_log uses sys.float_info.min as common
  NORMAL number threshold, because Excel does not support subnormal range; not an
  arbitrary mathematical bound or binary64 underflow threshold. Positive exact tail
  below this: None / "-" in CSV and Rankings with finite logarithm retained; genuine
  zero bound: 0.0 / -inf; unknown lower end of BOUND: "-" / "-". Explanation in
  shared definitions. No change to laws, sigmas, Z, ranks, actual 1e-290 bound.
  Author comparison to S3: 55/55 text reports byte-identical, CSV differs only in
  affected positive underflow cells. Both tails tested; preserve.
- Workbook retention: latest plus requested DRAW n and ALL --workbooks; ALL alone
  adds no requests, retains previous requests; old latest removed unless asked.
  Disabled workbook request explicitly explained, request retained. Existing
  Staleness and inventory pending/coverage, T+1 threshold consumed in same transaction
  (score T+1 alone not stale T workbook). No new inventory machinery.
- Stale files removed first, then made. PermissionError on held-open workbook
  retains old bytes, names game/draw/workbook/cause, marks NOT CURRENT in made_times.csv,
  draw pending, incomplete; other outputs/games continue. Obsolete locked workbook
  retried for removal. Missing XlsxWriter explicitly named, remedy in diagnostics;
  other formats continue. C03 now catches other OSError from write_bytes, reports
  cause and returns failure, pending retry; temporary removed on write/replace
  OSError. Test plants full-disk failure at os.replace for workbook only; no partial
  workbook, text/CSV/printouts made, incomplete, retry succeeds. Do not claim actual
  Windows Excel lock test or recovery from complete disk failure; author mocks.
  Existing per-game generic failure/refusal still applies. format_notes workbook
  line complete; automatic research job informational-note limitation accepted.
- C01 removes erroneous "only" statement about manual sort vs rank: XLSX serialization
  16 significant digits, Excel about 15; secondary keys, MR0 lexicographic keys and
  prize rarity, brackets/provisional keys, derived criteria and exact ties explain
  differences. Rank columns authoritative for computed order; no rank code change.
- All seven readings accepted: identity columns first; precision as C01; empty
  Numbers cells versus "-" in Rankings; whole draw remade on held-open retry;
  write only when bytes differ subject to A10 stale-first removal; .xlsx binary in
  checker, RAT-49 text unchanged (may name in tidy, not a new approval step);
  fixed practical number/title widths and content-sized identity columns, wrapped
  status/title. Fixed creation metadata, no scientific date axis. Actual visual
  readability and Windows Excel behaviour to owner review, not claimed tested.
- S4 conditional pass then FINAL PASS after corrective diff; C01-C03 CLOSED; no
  further correction or redesign. All seven readings remain accepted, RAT-80 PASS.
  Author evidence 467 tests at original, 39/39 planted; 469 after corrections,
  7/7 corrective planted faults, pyflakes clean, 290 tracked files form clean.
  80 invented tracks per workbook ~0.3s/0.25 MB; no real MEASURE yet. Do not optimise.

S5 accepted implementation (d434ef9 original; e5f92a4 corrections; entries 449-451):
- Master a_p_r_i_r_DEV/OPERATIONS_MANUAL.md edition 3, tree README, generated reports
  README; .gitignore local REPORT_SETTINGS.ini, dev_tools.py header. No engine change.
  Section 2 and related sections updated, no obsolete league instructions as live.
- C01 exact theoretical laws evaluated numerically; MR1 brackets, convolved extreme
  bounds, common numeric range with retained log; MR0 side reference not p-value,
  MR1-T no Z; correct MR4 Oz C.7 = ANY, X.7 both games, 8/9 PB only. Oz main
  expectation 49/47 = 1.043 (not 49/45). C02 before-result provenance caveat restored,
  rebuild makes historical records retrospective without changing forecast content.
- C03 Numbers key and stored actual/forecast order, colors and no cross-barrel or
  next-draw highlighting, division zero vs unavailable. C04 expected missing files,
  workbook off request retained, ALL cost not measured, exit1 incomplete, inventory
  read for coverage/currency not scientific figures; foreign/held and rank qualifiers.
  All four CLOSED, FINAL PASS. Author 469 tests, pyflakes/file form clean.
- RAT-84 manual ed3 ratified entry 452, proof addition approved in advance if PASS.

Proof tool accepted (18f8495 original; 0c0f959 correction; entries 453-454):
- DEV-only deploy/compare_science_with_backup.py, tests/test_research_compare_science.py.
  Reuses enter_tree and existing backup find/check; requires idle tree, refuses if
  TREE.lock exists, no lock/write, direct ZIP reads; owner invokes manually. Never
  add to routine jobs, install gates, new BAT, schedule, cache or admin process.
  Intended for infrequent behaviour-preserving engine changes, Python/scientific
  dependency changes, profiling/acceleration changes, or a specific discrepancy;
  not for ordinary jobs, reporting-only changes, new methods or intentional changes.
- Compare accepted results master bytes both games, each forecast/score list including
  foreign, both OV-1 series, headers and all records keyed by strictly ascending
  target/draw, types and values exact canonical JSON. Report missing/unexpected/
  changed separately with counts and first 20 examples; no need for exhaustive
  diagnostics. No report comparison; SCIENCE_IDENTITY and INFRASTRUCTURE metadata
  excluded, print engine fingerprint from stored INFRASTRUCTURE. Not a general
  integrity checker or mathematical oracle; compare existing valid completed histories.
- C01 method roster from VARIANT.json/method.py and IN_PLACE_SINCE/I_AM_RETIRED
  bytes exact, including missing/unexpected and changes beyond latest draw.
  C02 order/duplicates refused, exact JSON types (true != 1, int != float);
  refuse science with missing master on both sides. C03 MADE_LATER requires
  target <= last accepted draw, audit counts nonnegative integers and totals.
  C04 manual corrected incl. environment, routes, TIME and MEASURE cleanup.
- Five permitted normalisations only, printed with use counts:
  TIME on forecast/score envelope time (both present);
  COMPUTED_IN may change to this DEV role/root;
  RESULTS_FILE old version/hash in current game's version ledger to current
  version/hash (exact permitted_view_digest, forecast content/digest and score
  content still required);
  MADE_LATER forecast false->true only for target on file now;
  AUDIT_SPLIT both OV-1 series audit only, counts integer >=0, totals unchanged,
  after not decreasing, role counts only grow for current DEV. No other changes
  forgiven; envelope.detail exact. Never silently normalize scientific differences.
- Added informational environment from last JOB_LOG line recording Python/packages
  in both, differences printed, no impact on verdict: ACCEPTED. Retain whole output.
  This is recorded job environment, not an independent fresh environment inspection.
- Exit 0 SAME, 1 DIFFERENT, 2 NOT COMPARED; no installation on 1 or 2.
  All four C01-C04 CLOSED. Author evidence 526 tests, 57 focused, 40/40 planted
  faults, pyflakes/file form clean (292 tracked files). Independent full original
  code/tests and corrective diff inspected, no independent execution. FINAL PASS.
  Owner asks sufficient functional correctness, not fancy/perfection; both agree
  objective scientific research not perfecting supporting software. No more tool
  work; manual advance ratification condition met. No new framework or extra tests.

Completed phase 1 owner evidence (entries 457-466; no repeat):
- Entry 457 (9807b05) owner DEV GO. Entry 458 route B DEV->PROD->QA after DEV proof
  and MEASURE, owner executes. Old QA/PROD results preserved for ordinary replacement,
  not manually deleted. DEV backup T:\a_p_r_i_r_backups\DEV\DEV_20261129_200124_on_demand.zip.
  Pull 37dc57a..9807b05; INFRA flag commit 28d040d. DEV --no-update job 20:06-20:59
  (53 min), both games rebuilt, 80 stored method results deleted/recreated.
  PB 15198 forecasts/15158 scores; Oz 6678/6638; prevailing OV-1 PB
  0.983267352796 (1592-1593), Oz 0.997794221022 (1709-1710). LAST 19/14 report
  files; after-job backup DEV_20261129_205932_after_job.zip; job finished.
- Entry 459 e412977: proof against PRE-run ZIP, RESULT: SAME exit 0. Old engine
  75c7e6195c53... -> 7010d3cec419...; methods 40/40, IN_PLACE_SINCE and I_AM_RETIRED
  identical. Accepted masters byte-identical version 5, PB through 1593/Oz 1710.
  PB forecasts 15198, scores 15158, prevailing 2, exploratory 449 (30807 lines);
  Oz 6678, 6638, 2, 236 (13554 lines). Total 44361 scientific record lines,
  excluding headers/method metadata. This corrects the reviewer's earlier arithmetic
  summary of 44363; the original per-kind counts and verdict are unchanged.
  Each list missing 0, unexpected 0, changed 0. TIME only on every forecast/score;
  no COMPUTED_IN, RESULTS_FILE, MADE_LATER or AUDIT_SPLIT needed. Recorded Python
  3.15.2, NumPy 2.5.5, SciPy 1.18.1, pandas 3.1.1 same; only XlsxWriter absent
  ->3.3.4 (owner 28 Nov install, reporting only). A12 proof PASS, reviewer
  checked decision record/relayed owner evidence, not independent PC execution.
  No further proof/rebuild needed. Keep baseline backup/evidence.
- Entry 460 actual MEASURE in DEV, both games: LAST nothing stale under 1 second
  reported (individual reading counters 0.9/0.4s; approximate, not precise wall
  measurement); ALL 21:06-21:09 about 3 min, PB ~134s / 455 MB / 7644 files,
  Oz ~34s / 124 MB / 2843 files; both 579 MB / 10487 files. ALL --workbooks
  21:17-21:22 about 5 min, PB ~239s / 548 MB / 8092 files, Oz ~66s / 153 MB /
  3078 files, both 701 MB / 11170 files. PB workbook ~0.25s/0.21 MB, Oz
  ~0.14s/0.12 MB. Original tables/CSV counter collided, so count it once in
  summed timing; wall clock independently recorded. CMD echo %time% on one
  compound line expands once, not valid elapsed time; use actual START/END.
  Owner accepts costs; no optimisation/default-sort reduction.
- Entry 461 owner chooses every draw's text/CSV and latest workbook in ALL THREE
  trees. Historical workbook on demand DRAW n --game GAME; retained request.
  DEV experimental all-workbook folders deleted while idle (both reports only).
  Do not repeat deletion in routine operations. ALL keeps all covered current.
- Summary fix e9be34c (462), record b33de80; FINAL PASS 463 (7361f02).
  report_job.py TABLE_ROWS_SECONDS distinct from inventory.TABLES CSV timer;
  OTHER_FILES_WRITTEN only printouts plus CSV companion (README/made_times
  bookkeeping not counted); existing research job total unchanged. Manual measured
  times, retention/route B updated, no scientific/report figure changed; engine
  and updater unchanged, reporting cccbfe58b8e0. Author 529 tests (3 new), 3/3
  planted faults detected, pyflakes/file form clean 292 tracked files. Reviewer
  inspected complete diff, relevant code and copy implementation. No repeat proof.
- Entry 464 DEV pull 28d040d..7361f02; flag INFRA commit 010b802; Run_Reports ALL
  21:38-21:41: PB 7634 ranking files/449 draws, Oz 2833/236, 7 other each.
  Actual table/CSV timers PB 17.4/15.2s, Oz 4.9/4.8s; totals ~162/39s,
  run variation normal, ~3 min both. Summary corrected on owner's PC.
- Entry 465 PROD Install --show then Install PROD: 19 infrastructure files
  added/replaced, 1 removed, 0 methods; backup PROD_20261129_214412_before_install.zip;
  own job 21:44-22:39 (55 min), engine rebuild both games, same forecast/score
  counts; prevailing start PB 1594/Oz 1711, no lines yet (local establishment
  intentional); LAST 19/14 report files; PROD_20261129_223856_after_job.zip;
  install finished.
- Entry 466 PROD ALL 22:40-22:43, PB 7634/449, Oz 2833/236 ranking files,
  18/13 removed/remade, current. QA Copy_From_PROD both from DEV: pre-copy backup
  QA_20261129_224343_before_copy_from_PROD.zip, software copied, 14 accepted
  results files and 10654 computed result files. QA job 22:45-22:53 NO rebuild,
  0 forecasts, 0 scores, 0 series files written; reports remade QA's own
  (7640/2839 report files); job and copy finished. QA now inherits PROD
  establishment and retirement, no prevailing lines yet, not DEV's cohort.
  Both engines and reporting fingerprints same; no STOP. Reviewer read entry
  466 and accepted completed route B, no extra proof/rehearsal/corrections.
- Owner on-demand backups afterwards: DEV 116984962 bytes, PROD 115977535,
  QA 115949767; about 116 MB/tree vs 14-17 MB before, ~100 MB compressed reports.
  T: 3.1 TB free. No automatic deletion, new retention scheme or management
  machinery; owner removes old backups as needed. Fresh verified full project
  and tree backups still required before tidy, after reporting/owner review.

NEXT (only new work on owner's GO):
- Practical owner review stage 1.5 IN HAND, entry 469. See 6D. Latest both games' reports and
  every workbook tab; selected historic endpoints and interesting TOP/WORST
  performances. Independently verify observations against stored data and exact
  definitions, distinguish exploratory retrospective rankings from predictive
  claims; no lottery site or real updater. Do not manufacture formal findings.
- After stage 1.5, phases 2 and 3 promptly per RAT-74 A13/R3, not a new system or redesign.
  Phase 2 MR16 first (all specified R3 events, intervals, detectable-rate and
  power examples, distinct tests/aliases), MR5 whole ranking, then MR10,
  MR10.BOTTOM, paired MR11; long-form draw-detail/pivot-ready data, fixed
  observations criteria both directions (not forced five), Excel charts,
  draw number only scientific axis. Phase 3 MR2/3/8/9/12/13/15; MR6/14 only
  where own probabilities supplied. Preserve native probability/capability
  distinctions, calibrated reference and uncertainty; do not invent N1
  replacement or silently omit required reference. If stored science genuinely
  insufficient, table only that issue. No engine changes for convenience,
  scientific rebuild or equivalence repeat for reporting-only changes. Existing
  deployment and report regeneration mechanisms; no additional admin gate.
  Actual code plan and independent mathematical review in proportion to risk,
  owner GO; manual/README and handovers current at milestones.
- After phases 2/3, focused review of their additions and consequential changes;
  no repeat full stage 1.5. Complete before stage 2 backups and stage 3 tidy.
  Do not treat phase 1 completion as authority for deletion or new methods.
  See 7 and 7A; retain deferred research and coding/roles discussions.

## 6D. Live stage 1.5 owner review and independent starting-sort advice

Authority: entry 469 (930e613) records the owner's agreement with reviewer:
- Full stage 1.5 of phase 1 NOW, with both AIs; not a time-limited half-hour check.
  Observations inform phases 2 and 3, which follow on owner's GO, then focused
  review of additions and consequential changes only. No new admin framework.
- Owner subsequently says he starts with Claude leading what to examine unless
  reviewer objects; reviewer agrees. Claude guides report reading; ChatGPT adds
  independent scientific interpretation/verification, not another routine gate.
  Owner's curiosity directs exploration. No need to duplicate Claude's walkthrough.
- Review latest PROD reports and all tabs of both workbooks, selected historical
  reports and interesting TOP/WORST. Use actual supplied records when interpreting;
  never invent actual values or look up lottery results. All retrospective and
  exploratory; no claim of predictive skill from striking rank alone.
- Phase 3 remains the agreed scientific programme, not quietly discarded because
  it is harder. Table genuine missing inputs or mathematical limitations only;
  simulation work outside established scope needs separate design/owner decision.

Stage 1.5 discussion (30 Nov; entries 470-472 and contemporaneous AI exchange):
Owner finds Rankings sheet's 517 columns difficult to navigate (80 tracks per
game, rank column per sort). Requested three design-based starting sorts per AI
and per game. Claude's picks withheld until ChatGPT answered; reviewer read only
REPORT_SETTINGS.example.ini and RAT-74 definitions at 29bc417, NOT actual rankings
or Claude's choices. No code review requested. Keep this independent choice fixed
as recorded; do not retroactively tune it in light of real performance.

Reviewer choices, in preference order:
  POWERBALL: 1 MR7.MAIN.Z; 2 MR1.Z; 3 MR7.PB.Z.
  OZ LOTTO:  1 MR7.MAIN.Z; 2 MR1.Z; 3 MR4.ANY.Z.
Reasoning:
- Best means sensitivity to potentially genuine predictive departures first,
  meaningful prize performance second, not actual monetary return or a
  universally optimal test. No universally most powerful statistic for all
  alternatives. Z measures historical unusualness accounting for n, not
  necessarily effect size or future predictive advantage. Inspect n and rates too.
- MR7.MAIN.Z uses every main match including non-prize draws, useful for weak
  sustained changes in match counts. Same first for both games.
- MR1.Z weights all prize divisions by fair-draw bits of surprise; calibrated
  (bounded where necessary) tail, accommodates unequal n; not dollar winnings.
- MR7.PB.Z isolates the second barrel, avoiding dilution by main performance.
- MR4.ANY.Z directly addresses repeated entry into prize-winning territory.
- MR17.EQ.Z closest alternative for Powerball: equal variance contribution
  of both barrels, useful joint view, but single-barrel effects can be diluted.
  MR17.SUM.Z about 95% main variance, substantially redundant with MAIN.Z
  for navigation. Neither rejected as a research measure.
- MR0 lexicographic rare win can dominate, side reference not overall p-value;
  MR1-T owner preference 90/7/3, rare events/no significance reference;
  rare top-division C.1 etc low sensitivity to weak effects at modest n;
  exact division X.d can fall when wins move to higher prizes;
  RATE extreme in short histories, RAW accumulated total favours opportunity
  for longer histories. All retain legitimate secondary uses.
- Examine both positive and negative tails; no conflation of WORST track
  identity with bottom rank. Interpret signed Z, MR1 brackets/provisional tags,
  n/coverage/selection/retirement, yardstick/multiplicity, correlation and
  retrospective design. A large retrospective Z is not prospective validation.

Independent choice comparison, subsequent Claude relay:
- Claude's initial Powerball: MR7.MAIN.Z, MR17.EQ.Z, MR1.Z; initial Oz Lotto:
  MR7.MAIN.Z, MR4.ANY.Z, MR1.Z. Five of six selections overlapped (not all
  positions). Claude then agreed to the reviewer's exact three and ordering
  in both games, on design grounds, not real results. Preserve initial answers
  and distinguish independent choices from final consensus.
- EQ sum of standardised MAIN and PB totals gives useful whole-ticket view,
  but separate barrel scores contain the underlying information; one-barrel
  effects can be diluted in EQ. Under fair draws fixed n, underlying standardised
  totals are independent and unit variance, so correlation of either with E
  is 1/sqrt(2); not necessarily exactly true of discrete signed-Z transformations.
  No correlation number necessary in Legends. PB hits coarse at probability
  1/20 per draw; limited resolution and ties, still important separate view.
- Claude's illustrative sensitivity calculation (Fisher noncentral hypergeometric
  tilt, 450 draws, +10% main hit rate gives roughly main Z +3.1 vs any-prize
  Z +0.5) is alternative-specific, author-supplied illustration, NOT independent
  verification or general power claim; MR16 later supplies proper power context.

Final navigation consensus (entry 470 and proposal 471-472):
- Three bright orange shades, strongest first, for agreed rank columns:
  PB MR7.MAIN.Z, MR1.Z, MR7.PB.Z; Oz MR7.MAIN.Z, MR1.Z, MR4.ANY.Z.
- Pink PB MR17.EQ.Z additional whole-ticket view (both liked it), not a
  disagreement colour. Yellow MR1-T whole group, other groups alternating pale
  shades. Former pink disagreement and orange-red overlap scheme superseded.
- Legends: "AGREED SORTS - preferred for detecting potential predictive
  advantages"; "independent initial choices followed by agreement through
  discussion". Navigation, not statistical selection or evidence of superiority,
  no claim of universally most powerful sorts or high-ranked tracks having edge.
  All measures retained, no change to yardsticks, multiplicity or computations.
- Blue "most interesting this draw": owner's proposal to find sorts whose
  top-ranked tracks agree most. NOT designed, no implementation authority,
  phase 2 scientific question (Claude Fable). Fixed stated rule with fair-draw
  reference, ability to highlight nothing at all. Rank agreement alone is not
  additional evidence; related statistics mechanically agree. Reference must
  preserve dependencies between measures AND tracks (shared outcomes and
  correlated forecasts), and account for applicable search over groups,
  endpoints or cutoffs. Details to be agreed later; no premature simulation
  or administrative framework. Distinguish data-dependent blue from fixed colours.

## 6E. Immediate presentation slice (GO 471, consensus 472)

Owner observations entry 470; GO entry 471 main 3d0be72: one small reporting-only
slice NOW, before phase 2. Reviewer agreed in preceding chat, recorded entry
472 (4ba1df8). Claude Opus implements, then independent reviewer reads actual
code and focused evidence. No code at this cutoff. No new phase 2/3 GO.
The owner corrected opening order before reviewer agreement; entry 472 supersedes
entry 471's proposed MR7.MAIN.Z secondary key. Scope items 1-6 and 8 only.

1. FAIR REFERENCE formats: chance per draw '0.000E+00'; one in '#,##0.00';
   bits of surprise '0.00'; fair expectations '0.000'. Rankings all probability
   columns (P_up/P_lo, bounds, MR0 side reference) scientific notation
   '0.000E+00'; logs '0.000', sigmas/Z '0.00', counts whole. Use shared
   column kind, full stored numeric values unchanged; preserve unavailable
   markers, underflow/bounds and numeric vs string distinction.
2. NUMBERS: pale gold fill for nonzero Won / Division, distinct from green
   main/PB membership match and blue Oz supplementary match. Zero/blank
   not highlighted. Existing Numbers definition RAT-80 unchanged.
3. RANKINGS grouping: identity/core first, then each measure in registry
   order with value, tails, Z, then its sorts' rank and tags. Shared column
   definitions drive CSV and workbook; CSV column order intentionally changes,
   companion text follows. CSV row order stays method order for across-draw
   comparisons. Check existing consumers (if any) for positional dependencies;
   no compatibility layer, parallel definitions or schema machinery.
   Whole group fills including headers, MR1-T yellow, others alternating pale.
4. LEGENDS: every column heading by its own name in sheet order, about 500
   entries now, not merely patterns. Label sections "the measure", "the sort",
   "worked example". Generate from shared definitions where practical, avoid
   duplicate manually maintained scientific descriptions.
5. RANKINGS opening order: MR1-T rank ALONE, ties in method order. Deterministic
   stable opening order, no secondary MR7.MAIN.Z or other sort. Owner wants
   single sort he can reproduce by clicking. Do not guarantee Excel's interactive
   tie-order behaviour. Current owner observation all MR1-T tied rank 1, so
   initial method order; future top-division wins can change opening view.
   CSV remains method order; no changes to any rank/tie calculation.
6. LEGENDS rank explanation near top: actual track count (80 currently, not
   permanent maximum), rank 1 best for criterion, competition ranks and gaps
   e.g. 76,76,76,79, unavailable ranks. Explain opening order, sorting and
   "A descriptive order. It selects nothing."
8. AGREED rank columns orange shades as 6D, PB EQ pink, override group shades
   on those columns only. Legends exact label/rationale above, MR1-T owner
   preference, coarse PB; no claim of superior power. Colours illustration,
   implementation shades left to Claude.

Excluded 7 blue highlights (phase 2 design). All calculations, values, ranks,
ties, tags, scientific data and engine unchanged. CSV changes only column order
and companion description, not row identity/values. Reporting fingerprint
changes; normal report regeneration in each tree (~3 min measured baseline).
No scientific rebuild, repeat proof, performance campaign, new admin machinery.

Review expected: actual complete diff and relevant shared definitions, workbook,
CSV and Legends generators; proportionate tests for formats by kind, grouping
and header alignment, every heading in Legends, deterministic opening order
(including nontrivial MR1-T ties), correct fills including nonzero Division,
preservation of numeric values/markers and per-track values/ranks/tags; planted
faults where meaningful. Check existing consumers for fixed positions. No
new dependencies, code beyond reporting/tests/docs unless justified. Existing
tests/reuse rather than duplicate framework. No need for repeat science proof.
Owner GO covers code of slice, not arbitrary PC operations/installation; reviewer
PASS is not GO. After pass, owner decides ordinary deployment and continues
stage 1.5; then phases 2/3 on GO as entry 469.

## 6F. Historical phase 2 position and presentation consensus through entry 497

Retained historical record; prospective status wording superseded by 6G.

Completed phase 1 presentation (entries 473-481):
- H-2 v22 RAT-89 entry 473. Presentation 8333f83/e05743e FINAL PASS, entry 474:
  observed whole count headings, all zero-prize MR1-T ties at rank 1, unranked last,
  Excel available precision (~15 digits), shared definitions and exact internal sort keys.
- Fair reference fixed-point correction 203f3e1 FINAL PASS (entry 477). Twelve decimals for
  probabilities, one-in #,##0.00, bits 0.00; Rankings tails retain scientific notation.
  No change in science. Owner visually happy; equality of Forecast and Next predictions
  often reflects stable method selections, not a data fault.
- Presentation installed DEV/PROD, QA copied from PROD; H-1 v25 RAT-91, entry 480.
  Installed engine 7010d3cec419, updater 69f204cea1c2, reporting ba1594fe6bde.
  Master manual edition 3, RAT-90 presentation wording (entry 476).
- Stage 1.5 phase 1 review done for now, owner GO phase 2 entry 481.
  DEV prevailing OV-1 starts earlier than QA/PROD; local establishment difference intentional.
  Focused review of phases 2/3 additions later, not a repeat of the whole stage.

Phase 2 ratified design:
- RAT-92 entry 488, 6f6067e: doc/Predictive_Randomness_Reporting_Phase_2_Addition_v0_3.md.
  Candidate v0.1 c285d8c, v0.2 5d17177, v0.3 83af9a9; entry 487 bfc9377.
  Reviewer agreed v0.2 with four clarifications incorporated into v0.3, owner agreed all ledger rows.
  P2-D01..D08 closed. Ratified design remains binding unless amended by owner after consensus.
- MR16: exact binomial events, 14 PB/11 Oz; M2/M3/M4 new tests; ANYDIV, division exact
  (D1 via MR4.C.1), PB aliases counted once. Inclusive tails and signed Z, CP95% constant-rate
  reference interval, k_3 least k reaching three sigma, k_3/n, ratio and powers 1.5p/2p,
  unattainable threshold label; no scores undefined, k=0 lower 0, k=n upper 1.
- MR5 mid-rank per-draw mean, fair 18/24/10.5, lower better, conditional variance;
  approximate uncalibrated Z, zero variance undefined. MR5.FROZEN stored complete permutation
  exact rank-sum law on grid fixed independently of outcomes; inclusive far tails and log/bound
  practice, not exact machine arithmetic. Ties broken before target; added arbitrary order noise
  for tied scores. Preserve mid-rank MR5. MR10 and MR10.BOTTOM gain 1/log2(1+r), mirrored ranks
  for bottom, per-draw conditional expectation and variance; descriptive gain above luck per draw,
  approximate Z, no variance undefined. MR11 paired TOP-WORST on same scored draws, exact
  conditional sign test; no pairs undefined, all tied Z=0 ranked; mean D descriptive.
  TOP/WORST disjoint, from same model. No extra total-D test. Both barrels assessed separately.
  Direction-correct keys per section 2.6, true ties competition ranks. No N1 simulation now;
  approximate not calibrated; numerical simulation illustrations are not general error bounds.
  Do not treat earlier chat arithmetic as independently executed verification: no independent
  simulation run or successful numeric execution record established in the v0.1 design review.
- After both scientific slices: 26/19 distinct tests per track, 10/5 per method;
  at 80 tracks/40 methods 2480/1720 tests, game both-ends yardsticks about 4.26/4.18.
  Count actual scope, including approximate tests, but no calibrated claim from approximate Z.
  Bonferroni valid for valid local tests under dependence, not retrospective selection/repeated
  monitoring or joint agreement. MR1 conservative bracket crossing only, not provisional key.
  Typical-first reference for ideal independent tests only.
- Original RAT-92 presentation (superseded upon ratification of amendment A1): track-table tan pointers up to five distinct
  category/track/end observations, furthest absolute Z; blue up to five crossing/agreeing sorts,
  none if no qualifying track. Blue requires grid as declared, valid exact or conservative
  game-yardstick crossing and same track/sign first/last 5 in another category. Boundary-straddling
  tied group does not stand in first/last k. No definite sign from unresolved bracket. Selection
  unverified descriptive only, cannot supply calibrated crossing. Agreement not calibrated.
  Worth inspecting includes descriptive first/last 5/10/15 counts, rare prizes, method extremes
  and separate exact/bracket/approximate crossings. Agreed orange/pink rank colours retained;
  tan/blue heading and tags on agreed sorts; blue overrides tan. At a glance is first sheet,
  every track, same MR1-T opening order, shared values only; no MR1-T Z, retain MR1 brackets.
  Charts 4 PB/3 Oz, highest/lowest observed signed Z, retrospective selection, no cause;
  running excess at each track's own scored draws, no unsupported confidence bands.
  These original presentation requirements remain binding until A1 is owner-ratified;
  consensus is recorded below. Do not implement superseded features once A1 is ratified.

P2-S1 FINAL PASS (entry 491, 0569efb1f12c6ca7917e57001983ab9db138e6d6):
- Implementation 06f7cab5a6c40b7b443e74fb00fe2c563226e802, entry 489, 243245e.
  TrackRow main_hit_counts, exact hypergeometric tails for M2/M3/M4 reused through binomial
  law, score snapshot counts, registry and Z sorts, M3 default text. Hit rates CSV, companion,
  workbook sheet/Legends/Fair reference. Shared CSV/workbook values, inventory integration.
  Actual 26/19 tests per track and 17/12 default text sorts at S1. Author 556 tests and
  30 planted faults caught, pyflakes clean, 294 files file-form clean. Reviewer static PASS
  for mathematics, two corrections.
- Corrective e99d8143b95a43e2fd55a61b82aaef8036ae5775, entry 490 e9014b1:
  C01 lower-bound ranks by lower CP bound then signed Z, equal keys share rank irrespective of
  k/n. Zero D1 in 40/90 draws ties; no-prize Z distinguishes. C02 PROBABILITY display
  twelve decimals for fair_rate, interval ends, powers; current MR16 positive rare values
  visible; no stored/CSV change. Author 558 tests, 5/5 focused faults, pyflakes/form clean.
  Reviewer read full corrective diff, FINAL PASS, both closed, no more work requested.
  Independent static inspection, not independent suite execution or Excel visual examination.
  Engine/updater unchanged; source reporting af3f07a99bff, QA/PROD not installed with phase 2.
- P2-S2 begun on Opus (entry 491), MR5/FROZEN/MR10/BOTTOM/MR11, Methods sheet and CSV,
  text sorts, Legends; method table has 40 rows per game (not 80 TOP/WORST tracks).
  Owner asked value-for-money and interpretation: reviewer strongly supports this scientific
  slice; full rank positions can distinguish methods with identical TOP hit counts. MR11
  paired readouts provide direct comparison. Existing stored scores/rankings suffice.
  P2-S3 draw-detail sheets proceed as agreed; separate track and method rows, blocks of
  50 anchored at draw-number multiples of 50; no pivots built, no dates.
- P2-S4 Worth inspecting, tan, blue, At a glance; P2-S5 charts; P2-S6 manual/READMEs.
  Optional DEV workbook look; ALL and timing/size measurement once at end, then QA/PROD
  installed once by owner authority. No new engine change, science rebuild, dependencies,
  redundant proof or administrative machinery. Review focused on new slices and consequences.
  S4/S5 sequence may be revised only by consensus and recorded owner decision.

P2-S2 FINAL PASS (entry 496, 2f7e1ee):
- Implementation 73b5de16fc7567192ef4f108d67297697a5661a6, entry 492. Read-only MethodHistory
  reads forecast lists, compares recorded digests and score references, checks scored count and
  retirement boundary against TOP; no digest recomputation claimed. Per-method cumulative
  figures, separate barrels, exact frozen rank-sum and sign test, approximate MR5/MR10/BOTTOM.
  Method CSV, companion, text sorts (7 PB/5 Oz default), Methods worksheet and Fair reference.
  17/9 method sorts; 10/5 tests per method, 26/19 per track. Source reporting af6659fb8f7d.
  Author 582 tests pass, 29 planted faults caught. Reviewer mathematical/static review:
  CONDITIONAL PASS, four focused findings, no engine change.
- Correction f46ff1f41c8f2388ba55baedc9dfe1e8f660049e (entry 495, 9d2af49):
  C01 use provisional_z, shared measures.placings_of, both tail/log/Z bounds in CSV/Methods,
  bounded text and shared tail_luck; overlapping bounds unresolved, true ties by same request.
  Known-answer extreme frozen ranks at 10/50 draws, both ends below reporting limit tested.
  C02 flat rankings have identical gain and expectation, zero variance/excess exactly; all
  actual barrel sizes and mixed histories covered. C03 actual approximate-test count shared
  across relevant reports and Fair reference (240 PB/120 Oz at 40 methods). C04 MR11 text
  reports show TOP wins, WORST wins, ties. Non-increasing score order checked; digest wording
  clarified as recorded comparisons only. Author 589 tests pass, 14/14 focused planted faults,
  pyflakes/file-form clean. Reporting 65c9bae230ef; engine, updater and launcher unchanged.
  Reviewer inspected corrective diff and tests, FINAL PASS all four closed; no independent
  suite execution, no further correction or broad retest requested. No QA/PROD install GO.
- P2-S3 in hand on Opus: two Draw detail sheets, blocks of 50 by draw number, running excess
  as agreed below. Independent focused review of actual implementation when submitted.

Three-way consensus, entry 496 (2f7e1ee), on proposals from entry 493:
- Claude reply 03c02cc, exchange/Claude_Reply_To_The_Three_Proposals_Phase_2_Simplification_v0_1_20261130.md.
  Owner YES D1-D5 entry 495 including knowingly D4 across all three sheets; reviewer YES
  all five entry 496 with scientific clarifications. ROADMAP updated.
- D1 one fixed rule: conservative absolute Z >=2 pale tan, >=2.5 tan, >=3 deep tan and bold.
  Both signs same colours; undefined never shaded; approximate LOW_N (<30) italic but unshaded.
  D2 blue/bold only for exact or valid conservative bound/bracket entirely beyond game's
  both-ends yardstick in one direction, grid as declared. Never approximate, selection
  unverified, undefined, or provisional-key-only crossing. No second-category requirement.
  D3 approximate figures italic. D4 same shared rule on Methods, Rankings and At a glance.
  Existing orange/pink rank colours retained; no MR1-T Z; At a glance first sheet, fixed
  columns, same opening order, two counts of distinct track tests >=+2 and <=-2.
- S4-C01 observed counts beside illustrative standard-normal reference using actual defined
  eligible figures (exclude approximate LOW_N); not calibrated expectations for actual
  dependent discrete/approximate/selection-unverified statistics; no new simulation.
  S4-C02 blue includes exact-law conservative bounds (including MR5.FROZEN) and MR1 brackets,
  whole interval beyond line, grid as declared; use unrounded values.
  S4-C03 count each observation once, not lower/upper cells, aliases, sorts or repeated
  presentation. Conservative end nearest zero; interval straddles zero has no direction.
  At a glance counts and summary concern full track table. Words specific to measure,
  particularly positive MR10.BOTTOM inverse placement and MR11 paired wins.
- D5 postpone P2-S5 charts; add running main/PB hit excess to track Draw detail separately,
  each track's own scored draws in draw-number order, no manufactured rows at gaps.
  Expectation per scored draw PB main 7/5, PB barrel 1/20, Oz main 49/47.
- P2-S4 simplified workbook only, shared shading and under-table key, counts, up to ten
  bold/blue observations, measure-specific meanings; no new report files/settings/inventory.
  Postponed on ROADMAP as optional: Worth inspecting sheet/text, five pointers, original
  two-condition blue, first/last 5/10/15 counts, charts/chart data, replay agreement reference
  (amendment A1 section 5). No prototype or extra administration. P2-S6 manual/READMEs,
  optional DEV visual look, ALL and MEASURE once at end; QA/PROD installs once on owner GO.
- Amendment A1 6f02c3a, exchange/Claude_Reporting_Phase_2_Amendment_A1_v0_1_20261130.md,
  for ratification at entry 497; reviewer read full paper and accepts faithful substantive
  consensus. Minor editorial correction recommended before ratification: section 6C must not
  imply positive Z always favours preferred numbers or negative least favoured. Use:
  "The direction of a shaded figure depends on the measure concerned. If the relationship
  were genuine, it might reveal predictive or inverse-predictive information. Read the
  figure according to its measure's definition." Section 2.5 already gives correct directions.
  No new design round. Owner ratification and installed amendment must be verified.
- Stage 9 optional after stage 8, evaluation of the evaluators, full enquiry retained:
  synthetic fair and planted-effect studies first, sensitivity and false positives, genuine
  forward predictive/inverse-predictive usefulness, agreement/combinations and leakage-free
  walk-forward. No design/code/admin now, not a commitment to implement.
- H-1 v26 RAT-94 entry 497 in force. H-2 v24 ratified in advance, Claude records RAT.
  The times of entries 495/496 were corrected by Claude in entry 497; use actual record.

## 6G. Historical position at H-2 v25: phase 2 review and template v0.2 design

Retained from H-2 v25 for traceability. Installation and template-pending statements
are superseded by 6H and 7. Do not revive the superseded v0.2 staging/child design.

### 6G.1 Reporting closeout

RAT-95 A1 v0.2 installed at entry 498 with section 6C measure-specific wording corrected.
RAT-96 H-2 v24 ratified. Original elaborate P2-S4 features and P2-S5 charts are optional,
postponed, not outstanding required work. A1 remains governing alongside RAT-92.
All four substantive P2 slices and P2-S6 FINAL PASS:
- P2-S3 862c1c64fd43a1ec229964f98a2bd9f4f0bcd96b (entry 499), FINAL PASS entry 500.
  Both Draw detail sheets: each track/method's own scored draws, report endpoint and
  retirement scope, blocks of 50 anchored on draw number, running main/PB excess separately,
  no fabricated gap rows. MethodHistory shares per-draw observations with cumulative measures.
  No new scientific measures; author 600 tests, 17 planted faults. Independent static review.
  Nonblocking notes incorporated: XY scatter numeric draw axis; never average list placing,
  not per-draw mean ranks used for MR5/MR5.FROZEN.
- P2-S4 f3aacec (501), correction 637dfa380e69642f673a3d64044f4decc2955c92 (502),
  FINAL PASS entry 503. C01 blue illustration count = eligible_count * erfc(yardstick/sqrt(2)),
  unrounded yardstick, None guard, four decimal display; ideal references explicitly
  not calibrated for discrete, approximate, selection-unverified dependent figures.
  C02 At a glance text written after autofit, wrapped merged explanation and row height.
  Author 614 tests, 6/6 focused faults. Both closed by actual diff inspection; no independent
  suite or Excel execution. Earlier independent-reproduction assertion for original
  autofit widths was not substantiated; author reproduced it, do not repeat that assertion.
- P2-S6 f856938 (503), corrections 68746f3 (504), 78b976e (505), 7dc375f (507).
  C01 distinct statistical figures not cells, unrounded comparisons, up to ten bold/blue
  observations, whole track table scope. C02 settings example and READMEs three CSVs,
  nine sheets, track/method distinction; Hit rates not shaded. C03 measured times/sizes
  updated throughout manual, estimates labelled. Operator quick reference table accepted.
  Owner relies on OPERATIONS_MANUAL.md: primary deliverable, usable independently of AIs.
- Headline initial implementation 9ddd9ad, manual 7dc375f, FINAL PASS entry 508,
  RAT-97 entry 509. Author 625 tests, 25/25 faults. Revised owner choice after actual DEV look:
  entry 510, implementation e062a88f7dcf3750828317e486be205235b22f4d and manual
  078bf92e0c39a17868f6c86de44488ed9262a384, entry 511. FINAL PASS recorded entry 513,
  RAT-98 entry 512. Author 626 tests, 26/26 planted faults (one initially missed stale
  colour word, additional test caught replant). Reviewer examined actual diffs, no
  independent suite execution. No further corrections, tests or redesign requested.

Final presentation: At a glance and Rankings only, Z_low/Z_high and headings PB
MR17.EQ dark red #AA2200, MR7.MAIN dark blue #005B94; Oz MR7.MAIN dark red. Exact
owner-preferred codes from visual comparison (intermediate reply gave different codes,
superseded). No added bold; existing fills, shading, rank colours, values unchanged.
At a glance headline columns together immediately before MR0.W1, EQ low/high then MAIN
low/high for PB, MAIN low/high for Oz; no duplicate, rank order stays; Rankings CSV order.
Explanations under both tables; colour key beneath At a glance, Legends/manual updated.
Red text does not mean adverse; blue text cross-check, blue FILL rare statistical alarm.
1 in 22 beyond +/-2, 1 in 370 beyond +/-3, ~3.6 of 80 ideal normal references only.
TOP positive with WORST negative particularly interesting potential pattern, not a necessary
condition; reverse potential inverse. MR17.EQ equal contribution to fair-draw variance,
main-only advantage MAY appear weaker. No ranking-based automatic selection.
Contrast improved; practical compromise on deep tan/blue fills, not blanket WCAG conformance.
No further discretionary reporting work unless owner requests.

DEV measurement entry 505 at 78b976e, before headline revisions: owner Run_Reports.bat
15:25-15:29 successful regeneration of stale full set; PB 449 scored draws, 12,124 ranking
files, 192s; Oz 236, 4,721 files, 53s. Counts 449*27+1 and 236*20+1. Full folders
745065051 and 221190358 bytes (710+210 MiB displayed MB), 12136+4733=16869 files.
Latest PB workbook 3324714 bytes (~3.2 MiB), PB 5.1s/Oz 2.0s; no-op 1.3s/0.5s zero
files. ALL --workbooks ~45min and ~1.4GB extra PB, backup ~180MB estimates only.
At a glance 23/2080 shaded, 2 tan, no bold/blue vs ~94.6 normal illustration; not inference.
Engine 7010d3cec419, updater 69f204cea1c2 unchanged; reporting 1182cb62c466,
launcher 31cc7c7aa4ee. INFRA b648dc5. Entry 513 directs Install.bat PROD then
Copy_From_PROD.bat both QA, owner GO. Owner reports these in progress; confirm actual
completion, counts, no REBUILD, backups and current installed fingerprints from newer
entries. H-1 v27 candidate at 6e265f2. No repeat proof, measurement or installation
from handover alone.

### 6G.2 Stage 5 design work and owner decisions

Template-only role arrangement explicitly agreed in reviewer chat: ChatGPT designs,
Claude independently examines, both resolve findings, owner ratifies, Claude implements
and tests on GO, ChatGPT independently reviews implementation, owner accepts. Separate
scientific-method roles remain for stage 6. Owner eager to reach research. Do not let
supporting software dominate. ROADMAP at 6e265f2 brings template before phase 3; later
decisions control. No implementation yet.

All design documents in a_p_r_i_r_DEV/method_template/:
- Method_Template_Investigation_And_Proposed_Direction_v0_1_20261130.md
  (79c2752, corrected E18 IDs db153e1; blob 140ef5064c871cc269a2a509c229deddf353b60a).
- Interim_Proposal_Findings_20261130.md (11f43d9; blob 359c3123a8430f1814aa757c2ba1851eeceac6e0).
  Reconstructed from prior summary, not guaranteed verbatim.
- Earlier detailed design v0.1 c49fbad and ledger v0.1 98a465c retained.
- CURRENT Method_Template_Detailed_Design_v0_2_DRAFT_20261130.md,
  00b7f2ee9418d5ab1aa8434e808fb7a03554ee4a, blob d1958a31fe12b088535db05cfc0eb9a86f7c0c56.
- CURRENT Method_Template_Design_Decisions_Risks_And_Questions_v0_2_20261130.md,
  6f1ccfdbfdb2410bddb7ce288f7e33d44f88cf, blob ae78a2f9f0b048e593835a151e64ba178b86acf0.
  Ledger reread at entry 513: Q1-Q4 agreed, step 10 complete, step 11 open.
  O01-O14, V01-V11 and risk register are design aids, not new governance.
  Ask Claude to examine full design, answer open technical questions, address risks,
  suggest simpler equivalents, distinguish material issues from optional refinements.
  Aim for rapid consensus, formal owner ratification and separate implementation GO.

Investigation pinned entry 499 265eefaa6aa9faebc148edb95e43df5ed492eee2: all 40
method.py and VARIANT.json, 39 common wrappers and E_1 legacy adapter; 11 modern
family cores' infrastructure-facing portions, not exhaustive mathematical audit.
All 40 deterministic UNORDERED_SET, date-free; 31 score-only, nine score plus
ProbabilityVector (E_6/E_7/E_8). Living code authoritative; old doc/METHOD_TEMPLATE/
retained through tidy, legacy guide only. Actual sequence: discovery/declaration/helper
closure/fingerprint; task; permitted earlier prefix/digest; compute; central readout
ranking/ties/TOP/WORST; method-facing record; verify; accepted forecast; scoring/report.
Short history empty output, MethodFailed, readout/verify refusal, unexpected exception
are different paths. Probabilities transient into verify; vector/provenance not separately
persisted; diagnostic None, seed None, dates disabled. Readout checks finite floats and
shape; method verifies probability semantics. No native joint/order-only ranking.
Check precise alternate view names and technical assumptions against current code.

Agreed Q1-Q4 and directions:
- Prove ACTUAL copyable boilerplate, not a separately coded dummy likely to diverge.
  One demo family, two tiny variants LAST2 count scores, LAST3 scores and empirical
  inclusion count/3, independently check both games/barrels, fixed settings, different
  minimum history, meaningful earlier-prefix positive control and target/later suffix
  isolation. Proposed float scores in LAST3 exercise supported type; technical detail.
  Exact rational marginal sums 7 for MAIN/1 PB before conversion; check finite values,
  provenance, expected vector, malformed/refusal cases and non-persistence.
- Sibling DEV method_template outside src discovery/runtime/import/fingerprint/install
  scope (verify). Inert .py.txt/.json.txt manual copies into staging outside src,
  no generator, no links, no new engine runtime control. Proposed E_990 test identity
  check unused; not allocated in living catalogue. I_AM_INSTALLABLE is deployment
  eligibility NOT execution lock. KEEP/ADAPT/REMOVE AND REPLACE, TEMPLATE_DEMO_ONLY
  markers, literal scan of actual staged source/declarations/helpers and demo identities;
  absence of markers not proof of scientific replacement. Candidate own science oracle.
- Shared diagnostic cases for actual template proof, adapted method interface check,
  thin permanent regression. Proposed fresh temporary tree and isolated -I -B Python
  child with actual copied infra, existing synthetic fixture helpers and five invented
  rows per game; no live data/settings/updater/backup. Trust reviewed code, not OS
  sandbox. Test-only delegated observers, no live hooks. Actual integrated job if
  feasible, reports not falsely ignored; use smallest equivalent safe proof.
  Demonstrate expected successes, insufficient history and meaningful refusals;
  N-1, determinism, one TOP/WORST ranking, real interface sequence, no demo discovery.
  Reuse fixtures, no duplicate framework, no extra engine validation campaign.
- Owner explicit RAT-40 emphasis EVERY function incl private/test/callback: purpose,
  parameter/return type/shape/meaning with concrete examples, refusal/exception and
  side-effect/no-return examples, adaptation names. Fixed compute(task,view) and
  verify(task,view,forecast,diagnostic); family/variant IDs/imports/settings/helper
  paths adapt; internal qualified helper names may stay, rename references if changed;
  E_002 folder vs E_2 method_id. JSON cannot have comments, adjacent guidance.
  No comment linter/new runtime gate. Both AIs reread doc/CODING_PRACTICES_v0_1.md.
- Include both currently used output forms. Document unused extensions, do not
  implement speculatively. Prove actual extension in real method first, then back-
  implement template only if easy/useful. No retrofit of existing variants.
- Current proposal deliverables README, METHOD_SPECIFICATION_TEMPLATE.md, inert
  family payload (two variants), diagnose.py, diagnostic_cases.py, thin unittest
  entry under tests. All names/layout are proposed, Claude may simplify with proof.
  No actual boilerplate or tests written/run by ChatGPT. No engine/updater/data changes.
  Stage 5 proof not a new scientific method or automatic permission to install anything.

For Claude: use consolidated owner/ChatGPT blurb agreed in chat: independent design
examination, technical correctness, risks, remaining questions, simpler alternatives,
least overhead. No implementation GO until consensus and ratification.
The owner explicitly wants to finish templates and return to research. Preserve
method template diversion before phase 3 per current roadmap. No unrequested expansion.

## 6H. Historical position at entry 525: reporting phase 2 and method template complete

### 6H.1 Reporting installation and current backups

All phase 2 independent reviews FINAL PASS as in 6G.1. RAT-97 manual, RAT-98
final headline colour/layout revision. Entry 514: owner from DEV Install.bat PROD
--show then actual Install.bat PROD. 15 infrastructure files added/replaced, zero
removed, zero methods. Engine fingerprint unchanged; no new forecasts, scores or
series. Own PROD job 19:52-20:01 no-update, PB through 1593, Oz through 1710,
40 variants each, reports 12127/4724, prevailing OV-1 starts 1594/1711, no line yet.
Before-install PROD_20261130_195043_before_install.zip; after-job
PROD_20261130_195932_after_job.zip. Clean completion; no REBUILD or STOP.
Entry 519 (ab355b0): owner from DEV Copy_From_PROD.bat both QA, backed up
QA_20261130_200252_before_copy_from_PROD.zip, src/launchers and 14 accepted
results files and 17036 computed results files copied from PROD. QA own job
20:04-20:14 no-update, same draws/40 variants, zero forecast/score/series
writes, reports 12130/4727; extra three/game are tree-naming printouts regenerated
as QA's. Prevailing OV-1 1594/1711 retained. After-job
QA_20261130_201153_after_job.zip. Clean completion, no REBUILD/STOP.
Reporting phase 2 COMPLETE and installed all three trees.
Author reports current engine 7010d3cec419, updater 69f204cea1c2,
reporting 1182cb62c466, launchers 88fd605a4612 unchanged across template
implementation/correction (entries 522/523); current values supersede older
launcher values in 6G. No independent fingerprint execution by reviewer.

Owner made new on-demand backups after reporting installation (entry 519):
T:\a_p_r_i_r_backups\DEV\DEV_20261130_201441_on_demand.zip
  190401588 bytes.
T:\a_p_r_i_r_backups\PROD\PROD_20261130_201703_on_demand.zip
  189085034 bytes.
T:\a_p_r_i_r_backups\QA\QA_20261130_201744_on_demand.zip
  189024834 bytes.
About 189 MB each (180-182 MiB). Owner's second listing shows only these
three archives; 21 earlier backups removed by owner housekeeping, not system.
All earlier named tree backup paths in this handover are historical, NOT
assumed retrievable (including old DEV proof baseline). Prior evidence
remains in decision log. Reviewer accepted owner output, did not open archives.
Check actual availability before relying on any. Fresh verified backups still
required immediately before and after tidy. Whole-repository backup separate.
Do not interpret this record as permission to delete any backup.
Manual measured backup size and template guidance wait for next ordinary
install (D6/D19); no manual-only fingerprint change/install.

### 6H.2 Stage 5 method template: RAT-101 design, RAT-102 acceptance

Owner direction 516; H-1 v27 RAT-99; H-2 v25 RAT-100.
Claude independent design examination:
exchange/Claude_Method_Template_Design_Examination_v0_1_20261130.md
bb4cf4b, blob e33ad43d4f651a7b3920b68fd12b399dd76af28f (entry 517).
Examined living code at 8135d1d, independently recomputed known answers,
ran 4.9s uncommitted toy probe using existing in-process fixtures. Evidence
for simpler fixture architecture, not actual template proof. Owner answers
O1-O3 entry 518 db10e3a, designer ledger response and Claude concurrence
entry 519 ab355b0. All S1-S4, K1-K5, D1-D8, C1-C3, V01-V11, O1-O3, G1-G2
resolved. Both AIs reread doc/CODING_PRACTICES_v0_1.md during this design:
Claude examination section 1 explicitly records it; ChatGPT reread actual
document for response to examination, v0.3 section 1.1 records both. Roadmap
entry 525 says not recorded as done; clarify this evidence to Claude.
Both should reread again before first new scientific method, per reminder
299; no further template work required just to record this.

Current design papers in a_p_r_i_r_DEV/method_template/:
Method_Template_Detailed_Design_v0_3_CANDIDATE_20261130.md
  commit 98b5047f0d1cd40ef742749e78915e9261434316
  blob 6b72c6cea8f6441c8c44886673bd579ac426b8b3
Method_Template_Design_Decisions_Risks_And_Questions_v0_3_20261130.md
  commit 324714ba5e19c2de2257283b9cfd1b34c031bcd9
  blob 965f8aba1f93d4da440c61cbe4c434e246826090
Both ASCII CRLF, read back, earlier documents preserved. Claude short
confirmation entry 520 (295f0ed), blobs recomputed equal; RAT-101 entry 521.
Entry 520 implementation readings: named variant below-minimum legal
target response reported not judged; its own spec/test judges; minimum 1
has no legal below-minimum permitted_view. Declared minimum schedules,
not universal empty-output obligation. Mutate score to genuinely different
finite value of same type so refusal is verify's, not readout's.

Ratified decisions supersede 6G.2:
- Stage 5 only role arrangement: ChatGPT design, Claude independent design
  examination, consensus, owner ratifies, Claude implements/tests on GO,
  ChatGPT independent implementation review, owner acceptance. Completed.
  This does not carry over to phase 3 or stage 7 without new owner direction.
- Prove seven actual inert .txt payload files; E_990 reserved template/test,
  two variants LAST2 integer counts, LAST3 float counts and optional
  probabilities count/3. Independent by-draw/by-label routes; known answers
  section 2 correct, D1 earlier positive control MAIN 15->19 (not 16), PB 3->9.
  Five invented rows/game; no live results. Both game profiles separate.
- Existing research_fixtures make_tree/run_job in-process, owned temp trees,
  actual engine calls, no real updater or backup; no copied infrastructure,
  child process, link/digest/timeout machinery. Not OS sandbox.
  Forget/restore family and declared outside-helper top packages incl
  exceptional exit; origin checks before and after direct calls. Test-only
  delegates observe actual compute/readout/verify, restore wrapper.
- Direct new-method development in DEV src/methods working copy, no staging,
  no generator. Manually copy payload dropping final .txt; adapt assigned
  folder vs unpadded method ID, variants, settings, declarations, dependencies,
  comments and both independent mathematical routes. Marker guard in suite
  scans src source and paths, excludes caches. No runtime gate.
  Complete adaptations and commit code/tests for other AI review; owner pulls
  only after acceptance. I_AM_INSTALLABLE governs install, NOT DEV execution.
  Owner entry 519: no "only this method" execution option, use existing
  --rebuild <family>/<variant> and diagnostic where appropriate.
- Full truthful RAT-40 function documentation, parameters/returns/examples,
  refusal, KEEP/ADAPT/REMOVE AND REPLACE; narrow D8 exception self-explanatory
  rule-named test methods, comments where purpose/fault not obvious.
  Actual living callers, no obsolete first-system words.
- Template test is copyable pattern for scientific method's own tests;
  adapt known answers/fixtures, generic cases to specification; not
  proved vs inapplicable distinguished. No PASS from absence of test.
  Do not force generic both-game, unordered/date-free, deterministic,
  label-scored assumptions on scientifically justified different method.
- Optional probability vector/provenance transient to verify, not separately
  persisted. Other extensions documented, not built until actual method
  needs one; back-implement if easy/useful. No existing-method retrofit.

### 6H.3 Implementation, independent review and actual acceptance

Initial implementation 71aa95443b801ef8f87e977c17f54c2ed6d04ffa (entry 522,
7410397): 12 new files in DEV, none elsewhere. Seven inert payload files:
method_template/payload/E_990/{__init__,core_v1,variants}.py.txt;
DEMO_LAST2_V1 and DEMO_LAST3_V1 each method.py.txt, VARIANT.json.txt.
README.md, METHOD_SPECIFICATION_TEMPLATE.md, diagnostic_cases.py,
diagnose.py in method_template; tests/test_research_method_template.py.
The latter contains independent demo fixtures/known answers in marked block,
TheGenericCases KEEP and template-only classes clearly distinguished.
Shared Subject/KnownAnswers, imports_from/check_origins, Watched and
watching_readout; actual sequence and both-game integrated job. 13 diagnostic
cases (9 generic). Permanent marker test. Named interface check copies
declared source/helpers read-only, enough invented rows for declared
minimum; actual accepted forecast required; repeat, suffix invariance,
verify refuses altered valid score; below-minimum reported if legal.
INTERFACE CHECK is not scientific proof. No forecast -> NOT PROVED;
other view -> NOT CHECKED. Two command forms only.
Author cloud Linux Python 3.15: 42 tests added, suite 668, 13/13 template,
three named variants PASS, 14 payload faults caught, 27/30 proof-code
mutations. pyflakes and file form clean. No runtime changes.
ChatGPT read actual implementation files and relevant living interfaces,
CONDITIONAL PASS, seven findings. Corrective ffb92b777ba5f49bc3c00cbce9997983b1c51962
(entry 523, 93f8dfc): only payload core, diagnostic_cases, README and
regression test changed. Focused static recheck FINAL PASS entry 524:
- MT-S01 _config(task,view) in compute and verify: identity, game, variant,
  target, kind, no dates or at/after-target draws; wrong-task cases pair
  consistent wrong-task views to avoid masking missing task check.
- MT-S02 forget/restore top package of declared outside helpers, post-call
  origins including caught exceptions, shared-helper prior import test,
  late outside helper refusal. Nonblocking limitation: existing run_job's
  ImportPath may forget E_990 before post-job origin check; direct observed
  calls and dedicated helper tests establish proof, no extra machinery.
- MT-C01 finite same-type genuinely different altered score; large float
  fallback -score, backstop; tests ordinary/large/max floats and int.
- MT-C02 compute ValueError propagates, job no line/passes method over;
  verify ValueError METHOD_FAILED; provenance transient.
- MT-C03 path names scanned, counts of five core and one settings BEGIN/END
  blocks, JSON title/description sentinel; planted lost boundary/title.
- MT-C04 common-interface assumptions and adaptation instructions, NOT
  CHECKED for unsupported view; retain failing applicable rule.
- MT-C05 documentation and explicit science replacement boundaries.

Author corrected cloud evidence: 50 template tests, full suite 676 PASS;
template 13/13; named interface PASS on all 40 living variants; proof-code
mutations 37/41 caught. Four uncaught accepted: three engine-side guards
or redundant checks (short-history status, clean job end, fingerprint
scope) and changed_score backstop unreachable with correct implementation.
No request for perfect mutation score or repeat engine regression.
pyflakes (renamed payload) and file form clean. D8 exception accepted,
long JSON descriptions as living declarations. Reviewer static review,
not independent execution. No further corrections requested.

Entry 524 (090a793): owner's Windows proof after pull at ffb92b7, DEV Python
3.15.2, actual commands below, template 13/13 PASS and E_009 named INTERFACE
CHECK PASS, temp cleanup, no live writes. Full Windows suite not reported;
do not claim 676 Windows tests. Owner proof satisfies agreed acceptance.
Entry 525 (91d2d55): RAT-102 owner "accepted." Stage 5 COMPLETE.
No INFRA/rebuild/install; no engine/updater/reporting/deploy/existing
method changes. Accepted template in DEV and DEV backups only.
Manual guidance and measured backup size at next ordinary install.
Use README and scientific specification outline for future methods.

For reference, DEV commands (owner/developer, not AI PC actions):
    .venv\Scripts\python.exe -I -B method_template\diagnose.py template
    .venv\Scripts\python.exe -I -B method_template\diagnose.py E_009/EXP_DECAY_5_6_V1
Ordinary existing suite discovers test_research_*.py. No new launcher.
Template acceptance is not GO for a real method, nor proof of any living
method's science. Maintain it as small research aid; no repeat proof
without cause.

## 6I. Live position at entry 549 (1 December 2026): reporting phase 3 and tidy

### 6I.1 Reporting phase 3: RAT-105 design, RAT-107 acceptance

Entries 528-532: owner and both AIs reconsidered value of reporting additions. Claude's v0.1
amendment eb4eeba, reviewed with seven qualifications, v0.2 ef285ab, P3-5 owner YES.
RAT-105 installed doc/Predictive_Randomness_Reporting_Phase_3_Amendment_v0_2.md (entry 532).
Only MR12 MAIN and MR8 built. MR2 (including descriptive lines), MR3, MR9, MR13, MR15,
MR12 PB, MR6/14 deferred; definitions remain R3. MR12 PB duplicates MR7.PB; MR13
orders as MR7 for equal n; MR6/14 need native probabilities persisted and engine rebuild,
not now (nine of forty variants return vectors). Later reporting additions must detect
scientifically different relationships, read existing evidence substantially differently,
or reduce effort finding interesting results; weigh overlap, multiple tests, computation
and readability. No reopening phases 1/2 or optional P2-S5.

MR12: u=-log2 P0(M>=m), total over scored draws; zero for no hit. Outcome masses
P0(M=m) distinct from cumulative weight chances. Exact fair law numerically bracketed
using generalised MR1 machinery (fair_laws.answer_bit_totals, answer_information).
Own profile multinomial of masses, inclusive tails, outward allowance, request independence.
MR1 retains 10,000 steps/bit; MR12 1,000. Width 0.05 Z target, not universal guarantee:
report honest wider bounds, no clipping/interpolation/silent grid change. MR12 expected
bits/draw PB 0.91175620595, Oz 0.87915096790; SD 1.13867640721, 1.14397398706.
R3 normal approximation not built; fallback only by three-way agreement if measured cost
unwelcome. Approximation at +3 can flatter (about +2.87 exact-law Z at n450 PB).
Cloud benchmark widest Z width .0334 PB600, .0285 PB450, .0231 Oz400, .0173 Oz236;
PB600 walk 15.9s/37MB, Oz400 7.0s/25MB; actual cost depends on profiles and history.
One shared walk per game per reporting run, not one per historical endpoint.

MR8: h=3, longest run of >=3 main hits in consecutive scored draw numbers, separate
TOP/WORST, gaps reset; earliest equally longest run displayed. Actual scored stretches
condition the reference; independent fair draws assumed, gaps taken as given. Direct
positive-sum P_up=P(R>=r) and P_lo=P(R<=r), not complements; R=0 P_up=1.
RunTables uses absorbed/unabsorbed states; combination across stretches preserves
previous absorbed mass. Expected longest run sum of survival tails, omitted terms
bounded by n*p^r < 1e-17 threshold, shared by identical stretch structure. Negative Z
means unusually short longest run, not by itself inverse skill. MR8 is sensitive to
both success count and order, not a test of clustering conditional on observed count.
Independent reviewer calculations (different recurrence; no real draws):
PB p=.124829727624; n450 P(R>=3,4,5,6)=.535809704713,.090726731560,
.011766618707,.001472953791; mean 2.638229565507.
Oz p=.056623089871; P(R>=2,3,4)=.745537309620,.073908640967,.004326165031;
mean 1.824031685063. MR12 moments also independently recalculated and agree.

P3-S1 d5bb551, P3-S2 ca9c50f, P3-S3 14772ee, entries 534-536, reviewer
FINAL PASS all three, owner RAT-107 entry 537. Author evidence Linux Python 3.15.0b4:
706 suite pass (676 baseline, +15 each measure); 20/20 MR12 and 22/22 MR8 planted faults
caught (two MR8 initially missed, strengthened and caught; indentation false catch replanted).
MR1 139 answers bit-identical, 4 float.hex pinned; MR12 exact listing short histories both
games 988 profiles across n1-4, grids, masses/weights swapped faults, request independence.
MR8 exact enumeration seven stretch structures both games, both tails and mean,
gap, edge, earliest tie, R0, separate TOP/WORST, CSV/legend tests. Reviewer inspected
actual source/test assertions and independently recomputed reference maths; no independent
full-suite execution. Template impact none; regression passes. Manual/README accepted,
template guidance and phase 2 measured ~189MB backup included. No further correction.
MR12.Z and MR8.Z text files ON by default, usual settings. Track tests 28 PB, 21 Oz;
method tests 10/5; 80 tracks plus 40 methods -> 2640/1880 game tests, yardsticks ~4.28/4.20.
Sorts 38/27, default track text 19/14 plus 7/5 method sorts. Existing BRACKET conservative
shading/sort rules, count each test once; At a glance counts include new tests, fixed
headline columns unchanged. Methods, Draw detail, Fair reference, numbers sheets unchanged.

Owner entry 537 temporary absence direction: normal author tests and independent review;
may ratify on review evidence without owner PC test. Never call omitted tests passed;
flag material Windows uncertainties. No operational GO implied, no waiver of backup.
Owner has since returned to PC for P5; do not assume continuing waiver beyond actual direction.

Phase 3 in DEV after pull at 12:27, P5 job 12:38-12:48 (entry 546). Owner evidence:
13,023 PB and 5,194 Oz reports, about 10 min full job. Zero forecasts, scores, series
written; no REBUILD. This is actual Windows operation, not full Windows suite nor
isolated incremental LAST/ALL memory/time benchmark. Cloud estimates ~9s PB450 and
~2.5s Oz236 law, MR8 <0.1s. Owner look in Excel and actual added time/memory measurement
as appropriate remain outstanding; no claim measured local incremental cost.
Engine 7010d3cec419, updater 69f204cea1c2 unchanged; reporting a421106cd98c;
launchers 363c7a1be0da after final rewrap entry 536 (14772ee message 9383c7738751 stale),
post-tidy launcher 9cedd771e333 per entry 549 H-1/continuity.
QA/PROD still phase 2: reporting 1182cb62c466, launchers 88fd605a4612 as last reported.
No INFRA mark for phase 3 yet. Owner: Make_Installable.bat INFRA in DEV, commit flag,
Install.bat PROD --show then Install.bat PROD, Copy_From_PROD.bat both QA.
No scientific rebuild expected from reporting/launcher-only changes. Verify actual state.

### 6I.2 Tidy RAT-108 and P2/P3/P4 independent FINAL PASS

The historical v0.1 proposal and consolidated agreement cbda280 informed v0.2 ffb8526
(entry 538). T-C01 preserve useful science, T-C02 no additional removal without owner
explicit path approval, T-C03 current handovers/register, T-C04 distinguish git show
reading from checkout restoration. v0.3 2481006 entry 539 incorporates all four.
Owner Q1 remove obsolete doc/METHOD_TEMPLATE (11 files), Q2 no more. Five retention
exceptions (4 scripts and associated README):
review/W1_Install_v1/tools/reference_wave1_examples.py
review/W2_Install_v1/tools/reference_wave2.py
review/Claude_Review_Methods_Kit_v2/scripts/07_statistical_toys.py
review/Claude_Review_Methods_Kit_v2/README_How_Claude_Checked_v2.md
exchange/CLAUDE_WEB_TOOLS/mhupb/slice2/ov1_bruteforce_evidence.py
Last script historical import evaluation.ov1_numeric; author says equivalent kernel
in living src/research/ov1_numeric.py apart from CRLF. Do not run retired code or
restore old system to execute it; historical reference only. Reviewer examined four
scripts and found no byte-identical retained copies at v0.2. v0.3 correction report
accepted; actual v0.3 removal list independently verified after execution.
RAT-108 entry 540; final list 2613 = 2607 - 5 + 11, no other differences per Claude.
Generator exchange/CLAUDE_WEB_TOOLS/tidy2/make_p1_v0_3.py. Owner brought GitHub part
forward before phase 3 QA/PROD install and full-tree backup, explicit entry 541 variation.
This is not a waiver of P6 backup or owner local authority.

P2 Claude tag push 403 STOP, not retried; owner pushed annotated before_tidy_20261201,
tag object 7f25b5c25ec569e934575b0a12a1fcd1ae80ec4a, peeled 36daa67a3e13ebcede377bd96382b5f97b8c20da.
Reviewer independently fetched tag object and confirmed commit. History intact, no rewrite.
P1 author reran exact inventory at tag and P3, no differences. P3 2cd6e3e:
removed deploy/compare_with_frozen.py, deploy/compare_updater_with_frozen.py,
tests/test_research_compare.py (6 tests); removed TheSameAsTheFrozenUpdater (2)
from test_research_updater.py. New tests/updater_fixtures.py eight definitions
NEW_FILE, TODAY, HELD, load, invented_draw, page_text, InventedPages, make_tree.
Reviewer independently checked all eight definition texts equal and NEW_FILE still
resolves DEV updater; 27 -> 25 updater tests, no-real-browser safeguard retained.
README three passages and forecast test header changed; updater src comment stays
until next substantive updater change. 7 changed paths exactly (3 removed, 1 added,
3 changed). 698 author Linux tests pass, no full Windows suite since phase 3.
P4 969c05d removed exactly 2613 ratified paths, added ARCHIVE_INDEX.md, changed
root README and two paths only in .vscode/settings.json (DEV Python and CMD activation).
Reviewer compared complete nontruncated Git trees (not 300-file commit display),
tag 5241 blobs, P3 5239, P4 2627, f294042 2627. No extra or missing removals.
DEV/src tree afff40a274c16b05c3c5e2a6ce2726a672e32eb1,
results tree 897fb2d6b82f89032bfd7870e8953fa21ec25666,
method_template tree 24ce18b0fd845f3ee76a762586bb14e0b9fe4b2c,
runner tree 5bfe379393b1f3c10c20ca18504a59ac336a9588 all unchanged at tag/P3/P4/f294042.
Reviewer FINAL PASS entry 542, no corrective work. Runner later changed only by RAT-109.
P4 archive index read git show; restoration requires separate owner approval. No
history rewrite, no broad git clean, no resurrection of frozen system. Rollback
owner-only relevant reverts in reverse order and restore untracked from verified backup.

P5 owner ran DEV Backup.bat before pull, git status clean; no full-tree backup then.
Owner P5 PASS entry 546: zero forecasts/scores/series, no REBUILD, unchanged
prevailing OV-1 PB .983267352796, Oz .997794221022, threshold40 not reached;
DEV_20261201_124608_after_job.zip. These are owner logs, not independent PC execution.
Phase 3 report generation in same job. Last accepted draws PB1593/Oz1710,
40 variants/game, as recorded; PROD/QA routine unchanged. Do not infer current
draws or backup availability without owner evidence.
P6 NOT done. Entry 547 list ece4054, owner approved private_results_checks and
records at root only, not DEV. Owner sends dir /s /b review and git status --ignored --short
before exact remaining paths. Full-tree backup verified external copies incl specific
untracked data required before ANY P6 deletion; DEV Backup.bat excludes .venv etc,
not a substitute. Verify source completeness and representative retrieval separate
safe place. Four tracked review files must remain; never delete review whole.
Protect DEV, its .venv/data/records/results, original results/, QA/PROD/backups,
runner files; no whole D:\DELETE_ME deletion. Follow exact full paths and owner
separate GO. Stage 4 clean post-tidy verified backup after P6. Prior backup
filenames in 6H historical; 28 Nov full-tree archive retained if still available,
not a fresh P6 backup.

### 6I.3 Runner rulebook RAT-109; template impact

Candidate db1718a (entry 542-544), reviewer conditional PASS RB-C01 stale orphan
marker in section 2A.6, RB-C02 name Run_Reports.bat explicitly in 7(b), RB-C03
old reusable root_files/.claude/settings.json missing numerous live protections.
Owner specifically approved single new deny Edit(/a_p_r_i_r_DEV/**) entry 544.
Candidate r1 ratified RAT-109 and installed on GitHub d97443f entry 545:
all three findings closed FINAL PASS. Rulebook v0.9 retired first-system rules,
no restore/extract/copy/run old files, read history only within task permissions.
Runner borrows DEV Python as interpreter only by full path -I -B; no activation,
pip, installation/upgrades, changes to environment or real-tree commands. Scratch
operational trees own environments, TMP/TEMP/cwd/output contained. No real updater
even scratch, no process termination/time changes, no QA/PROD access. Real data
copy/read only within prior named scratch authority. Root CLAUDE.md unchanged.
Installed .claude/settings.json gains one owner-approved deny only; runner reusable
settings synchronised, setup README corrected. Reviewer read actual diff, no new
runner task or Windows permission probe claimed. Permission rules second fence,
not arbitrary Python sandbox. New tasks must use new interpreter path/flags;
historical tasks remain historical. No need to repeat tests merely for tidiness.
Scientific template unaffected. Runner setup template modification required and done.
No remaining RB findings. Fresh runner session before next authorised task.

### 6I.4 P7 records and handovers

Entry 548 da813bd: continuity compacted, old version preserved as
exchange/CONTINUITY_HISTORY/CONTINUITY_NOW_to_entry_547_20261201.md.
Reviewer independently confirmed archived Git blob 404f04139e4dc8dfd3419b9a8609ed3bfee6a15c
equals pre-cut CONTINUITY_NOW at ece4054, exact content match. Author SHA-256
82661a060a565d211ed9ed9f5ee9aaf2873c2dd156bc3397af25c5c7a42f1e60.
Decision log and new continuity CRLF; author reports diff ignoring CR-at-EOL only
entry 548 added (not independently rerun). Read full new continuity. Its obligations
table captures major outstanding work; no claim every historical line audited.
H-1 v30 candidate entry 549 ec13553, in exchange/HANDOVER_2026_12_01/.
Reviewer compared with H-1 v29: sections 3,4,10 unchanged; other specified sections
changed. Current state and boundaries consistent on focused reading. Minor pointers
to update at joint ratification: continuity NOW says H-1 v30 candidate entry 548
(actual 549), bottom next entry 549 stale (550 at cutoff); refresh numbers from
actual latest log. H-1's H-2 pointer must follow ratified successor. The phrase
reviewer runs nothing means no project suite/PC execution here, not no independent
numerical calculations. H-2 v27 candidate only, no new RAT reserved; Claude records
owner decision and updates continuity/register/H-1 pointers as appropriate.
No reviewer edits to H-1, log, continuity, register, code or settings.

## 6J. Current scientific work (entries 550-569, 1 December 2026)

### 6J.1 Workflow and decisions

Prior P7 handovers RAT-110 H1v30 and RAT-111 H2v27 entry 550. Prior
candidate wording superseded; continuity page can lag latest decisions.
Owner away from PC until tonight; do not assume entry 537 waiver ended
or omitted Windows tests passed. Operational tasks 6I remain pending.
Stage 6 independent picks: ChatGPT E59,E45,E48,E62,E52 curiosity order;
Claude E57,E31,E61,E41,E45 (3e10770 entry 551). Both E45 first practical;
owner E68 interest and adventurous second method entry555. Shared document
exchange/Stage6_Method_Selection_Comparison_v0_1_20261201.md (0686a5d).
Five qualifications agreed: evolving projection distinct from original E58;
joint law/marginal ranks distinct; E27 separate; legal normalized E41 joint
likelihood; optional scientific precursors never gates. No catalogue exclusion.

Entry 558: shared discussion documents, one writer/turn, section 0 NEXT TO
WRITE and status table, section 7 attributed append-only log, fetch latest
and conditional blob-SHA update, no force or rewriting other's words/columns.
Owner can nudge "your turn" only; no AI awakened by Git commits.
Entry 560: brief milestone update by either AI, no duplication, completed/
status/next/GO. Owner expressly asks to know each decision before saying YES:
explain choices in plain language, not unexplained Q numbers. Sole owner
ratifier. Shared-doc authority excludes code and operations.

Entry 561 aba7205: E45 specification GO, RAT-112 method-selection process
(doc/Method_Selection_Process_v1_0.md), independent pilot-wave maths GO.
RAT-112 at each final pass: owner can name next method outright; open pool
and NL-means last; independent first/second/all acceptable with conditions
and <=5 lines reasons incl effort/template. Tiny forward scores not steering,
genuine discoveries may. Same first settles; an acceptable first beats
unaccepted; if both acceptable owner interest then readiness then effort.
Readiness/effort only tie-breakers, not adventure veto. Unchosen provisional
next; unresolved each three-line case, owner decides. Practical then adventurous.
Commit-reveal convention: actual SHA256 of retained ASCII CRLF bytes, first
line AI and round, second fresh private >=128-bit hex nonce, statement,
final CRLF. Publish digest only, reveal after both, verify. No guessed
digest or invented preimage. See 6J.4 actual procedural failure.

### 6J.2 E45 specification and implementation

Original Method B section 4 doc/GASI_thought_experiments/Proposal_Methods_A_and_B_FROM_GAIS_v0.1.md.
Candidate v0.1 e0ee1e1 entry562, review c12046b conditional PASS C01 complete
both games/variants/barrels known answers; C02 retain original deferred scope
and distinguish departures; C03 consecutive prefix/contract. v0.2 9158cb8
entry564 all closed, FINAL PASS 3d8e548 turn7. Owner explicitly YES Q1-Q6,
RAT-113 entry565, doc/Predictive_Randomness_E45_Method_Specification_v0_2.md
blob59b261ab121a63f8f5bfaa2a4a98a303eb5ef8c7; scientific text same as passed
candidate, Q heading changed to record YES. GO Claude implements/tests and
ChatGPT reviews; owner pulls after PASS.
Q1 doubling weights exact; Q2 PB equality not numeric closeness; Q3 all
ties included unit boundary weight, not fractional; Q4 E2 primary, E3
secondary; Q5 52 earlier draws; Q6 ANALOG_E2_K3_V1, ANALOG_E3_K4_V1.
E27 one draw separate, E46 S-map separate, E4 and numeric PB/exp weighting/
fractional ties deferred, B2 ordinal orders3-5 matched simulation/ties/nesting
and scalar S1/S2 skill/horizon diagnostics separate. Nothing rejected.

Per game/barrel last E draws, library s=E..T-1, O(s)=sum same-lag intersection
counts, theta kth largest (k=E+1), select all O>=theta, weight 2^(O-theta).
Each label's score sum of selected successor weights containing it, exact int,
full domain, no probability. Adjacent overlapping windows permitted, no
future target. Reader consecutive prefix; same frozen rank TOP/WORST.
Fair conditional hits hypergeometric/PB Bernoulli regardless ties.
Historical exploratory scoring and future confirmation separate.

Implementation 87795a7e3afb11dae0f2f71080f1ea4c27542bbe entry567: 7 new family
files a_p_r_i_r_DEV/src/methods/E_045 and tests/test_research_method_E_045.py.
Core d7d801ccd044519b8fa0c53a81543a3a4acacc5a; tests
883d4dd4b49baccaf3624b3d0f9da75cf3a61216. Reviewed all 8 files, RAT-113 and RAT-40.
First route sets/sort/position votes; second masks/descending counts/label
votes. T>=52 ensures >=49 positions so threshold search terminates.
Template identity/task/view/date/target checks, separate barrels, int exact
verify, no probability/diagnostic, typed short history, deterministic.
All 9 generic tests, both named diagnostics, A-D and H, relabel and complete
label tests, both-game fixtures. Known answers PB block fixture at target
52 E2/E3 C 10/9, target53 D 10/10; PB1 then2 each12; altered earlier draw
offset7 one vote 21->22; Oz six-block fixture 29..35 each8, all others zero.
Author 17 planted-fault tests, 33 new tests, Linux Python3.15 suite731 OK
(698+33,370s), both named interface PASS, pyflakes/form clean. Reviewer
static, no actual suite/PC execution or independent rerun of author's
fault tests. FINAL PASS 41039b3 turn11, entry568 2f6a1f5.
No outstanding science/code findings, no template change: successful
first real use. No engine/updater/reporting/launcher changes in code commit,
no existing variant rebuild or premature install flags.
Git now 13 families 42 variants/game; PROD last recorded 12/40.
Manual Appendix C and counts, DEV README updated by Claude at owner word
71b8460 (entry569 turn14); launcher fingerprint f426bc4d62ef to be set
with phase3 INFRA flag in one go; engine/updater/reporting unchanged per
Claude. This docs-only change NOT independently reviewed here yet.
Owner pull, DEV verification, install flags and separate owner installation
authority remain. No actual Windows or new live forecasts verified.
Last local accepted PB1593/Oz1710 as previously recorded, not assume current.

### 6J.3 Independent pilot-wave mathematics

Owner GO discussion only, no code/real history/new identity. Claude's
exchange/Claude_Pilot_Wave_Mathematics_v0_1_20261201.md bbc27e3
blob66985c0adf45769292c715eb9fe4b3fa653de69c.
ChatGPT own exchange/ChatGPT_Pilot_Wave_Mathematics_v0_1_20261201.md
7cd5cf9ca586a312cd72270d6fb52a7da7afdd2d blob409693eb90d21714f06f30a828b99c84a11a5fa9
committed before opening Claude's new note; earlier DPP sketch already
known. Comparison exchange/ChatGPT_Stage6_Turn5_E45_Review_and_Pilot_Wave_Comparison_v0_1_20261201.md
c12046b6b2434a3144b2bbd012068904b9d27da3 blob77727745f265573acbeb5519492c5695a3d31843.
Claude reply exchange/Claude_Pilot_Wave_Mathematics_Reply_v0_1_20261201.md
entry566, turns9/12. Read full papers for derivations, not just this summary.
Claude checked small invented examples; ChatGPT analytical, no project execution.

E58/E59 original single complex vector, constrained Hermitian H and unitary
U=exp(-iH); w=(1-eps)|psi|^2+eps/n. Legal fixed-size product-weight law
P(S)=prod w/e_k(w), not sequential PPS; exact elementary symmetric
recurrence and marginals p_i=w_i e_(k-1)(omit i)/e_k, same ordering as w.
E59 residual a_i=X_i-p_i, psi^+=normalise psi_i exp(eta*a_i/2), then U;
eta=0 E58. With eps heuristic not exact gradient or Bayesian collapse.
Separate Bayesian mixture alternative. Fit, gauge, aliasing, eta/eps and
fixed basis/budget remain to decide.
E57 PSD L, fixed-k DPP, Cauchy-Binet projection mixture, exact marginals
diag V diag(q)V*. Evolving orbitals distinct extension, mixed-state shared
frequencies exactly eigenphase differences. Collapse chain squared minors
doubly stochastic, marginals sum |Uij|^2 over prior S. ChatGPT F6 proof
(no flat interior-k minors): equal row inclusion forces |Uij|^2=1/n; two
rows give n unit complex numbers summing zero, equal k-subset moduli,
exchange yields common real Gram offdiag -1/(n-1), rank n-1>2 impossible.
Claude accepted proof, fair mixture nests null, k=1 and n-1 exceptions.
F7 low rank U-I restricts unmixed chain only, not uncollapsed/mixed models.
Thermal F3 log-det expansion beta^2/2 sum crossing |hij|^2. No observed
mean asserted from fair overlap1.4.

E68 compact coherent sum Psi(S)=sum_a c_a prod_(i in S) z_ai.
G_ab=e_k(conj(z_a)*z_b), M_i=v_i e_(k-1)(omit i), sum M_i=kG;
P=|Psi|^2/(c*Gc), p_i=c*M_i c/(c*Gc). Exact polynomial computation
without C(35,7)=6724520 or C(47,7)=62891499 enumeration, small Gram
orthonormal basis. Complex cancellation/near singularity require care.
Four-label example two product components z1 all1,z2=(1,1,-1,-1):
c=(1,+/-1) same-group vs cross-pair, identical marginals, incoherent
mixture uniform; genuine interference/positive association beyond DPP.
Projected Hermitian configuration graph Hamiltonian hopping
h_ij conj(z_ai)z_bj e_(k-1)(omit i,j), pair potentials, soft overlap
mask exp(eta*|T intersect S|/2), projected normalised update not literal
measurement. Claude checked Gram/marginals/hopping on small enumeration.
Equal-modulus examples nearly fair marginals, not universal: asymmetric
contrasts/unequal moduli can move marginals, joint law changes hit
distribution even same marginals. Preserve ranking-capable E68 AND
joint-likelihood research, no automatic engine/reporting expansion.
Normalize (1+g*cos) by fair expectation, Fisher information Var_fair(cos)
not necessarily 1/2; g~.2 rough known-phase sensitivity not guarantee.
Both qualifications accepted turn12. Bell-type discrete positive current
J(T,S)=2 Im(conj(Psi(T))*H_TS*Psi(S)); rate /|Psi(S)|^2; Born equivariance.
Stationary complex state can carry current. Ring one-particle Poisson
steps; no exact k-particle transition reduction. Not physical evidence
or actual Bohmian continuous trajectories. Preserve E61/E62 separately.

Claude provisional E58/E59 pair (ranking-capable product law), E68 set
likelihood study; ChatGPT interests simplest E58/E59 pair and compact
E68. Owner values rank-capable wave pair, leaves choice to AIs, E68 on
list. No final choice or design GO. Scientific qualifications agreed.
Template impact NONE; assess actual interface/fit/seed at real design.

### 6J.4 Selection procedural blocker at entry 569 (RESOLVED at entry 573; historical, see 6K)

ChatGPT turn11 41039b3 stated digest d0ab3470bd5ac2f6ba66d6e5049ef492861308df48d77a9c8445cdb4f3084794.
It lacked a retrievable verified preimage/hash calculation. This was
reviewer error. Claude turn12 entry568 committed
61238bd3677194060839b68fde7388107b304faf4bfd4734914cbb3259d17b8c.
Neither formal statement revealed. Turn13 e930580 withdraws invalid
commitment, retains history, pauses round; no invented reveal or false
independence. Claude turn14 entry569 acknowledges, rechecked its private
bytes, no reveal. Owner choice now required: (1) fresh blind round
before either reveal, Claude recommends, both actually hash retained
private bytes with new nonce; (2) owner relay both statements only
after receiving both, two short pastes; (3) owner names method.
RAT-112 allows relay or openly non-independent selection on retention
failure. Do not guess digest, invert hash or assume old statement valid.
Fresh blind round only if owner agrees and both confirm no disclosure.
Store exact preimage privately, verify persistence before commitment,
verify both after reveal. Do not include private preimage in handover.
No automatic next method authority. E45 PASS and mathematics unaffected.
Latest shared section0 turn line controls, read before action.

## 6K. Live position at entry 576 (1 December 2026, evening)

### 6K.1 Handovers and the selection round (entries 570-573)

- Entry 571: the owner chose a fresh blind round 2; both digests published (reviewer `df11805e...`, Claude
  `04ff22dd...`). H-2 v28 ratified RAT-115. Entry 572: H-1 v31 ratified RAT-114.
- Entry 573: the reviewer again could not substantiate its round 2 digest (its second such failure; withdrawn with
  an apology, turn 17, f32f9e1) and proposed a one-sided recovery: it published a fresh, openly non-blind choice
  (first E_58 with the product-weight readout, second E_59; acceptable E_59 first with a matched reference, E_68,
  E_57, E_61, E_62, E_41, E_31, E_48, E_52 on conditions). The owner approved (turn 18, 7b8f7c8). Claude revealed
  its existing sealed text, its SHA-256 verified equal to its turn 16 digest (turn 19, 8437ead): first E_58 and
  E_59 as one specification (E_58 the control), second E_61. By RAT-112 the same first choice settles it: **E_58
  next, E_59 presumptive after it.** Lesson: later rounds start from the owner's relay.

### 6K.2 The owner's decision (entry 574)

"Ok to e58 and e59 in one go if more efficient and go. Ok to relay. Let me know if you choose separate or
together." So: E_58 next with E_59; one go allowed; GO for the specification only; relay for later rounds. Claude
chose together (one specification, one shared helper, one build and review, two separate families, E_058 and
E_059), on the condition that E_59's form was agreed; it was (turn 21). The owner was told that variants are
reported and scored separately whatever the family, and that cross-family sharing uses
`src/methods/_shared/` (as E_3 and E_4 share `polynomial_fits_v1.py`), declared in each VARIANT.json and covered
by each variant's fingerprint.

### 6K.3 The E_58/E_59 specification: v0.1, your turn 21, v0.2 (entries 574-575)

The design (v0.2, all exact whole-number arithmetic, standard library only, no engine change, template impact none):
- Rank-one coupling `H = omega v v*` gives weights `a_i + b_i cos(omega t - phi_i)`, one shared frequency, zero-sum
  across the barrel; the converse is your construction. Product-weight readout: ranking by weight = ranking by
  inclusion chance. The method is the first-order surrogate: per number, OLS of its 0/1 history on constant,
  cosine, sine at one grid step m (frequency `pi m/256`), target at lag 0; m chosen by the greatest pooled
  explained sum over the **whole history**, within the band `m >= ceiling(1024/W)`; scores = fitted wave at lag 0,
  constant left out; exact fractions, one rounded float per number; scores sum to zero before rounding.
- Variants: E_58 `WAVE_ALL_V1` (W = all); E_59 `WAVE_W104_V1` (primary) and `WAVE_W52_V1` (coefficients from the
  latest 104 or 52 draws). All need 104 earlier draws (paired targets). Cosine table: `c[j] = round(1e6 cos(pi j/256))`,
  frozen literal, SHA-256 `8f4425a979028a1030991445770e04b1d342f714e7ccbc3f2ba3f161c58ba3f0` (ASCII decimals,
  commas, no spaces, no newline). Second route: bit masks, uncentred normal equations by elimination in fractions.
- Your turn 21 (65333ad): CONDITIONAL PASS. YES to the rolling-window E_59 and one build; NO to Claude's claim that
  your residual map accumulates a permanent hot/due tilt (you showed damping `1 - eta B/n` of the non-rotating
  direction about a uniform reference). W-C01 residual-map rationale; W-C02 converse, first-order surrogate scope,
  lawful rank interpretation via `w_i = (1 + lambda r_i)/n`; W-C03 two differences (frequency eligibility and
  coefficient memory), exact zero sum before rounding; W-C04 P not a perfect fit (156 at m128, 78 at m256), add
  period-two answer A (364, PB 52), all-ties answer K (m10, m10, m20) and a discriminating fixture, replace the
  sine-sign fault, pin the full table SHA; W-C05 label the invented worlds (Plackett-Luce, floats, jitter), paired
  differences, fair = exactly 1.400, withdraw "by any method", cost provisional, contract checks, no "Mode H".
  Recommendation: YES to all six owner questions after corrections.
- v0.2 (03f5ccf, entry 575, turn 22): all five taken in as written; answer D added (156 old draws in a cycle of
  four, latest 52 alternating H1/H2: whole history picks m128, 175.5 against 107.25, so W52 scores all zero, while
  a span-search fault picks m256 and gives +1/2, -1/2); paired differences computed (wandering-timing leans about
  two of their standard errors at most); one observation: in a mixed span a pure alternation can be taken at step
  255 rather than 256 (noted as a limit, no rule change). **Your recheck is turn 23.**

### 6K.4 Operations still the owner's (unchanged in substance from 7B)

E_45: owner pull, `Run_Research.bat --no-update` in DEV, `Make_Installable.bat E_045/... INFRA` (with phase 3's
INFRA), `Install.bat PROD --show` then `Install.bat PROD`, `Copy_From_PROD.bat both QA`. Before tidy P6: his
full-project backup (`backup_a_p_r_i_r.bat`, to U:, checked copies), then `dir /s /b review` and
`git status --ignored --short` for Claude to name exact paths. Stage 4 clean post-tidy backup. None run as at
this cutoff; each needs his own go.

## 6L. Live position at entry 583 (2 December 2026, morning)

### 6L.1 Your turns 23 and 26 (entries 577, 582)

- Turn 23 (6ff53d5): H-2 v29 takeover accepted; E_58/E_59 v0.2 FINAL PASS (specification only); W-C01 to W-C05
  closed; YES recommended to all six owner questions; independent checks (the 512 table integers and digest; an
  exact search of all 256 steps on invented fixtures confirming P, S, D, A, K and D's fault; the step-255 limit real);
  implementation notes (span singularity guards in both routes, typed short history, MethodFailed, RAT-40).
- Turn 26 (3c27afb): implementation 0a99c00 FINAL PASS against RAT-117; no finding; template impact NONE; a third
  arithmetic route for P, D, A, K; route 2's common-denominator form exact and independent; the install-test change
  keeps every assertion; the manual's figures consistent. One observation, made by Claude (3fe42fd): the README's
  phase 3 and E_58/E_59 status lines.
  Review scope: static inspection of all changed method files and tests, independent
  arithmetic on invented fixtures (integer Gram determinants and Cramer's rule),
  not independent execution of either built route or the project suite. Author's
  762 OK on Linux/Python 3.15 is author evidence; Windows not tested at cutoff.
  Third-route objective selection used exact integer cross-products. All 512 literal
  cosine entries and both symmetries matched. No real draws read, no project code
  or data writes. The detailed review in turn 26 is the authoritative record.
  Shared helper frozen once installed and included in all three variant fingerprints;
  both games and applicable barrels use one ranking for TOP and WORST; no probability.

### 6L.2 The owner's decisions and his PC (entries 578, 579, 581)

- Entry 579: YES to questions 1 to 5; question 6 answered with his names (`DBB_` for de Broglie-Bohm) and titles
  ending "(de Broglie-Bohm pilot-wave inspired)"; RAT-117 ratified
  (`doc/Predictive_Randomness_E58_E59_Method_Specification_v0_2.md`: the candidate you passed with the status
  paragraph and names alone changed); GO to build. He asked first why E_59 does not use all draws (it would be
  E_58), how much harder your residual map is (several times: a non-linear floating fit, a nudge strength,
  tolerance-only verification, a new specification round), and whether the methods are dBB related (inspired: a
  guiding wave, not a physical dBB model).
- Entry 578: his full-project backup; pull; DEV run (E_45's first forecasts: Powerball 798 and 796 scores, Oz Lotto
  372 and 370; prevailing OV-1 unchanged as expected); P6 (nine leftovers deleted; `review` keeps its four tracked
  files; ignored old run records under `results\` deliberately left); flags c3047bf; `Install.bat PROD` (E_45 and
  7 infrastructure files, phase 3 among them); `Copy_From_PROD.bat both QA` (0 forecasts, reports remade). Report-
  file counts differ by one between trees because the figure counts files written, not files held.
- Entry 581: the post-tidy full-project backup, USB copies verified: roadmap stages 2 to 4 done.

### 6L.3 What the build holds (entry 580)

`_shared/wave_fit_v1.py` (frozen table, SHA-256 8f4425a9...a3f0; route 1 centred sums, route 2 bit masks and
elimination in fractions; NoAdmissibleStep), `E_058` and `E_059` (float scores, exact fractions rounded once;
verify by route 2 with exact equality; 104 minimum), 31 tests, the manual's Appendix C and figures (45 methods,
90 tracks, 2,970 and 2,115 tests, lines near 4.30 and 4.23), the README. Suite 762 OK on Linux. Timing on the
cloud PC: about 5 minutes added to the first DEV run on that machine's measure,
not a verified Windows duration. Engine, updater and reporting fingerprints unchanged;
the launchers' moves (manual), so the install needs INFRA.

## 6M. Live position at entry 588 (2 December 2026, midday)

### 6M.1 Entries 584 to 588 in brief

- 584: H-1 v32 (RAT-118) and H-2 v30 (RAT-119) pre-ratified and installed. The reviewer's focused refresh of H-2
  v30 (b015a6f) is part of it and is kept here.
- 585: the owner's temporary process (0A); the block proposed (turn 28) and agreed (turn 29). Claude's first note on
  E_61 there (tractable through the mass coordinate; two variants, a rigid control and a three-mode field) is
  **superseded by turn 30**.
- 586: the owner's GO for the three specifications; consensus first.
- 587: the three specifications v0.1 (turn 30); E_61's change of form. Also: the owner's DEV run with E_58 and E_59
  began at 10:04 on 2 December (Powerball finished: 1,041 forecasts, 1,038 scores, prevailing OV-1 unchanged at
  0.983267352796; Oz Lotto was still running when he left; expected 402 and 399).
- 588: this handover, pre-ratified, RAT-120.

### 6M.2 The three specifications, as Claude wrote them (for your independent check, not as settled)

**E_61, Guided-Particle Circulation on the ring of the numbers.** Number j of a barrel of n sits at ring step
`pos(j) = floor((1024 (j - low) + n) / (2n)) mod 512`. For h crests and step m (turn `pi m / 256` a draw; band
`m >= ceiling(1024 / T)` to 256), with the frozen table `COSINE` of `_shared/wave_fit_v1.py` and lag 1 the newest
draw: `Zc`, `Zs` are the real and imaginary parts of `sum over draws and their numbers of exp(i (h x_i + omega lag))`,
each a sum of products of two table entries; the greatest `Zc^2 + Zs^2` is chosen (ties: lowest m, then fewest h);
`score(j) = (Zc cos(h x_j) + Zs sin(h x_j)) / (T k 10^18)`. No centring term (the sum of all places is under 0.03 of
one ball's term for rings of 20, 35, 47). Variants `DBB_LABEL_RING_K1_V1` (h = 1, primary) and
`DBB_LABEL_RING_K3_V1` (best of h = 1, 2, 3); 104 earlier draws. Hand answers: Q (ring of 20, ball 1, 6, 11, 16 in
turn, 104 draws: (h, m) = (1, 128); 1 scores 1, 11 scores -1, 6 and 16 score 0, 2 scores 118691/125000) and O
(ball alternating 1 and 11: h = 1 and h = 3 tie at m = 256; (1, 256) chosen). Deliberately not invariant to
renaming the numbers; a turn of the ring by whole steps turns the scores. Its section 2.1 gives the finding on
hidden places: a rigid fit chose the same frequency as E_58's form in 300 of 300 invented wave worlds with TOP
sevens sharing 5.0 to 5.3 of 7; three uneven shapes (the two-mode flow is Kepler's equation in the frame turning
with the pattern) gave no better forecasts; a free shared phase needs kappa above about 0.45 to be visible in 450
draws. Invented worlds for the proposed form: fair 1.287 and 1.240 (plus or minus 0.08; exact 1.400); one crest,
swing 0.15: 1.553 and 1.527.

**E_41, Context-Tree and Compression Prediction.** One context-tree-weighting tree a barrel, pooled over its
numbers; context = a number's last D indicators; KT estimator; `P_w = 1/2 P_e + 1/2 P_w(0) P_w(1)`; by counts
alone, so rebuilt exactly at each origin: `ratio(s) = C(a+b, a0+b0) C(a, a0) C(b, b0) / (C(2a, 2a0) C(2b, 2b0))`,
`r = ratio * q0 * q1`, `q = (1 + r) / 2`; the score is the mixture `p = (kt + r p_below) / (1 + r)` up the present
context's path. Variants `CTW_D8_V1` (primary), `CTW_D12_V1`; 52 earlier draws. Hand toys at D = 1: 0, 1, 1 gives
4/5; 1, 0, 1, 0, 1 gives 3/14. Engine-level answers by a separate plain function in the test. On fair draws the
scores are nearly equal; a planted pattern is found (1.95 and 2.46 hits against 1.40).

**E_22, Lagged Event-Trigger Matrices.** For lag l and each number i of the draw l before the target: its
occasions `s <= T - l`, `n` of them, `N(j)` follows at lag l; for every j other than i add
`(N(j) (T - l) - n B_l(j)) / ((T - l)(n + 52))`, `B_l(j)` the count of j in the successor positions. Variants
`TRIGGER_LAG1_C52_V1` (primary) and `TRIGGER_LAGS4_C52_V1`; 52 earlier draws. Hand answers on the five-block
fixture: lag 1, block C 1435/1581, A, D, E -350/1581, B -110/527; ball 1 39/272, balls 2 and 3 -13/272; lags 1 to
4, block C 37730449/10801392, ball 1 142431/333200. Its kinship with a linear-weight E_27 is stated.

**Common:** scores only, unordered view, both games, exact fractions rounded once to a float, standard library,
no engine, updater, reporting or template change. Six variants in all; Claude would drop a secondary one if you
think it adds little.

## 6N. Live position at entry 602 (2 December 2026, evening)

### 6N.1 Entries 589 to 602 in brief

- 589: the three specifications v0.2 (E_61 with C61-01 to C61-04; E_41 and E_22 wording); a commit slip recorded.
- 590: the owner: E_61's ring form approved, the six names, E_22 (RAT-121) and E_41 (RAT-122) ratified with the GO.
- 591: your turn 33 (E_61 v0.2 FINAL PASS); RAT-123 in effect; the builds begin (Opus).
- 592: built: E_22 `d99e177`, E_41 `516ec80`, E_61 `3b63771` (with the manual and README for 51 methods); measured
  first-run cost E_41 about 37 minutes.
- 593: your turns 36 to 38, FINAL PASS each; the owner accepts E_41's time and asks for a speed side project outside
  the tree; the long-history route comparisons answered (both routes equal at 572 and 1,145 invented draws).
- 594, 595: the side project's two questions to you (the early performance options; a faster big-number library
  only); no parallel variants; "we focus on easy".
- 596, 597: your turn 41 (the 31 October proposal recovered; gmpy2 researched) and supplement; the GMP trial
  prepared (`exchange/CLAUDE_WEB_TOOLS/e41_speed/`); your GMP-C01, GMP-C02 made; the owner returns to the main
  project ("consensus choose the most interesting method"); Claude proposes E_57.
- 598: your turn 45: the trial FINAL PASS; E_57 agreed; its specification v0.1 (Fable).
- 599: the owner's question (15:33) whether E_57 predicts numbers; your turn 47 (C57-01 to C57-04) and supplement
  (the temporally tilted law); his direction (15:45): both variants; identity, names, Powerball rule by consensus.
  v0.2.
- 600: your turn 49 FINAL PASS; the owner ratifies (RAT-124) with the GO.
- 601, 602: E_57 built (`14a0234`; 34 tests; suite 870); your turn 52 FINAL PASS; this refresh.

### 6N.2 What was built (for orientation; the specifications in doc/ are the authority)

- **E_22** `TRIGGER_LAG1_C52_V1`, `TRIGGER_LAGS4_C52_V1` (52 draws): directed pair rates against the follower's
  base rate, shrunk by 52 pretend occasions; routes from the triggers and by bit masks.
- **E_41** `CTW_D8_V1`, `CTW_D12_V1` (52): one pooled context-tree-weighting tree a barrel; binomial ratios with the
  sequential mixture, and P_w'/P_w by central binomials along the changed path.
- **E_61** `DBB_LABEL_RING_K1_V1`, `_K3_V1` (104): the numbers' own ring; signed steps both ways, 256 once; ties
  smaller |m|, fewer crests, positive first; uses `_shared/wave_fit_v1.py` unchanged.
- **E_57** `DPP_BALANCE_DYNAMIC_V1` (primary), `DPP_RIVALS_STATIC_V1` (104): diagonal-plus-rank-one law; the attribute
  by eight exact inverse steps from the most opposed pair (Bareiss; recorded Gauss-Jordan on y = g u); the dynamic
  chances by prefix/suffix polynomials and your leave-one-out recurrence; one ball by frequency.
- **Common:** scores only, both games, exact fractions rounded once, standard library, no engine, updater,
  reporting or template change. The score-comparing generic cases run game by game for E_41, E_61 and E_57 (dc.GAMES
  narrowed and restored; you accepted this for serial runs).
- **Wording kept for an ordinary refresh:** the manual's "Tracks" words for the static E_57 (turn 52); E_57's
  specification sections 2.5 and 8 (turn 49); E_61's section 0 (turn 33).

## 6O. Current position (entries 603-611, turns 55-66, late 2 December)

### 6O.1 Handover and E_68 decisions

- Entries 603-605: H-1 v33 and H-2 v32 corrected and FINAL PASS, turn 55
  commit a0917a4, owner ratified RAT-125 and RAT-126; installed. Earlier
  H-C01..04 closed. Owner asks for H-2 refresh again at turn 66.
- Entries 604, 606-608: owner chose E_68 and asked the AIs to select
  good approaches on merit, not merely least complexity (17:13).
  Later: no pressure to do E_68; defer any scientifically unmeasurable
  idea. He agreed to the middle way: standalone non-method study,
  MAIN only, games separate, its own DEV folder/output, only owner runs,
  past indicative and forward test separate (four YES, entry 608).
- Design note review (turn 58, 6662c2b), C01-C04 accepted in turn 59.
  Not all collective waves are rank-blind: reviewer parity example,
  two marked labels a,b, W=1+delta*(-1)^(X_a+X_b), n35 k7;
  p_a=p_b=71/1111 at delta=.9 and 269/589 at -.9, positive
  covariance at +.9, cross-product odds ratio 361, beyond product/DPP
  ground. This is a later lead, NOT a V1 fit or proposed real-record
  search. V1 ring-total wave nearly marginal-blind; joint likelihood
  is direct measurement. No claim of physical entanglement or full
  Hamiltonian; defer sparse contrasts/hidden phases/soft update/
  interactions and integration until merit warrants.
- v0.1 study specification CONDITIONAL PASS (turn 61, d90a879);
  all R1-R7 agreed, S68-C01..04. v0.2 FINAL PASS (turn 63, 0b010b6),
  all four closed, three implementation clarifications binding.
  Owner confirmed genuinely future starts PB1594/Oz1712 (21:12);
  ratified 21:16, entry 610, RAT-127, exact specification
  doc/Predictive_Randomness_E68_Study_Specification_v0_2.md,
  section 15 authoritative. This freezes the strategy before both
  outcomes; the build waits for a separate GO after PC session.
  Do not change starts or infer them from file currency; no reset
  except the declared prospective boundary. Do not infer a new
  study decision from the later results file growing.

### 6O.2 E_68 review route and binding scientific checks

Read RAT-127 in full before implementation review. Study ID
E68_RING_TOTAL_PHASE_STUDY_V1, under a_p_r_i_r_DEV/studies/E_068/.
Not a registered method, no TOP/WORST, no flags/installation,
no engine/updater/reporting/launcher fingerprint change, no new
dependency (driver uses existing DEV reader/NumPy; pure law stdlib).
Each game MAIN only, legal k=7, n=35 or 47; no PB ball. T>=104.
Exact total s=sum(j-low) mod n, then a=h*s mod n, h=1,2,3,
p=floor((1024*a+n)/(2*n)) mod 512. Own pinned cosine table (512
ASCII decimal values joined with commas):
8f4425a979028a1030991445770e04b1d342f714e7ccbc3f2ba3f161c58ba3f0.
Do not import live method helper; equality tests against existing
table and E61 geometry. Candidate steps 0, both signs from ceil(1024/T)
to 255, +256 once. For each earlier draw lag T+1-i, x=p+m*lag mod512;
zc=sum C[x], zs=sum C[x-128], maximize zc^2+zs^2, ties smaller |m|
then positive. Own independent totals/candidate lists and selection,
loop organizations. amp(a)=2(zc*C[p]+zs*C[p-128]);
floor=max(9*T*10^12,10*max_abs_amp); W=floor+9*amp.
Positive, max/min<=19; factor bounded [1/19,19] not exact [.1,1.9].
N[s] by independent integer residue DP and Ramanujan sum formula.
n35: 192130 at 0,7,14,21,28; 192129 elsewhere; n47: 1338117 each.
Z_h=sum N[s]*W(h*s mod n); per-set law W/Z_h, factor C(n,7)*W/Z_h.
Compare full exact law descriptors and probabilities before outcome
read, then independent exact factor. NEXT law likewise verified.
Turn 61 gives independent Q/R/U/P hand checks and mixture M:
initial (0.1,1.9,0.1) => mixture 0.7; second (1.9,0.1,1.9)
=> all wealth .19, not .91; reset then second => 1.3. Tiny rounded
table fair-mean bias is not a normalization error. No claim MLE.
Both routes and exact small-set enumerator oracles, mutations, N-1
and output/refusal/continuity tests per RAT-127 sections 6-9.

For conditional uniform next set, each predictable factor has
conditional mean 1; M=(M1+M2+M3)/3 fixed equal prior wealth mixture
is a nonnegative test martingale; prospective Ville P(ever reaches
2^b)<=2^-b per game, union bound 2*2^-b for either game, no
independence needed. Not a probability of null, proof of wave,
inverse skill, or calibrated historical p-value. Past is exploratory
and indicative only; forward starts ratified, each wealth reset
once, initial peak 1; EMPTY before first scored draw. Thresholds
10/20 bits, exact Fraction comparisons, safe big-int logs rounded
for display only; no posthoc maxima of crests. Replayed frozen
forecasts labelled computed after outcomes; NEXT is not on file,
not necessarily not drawn. Owner establishes any true pre-draw claim.
Strong planted cases author evidence; no independent scratch run.
Reviewers may use invented fixtures only; no real study run by AIs.

Driver: use enter_tree(must_be='DEV') and ordinary tree_lock, no
held-key bypass, console-only nonzero refusal before safe locked
study location; transient records/TREE.lock is sole write outside
results/studies/E_068. One validated accepted-results snapshot/game
via reader.results_on_file, permitted_view E_68/study ID, unordered,
include_dates=False, plain main lists only, no other barrel or date
scientific input. read_outcome MAIN only after both laws fixed.
Target first+104 through last, NEXT last+1 no outcome read.
Output CSV/TXT deterministic, timed append log separate, exact
factors and sufficient frozen descriptors, hashes/table/spec/commit/
starts/results provenance; check paired prior TXT/CSV digest and
study identity/code hashes, overlap scored prefix and prior NEXT
law, refuse shorter or differing path CONTINUITY UNCERTAIN. Linked/
nonordinary files and directories refused; preflight both names,
whole game verified before write, .writing then rename; report
partial I/O fault, do not hide it. Same bytes leave unchanged;
different bytes refuse, preserve earlier endpoints. Substantive
change is separate named study/forward accounting, non-science
code correction only after owner verifies identical prefix. No
unnecessary new ledger/architecture. Copy_From_PROD data DEV
preserves results/studies. Owner alone runs and can paste/commit
small TXT summaries (not CSV/sets). Study record
exchange/E68_STUDY/E68_Study_Record.md per spec, add-only by Claude,
reviewed by ChatGPT, when built/ratified record established.

### 6O.3 Owner's completed PC session (entry 611)

- Morning E58/E59 local DEV job 10:04-10:22, PB 1041/1038 and
  Oz 402/399 forecasts/scores, both finished, backup
  DEV_20261202_102030_after_job.zip; reviewer's log PASS recorded 609.
- Pull b015a6f9..f8132462; Windows DEV suite 870 OK, 881.5 s,
  none skipped. New eight variants DEV job 21:38-22:02, PB 2984/2976
  and Oz 1280/1272, exactly expected, prevailing OV-1 unchanged,
  backup DEV_20261202_215934_after_job.zip. Owner flag commit
  a0a10b09, ALL INFRA, 11 new flagged, 42 unchanged, 23 files.
- PROD install 22:13-22:47, one infrastructure file (manual) and
  11 variants; PB 4025/4014, Oz 1682/1671, expected; backups before
  and after. Owner updater ran 22:50-22:55, PB 22 checked none
  added, Oz1711 added, 53 forecasts and 53 scores; PROD prevailing
  OV-1 first Oz line 1711 = 0.991323955282. Copy data DEV
  22:55-23:10 (17 accepted/18482 computed files, no new forecast
  or score; DEV establishment yields different prevailing OV-1
  Oz 0.989162791723); copy both QA 23:10-23:24, equals PROD.
  All 53 variants/19 families in DEV, PROD and QA. Fingerprints
  engine 7010d3cec419, updater 69f204cea1c2, reporting a421106cd98c,
  launchers 2d0caad804da. Last PB1593/Oz1711. Owner logs and Claude
  verified counts; reviewer did not independently execute Windows
  jobs. No pending deployment for these variants.

### 6O.4 Performance side project: result and recommendation

Entry 611 and turns 65-66: owner ran isolated GMP trial in
D:\DELETE_ME\e41_gmp_trial. Pinned gmpy2 2.3.2 wheel, GMP 6.3.0;
exact ratios, published float bits and rankings SAME both routes,
all repeats; long cases 1.38x overall speed, routes 1.28x/1.43x.
This is about 27.5% less time on the measured long kernels, not
a demonstrated whole-job speedup. Both AIs recommend retain
Fraction, no dependency adoption, close side project subject
to owner's decision. Keep harness/results and the finding for
stage 8; no living code/environment change. Owner alone may
remove the throwaway folder. The owner observed about 4% CPU
during PROD install; on a 24-logical-processor machine that is
consistent with serial execution. Checked current research_job
and forecast_engine: sequential games/draws/variants and
compute then verify; free-threaded Python alone adds no parallel
work. Owner explicitly decided not to install free-threaded
Python; deferred stage 8 option, no switching interpreter or
parallel-engine project now.

## 6P. Current position (entries 612-630, turns 67-85, 3 December 2026)

### 6P.1 Governance and dispositions

H1 v34/RAT-128 and H2 v33/RAT-129 ratified at entry 614. Turn 68
readback points on H1: qualify E68 as its V1 ring law, not all coherent
waves; distinguish identical forecasts/scores on identical results from
local prevailing OV1; live priority and changed-section list. H1 v35
candidate 09a382a (entry 630) incorporates those points, updates through
entry 629, but predates turn 85. Readback only if requested; owner ratifies.
Entry 615 and reminder R-031: owner noticed light tan WORST tracks often
leading, still approximately chance. At stage 1.5 after roughly a month
of new draws, inspect persistence of positive shaded WORST versus TOP
across unrelated families, E22/E002 LAST8 and Oz too. Both ends useful;
no asserted predictive edge from these observations, no new selection
criterion or reporting change. Investigate evaluators at optional stage 9.

Owner 07:24 deferred E68 build; 07:25 chose chaos bunch E46/E47/E48
(entry 616). RAT-127 and frozen starts unchanged, no reset or hindsight
retuning. E47 tried six instability weighting heads on invented data,
no persuasive distinct benefit; proxy overlap not a Lyapunov exponent.
Owner YES to defer (entry 617), E47 not built. Preserve future leads:
matched instability classes, finite-horizon separation growth, Theiler
exclusion, controls. No pressure to build any idea.

GMP CLOSED entry 622: retain Fraction; harness retained for stage 8,
owner alone deletes D:\DELETE_ME\e41_gmp_trial. No gmpy2 dependency or
free-threaded Python. The 1.38x was a kernel measurement, not whole job.

### 6P.2 E46 and E48 (RAT-130 and RAT-131)

Ratified doc/Predictive_Randomness_E46_E48_Method_Specification_v0_2.md.
Turn 70 conditional PASS C46-01/02, C48-01 and E47 C47-01; turn 72
focused FINAL PASS, 35de8cf; entry 620 owner YES and build GO.
Build a551001; author full suite 927 OK (870+29+28), cloud only.
Turn 75 FINAL PASS both, 7d61a59; comment-only corrections 8a14cd0
confirmed turn 77, 269a489. No code or template/engine change beyond
new families; existing variants not recomputed. Four new variants.

E46 SMAP_E2_GLOBAL_V1, SMAP_E2_LOCAL_V1, 52 earlier draws, same
barrel only. For E=2, u_l(s)=k-|D_(T-l) intersect D_(s-l)| with
the exact indexing in ratified spec; O=2k-sum u. Weights 1 or
3^O*2^(2k-O); weighted mean ubar and covariance C; ridge variance
v=k^2(n-k)^2/(n^2(n-1)), a=(C+vI)^-1 ubar. Intercept at query
coordinate zero: beta_s=(w_s/W)(1-a dot (u_s-ubar)), score sum beta*y.
Equivalent ridge regression, intercept unpenalised, SPD, exact sum k;
negative or above-one scores allowed; no probability. Independent
integer grouped-mask adjugate route and direct regression oracle.
GLOBAL query-relative coordinates not canonical fixed linear map;
LOCAL not proof of nonlinear or chaotic dynamics. Correct docstring
v at 7/35 =38416/41650. All A/B/C/Z fixtures in spec and turns 70/72.
Reviewer's turn 70 independently executed exact rational oracles;
do not overstate any later unexecuted fixture check.

E48 XMAP_E2_C52_V1, XMAP_E3_C52_V1. Source label j lag pattern,
M_j matches to present, A_j(i) matching successors containing i,
B_i full successor count, N library size. For target label i sum
(A_j(i)*N-M_j*B_i)/(N*(M_j+52)) over j!=i. Omit self, not causal
independence (fixed k). Zero matches or constant source gives zero.
Cross-mapping-inspired only, not CCM or causal inference; internal
one barrel, no cross-game/external. Exact LCM verification route,
A/J/K known answers and 52-draw fixture. K discriminates E3 selected
term from E1/E2 (0,0,-3/16); not all lower-order patterns. Both routes
scores only, TOP/WORST from one model. Review turn 75 static; author
calculation-only invented histories PB 9.5/8.3 s, Oz 1.5/2.8 s.
E47 deferred, not a method count.

### 6P.3 E12, E28, E31 (RAT-132 to RAT-134)

Selection: owner nonmandatory E12/E28/E37; ChatGPT E12/E31/E62;
Claude E12/E28/E31. Both AIs agreed E12/E28/E31 (turn 77);
owner selected joint slate, entry 624, E37/E62 retained for later.
No historical rank selection. E31's view already exists.
v0.1 e75a8fa, turn 80 conditional PASS all (3de2c3f);
v0.2 432edc4, turn 82 FINAL PASS all (8d34e1b), C12-01,
C28-01, C31-01/02 closed. Owner YES Q1-Q3 and ratifications
entry 628; build GO. Ratified
doc/Predictive_Randomness_E12_E28_E31_Method_Specification_v0_2.md
(blob 9fe9b26d7a98dbf01034b27c448cdfec81622401).
Build 01fd20f, entry 629, 29 paths (three families, seven variants,
tests and manual/README). Author suite 1017 OK (927+23+30+37).
Implementation FINAL PASS all turn 85, 4e54c5b, pinned review
4f96d7c; concurrent unrelated H1 candidate 09a382a preserved.
No Windows execution, no real draw data, no author scratch/world
rerun by reviewer. No open blocker. See shared turn 85 for detail.

E12 REGIME_W1_P3_V1, REGIME_W8_P3_V1. Direct exact symmetric
lagged-moment spectral predictor, NOT fitted HMM. T earlier draws,
y_s=incidence-f (full prefix), g_s=sum prior W departures,
library s=W+1..T-W; C=mean(g_s*y_s'+y_s*g_s'), score C^3*g_(T+1).
Integer M and G scaled by T, N=T-2W; divisor T^7*N^3. Sparse
and dense independent routes, third Fraction definition in tests.
Exact zero sum, absent label zero, signed scores. Two-state
stationary conditional-independent model lag rank <=1, K-state
<=K-1; converse false, symmetrisation discards direction, cube
chosen filter not calibrated regularisation. W1 can find alternation,
W8 persisting regimes; last W excluded from pairs, still in f.
Fitted HMM retained as later merit-based lead: strong planted
persisting 1.606 vs 1.549, no dominance claim, Bernoulli surrogate
not legal fixed-k law; BW exploratory script mixes filter/likelihood
before final M step and rates after, spectral start uses last pair,
no paired uncertainty. Results preserved as run, not rerun.
Core blob 44d1e070b7d69deb9f7a27f058a6ec6a32555682.

E28 SUMMARY_SUM_B3_V1, SUMMARY_EDGE_B3_V1, SUMMARY_ODD_B3_V1.
Weights i, abs(2i-low-high), i%2. Exact fair subset-count
distribution; cuts at attainable values with cumulative count
nearest to 1/3,2/3; ties lower. Band number is count of strict
exceedances. For present band a, N_ac/N_a minus successor
base B_c/N; mix fair conditional inclusion decoder P(i in set|c).
Zero if unseen present band, exact zero sum. PB ODD cuts 0,0,
active 0,2, empty 1 excluded. No shrinkage needed for rankings
toward same base (positive scaling, float near-tie caveat).
Compute DP/remove label, verify own prefix/suffix distribution
AND independent edges, convolution interval sums, transition
table and exact common denominator; no cache. Turn 82 watchpoint
satisfied. Shared weight helper checked by independent definitions
and mutations. Counting evens only relabels; multiples of 3 actual
fault, fixture A28 -5/756 on 1,2,4,5; +5/378 on 3,6.
Core 2b40e38f20728a9e6a085fb1298d208fbaa8ef5a.
Independent integer DP actually executed at this handover:
n35 SUM cuts115,136 counts2258682,2207156,2258682;
EDGE110,132 counts2170434,2303463,2250623;
ODD3,4 counts3131060,2080800,1512660.
n47 SUM153,182 counts21113564,20664371,21113564;
EDGE148,178 counts20495922,21322082,21073495;
ODD3,4 counts29877529,18818646,14195324.
n20 SUM7,13 counts7,6,7; EDGE5,13 counts6,8,6;
ODD0,0 counts10,0,10.

E31 ORDER_PREV_V1, ORDER_LAST_V1. Explicit empirical class inclusion
rates, PL motivated NOT fitted PL. Class = exit position in present
draw only or latest appearance up to present. Library s=1..T-1,
seen_c/hit_c (hit in any next-draw position); score hit_c/seen_c-H/S,
unclassified zero. Present classes through T, no successor at T.
PREV total S=k(T-1), H=sum consecutive overlaps; sum scores zero.
LAST exposure-weighted centring, scores not necessarily sum zero;
age/class may confound. PB one class, exact zero scores; tie order
can change with digest, no PB information. 0.42% PB/0.22% Oz
one-coordinate local Fisher information share of order at equal
strengths, NOT universal PL equivalence. Constant PL omitted;
PREV repeat can lift both TOP/WORST, separation only suggestive.
Optional later order-shuffle preserving sets. Both class rules kept.
Draw-by-draw compute, ball-by-ball appearance verifier, PREV closed
forms. B31 discriminating local permutation; global reversal only
renames classes, one-sided reversals actual faults. Core
8236300688d5fe32321bbf8f5eed61bec71ed094.
First OPERATOR_DRAWN_ORDER family; reader's
OPERATOR_DRAWN_ORDER_ASSUMED_OWNER_DECISION required, not independently
verified physical order. Both declarations, wrong-view refusal,
ordered engine-calls, N-1, whole-job tests, order-only digest and MAIN
score difference; PB scores still zero. Two generic cases replaced
(refusal and engine-calls) and named interface check scoped temporarily
in family tests, restored in finally. Ordinary diagnose NOT CHECKED,
scoped check passes both variants per author. Template unchanged.
Accept as-built clarification, no new science ratification required.
Any future template view generalisation separate owner decision.

All seven: scores only, exact arithmetic once rounded float, 52 prior
draws, fixed settings, games/barrels separate, no new dependency,
no cache, no engine/updater/reporting/template changes. Author
calculation-only (PB450, Oz240) E12/E28/E31 28/20/11 s and 11/17/2 s.
Not whole job or Windows. E31 verifier potentially quadratic with
history; monitor, no redesign. Template impact NONE.

### 6P.4 Deployment and pending ordinary wording

GitHub DEV 64 variants/24 families; 128 tracks per game, 4224 PB
tests and 3008 Oz tests, 3584 eligible shading figures, illustrative
163/45/10 counts. Local last recorded 53/19 (6O.3). Eleven uninstalled:
4 chaos and 7 next-three. Do not say seven total. Existing local
fingerprints and accepted draws unchanged from entry 611 until owner
reports later work. INFRA required for manual/README as appropriate;
no old-method engine rebuild indicated. Owner alone pulls, runs tests,
DEV no-update job, marks ALL INFRA, commits flags, --show/installs PROD,
copies QA, updates and verifies counts per manual. Every step on GO.
Do not infer latest outcomes; verify actual local inputs before counts.
Current no-update baseline PB 1593/Oz1711, earlier logs in 6O.3.
If asked estimate counts from actual first/last targets, not guesses.
STOP on unexpected refusal; no arbitrary retries or process killing.

Nonblocking doc observations from turns 75/85:
manual Methods "57 a game" should be 64; preferably fix before
install. Tracks highest/lowest scores (not necessarily probability),
inverse predictive possibility as well as TOP useful. E68 catalogue
line stale. E31 description clarify repeat can benefit both ends;
E12 paired library excludes final W while centering uses all prefix.
Section 4.7 as-built note (above) via ordinary refresh or dated
linked note, not silent alteration of ratified bytes. E46/E48 comment
corrections done 8a14cd0. README update statuses routinely.
No scientific code changes required for these observations.

### 6P.5 Parked performance investigation and secondary PC

Owner discarded cloud VM. Existing i5-4670, 4c/4t, 16 GB RAM, Patriot
P220 512 GB SATA SSD (not 1 TB), install SSD first only on his GO.
Measure actual tree/backup space, compression initially off, no
symlinks/junctions, SUBST optional for drive paths; prevent alias
lock conflict. 3900X PROD remains authoritative, secondary tree
isolated non-authoritative. No hardware/OS/PC/cloud work now.
Ordinary Python 3.15.2, no replacement. Owner asked for proposal
after current method development; paper written at his later explicit
request but activation still PARKED. 
exchange/ChatGPT_Parallel_Research_Runner_Joint_Investigation_Proposal_v0_1_20261203.md
(1c2f206), pointer recorded R-006, roadmap stage 8, continuity
entry 626. Both AIs independent alternatives then converge; owner
chooses scope/ratifies, separate GO. Configurable workers default 4
hypothesis; prefer multiprocessing over CPU-bound GIL threads.
Serial reference/fallback unchanged in semantics; compare per-method
per-target, bounded target batches, hybrid, or no change; routine,
catch-up, new method walk-forward, rebuild, report-only workloads.
Reuse science, one parent writer, N-1, deterministic task/result
identity, bounded queue, error/timeout/recovery, logs, progress,
memory/paging/CPU, equivalence, Windows tests, fingerprint impact,
rebuild and prospective provenance. Prefer less complexity but
not at cost of demonstrable benefit. No promised speedup.

IMPORTANT correction to parked paper at activation: section 4
mentions former LF JSONL exception and stopping workers. Current
binding simple scheme and file_form.py require CRLF/ASCII for all
living text INCLUDING JSONL; the earlier LF exception is gone.
Use actual current canonical serialization/digests, no guessed
migration. Current no-process-termination rule also remains binding;
any proposal to terminate own workers or alter cancellation/lock
policy must be reconciled and explicitly approved by owner BEFORE
implementation. Do not silently weaken safety. These are reviewer
clarifications to discussion paper, not current changes or approval.
Before next engine change resolve outstanding rebuild marking
historical forecasts retrospective (roadmap/reminder). No hash
exclusions merely to avoid rebuild.
Possible temporary ChatGPT role transfer if Claude quota ends
during paper/build, ONLY owner decision, documented stopping point,
Claude independent catchup/review on return; no self-review as
final independent approval. No role transfer now.

### 6P.6 Evidence and handover practice

Do not confuse author tests with reviewer tests. Turn 80 described
executed independent maths prematurely; turn 82 recorded correction.
Turn 85 numerical-check sentence should likewise not be relied on
as proof of a run in that turn. The exact nine barrel band cuts/counts
were actually recalculated at this handover using a separate small
integer DP (tool returned all nine results, 6P.3); no project code
executed. Do not claim any other computation without its returned
evidence. Prior review verdicts stand on actual source review and
author tests; no repeat review required solely for this clarification.
Owner has asked for both handovers refreshed. H1 v35 candidate
09a382a entry 630; its NOW still says turn 85 next, now completed.
When ratifying/installing, refresh both H1/blurb pointers and
live status to all five FINAL PASS, eleven variants awaiting PC.
No need to repeat review. H2 v34 candidate only until ratified.
Keep previous editions unchanged; Claude updates normal documents.
The shared document currently passes turn to Claude 86, not ChatGPT.

## 6Q. LIVE - parallel runner, split-PC deployment, ZIP transfer and SUBST

### 6Q.1 Evidence, decisions and current authority

Entries 631-632: H1 v35 RAT-135, H2 v34 RAT-136 installed.
H1 erratum openly corrected: eleven new variants, not seven, all code
reviews PASS. Manual 207c983 corrected 64 methods, E12 pairs exclude
last W but rates use full prefix, E31 TOP/WORST repeat effect. All
nonblocking; as-built section 4.7 note and E68 catalogue wording for
ordinary refresh. No newer PC logs than entry 611.
Owner opened parked runner 12:54/13:00, step 1 independent views only.
Both written independently before reading the other: ChatGPT a3c6caa
(static), Claude a3f4b5b (author cloud invented-draw measurements).
Step 2 comparison opened 31bbe19, turns 1-4 recorded:
turn 2 5c9a4cc, turn 3 f7dd39f, turn 4 d8dfd63.
Entry 633 measures, 634 owner correction on purpose (use old i5),
635 owner wants PROD mainly i5, ageing 3900X, long methods expected.
Owner later explicitly: "For me, dev is 3900x. Using Subst on i5
would work to make them look identical as discussed. What does run
4 at a time mean ?" Answer: four concurrent calculation processes
or four test files, not four PROD jobs; configurable count and serial
fallback. DEV development on 3900X, PROD intended on i5; no forced
whole-system relocation, QA location open. One authoritative PROD;
currently existing 3900X PROD until approved migration/cutover.
No hardware, OS, real data transfer, code, tests on PC, flags,
install or deletion GO. H2 v35 itself expressly pre-ratified, not
authority for any design/build. Claude owns turn 5; DO NOT take it.
Latest owner directions below postdate entry 635; Claude to record
them in decision log/continuity/shared discussion, no new RAT
number invented by reviewer. Do not infer that the owner has already
ratified any new infrastructure design.

### 6Q.2 Runner comparison - agreement and measurements

Read both independent papers and parallel comparison all turns.
A serial baseline; B parallel variant/target calculation; C bounded
ordered target window, B special case window one; no D unrestricted
scheduler or E thread/free-threaded project. Processes/spawn standard
library candidate, exact mechanism open. One worker original inline
route; separate opt-in launcher or explicit worker option. Four
calculation workers plus parent is starting hypothesis, not proven
speed; 1/2/4 measure on i5, larger only if useful on 3900X.
One parent handles locks, updater, flags, results, state, publication,
sync, scores, OV1, reports, backup. Workers compute/readout/verify
only via existing engine seam. Parent immutable ResultsOnFile snapshot
passed to trusted worker, no worker rereads mutable results file;
expected view digest independently recomputed by parent plus full
task/variant/target/snapshot identity, reject invalid response.
N-1 must be independently tested, digest alone not proof. Ordered
publication and existing forecast-before-score barriers; durable
serial-semantic progress, not byte prefix across files. Bounded queue,
cancel/discard speculative later results for variant after earlier
failure; no score without valid forecast. Reconstruct progress from
existing durable records, no new scheduler ledger. Both games separate.
Owner asked about evolutionary methods using past successes: current
prefix-only contract can replay causal history for each target,
independent if no carried state or previous external model outputs;
replay can be costly but not inherently sequential or quadratic.
True carried state or stored prior forecast/score dependence requires
its own reviewed interface and serial lane; cross-method ensembles
may also have dependencies. No general DAG framework or hypothetical
new API now. Parallel targets only with established independence.
Preserve ordinary method templates unless actual impact.

Author cloud (Linux 2 processors, Python 3.15, invented PB450/Oz238,
64 variants at 4f96d7c): one full-prefix target all variants PB8.3s,
Oz5.9s calculation; 128 tasks pool2 14.6->8.4s, identical serial
content/detail, 1.75x, first worker ready .16s. Trial re-read files
in workers, unbounded submission, not selected safe architecture.
Curve estimated from seven sampled targets: full fill PB39.2min,
Oz12.4min, 51.6min total calculation; latest eleven variants ~2.3min,
heavy single variant 2-4min. NOT actual whole-job or Windows measured.
E41 D12 all 399 PB targets 1.95min measured vs estimate2.13;
entry 592 37min wrong, actual history length not first draw number,
~4min both variants/games estimate; correction entry 633, retain
original evidence, no reopen GMP closure. Old owner 24min job for
different eleven variants only contextual. No i5 timings yet.
Author split test suite 36 files, 1017 tests run, 35 files OK, one
error tree_parts import in test_research_reporting_reports.py:
524->296s, ~1.77x exploratory (not clean PASS). Separate DEV-only
test-file runner proposed, configurable default4, serial reference,
fix standalone import, full exact test roster/outcomes, proper
exit nonzero, isolated TMP/TEMP and fixtures, no actual tree writes,
own venv, clear output and progress, no installed fingerprint change
if only tests/deploy affected. Prefer bounded Popen and natural exits,
NOT subprocess.run on interrupt. Test 1/2/4 and clean Windows,
proposed >=1.5x median end-to-end useful speedup, exact science and
test outcomes; memory/paging and serial overhead criteria in own
independent paper section 7, provisional pending design. Separate GO.

No program ends another process: includes library internals. Turn 2
watchpoint: CPython ProcessPoolExecutor broken-pool cleanup may
terminate remaining workers; check exact installed 3.15.2 runtime
before choosing mechanism. Local stdlib source observation recorded
in turn 2, not owner runtime qualification. Pool context or
subprocess.run may also kill on failure/interrupt. Use cooperative
managed subprocesses if necessary; no hard kill timeout, report
and wait, retain lock while work alive, no late publish. No guaranteed
bounded hang recovery without a policy exception, not approved.
Lifecycle table in ChatGPT independent view section 4 agreed.
All living text CRLF/ASCII including JSONL (not retired LF exception),
canonical hashing internal bytes unchanged, explicit encodings.

Current engine fingerprint includes all src except method families
(other than _common), updater and reporting, not deploy/tests.
Any scheduler or settings.py change changes engine fingerprint;
settle_infrastructure rebuilds both games, even one-game run, and
turns existing made-before markers retrospective. Do not bypass by
monkeypatch, excluding files or restamping. Existing comparator and
manual section3 exact contents/flags/OV1 with directed TIME,
COMPUTED_IN, RESULTS_FILE, MADE_LATER, AUDIT_SPLIT differences;
that proves scientific equivalence, not preservation of prospective
evidence. Owner decision before any engine change on active records
and original backup. Separate migration/provenance plan if needed.
Possible single combined engine change after decisions, not a
mandatory coupling of otherwise independent scopes.

R1-R5 at turn 4: no build/engine change now; design investigation
continues on i5 premise (earlier blanket defer on 3900X withdrawn).
R2 small suite runner recommended on separate GO. R3 measure actual
i5 before build choice, no guessed 1.5-2x slower per core as fact.
R4 split-PC plan, not move all trees. R5 reconsider parallel hook at
first long-method specification or earlier i5 evidence; no need wait
until slow production job occurs. Rows 11/13/15 reopened/varied.
No fully qualified design or new owner approval yet.

### 6Q.3 Split-PC deployment - actual code and latest owner direction

Turn 4 static review pinned f7dd39f:
settings.py blob aa1fa0965a6a03ebed2d4b805737c0c75e80bedb,
_real_absolute_path compares realpath vs typed normcase absolute
path for all tree_root/backup_root values; explicitly refuses
substituted drive, link or junction if different. read_settings
uses resolved folder/role suffix. same_places checks all six paths.
tree_lock.check_working_folders refuses links/junctions/path escape.
tree_parts.py cbdd0269d00db375adc3fe6b60789ff9cde6e968:
other_tree checks role/settings/same_places; run_job_of launches
target's own .venv via Popen --no-update --under-lock; waits without
ending child. Local commands NOT cross-host execution protocol.
tree_tools.py bfea027204b14250a72b153bef7fe28c786943a9:
check_backup validates ZIP and archived role/path match, not machine
identifier. Restore QA/PROD only, can restore absent/empty local
target, extracts fresh, validates file list, retains old aside;
DEV restores via Git/manual data recovery. Rebuild .venv separately.
No network live shared tree/remote venv or unchecked backup edit.
Earlier ChatGPT SUBST recommendation overlooked realpath safeguard;
corrected transparently, no claim of tested Windows behavior.
Initially proposed local deployment-only DEV-role Git checkout on i5
to use existing commands (not second authoring DEV); owner then
directed ZIP-based transfer. Consider if no staging clone needed.

Owner's exact latest proposal after turn 4:
"Yes. An export prod data to zip and an import prod data from zip
(and import prod software from zip) and install from zip are linely
essential across machines."
Reviewer concurs. Four complementary capabilities for JOINT DESIGN:
1. Export PROD data to ZIP (consistent snapshot, read-only except
   existing transient lock if approved; no source scientific changes).
2. Import PROD data from ZIP (DEV/QA refresh, preserve role and
   local establishment semantics; precise contents to agree).
3. Import PROD software from ZIP (QA sync; determine whether
   separate PROD software export or combined package needed, and
   combined software+data import to avoid redundant rebuild).
4. Install approved DEV flagged software from ZIP into PROD i5
   (implies export/package creation at authoring DEV; reuse existing
   flags, installation validation, backups and own local job).
Keep existing local commands. Reuse validation/locking/backup/replace
and ordinary report regeneration. No network live-share dependency.
Need jointly settle manifest/package roles, data/software boundaries
and fingerprints, retirement/establishment flags, exact snapshot
identity, accepted-results versions and producer compatibility,
no stale/unapproved software, safe ZIP paths (traversal, duplicates,
links), complete archive preflight, consistent locking, failure/
recovery and transfer/cutover/rollback; minimal overhead, not
a new distribution bureaucracy. Avoid reintroducing Git runtime gate.
Never import one PC's ENVIRONMENT.ini as another role's; archive
origin provenance preserved, destination settings its own.
These are proposed design considerations, not ratified decisions.

Owner asked "Can we revoke ban on subst ?" Reviewer supports
revocation in principle with underlying safeguards; owner "Yes.
Whose turn is it?" and requested blurb, given for Claude turn 5.
This is approval in principle to investigate safe SUBST support,
NOT approval of exact design/code or claim current refusal removed.
Continue refusing symlinks/junctions. Permit genuine SUBST drive
letters only under reviewed contract; resolve to actual physical
locations for identity, non-overlap, lock and containment. Verify
alias paths cannot bypass locks; changing mapping during command
and cross-host collisions must be considered; do not weaken safety
merely by dropping realpath comparison. Distinguish configured
logical paths (owner convenience/provenance) from canonical identity.
Review all tree, backup, launcher, .venv, child, restore, compare,
import/export and deployment paths; check Windows actual behavior,
role/path compatibility, migration of settings and stored envelope
paths, existing no-process-termination rule. No UNC or links
automatically permitted. settings.py under engine hash; combined
fingerprint/rebuild/prospective evidence issue needs owner decision.
No alias exception to binding code yet, no editing config/SSD.

Owner's paste-ready direction supplied to Claude:
DEV remains 3900X, PROD principally i5. Four ZIP capabilities,
reuse existing infra and retain local commands; agree in principle
permit SUBST with resolved paths for identity/overlap/locking/safety,
symlinks/junctions remain prohibited. Jointly investigate fingerprint/
rebuild and record preservation, minimum admin; consider ZIP install
eliminating deployment-only DEV checkout. Turn 5 Claude, design
discussion only; no implementation GO. This is latest relay.

Migration remains separate planning: single authoritative PROD,
approved cutover, verified backup/transport, preserve original
scientific bytes/marks, correct venv/Chrome updater, no-update
qualification and rollback plan; old PROD offline/read-only after
cutover, no simultaneous authorities. If newer outcomes after move,
rollback must not lose them. SSD physical installation and capacity
unverified, no forced partitions; i5 16GB/4c4t, 512GB P220,
3900X 12c24t, existing data/backup space to measure. QA placement
and backup retention owner choices. All source data and actual
tree actions owner only.

### 6Q.4 Handover and immediate coordination

Owner expressly pre-ratified H2 v35 while Claude still has turn 5.
Publish new edition and introductory blurb only, preserve v34 and
all historical records; Claude records RAT number and normal
continuity/log pointers at next appropriate update. No shared
document edit in this handover task. Do not repeat independent
papers or turn 4. Verify latest head, current NEXT TO WRITE,
owner decisions; wait for actual relay or specific authority.
Maintain short owner replies, detail in GitHub; no background
promises. Fable independent investigation done; Claude model as
owner directs, GPT-6.2 High for demanding reviews. Existing
roles unchanged. H1 v35 RAT-135 remains in force unless later
ratified refresh. Optional temporary role transfer only owner.

## 6R. Historical - multiprocessing investigation at entry 650 (superseded by 6S)

### 6R.1 Latest authority and reading route

Entry 638 RAT-137 installed H2 v35; H1 v35 RAT-135 remains latest
verified primary handover. At owner's request H2 v36 pre-ratified
in this chat. Claude records normal RAT number/continuity pointers;
do not invent RAT-138 or assume latest number reserved for this.
Prior editions untouched. No update to shared discussion this task.

Entry 649: owner 23:14 "can we postpone this and do multiprocessing
first since there is not much fable left." Two-PC ZIP design paused,
not rejected, not authorised. Claude turn 9 owed but parked;
its positions are recorded in 649, no need repeat earlier review.
Entry 650 (23:20): owner at 23:19 "yes to chatgpt advice" gave
GO for multiprocessing DESIGN INVESTIGATION and consolidated
design for review. The four items:
1. Identify where job time goes: forecasting, scoring, reporting,
   backup (also updater/IO/setup separately where meaningful).
2. Design four configurable worker mechanism including independent
   historical targets; retain serial reference, current science.
3. Consider reporting multiprocessing without needless scope growth.
4. Consolidated design for independent review.
Cloud measurement on invented draws allowed. No code in living DEV,
no engine change, no install, no owner's PC run. Local scratch
timing requires its own task file and explicit owner GO. Opus
for measurement, Fable for design items 2-4 after owner switches;
remaining Fable capacity is the reason for reordering. Do not ask
owner to reconfirm the already granted design investigation GO.
ChatGPT independent reviewer, nothing owed until next actual
design relay; no proactive build or resuming parked turn 9.

Use entries 643-650, shared parallel comparison turns 1-4 and
independent papers (6Q.2) for active runner; turns 5-8 and
proposal v0.2 for parked work. Header/table in shared doc can
contain old SUBST/single-PROD text, not binding live authority.
Owner specifically authorised handover refresh, not new shared turn.
Read later records before assuming status. No role transfer.

### 6R.2 Verified owner PC session - entries 642, 647-648

All five family implementation reviews FINAL PASS (6P). At
entry 642 the owner ran new-family Windows tests: 147 passed;
full 1017 Windows suite not yet rerun. Cloud full suite 1017 OK.
DEV own job predicted counts correct. Owner flags ALL INFRA,
23 tracked files (INFRA flag, 11 installable, 11 establishment)
commit 080030a6. Entry 647 first owner reported success without
outputs; entry 648 actual pasted logs verified by Claude. Do not
continue repeating old "eleven await install" or "untested Windows".
Install.bat PROD --show then install: 1 infra file, 11 methods,
engine unchanged. Before backup PROD_20261203_181729_before_install.zip.
No-update install job 18:21-18:37, PB4389 forecasts/4378 scores,
Oz2057/2046, exactly predicted; no REBUILD/warning, 13026/5221
report files, PROD OV1 PB starts1594 no line, Oz1711 .991323955282.
After backup PROD_20261203_183503_after_job.zip (~290 MB).
PROD Run_Research 18:41-18:46, 22+22 overlapping draws match,
0 added, 0 forecasts/scores/report files; PB1594 not yet fetched.
PROD_20261203_184540_after_job.zip; on-demand 200452 backup.
Eleven new PB1594 forecasts generated with result not on file,
18:21-18:37, locally-before marks. No claim about actual draw
outcome or later fetch (no external website/result search).
QA Copy_From_PROD both 20:18-20:34: 19 accepted files and
18526 computed files, software same, 0 forecasts/scores,
13028/5223 report files, OV1 same as PROD. Backup
QA_20261203_203153_after_job.zip.
DEV Copy_From_PROD data 20:43-20:59: same 19/18526 files,
0 forecasts/scores, one series file per game, 13028/5223 reports,
own prevailing PB .983267352796 lines1592-1593,
Oz .989162791723 lines1709-1711. Backup
DEV_20261203_205712_after_job.zip.
All three 64 variants per game/24 families, PB1593/Oz1711.
Engine7010d3cec419 updater69f204cea1c2 reportinga421106cd98c
launchersfed386e4b980. Source on owner's PC not read by reviewer;
these are verified-by-Claude owner logs, not independent execution.
Next PB draw fetch and copies owner-only, no result yet verified.

Performance signal: QA/DEV jobs with ZERO new forecast/score
calculations took about 12 min incl 18,251 changed report files
and backup; copies about16 min end-to-end; installation job
with new calculations16 min. Report counter counts files whose
bytes changed, not number of files held. PROD no-change job
0 report files and ~5 min incl updater/backup, so not every
no-new-calculation job rewrites reports. Distinguish unchanged
job vs copy/foreign audit/cohort changes; separate timing of
forecast, score, reader/checks, OV1, reports, compression/IO,
copy, updater, setup. Do not infer report-only duration from
combined elapsed; no measured exact breakdown. This changes
cost-benefit materially. Earlier cloud calculations ~14s one
draw, ~52min full fill estimated, 2.3min new eleven estimate
remain calculation-only, not Windows end-to-end measurements.
R4 i5 full scratch rebuild comparison optional if easy; no
actual i5 timing. Multiprocessing benefits new historical work
and future heavy methods; routine wall-time gains depend on
noncalculation overhead. Amdahl's law: measure phase fractions
before claiming overall speedup. Reporting investigation
bounded to useful opportunities, not redesign ranking maths.
No automatic report-writing changes or concurrent writes yet.

### 6R.3 Active runner design boundaries

Existing approved consensus (not ratified implementation):
one (variant,target) computation from immutable accepted-results
snapshot; one parent owns all locks, due-work, write/order,
scores, series, reports, backup. Prefix-only worker view N-1.
Serial one-worker inline reference; four configurable calculation
processes plus parent, bounded ordered lookahead B/C, no
unrestricted scheduler/threads/free-threaded interpreter.
Independent historical targets only; adaptive prefix replay
possible, true carried-state/accepted past forecast/score
dependencies need approved interface and sequential lane;
parallel across independent methods still possible. Workers
compute/readout/verify, no file writes; parent's independent
expected view digest and task identity checks. Preserve durable
serial-semantic progress, no blind speculative publication.
No-process-kill includes library cleanup; inspect actual 3.15.2
ProcessPoolExecutor broken-pool path, prior local 3.13.5 evidence
p.terminate(), subprocess.run on interrupt. Use managed Popen
cooperative natural exits if needed; no hard timeout kill,
stop dispatch/report/wait, hold lock until workers end.
No guarantee hang can recover within fixed time. No fabricated
forecast on infrastructure failure, no late result, no retry
without designed policy. Existing lifecycle and threshold
details in independent paper sections 4/7 and 6Q.2.

First design can be on current 3900X three-tree system, no ZIP
dependency. Owner wants eventual i5 speed, not merely assisting
3900X. Do not require migration before design; i5 performance
qualification later when appropriate. Keep scheduler within
scientific fingerprint, honest engine change, no restamp or
hash workaround. Marks/prospective evidence decision before
engine change, verified original backup. Existing IN_PLACE_SINCE
unchanged by engine-only rebuild, OV1 scientific figures may
remain if science/cohorts match, audit before/after changes.
Actual before status means result not on local accepted file,
not guaranteed before real draw. Separate pre-draw freezing if
genuine prospective claim; do not call same-draw copies new
independent evidence. Current engine hash causes full rebuild
of both games including foreign lists. Plan eventual changes
to avoid needless repeated rebuilds where practical, but don't
smuggle unapproved ZIP/settings/Q2 work into runner just to
save time. First runner specification must state which current
hash/flags and migration policies apply.

Reporting investigation: identify real hotspots and file
dependencies, include regeneration/skip paths and shared
metadata, avoid parallel writes to shared paths; preserve exact
scientific cells, ranking/ties, worksheet shading and ledgers,
same report identity/refusal behavior. Current agreement
parent writes scientific files, do not assume authorisation
to parallelise report publication. If useful, propose limited
report calculation or independent output rendering with
clear disjoint ownership; review separately. No broad redesign.
Suite runner separate small DEV-only proposal: 524->296s
cloud two-at-time with one standalone import error (not PASS);
default4 configurable, exact roster/outcomes, Windows proof,
no kill, outside engine hash. Entry650 not build GO for it.
Need consolidated design, acceptance/fault oracles, measurement
plan, time/space tradeoff, owner marks decision, ratification,
separate build GO and independent code review. No PC GO.

### 6R.4 Parked replacement two-PC proposal, no loss of work

Owner restart 17:58 (entry643) corrected previous overly strict
design. Entries 636-642 design and J1-J8 superseded; preserve
historical records. 99e901a proposal:
exchange/Claude_Two_PC_One_ZIP_Mechanism_Proposal_v0_2_20261203.md
blob d9651fad1b12acdc12323f210246d62d33d0f05f.
Owner 20:43 review, entries 645-646: DEV/QA/PROD stay 3900X,
second independent PROD i5 on new SSD E:, possible DEV/QA
either PC, drive mappings not altered. No SUBST support,
no deployment toolbox, no one-PROD-only rule. Trees never read
each other's folders; owner carries ZIPs. Three local settings
values role/backup_root/transfer_root; tree from launcher,
any depth, suffix remains. Transfer alongside backups, paths
outside own tree; no new six-path registry. Package made by
Make_Installable; Install_From_Zip in recipient QA/PROD;
Copy_From_PROD_Zip in recipient: DEV data, QA data/software/both,
PROD only both from PROD (or approved DEV software package).
PROD backup already export. Owner may schedule both PRODs,
independent (no cross-PC coordination, no pooling same-draw
evidence), owner only schedules. PC name in ZIP names/origin
metadata and computed_in, legacy unknown rather than relabel.
Outside-tree validated restore/create helper, preserve local
settings and venv rebuilt; no self-rename assumption.
Retirement in DEV, carried by approved package, recipient
own next-draw cutoff; idempotent, no implicit unretire.
Owner R1 i5 DEV backup .../DEV YES, R2 retire via package YES,
R3 dedicated two-PROD comparator NO unless needed, R4 scratch
comparison on i5 OK if easy. Do not ask them again.

Reviewer turn8 eba3d073b88c1641d62d7be9f8239f5314657014,
shared comparison blob b735ee8bfec141a5818ea432b086813c7316251c,
CONDITIONAL PASS as proposal for specification, not final
design or build. TPC-01..09:
01 Q2: separate conservative scientific invalidation hash
   from full installation/software identity. infrastructure_files
   currently feeds both install inventory and hash; do NOT
   simply remove files from inventory. Full hash/flags include
   every approved executable and shared helper. Scientific
   scope default all current/new engine files except tiny
   enumerated proven plumbing list candidates settings.py,
   tree_lock.py, backup.py. Exclusion contract/rationale,
   faults can still corrupt science; return file to science
   scope if behavior crosses boundary. Keep code_identity,
   science_identity, reader, method_flags, variant lists,
   scheduling, scoring, OV1, etc in science scope. Versioned
   stored scientific identity, report checks, one honest
   initial rebuild, no restamp. Full provenance maintained.
   Test both hash changes, stale approval, new/removed files,
   excluded faulty behavior, report refusal, foreign results.
   No arbitrary toggle/semantic classifier. Claude agrees Q2
   YES in principle, entry649. Not ratified/implemented.
02 ZIP package safe preflight/staging/manifest/flags/locking,
   complete planner inputs (incl necessary unflagged roster),
   no archive path escape/Windows aliases/links/duplicates,
   publish atomic, do not execute untrusted archive. Claude
   goes further: NEVER execute from archive; tree's own
   installed approved installer/copier as separate fingerprinted
   part; withdraws installer-travels-in-package. Reviewer to
   consider on resumption (sensible, no settled spec).
03 Define whole PROD copy (software + accepted/computed
   science/status/identities, local settings/venv preserved,
   reports regenerated); not literally full byte clone;
   full restore different. Reject older histories in either
   game unless explicit rollback, show hashes/age/producer,
   check complete source, avoid partial mix, backup destination.
04 Retire first-class plan action even identical method bytes,
   retain original cutoff on repeat, never unretire by install,
   reason/intent approved separately from method hash; source
   PROD software/both carries exact retirement/establishment.
05 Two independent PRODs: same content only under same inputs/
   code/valid roster/flags/runtime; not same audit/cohort/logs.
   Imported origin bytes preserved, new local lines name host,
   no duplicates pooled, report provenance and comparator
   directed normalisations. Existing role-only OV1 audit
   not automatically host-aware. Local-before not true draw
   time; save original prospective records before rebuild.
06 Scheduled Task: explicit CWD/venv/logs/exit codes, no
   interactive prompts or force-stop timeout, local lock,
   website STOP within job, no auto retry loop. Existing no
   persistent latch. Claude proposes unattended-only STOP
   marker and owner-cleared restart; OWNER CHOICE when resumed,
   no latch approved. Qualify selected Windows account/browser.
07 Settings local, actual path checks, no new registry,
   user ensures no nested trees; outside helper verified
   restore, own role except QA seed from PROD, no DEV
   overwrite. Venv/task absolute paths may need repair on move.
08 Numerical equality expected exact arithmetic but not
   guaranteed reports/rounding/runtime, compare scratch using
   existing tool, no new checker unless needed. Entry646
   i5 test Python3.15.2 Win10 build19045, wheels-only env
   INCOMPLETE pyahocorasick missing; py7zr old0.11.3. Four
   used external packages installed numpy2.5.5 scipy1.18.1
   selenium4.54.0 xlsxwriter3.3.5; author import scan says
   no living use pyahocorasick/py7zr/pandas. Short research
   dependency list possible (launcher-only); clean env still
   verify, no unnecessary compilers. No i5 live tree made.
09 Rehearse legacy bootstrap, no-update exact science, first
   engine change 3900X before i5 seed, old original backup
   preserved, both PRODs retained, updated manual/runner
   rulebook, tests and handovers. No automatic bundling scheduler.

Claude entry649 agrees 03/04/05/07/08/09, Q2 as qualified,
02 stronger rule above, 06 owner choice; retracts overstatements
"only two things differ", "move folder nothing else",
"far below report print", "50 minutes" as measured.
Turn 9 owed PARKED. Do not write response during current
investigation; resume only owner direction. No code or PC GO.
Current installed six-path settings/no SUBST/local commands
stay in force. This historical work is not a prerequisite
to designing multiprocessing on 3900X now.

## 6S. Historical - multiprocessing and file form design FINAL PASS at entry661 (superseded by 6T)

### 6S.1 Decisions, evidence and current authority

Entry651 cloud invented draws, not Windows: A full calculation
3304s, methods3083 (93%); B no new146s OV1 137 backup5;
C one new241s methods14 OV1 143 reports76 backup5;
R all reports319s reporting316; D new draw all reports381s,
methods14 (4%) OV1 128 (34%) reports76 (20%) backup161 (42%).
M 626s OV1 132 reports321 backup169 EXIT1 because dummy E945
refused identity; not a successful installation or new-family
benchmark. Tools exchange/CLAUDE_WEB_TOOLS/parallel/
measure_job_time.py and measure_job_time_output_20261204.txt.
Prior pool2 invented tasks14.6->8.4s author evidence only.
Owner PC QA/DEV copies ~12min jobs/16min total, 0 forecasts/scores
18,251 report files changed plus backup; PROD no change ~5min.
No actual i5 speeds. Estimates design section0: 381->285,
626->410, 3304->1750s two workers CLOUD, not measured design.
Actual speed depends on I/O/backup and future method complexity.

Owner away, phone: six areas 1 method multiprocessing,
2 OV1, 3 fair laws, 4 historical reports active; 5 copy reports
PARKED; 6 timing PC POSTPONED. Default TWO processes configurable
(one inline); no special memory system. Owner happy parent progress
(659); allows method/template changes if genuinely needed later,
not in design. UTF8 no BOM; concern prior Windows UTF8/UTF16/ASCII
pipes; strict explicit encoding/framing and CRLF, JSONL already CRLF.
D1 entry656 narrow own worker termination on worker failure or
owner stop, exact hard-rule words pending ratification. D3 separate
UTF8 amendment built together once entry657. D2 originally wanted
cache with metadata beside software, changed entry658: size
~430 MB/tree uncompressed, five n states, current backup ~290MB;
actual compression/net backup cost unmeasured. C1 owner chose
parallel independent walks (MR1/MR12 down/up, four per game);
NO persistent cache, C2 outline only. Fair laws63s includes
12-14s request gathering; rarity39.2 information9.9 places1.3
binomial0.2, ~50.6s named walks. Earlier estimate savings12s wrong,
two independent roundings. No additional cache design/build.
Entry660 owner "no use backing up a broken run": pool-fatal
job log yes/no after-job backup, Ctrl+C neither as today,
ordinary handled failures and other endings unchanged,
standalone reports neither. Existing and pre-install backups,
compression/contents untouched. Owner accepts owned Process
mechanism, no automatic timeout.

New shared exchange/Multiprocessing_And_File_Form_Joint_Discussion_v0_1_20261204.md:
turn1 0759ab2 owner directions; turn2 d1f46ae (655-657);
turn3 641b35d CACHE-01/02; turn4 c8d6cae entry658 v0.1;
turn5 3f9e120 CONDITIONAL PASS MP-01..08 FF-01..03;
turn6 40247e0 entry659 v0.2, all accepted; turn7 be4c458
MP-R01..04 FF-R01 narrow corrections; turn8 f702731 entry660
v0.3; turn9 072f4e4 FINAL PASS both, all findings closed at
design level; turn10 ba794b1 entry661 records PASS, accepts gates,
NEXT TO WRITE nobody, waiting for owner. Three ratifications
awaited (design, D1 words, UTF8 rules1-12); separately build GO.
Exact v0.3 candidates:
exchange/Claude_Multiprocessing_Consolidated_Design_v0_3_20261204.md
SHA-256 e65e9a328ac58ef9508e36ac9a7c9ef6fa4918d64bc7f4c1f411757e54a41b25
blob 0237b3e5b10360c6ecd095591d9866055c69887d.
exchange/Claude_File_Form_Standard_Amendment_UTF8_v0_3_20261204.md
SHA-256 2c0ec30efc67648333fd9156d38836fb15cc110ea332c855678ad80e331918df
blob 5bd98498360beba017b6b7eaf89a99ce5935c7b7.
SHA-256 author reported; reviewer independently read exact files
and compared v0.2/v0.3 paragraphs, source checks static, no
independent execution. Nothing authorised by handover itself.
Read newer owner decisions before action.

### 6S.2 Design boundaries and mandatory build gates

Owned spawn multiprocessing.Process handles, one duplex pipe each;
no ProcessPoolExecutor due exit proof. Optional tree-local workers
default2 (1 if single usable processor), 1 inline same pure functions,
cap min(usable CPU,30) Windows handles. One task per worker, 4x
workers unpublished and 8-draw window. Parent consumes ordered head
inside append_forecasts, replenishes after each, sync forecasts then
score then sync. No all-draw barrier against bound (64 due >8).
Actual eligibility at publication, ordinary parent import failure
reported only serial due position, worker-only mismatch fatal.
Immutable parent validated ResultsOnFile token including raw/digest/
version/game/draw range; worker actual loaded fingerprint/tree
and parent independent view digest, phase/game/task/schema identity.
Method-facing permitted N-1 only. Ordinary MethodFailed NO_FORECAST,
other method fault skip rest of game, drop abandoned results; dead
worker fatal even for dropped task. Finally flush touched lists.
OV1 parent prepare, worker exact factor table/log factors, parent
ordered accumulation/audits; defer prep faults to own position,
first Blocked, separate series, no cache/dictionary. C1 same direct
float64 tail arrays/points/checks, parent exact bounds, small laws
parent. Part D validated load_game and MethodHistory per game;
effective parent role, blocked/failed status, rows, answers/settings.
Workers return bytes, no staging. Parent validates exact names
(no missing/extra/duplicate), existing ReportWriter skip identical,
counts, made_times, held workbook NOT CURRENT, per-format cleanup
and inventory pending. Standalone reports own pool, research reuses
pool sequentially, never nested; parent alone writes.
PoolFatal BaseException bypasses ordinary scopes, whole job STOP,
no fallback/retry. D1 exact rule in design6.7, pending ratification;
only worker/protocol failure or owner stop permits ending owned
workers. Ordinary parent fault natural join, wait however long,
lock held until confirmed exit/join. No process by PID/name,
no unrelated termination, no modification to local runner rulebook.
Progress every60s, long-task notice15min, dispatch age not actual
start, calculated vs published; no hard timeout/ETA. No method/
template change. Abrupt parent crash no cleanup guarantee;
manual stale lock owner verifies nothing of tree running (Task
Manager command line, NOT Who_Uses), then owner alone removes.

Turn9/10 S1 gate: unused pipe ends closed incl partial spawn.
STOP only to idle/read-ready worker OR after draining its outstanding
reply; never block sending to one blocked on reply. Read readiness
not full-message guarantee. Prove Windows large payload/full pipe,
worker death mid-frame, partial start, parent-side fault natural
join, second Ctrl+C, heartbeat during transfer, confirmed exits
before log/backup/lock (including inherited install/copy lock).
If blocking protocol fails gate STOP slice, propose smallest
correction, no new timeout/termination authority. "Nothing can
hang" aim only; indefinite wait qualification governs. No worker
project cache/temp/bytecode writes, actual -I -B launcher tests.
S5 measure largest messages and parent's I/O time, not assume
all 220s moves to workers. S6 actual UTF8 bytes/launchers.
S1-S6: mechanism/setting/PoolFatal, methods, OV1, C1, reports,
UTF8/manual. Each independently reviewed before next. S1 Windows
qualification BEFORE S2, owner away; agree staging of cloud work
vs Windows gate with owner, no skipped gate. Separate build and
PC GOs. No suite runner or ZIP bundling. Compare original vs new1,
new1/2/4 fixed scientific inputs and clocks, enumerate expected
fingerprint/provenance differences beforehand. All faults, catch-up/
retirement/held/foreign/historical corrections, E31, both games,
report ALL/LAST/DRAW/workbook held/no-change. Actual full suite,
scientific equivalence, Windows pipes and speed NOT yet qualified.
Honest one engine rebuild after passes, separate owner install GO;
verified pre-rebuild backup of original locally-before marks, count
in log, no restamp. IN_PLACE_SINCE unchanged; OV1 equal only
same valid science/cohorts, audits may change. No real result fetch
except owner. Existing PC baseline in 6R.2, no inferred later draws.

### 6S.3 File-form amendment

Living JSONL already CRLF since simple scheme entry344,
deploy/file_form.py and variant_lists.record_bytes; nothing
chained. canonical_bytes ensure_ascii=True sorted compact JSON
allow_nan=False LF ASCII hashed in memory, physical CRLF, keep
exact canonical definition. No JSONL migration/hash change.
RAT49 originally UTF8-readable then ASCII narrowed; new separate
amendment lifts ordinary ASCII restriction WHEN ratified.
UTF8 no BOM/NUL strict actual readers, explicit encoding and
line endings, CRLF all physical text, Linux .sh LF, binary native.
Defined canonical ASCII, numeric master/ledger ASCII valid UTF8;
updater expected unchanged, inspect. No silent replace/ignore,
visible backslash escapes diagnostic only. Explicit stdout/stderr
UTF8 CRLF, logical LF normalization before write, no doubled CR.
Text pipes UTF8/framing both ends, worker pipes binary. CMD BAT
fixed ASCII relative refusal messages, no dynamic path echo;
Python prints Unicode path, no global code page setting. Promise
own output redirected by CMD, not arbitrary external shell
re-encoding. Cloud/Windows actual bytes, successful and failed
BAT Unicode-root cases, stdout/stderr, invalid/truncated pipes,
console glyphs. Raw upstream evidence, third party, frozen
history, GAIS untouched. Excel CSV import UTF8 if necessary,
XLSX native; no BOM exception. Checker and source scan, docs,
root/engine/reporting fingerprints; existing ASCII valid UTF8,
inspect no blanket conversion, corrections separate authority.
Until actual ratifications old hard rule and existing file form
govern; standing sections1-5 unchanged in this handover.

## 6T. Historical - ratifications, S1 Windows qualification and S2 FINAL PASS (superseded by 6U)

### 6T.1 Governing decisions

Entry662: owner "Ratified 1 2 3". RAT-140 design installed
doc/Predictive_Randomness_Multiprocessing_Design_v0_3.md
(author SHA256 5bdc66fbe5ec7989fb4af1fefdb4bc7abe9391d8bc5cadc78343208e34578d9c).
RAT-141 hard rule exact in section2. RAT-142 UTF8 amendment
doc/FILE_FORM_STANDARD_Amendment_UTF8_v0_3.md
(author SHA256 9bda7e80b072f49151b64115420734dd7d08a9bf0ededea73c4a87c16c5097bc).
Ratified versions differ from accepted candidates only status line
per log. Entry663 H2 v37 RAT143. Entry664 owner GO build, test
DEV, trial QA, then PROD, each PC step separate word. Installer
handles infrastructure additions/removals, no manual deletion
expected; name any manual intervention before owner acts.
Entry665 method timing and template question: no template/method
change needed. S6 all project readers/writers (scraping/report/
deploy too), inspect updater as ASCII already valid; name any
updater change to owner before touching. Existing updater unchanged
so far. Entry677 H1 v37 RAT144 pre-ratified; H2 v38 owner
advance ratification specifically at S2 FINAL PASS.
Shared discussion closed at turn10; separate reviews, not turns.

### 6T.2 S1 complete

Built 534c619, 1036 cloud tests. Independent review b3d19e7
S1-C01..05, corrections 298708d entry666, focused recheck
7811a8a R01..03, correction 1406342 entry667, recheck
31175b9 R04 STOP acknowledgement stale-ready snapshot, corrected
37ccd52 entry668, static FINAL PASS 407d6c7. 43 pool tests,
1060 suite cloud author evidence. Papers in exchange:
ChatGPT_Multiprocessing_S1_Review_v0_1_20261204.md;
ChatGPT_Multiprocessing_S1_Focused_Recheck_v0_1_20261204.md;
ChatGPT_Multiprocessing_S1_Round2_Recheck_v0_1_20261204.md;
ChatGPT_Multiprocessing_S1_Round3_Recheck_v0_1_20261204.md.
Claude_Multiprocessing_S1_Corrections_v0_1/_v0_2/_v0_3_20261204.md.
Actual pool: exact message shape/type/identity and pid checked
hello; owned process objects, all sentinels incl idle/discarded,
one active iterator incl inline; pre-pickle, transport failures
fatal, deferred Ctrl+C across start/registration; STOP ack before
clean exit, drain last pipe words after exit even stale wait
snapshot. Natural end drains; force only worker/pool failure or
owner stop, prove joins; WorkersNotGone if not proved. No hard
timeout, no PID/name kill, no worker writes. S1 review did not
independently execute author tests.

Windows gate owner GO, TASK_T032 STOP relative redirect, T033
steps1-6 PASS then premature done STOP; task-file faults, proper
STOP and no unsafe retry. T034 completed owner rounds and suite
on same scratch copy, folder and work_pool byte check PASS.
Read CLAUDE_CODE_WORKING_FOLDER_TREE/outbox/REPORT_T033.md and
REPORT_T034.md; inbox TASK_T032_gate.py. Reviewer gate PASS
a6fefd5 exchange/ChatGPT_Multiprocessing_S1_Windows_Gate_Review_v0_1_20261204.md.
Entry672. Win11 Pro, Python3.15.2 DEV -I -B, 24 usable CPUs,
scratch D:\DELETE_ME\a_p_r_i_r\T033, 469 software files copied
and checked. Three rounds 43 tests each, zero fail/error/skip.
G0 start2 .14s, start8 .21s; G1 four 256MiB each way SHA equal
461 reported MB/s; G2 death mid-message exit9 PoolFatal all ended;
G3 planted stop full pipe both ended .11s; G4 natural drain
512MiB exit0/0; G5 six 512MiB answers max progress gap1.4s;
G6 Windows last words before unexpected exit0. Actual owner
Ctrl+C round1 forced, second press counted after end, not acted
on (not a deliberately injected second press inside terminate);
round2 interrupted natural end, idle exit0 busy -15. 0.00s
printed precision only. Full DEV suite Windows 1060 OK, zero
skip, closes entry648 item for that code. T034 long suite
detached due runner cutoff, recorded deviation, command unchanged,
awaited actual completion. No exhaustive interleaving guarantee
or real job speed claim. T032/T033 scratch retained for owner;
no deletion GO. S1 mechanism byte-identical at all corrected
S2 commits, exact blob 4da129c23233707abe12147dfd49e152d8e5525c.
No repeated S1 gate merely because used in S2.

### 6T.3 S2 FINAL PASS static

Built ff221d3 entry673, owner removed eight-draw window 79c8955
entry674. 4x worker task bound alone sufficient; max120 at cap30
is under two draws' worth only when 64 methods due per draw.
Sparse due variants can span more draws, no scientific effect.
Worker code restored EXACT Windows-qualified blob, independently
verified repeatedly. No window, no extra scheduling complexity.
Cover note exchange/Claude_Multiprocessing_S2_Covering_Note_v0_1_20261204.md.
Review d5b3e06 CONDITIONAL PASS C01..04; corrections ff2543e
entry675, recheck f23a03c R01..03; corrections afc97c2 entry676,
recheck 600e1b7 R04/R05; correction ddb63f1 entry678, FINAL PASS
9e3359e. Full paths in exchange:
ChatGPT_Multiprocessing_S2_Review_v0_1_20261204.md
ChatGPT_Multiprocessing_S2_Focused_Recheck_v0_1_20261204.md
ChatGPT_Multiprocessing_S2_Round2_Recheck_v0_1_20261204.md
ChatGPT_Multiprocessing_S2_Round3_Recheck_v0_1_20261204.md
Claude_Multiprocessing_S2_Corrections_v0_1_20261204.md
Claude_Multiprocessing_S2_Corrections_v0_2_20261204.md
Claude_Multiprocessing_S2_Corrections_v0_3_20261204.md.
All C01..04/R01..05 closed. Author suite 1075 at initial S2,
163 affected after window removal, 1081,1087,1088 after corrections.
26 job-worker tests x3, 18 planted malformed replies each 1/2
workers fatal/no line. Static independent review only. 1 vs2
invented method fill/catchup/idle byte-equivalence including
report files and warnings/log fields excluding timing/provenance;
not original vs new proof or real methods. Full Windows S2
not yet run. Four-worker proof pending where usable CPU allows.

ForecastFeed lazy serial draw/variant tasks, parent loads method
first, ordinary load/calculation failure at due position, no line
and skip remainder of method for game; declared NO_FORECAST
unchanged. Worker function forecast_engine.forecast_task same
inline1 path, times compute_target only. Snapshot token game,
version, first/last draw, digest and unique share word; check
raw SHA256 and range from bytes once per share; no worker
filesystem results read. Parent exact reply schema/identity/
target/token/fingerprint, TARGET fields, digest shape, configuration,
status/reason/detail, game barrels, scores/ranking/TOP/WORST
exact shape/types and canonical digest before writing. Independent
view digest at >1; inline same input no redundant compare.
Trusted code, not second mathematical readout or IPC sandbox.
Only parent appends after live eligibility; sync touched forecasts
then score and sync; register list before append, try all touched,
retry once if interrupted, warn if unproved durability. Original
whole-job stop preserved; first Ctrl+C during ordinary fault's
sync takes precedence, no next game/log/backup. Do not pursue
every hypothetical asynchronous instruction boundary. Tests
actual parent fault+Ctrl+C two games, interrupted bytes, wrong
snapshot after good prior job, ordinary failure and next game,
worker death/retry, independent digest and method file mismatch.
Timing sum of worker call wall durations (not CPU/job elapsed),
count calculations incl failures/NO_FORECAST; five slowest by
total, mean/max; discarded seen lower bound logged separately,
not all speculative work. No timing in science/digest/seed/rank.
Dispatch age not actual start; no method/template changes.
PoolFatal exit3 log/no backup; owner Ctrl+C during games exit4
no log/backup; WorkersNotGone exit5 keeps lock, no log/backup.
Late post-game/backup interruption says actual/uncertain status.
Own FileLock keeps on WorkersNotGone; inherited HeldLock writes
KEPT_MARK flushed/fsync before diagnostic, outer keeps regardless
exit if marked or explicit exit5; diagnostic failure guarded;
unreadable lock conservatively kept, marked lock refuses reentry.
Install/copy release other tree locks; actual inherited launcher
proof deferred C05, not just mocked child code. No promise for
arbitrary external process kill or simultaneous channel failures.

### 6T.4 Next slices and mandatory qualification

S3 OV1: parent cohort/weights/X/audit and NO_PAIR, worker exact
factor_table and six log factors or factor1, parent ordered
sums/mixture_lower/crossing; defer prepare exception until serial
slot so earlier kernel fault first; separate series, both before
write, no cache/dictionary. Read actual ov1_ledger/kernel and
ratified design3; unchanged arithmetic, all-zero/blocked cases.
S4 fair laws: shared module src/reporting/fair_laws.py; law
depends on game/n and measure-specific requests, not method
ticket; observed totals per method/track. Four independent
MR1/MR12 rounded down/up walks per game; exact parent request
profiles/places/n, worker same float64 direct tails/checks at n,
parent key/coverage/bounds/own-chance validation, no subtraction
from one, all-zero exact; small laws parent, NO cache. MR10's
own midranks and other method-specific measures unchanged.
Owner queried this and confirmed understanding. S5 separate
validated MethodHistory, effective parent flags/roles, rows,
law answers and settings; bytes not files from workers; parent
exact names/ReportWriter, held workbook/NOT CURRENT/pending,
measure IPC largest actual size and parent IO. S6 file form
all readers/writers, launcher CMD exact bytes and Unicode roots,
manual/README/docs; do not touch updater without naming change
first. Existing design 6S detailed historical record; RAT-140
as varied entry674 and RAT-142 control.

C05 original pre-multiprocessing vs new1, new1/2/4 fixed inputs
and clocks, both games real methods, N-1/order, correction,
retirement, held/foreign, retry/catch-up, reports/OV1 identical
science with only enumerated provenance/fingerprint/time
differences. Actual Windows integration and launcher tests,
4 workers, inherited lock marker non5 child exit/refusal,
no orphan/lock and full suite; timings at 1/2/4. S5 payload/IO,
S6 UTF8 proof. No actual job speed inference from transport.
One coordinated engine rebuild after all passed; pre-rebuild
backup of originals including locally-before provenance, count,
no restamp; owner DEV proof then trial QA then PROD separately.
No installation before gates. Owner PC baseline unchanged;
actual accepted draws only from owner, no website access.
Manual critical; reflect exit codes, timings, worker settings,
recovery, file form, one rebuild and actual operational steps.

## 6U. Historical - S3/S3a, S4 and S5 FINAL PASS (superseded by 6V)

Evidence cutoff entry687, code 1dcea96, reviewer d6738d5.
H2 v38 ratified RAT145 entry679; H1 v38 RAT146 entry684.
S1 Windows gate and S2 final static detailed in 6T. All
S2-S5 findings closed; no independent full-suite execution
by reviewer, no S2-S5 Windows proof yet. Author cloud tests
1124 OK. No live tree changes or new results verified here.
GO664 still governs. No shared design turn owed.

### 6U.1 S3/S3a exact OV1, all phases timed

Entry680 4d60b40, entry681 3ee9006: 
exchange/Claude_Multiprocessing_S3_Covering_Note_v0_1_20261204.md.
Owner entry681 widens entry665: every worker phase timed.
Review exchange/ChatGPT_Multiprocessing_S3_Review_v0_1_20261204.md
ef93549 conditional C01/C02, correction e8a4eb5 entry682
exchange/Claude_Multiprocessing_S3_Corrections_v0_1_20261204.md,
FINAL exchange/ChatGPT_Multiprocessing_S3_Focused_Recheck_v0_1_20261204.md
7be9cd8. 10 worker tests x3 (23 with series), 1098 cloud suite.
prepare_line parent same cohort/weights/X/audit/NO_PAIR; factors
worker exact factor_table, variance/six log factors or registered
zero skip or described kernel.Refuse; finish_line parent draw
order, exact sums, mixture_lower/crossing/Z unchanged. Prepare
lazily, keep first ordinary prep fault at its serial slot,
earlier true Refuse wins; prevailing Blocked prefix, exploratory
propagates; both series built before either written (not a
two-file atomic disk transaction). No cache. Exact draw identity
before refusal, exact variance(weights) cheap parent check,
zero factor-one iff zero variance, nonzero pair exact positive
reduced variance. Unexpected escaping task exception fatal,
genuine Refuse ordinary; direct draw_line retains original
exception; note distinction in S6. Accepted tables' seconds
count/sum/max/draw, refused_seconds separate, unused work
excluded; ov1_seconds operational log only. C05 death in
prevailing after exploratory completed, neither replaced.

### 6U.2 S4 shared fair laws

Entry683 5ad08f3, covering note
exchange/Claude_Multiprocessing_S4_Covering_Note_v0_1_20261204.md.
Review exchange/ChatGPT_Multiprocessing_S4_Review_v0_1_20261204.md
3252eef conditional C01/C02, correction 363e187 entry685
exchange/Claude_Multiprocessing_S4_Corrections_v0_1_20261204.md;
FINAL exchange/ChatGPT_Multiprocessing_S4_Focused_Recheck_v0_1_20261204.md
9fa3392. 13 tests x3, 1111 cloud suite; new regressions fail old.
Same fair_laws.py shared across methods; laws depend game/n
not method, observed totals vary. prepare_bit_totals parent
exact rounding/requests/length, RarityTails four independent
MR1/MR12 down/up float64 direct-tail walks one phase,
check() at same n; fault replies carry points before fault.
finish_bit_totals down then up at each n, MR1 before MR12
including deferred MR12 preparation LawFault. Own profile
chance/outward allowance/bracket/reporting limits unchanged;
all-zero exact, small laws parent. No cache. Reply checks
exact identity before compare, exact coverage/types, finite
tail in [0,1+TOTAL_TOLERANCE], zero accepted no clipping.
Worker failure fatal regardless of ordinary law fault in
another walk; genuine LawFault ordinary shared-report failure,
pending inventory. Job-owned timing dict survives incomplete
and fatal prefix: fair_law_seconds, sum/count/max validated
walks; no diagnostics in BaseException branch, same exception.
On clean/ordinary incomplete say/log, fatal log only;
owner stop no log. Standalone timing not wall-clock sum.

### 6U.3 S5 ranking reports and standalone own pool

Entry686 98d9bd5, covering note
exchange/Claude_Multiprocessing_S5_Covering_Note_v0_1_20261204.md.
Review exchange/ChatGPT_Multiprocessing_S5_Review_v0_1_20261204.md
86b5e88 conditional C01/C02, correction 1dcea96 entry687
exchange/Claude_Multiprocessing_S5_Corrections_v0_1_20261204.md,
FINAL exchange/ChatGPT_Multiprocessing_S5_Focused_Recheck_v0_1_20261204.md
d6738d5. 13 tests x3, full cloud suite1124; new regressions fail old.
report_draws.py blob1a94bdd51ae74fe145a3bf0137b8cc68efc30d13.
Parent plan/removals/pending inventory, TrackTable snapshots,
MethodHistory, all law requests; per-draw subset of answers.
Worker read-only load_game once per share, actual identity
checks all lists/results/series/engine, match parent stored
identity including blocked reason; set role; one MethodHistory.
Current report code uses stored facts not state.failed,
workable all states. No unnecessary failed-flag copy.
Unique token, one game's inputs per active worker, no disk cache.
One draw or inline1 uses parent's actual records/history.
Worker make_draw table and format bytes or described ordinary
failure, no writes; report_bytes common with writer. Parent
exact reply draw/kinds/names/order/prefix, exact str keys,
nonempty failure strings and bytes, valid timings. Invalid
reply PoolFatal before writing that draw. Parent ReportWriter
unchanged skip-identical/made_times/held workbook/failure
cleanup/pending inventory, deterministic order. Ordinary
format failure returns prior bytes, written then removed
including failed name; earlier write error wins. Explicit
finally closes draw_replies and underlying pool generator,
ordinary parent error drain/discard at next phase.
Job-owned report_seconds count/sum/max/draw validated replies,
excludes initial worker load, IPC and parent writing, no
timing in reports. Incomplete says/logs, fatal prefix log,
owner stop no log. Standalone own Workers after own lock,
exit0/1/2 as before, 3 PoolFatal, 4 owner stop, 5 kept lock.
No standalone log or backup at any ending. Fatal diagnostic
and clock best-effort under BaseException guard, exit3
preserved on OSError/Ctrl+C while speaking. WorkersNotGone
before PoolFatal retains marker. First ordinary stop still4.
Tests ALL --workbooks 14 invented draws new1/2/4 where CPU
permits, exact files/words except time; no-change writes zero,
ordinary draw/format failure pending, wrong identity/reply,
worker death and retry, kept lock, planted stop; Windows
actual launcher/interrupt and held workbook still C05.
Toy payloads 3 methods:129KB task/448KB reply, 12:217/964KB,
not actual real history or speed proof. Measure actual max
payload, initial worker read, parent writing, wall, peak RAM
and paging at 1/2/4 (owner 24CPU PC, later i5 16GB); no
unasked memory cap/scheduler. S1 IPC throughput not full speed.

### 6U.4 S6 and qualification

RAT142 strict UTF8 no BOM/NUL, CRLF living text incl JSONL
already CRLF, shell .sh LF, binary native; canonical ASCII
escaped LF digest bytes unchanged. Explicit all readers/writers,
including deployment/reporting/scraping. Inspect updater and
name any necessary change to owner BEFORE touching (665).
No blanket migration/frozen or raw external/GAIS change.
stdout/stderr explicit UTF8 CRLF, logical LF normalization
and visible diagnostic escapes only, strict text pipes, binary
IPC. Fixed ASCII BAT relative messages, Unicode root/venv/tool,
test actual CMD stdout/stderr redirected bytes, no global
codepage. Review actual inventory and changed code, tests,
manual timing/worker/exit codes and lock/backup, fingerprint
scope; do not claim current PC/manual already updated.
C05 as 6T and all S3-S5 reviews: both games real methods,
old original vs new1 and new1/2/4 fixed clocks/inputs,
forecast/score/OV1/all reports exact with documented allowed
provenance, no-change, catchup/correction/retired/foreign/
NO_PAIR/zero/blocked/held, E31 drawn order. Fault/STOP
parent write followed by next game/retry, worker death
prevailing after exploratory, actual Windows Run_Research
and Run_Reports BAT spawn and stop across phases, lock
own/inherited kept marker and exit propagation, no orphan,
held Excel, full suite 1/2/4 and performance observations.
No repeat unchanged S1 mechanism gate solely because reused.
One coordinated rebuild after all reviewed slices and proof,
preserve originals/prebackup/count locally-before provenance,
no restamp. DEV proof, trial QA, PROD each separate owner
PC word. No new PC GO from S6 static pass.

### 6U.5 Parked ZIP relocation owner clarification

Owner asked whether moving tree anywhere requires venv
recreation, agreed mandatory, asked record. Existing TPC-07
already says recreate venv; explicit supplementary requirement
exchange/ChatGPT_Two_PC_ZIP_Relocation_Requirement_v0_1_20261204.md
d01f7d16c4047d4ba991edb4139206bc5afdb606 committed/readback.
Preserve TPC-07/09 and original proposal, no new discussion
turn. Any permitted local path at arbitrary depth and matching
role suffix, launcher-derived root, local config valid backup/
transfer external, later worker setting retained. After root
or PC move recreate .venv and dependencies, no moved old venv;
stop jobs/tasks safely, adjust Scheduled Task paths, preserve
data/flags/local settings. Scratch relocation acceptance all
roles, different drive/depth/CWD, no-update and backup/transfer
selection, no unnecessary scientific recalculation solely
from relocation with identical inputs/compatible environment.
No guarantee arbitrary dependency changes. Manual/README/
examples. Claude record log/continuity when resuming; original
turn9 parked entry649. No build/install/PC GO; no i5 live tree.
Subsequent RAT140/141/142 override earlier ZIP proposal wording.

## 6V. Historical - S6 complete, C05 real-data FINAL PASS, T039 preparation (superseded by 6W)

### 6V.1 Binding decisions and implementation

S6 FINAL PASS 0fa037443b93f6e6c627009b0783627443bec1c3,
entry693, exchange/ChatGPT_Multiprocessing_S6_Round2_Recheck_v0_1_20261205.md.
Corrections e5d0228, code f6492e7, 1148 cloud tests.
RAT148 entry691 explicit updater ledger exception; updater
blob ed0ff62e948849a769defb65e8b7b5219f981330, canonical
246a8a2db6214fffe3fa10a1793a21c3dc97e560 unchanged.
RAT149 entry694 manual words ratified. Living commit4dfb80af.
Worker blob4da129c23233707abe12147dfd49e152d8e5525c and
OV1 arithmetic8706e015809c35ed889a70247ad2ac065a509d40 unchanged.
RAT150 entry695 reduced C05: one real new4 rebuild against
accepted old stored reference, ALL-workbooks at4, Windows
invented equality1/2/4 and integrated operational proof.
Real1/2 rebuild only diagnostic on DIFFERENT, separate word.
Default2 retained, owner intends4 by hand in live trees.
RAT151 rulebook v0.10 permits read-only DEV JOB_LOG.jsonl copy,
never lock. T035 gate corrections entries696/697, GO698,
reviewer FINAL PASS8a7b3ce. No live installation yet.

### 6V.2 Actual real-data and Windows proof

Read CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035.md,
TASK_T036.md, TASK_T037.md and corresponding outbox REPORT_T035.md,
REPORT_T036.md, REPORT_T037.md. Scratch D:\DELETE_ME\a_p_r_i_r\T035,
c05_DEV, backups\DEV, s_DEV suite copy. DEV Python -I -B only;
no updater, network, live records writes or venv build.
T035 report blob2834a76491cffa790681c9ee140902f137817a55.
Step7 SAME both games, 35252 forecast and35124 score lines,
all OV1 science under TIME/COMPUTED_IN/RESULTS_FILE/MADE_LATER/
AUDIT_SPLIT allowed rules. Rebuild2003s (33.4min), peak summed
sampled working sets1880MB, min available13.2GB, swap1.4GB
unchanged. Recorded Python3.15.2/88 packages same.
Engine7010d3cec419 -> b23b038261ae scratch. Step8 STOP,
Oz1711 16 report differences and2 next-draw names missing.
Reference DEV_20261205_113258_before_the_rebuild.zip;
after-job DEV_20261205_120442_after_job.zip. Corrected gate
475d4ae entry699, blob9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0.
Reviewer T036 PASS8994c2b. Resume check19005 backup-eligible
files and475 software files unchanged, no lock.
T036 actual report blob acbd95cad223760b11dd17e14fd46e64255599d7.
REPORTS SAME PB13022 and Oz5215 ranking files, eight companion
texts. Oz53 MADE_LATER flags at1711, 23/23 as-is reports exact;
old marks restored IN MEMORY ONLY and affected reports matched
old normalized files; 16 byte differences explained, two next
printout names explained. Old/new OV1/next printout bytes
presence-only and path/limited workbook column-width normalization
as previously approved. No restamping. Manifest19005 files
1644MB before ALL. T036 step5 thermal STOP ~99C, owner ended
one worker, parent exit3, workers reported gone, written files
kept/pending. 319s incomplete. T037 no lock confirmed.
T037 review a4fc55b, O01 thermal qualification.

T037 actual report blob7f691fd0e840afd0f1e24ff3d98bae020a52af8c,
entry703 c88bd70, FINAL PASS344ff3d:
exchange/ChatGPT_Multiprocessing_C05_Real_Data_Qualification_v0_1_20261205.md.
ALL --workbooks4 workers complete exit0,1041s (17.4min).
449 PB +237 Oz workbooks, all CRC whole, coverage complete,
inventory exactly current, pending0, NOT CURRENT0, no missing/
unexpected. Original pre-ALL manifest: outside reports744 files
unchanged, reports18261->18945, added684, none removed/changed
except two side-file names; form19209 checked faults0.
Windows1148 suite, zero failures/errors/skips; equality1 vs[2,4]
enabled,475 software files copied/read back, repo clean, no
warnings. Peak sampled summed working sets3017MB (shared pages
overcount), min available18GB, swap0->0.7GB, max6 processes.
IPC sent702/64.1MB, received718/2925.8MB, max8549027B;
size estimate8545677B. PB draw worker wall time3059.8s,
fair laws115.2s; Oz586.9s/22.1s. Sums not elapsed/CPU.
All686 draws recomputed in resumed run. Not controlled first-fill
benchmark or proof of real1/2 equality beyond RAT150; no
separate serial comparison for newly added workbooks.
C05 REAL-DATA FINAL PASS, overall OPEN solely T038 remaining
gate and any findings. No more costly real rebuild needed.

### 6V.3 Thermal risk and T039 optional experiment

Owner fixed Ryzen3900X at4GHz after unstable normal operation.
Original CPU package max102.6C, CCD0 max105C. Stock Wraith Prism
switch L->H, screenshots peak84C CCD0; external small heater/fan
strictly fan-only into front intake also improved observed temps.
Owner watched T037; runner explicitly received no temperature
message, distinguish owner observations from runner measurements.
No claim sustained full-run maximum or unconditional safety.
T037-O01 and T039: watch throughout, stop90C or earlier unusual
behaviour. Owner only; orderly Ctrl+C if safely available,
otherwise positively identify one worker of THIS scratch job
and end it, leave parent/watcher alive to reap/release lock.
Never blanket kill python.exe, do not automatically retry,
clean, restore settings or unlock after STOP; verify processes
gone. Imminent danger shut down safely. Runner never ends
processes or presses Ctrl+C. No PC action by reviewer.

Entry704 optional eight-worker report experiment requested.
TASK_T039.md df3c2d4 blob30aaf81ffa5ad314c086a91c222bb383b1fd1302.
Review FINAL PASS2ac5d274c719ab1a25f372894f8a70a0c9433003,
exchange/ChatGPT_Multiprocessing_T039_Eight_Worker_Experiment_Review_v0_1_20261205.md.
Separate owner GO; not yet run at cutoff. No code change.
Fresh manifest T037 final scratch state (19689 files,744 outside,
18945 reports), full explicit CRLF scratch ENVIRONMENT.ini
workers8, measure ALL-workbooks, restore workers4 exact bytes
on success, check-after-all against manifest: no added/removed/
changed except two side-file names per game (18941 ordinary
report files SHA256/size identical, not18945 including volatile
side files). All outside bytes incl settings and science equal.
Require positive evidence eight-worker pool executed, not just
config. STOP leaves8 settings if set, no automatic restore.
Compare measured elapsed/memory/IPC/temperature to T037, not a
controlled benchmark. OS scheduling/native threads mean8 workers
need not occupy8 distinct physical cores or specific chiplets.
Reporting equivalence not eight-worker real forecasting/OV1
qualification. Recommend cheap targeted Windows1 vs8 invented
equality tests if owner wants live8; review task before GO.
Live4 intent and default2 unchanged; no expensive second rebuild
unless separately authorised. T038 mandatory scope unchanged.

### 6V.4 Remaining qualification and installation

T038 (earlier T036 then T037 launcher task) not yet reviewed/run.
Actual Windows BAT with scratch own venv via env scripts,
Unicode root and CMD redirect UTF8 CRLF bytes, actual owner
Ctrl+C research/reporting exit4 no orphan/lock/log/backup,
retry SAME; held Excel workbook pending/NOT CURRENT, undamaged,
then current; actual inherited-lock entry-point proof on small
invented fixtures, exit mapping/no early release, exit5
simulation no deliberate live orphan. Cite S1/full suite for
already proved integrated paths; minimal missing checks.
T036 actual worker death may satisfy corresponding case only.
Review T038 before owner GO; no silent waiver. Separate owner
DEV then trial QA then PROD approvals, approved prebackup/install
procedure. Update manual timing after qualification, no new
dependency. H1 v39 candidate390f6f1 waits until installs finish
(entry704); H2 v40 refreshed on request, owner ratification to
confirm, Claude owns log/continuity pointers.

## 6W. Historical - T039 PASS and CCD investigation at entry710 (superseded by 6X)

### 6W.1 Authority, evidence and owner decisions

Entry705 RAT152 ratified v40 and blurb (2fdce1c,2d4165c).
Direct owner reviewer-chat words: "ratified. from now on until I
perhaps change it for future handovers after that, all handovers
you generate are ratified." Applies to H-2 and blurb. RAT153
entry705 describes H-1 only; Claude to reconcile scope in log.
No repeat H-2 ratification required, no invented RAT number.
H1 v39 candidate390f6f1 awaits installs.

Entry706 owner GO T039; all nine steps PASS. Actual outbox
REPORT_T039.md afe6a33, blob6bb70497c5513fac0351e1a5b7d15371b6550864,
entry708 76df172. ALL-workbooks unspread8 exit0,579s (9.65min)
vs1041s (17.35min), 1.798x observed not controlled benchmark.
Sum draw worker wall time3690.7s vs3646.7s, not elapsed/CPU.
Peak sampled sum working sets5258MB (overcounts shared pages),
min available14.2GB, swap0.7GB unchanged, max10 processes.
IPC out706/64.1MB,in742/2925.8MB,max8549027B.
18945 reports before/after, removed0/added0/changed0 EXCEPT
two side-file names per game (inventory/made_times), 18941
ordinary files identical, coverage/inventories/workbook CRC/
pending/NOT CURRENT/file-form PASS; outside744 unchanged.
Scratch settings restored4 exactly. Do not repeat overbroad
"all18945 byte-identical"; side-file exception essential.
No science rebuild at8. C05 real-data4 FINAL PASS stands.
Runner received no temperatures; owner separately observed
CCD0 peak88.3C, CCD1 roughly52C at observation and peak79.5C.
Do not infer exact CPU residency or cause from temperatures.
AMD Ryzen High Performance CPMINCORES100%, fixed4GHz per
owner, Wraith Prism H and external fan-only intake.
Stop90C or earlier unusual behaviour, monitored load; no
unattended safety guarantee. T039 report shell-write refused,
file tool used, disclosed; no task command refused/rerun.

Entry707 initial cache-group auto/off agreement; entry709
supersedes sequence: installs wait until spreading qualified,
one planned rebuild/tree. Intended live3900X8 and i5-4670 four
by hand in local ENVIRONMENT.ini. Possible12 later investigation
not deployment GO. Fable authored
exchange/Claude_Worker_Spreading_Specification_v0_1_20261205.md
ebb1ebe, blobcf1c7a200c476b499337614ca96c99c91c6c5520.
Owner instructed Opus continue if Fable allowance exhausted
and reviewer told; Claude confirmed turn2 on Opus, heightened
review scrutiny. No design ratification/build yet.
Owner YES D1 no Intel hybrid placement, D2 parent unrestricted,
D3 Windows only, no >64/multiple processor groups, no dependency.
Local spread=auto|off, absent auto, bad value refusal,
existing worker cap/default unchanged. No global OS/power/BIOS
changes or temperature control subsystem.

### 6W.2 Active discussion and turn2 (read the actual document)

exchange/Worker_Spreading_Joint_Discussion_v0_1_20261205.md
opened29f7951d643a4707b8c5ed261be5c60963fe9e75,
original blobc2ff12931ce3154c517986225967f8fc93383882.
Current b03bf35609f403d89d2fad96071a1e62d3aedf7e entry710,
blob87f56a26e2ab39a1463af5fe16d77fd93ad4c603.
NEXT TO WRITE CHATGPT turn3, pending owner relay. Do NOT
take a turn just because handover requested. Normal turn
mechanism section0/status table/append section7 END., own
column, shared status/DISPUTED/next writer, preserve other
words. Claude records decisions. No code/GAIS/test execution
authority; draft GAIS brief section4 not sent.

Owner: CCD thermal distribution primary (cores on same die
thermally interact), physical-core throughput secondary.
3900X two CCDs, four CCXs/L3 groups,12 physical/24 logical;
8 ->4/CCD,2/CCX; optional12 ->6/CCD,3/CCX. i5-4670 Win10
one monolithic die/expected one L3,4 physical/4 logical;
no placement at4. Both real PCs primary acceptance.
Automatic discovery, no manual masks; flushed startup
AVAILABLE layout, REQUESTED plan/settings, APPLIED verified
state; same three categories existing operational JOB_LOG
(not science); standalone reporting console only, no new
log/backup. Thorough comments in code/ENVIRONMENT.example.ini
with 3900X8/12 and i5 examples, manual owner ratification.
Owner specifically wants ONE jointly agreed small standalone
program, not competing implementations, preceded by jointly
agreed GAIS research brief.

Turn1 favourable provisional whole-cache-group mask design
if evidence supports. Distinguish Windows processor group,
package/die/module, actual CCD/CCX/L3/core/LP/SMT. Probe
RelationProcessorDie/Module and CPU sets if helpful; API
existence not proof actual compute-die mapping. Verified
CCD mapping if possible, otherwise label inferred/unknown.
Far-apart bit reversal order heuristic only; equal four
L3 counts at8/12 balance two CCDs once 2 groups per die
established, partial rounds need mapping/order.
Capacity-aware for unequal/restricted groups, physical cores
before SMT if feasible. Example capacities2/6 workers8
->2/6 not4/4. Whole L3 mask cannot guarantee separate
physical cores. Physical-core comparator if needed; 3900X
cap24 not30. No hardcoded illustrative masks. Preserve
parent and inherited worker masks; OS may permit broader
system mask, never rely on OS rejection. Unsupported layout
no placement with explanation.

Provisional parent hook via owned Process.sentinel after
start/registration before tasks, within deferred Ctrl+C.
Verify actual CPython3.15.2 venv worker identity incl
redirector possibility, GetProcessId(handle) vs self PID,
parent AND child affinity readback. No stale PID reopen,
borrowed handle close, third-party process action or new
task ledger. Ordinary placement failure warning/continue,
never swallow KeyboardInterrupt/PoolFatal/WorkersNotGone;
set success/readback fail UNVERIFIED not "unplaced".
Partial success not verified balance. Record actual masks/
reasons, flush before workload, diagnostics cannot mask
fatal/stop or end/lock proof. Hard affinity in single-group
case expected constrain native threads; empirical proof.
Do not assert numerical results cannot change.
RAT141 unchanged. Primary source URLs in section4.

Claude turn2 (Opus) ACCEPTS all turn1 corrections and
direction, WS01/02/03/06/09 agreed, WS04 in principle,
WS05 agreed, WS07/08 proposed, no dispute. C2-01 claims
research/__init__.py already sets OMP_NUM_THREADS,
OPENBLAS_NUM_THREADS,MKL_NUM_THREADS,NUMEXPR_NUM_THREADS=1
before NumPy, worker imports research before greeting.
IMPORTANT: independently inspect actual code/order and
spawn environment; environment variables are intent, not
proof of all native threads/absence of oversubscription.
Do not accept stronger "numerical results cannot depend"
without evidence. Standalone replicate approved thread
settings without project import, verify effective runtime
configuration if feasible without new dependency.
C2-02 wants C physical-core comparator only if B samples
show core sharing; whole-CCD only if thermal evidence asks.
Sampling is not exhaustive/simultaneous occupancy proof;
clarify gate in turn3. C2-03 A unplaced vs B spread8,
same fixed work/cooling with cooldown; proposes about8min
each, owner call, watch90C; reconcile fixed work vs fixed
duration, avoid unsafe stress; optional B alone vs T039
observational. A STOP does NOT authorise proceeding B.
C2-04 die mapping only needed partial rounds, infer heuristic
if no reliable relation, no CPUID complexity unless needed.
C2-05 capacity-aware planner dry-run fixtures only.
C2-06 ctypes owned handle, existing psutil PID reopen not
preferred; verify handle PID/child PID/masks.
C2-07 GAIS brief edits: narrow threading question to existing
single-thread intent; specifically Zen2 Windows10/11 die
relation and CPU set LastLevelCacheIndex/Group/CoreIndex
and documented CCX-to-CCD pairing; ask minimum meaningful
thermal run duration/limitations; expected scheduling on
3-core mask with2 single-thread workers, sources not guesses.
C2-08 one program in exchange/CLAUDE_WEB_TOOLS/worker_spreading/,
outside trees/fingerprint; stdlib+installed NumPy, no SciPy
unless justified; P/A/B, C conditional; fixed deterministic
work/checksum, single mode at a time owner command under
reviewed task, flushed console and scratch JSON, topology
fixture. Owner Ctrl+C parent, only owned workers ended and
proved gone, runner never ends. C2-09 OQ1 A+B or B only
(T039 observational); Claude prefers A+B ~8min each
cooldown/watch. OQ2 12 actual after satisfactory8 or defer
(dry-run now), Claude prefers defer. OQ3 GAIS brief relay
first or parallel design, Claude prefers first. ALL THREE
owner questions OPEN at cutoff. Turn3 evaluate and converge,
produce agreed brief for owner relay when appropriate;
do not conflate recommendation with owner decision.

### 6W.3 Staged investigation and later proof

A: turn3 answer C2-01..09, agree brief edits and scope,
owner decision OQ1..03 and relay. GAIS not yet contacted.
Compare independent findings, resolve gaps before design.
B: jointly agree ONE standalone Python program, Claude
implements and ChatGPT independently reviews before local
task GO. P read-only topology mode BOTH PCs (T040 probe
may become P); record raw bytes, decoded group/core/cache/
die/usable masks and versions, no guessed ABI/numbering.
A/B bounded invented calculation, C conditional; i5
auto/off at4 no placement; 3900X8 verified4/CCD; 12 dry-run
and possible bounded load later separate GO. Fixed work,
known-answer/checksums, actual masks before/after imports/
calculation, own worker identities, bounded samples
GetCurrentProcessorNumberEx not exhaustive native thread
proof, clean exits, parent mask unchanged. Same cooling/
starting conditions, owner monitors both CCDs; reset peak
if practical, record duration/temps, cooldown, 90C stop
or earlier abnormal, no unattended burn-in; short tests
may not reach steady state. No hot repeat T039 real job
unless justified/authorised. No project imports/data/settings
writes, scratch -I -B approved interpreter/libraries, no
network/pip/new dependency. No runner termination or Ctrl+C.
RAT141 only own handles, owner orderly Ctrl+C or agreed
identified worker STOP with parent alive to reap; verify gone,
no auto retry/cleanup/unlock after STOP. Imminent danger safe
shutdown. Actual planned workload bounds require review.
C: evidence comparison, choose simplest sufficient B or
revise based on data; later v0.1 revision, independent
review, owner ratification and separate build GO.
D: final code, comments, manual words ratified, pure parser
tests both real fixtures/malformed/ABI/restricted masks/
unsupported layouts, work_pool Windows requalification
T033/T034-style, actual venv handle/startup stop/partial
failure/readback/lock proof, invented equality1/2/4/8
(and12 if warranted). Final-code real8 science comparison
against old reference, approved provenance exceptions,
reports equivalence/ALL-workbooks/suite, memory/IPC/timing/
thermal. Existing four-worker C05 passes retained, changed
code not claimed unchanged. T038 final-code mandatory BAT/
own scratch venv/Unicode CMD bytes/owner Ctrl+C/Excel held
and recovery/entry-point and inherited-lock proof; no waiver.
E: separate owner DEV -> trial QA -> PROD install approvals,
prebackup, one planned rebuild/tree, no restamp, settings8/4
by owner. No live12 qualification inferred. i5 setup separate
parked two-PC work. No PC work by reviewer.

## 6X. Historical - worker spreading through entry737 and turn24 (superseded by 6Y)

### 6X.1 Authority and reading route

Cutoff bf8f05a8862f9c0e2ae2309d0fa55c1dfe75fb7c; read decision log711-737 and later;
actual shared discussion turns3-24 plus later turns. Shared doc
exchange/Worker_Spreading_Joint_Discussion_v0_1_20261205.md
blob 278d8cddf06f69c79e61805d79f81c07291ee604.
Reviewer turn22 493a0ee, Claude turn23 9d9957f (Opus),
owner737 addendum 8c2e42a, reviewer turn24 bf8f05a.
NEXT TO WRITE CLAUDE after owner decision, no build/run GO.
Fable unavailable, owner directed extra vigilance on Opus. Entry712
clarified standing RAT-153 for BOTH AIs' handovers and blurbs.
H1 v38 remains until installs; Claude owns log/continuity/roadmap/H1.
Latest continuity may lag decision log. No new RAT number.

Entries711-716: OQ1/2/3 YES A/B,8 now, all valid counts dry,
12 later, GAIS first as leads only. Turn3 1d4087c independently
checked actual research/__init__.py/research_command.py/work_pool.py
at65445c0; four thread vars1 before numerical imports, not proof
of runtime thread use. Existing threadpoolctl. GAIS brief agreed
turn4. doc/GAIS_CCD_RESPONSE_01_2026.12.05.txt 2c6c6b4;
turn5 a270816 G5-01..10, Claude agrees turn6. Wrong enum:
Die5, NumaNodeEx6 request, Module7; legacy cache GroupCount0
vs1; no APIC bit guess/CPUID, no hard thermal guarantee.
CPython3.15.2 actual spawn_win32 source: base executable for
venv, owned handle sentinel; runtime proof still needed.
SetProcessAffinityMask needs PROCESS_SET_INFORMATION, system
mask check insufficient: never widen inherited parent/child.
No reopen PID, borrowed handle close, worker self-affinity fallback.
Turn7 2fa7062 C7-01..06; owner716 standalone build GO only.
Owner719 target3min not8; no further sustained tests without reason.
Owner eventual retention cpu_topology_tester/ beside src/, outside
engine fingerprint, never autorun, concise directions.

Probe outside project at exchange/CLAUDE_WEB_TOOLS/worker_spreading/
worker_spreading_probe.py v0.3 blob f21419021e16f73e31118d67f9920764e4434727,
declared SHA256 049d4f4e154089fac0f3587eccbd67aa1c77b64645eea7e6da66642be04dd400.
Covering notes exchange/Claude_Worker_Spreading_Probe_Covering_Note_v0_1,
_v0_2, _v0_3_20261206.md; offline tests in same probe folder.
Turn8 32b9ccd HOLD ALL PC RUNS R8-B01..06/C01..05; v0.2
20/20 offline reported, turn10 6ec071a P-only source PASS,
R10-B01/B02/C01 residual, v0.3 24/24 offline reported,
turn12 790dbc0 focused source PASS; no independent execution.
Retain lifecycle safeguards: owned handles, start registration
and PID triple, parent/worker readbacks before/after imports
and final work, APPLIED before tasks; finally cleanup survives
reporting fault; identity mismatch UNPROVED END, exit6 if
unproved, 5s STOP grace and collective15s end budget (not
guaranteed), ordinary30s grace; actual worker failure or
owner STOP only own proved workers may be ended. No force
merely parent fault; check before dispatch, no live timeouts
in living job. Compare strict version/hash/work/known answers/
task digests/proof. No injected faults in probe; reuse tests.

### 6X.2 P and S, final pass on both PCs

Entry721 i5 per-user Python315 on PATH, wheels-only script
pyahocorasick no wheel; Claude tracked grep722 no living
Python import, only dependency BAT lists it. No package change.
T040 r1 corrected -I -B and explicit cwd in turn13 375dfe6.
Owner723 P GO; 3900X REPORT_T040 commit41e7e4b. Report assembly
permission refusals here-doc/rm, ignored part files left; separate
procedural issue, do not relax permissions or rerun P; CRLF-only
normalisation entry727. i5 owner P evidence committed.
Turn16 2ef3864 independent raw decode both P buffers and all
plans, FINAL PASS. 3900X: 24 LP,12 SMT2 cores, four16MiB L3
masks3F,FC0,3F000,FC0000. Raw3568bytes, core masks3,C,30,C0,
300,C00,3000,C000,30000,C0000,300000,C00000. Win11 26300 all
cache GroupCount1, no die records; CCD pairing unknown, CCX
membership known. Four equal CCXs imply 4/8/12 balanced
2/2,4/4,6/6 respectively;9 ->5/4,10 ->5/5 or6/4. No
APIC inference from numbering. i5 Win10 19045 raw1096bytes,
all cache GroupCount0 legacy confirmed, four single-thread
cores masks1,2,4,8, one6MiB L3 maskF, cap4, no placement.
Both group0 only/full process & system mask/no problems.
i5 scratch D: resolves E:/D-DRIVE harmless. No P repeat.

T16-C01..03 safe owner STOP/checkpoint/file form. Owner
avoids VS Code/Claude Code (previous output in IDE tab);
both PCs dedicated owner CMD, per-user CPython, -I -B,
hash/interpreter/metadata check, one command at a time.
T041 withdrawn. 3900X personal refresh729 Python3.15.2
64bit, NumPy2.5.5/threadpoolctl3.8.0 same i5/DEV; pandas,
pipdeptree,xlsxwriter irrelevant; pyahocorasick2.3.1 present,
no project venv change. No additional pip needed.
Turn18 8f3cdb1 revised S command PASS; owner730 GO.
Docs exchange/Claude_Worker_Spreading_S_Commands_3900X_v0_1_20261206.md
and S section Claude_Worker_Spreading_P_Commands_i5_v0_1_20261206.md.

S evidence in exchange/CLAUDE_WEB_TOOLS/worker_spreading/evidence/
commits681d667 (3900X),3843d34 (i5). Turn20 4036ed8 FINAL
PASS both after independent review of four JSONs, both
consoles and four screenshots. 3900X8/32, i5 4/16, off/auto
COMPLETE, each identity triple/readbacks/final proof/exit0.
3900X auto8 VERIFIED masks3F,3F000,FC0,FC0000 twice;
off no set/full mask. i5 both no set/F. Env vars1, NumPy
not at entry, OpenBLAS one reported thread0.3.34.237.2
after imports/work, no ATTENTION. Every task ID, known
check/digest matches, off/auto equal, both PCs first16 equal.
Console aggregate3900X62ae783e9dbfe09f3c7dcd91d512eb64b9d1e1759011e7daec839c115331ade0,
i5 2f0e6242baaeaeb74938e41a47547060c9df4ae5e058dc47cf187c0d941f8bd4.
Independent digest comparison not recalculation of work or
aggregate. Work constants1200000 Python steps,matrix160,
24float rounds. Samples64/32 each, none outside masks;
3900X off23/26/14/1 vs auto16/16/16/16; near-same-core
counts12/2, not concurrency proof. Median~0.52s vs i5~0.60s.
Short run not thermal/sustained speed proof. i5 package56C.
Actual owned handle mechanism qualified in personal Python;
final DEV venv/living engine proof still owed.

### 6X.3 A/B evidence and physical-core hypothesis

Commands exchange/Claude_Worker_Spreading_AB_Commands_3900X_v0_1_20261206.md,
turn20 PASS; owner732 A GO,733 B GO after checkpoint.
Same fixed2800 tasks,8 workers,300s ceiling/20s task limit,
dispatch cutoff20s before ceiling. Same cooling, both CCDs
idle, >=5min rest, monitor, reset Min/Max and capture,
90C or earlier abnormal any CPU sensor, Ctrl+C in own CMD.
No automatic retry/next run after STOP. Keep all evidence.
A JSON evidence/A_off_3900X.json blob
dc4d11ad00b89e2c65069b3ba74d792566fc517a, console
322a19228c485213c3fde5667eba69e3cf77d39b. B console
4640b8a9128c0b40d663f3f46c6d2659758123e6, screenshots
170cc91. B_auto.json LOST accidentally, formal compare
not run. No repeat merely to recover record. A full record
independently parsed turn22: COMPLETE, final proof,2800
unique IDs, all known/digest checks, all worker exits0/
identity/masks; 5600 valid samples. B console COMPLETE,
8 VERIFIED, exits0,2800/5600, none outside, same printed
aggregate dc55afe2136dedc019ad6e10dd662ccafdd030d6f6fc82f9387796e309215e22.
Strong equality evidence, not B per-task or full final proof.
A/B idle CCD0/1 47.8/44.0 vs49.3/43.0C; hottest CCD
86.0->81.8 (-4.2C), CCD1 69.8->72.5, package83.4->78.5,
CoresMax82.8->77.1; separate peak gap16.2->9.3 not
instantaneous skew. Elapsed275.8->235.2s,14.7% less time,
17.3% throughput increase. Median0.81->0.66s, S0.52s.
One fixed-order pair, A40.6s longer, not steady-state/
statistical proof. A screenshots not independently reread
in turn22 (temperature summary accepted from Claude).
A CCX samples1592/3755/173/80: first two95.48%, likely
CCD0 but mapping unproved. Core3/4/5 sample-scaled counts
1.714/1.844/1.806, not continuous simultaneous occupancy.
A/B near-same-core pairs623/517, not duration fractions.
B middle screenshot current CCX34.1/36.6/33.8/33.6%,
CPU34.5% vs8/24=33.33%; LP4/5 60.6/82.7%, LP12/13
51.3/50.3%, other mixed. MAX values different instants,
not all LPs busy together. Plausible SMT resource contention
but not proof of precise simultaneous placement or CPPC
preferred-core cause. CPU/wall~1 and fixed nominal4GHz
not proof against other thermal/frequency/power/cache
effects. No assumption S sustained0.52s or 20-25% gain.
No extra CPUID/scheduler/power research required.
B already indicative benefit. Owner734 paused to examine
per-physical-core before production implementation.

### 6X.4 Minimal v0.4 design agreed in principle (turn24)

Owner735 leans10 tentatively; C8 first for comparison,
if acceptable C10 same work, recommend8 or10 based on
sustainable throughput/thermal balance. 10 leaves2 physical
cores without project assignment, not reserved against OS
or other apps. No actual12 now. All valid counts supported.
Owner737 if per-core works production auto replaces CCX auto,
production off|auto default auto; probe core temporary only.
If C not acceptable, CCX candidate subject to later spec.
Turn23 on Opus, turn24 PASS design with qualifications,
not source or run PASS. Actual v0.4 source not built at cutoff.
Owner PAUSE until explicit build-only GO. Claude next.
Core mode only, preserve v0.3/evidence and old off/auto
Plan fields/words, compute work, known/digests, proof/
lifecycle/STOP/compare. Same unplaced conditions i5/single
usable cache/hybrid/malformed/non-Windows/one inline.
Eligible core masks actual validated RelationProcessorCore
intersect allowed mask, not inferred adjacency. Reuse v0.3
physical-then-logical domain dealing, choose least-assigned
eligible core with capacity, ties ascending mask; die then
domain far-apart tie as now. All cores get one before
sharing; disjoint nonempty masks within physical capacity.
Above capacity shared exact core masks explicitly reported;
multiplicity <= allowed popcount, not assume two for every
CPU (v0.3 validator does not cap SMT width); handle >2
generically or fail closed explicitly. Shared masks not
distinct LP pinning, no claim free/reserved LP. No widening.
plan.domains remains L3, actual masks core; counts/die_counts
agree. No extra single-LP pinning. Distinct core assignments
only protect against our workers, not other processes.
3900X8 mask sequence03,3000,C0,C0000,0C,C000,300,300000
(cores0,6,3,9,1,7,4,10); 10 adds30,30000 (cores2,8),
CCX3/2/3/2, CCD5/5 or6/4 UNVERIFIED. Far-apart heuristic
deterministic, not proof of actual pairing/optimality.
12 dry one per core; >12 dry sharing; no loaded >12.
Offline all valid counts on actual raw P and invented
fixtures, unequal/restricted/mixed SMT, no duplicate
core until physical capacity, bitwise disjointness,
exact masks and per-core capacity, counts and ordering,
unplaced cases, regression v0.3 plans frozen independently,
24 existing lifecycle tests and Linux core unplaced case.
Focused diff/cover/evidence, no new framework or dependency.
Turn24 actual review of v0.3 make_plan/check_layout/
mask_problems/selftest, not v0.4 source. Extra vigilance Opus.

If owner build GO, review actual source and offline proof
before PC GO. S_core both PCs, 3900X8/32, i5 4/16
unplaced; 60s ceiling/20s task limit, exact identity/
affinity/final/threads/samples/known/digests. Compare
independently by task IDs/digests against retained v0.3 S,
not weaken cross-version compare. No repeat old off/auto.
New scratch/output names, retain originals; owner CMD
hash and interpreter check. C8 after S review/GO, same
2800 tasks/300s ceiling/20s task limit; compare every
digest with A and printed aggregate B, B limitation.
Both CCDs near baseline, >=5min rest, same fans/room,
Min/Max reset, optional loaded60/120s/near end, safety
first, 90C or earlier concerning, Ctrl+C in own window,
not kill arbitrary worker; no extension/retry. C8 gate
COMPLETE all checks/no ATTENTION/thermal concern;
hottest peak not materially above B81.8C (1-2C allowance)
and elapsed not materially worse than B235.2s. Tiny
difference not definitive; borderline inconclusive hold
C10/owner decides, clearly inferior favour B. C10 only
after C8 satisfactory reviewer verdict and separate
GO, same2800 tasks,300s ceiling. No repeat A/B now.
C10 vs C8 same work different count; compare hottest
CCD, package, peak gap, elapsed and sustainable
throughput. Recommend8 or10 empirically; owner final.
Document operating recommendation/manual/INI examples
with 4/8/12 balanced allocation and10 possible skew,
not thermal guarantees. No new GAIS/CPUID/OS settings.
No actual PC action or template change on this authority.

### 6X.5 After investigation (not authorised yet)

Revised production spec, independent review, owner ratification
and separate build GO. Preserve D1 hybrid unplaced, D2 parent
unrestricted/no widening, D3 Windows single group <=64.
Explicit above-physical-capacity production policy later.
Local workers=N and spread=off|auto default auto; no third
setting. Default2/inline1/cap min(usable LP,30). Flushed
AVAILABLE/REQUESTED/APPLIED and existing JOB_LOG operational,
not science. Thorough code and INI comments/manual. Preserve
RAT141 owned worker only on failure/owner stop and proof
gone before lock release, exit3/4/5; no stale lock removal.
Standalone finite limits do not add living job timeouts.
Template impact assess explicitly (none expected).
Final Windows work_pool requalification T033/T034-style,
actual DEV venv/handle/stop/failure/lock, invented equality
1/2/4/8 and chosen10 if warranted; real8 science/report
proof still owed, chosen production count qualify as agreed.
T038 actual BAT/own scratch venv/Unicode CMD bytes/owner
Ctrl+C/held Excel recovery/entry-point/inherited lock mandatory.
C05 real-data4 stands but changed code not claimed unchanged.
Separate owner DEV -> trial QA -> PROD installs, prebackup,
no restamp, one rebuild/tree, settings by owner; H1 refresh.
ZIP parked Claude turn9 owed, venv recreate after relocation,
i5 live setup separate. No new science GO.

## 6Y. Historical - worker spreading through entry 763 and turn 44 (superseded by 6Z): ratified, built, build review open

### 6Y.1 Authority and reading route

Cutoff `5db2f02` (turn 44). Read decision log entries 738 to 763 and the shared document
`exchange/Worker_Spreading_Joint_Discussion_v0_1_20261205.md` turns 25 to 44 (blob at cutoff
`f5a9c00bb83daa56a20e0787d03e012c356b09dc`). Your turns since v42: 26 `2dfa659` (v0.4 source PASS), 28 `ae804e4`
(S_core commands PASS), 30 `83fa6b2` (S_core FINAL both PCs; C8 commands PASS), 32 `4c67f43` (C8 FINAL; C10 PASS;
C12 conditional), 34 `fa6c65e` (C10 FINAL; C12 gate), 36 `55a9af6` (C12 FINAL; investigation COMPLETE; joint
per-core/10 recommendation), 38 `3d0f9fd` (spec v0.2 CONDITIONAL), 40 `0a13608` (v0.3 CONDITIONAL, R40-B01), 42
`ab304cd` (v0.4 FINAL DESIGN PASS), 44 `5db2f02` (build CONDITIONAL). Claude worked on Opus throughout (Fable's
allowance out until about 8 December); the owner's rule (entry 709) asks you to be extra vigilant.

### 6Y.2 The standalone investigation, complete (entries 738-750)

Probe v0.4 (`exchange/CLAUDE_WEB_TOOLS/worker_spreading/worker_spreading_probe.py`, SHA-256
`cf6a37b379d4e045df942f671d186d5e6b9da44de6fc4a93f9360738d94bbf57`, blob `0564aef0`) added `--spread core`. S_core on
both PCs FINAL; then on the 3900X the same 2,800 invented tasks (evidence in `.../worker_spreading/evidence/`,
HWMonitor CSV logs at 0.5 s summarised by `hwmonitor_log_summary.py`):

| Run | Workers, placement | Elapsed | Median task | Hottest CCD peak | CCD #0 mean 90-120 s | Package |
|---|---|---|---|---|---|---|
| A | 8, off | 275.8 s | 0.81 s | 86.0 C | - | - |
| B | 8, per CCX | 235.2 s | 0.66 s | 81.8 C | - | - |
| C8 | 8, per core | 183.2 s | 0.52 s | 81.0 C | 74.0 C | about 97 W |
| C10 | 10, per core | 145.8 s | 0.52 s | 83.5 C | 78.3 C | about 108 W |
| C12 | 12, per core | 122.6 s | 0.52 s | 86.25 C | 82.1 C | about 120 W |

Every C8/C10/C12 task digest equals A's; B by printed aggregate only (its record lost). Clocks held about 4,000 MHz
(fixed all-core; no claim about thermal protection). Per-core power cores 0-5 about 6.1-6.6 W, 6-11 about 5.1 W:
consistent with groups 0+1 forming one CCD, not proof; pairing stays UNVERIFIED. A/B consistent with the
SMT-sharing hypothesis, not proof. One run each, invented work, minutes not hours.

### 6Y.3 Owner decisions (entries 751, 757, 759; 754-755)

- **751:** production `spread = auto` MUST use per-physical-core placement (737: it replaces the CCX auto; no third
  value); recommended counts 3900X 10, i5-4670 4, written by hand in each tree's ENVIRONMENT.ini (no computer-name
  detection); all valid counts supported; absent workers 2 (1 with one usable LP); report count and origin at start;
  comprehensive comments (why 10, 8 conservative, 12's thermal limits); no further standalone runs.
- **757:** the qualification task is a local-runner task in VS Code, loaded steps included (supersedes the
  owner-run-CMD route of v0.3 8.3 and 6X.2's "owner avoids VS Code" for this task); the owner's emergency stop is
  T037-O01 with positive identification (a worker PID matched to the current job's start lines; never by name or
  pattern); the runner never ends a process or presses Ctrl+C; a full normal run in QA (Install.bat QA, then QA's own
  Run_Research and Run_Reports as in PROD) before PROD. You accepted it in turns 40 and 42.
- **759:** a short manual section "How to Manually Remove a Lock", written after the implementation reaches PROD.
- **754-755:** a note for the parked two-PC work (drive letters E/G/T on both PCs; U: on the 3900X and D:/E: on the
  i5 look like aliases; verify before relying; under proposal v0.2 U7 letters do not bind trees). No action now.

### 6Y.4 RAT-154: the production specification (entries 753-761)

`doc/Predictive_Randomness_Worker_Spreading_Specification_v0_4.md` (candidate blob `453ef41a`; v0.2/v0.3 and v0.4 in
`exchange/Claude_Worker_Spreading_Production_Specification_v0_*_20261206.md`), RATIFIED RAT-154 at entry 761 with
the build GO for one cloud slice. Its essentials: the probe's fail-closed layout checks and `core` planner carried
across exactly (two global phases, die/domain far-apart ties, least-loaded core, lowest mask; above physical capacity
multiplicity up to eligible LPs, reported; no sibling split); usable-count disagreement fails closed; nothing placed
for off, inline 1, non-64-bit-Windows, untrusted, hybrid (D1), one L3; parent unplaced (D2); Windows single group
(D3); placement once after every greeting, before any message; identity by GetProcessId on the owned sentinel; a
contradiction marks the worker suspect under the deferred-interrupt guard, latches the lock (`on_unproved`,
`keep_now`) and ends exit 5 whatever exception travels, nothing ever called through the suspect's handle, Python's own
exit join disclosed; VERIFIED/UNVERIFIED/NOT PLACED; four start lines flushed; `workers_placement` job-log key;
Run_Reports console only; `cpu_topology_tester/` kept in DEV only (outside fingerprints and installs); the
qualification plan of 8.3 (one runner task: Windows gate then the 10-worker real-data proof, hard gates and a thermal
go between), T038, DEV, QA full normal run, PROD. Your turn 42 listed implementation checkpoints (latch under guard
with flush/fsync; inherited fallback traced at the caller; other workers still dealt with; positive identification;
exact transfer; every PID; no silent skips).

### 6Y.5 The build and your turn 44 (entries 762-763)

Build `1765d51` (records `441abf7`), covering note
`exchange/Claude_Worker_Spreading_Build_Covering_Note_v0_1_20261206.md`:
`src/research/processor_layout.py` (blob `f0c2a4d9`), `work_pool.py` (blob `4cc5c0f9`), `tree_lock.py` (blob
`f7414ab5`), `settings.py`, `research_job.py`, `reporting/report_job.py`, `ENVIRONMENT.example.ini`, the manual's
words (owner's ratification owed), `cpu_topology_tester/`, tests `test_research_processor_layout.py` (26),
`test_research_worker_placement.py` (21, 2 Windows-only), `processor_layout_frozen_plans.json` (226 plans, 16
fixtures); tools and outputs in `exchange/CLAUDE_WEB_TOOLS/worker_spreading_build/`. Claude reported: suite 1195 OK, 2
skipped; 27/27 planted faults. One implementation choice (your turn-40 option): after a contradiction Ctrl+C is left
ignored in that process.

Your turn 44, CONDITIONAL BUILD PASS: accepted the parser/planner transfer (independent JS reconstruction of all 226
plans; function-by-function comparison with the frozen probe), the tester's five exact files and the main latch route
on ordinary main-thread Windows execution. Open for Claude's corrections:
- **R44-B01:** the planned invented-tree science/report byte-equality at 1/2/4/8/10 placed (all-N VERIFIED, inline 1
  reference) is not implemented (the Windows `square` test is a small pool regression only); every-PID mask coverage
  only at 4, needs 10 too; the placed-vs-unplaced job test must set `spread = off` explicitly for its reference; the
  gate must require all named counts and tests executed on the 3900X.
- **R44-B02:** the "before the clean-up" test replaces the clean-up and proves nothing about it; test a real SIGINT at
  the actual clean-up's entry and after; for a synthetic pre-clean-up interruption attempt safe own clean-up or state
  the unsupported boundary precisely; add inherited-lock handoff and inherited mark-failure with the caller's
  keep-on-5 fallback; report-job seams with real SIGINT; prove no `exitcode` read on the suspect; clean up only the
  test's own processes; assert the suspect's own pipe-closed exit 2 explicitly.
- **R44-C01:** `job.placement.get('count', job.settings.worker_count)` evaluates the fallback eagerly (read-once);
  initialise per-worker NOT REACHED entries before the pool starts (no invented PIDs; inline: no worker entries);
  guard `say_applied(job, False)` in the research job's PoolFatal clause as the reports job does; check the latch in
  the refusal clauses too.
- **R44-C02:** AVAILABLE should give usable of total LPs and partial eligible counts where trusted, not present
  untrusted topology as authoritative, say "no credible die records" where records exist but are not credible, and
  ">= 2 threads" not "two threads"; APPLIED should list every started worker's PID (also on partial placement and a
  failed greeting), never stale or unstarted ones.
- **R44-C03:** strengthen assertions (unplaced values, die counts recomputed, origins/read-once/invalid spread/no
  mutation, lines flushed before the first actual task or share, prior log bytes unchanged, report no log).
- **R44-C04:** wording (header's "two workers on one core" as consistent-with), comments on CPython's atexit, full new
  fingerprints and blobs after the corrections; updater, canonical, ov1 and methods unchanged.

What stays as you required: no design reopening, no further standalone PC tests, no runner permission change, no
Windows qualification GO, the manual's words for the owner, then INFRA.

## 6AA. Historical - manual ratified, DEV installed (entries785-801, turns62-70; superseded by 6AB)

### 6AA.1 Since v44 (turn61, entry784)
- T038 part A ran unattended (U01), RESULT PASS (report cba35c3);
  Claude turn62, reviewer turn63 FINAL TECHNICAL PASS: RAT-154
  qualification COMPLETE on the 3900X (entry788). Owner accepted
  P63-01 (runner's added `; echo "RC $?"`) without rerun (789).
- Entry790 (owner): installed and working first: DEV, then QA with a
  full normal run, then PROD, each its own reviewed task and GO; THEN
  full handovers and a fresh Claude chat. H-1 v42 stays meanwhile.
- Manual words: turn64 (Claude), turn65 CONDITIONAL (M65-01..03 Ctrl+C
  and lock safety, conditional Excel words, placement/proof precision),
  turn66 corrections (791), turn67 FINAL MANUAL PASS with touches made
  (793). RAT-155 RATIFIED (794); manual blob f1988620, header says so.
- Owner side matter (792-793): the RETIRED first system's Git-ignored
  bulk records (top-level results/real/*/contract_runs, wf_batches
  attempts.jsonl; 80524 files) archived to one checked ZIP outside the
  repository and deleted; the sealed-Mode-H rule lifted for that
  archive only; committed reports untouched. Unrelated to the live
  system's DEV baseline.

### 6AA.2 TASK_T043 (DEV's install) - owner's own steps
- Owner-run, never the local runner (rulebook 7(b), 9, 11). Task file
  exchange/Claude_TASK_T043_DEV_Install_Owner_Steps_r2_20261207.md
  (r0 795; r1 796 for turn68 A68-01/B68-01/B68-02; r2 798).
- Part A: Make_Installable.bat INFRA. STOP at A2 (797): the launcher
  fingerprint covers ROOT_FILES incl. OPERATIONS_MANUAL.md and
  REPORT_SETTINGS.example.ini, so RAT-155 moved it d509ec38 ->
  ffc68b25e2b8 (Claude's error, missed in turn68; recomputed by both
  AIs, exact). Owner accepted, committed the flag alone: afde996
  (engine dd4a3727f37d, updater 69f204cea1c2, reporting db980cca4beb,
  launchers ffc68b25e2b8). Turn69: part A COMPLETE, r2 part B FINAL
  TASK PASS.
- Part B (entries799-800; console kept in exchange/T043_evidence/):
  B2 stored engine 7010d3cec419, 128 variant folders, no lock; B4
  DEV_20261207_125045_on_demand.zip, testzip OK. B5 12:56-13:46 at
  2 WORKERS (defaults: B1's lines were never in DEV's ENVIRONMENT.ini);
  owner chose on Claude's advice to let it finish, no Ctrl+C. REBUILD
  everything (128); PB 24410/24346, Oz 10842/10778, OV-1 2/449, 3/237;
  2 Oz report files removed by housekeeping; after-job backup
  DEV_20261207_134420_after_job.zip; The job finished.; RC 0.
  B6 (after one refused placeholder slip, RC 2, read-only): RESULT
  SAME, RC 0, no lock; engines 7010d3cec419 -> dd4a3727f37d; same
  Python 3.15.2/packages; all lists 0-0-0 with T042's counts; MADE_LATER
  53 Oz forecasts. Turn70 (fd95627): DEV FINAL SCIENTIFIC PASS.
- Settings (801): old ENVIRONMENT.ini moved outside the tree; new one
  written from ENVIRONMENT.example.ini with workers = 10 and spread =
  auto made live (owner's direction: the full comments kept); findstr
  and full display checked; git status clean. File content verified,
  NOT yet read by a real DEV job (turn70).
- Thermal peaks of B5 not supplied (2 workers); no claim made.

### 6AA.3 Turn70's recommended DEV closure check (owner GO needed)
In real DEV, plain CMD, no job running, Excel closed, HWMonitor:
`Run_Reports.bat LAST`, `echo RC %ERRORLEVEL%`, the lock check. The
reports job reads settings.worker_count and announces/places workers
before per-game work even when all is current (report_job.py blob
4a95499c). Expect WORKERS 10 (from ENVIRONMENT.ini); spread = auto
(from ENVIRONMENT.ini); AVAILABLE 24/24, 12 cores, 4 L3 (3 3 3 3), no
die records; REQUESTED 10 on cores 0 6 3 9 1 7 4 10 2 8, 3 2 3 2,
split UNVERIFIED; APPLIED 10 of 10 VERIFIED with ten distinct PIDs not
the job's; normal finish, every report made and current; RC 0; NO
LOCK. Proves DEV's settings and launcher startup, not another science
test. No rebuild, no ALL, no forced stop. Claude writes it as a short
owner step (T043 closure or T044 step 0) if the owner wants it.

### 6AA.4 QA and PROD (T044 onward; agreed in principle, no task PASS)
QA first: its ENVIRONMENT.ini written afresh from the example with the
full comments, its own role line and unchanged real paths, old file kept
outside the tree (never overwritten); checked before Install by readback
(inspect which reader can parse it: QA's installed code is old); then
Install.bat QA (backs QA up, installs, runs QA's own --no-update job),
then QA's own Run_Research.bat and Run_Reports.bat as in PROD, every job
showing 10/auto from ENVIRONMENT.ini and all VERIFIED, temperatures
watched. Do not infer QA's settings from DEV. Then PROD likewise, its
own GO. One rebuild per tree; no restamp. After PROD: the manual's lock
section (759), the example ini's spread comment brought into line with
RAT-155 (it still says "both of its threads"), re-flag as needed; then
full handovers and stock-take (790). ZIP parked; no role switch.

## 6Z. Historical - worker spreading through entry784 and turn61 (superseded by 6AA)

### 6Z.1 Authority, current roles and exact reading route

Current shared file exchange/Worker_Spreading_Joint_Discussion_v0_1_20261205.md
blob 9ad5de53eeb312c67e21c730dcb9097df7784f27 at 62bb67d. Read turns45-61
and latest subsequent turns and decisions. NEXT TO WRITE CLAUDE:
record FINAL TASK PASS of T038 r1 and get separate owner GO; then relay
report for independent review. Do not write another turn until owner relay.
H-1 v42 (782), H-2 v44 standing RAT-153 (712); owner asked refresh
after turn61, pre-ratified. Claude owns H-1, log, roadmap, continuity
and reminders; ChatGPT owns H-2 and own review turns. Claude was on
Opus because Fable unavailable; owner asked extra vigilance, recommend
GPT-6.2 High for reviewer, owner chooses setting. Do not claim to
change model setting. Owner alone ratifies and gives every run/build/
install GO; reviews do not grant it. No actual PC command by web chats.
Current rulebook v0.10 RAT-151, read it for runner boundary, scratch
D:\DELETE_ME only, no links/junctions, real DEV Python interpreter
only -I -B with scratch cwd/TMP/TEMP, own scratch venv for real
launchers. Runner never updater, process termination, Ctrl+C, push,
real tree jobs or installation. Only owner pulls/pushes, runs actual
installations/updater. Preserve exact report evidence and no science
data export. No silent source changes by reviewer. No owner personal
name in repo.

### 6Z.2 Build and proof, current accepted code

RAT-140/141/142 baseline and RAT-148 updater exception, RAT-149 manual,
RAT-150 reduced C05, RAT-151 runner v0.10; see 6V and 6Y. RAT-154
doc/Predictive_Randomness_Worker_Spreading_Specification_v0_4.md
ratified761, design FINAL PASS42. Probe on both PCs complete. Production
build1765d51 CONDITIONAL44, corrected462db01 (765) and b133e8d (766),
FINAL BUILD PASS48 at 9bedf66, entry767. All R44/R46 findings closed.
Final corrected covering note exchange/Claude_Worker_Spreading_Build_Corrections_v0_3_20261206.md.
Exact final build b133e8d75bd1b6c491502dc6c61f03767793482c.
Four full fingerprints machine verified by T042:
- engine dd4a3727f37d790e832ff4a3d2376c46366438355df859c7efc4936c3a86a6d7
- reporting db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce
- updater 69f204cea1c2cdf1ac81c94e12d6737db74cc86158e36dbe810bde5635a6512c (unchanged)
- launchers d509ec38322be50a0a7ae2c9a61cdb7528f1def87a0c2fc3045711198d630871.
Important final blobs: work_pool 9e03b0a20dcb852bb9c364b5173b3bc55fe86808;
tree_lock f7414ab5adaf7f1556dd4eaa9e216d7e65bdaf60;
processor_layout 59374e3385c214e61eeb75114de0c29b2735ab14;
research_job ce5db0a886e753f60b6d9cf4b721298034ad7852;
report_job 4a95499c5e5156ca33daee40679ccc753d1f2ec5;
settings 9e60a7396627b27686f66e2aad1154ba4ce0895b;
ov1_numeric 8706e015809c35ed889a70247ad2ac065a509d40;
updater folder 6546fa94a3b0e31b68af227ac94618a83064d6c7;
canonical_encoding 246a8a2db6214fffe3fa10a1793a21c3dc97e560.
Do not confuse old v43 candidate fingerprints with final or installed ones.
All computations ordered, parent alone writes; no new methods, updater,
template or continuous thermal monitoring. Auto uses startup-only verified
core affinity, not dynamic redistribution. Owned Process and Pipe per
worker; end only own workers on failure/owner stop RAT141. Unproved
exit5 keeps lock; contradiction immediately latches keep before cleanup,
suspect handle never used by project thereafter, later SIGINT ignored.
Python exit handler may still wait on suspect; no prompt exit guarantee.
Normal exit3 after workers gone (log no backup), exit4 owner stop,
exit5 unproved, 0 complete, 1 incomplete, 2 refused. UTF8 CRLF text/JSONL,
canonical ASCII LF encoding for digests unchanged; Linux scripts LF.

Owner751/768: workers optional, default2/1, min(usable CPUs,30);
spread auto/off, absent auto; explicit spread = auto in each scratch
and real tree. 3900X intended 10, i5-4670 4. No computer-name rule;
all valid counts supported. No rebuild on count/spread change alone.
3900X Windows topology 24 LP/12 physical cores, four 16 MB L3 domains
masks 0x3F, 0xFC0, 0x3F000, 0xFC0000; no credible die records.
10-worker plan cores 0 6 3 9 1 7 4 10 2 8, 3/2/3/2 per L3.
Die split UNVERIFIED, not proven CCD balance; 4/8/12 equal per L3,
do not infer actual CCD mapping. i5 four single-thread cores one L3,
placement not applicable; final i5 production acceptance deferred.
Do not propose further standalone, 4/8 real-data or 12-worker runs
without reason and owner GO.

### 6Z.3 T042 Windows and scientific proof COMPLETE

Task r0 92d6559 turn49, CONDITIONAL50 717d86d (explicit spread setting
and exact gate proof); r1 0a8d719 task436572948698ee20a5e82b722c9f8248caecc52c,
gate40cad7c5a9c31e1f98e6a2a7f4fef330642a9a74, FINAL TASK PASS52 09c6fc6.
Owner O01 agreed769 (968f2a3): safe Windows shutdown first, held power
button last-resort emergency only if needed; either STOP, system-wide
risk, never runner action. Entry757 owner emergency may end only worker
PID positively matched to actual current APPLIED line, never by image
name/pattern or parent. STOP 90 C or earlier if climbing; do not wait
for a PID if equipment protection requires shutdown. Owner GO771.
Report CLAUDE_CODE_WORKING_FOLDER_TREE/outbox/REPORT_T042.md commit7d0c813,
blob fd52822c43d0043d0c2024c2e4daa9f0f6478096. T042 ran final code in
scratch, no real tree write or updater. Actual Windows suite Ran1207
in1232.456s, all OK, zero skipped, GATE A PASS; strict 6 named tests,
1/2/4/8/10 equality inline1 and all VERIFIED >1, every-PID 4/10 both
mask rounds. All identities checked. Real-data 10/auto full rebuild,
APPLIED CHECK PASS both research and ALL reports, RESULT SAME,
REPORTS SAME, AFTER ALL PASS, OUTSIDE UNCHANGED. T042 scientific
comparison exact under established named permitted metadata/marks
differences, not byte-equality of every file. PB24410 forecasts/24346
scores, Oz10842/10778; both OV1 series matched. Reports ranks 13022/5215,
53 known Oz MADE_LATER marks at1711; two missing next printouts
explained; OV1/next printout presence not content comparison, actual
OV1 series compared. ALL 686 workbooks (449+237), ZIP validity,
current inventory, 684 additional ranking reports, no unauthorized
side changes. No outside-tree data changes indicated by bounded
name/size/mtime check; not adversarial proof. Reviewer examined
actual recorded outputs, not independently run or recomputed hashes.
Claude turn53 (35a3db1,772), reviewer turn54 FINAL TECHNICAL PASS
98c84f0, owner accepted P54-01/no rerun (774). Runner re-asked after
THEMAL GO despite literal STOP rule, did nothing until exact THERMAL
GO. No gate bypass; deviation accepted, not precedent for actual
STOP. For future human gates one clarification only if task expressly
permits. O01 agreed by owner but not carried in runner message,
reported not agreed, conservative default, no effect on run. Relay
settled options explicitly. Report header 00:38 start wrong, suite
already running by00:11; avoid total duration inference, end01:20
as reported. Earlier background wait and abbreviated repeated command
not evidence flaws; no rerun. T042 measured rebuild872s (14m32s)
vs2003s at4 =2.30x; ALL356s (5m56s) vs1041s at4 =2.92x,
vs579s at8 unplaced =1.63x. Comparisons across worker count, placement
and build changes, not isolated affinity speedup or guarantee.
Owner HWMonitor log summary773: CCD0 max80.5C, CCD1 max70.2C,
package123W, fixed4GHz held; per-CCX load consistent with plan,
not proof of CCD mapping. Reviewer did not inspect original CSV.
Reported hottest CCD 9.5C below stop threshold; use actual timestamps,
not nominal sample count for duration. No new optimisation project.

### 6Z.4 Ctrl+C and Excel joint proof-read COMPLETE; residual risk

Owner777 no live Ctrl+C, 778 no live Excel, accepts residual risk;
779 existing held workbook behaviour, R-032 timestamp-name idea parked.
Outline exchange/Claude_T038_Outline_v0_1_20261207.md c7d28cf, entry776.
Claude exchange/Claude_CtrlC_And_Excel_Proof_Read_v0_1_20261207.md
a1edc12; ChatGPT independently read actual b133e8d, comparison
37ccd52, T034 and T042; turn56 6313191, C56-01..03; Claude concurs
turn57 1cb8b24 (780). No code fix. T034 real CMD two S1 rounds on
37ccd52 PASS; T042 Windows SIGINT seams incl contradiction latch.
Normal single Ctrl+C active methods, OV1, fair-law, reports unwinds
to pool, owned workers proved gone, exit4 and lock removed unless
unproved exit5/kept. Late stop log/backup may already exist. Second
press ignored only in guarded force cleanup, coalesced during deferred
guards. Pre-existing narrow unprotected unwind and handler-restore
windows: further press can cut cleanup short, workers not proved gone
and lock could release. Interrupt during lock creation/removal can
leave stale lock; final closing words may escape without code4;
report replacement/made-time append interruption can leave metadata
missing. Do not assert universally exit4/lock removed, no live test
or rerun. Recommend owner press once and wait, no repeated Ctrl+C
or Ctrl+Break, no parent killing. CMD prompt answer N to let launcher
continue; actual final BAT prompt/ERRORLEVEL not live-proved, no
guarantee N always produces4; check actual END/exit and processes/lock
if unclear. Never Ctrl+C during Install, Copy_From_PROD or Restore.
For contradiction ask before removing lock. Updater exception unchanged,
no claim all browser descendants gone on interruption during startup/quit.
Manual words for owner ratification per780 and turn56/57.
Excel: close before job. Windows refusal to delete/replace expected
workbook leaves it unchanged, normally named NOT CURRENT, pending,
incomplete; other outputs can continue, close Excel rerun. Hidden
Excel ~$ owner file may be named in INCOMPLETE, not necessarily in
made_times.csv (no row for untracked file); deletion not proven
harmless; never delete owner file manually. No guarantee every
Excel sharing mode refuses, no timestamp renaming. Existing tests
plant PermissionError and prove normal recovery; no live Excel proof.

### 6Z.5 T038 part A r1 FINAL TASK PASS; no run yet

Only invented data, actual BAT/CMD, two self-contained scratch
environments under non-ASCII folder, normal install child with held
lock; no partB, real data, updater, Ctrl+C, Excel or i5. r0 6d32382
entry781 (turn58), CONDITIONAL59 83abfdb. r1 08091f5 entry783,
turn60, U01 unattended agreed784. Reviewer turn61 62bb67d FINAL TASK
PASS, all R59-B01/B02 C59-01 closed. Exact task
CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T038.md
78eb08e36db6cb17d78108e078dc5cb156b87a71 and TASK_T038_gate.py
5a74112d15e5119345ac9fde808a2f5b1991643d.
REHEARSAL_HELPER cff66cf905ced8e8ecc011a8b870c1d39ef00b58,
T035 gate 9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0,
T042 gate40cad7c5a9c31e1f98e6a2a7f4fef330642a9a74 unchanged.
Scratch D:\DELETE_ME\a_p_r_i_r\T038 new; non-ASCII Pr\u00fcfung
made by code points; s38_DEV/s38_QA, absent PROD path in settings.
Explicit CMD /d /c ASCII 5240-byte wrapper, 22 cases, own redirects,
strict UTF8 CRLF stdout/stderr, six expected refusals exit2. Preflight
24/24 usable,5GB free; temp/cache/cwd scratch; each own BATs build
venv and install dependencies (only allowed network exception).
Both 10/auto, source two method families E_001/E_002; seed invented
115 after first draw, PB1259/Oz1589. r3/q1 research, p3 LAST (no-op,
pool startup proof not report-worker calculation); m1 flag/create QA,
plant harmless comment/flag E_002/RECUR_MEDIAN_ALL_V1, --show and
actual Install QA child uses its own venv and --no-update --under-lock.
Both QA log lines must match own console and per-worker PIDs/masks,
15 facts each; real copy and old member in named before-install
backup; local settings/venv bounded state same, no locks. Check
out/whole lines/byte form, exact placement plan T042 gate. No
full venv hash or full backup proof; ASCII refusal stderr not
non-ASCII stderr proof; no new full JSONL file-form proof; T042
already passed. Offline emulation two unplaced Linux workers,
25/25 check-out cases (2 controls), 21/21 install fixture cases
(positive invented 10 VERIFIED and20 independent mutations);
no actual Windows/BAT/environment/placement execution by reviewer.
Read source and output in exchange/CLAUDE_WEB_TOOLS/t038_part_a/.
Owner GO distinct from U01. When given, owner pulls reviewed r1,
new VS Code runner chat; exact launch message
"Do inbox\TASK_T038.md (U01 agreed)" as Claude supplies; report
U01 words, no task rerun/fallback if STOP, report only, owner pushes.
Estimated 30-45min mostly packages not guarantee; unattended
owner-approved, no guarantee heat. No need another task revision.
Review REPORT_T038 before install; if failure isolate bounded issue,
no blanket suite rerun. No new production changes envisaged.

### 6Z.6 ZIP/two-PC follow-on and temporary-role contingency (PARKED)

Owner wants ZIP follow-on only after current multiprocessing/spreading
installed and works, then stock-take. Existing design must be resumed,
not reconstructed from scratch. Read principal proposal
exchange/Claude_Two_PC_One_ZIP_Mechanism_Proposal_v0_2_20261203.md
(99e901a), exchange/Parallel_Runner_Joint_Comparison_v0_1_20261203.md
turns5-8, ChatGPT turn8 eba3d07 CONDITIONAL PASS TPC-01..09; Claude
turn9 owed/parked by649. Entry649 preserves Claude's tentative positions:
agreed conservative full approval/install inventory hash stays, separate
versioned scientific fingerprint inclusive by default, only explicit
enumerated exclusions with justification/fault tests; don't claim
infrastructure can never affect forecasts. TPC02 proposed no archive
code executed, installer is receiving tree's own approved installed
part with own fingerprint. Agreement on TPC03/04/05/07/08/09; two PRODs
never pooled as independent evidence, MADE_BEFORE meaning result not
on file in that tree. TPC06 small unattended-only STOP latch proposed,
owner choice pending; no design ratification or build GO. Do not
bundle with multiprocessing merely to save a rebuild. See entries
643-649,754-755, exchange/ChatGPT_Two_PC_ZIP_Relocation_Requirement_v0_1_20261204.md
(d01f7d1): local ENVIRONMENT.ini, arbitrary drive/folder depth, no
junctions/symlinks, recreate venv after relocation, not copy venv.
Goal independent trees, no direct inter-tree reads/writes for transfers/
installs; ZIP transports approved software/data/backup; receiving
tree handles its own configuration, validation, backup, recovery.
Actual names/scope must follow settled design, not chat sketch.
Owner particularly wants confirm bidirectional data transfer 3900X
PROD -> i5 PROD and reverse (not just same-PC DEV/QA). Suggested
acceptance scenarios to review with owner, not approved features:
both PROD-to-PROD directions DATA and scope of SOFTWARE/BOTH; either
PROD -> DEV data only; either PROD -> QA software/data/both; approved
DEV -> any QA/PROD installation via ZIP; independent PROD operation;
older/incompatible/corrupt archive and intentional rollback vs
unintended regression; failed/interrupted install and local backup
recovery; arbitrary paths, moved tree venv recreate; loss of a PC;
preserve local settings/worker counts/spread/paths/role; method
retirement and operational provenance, duplicate science not pooled.
Do not impose unnecessary restrictions on owner-authorised destructive
copy/restore; previously owner accepts replacing QA/DEV data from
PROD oracle, receiving tree backup recoverable. Reconcile actual
requirements and design before decisions. Review exact current code
including new multiprocessing, all call sites/settings/fingerprint
boundaries; runner rulebook/permissions may need revision with ZIP.
No new science or ZIP GO as at cutoff.

Owner anticipates Claude weekly allowance may exhaust for about a day
and a half; chat discussion7Dec: owner agrees in principle to
ChatGPT's suggested contingency, then explicitly "Lets finish the
current side-project and stock-take and agree/do the necessary
preparations then." NOT an immediate role change, not permission
to code or bypass reviewer. If Claude still unavailable after
current side project, seek explicit owner confirmation of temporary
scope, write authority, role allocation, handover and review protocol.
This existing ChatGPT chat could temporarily act as designer/coder
because of project context, a separate fresh ChatGPT chat acts as
reviewer using H-2 and actual specs/code/evidence. Same model can
reason independently with separate contexts, but correlated errors
and account memory remain; not equivalent to different-model
independence. Reviewer derive requirements/negative tests before
reading designer conclusions when practical, record independent
evidence and limitations; owner remains sole decision-maker, one
writer per turn, no self-approval presented as independent.
Progress reconciliation/design/spec review and possibly implementation
only on separate owner GOs; recommendation reserve ZIP PROD install
until Claude returns and independently reviews intervening work,
owner to decide. Existing roles continue until explicit change.
If Claude exhausts credits before current project finishes, stock-take
actual state and ask owner whether wait or authorise bounded alternative;
do not automatically become coder or operate runner. No background
work claimed. Owner wants full handover and likely fresh Claude chat
after side project complete (784). Refresh both role handovers again
at actual completion and before any role switch.

### 6Z.7 Real trees and science state

Last verified live installed state entry648: 64 variants/game,
24 families, PB1593/Oz1711, engine7010d3cec419, reporting
a421106cd98c, updater69f204cea1c2, launchers fed386e4b980.
No real install of final build authorised or verified as at cutoff.
Real trees' actual current state must be read from later owner evidence.
Manual edition3 installed; new multiprocessing/spreading/timing words
not yet ratified; manual lock section entry759 after PROD. Keep existing
scientific rules (N-1 walk-forward, separate games, TOP/WORST same
ranking, last10 untouched final holdout during development, live
prediction all draws; OV1 retrospective and prevailing labels distinct,
no leakage, preserve methods, no spurious null-world claims).
E47/E68 deferred, E37/E62/fitted E12 retained, NL-means last,
GMP closed, OUTLANDISH_01 closed, R-032 parked, evaluation of evaluators
roadmap optional; no new science GO. See preserved 6P etc and latest
roadmap/reminders.

## 7R. Historical next-work record at entry801 and turn70 (superseded by live section7 above)

1. New reviewer: verify this edition against main (fd95627 or later),
   decision entries785-801 and later, CONTINUITY_NOW, the discussion's
   turns62-70 and NEXT TO WRITE; read T043 r2 and exchange/T043_evidence/.
   Reply with state, next work, authority and uncertainty; read-only
   until the owner accepts the takeover.
2. DEV closure check (6AA.3) on the owner's GO; review its evidence.
3. TASK_T044 (QA: fresh settings, Install.bat QA, QA's full normal
   research and reports run) written by Claude; reviewer's task review;
   owner GO; review the evidence. Then PROD's task likewise.
4. After PROD: lock section (759), example ini comment, then H-1/H-2
   full update and stock-take; owner considers a fresh Claude chat.
5. Science work only when the owner chooses; no new science GO. ZIP
   parked (6Z.6). A PASS is not a GO.

## 7Q. Historical next-work record at entry784 (superseded by 6AA and 7)

1. Claude records turn61 T038 r1 FINAL TASK PASS. U01 agreed784, ask
   separate owner GO. Owner pulls and starts new VS Code runner chat,
   literal U01 choice carried. Review actual REPORT_T038 when relayed;
   no additional live Ctrl+C/Excel, full suite or real-data repeats
   unless concrete issue warrants owner decision.
2. Once T038 accepted, manual's measured timing, startup lines,
   settings explicit local auto, worker count, Ctrl+C/Excel words and
   cautions for owner ratification. Then INFRA flag on exact approved
   build. Owner-only real DEV backup/no-update rebuild SAME; QA install
   and full normal QA run before PROD; PROD on separate owner GO.
   One rebuild per tree, no restamping, no actual draw update except
   owner-run normal approved job. Verify operational identities,
   logs, thermal and outputs; no claim of PROD success before evidence.
   Owner759 lock section after PROD. i5 later final acceptance when
   actually established, not extra 3900X trial.
3. Stock-take after current side project completed, update H-1/H-2 and
   live records; owner considers fresh Claude chat. Reconcile ZIP
   proposal/decisions and acceptance scenarios (6Z.6). If Claude not
   available, seek explicit temporary role and review arrangement
   approval, then separate design/build/run decisions; do not
   prematurely switch. Existing role authority unchanged.
4. Resume scientific method work only when owner chooses. E47/E68
   deferred, E37/E62/fitted E12, NL-means last, optional later research
   per roadmap. No new science GO.
5. H-2 v44 and introductory blurb ratified on commit under RAT-153;
   Claude records pointer in next suitable log update. Verify main
   and later entries before acting. A PASS is not a GO.

## 7P. Historical next-work record at entry763 (superseded by 6Z and 7)

1. Claude: focused corrections of the build for R44-B01/B02 and C01-C04, with exact diffs, new blobs, full new
   fingerprints, the affected tests' names and results, the planted faults' failing test names for changed cases,
   and the whole suite as appropriate. Then your focused recheck (turn 46 or as numbered), FINAL PASS or further
   findings. No design reopening; no further standalone PC runs.
2. Then Claude writes the qualification task (RAT-154 8.3; next task number T042): the local runner in VS Code,
   loaded steps included (entry 757); part (a) the Windows gate of the changed work_pool/tree_lock with every named
   Windows-only test run (placed invented-tree equality at 1/2/4/8/10 and every-PID coverage at 10 included), part
   (b) the real-data rebuild, reports and ALL --workbooks at 10, 10 of 10 VERIFIED machine-checked before each next
   step; hard gates and the owner's thermal go between them; the owner's emergency stop by a matched worker PID only.
   You review the task before the owner's GO.
3. TASK_T038 on the final code (its own GO). Then the manual's timing figures; the owner ratifies the manual's words
   (then INFRA); DEV (backup, rebuild, proof SAME), QA (Install.bat QA, then a full normal run there), PROD, each on
   his word; `workers = 10` by hand on the 3900X; one rebuild a tree, no restamping. Then the manual section on
   removing a lock by hand (entry 759) and H-1's refresh.
4. Unchanged: ZIP/two-PC parked (Claude turn 9 owed; entries 754-755 note drive letters; when it resumes the
   runner's rulebook and permissions are revised with it); E47/E68 deferred (frozen PB1594/Oz1712), E37/E62/fitted
   E12 retained, NL-means last, GMP closed; stage 1.5/R031, roles/coding practices, optional stage 9. No new science
   GO.
5. H-2 v43 and blurb ratified on commit under RAT-153; Claude records pointers. A PASS is not a GO.

## 7O. Historical next-work record at entry737 (superseded by 6Y and 7)

1. Turn24 design PASS, await explicit owner GO for Claude to
   build minimal v0.4 and offline tests ONLY. Owner PAUSE
   remains until GO. No PC run, no production changes.
   Read latest joint turn and decision log before action.
2. Focused source review, owner GO S_core both PCs, evidence
   review, separate C8 GO, if acceptable consider C10 after
   separate review/GO; jointly recommend8 or10. No actual12,
   no repeat A/B, no new GAIS.
3. Later production spec/ratification/build; Windows pool,
   real science/report proof and mandatory T038. Separate
   installs prebackup/no restamp, one rebuild/tree, H1 refresh.
4. ZIP parked, relocation d01f7d1, Claude turn9 owed.
   E47/E68 deferred frozen PB1594/Oz1712, E37/E62/fitted
   E12 retained, NLmeans last, GMP closed; stage1.5/R031,
   roles/coding practices, optional stage9. No new science GO.
5. H2 v42 and blurb ratified on commit under RAT-153 entry712;
   Claude record pointers. PASS not GO.

## 7N. Historical next-work record at entry704 (superseded by 6X and 7)

1. T039 optional experiment FINAL PASS for separate owner GO;
   monitor temperatures, await actual evidence, no live8 change.
2. T038 prepare/review, separate GO and remaining operational
   proof. C05 real-data and suite COMPLETE, overall C05 OPEN.
3. If owner wants live8, discuss targeted equality tests at8;
   intended live4 unchanged until owner decides.
4. After required gates, separate DEV/QA/PROD installation
   decisions, prebackup, no restamp, manual timing update.
5. ZIP parked, d01f7d1 relocation, Claude turn9 owed.
   E47/E68 deferred, frozen starts PB1594/Oz1712; E37/E62/
   fitted E12 retained, NLmeans last, GMP closed. Stage1.5/R031,
   roles/coding practices, optional stage9 retained.
6. H2 v40 refreshed on owner request; ratification to confirm.
   Claude records pointers. H1 v38/H2 v39 latest ratified at
   cutoff. PASS not GO; brief owner replies.

## 7M. Historical next-work record at entry687 (superseded by 6V and 7)

1. S1 complete; S2-S5 static FINAL PASS. Claude records
   S5 verdict and H2 v39 pre-ratification/pointers.
2. S6 UTF8/manual under GO664; name updater change before
   touching; independent review. Retain all C05 requirements
   and actual integrated Windows proof/performance.
3. One coordinated rebuild only after gates, prebackup,
   provenance and separate owner DEV/QA/PROD words. No
   inferred lottery results; no PC action by reviewer.
4. ZIP parked, relocation supplement d01f7d1, Claude turn9
   owed. Item5 parked, item6 local timing investigation
   postponed; actual qualification timings retained.
5. E47/E68 deferred (RAT127 section15 frozen PB1594/Oz1712);
   E37/E62/fitted E12 retained, NLmeans last, GMP closed.
   Stage1.5 R-031, roles/coding practices, optional stage9.
6. H2 v39 pre-ratified; H2 v38 RAT145, H1 v38 RAT146
   retained. Owner sole decision maker, PASS not GO.

## 7L. Historical next-work record at entry678 (superseded by 6U and 7)

1. S1 COMPLETE, S2 static FINAL PASS 9e3359e. Claude records
   verdict and H2 v38 ratification/pointers. No new owner GO
   needed for S3 under GO664; no new PC operation authorised.
2. S3 OV-1 then S4 fair-law walks then S5 reporting then S6
   UTF8/manual, independent review each before next; retain
   C05 proof and S5/S6 gates. No repeat S1 merely for unchanged
   worker mechanism, but actual integrated Windows qualification.
3. After all passes, owner separate words for DEV proof, trial
   QA install and PROD. One coordinated rebuild, verified backup
   and provenance; no inferred updater draw results, no PC action
   by reviewer. No scientific equivalence or speed claim yet.
4. ZIP TPC-01..09 parked, old Claude turn9 owed; item5 parked,
   local timing6 postponed; no i5 move or role transfer.
5. E47/E68 deferred (RAT127 section15, starts PB1594/Oz1712);
   E37/E62/fitted E12 retained, NLmeans last, GMP closed Fraction.
   Stage1.5 R-031, roles/coding practices, optional stage9 retained.
6. H2 v38 pre-ratified by owner at S2 milestone. H1 v37 RAT144,
   H2 v37 RAT143 prior edition untouched. Never invent RAT.
   Owner sole decision maker, PASS not GO.

## 7K. Historical next-work record at entry661 (superseded by 6T and 7)

1. Await owner three ratifications of exact design v0.3, D1
   design6.7 and file form v0.3 rules1-12; then separate GO
   for implementation. H2 pre-ratification is NOT those.
   Claude recorded turn10, no reviewer turn owed. Read later
   decisions. Agree S1 Windows gate staging while owner away.
2. On GO only, S1-S6 with independent review each before next,
   actual Windows qualification on separate PC GO. Design PASS
   not runtime/equivalence/speed proof. No rebuild/install
   without owner GO, preserve original records/backup.
3. All 64/24 installed in three 3900X trees, last verified
   PB1593/Oz1711. Owner handles updater and full Windows suite.
4. ZIP TPC-01..09 parked, old Claude turn9 owed; item5 parked,
   local timing6 postponed; no i5 tree/suite runner/role change.
5. E47/E68 deferred (RAT127 section15, starts PB1594/Oz1712);
   E37/E62/fitted E12 retained, NLmeans last, GMP closed Fraction.
   Stage1.5 R-031, roles/coding practices, optional stage9 retained.
6. Claude records H2 v37 pre-ratification and pointers, no RAT
   number invented. Prior editions untouched. Owner alone
   ratifies/authorises. PASS is not GO.

## 7J. Historical next-work record at entry 650 (superseded by 6S and 7)

1. Claude multiprocessing design investigation, entry650 GO.
   Measure job phases (cloud invented draws allowed; local
   runner scratch only separately authorised); use remaining
   Fable for consolidated design. Historical targets, four
   configurable workers, no process kills, serial reference,
   reporting opportunities bounded. ChatGPT waits for actual
   independent review relay; no new code/PC GO.
2. Owner/AI consensus on reviewed specification, actual
   useful performance targets, engine fingerprint/prospective
   marks and rebuild decision; only then separate build GO.
   No commitment to implement all proposed speedups.
3. ZIP proposal v0.2 and TPC-01..09 parked, Claude turn9 owed;
   resume on owner direction. Q2 agreed in principle, precise
   design/ratification pending. Coordinate eventual changes
   sensibly, no premature coupling. No SUBST/one PROD/toolbox.
4. All 64/24 installed in three 3900X trees, last PB1593/Oz1711.
   Owner handles next updater/copies and full Windows suite
   when wanted. No eleven pending installs. i5 performance
   unmeasured, venv trial incomplete; no live i5 tree.
5. E68 RAT-127 deferred, frozen PB1594/Oz1712 starts unchanged,
   E47 deferred, fitted E12/E37/E62 retained, NLmeans last.
   Stage1.5 reporting/R-031, stage6 roles/coding practices,
   optional stage9 evaluators retained. GMP CLOSED, Fraction,
   no new dependency/free-threaded/cloud VM.
6. Claude records this H2 v36 pre-ratification and pointers
   at normal update; H1 latest as actually ratified. Previous
   editions and shared turns preserved. Owner alone ratifies
   designs and authorises builds, runs, installs, PC work.

## 7I. Historical next-work record at entry 635 (superseded by 6R and 7)

1. Claude turn 5: incorporate owner split-PC, four ZIP operations,
   SUBST in principle; compare migration/deployment options, consider
   standalone ZIP install eliminating staging DEV, consensus and
   important owner decisions. No action by ChatGPT until own turn.
2. Record this pre-ratified H2 v35 and blurb in normal records.
   Claude assigns next RAT number only when recording, not invented.
3. Agree exact scope of cross-PC transfer and SUBST design,
   measure i5 and decide parallel runner on actual merits.
   Resolve engine fingerprint/prospective evidence and no-kill
   contract before any build. Small DEV-only suite runner separate
   owner GO. Preserve existing serial and local commands.
4. Eleven reviewed variants await owner PC session, current living
   system still on 3900X until migration; owner decides ordering.
   No changes to installed software/data or roles inferred.
5. E68 RAT-127 deferred frozen starts PB1594/Oz1712; separate GO.
   E47 deferred, E37/E62 and fitted E12 later; NL-means last.
   Stage 1.5 focused reporting/R-031, stage 6 roles/coding practices,
   optional stage 9 evaluation of evaluators retained.
6. GMP closed, no free-threaded Python, no cloud VM, no new
   dependency. All PC work, ratifications and implementation GOs
   remain the owner's.

## 7H. Historical next-work record at entry 630 (superseded by 6Q and 7)

1. Claude records turn 85 FINAL PASS, nonblocking as-built and
   manual observations. H1 v35 and H2 v34 owner ratification/install
   pointers; latest actual state, not stale next-review instructions.
2. Owner decides PC session order. Eleven variants pending; pull,
   Windows tests, DEV no-update run, flags ALL INFRA, PROD install
   --show then install, copy QA and other approved operations per
   manual. No GO inferred. Review pasted logs if asked, STOP if needed.
3. Owner decides next science or stocktake. E68 separate ratified
   study deferred, starts PB1594/Oz1712 frozen, separate build GO.
   E47 not built, fitted E12 later, E37/E62 retained, NL-means last.
4. Stage 1.5 focused reporting review and R-031 observation; no
   premature claim. Stage 6 roles/workflow and coding practices
   still deferred discussions; no automatic role reversal.
5. Parked joint parallel-runner investigation (6P.5) only on explicit
   owner activation after current methods. Resolve file-form and
   worker-termination conflicts, profile before selecting design.
   Stage 9 evaluator investigation optional at end.
6. GMP closed; cloud VM discarded; no free-threaded Python or new
   dependency. Owner alone authorises PC actions and deletion.

## 7G. Historical next-work record at entry 611 (superseded by 6P and 7)

1. Owner decision on joint recommendation to retain Fraction/close
   GMP side project; no new dependency, no automatic deletion.
2. Owner's separate GO to build E_68 under RAT-127, then Claude
   implements/tests, reviewer independently reviews the actual
   commit against the complete ratified spec and section 15. Only
   owner runs real-history study, on separate GO. No study install
   or change of method count. No engine/template change.
3. Owner ratifies this H-2 refresh; Claude records it and installed
   pointer alongside any primary handover refresh.
4. Owner focused review of reporting phases 2 and 3 (stage 1.5).
5. Stage 6 roles/workflow and minimal coding-practice changes,
   RAT-40 reread, other science by owner direction/RAT-112.
   NL-means last; no forced method quota.
6. Stage 8 performance and stage 9 evaluation of evaluators
   deferred. Ordinary wording observations remain from 6N.

## 7F. Historical next-work record at entry 602 (superseded by 6O and 7)

1. The owner's PC when he is home, each on his go: `git pull`; DEV `Run_Research.bat --no-update` (the first
   forecasts of the eight new variants, and whatever of E_58/E_59's morning run remains; about an hour more than
   usual on the cloud's measure, provisional); `Make_Installable.bat ALL
   INFRA` and its commit; `Install.bat PROD --show`, `Install.bat PROD`; `Copy_From_PROD.bat both QA`; the GMP trial
   (README steps 2 to 6); his own DEV tests. Your part: read his pasted outputs if he asks; any STOP is a STOP.
2. The next scientific method, at his direction (E_68 is of interest to all three; E_57 is its bridge); the
   temporary process or RAT-112 as he chooses.
3. If the GMP trial is SAME everywhere and clearly faster: a short adoption proposal for him (a new dependency; his
   decision), with review. Otherwise E_41 stays as it is.
4. Owner focused review of reporting phases 2 and 3 (stage 1.5).
5. Stage 6's remaining discussions: roles/workflow and minimal coding-practice changes (RAT-40 reread).
6. Performance (stage 8, beyond the narrow side project) and the evaluation of evaluators, deferred.

## 7E. Historical next-work record at entry 588 (superseded by 6N and 7)

1. **Turn 31: your review in one turn of the three specifications, E_61 first** (0A, 6M.2). Then Claude's
   corrections; the owner's one decision message; the three builds on his GO; your implementation reviews.
2. The owner's PC when he is home, each on his go: the end of E_58/E_59's DEV run checked; `Make_Installable.bat`
   of their three variants with INFRA, committed; `Install.bat PROD --show`, `Install.bat PROD`;
   `Copy_From_PROD.bat both QA`; later the same for the block of three once built and passed.
3. Owner focused review of reporting phases 2 and 3 (stage 1.5).
4. Stage 6 remaining discussions, separately: roles/workflow and minimal coding-practice changes (RAT-40 reread).
5. Later method rounds by RAT-112 with the owner's relay, unless he again sets a block; E_59's other forms, E_68,
   E_57, E_62, E_61's hidden-place and uneven forms and the rest stay candidates; NL-means last.
6. Performance and evaluation of evaluators deferred, as before.

## 7D. Historical next-work record at entry 583 (superseded by 6M and 7)

1. The owner's PC, each on his go: pull; DEV `Run_Research.bat --no-update` (expected: forecasts and scores for
   the three new variants only, about 1,041 and 402 forecasts; no other method recomputed; reports remade);
   `Make_Installable.bat` of the three variants with INFRA, committed; `Install.bat PROD --show`, `Install.bat
   PROD`; `Copy_From_PROD.bat both QA`. Windows results for E_58/E_59 not yet known.
2. H-1 v32 and this v30 are pre-ratified (RAT-118, RAT-119); propose any correction and Claude records it.
3. Owner focused review of reporting phases 2 and 3 (stage 1.5).
4. Stage 6 remaining discussions, separately: roles/workflow and minimal coding-practice changes (RAT-40 reread).
5. The next method round by RAT-112 with the owner's relay when he chooses; candidates include E_61, E_68 (ranking-
   capable), E_57, E_59's other forms (your residual map, a Bayesian mixture), and the rest; NL-means last.
6. Performance and evaluation of evaluators deferred, as before.

## 7C. Historical next-work record at entry 576 (superseded by 6L and 7)

1. **Turn 23: your focused recheck of the E_58/E_59 specification v0.2** (0A, 6K.3). Then the owner's six
   explained questions, ratification, and a separate implementation GO; then Claude builds (E_058, E_059 and
   `_shared/wave_fit_v1.py`) and you review the code as for E_45.
2. E_45 and phase 3 operations on the owner's PC, each on his go (6K.4); Windows results not yet known.
3. Tidy P6 after his verified full-project backup; stage 4 post-tidy baseline backup.
4. Owner focused review of reporting phases 2 and 3 (stage 1.5).
5. Stage 6 remaining discussions, separately: roles/workflow and minimal coding-practice changes (RAT-40 reread).
6. Later selection rounds by RAT-112 with the owner's relay; E_59's other forms (your residual map, a Bayesian
   mixture), E_68, E_61, E_57 and the rest stay candidates; NL-means last.
7. Performance and evaluation of evaluators deferred, as before.

## 7B. Historical next-work record at entry 569 (superseded by 6K and 7)

1. Owner chooses next-method round recovery (6J.4); next spec GO separate.
2. E45 implementation passed, docs update 71b8460 outstanding focused
   reading; owner pulls and verifies DEV on return, no existing rebuild.
   Do not assume Windows result; no installation without owner GO.
3. Phase3 QA/PROD install and focused Excel review remain, coordinate
   E45 flags/manual/INFRA in owner-approved order; --show then install,
   copy from PROD both QA as agreed. Actual runtime/counts not yet known.
4. Fresh verified full-tree backup and external copies before P6; owner
   sends dir /s /b review and git status --ignored --short first. Exact
   cleanup only, no broad deletion. Stage4 clean post-tidy baseline backup.
5. Template RAT-102 done; E45 first real use PASS; no new work needed.
   H2v28 pre-ratified, Claude records and refreshes H1/continuity pointers.
6. Roles/workflow and minimal coding-practice discussion still separate;
   existing Claude coder/ChatGPT reviewer roles, RAT-40 read before work.
7. Stage7 scientific research on owner GO, independent mathematics and
   review, strict N-1, games separate, same rank TOP/WORST, owner installs.
8. Performance deferred, profile wall/CPU/Python/native/multiprocessing/
   nested threads before selective acceleration.
9. Evaluation of evaluators optional at end, synthetic-first then leakage-
   free forward predictive comparison, retrospective explanation distinct.

NL-means last; all prior research leads retained. No new gates, discretionary
improvements or operations authorised here.

## 7A. Historical next-work record at entry 549 (superseded by 6J and 7)

Operational and scientific-planning work may be sequenced by owner. Do not impose
new gates. Tidy GitHub work and P5 accepted, not to repeat without cause.
1. Phase 3 QA/PROD install outstanding, DEV performance evidence as appropriate,
   owner focused review of additions (stage 1.5). Follow 6I.1, no rebuild expected.
2. Fresh verified full-tree backup before P6 (stage 2 requirement, moved by owner).
3. P6 exact untracked cleanup by owner only; P7 handover ratification and live pointers
   pending; continuity/CRLF already done. No whole review folder or broad clean.
4. Clean verified post-tidy baseline backups (stage 4).
5. Method template COMPLETE RAT-102; manual guidance now DEV, travels with phase 3.
6. Scientific priorities and AI working arrangements on owner GO. Claude's model
   choice Fable (High) per owner, not something reviewer changes. Three deferred
   discussions: priorities (289), roles (292), coding practices (299); template (398)
   complete. Both AIs reread RAT-40 before real methods. Keep minimum overhead.
7. Actual scientific research: mathematical investigation, agreed design,
   implementation, independent review, tests, installation, walk-forward evaluation.
8. Performance deferred; profile Python, NumPy/SciPy native time, multiprocessing,
   CPU/wall and nested threads before selective Cython/Numba etc.
9. Optional evaluation of evaluators, at end, synthetic fair/planted studies first;
   forward evaluation leakage-free, distinguish retrospective interpretation.

Stage 6: THREE deferred discussions BEFORE any new scientific method; fourth
(template) is COMPLETE:
1. Future method selection and priorities (289); read
   doc/Predictive_Randomness_Future_Method_Priorities_v0_1_DRAFT.md, discussion only.
   Preserve 62 existing R2 identities (12 implemented families, 40 variants; 50 unbuilt).
   Reviewer preliminary curiosity ranking E_59, E_45, E_48, E_62, E_52; E_45 accessible first,
   E_59 highest curiosity; E_58/E_59 and E_61/E_62 possible paired designs, not gates.
   Prefer Claude's independent initial choices before showing ranking if feasible. Owner decides
   ordering; no asserted predictive advantage. Owner especially interested in de Broglie-Bohm.
2. AI roles (292): identical repository access subject to task authority; possible self-contained
   role reversal trial, alternating or collaborative mathematical design, then implementation
   and independent review by the other AI. No self-review as final independent reviewer.
   New proposal at owner's request: doc/ChatGPT_Proposed_Collaborative_New_Method_Workflow_v0_1_20261130.md
   (ed2381166188e9dfc97bb322c115dfddb2027085). Independent mathematical investigations before
   comparing proposals where feasible, collaborative design, first trial ChatGPT developer/Claude
   reviewer, consider alternating, short qualitative workload assessment, no obligatory rotation.
   Particularly interested in de Broglie-Bohm. Proposal only; existing roles and authority unchanged.
   Discuss at stage 6; no role change or new method authorised here.
3. Coding practices (299): both AIs read doc/CODING_PRACTICES_v0_1.md and propose minimal changes
   before new methods. Avoid unnecessary machinery.
4. Method template (398): COMPLETE early, RAT-102, 6H.2-6H.3. Actual
   inert payload proved, accepted, permanent regression. KEEP living
   method_template/ and tests/test_research_method_template.py through tidy,
   old doc/METHOD_TEMPLATE/ archived by RAT-108, not a living guide. No redesign or separate
   dummy. Use accepted README and own scientific known-answer tests.

Research preservation (405-406; manual C-D and reminders):
Owner directs explicit numbers for unnumbered leads, even temporary, and NL-means LAST.
E_63 constrained free-beta field; E_64 regularised wave-node motion; E_65 independently noisy
positions; E_66 two-dimensional torus; E_67 cross-barrel field coupling; E_68 full configuration-space /
entangled wave (all pilot-wave/de Broglie-Bohm inspired, R1 4.7.1b). E_69 topological data analysis /
persistent homology and E_70 algorithmic information / normality in multiple bases retain historical
GAIS dispositions (deferred/set aside; not automatically reinstated). E_71 NL-means LAST, R-002.
These are temporary labels, NOT R2 additions, not permission to develop, not a priority sequence
except E_71 last. Reconcile with R2 before building; do not give subvariants duplicate identities.
Method A = E_17 (log-age variant installed; retain wider recurrence-gap ideas), B = E_45
(delay-embedding and forbidden ordinal patterns), R-001. Preserve R1/R2, original A/B proposal,
GASI thought experiments, owner reminders and expanded manual. Established maths is not evidence
that a physical pilot wave governs draws. Priorities discussion does not silently exclude ideas.

Profiling/acceleration deferred until full implementation and owner activation: measure wall/CPU
time, multiprocessing, NumPy/SciPy/native threads first, then selective Cython/Numba/native work.
OUTLANDISH_01 closed null investigation, Oz Lotto not required; no revival.

Recommendation: ratify handovers after focused reading; owner decides sequence of outstanding
local operations and stage 6 discussion. No repeat proofs, discretionary additions or PC action authorised.

END.
