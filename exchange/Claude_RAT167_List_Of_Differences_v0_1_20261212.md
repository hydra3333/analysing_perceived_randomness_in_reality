# RAT-167: the list of differences, for the owner's approval (v0.1)

12 December 2026, 13:31. Written by the Claude web chat (begun on Fable 5.2, finished on Opus 5.5 when Fable ran out).
**The new rule (the owner, entry 1036):** every paper put to him for approval carries a short plain list of each
place where it differs from something he decided or was shown before; he approves that list, not only the paper.
This is that list for the corrections of 12 December 2026 (entries 1034 to 1040). Both AIs check it for accuracy
and completeness before it goes to him.

**What he is asked to approve:** each line below. The papers that carry them are the candidates S7 v0.7, the
baseline v1.4 and the amended frame, S1, S6, S8 and cross-check (named in the covering entry); each says in its
header what changed. Nothing else in the ratified design (RAT-163 to RAT-166) changes.

## A. Changes in what the system does

1. **Which Python runs an install or a copy: back to his decision of entry 934.** The first stage runs on the PC's
   own Python (standard library only): it checks the release, the backup if any, the target and the scope; shows
   a short preliminary plan if the tree's `.venv` is not ready; and, only then, under the tree's lock and after
   backing up an established tree, puts in the four environment pairs and stops with instructions. Everything else
   (the full plan, the install or copy, the statuses, the installed record, the tree's job) runs on the **tree's own
   `.venv` Python**, using the release's code, never the tree's old code and never a backup's code. *Was:* the
   whole installer on the PC's own Python (the ratified design, which he had not decided).
2. **When the `.venv` is missing or not right, the installer stops and is run again.** It never sits waiting at a
   question (a waiting window would hold the tree's lock while he rebuilds). He deletes and rebuilds `.venv` with
   the latest environment scripts the release put in, then runs the same command (entries 934, 1039). No program
   deletes or builds a `.venv`. *Was:* the same, but on the PC's own Python throughout.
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
   with another backup or restores the backup made before the pause. *Was:* every check of the source before
   anything was written (possible only on the PC's own Python).
7. **Checking a backup has two forms.** `Copy_From_Backup --check <backup>` checks the ZIP's paths and CRCs and shows
   the facts (role, release, engine) on the PC's own Python, with no tree, so a backup can be checked for a restore
   when no tree is healthy; it says that the results pairs were NOT checked. `--check <backup> <tree>` also checks
   each game's results pair, using that named tree's `.venv`, and says so. Neither says the backup's stored
   calculations are current; neither refuses a backup on its pairs; no tree is ever borrowed unasked. *Was:* one
   form, which checked the pairs on the PC's own Python.
8. **A package installed in a `.venv` but not on the list is a warning only** (his decision, entry 1036, L2): at the
   start of every command; at an install or copy (never a reason to pause); in `Make_Release` (never a reason to
   refuse); and in the dependency script and its VERIFY (never a reason to report failure). A missing or wrong
   listed package, or another Python, keeps today's consequences. *Was:* an extra package counted as a difference
   everywhere (the reviewer's B2-B02 in build B1, batch 2).

## B. Choices kept as built, now his decisions (entry 1036, 1038)

9. **A software difference in a QA or a PROD stays a STOP** for every command but Backup (L1, kept). His earlier
   wording allowed "warns or stops as fits".
10. **A backup has no facts file;** its facts are read from its contents and its name (L3, kept). What he was shown
    on 10 December said a backup "carries simple facts about itself".
11. **Backup and transfer folders stay on a local drive** (L4, his decision of 13:13, entry 1038: "ok no network
    share"). Nothing is scheduled for it.

## C. Wording corrected to decisions already made (no change in behaviour)

12. **Text files (baseline REQ-04):** the stale words "the chained record files with their LF form" are replaced by
    his standard RAT-142: every text file of a tree, the `.jsonl` lists included, is CRLF on disk; LF is only the
    form records take inside the program for hashing (the reviewer's DP-D01).
13. **A lost record of which reports were asked for (baseline REQ-12; the frame, point 5):** "all ranking reports"
    is replaced by what S4 does and he accepted at RAT-163: if evidence of earlier reports survives, all ranking
    reports; if none survives, what was asked for (LAST), with the commands that bring back the rest named
    (DP-D02).
14. **Release tests (baseline REQ-36):** "a wrong, damaged or unsafe release refused" is replaced by what RAT-164
    left: a release whose unpacked files differ from its own list or DEV's approval is refused; the ZIP's own bytes
    are not checked; backups keep their path-and-CRC check (DP-D03).
15. **Older ledger lines damaged (baseline appendix B, row 48):** "a refetch" becomes "a refetch, if the damage is
    noticed"; older damage that is not noticed stays an accepted limit, as the risk register had it (DP-D04).
16. **Retire when results cannot be read (the cross-check, section 6; the frame's command table):** "a retire waits
    until every game's results can be read" is replaced by what S5 does: a game with no results yet gets its draw
    later; only a game whose results are there but cannot be read refuses a retirement; a reinstate needs no
    results (DP-D05).

## D. How these came to be found, said once

The owner found line 1 on 12 December by asking why the installer had to run on the PC's own Python. Both AIs then
reviewed the whole design against his recorded decisions (`exchange/Claude_Design_Deviation_Review_v0_1_20261212.md`;
`exchange/ChatGPT_Independent_Design_Provenance_Audit_20261212.md`) and agreed this list
(`exchange/Claude_Consolidated_Findings_And_Draft_Corrections_Plan_v0_1_20261212.md`, with the reviewer's
qualifications of entry 1040). Lines 1, 5 and 8 also correct the baseline v1.2, which carried them without marking
them as his decisions.

END.
