# RAT-167: the list of differences, for the owner's approval (v0.3)

12 December 2026. Written by the Claude web chat on Opus 5.5 (v0.1 was begun on Fable 5.2). **v0.2 (step 2e):** v0.1
with the reviewer's corrections R167-B01 to B04, C01 and C02, and the owner's decisions of 12 December on the BAT
rule (decision log entries 1042 to 1045); lines 1, 2, 6 to 13 and 16 amended; lines 17 to 20 added (section D);
v0.1's section D, corrected, is now section E. **v0.3:** line 20 completed (the reviewer's R167-R1-03); the papers
named below are S7 v0.7 r2, the frame v0.9 r2, S8 v0.7 r2 and the cross-check v0.6 r2, with the others at r1.

**The new rule (the owner, entry 1036):** every paper put to him for approval carries a short plain list of each
place where it differs from something he decided or was shown before; he approves that list, not only the paper.
This is that list for the corrections of 12 December 2026 (entries 1034 to 1045). Both AIs check it for accuracy
and completeness before it goes to him.

**What he is asked to approve:** each line below. The papers that carry them are the candidates S7 v0.7 r1, the
baseline v1.4 r1 and the frame v0.9 r1, S1 v0.7 r1, S6 v0.5 r1, S8 v0.7 r1 and the cross-check v0.6 r1 (named in
the covering entry); each says in its header what changed. Nothing else in the ratified design (RAT-163 to RAT-166)
changes.

## A. Changes in what the system does

1. **Which Python runs an install or a copy: back to his decision of entry 934.** The first stage runs on the PC's
   own Python (standard library only): it checks the release, the backup if any, the target and the scope; shows
   a short preliminary plan if the tree's `.venv` is not ready; and, only then, under the tree's lock and after
   backing up an established tree, puts in the environment scripts and stops with instructions. Everything else of
   the install or copy (the full plan, the change itself, the statuses, the installed record) runs on the **tree's
   own `.venv` Python**, using the release's receiver code, never the tree's old code and never a backup's code; if
   that second stage finds the environment not ready after all, it refuses, changes nothing and never pauses. **The
   tree's job that follows runs the tree's own newly installed code on its own `.venv`.** *Was:* the whole installer
   on the PC's own Python (the ratified design, which he had not decided).
