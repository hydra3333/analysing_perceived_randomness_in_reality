# The one integrated design, section S5: retire and reinstate (v0.4)

10 December 2026, 22:52. Written by the Claude web chat on **Opus 5.5 (High)** (the owner's plan, entry 963; the
reviewer applies extra vigilance). The fifth of the eight sections of the agreed simple frame
(`exchange/Claude_Integrated_Design_Simple_Frame_v0_6_20261210.md`, point 6). It is not approved alone. No code is
written and nothing is authorised on any PC.
**v0.2, 10 December 2026, 23:37, on Fable 5.2: the corrections of the reviewer's whole-design review
made (WD-B03; `exchange/Claude_Whole_Design_Review_Response_v0_1_20261210.md`); nothing else changed.**
**v0.3, 11 December 2026, 00:09, on Fable 5.2: the reviewer's focused review and Claude's check of
every existing command (WD-B09, X-03):
`exchange/Claude_Focused_Review_Response_And_Command_Check_v0_1_20261211.md`.**
**v0.4, 11 December 2026, 00:24, on Fable 5.2: the reviewer's confirmation review (WD-B11):
`exchange/Claude_Confirmation_Response_WD_B11_B12_v0_1_20261211.md`.**

## 0. What this section implements, and from where

| Decided approach (in plain words) | Source |
|---|---|
| Two commands, in DEV, QA and PROD alike, each acting only on the tree it is run in, under its lock, with a backup before a real change: retire a method; reinstate a method. Status is per method (family and variant) | REQ-13; proposal 11; entries 910, 913, 933 |
| A retirement starts at that tree's own next draw, for each game; a game with no results yet takes its draw when it has them; never guessed | REQ-13; proposal 11; SF-C03 |
| Repeating an unchanged state is harmless and keeps a valid boundary; a method that is not installed is refused; either command settles a garbled retirement file | REQ-13; proposal 11 |
| Each says "this tree only: the next release from DEV may change it", and what work is now owed and which command does it; neither touches the network or another tree | REQ-13; proposal 11; SF-C03 |
| In DEV the owner runs the same command and commits; a release carries every method's status, and an install makes the tree agree, by the same code | REQ-13, REQ-20; proposal 11; Z06 |
| Reinstating the same version is as if the method had never been retired; a new version counts afresh | REQ-14; proposal 23; entry 916 |
| Nothing is put back from a record; the next job's notice tells of a start or retirement that differs, claiming no cause | REQ-15 (RAT-162) |
| Retiring a whole family in one command may be offered as a convenience | baseline appendix D, note 5 |

## 1. The two commands

`Retire_Method` and `Reinstate_Method`, each a thin BAT with its Python program (S1), in every tree. Each takes one
method (`family/variant`) or one family (all its variants); `--show` says what would be done and writes nothing.
**For a family, every member is planned first:** if any member would be refused, the command refuses whole, before
anything is changed; then one backup is made before the first change, not one for each member. If a file cannot be
written part-way, the command stops, names the members changed and those not, and ends as failed; it is run again.
They start as every ordinary command starts (S1): settings, own Python, the lock, the installed software, the
environment, the game definitions.

**Retire,** for each method named:
1. The method must be installed in this tree (in a QA or a PROD, listed in the installed record; in DEV, a method
   folder found by its declaration): refused otherwise.
2. **A valid boundary is never moved.** If the method's retirement file can be read, every game's draw it already
   holds is kept exactly as it is, however often the command or a release is repeated; only a game that has no
   draw in it is looked at in step 3. A file that is read but is not a valid retirement file (garbled) holds no
   boundary that can be known, so every game is looked at. A file that is there but cannot be reached (the disk,
   permissions) is neither: the command stops, changing nothing.
