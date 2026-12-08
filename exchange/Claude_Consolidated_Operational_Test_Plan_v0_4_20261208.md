# The consolidated operational test plan (v0.4, for the reviewer's focused consensus)

8 December 2026, 18:42. Written by the Claude web chat on Opus 5.5, as the owner asked (decision log entries 842,
844, 849, 853 to 855; reminder R-033). **v0.4 is v0.3 (commit `a31c14e6`) with the corrections of the reviewer's
CONDITIONAL TEST-PLAN PASS** (`exchange/ChatGPT_Consolidated_Operational_Test_Plan_Review_v0_1_20261208.md`, commit
`4e0651d2`): OP-B01 to OP-B03 and OP-C01 to OP-C03, marked where they apply, for example **[OP-B02]**. The order A,
C, B, D, E, F, the mandatory phases D (self-repair, its installs in all three trees included) and E (the joint
consolidation review, in turns, the reviewer opening) are agreed by both AIs and unchanged.

**What this plan is and is not.** One living list of every function the owner relies on, in use or agreed, each
marked by its evidence today and what must still be shown, and the order of that work. **Agreeing the plan, or the
owner accepting it, is no GO for anything:** each executable phase needs the owner's own GO for a task file the
reviewer has read first. A STOP is a STOP. Earlier evidence is reused wherever the code it rests on has not changed;
nothing is tested again only to fill a row. **Where the plan asks for the same science (SAME), that is because this
change must not alter the science on the same inputs:** a difference is a STOP to be looked into, not proof of which
side is wrong (the owner's principle, entry 848).

## 1. The marks

| Mark | Meaning |
|---|---|
| Q | qualified: shown to work on Windows or in real use, and nothing it rests on has changed since |
| R | regression: it worked, but something it rests on has changed since it was last shown on Windows (code of its own, or the reader, the master file of definitions or the engine it goes through) |
| N | new with RAT-157 (RAT-158); shown so far by the suite in the cloud only |
| S | self-repair, mandatory and still to be specified and built (R-034) |
| W | a manual procedure written and ratified but never tried |
| U | not settled (the ZIP work, parked); listed so that it is not lost, not designed here |

What RAT-157 changed (fingerprints of RAT-158: the engine `0938c84ea0ed`, the updater `b8c1c4a1f929`, the launchers
`7ec1774e2bdf`; the reporting part `db980cca4beb` unchanged; no method changed): the updater; the engine's reader
(one check of the ledger's last line, which the job, the reports, the checked copy, retirement and the comparison
tool all go through); the master file of game definitions (read by every program at start); the research job (when
the science identity is removed); the command program (a plain refusal of a faulty master file); the method
template's test tool; the manual.

## 2. The functions

| # | Function | Mark | Evidence today | What is still to be shown, and where |
|---|---|---|---|---|
| F1 | The whole test suite, on Windows | R | 1207 tests, 1232 s, TASK_T042 (7 Dec); 1253 tests OK in the cloud on RAT-158's bytes (entry 850) | A1 |
| F2 | The research job, `Run_Research.bat --no-update`: a rebuild after an engine change, at 10 placed workers | R | T042; DEV's direct SAME (entry 800); QA's and PROD's installs (entries 806, 812, by counts and observations) | A2 (a direct SAME on a scratch copy of DEV's real data); B (each install) |
| F3 | The research job with the updater (the weekly run) | R | PROD after every draw since 25 Oct (updater 0.3; its ledgers, entry 838) | B: the owner's first ordinary run after each install, kept apart from the install itself [OP-B02] |
| F4 | `Run_Results_Updater.bat` started by itself | R | the owner's use | C (both runs there are of it) |
| F5 | A first fill of an empty tree from the official site | N | the suite (invented pages) | C1 |
| F6 | A catch-up of a tree more than five months behind | N | the suite only | C2, on a tree holding the real results cut off before June 2026 |
| F7 | The refusals: a tree that has lost its results; a results file without its ledger or the reverse; a link, a junction or an unreadable folder | N | the suite (planted faults, entries 843 and 850) | none more, if the owner agrees (question 3). Self-repair (D) replaces the lost-history refusal with recovery; unsafe paths, a site STOP and a conflicting accepted draw still refuse [OP-C03] |
| F8 | One check of what is accepted: the job, the reports, the checked copy, retirement and the comparison tool refuse a ledger line cut short | N | the suite; all six real pairs pass it (entries 847 and 850) | A2 and A3: every command there reads real or fixture ledgers through it on Windows |
| F9 | The master file of game definitions, and the plain refusal of a faulty one | N | the suite (14 tests, planted faults) | A: every program loads it. The refusal stays the suite's (the runner's rulebook allows no planted refusal of that kind) |
| F10 | `Run_Reports.bat` | R | real, 7 Dec; T039 and T042 (reports made again and compared, like for like) | A2, like for like [OP-C01]; B |
| F11 | `Make_Installable.bat`, `Install.bat` and `--show`: a changed method installed, one changed but not flagged again left out, nothing to install, the destination's own job under the lock | Q | T030 (entry 382), T038 (entry 787); the real installs T044, T045 | used in A3 and B; not tested again on its own |
| F11a | A new method added to a tree that lacks it (its flag, its install, its own `IN_PLACE_SINCE`, only it computed, no engine rebuild) [OP-C02] | Q | the real installs of new methods into PROD, QA and DEV (entries 578, 611, 647) | none, unless the reviewer finds that evidence too thin, then the smallest scratch install in A3 |
| F11b | A method flag missing or out of date: not installed | Q | T030 step 21; the suite | none |
| F12 | `Create_Tree.bat` | Q | T038 (7 Dec) | used in A3 to make scratch trees |
| F13 | `Backup.bat`, and the backups each command makes before and after | Q | every install of 7 Dec (`BACKUP CHECK: OK`) | used in A3 and B |
| F14 | `Restore.bat` (QA and PROD only; it refuses DEV) [OP-B02] | R | T030 only (27 Nov, scratch); never used for real; its code changed since (reporting S1, multiprocessing S2, S6) | A3 |
| F15 | `Retire.bat`, and each tree's job applying it from its own next draw | R | T030 only; its code changed since; it reads the results through F8 | A3 |
| F16 | `Copy_From_PROD.bat` software, data and both | R | real on 3 Dec (entry 647, on the owner's word); T030; its code changed since; it reads PROD's results through F8 | A3 |
| F17 | `Who_Uses.bat` | Q | T030; it only reads; the suite | one line in A3 at no cost |
| F18 | `compare_science_with_backup.py` (DEV only: it compares DEV with a backup of DEV) [OP-B02] | R | the real DEV install (entry 800) | A2 (on the scratch DEV); B, DEV only |
| F19 | Worker processes and their spreading | Q | T042; the installs of 7 Dec | none: unchanged; in use in A and B |
| F20 | Ctrl+C and the job's stop | Q, with a waiver | T034; the owner waived a live Ctrl+C test of the final build (entry 777) after the joint proof-read (entry 780) [OP-C01] | none |
| F21 | The environment scripts | Q now; U for the ZIP work | T038; the three real trees | none now; changed in phase F (the owner's ZIP decision Q4) |
| F22 | A new method made from the template, checked with `diagnose.py` | R | E_45 to E_61 made with it; its test tool changed in RAT-158 | A3: `diagnose.py` once on a method in the scratch DEV tree |
| F23 | `IN_PLACE_SINCE` and retirement boundaries kept across an install | Q | the installs of 7 Dec; no method's fingerprint changes in RAT-157 | B: DEV by its direct SAME (no method changed, missing or unexpected); QA and PROD by their flags and series start draws read before and after [OP-B02] |
| F24 | The manual's "How to manually remove a lock" | W | written and ratified (RAT-156) | owner-only, optional: A5 [OP-B01] |
| F25 | The manual's "When the results updater says the results files do not agree" | R (words new in RAT-158) | its remedies are F14 and F16, and for DEV the manual's own steps | A3 shows the remedies; the owner reads the section once before B |
| F26 | The owner's full-project backup (USB) | Q for the making (entry 581); its restore never tried, so not qualified | the backups made | outside this plan; the restore stays untested unless the owner asks |
| F27 | Self-repair of the accepted results | S | the principle settled (entries 848, 849, 851) | D |
| F28 | The ZIP functions and the i5-4670's own PROD | U | requirements discussion, parked (entries 821 to 836) | F |

## 3. The order of the work: A, C, B, D, E, F

C comes before B (the owner, entry 854): whether today's site still shows the whole history, and whether the new
updater reads today's pages, are known before any real tree is given the new software. C needs no real tree
installed: its trees carry DEV's committed software.

**Before A (question 4):** the one wording-only commit, reviewed, then DEV's software pinned by commit and
fingerprints for everything below. The manual's suite time, once T046 has measured it, is one more wording change;
the INFRA flag is made after the last of them, at B [OP-C01, Q4].

**Every scratch tree** lies under `D:\DELETE_ME`, in a folder whose name ends with its role (`_DEV`, `_QA` or
`_PROD`), with its own settings file naming all six places under `D:\DELETE_ME`, its own Python environment, and
no place shared with another set of trees [OP-B03]. Only paths the task created are ever deleted, and only after
the reviewer has read the report; a STOP leaves everything as it is.

### Phase A: the Windows qualification (the local runner; scratch only)

**TASK_T046: A1 and A2.**

- **A1. The suite, timed** (F1), in a scratch DEV tree with its own Python, `TMP` and `TEMP` inside the task's
  folder. Pass: every test OK; the skipped tests listed with their reasons; no junction proof and no live Ctrl+C.
- **A2. Same input, same science** (F2, F8, F9, F10, F18) [OP-C01]. A scratch DEV tree from DEV's pinned software,
  with DEV's real `source_data`, `results\research` and job log copied in by reading, while the owner runs nothing
  in DEV (one coherent snapshot), its methods' flags and stored engine fingerprint as copied. Then, in order: a
  backup of it as copied; the accepted results' bytes and versions noted; `Run_Research.bat --no-update` at 10
  placed workers, which must say `REBUILD: everything` (a SAME after no rebuild would prove nothing);
  `compare_science_with_backup.py` against that backup: `RESULT: SAME`, MADE_LATER allowed; the accepted results'
  bytes and versions unchanged; `Run_Reports.bat` with the same report selection and settings as DEV's, compared like
  for like by T042's protocol, any difference allowed only if documented beforehand (for example the made-after marks
  in the forecasts' lines), never normalised away. The task pins the software, the Python and its packages, the
  workers and spreading, and shows the backups made and every lock released. No updater; no website.

**TASK_T047: A3 and A4.**

- **A3. The tree commands** (F11, F12, F13, F14, F15, F16, F17, F22, F25) [OP-C02], on **their own small set of
  scratch trees with invented results** (the fixtures' real 17-column ledgers), as T030 did, and never on A2's
  proof copy: a scratch DEV, then `Create_Tree.bat` QA and PROD, each with its own Python; the trees made to differ
  before each copy, so that a copy must replace something. Each operation has its acceptance in the task file:
  - `Copy_From_PROD.bat` software, data and both into QA, and data into DEV: the destination's backup made first;
    what it now holds is PROD's where the scope says so and its own elsewhere; its settings and the flags the
    command keeps are kept; its own job under `--no-update` ends well; PROD unchanged; no lock left;
  - `Retire.bat` of one method: a backup of each tree first; each tree's flag; each tree's job applies it from that
    tree's own next draw; nothing earlier changed;
  - `Backup.bat`, then `Restore.bat` of QA and of PROD: the backup checked before anything is touched; the tree
    set aside; the restored tree's own Python made again; its job under `--no-update`; its content as the backup
    holds it; the refusal of the tree set aside (a launcher in a folder that is no longer a tree: the second kind
    of planted refusal the rulebook allows);
  - `Who_Uses.bat`; `diagnose.py` once on a method;
  - the remedies of F25 as they are written.
- **A4. The two throwaway trees for phase C** [OP-B03], the runner preparing and never running the updater (not
  even `--help`):
  - **the "empty" set:** a scratch DEV tree from DEV's pinned software, its own settings and Python, no results, no
    research, no sign of an earlier history;
  - **the "behind" set:** the same, with the real results of both games copied from DEV by reading and cut by a
    plain script of the task (read by the reviewer) at each game's last draw dated before 1 June 2026. The task
    shows that each cut file is exactly the first lines of DEV's accepted file, that it is not empty and runs
    upward by one, and that its last draw is dated before the usual start (the first day of the month five months
    back) on the day of the run. Each game gets a ledger of one INIT line, the 17 columns, CRLF, naming the cut
    file (its SHA-256, first draw, last draw, count), **marked plainly as made for this test** (its note says so;
    its time is the moment the task wrote it; no invented updater, grab or backup fields). The engine's reader is
    then shown to accept each cut pair.
  - The report gives counts, dates, draw numbers and SHA-256s only, never a drawn number. Both sets are left in
    place for phase C.

**A5 (owner-only, optional): the stale-lock procedure (F24)** [OP-B01]. Not the runner's: a planted refusal by a
lock is not one of the two kinds its rulebook allows. If the owner wants it: in a scratch tree of A3, with no job
or worker running (shown first), a lock file the owner makes himself; a launcher refuses; the manual's steps
followed; the launcher then runs. No real tree's lock is touched. The owner may instead waive it (question 2).

Approximate times: A1 25 minutes; A2 40; A3 40; A4 20.

### Phase C: the owner's real updater runs, before phase B (the owner alone)

- Owner's steps in a task file, as T043 to T045. **Only the owner runs the updater.** First: the trees' software is
  the pinned commit, and their six places are under `D:\DELETE_ME`. **In a stable window between draws**, not on a
  draw day, so that both runs and PROD hold the same last draw [OP-B03].
- **C1. The first fill (F5):** `Run_Results_Updater.bat` in the empty set's tree. Pass, for each game: `FIRST FILL`;
  the searches from the game's first draw; `FIRST FILL done` with the range and count expected; no error and no
  warning not expected; the ledger's one INIT line written by updater 0.4; the pair verified.
- **C2. The catch-up (F6):** `Run_Results_Updater.bat` in the behind set's tree, straight after C1. Pass, for each
  game: `CATCH-UP` from the cut-off draw; every overlapping draw matched; the missing draws added; a ledger line
  UPDATE after the test's INIT line; the cut file's lines unchanged at the head of the new file.
- **C3. The comparisons:** C2's files byte for byte C1's (the same last draw); each SHA-256 equal to the
  `master_sha256` of PROD's ledger for that last draw. If the last draws are not the same after all, the common
  draws are compared whole (dates, drawn order, Powerball or supplementaries) by a check the owner runs, and the
  timing is written down; unequal files are never called SAME.
- **If a game fails:** a game already done stands, and only the failed game is unaccepted. A STOP saying the site
  no longer shows the whole history is told apart from a passing fault of fetching or checking; neither is retried
  or worked around, and there is no other source. **C passes only if both games pass both runs,** unless the owner
  decides otherwise; a failure goes to him before any install (it changes phases D and F).
- Afterwards: both sets kept until the reviewer has read the evidence; then only those paths deleted.

### Phase B: the installs, after phase C (the owner; task files of owner's steps, as T043 to T045)

- Between two draws; DEV, then QA, then PROD, each on its own GO. The INFRA flag made after the last wording change.
- **Each install runs its job with `--no-update`** (as on 7 December). The owner's ordinary run with the updater
  comes afterwards, separately; its new ledger line (updater 0.4) is expected only if the site does not STOP
  [OP-B02].
- **DEV:** preflight; the backup; `Make_Installable.bat ALL INFRA`; DEV's own job: `REBUILD: everything`, 10 of 10
  workers VERIFIED, `The job finished.`; **`compare_science_with_backup.py` against the backup before: `RESULT:
  SAME`**, MADE_LATER allowed; `Run_Reports.bat`; no lock.
- **QA and PROD** (the comparison tool is DEV's only, and is not pointed at them): preflight with the settings
  checked; `Install.bat <tree>` (its backup, its own job under `--no-update`): `REBUILD: everything`, 10 of 10
  VERIFIED, `The job finished.`, `Install finished`; then, as T044 and T045 did: the accepted results' bytes and
  versions unchanged by the install; the counts of forecasts, scores and OV-1 lines equal to DEV's for the same last
  draws; the methods' flags and the series' start draws as before; the fingerprints those of RAT-158; no lock. This
  is a check by counts and records, weaker than DEV's direct SAME, and is said so. A per-tree exact comparison would
  need its own reviewed procedure; none is planned.
- Also looked at: the two extra Powerball report files QA had against PROD after the last installs (entry 812).
- **Recovery:** QA or PROD: `Restore.bat <tree> <its backup before the install>` (the backup checked first), then
  its own Python made again and its job under `--no-update` (the manual's section 7); a restore is complete only
  when that job ends well. DEV is not restored by `Restore.bat`: its software is Git's, and stepping back is a
  separate set of owner's steps that Claude writes and the reviewer reads (the earlier commit; DEV's data by
  `Copy_From_PROD.bat data DEV`, as the manual's section 7 says), nothing reset blindly and the backup kept. PROD is
  installed last, so a fault found in DEV or QA never reaches it.

### Phase D: self-repair, MANDATORY (R-034), its installs included [OP-C03]

- After C and B: its own focused specification, on Fable; the reviewer's review; the owner's ratification; the
  build; the suite; a Windows scratch qualification by the runner as far as its rulebook allows; the owner's own
  exercises of the repairs in throwaway trees with planted damage (the runner never runs the updater); then **its
  installs in DEV, QA and PROD, with the normal-operation checks after each. D is complete only when it is installed
  in all three.**
- Which comparisons and rebuilds it needs is decided by its real fingerprints: an updater-only change needs no
  engine rebuild and no SAME of the science; a change to the engine does.
- Its own case matrix is added to section 2 when its specification is ratified: a proved restoration; a baseline
  established again with no checksum (case G); a conflicting known accepted draw, which STOPs; the warnings, the
  evidence kept, the method flags, the reader's strictness, interruptions. No real tree is damaged to show it.

### Phase E: the consolidation and gap review, MANDATORY (the owner, entries 853 and 855)

- **After C, B and D are complete and qualified, self-repair installed in all three trees.** Both AIs together, in
  turns in one shared document (one writer a turn, entry 558): **the reviewer opens with its own independent review;
  Claude answers; turns until both agree, or set out plainly where they do not;** then to the owner.
- It covers: what was achieved against the aims, decisions and agreements of the recent discussions, each marked
  fulfilled, partial, deferred or an owner-accepted risk; the qualification and installs actually made; omissions,
  shortcomings, unintended consequences, remaining limitations; chances to simplify operation; and how far the
  owner's "it just works" aim is met, subject to scientific correctness and reliability.
- **It gives no authority for further work.** Every recommendation waits for the owner's decision.

### Phase F: the ZIP work and the i5-4670's own PROD (parked; U)

- Not designed here. When it resumes (Claude's turn 8 of the ZIP log), its rows are added: the bundle and its
  checks; a fresh no-data install on the i5 (a first fill, F5, and the time of a whole rebuild there); the Python
  environment made again on another PC; a second, independent PROD; releases kept apart from backups and data; the
  short project package list and the one installer (the owner's Q4); and only what is agreed.

## 4. Questions for the owner, with both AIs' recommendations

1. **Phase A as two tasks** (T046 = A1 and A2; T047 = A3 and A4)? Both recommend yes: each short enough to read whole,
   and a STOP in one does not hold up the other.
2. **The stale-lock rehearsal (A5)?** Owner-only and optional. Both: yes if you want to see the procedure work once
   before you need it; otherwise waive it, and it stays "written, never tried".
3. **A live refusal check after C (a half pair, no search)?** Both recommend no: the suite proves it, and self-repair
   replaces most of it soon. If you want it, you alone, after C has passed.
4. **The one wording-only commit before A?** (Entry 851's two editorial notes; the example settings file's comment
   behind RAT-155, M65-03.) Both recommend yes, on its own GO, read by the reviewer before T046, the software then
   pinned. The updater's and the launchers' fingerprints change; the engine's does not; no extra recalculation.
5. **Your full-project USB backup's restore?** Both recommend leaving it outside this plan; it stays untested.
6. **C before B?** Your choice of entry 854, agreed by both.

## 5. Not in this plan

Any change to the science; a new tool or new development to fill a row; any test made only to fill a row; any
contact with the website by either AI or the runner; any change to the runner's rulebook or permissions.

END.
