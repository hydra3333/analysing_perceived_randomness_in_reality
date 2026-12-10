# The one integrated design, section S3: the research job (v0.5)

10 December 2026, 22:48. Written by the Claude web chat on **Opus 5.5 (High)** (the owner's plan, entry 963; the
reviewer applies extra vigilance). The third of the eight sections of the agreed simple frame
(`exchange/Claude_Integrated_Design_Simple_Frame_v0_6_20261210.md`, point 4). It is not approved alone. No code is
written and nothing is authorised on any PC.
**v0.2, 10 December 2026, 23:10, on Fable 5.2: the corrections of the final cross-check made
(`exchange/Claude_Integrated_Design_Final_Cross_Check_v0_1_20261210.md`); nothing else changed.**
**v0.3, 10 December 2026, 23:37, on Fable 5.2: the corrections of the reviewer's whole-design review
made (WD-B01; `exchange/Claude_Whole_Design_Review_Response_v0_1_20261210.md`); nothing else changed.**
**v0.4, 11 December 2026, 00:09, on Fable 5.2: the reviewer's focused review and Claude's check of
every existing command (WD-B07, WD-B08, X-01):
`exchange/Claude_Focused_Review_Response_And_Command_Check_v0_1_20261211.md`.**
**v0.5, 11 December 2026, 00:24, on Fable 5.2: the reviewer's confirmation review (its readings of WD-B07 and X-01):
`exchange/Claude_Confirmation_Response_WD_B11_B12_v0_1_20261211.md`.**

## 0. What this section implements, and from where

| Decided approach (in plain words) | Source |
|---|---|
| The science rules stand: N-1 isolation (metadata, seed and digest included); games never pooled; TOP and WORST from one ranking of the same frozen method and model; the draw number the only time axis; no new holdout; both summary series exploratory, with no error bound; only approved software; the sealed Mode H records never altered; no method's calculation changed for the sake of ZIPs | REQ-03; proposal 25; SF-C01 |
| Truthful timing: a line computed when its target's result was already on file in this tree is labelled so; a forecast for the next draw is not; that label is provenance, and nothing is engineered to preserve when a line was computed | REQ-03; entry 959 |
| Every draw hole is filled: a draw missing where one should be in a method's stored forecasts or scores is calculated; only what is affected is made again; a missing score list is filled without discarding valid forecasts; a whole method where that is the simple sound way. Not holes: a draw a method properly declined, a draw not yet scored, draws before enough history, draws after retirement | REQ-08; proposal 4; SF-C02 |
| Nothing is made again solely because a repair of the results happened; the ordinary checks decide; if the draws are unchanged and the stored work passes, it is kept | REQ-05 (RAT-162); entry 961 |
| Owed work is what the stored work shows to be missing or unsupported; a job run without fetching may finish owed calculations; a job never ends clean over unfinished or unsupported work within its scope, and never certifies unsupported work as current | REQ-09 (RAT-162) |
| Before a job replaces its record of what it last computed, it compares the disk with that record, read before anything removes it, and before any destructive invalidation; a method whose stored work differs is recalculated; it is not a promise to detect everything; a move changes nothing; no tree identity; deliberate changes are never "repaired" back | REQ-10; proposals 6, 24; SF-C02 |
| A start or retirement that differs from the record is a plain notice naming what the record held and what the file holds, claiming no cause, with the remedies; nothing is put back (option A); a garbled retirement file passes the method over and the run is not clean; a garbled start warns even with no record; a first establishment, a new version or a game with no draw yet is ordinary information | REQ-10, REQ-15 (RAT-162); entries 925, 961; SF-C03 |
| Reinstating the same version is as if the method had never been retired: it keeps its start; its missed draws are forecast and scored, labelled as made after; it counts in both summary series by their normal rules; a new version counts afresh | REQ-14; proposal 23; entry 916 |
| A deleted method's stored work, the summary series or the job's record is made again and said; deleting is a supported fix | REQ-11; proposal 7 |
| Each computed line records the PC it was computed on, beside today's role and folder; old lines read "PC not recorded"; copied lines keep theirs; everything that reads lines keeps reading old ones | REQ-29; entry 929 |
| An engine change, or the owner's explicit rebuild of everything, remakes both games, as today | REQ-05; REQ-10 |