2. **When the `.venv` is missing or not right, the installer stops and is run again.** It never sits waiting at a
   question (a waiting window would hold the tree's lock while he rebuilds). He rebuilds `.venv` with the latest
   environment scripts the release put in (in a fresh tree he makes it; in an existing tree he deletes the old one
   first), then runs the same command (entries 934, 1039). Neither start program, nor the receiver, nor any
   ordinary command deletes, makes or fills a `.venv` by itself. *Was:* the same, but on the PC's own Python
   throughout.
3. **An older release or older software needs `--older` before the pause changes anything,** even the
   environment scripts. *Was:* asked at the same point, but the order around the pause was not said.
4. **`--show` when the `.venv` is not ready** shows only the preliminary plan (what the pause would put in, and
   why), says that the full plan cannot be shown until the `.venv` is ready, and writes nothing at all. *Was:* the
   full plan always (possible only because everything ran on the PC's own Python).
5. **`Copy_From_Backup` stays a start program of the unpacked release** (his decision of 12 December, entry 1036;
   the reviewer concurring). So every copy, a copy of PROD's data into DEV included, needs an unpacked release at
   hand. *Was, in what he was shown on 10 December:* the receiving tree's own copy command (ZIP requirements v0.9,
   section 3; baseline v1.1, appendix D note 6).
6. **A copy of software or of both whose `.venv` must pause:** everything that needs no `.venv` is checked first
   (the ZIP, the backup's role and scope, its software against its installed record, `--older`); the pause puts in
   only the environment scripts from that already checked software; after his rebuild, the results pairs (and, for
   both, each game's record) are checked before any software or data is replaced. A backup that fails then is
   refused: the tree keeps its old software and data, with the new environment scripts, and he runs the copy again
   with another backup or restores the backup made before the pause. **A copy of data alone never pauses:** a
   target whose `.venv` is not at its own list is refused with instructions. *Was:* every check of the source
   before anything was written (possible only on the PC's own Python).
7. **Checking a backup has two forms.** `Copy_From_Backup --check <backup>` checks the ZIP's paths and CRCs and shows
   the facts (role, release, engine) on the PC's own Python, with no tree, so a backup can be checked for a restore
   when no tree is healthy; it says that the results pairs were NOT checked. `--check <backup> <tree>` also checks
   each game's results pair, using that named tree's `.venv`, and says so; if that `.venv` cannot run the check, it
   says the pair check was not completed. Neither says the backup's stored calculations are current; neither
   refuses a backup on its pairs; no tree is ever borrowed unasked. *Was:* one form, which checked the pairs on the
   PC's own Python.
8. **A package installed in a `.venv` but not on the list is a warning only** (his decision, entry 1036, L2): at the
   start of every command; at an install or copy (never a reason to pause); in `Make_Release` (never a reason to
   refuse); and in the dependency script and its VERIFY (never a reason to report failure). One rule throughout: a
   `.venv` is at the list when its Python is the listed version, every listed package is installed at its listed
   version, and nothing is inconsistent; a missing or wrong listed package, another Python, a failed install or an
   inconsistency keeps today's consequences; nothing removes an extra package. In B1's code the dependency script
   then warns about an extra package and ends 0 when all else matches (part of B1's fix, line 20). *Was:* an extra
   package counted as a difference everywhere (the reviewer's B2-B02 in build B1, batch 2).

## B. Choices kept as built, now his decisions (entries 1036, 1038)

9. **A software difference in a QA or a PROD stays a STOP** for every command but Backup (L1, kept), now written
   into REQ-22. His earlier wording allowed "warns or stops as fits".
10. **A backup has no facts file;** its facts are read from its contents and its name (L3, kept, his express
    confirmation of entry 1036); a fact that cannot be read stays unknown. What he was shown on 10 December said a
    backup "carries simple facts about itself".
11. **Backup and transfer folders stay on a local drive** (L4, his decision of 13:13, entry 1038: "ok no network
    share"), now written into REQ-30. Nothing is scheduled for it.

## C. Wording corrected to decisions already made (no change in behaviour)

12. **Text files (baseline REQ-04):** the stale words "the chained record files with their LF form" are replaced by
    his standard RAT-142, by reference and with its exception: every text file of a tree, the `.jsonl` lists
    included, is CRLF on disk, except a Linux shell script (`.sh`), which is LF; LF is only the form records take
    inside the program for hashing (the reviewer's DP-D01).
13. **A lost record of which reports were asked for (baseline REQ-12; the frame, point 5):** "all ranking reports"
    is replaced by what S4 does and he accepted at RAT-163: if evidence of earlier reports survives, all ranking
    reports; if none survives, what was asked for (LAST by default), with the commands that bring back the rest
    named; an ALL, a DRAW n or `--workbooks` asked for is made as asked (DP-D02).
14. **Release tests (baseline REQ-36):** "a wrong, damaged or unsafe release refused" is replaced by what RAT-164
    left: a release whose unpacked files differ from its own list or DEV's approval is refused; the ZIP's own bytes
    are not checked; backups keep their path-and-CRC check (DP-D03).
15. **Older ledger lines damaged (baseline appendix B, row 48):** "a refetch" becomes "a refetch, if the damage is
    noticed"; older damage that is not noticed stays an accepted limit, as the risk register had it (DP-D04).
16. **Retire when results cannot be read (the cross-check, section 6 and P8; the frame's REQ-13 line and command
    table):** "a retire waits until every game's results can be read" is replaced by what S5 does: a retirement
    refuses for unreadable results only where it needs a new boundary in that game; an existing valid boundary is
    kept without reading them; a game with neither results file nor ledger gets its boundary later; a game whose
    pair is there but unusable is not such a game; a reinstate needs no results (DP-D05).

## D. The BAT rule, and how B1's correction is built (entries 1042 to 1045)

17. **The BAT and Python principle.** The rule recorded in entry 946 (every BAT has a Python program of its name
    beside it, even a placeholder; read as he meant it then, entry 1043) is superseded by his clarification of 12
    December: a simple BAT stands alone; real logic goes into Python where practical, in a program that need not
    share the BAT's name or lie beside it; no placeholder or intermediate program only for uniformity (his P1).
    *Was:* entry 946 (the frame, point 1; S1 section 1; S6 section 4).
18. **The launchers made simpler.** The two unused Python placeholders (`activate_venv.py`, `deactivate_venv.py`)
    and the nine Python intermediaries (`Run_Research.py`, `Run_Reports.py`, `Run_Results_Updater.py`, `Backup.py`,
    `Retire_Method.py`, `Reinstate_Method.py`, `Make_Installable.py`, `Who_Uses.py`, `Make_Release.py`) are removed;
    the two environment pairs (`create_venv`, `install_upgrade_dependencies_into_venv`) and the two release start
    pairs (`Install_Release`, `Copy_From_Backup`) are kept; the ordinary and DEV launchers start their command
    programs directly with their words, as before B1. A fresh tree's pause puts in six environment files and the
    two example settings files. Some faults of a damaged command program then show Python's own error and exit code
    instead of a plain refusal (his P2). *Was:* every BAT with a Python program of its name.
19. **The engine's fingerprint, and no separate proof for this change.** Removing eight names from the
    engine-resident list of launcher files changes the engine's fingerprint; DEV makes everything again, once, the
    next time it runs its job. No scientific logic is intended to change. *Was:* the manual's section 6.3 (binding)
    requires the full proof before a pull that changes the engine. *Now, for this change only:* both AIs cold-read
    the complete engine difference against the accepted B1 engine (`f4be2260`, `c02ca880...`) during the fix's
    review; if both find no calculation affected, no separate proof is made; if either finds a possible effect, the
    proof is reconsidered. The rule itself is unchanged for every other engine change (his P3).
20. **A fix of B1 first.** The corrections to B1's accepted code (lines 8, 17 to 19) are built, reviewed and
    accepted as a fix of their own before B2 is reworked, with one more review round (his P4, entry 1045). It also
    reverses B2's reader change (`a67db2a2`), so that the engine is B1's but for the list of line 19. Because B2's
    unreviewed code is already on main, the fix changes B2's files only where they name what it removes
    (`Make_Release.py` removed; the environment list in `installer\layout.py`; B2's tests). The handovers are
    updated before the next step (his P4). *Was:* three build stages, B1, B2 and B3 (S8 section 3).

## E. How these came to be found, said once

The owner found line 1 on 12 December by asking why the installer had to run on the PC's own Python. Both AIs then
reviewed the whole design against his recorded decisions (`exchange/Claude_Design_Deviation_Review_v0_1_20261212.md`;
`exchange/ChatGPT_Independent_Design_Provenance_Audit_20261212.md`) and agreed lines 1 to 16
(`exchange/Claude_Consolidated_Findings_And_Draft_Corrections_Plan_v0_1_20261212.md`, with the reviewer's
qualifications of entry 1040). Lines 1 and 5 also correct the baseline v1.2, which carried them without marking them
as his decisions; line 8 came later, from the review of build B1 (the reviewer's B2-B02), and became his decision L2
(entry 1036). Lines 17 to 20 came from the reviewer's review of the candidates, after he questioned the Python
programs beside the environment scripts (entry 1042), from both AIs' independent reviews of every BAT and its Python
program (`exchange/Claude_BAT_Python_Simplicity_SubReview_And_RAT167_Answer_v0_1_20261212.md`; the reviewer's step
2c, entry 1044; `exchange/Claude_Step2c_Reply_And_Decisions_P1_to_P4_v0_1_20261212.md`) and from his decisions P1
to P4 (entry 1045).

END.