3. For each game still to be given a draw: if its accepted results can be read, the draw after the last one held; if
   the game has no results file and no ledger, no draw now (it settles at the game's first job, as today); if the
   game has results that cannot be read as an accepted pair, the command refuses, changing nothing (a draw is never
   guessed).
4. **The retirement itself is the change.** If the method already has a valid retirement file and no game can be
   given a draw it lacks: nothing is changed, and it says so. Otherwise (no file yet; a garbled file; a game that
   can now be given its draw) the tree's own backup is made (a failed backup stops it, nothing changed); then the
   retirement file is written whole, in today's form: the draws kept, the draws added, and the reason (a valid
   file's own reason is kept; for a new retirement, the owner's words or, without any, today's plain default).
   **It is written even when no game has results yet** (a fresh tree): a retirement file that names no draw for a
   game is valid, as today, and the research job gives that game its draw when it first has accepted results. An
   empty file the owner makes by hand still retires a method from now on, as today. A garbled file is settled this
   way, from the draws as they are known now (its old boundaries are not guessed).

**Reinstate,** for each method named:
1. The method must be installed: refused otherwise.
2. If it has no retirement file: nothing is changed, and it says so.
3. Otherwise (a valid or a garbled file): the tree's own backup is made (a failed backup stops it); then the
   retirement file is removed. The method's start file is not touched. Reinstating asks nothing of the results:
   removing a retirement needs no draw, so unreadable results do not refuse it. A retirement file that cannot be
   reached stops the command, as in retire. Deleting the file by hand still brings a method back, as today.

**Each ends by saying:** what was changed in this tree; "this tree only: the next release from DEV may change it";
what the next research job will do (retire: drop the method's lines from its retirement draw on; reinstate: forecast
and score the draws it missed, labelled as made after their results, and count it again in both summary series); that
the reports follow; and that `Run_Research.bat` does it (or the next scheduled run). In DEV it adds: commit the change,
so that the next release carries it.

## 2. What follows in the tree

- The commands change only the one small file of each method named. They fetch nothing, calculate nothing, touch no
  report, and reach no other tree.
- The status files lie outside every fingerprint, so a retire or reinstate never makes the installed software differ
  from its record.
- **The next research job** (S3) does the rest: it drops a retired method's lines from its retirement draw on; it
  fills a reinstated method's missed draws; both summary series follow by their normal rules; it gives its notice of
  the difference from its last record, as for any change (RAT-162). A reinstated method of the same version keeps its
  start draw, so it counts as if it had never been retired (REQ-14); a new version starts afresh, as today.
- **A release** carries every method's status by name; the receiver (S7) makes each named method's status agree,
  by calling this same code as a function inside its own operation, under the lock it already holds and after the
  backup it has already made (it does not start these commands, take a second lock or make a second backup): a
  method the release marks retired, and which is active in the tree, is retired from that tree's own next draw with
  the reason DEV recorded for it (the words only; a release never carries a draw); one it marks active, and which
  is retired in the tree, is reinstated. **A status that already agrees is left untouched** (entry 913): a method
  validly retired in both keeps its boundaries in every game and its own reason, a deferred draw being filled in
  as usual. The release's reason is used only where the install itself makes a retirement or settles a garbled
  file; no install changes a reason alone. A method the release does not name is left as it is; an absent retired
  method is not installed merely to retire it.
- If a command is interrupted, it is run again (RAT-162).

## 3. What the other sections rely on from here

| Section | Relies on |
|---|---|
| S1 | both are ordinary commands, starting as S1 says |
| S3 the research job | the retirement file as the commands leave it; the job does the dropping, the filling and the notice |
| S7 the receiver | it changes statuses only through this code, with its own copy of it, under the same lock |
| S8 messages and tests | the closing words of section 1; tests on invented data, both games: retire with both games, with one game without results, refused with unreadable results; a repeat that changes nothing; a garbled file settled by either; reinstate of the same version (start kept; missed draws filled as made after; both series); a family; `--show` writes nothing; a release making statuses agree |

## 4. Checked against the prior decisions

- Proposal 11, entries 910 and 913, REQ-13: section 1; every tree, its own tree only, lock and backup, next draw per
  game, deferred where no results, never guessed, refused if not installed, repeats harmless, garbled settled, the
  closing words; in DEV, commit.
- Entry 933: status per method; a family is only a convenience over its methods.
- Proposal 23, entry 916, REQ-14: section 2; the start kept; the missed draws filled and labelled; both series.
- REQ-15 as amended (RAT-162): no record of the command is kept for the job; the job's plain notice.
- Z06, REQ-20: the release's statuses applied by the same code; a matching status keeps its boundary; methods not
  named are left alone.
- SF-C03: the absent and the unreadable results distinguished; no network, no other tree.

## 5. Points for the final cross-check

- **P8.** A retirement for a game whose results are unreadable is refused for the whole command rather than written
  for the other game alone: simpler, and the owner sees the fault at once.

END.