## 1. What stays exactly as today

The calculation itself and every rule of the science; the worker processes and their safeguards (a job ends only the
workers it started, and keeps the lock when it cannot prove them gone); fetching first with the updater unless run
without fetching, and a website STOP ending fetching for both games in that job; the readers of the lists (a list
that cannot be read, does not follow on, or was made by other files or another version is made again); the engine
fingerprint rule; the explicit `--rebuild` and `--rebuild-all`; the two summary series made again at every job from
the methods' work; the record written only when a game's work is done; the job log, the after-job backup, the start
of the reports, and the exit codes.

## 2. The order of a job

1. **The start of every command** (S1): settings, own Python, the lock, the installed software, the environment,
   the game definitions.
2. **Look, before anything is changed,** for every game whose stored work this job may change or delete: the
   games it will work, and both games when the engine has changed or `--rebuild-all` is given, even in a job for
   one game. For each: read the job's last record (`SCIENCE_IDENTITY.json`), if there is one; read each method's
   start and retirement files as they now stand; read the identity (size and SHA-256) of each method's two lists.
   Compare them (section 3) and keep the findings. Nothing is written in this step. **A file that is there but
   cannot be reached (a fault of the disk or of permissions, as distinct from a file that is missing or whose
   contents are wrong) is a true stop for that game, found here:** nothing of that game is deleted or changed in
   this job; the other game goes on; the run is not clean. **One exception, when the whole tree's work is to be
   deleted (step 3):** the engine's marker (`results\research\INFRASTRUCTURE`) speaks for the stored work of both
   games together, so that deletion is all or nothing. If the look finds such a file in either game, the job
   refuses before it deletes anything or works any game, leaves the marker as it is, names the file and the remedy
   (put the drive or the permissions right, then run again), and ends as refused. Old-engine work is thus never
   left standing under a new engine's marker. This is a check made beforehand, not a transaction: if the deletion
   itself then fails part-way, the job stops with the marker not advanced, and the next run deletes again, as today.
3. **The invalidations that apply to the whole tree,** as today: an engine change (the engine in the tree is not
   the one the marker names, or work is stored and nothing says which engine made it), or `--rebuild-all`, deletes
   the stored work of both games, the lists of methods not installed here and both summary series included, never
   the accepted results; the marker is set to the engine now in the tree only when that deletion is complete, as
   today. `--rebuild` deletes the named methods'. A job run with `--game` for one game still deletes both games'
   work on an engine change, and the other game is filled by the next job that works it, as today. **A game's
   record goes with the work it describes:** when this step deletes stored work of a game, that game's record is
   removed with it (step 2 has already read it), so no earlier record is ever taken as current for work that is
   gone. A repair of the results alone never invalidates a whole game; an explicit rebuild still does.
