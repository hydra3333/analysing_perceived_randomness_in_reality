# E_68: a report for the same draws read from a later version of the results file (design and RAT-190 candidate)

**Version:** v0.2, 20 December 2026: v0.1 (`2adb22fb`, entry 1315) with the owner's choice of section 3 written
in: option A, modified by him (15:57): "delete them as not useful any more". Sections 3, 4, 5, 7 and 8 changed to
match; nothing else. **Written by:** the Claude web chat, as the project's designer and coder.
**Status: CANDIDATE for the reviewer, then for the owner's ratification as RAT-190.** No code is written yet.
**Model:** begun on Fable (High), which ran out after one read-only step; written on Opus. **Reviewer, please be
extra vigilant** (the owner's standing rule when Fable runs out mid-task).

**What the owner asked:** "i need a fix" (15:46), after the finding of decision log entry 1314.

## 1. What happens now, and why

- **The results updater, when a run finds no new draw, still adds a line to the game's ledger** (action NO_CHANGE;
  `a_p_r_i_r_DEV/src/updater/results_updater.py`, the `if not new:` branch: `version = int(last["version"]) + 1`,
  `master_sha256` the same). The results file is not touched: its bytes, its SHA-256 and its draws are the same. Its
  ledger version goes up by one.
- **E_68's TXT report records that ledger version** (`study_e68.py txt_bytes`: `Results file ledger version and
  draws: <version>; <first> to <last>`), as RAT-127 section 5 requires ("the results file's SHA-256, ledger version,
  first and last draw").
- **E_68 never overwrites a report** (RAT-127 section 5: "if either exists with other bytes, the study refuses and
  changes neither"; `write_reports`). So the run after such an update makes the same CSV and a TXT differing in one
  line, and refuses the game: `REFUSED (to draw 1596): E68_STUDY_POWERBALL_to_1596.txt exists with other bytes`, exit
  3, Run_Studies.bat's WARNING, no reading on the console. Seen in DEV at 14:58 for both games (entry 1314).
- **Since RAT-188 runs the study after every clean research job, in every tree,** this now happens after every run
  with the updater that finds no new draw, until a new draw gives a new report name. The same happens after a copy
  of the data between trees that changes the results file's bytes but not its draws (Oz Lotto, entry 1296).
- **Nothing is damaged:** the study only refuses; the report on disk is kept; the science (the CSV) is identical.

## 2. The change (F1)

**When the planned CSV exists with exactly this run's bytes, and the planned TXT exists and differs from this run's
only in its two results-file lines, the study leaves both files as they are and the game is `LEFT AS IS`, a clean
end (exit 0), with the readings on the console as for any `LEFT AS IS`.** The two lines, and how each may differ:

| TXT line | May differ in |
|---|---|
| `Results file SHA-256: <sha>` | the SHA-256 (a copy of the data between trees can change the file's bytes, not its draws) |
| `Results file ledger version and draws: <version>; <first> to <last>` | the version only; the draws (`; <first> to <last>`) must be the same |

Every other line of the TXT must be equal, and the two TXTs must have the same number of lines. The log line says
what happened, for example: `POWERBALL to 1596: LEFT AS IS (its TXT names results ledger version 4; this run read
version 5, SHA-256 the same, the same draws and the same CSV)`.

**Anything else stays refused, exactly as now:** a CSV with other bytes; a TXT differing in any other line; a TXT
with other bytes beside a CSV that is missing; a leftover `.writing` file.

**Why this is safe.** The CSV is the whole of the science: every scored line (each crest's law, factor and bits, the
mixture's bits and peak) and the NEXT laws. A byte-identical CSV means the same reading from the same history as far
as E_68 can see; the TXT's other lines (identity, last draw, the CSV's digest, the readings' summaries, the NEXT laws)
are required equal too. The report on disk stays true: it was made from the version it names, and it is not changed.
If a draw were corrected (an updater REPAIR), the CSV would differ and the game would still be refused, as now; only
a correction E_68 cannot see (a number outside its main barrel) would leave the CSV as it was, and then leaving the
report is right for E_68. The continuity guard is untouched (it never compares the results file's lines).

**Where in the code** (`study_e68.py`, the one scientific program; `collective_law_v1.py` untouched):

- a small function, `only_the_results_lines_differ(on_disk: bytes, this_run: bytes) -> tuple | None`, returning the
  two versions and whether the SHA-256 is the same when the rule holds, `None` otherwise;
- in `write_reports`, the check "exists with other bytes" applies the rule to the TXT when the CSV exists with this
  run's bytes; a TXT so left counts as existing with the same bytes, and its note goes into the log line.

## 3. The one choice: the E_68 reports already in each tree

Any change to `study_e68.py` changes the study's identity (RAT-188 item 9: the SHA-256 of the two scientific files),
and the continuity guard then refuses, for each game, against its earlier report made by the old program: CONTINUITY
UNCERTAIN, "a changed study is not certified silently (the owner reviews it)". DEV has reports (gate 3); QA and the
two PRODs will have theirs after their first ordinary run since the release.

- **A, as the owner chose it (15:57): "delete them as not useful any more".** In DEV, the owner moves the reports
  into the scratch folder `D:\DELETE_ME\E68_DEV_reports_before_RAT190` (his standing place for throwaway work), runs
  the new code, and Claude's comparison script (`exchange/CLAUDE_WEB_TOOLS/e68_gate3/compare_kept_with_new.py`,
  reused unchanged) shows every scored line and NEXT law identical; then he deletes that folder. In QA and each
  PROD, right after the release is installed (an install runs no study), he deletes that tree's E_68 reports (the
  log stays), and the next run starts the record afresh from the same draws. Each tree's backups still hold the old
  reports. Nothing in the guard changes. Cost: a few minutes in each of four trees, once. (The folder kept from
  gate 3, `T:\a_p_r_i_r_kept\E68_DEV_reports_before_RAT188`, may go too, at his word.)
- **B. Certify the old program in the guard.** The owner's ratification names the old `study_e68.py` SHA-256
  (`ed44fcfd...`) as an accepted predecessor; the guard accepts an earlier report whose identity differs only by
  that, still checking every line byte for byte. No moving in any tree, now or for a later fix of the same kind.
  Cost: a new rule in the guard (RAT-127 section 5's continuity guard amended too), more tests, more for the
  reviewer to check, and a list to keep. Not chosen: the removal is simple and rare, and the guard is better left
  exactly as reviewed.

## 4. What is changed, and what it costs

- **Code (DEV):** `study_e68.py` (section 2); its tests in `tests/test_research_study_E_068.py`: (1) a no-change
  update (the fixture's ledger gains a NO_CHANGE line) leaves both reports, exit 0, the log line naming both
  versions, the files unchanged, the plain lines printed; (2) a TXT differing also in its SHA-256 line, the CSV
  identical: left; (3) a TXT differing in its draws part: refused; (4) a TXT differing in any other line (a reading's
  summary, an identity line): refused; (5) the CSV differing: refused, as now; (6) a TXT with other bytes beside no
  CSV: refused; (7) a TXT with a line added or removed: refused; (8) the existing other-bytes and leftover tests
  unchanged.
- **Documents:** the study's README (sections "What it writes", the refusals under exit 3, and, under CONTINUITY
  UNCERTAIN, the owner "moves ... (kept, not deleted)" becoming "moves aside or deletes ... (each tree's backups hold
  them)"); the amendment
  (section 6) into `doc/` once ratified. The manual names no E_68 refusal (checked), so it does not change.
- **The release:** the reporting part only (no engine change, so no recalculation in any tree); every tree remakes
  its reports once (minutes), as with RAT-188. No root file, no BAT changes.
- **Evidence:** the study's tests and the targeted shared tests in the cloud, with scripts and outputs under
  `exchange/CLAUDE_WEB_TOOLS/e68_fix/`; a cloud run of the exact case (a fixture tree, a report made, a NO_CHANGE line
  appended to the ledger, the study run again: LEFT AS IS) with the old code (REFUSED) and the new (LEFT AS IS); the
  CSVs of old and new code byte-identical. No whole-suite run is needed (one study's program and its tests change;
  nothing shared). No local-runner task (no BAT changes; T052 covers the BATs).

## 5. The order, each step on the owner's word

1. The reviewer reads this paper; the owner ratifies RAT-190 (section 6, with option A or B).
2. Claude builds in DEV and commits ("coding practices met"); the reviewer reads the commit.
3. DEV: the owner pulls, moves DEV's E_68 reports into `D:\DELETE_ME\E68_DEV_reports_before_RAT190`, runs
   `Run_Studies.bat`, then the comparison script: GATE 3 COMPARISON PASS expected; then he deletes that folder.
4. The release: helper 1, then QA and both PRODs from it; in each, right after the install, he deletes that tree's
   E_68 reports (two commands; the log stays). No DEV proof is needed: the engine does not change.
5. The next run in each tree with the updater and no new draw shows `LEFT AS IS` for both games and the clean END
   line.

## 6. RAT-190 candidate: an operational amendment of RAT-127 section 5 (and section 8's refusal list)

> **Section 5, Order of work,** after "if either exists with other bytes, the study refuses and changes neither":
> "except that when the CSV exists with exactly this run's bytes and the TXT differs from this run's only in its
> two results-file lines (the results file's SHA-256, and the ledger version in `Results file ledger version and
> draws`, the draws named there being the same), both are left as they are and the game is LEFT AS IS, its log line
> naming the version on disk and the version read. The reading is the same, read from the same draws in a later
> version of the results file: an update that finds no new draw adds a ledger line, and a copy of the data between
> trees may change the file's bytes but not its draws."
>
> **Section 8,** "an output file exists with other bytes" becomes "an output file exists with other bytes (but for
> the TXT that section 5 leaves)".

The science (the law, the routes, the readings, the bands, the forward test's first draws) is unchanged.

## 7. Differences from what the owner decided or was shown before (one line each)

1. RAT-127 section 5: an existing TXT with other bytes is no longer always refused (the exception of section 2).
2. RAT-127 section 8: the refusal list gains the same exception.
3. RAT-188 (entry 1305) and the README: "if both already exist it leaves them" now also covers a TXT differing only
   in its two results-file lines.
4. Entry 1296 called the Oz Lotto refusal harmless and left it; it is now fixed, for the reason of entry 1314.
5. Option A as the owner chose it: every tree's E_68 reports are deleted once (DEV's after the comparison), not kept
   as the README and gate 3 kept them; each tree's backups still hold them.
6. The README's procedure for a changed study: "moves ... (kept, not deleted)" becomes "moves aside or deletes".

## 8. Claude's recommendation

F1 as in section 2, with option A as the owner chose it (the old reports deleted), ratified as RAT-190; built on Opus;
released with the next helper run. Until it is installed, an E_68 WARNING whose line says "exists with other bytes" is
this case and can be ignored; any other E_68 warning is real.
