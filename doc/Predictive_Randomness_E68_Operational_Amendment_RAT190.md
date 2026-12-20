# RAT-127 operational amendment: a report for the same draw range read from another version of the results file (RATIFIED, RAT-190)

**Status: RATIFIED by the project owner as RAT-190** (20 December 2026, 16:30; decision log entry 1319: "yes I
ratify RAT-190, with the amendment line added as recommended"), as committed: the candidate
`exchange/Claude_E68_Same_Draws_Fix_Design_v0_4_20261220.md` (SHA-256
`74b528e92fceccc7de3c6c0ee6d4698629194eb5422992f3ccdcf91f563f5e7a`), passed by the reviewer (v0.3 FINAL PASS,
`65643dd8`, with the rollout clarification v0.4 writes in), with section 4's addition accepted (the TXT's
`Operational amendment:` line names RAT-190 as well), copied here unchanged below this status block.

---

# E_68: a report for the same draw range read from another version of the results file (design, RAT-190 candidate)

**Version:** v0.4, 20 December 2026: v0.3 (`eb02ef42`, entry 1317), which the reviewer passed (FINAL PASS,
`exchange/ChatGPT_E68_RAT190_Focused_Recheck_20261220.md`, `65643dd8`), with the rollout clarification it asked for
written into sections 3, 5 and 6 (the check of each tree's log and reports before any deletion, and a transition
comparison for a disputed pair), and one small addition for the owner to accept or not (section 4: the TXT's amendment
line names RAT-190). v0.1 to v0.3 are left as committed. **Written by:** the Claude web chat, as the project's designer
and coder. **Status: for the owner's ratification as RAT-190.** No code is written yet. **Model:** begun on Fable
(High), which ran out after one read-only step; written on Opus.

**What the owner asked:** "i need a fix" (15:46), after the finding of decision log entry 1314; then (15:57) "option
A modified - delete them as not useful any more".

## 1. What happens now, and why

- **The results updater, when a run finds no new draw, still adds a line to the game's ledger** (action NO_CHANGE;
  `a_p_r_i_r_DEV/src/updater/results_updater.py`, the `if not new:` branch: `version = int(last["version"]) + 1`,
  `master_sha256` the same). The results file is not touched; its ledger version goes up by one.