4. **For each game,** as today: fetch new results (unless run without fetching); read and validate the accepted
   results (a game whose results are not accepted is not worked and the job is not clean: its stored work and,
   unless step 3 removed it, its record are left as they are, and its findings are made again next time; a website
   STOP ends fetching for both games, and a game whose held pair is accepted is still worked from it, not clean);
   remove the record; settle the start and retirement files (a start written
   where none is; a retirement's missing draw for this game given the next draw); act on the findings of step 2
   (section 3); **the one check** (section 4); fill every hole; make both summary series; write the new record;
   say the notices and warnings; start the reports.
5. **The end,** as today: the job log (with the PC and the package versions), the after-job backup, the exit code.

If a job is interrupted, it is run again. With no record left, the existing readers judge each method's lists, and
lines that follow on and are supported by the results are kept; nothing else is engineered for it (RAT-162).

## 3. The comparison with the last record (step 2), and what follows from it

Made only where a readable record for the game exists, and only for a method of the same version as the record
holds (same fingerprint). A record is evidence of what the last finished job left; it is never trusted as this
tree's own history and never used to put anything back.

| Found | Meaning | What the job does |
|---|---|---|
| A list's size or SHA-256 differs from the record | the list was changed outside a job | that method's stored work for that game is deleted and made again whole; a warning says so |
| A list the record names is missing | it was deleted (a supported fix) | the method's work is made again (a missing score list alone: filled from the forecasts, which are kept); said as information |
| The record names a start draw or a retirement that differs from the file now (missing, or another draw), or a retirement the record lacks | a change, by the owner or by loss; the job does not guess which | a plain **notice**: the game, the method, what the record held (a start is quoted as the record's counted-from draw, and the start draw that implies) and what the file now holds; "not put back"; if that is not what you meant, the retire or reinstate command in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit). The files as they now stand govern |
| A method the record does not name; a new version; a retirement with no draw yet for this game | ordinary | information |
| A retirement file that cannot be read | must be settled | the method is passed over in this game, keeping its work; a warning names the command that settles it (retire or reinstate); the run is not clean |
| A start file that cannot be read | lost | a warning (with or without a record); it is written afresh from the draw after the last held, and the method counts from there in the second summary series; its lists are kept |

- After a copy of data, the arriving record is the source tree's; after a copy of software, the arriving start and
  retirement files are the source's. Either way notices about starts and retirements are expected; the files in the
  tree govern (REQ-10 as amended).
- **After a copy of data the engine's marker is the source's too** (S7): it says which engine made the copied work.
  The job compares it with the engine in this tree exactly as at any run: the same engine, and the copied work is
  judged by the ordinary checks; another engine, or none recorded, and everything is made again, as after any
  engine change. Nothing is made again merely because it was copied.
- What the job deletes on purpose in steps 3 and 4 (an engine change, a rebuild, a new version, a retirement's later
  lines, lines the results no longer support) is never reported as a change made outside a job, because the
  comparison was made before it.
- A notice is given by the job that notices; the new record shows the state as it now is, so later jobs do not repeat
  it. An interrupted job may repeat or miss one (accepted). A notice does not make the run unclean; a warning about
  work left undone does.

## 4. The one check that deals with every hole

For each method that is not passed over, in each game, at every job:

1. **What the results still support.** Every stored forecast records the digest of the view it was made from: the
   draws before its target, as that method is allowed to see them. Every stored score can be worked out again from
   its forecast and the result held. The first forecast whose view no longer matches the accepted results, and the
   first score that comes out otherwise, are found; from each of those onwards the lines are dropped and made again.
   **A score never outlives its forecast:** when a forecast is dropped its score is dropped with it and made again
   from the new forecast, whether or not the number would have come out the same. A forecast whose own target's
   result changed keeps its forecast (its view does not include that result) and has its score made again. A
   missing or dropped score never discards a sound forecast.
2. **What a retirement excludes.** A retired method's lines for its retirement draw or later are dropped; its draws
   after retirement are not holes.
3. **What is missing.** Every draw from the method's first possible target to the draw after the last on file that
   has no line is calculated; a forecast without a score whose result is on file is scored. A reinstated method's
   missed draws are filled this way, labelled as made after their results, and count in both summary series by
   their normal rules.
4. **Where the stored work cannot be followed** (unreadable, not following on, made by other files or another
   version, a list changed outside a job), the method is made again whole for that game. That is always correct, and
   it is the fallback wherever a narrower boundary is not plainly sound. There is no patching inside a damaged list,
   and no merging. A list that cannot be reached at all (a fault of the disk or of permissions) is not damage: it
   is the true stop of step 2, met before anything of that game is deleted.

After a repair of the results (S2) this same check is all that happens: unchanged draws leave sound work as it is;
changed draws make again what depended on them (RAT-162). A method's calculation that fails gets its warning and the
run is not clean, as today; the job goes on with the others. **A failure is never stored as a result:** it writes no
line, so it can never be read later as a draw the method properly declined (a declined draw is a line the method
itself returned, with its reason, and stays a legitimate line). **A game with a failed or a passed-over method is
never recorded as complete:** its record carries, as today, the reason its second summary series stopped early, and
the reports treat such a record by their existing rules. No new record or state is kept for any of this.

Lists of methods not installed in the tree are left alone and do not count, as today; if such a method is later
installed, its lists are judged by the same readers and this same check before anything of them is kept.

## 5. The PC on each line

Each new forecast and score line records, beside today's role and folder, the PC it was computed on (its name, from
Windows; S6). Every program that reads lines reads old ones too, which show "PC not recorded". A line copied with
data keeps the PC it was computed on. The job log records the PC. The summary series' audit, which counts lines by
the role that computed them, keeps doing so; a count by PC is not added. Nothing is made again because of a PC.
DEV's comparison tool (`deploy\compare_science_with_backup.py`, the project's proof that an engine change moved no
science) treats the PC as it treats the role and folder today: a line made again may record this PC with this
tree's role and folder. That widens the tool's existing allowance for where a line was computed and adds no other:
its five named allowances and every exact comparison stay as they are (S8).

## 6. What the other sections rely on from here

| Section | Relies on |
|---|---|
| S1 | the job's step 1 is S1's start; a job started by the receiver borrows its lock by key and runs without fetching |
| S2 | the job reads the results after the updater has run for a game; a game whose results are not accepted is not worked |
| S4 the reports | the record is written only when a game's work is done; reports refuse a game without a current record, as today |
| S5 retire, reinstate | the commands only write or remove the retirement file; this job drops a retirement's later lines, fills a reinstated method's missed draws, and gives the notice |
| S6 | the PC's name, and the settings' PC for S1's warning |
| S7 the receiver | after an install or a copy into an established tree it starts this job without fetching; after a copy of data the arriving record makes notices expected |
| S8 messages and tests | the notice and warnings of section 3; tests on invented data, both games: a list changed outside a job; a list deleted; a scores list missing; each start and retirement row; a repair with unchanged and with changed draws; a reinstated method; an engine change compared first and not reported as damage; old lines without a PC read |

## 7. Checked against the prior decisions

- Proposal 25, REQ-03, SF-C01: section 1 and the science untouched; the "made after" label only when the result was
  on file; no engineering to preserve computation times (entry 959).
- Proposal 4, REQ-08: section 4, steps 1 to 4; only what is affected; the not-holes kept; a scores list filled
  without discarding forecasts; a whole method as the fallback.
- REQ-05 and REQ-09 as amended (RAT-162): no remake for the repair itself; owed work is what the stored work shows; a
  job without fetching finishes owed calculations; not clean over unfinished work.
- Proposals 6 and 24, REQ-10, SF-C02: the comparison before any invalidation, the engine's included; read before the
  record is removed and before the flags are settled; no identity; not a promise to detect everything.
- Entry 925, REQ-15 as amended, SF-C03: the notice quotes the record, claims no cause, puts nothing back; a garbled
  retirement passed over and not clean; a garbled start warned even without a record; first, new version and
  deferred as information; the remedies named (local command, next release).
- Proposal 23, entry 916, REQ-14: a reinstated same version keeps its start, fills its missed draws as made after,
  counts in both series by their rules; a new version counts afresh.
- Proposal 7, REQ-11: deleted work is made again and said.
- Entry 929, REQ-29: section 5.

## 8. Points for the final cross-check

- **P5.** Whether the summary series' audit should also count lines by PC. Not required by REQ-29; left out.
- **P6.** A list changed outside a job makes the whole method's work for that game again rather than searching for
  where it was changed: the simple sound remedy (SF-C02).

END.