- **E_68's TXT report records that ledger version** (`study_e68.py txt_bytes`: `Results file ledger version and
  draws: <version>; <first> to <last>`), as RAT-127 section 5 requires.
- **E_68 never overwrites a report** (RAT-127 section 5; `write_reports`). So the run after such an update makes the
  same CSV and a TXT differing in that one value, and refuses the game (`... .txt exists with other bytes`, exit 3,
  Run_Studies.bat's WARNING). Seen in DEV at 14:58 for both games (entry 1314). A copy of the data between trees can
  change the results file's SHA-256 (and bring a lower, equal or higher version) with the same draw range: the same
  refusal (Oz Lotto, entry 1296).
- **Since RAT-188 runs the study after every clean research job, in every tree,** this happens after every run with
  the updater that finds no new draw, until a new draw gives a new report name. Nothing is damaged: the report on
  disk is kept.

## 2. The change (F1)

At the existing check of a planned report that exists with other bytes, and there only, **a planned TXT that differs
from this run's is allowed when all of these hold:**

- both planned reports (the CSV and the TXT for this last draw) exist as ordinary files (the existing name checks);
- the CSV equals this run's CSV byte for byte;
- the TXT equals this run's TXT byte for byte except for one or both of two values, each at its original place:
  - the results file's SHA-256 in `Results file SHA-256: <value>`, which must be exactly 64 lower-case hexadecimal
    digits;
  - the ledger version in `Results file ledger version and draws: <value>; <first> to <last>`, which must be a
    canonical positive decimal integer (digits only, no leading zero);
- every other byte is the same: both labels, the draw range, every CRLF and the final line end.

**How the code checks it** (the reviewer's method, R190-C03): it finds the two old values in the TXT on disk, at the
places this run's TXT gives for them, checks their form, substitutes them into this run's TXT bytes, and compares the
result with the TXT on disk exactly. No line splitting, no number conversion; any other difference, a malformed
value, a moved or doubled label, a bare LF or a missing final CRLF fails the comparison.

**Then the order of work is unchanged:** the leftover and name checks, then the continuity guard against the
latest earlier report (so that results rolled back before a later report still give CONTINUITY UNCERTAIN), and only
after it succeeds are both files left untouched and the game `LEFT AS IS` (exit 0 if every game asked for is done or
left), the readings printed as for any `LEFT AS IS`. Nothing returns early. A refusal in the other game still makes
the study's exit code 3.

**What it establishes, said exactly:** the same E_68 output for the same draw range: the same CSV (every scored
line, the factors, the reading split and the NEXT laws) and the same remaining TXT bytes. **It does not establish the
same draws** (two different main sets with the same ring total give the same E_68 lines; R190-C02), nor a "later"
file (a copy can bring a lower or equal version). The retained TXT describes the results file it was made from.

**The log line** (and the console's status line) says what happened, for example:
`LEFT AS IS (stored v4, read v5, results SHA-256 the same, same draw range and identical E_68 CSV, original TXT
retained)`, or, after a copy, `LEFT AS IS (stored v4, read v4, results SHA-256 changed, ...)`. A changed SHA-256 is
named even when the version is the same; the long hashes are not repeated.

**Anything else stays refused, exactly as now:** a CSV with other bytes; a TXT differing in any other byte; a TXT
with other bytes beside a CSV that is missing; a leftover `.writing` file; and every other refusal and CONTINUITY
UNCERTAIN of RAT-127.

**Where in the code:** `study_e68.py` only (`collective_law_v1.py` untouched): one function that applies the check
above and returns the stored version and whether the SHA-256 changed (or nothing, when the check fails), and its use
in `write_reports`'s existing other-bytes check, its note going into the existing notes channel (console and log).
`read_report_identity` is not used for it.

## 3. The reports already in each tree (the owner's option A, modified: deleted)

Any change to `study_e68.py` changes the study's identity (RAT-188 item 9), and the continuity guard then refuses
against each game's earlier report made by the old program (CONTINUITY UNCERTAIN). **The owner chose to delete those
reports, for this transition** (15:57). Only the superseded report pairs are deleted (`E68_STUDY_<GAME>_to_<n>.csv`
and `.txt`); the log, any `.writing` file and any report the study has refused for another reason are left. The
README's general procedure ("moves ... out ... (kept, not deleted)") is unchanged; this deletion is RAT-190's
one-time exception, stated in the amendment.

**The check before any deletion, in every tree (the reviewer's FINAL PASS, `65643dd8`).** Right after the release
is installed in a tree (an install runs no study), and before any study runs there, the owner lists that tree's
`results\studies\E_068` folder and shows Claude its `E68_STUDY_LOG.txt`. From them Claude names the tree's
superseded report pairs and says whether any is **disputed**: a pair whose name the log shows refused (for example
"exists with other bytes"). The log and the ledger make the no-change update the likely cause, but cannot alone show
that only the results file's values differ: an independently damaged TXT would give the same warning.

- **A tree with no disputed pair:** the owner deletes its superseded pairs (no comparison needed), then runs
  `Run_Studies.bat`: `DONE` for each game.
- **A tree with a disputed pair** (DEV has two: Powerball to 1596 and Oz Lotto to 1713, refused at 14:58): the owner
  moves that tree's superseded pairs into `D:\DELETE_ME\E68_<TREE>_reports_before_RAT190`, runs `Run_Studies.bat`
  (the new code writes its pairs afresh: `DONE`), then runs Claude's transition comparison (section 4). Claude
  confirms its output; only then does the owner delete that folder. **A pair the comparison does not resolve is not
  deleted:** the owner moves it to `T:\a_p_r_i_r_kept\` until Claude has found out why.
- **Never deleted:** the log, any `.writing` file, any file that is not a superseded report pair. No blanket clean-up
  by file name.
- **Afterwards:** a later run with the updater and no new draw, with the new pair in place, shows `LEFT AS IS` (a run
  with a new draw shows `DONE` again, as always). The owner's lost console outputs are not needed.
- **Backups:** earlier backup ZIPs may hold earlier reports, but nothing is promised: a research job's after-job ZIP
  is made before the studies run.

## 4. What is changed, and what it costs

- **Code (DEV):** `study_e68.py` (section 2).
- **Tests** (`tests/test_research_study_E_068.py`, small variations in the existing fixtures). The fixture's ledger
  gains a NO_CHANGE line written by the updater's own `ledger_line` (the row the `if not new:` branch appends, with
  nothing fetched):
  1. one NO_CHANGE: both reports left, exit 0, the log line naming stored and read versions and "SHA-256 the same",
     the files unchanged, the plain lines printed;
  2. two NO_CHANGE lines in turn: each run compares with the retained original TXT and leaves it;
  3. the SHA-256 only changed (the version equal), the version only, both, and a lower version (a copy): left, the
     log saying which changed;
  4. a draw replaced by another legal main set with the same ring total (a valid ledger for the new file): the CSV
     identical, left, the log saying the SHA-256 changed; a replacement that changes the CSV: refused;
  5. malformed values in the TXT on disk (a SHA-256 of the wrong length, upper-case, or not hexadecimal; an empty
     version, one with a leading zero, a sign or a letter), a moved or doubled label, a changed draw range, any
     other changed byte (a reading's summary, an identity line), a bare LF, a missing final CRLF, a line added or
     removed: refused, nothing written or changed;
  6. the CSV differing: refused, as now; a TXT with other bytes beside no CSV: refused;
  7. a later report on disk and the results rolled back to the last draw of an earlier F1-eligible pair: CONTINUITY
     UNCERTAIN;
  8. one game left under F1 while the other is refused: exit 3;
  9. the existing other-bytes, leftover and continuity tests unchanged.
- **Documents:** the study's README (the sections "What it writes" and exit 3: the F1 exception, said as in section
  2); the amendment (section 6) into `doc/` once ratified. The README's procedure for a changed study is not changed
  (section 3). The manual names no E_68 refusal (checked), so it does not change.
- **The release:** the reporting part only (no engine change, so no recalculation in any tree; no DEV proof); every
  tree remakes its reports once (minutes). No root file or BAT changes.
- **The transition comparison** (`exchange/CLAUDE_WEB_TOOLS/e68_fix/compare_e68_transition.py`, written with the build
  and read by the reviewer with it; read only; it replaces the gate 3 script for this transition): for each game, the
  superseded pairs moved aside against the new pairs in the tree. Each kept CSV: every scored line equal to the new
  CSV's line for that draw, byte for byte, and exactly one NEXT line, its law equal to the new CSV's line for that
  draw. Each kept TXT with the new report's last draw: byte for byte equal but for the verified identity change (the
  `Study file study_e68.py SHA-256:` line, from the RAT-188 program's `ed44fcfd...` to the new program's, and the
  `Operational amendment:` line if the owner accepts the addition below) and the two F1 values at their places, in
  their forms. The log's last line: DONE for both games. Counts only, never a value; it ends `TRANSITION CHECK PASS`
  or `DIFFERENT` and why. It is an outside check for this transition, never a relaxation of the continuity guard.
- **One small addition, for the owner to accept or not (recommended):** the TXT's identity line `Operational
  amendment:` names RAT-190 as well as RAT-188 (`study_e68.py`'s `OPERATIONAL_AMENDMENT`), so that every report says
  which rules it was made under. It is one constant; the identity changes with this build anyway.
- **Evidence** (scripts and outputs under `exchange/CLAUDE_WEB_TOOLS/e68_fix/`): the study's tests and the targeted
  shared tests in the cloud; a demonstration on a fixture tree in which each program (the old and the new) first
  makes its own pair, a NO_CHANGE line is appended, and each runs again: the old REFUSED, the new LEFT AS IS; the two
  programs' CSVs byte-identical. No whole suite (one study's program and its tests change; nothing shared), no
  local-runner task (no BAT changes).

## 5. The order, each step on the owner's word

1. The reviewer's focused recheck of v0.3 (FINAL PASS, `65643dd8`); the owner ratifies RAT-190 (section 6).
2. Claude builds in DEV and commits ("coding practices met"); the reviewer reads the commit.
3. DEV: the owner pulls, shows Claude DEV's E_68 log and folder, moves DEV's superseded pairs into
   `D:\DELETE_ME\E68_DEV_reports_before_RAT190`, runs `Run_Studies.bat` and the transition comparison; Claude
   confirms the output as section 3 says; then he deletes that folder.
4. The release: helper 1, then QA and the 3900X PROD from it, then the i4670 PROD (Claude gives its steps
   separately); in each, right after the install and before any study runs, the check of section 3, then the
   deletion it allows (with the transition comparison first for a disputed pair).
5. In each tree, the first run of the study: `DONE` for both games; a later run with the updater and no new draw:
   `LEFT AS IS` and the clean END line.

## 6. RAT-190 candidate: an operational amendment of RAT-127 sections 5 and 8 (the reviewer's wording, R190-C03)

> **Section 5.** A run with the same code and the same accepted results, its ledger version included, makes the same
> reports byte for byte. At the existing other-bytes check only, a planned TXT that differs from this run's is
> allowed when both planned reports exist as ordinary files, the CSV equals this run's byte for byte, and the TXT
> equals this run's byte for byte except for one or both of two values at their original places: the results file's
> SHA-256, which must be exactly 64 lower-case hexadecimal digits, and the ledger version, which must be a canonical
> positive decimal integer. Every other byte is kept, the two labels, the draw range, every CRLF and the final line
> end included. All the ordinary file, leftover, reader and continuity checks still apply; only after the
> continuity guard succeeds are both reports left untouched and the game LEFT AS IS, its log line giving the stored
> and the read versions and whether the results file's SHA-256 changed. This establishes the same E_68 output for
> the stated draw range, not the same draws; the retained TXT describes the results file it was made from.
>
> **Section 8.** The refusal of an output file that exists with other bytes admits only the exception of section 5.
> Every other refusal, and CONTINUITY UNCERTAIN, stands.
>
> **For this transition only:** each tree's E_68 report pairs made by the program before RAT-190 are deleted by the
> owner, not kept as the README's procedure keeps them, after Claude has checked the tree's log and reports. A pair
> the log shows refused is first moved aside and compared with the new program's pair for the same draws (CSV byte
> for byte; TXT byte for byte but for the verified identity change and the two values above); a pair the comparison
> does not resolve is kept until it is. The log and any `.writing` file are never deleted.

The science (the frozen law, the routes, the readings, the bands, the forward test's first draws, the CSV) and the
continuity guard are unchanged.

## 7. Differences from what the owner decided or was shown before (one line each)

1. RAT-127 section 5: an existing TXT with other bytes is no longer always refused (the exception of section 2).
2. RAT-127 section 5: determinism is stated for the same code and the same results with their ledger version.
3. RAT-127 section 8: the refusal list admits only that exception.
4. RAT-188 (ratified at entry 1304) and the README: "if both already exist it leaves them" also covers a TXT that
   differs only in those two values.
5. The log line and the console's status line gain the stored and read versions and whether the SHA-256 changed.
6. What a LEFT AS IS under F1 claims: the same E_68 output for the same draw range, not the same draws.
7. Entry 1296 called the Oz Lotto refusal harmless and left it; it is now fixed, for the reason of entry 1314.
8. For this transition only, the superseded E_68 report pairs in every tree are deleted (the owner's choice), not
   kept as the README and gate 3 kept them; the README's general procedure is unchanged.
9. The advice given to the owner until the fix is installed is corrected (section 8).
10. The check of each tree's log and reports before any deletion, and the transition comparison for a disputed pair,
    which replaces the gate 3 script for this transition (sections 3 and 4).
11. If the owner accepts it: the TXT's `Operational amendment:` line names RAT-190 as well (section 4).

## 8. Until it is installed: what to do with an E_68 warning (R190-C01)

The earlier advice ("an E_68 warning that says 'exists with other bytes' can be ignored") is withdrawn: the same
words also come from a changed CSV, a changed identity, a damaged report or a TXT beside a missing CSV. **Instead:**
keep the files (delete nothing, move nothing). If that run's updater line said `added 0` for the game (or the tree's
data has just been copied), this case is the likely cause and nothing needs doing before the fix. In any other case,
paste the lines to Claude. A game with no report yet writes `DONE` even after a no-change update.

## 9. How each correction of the reviewer was met

- **R190-C01:** section 8 replaces the blanket advice; Claude also tells the owner directly.
- **R190-C02:** section 2 says what F1 establishes and what it does not; "later" and "same draws" are gone; the draw
  range must be equal; a changed SHA-256 is allowed and named.
- **R190-C03:** the two values validated at their places and substituted for an exact comparison; every other byte
  kept; the continuity guard before any success; no early return; the reviewer's wording in section 6 (lightly
  edited, its meaning unchanged); the log line as suggested.
- **R190-C04:** the tests of section 4 (the eight first cases plus every variation asked for); the NO_CHANGE line
  written by the updater's own `ledger_line`; each program making its own pair in the demonstration.
- **R190-C05:** deletion limited to superseded report pairs and to this transition; the README's procedure not
  generalised; the ratification reference is entry 1304; DEV's comparison confirmed by Claude for pairs, counts, one
  NEXT per pair and DONE in the log before deletion; the rollout expectation `DONE` then `LEFT AS IS`; no promise of
  backup coverage; no tree assumed to have pairs.

Claude's own reading of the corrections: each is right, and none adds weight for its own sake. The substitution
method of C03 is no larger than v0.2's line comparison and is stricter; C04's cases are small variations of the
existing fixtures.

## 10. Claude's recommendation

F1 as in section 2, with the owner's deletion for this transition after the check of section 3, and the amendment
line naming RAT-190 (recommended), ratified as RAT-190 in the words of section 6; built on Opus; released with the
next helper run.
