# BAT and Python simplicity (step 2b), and Claude's answer to the reviewer's RAT-167 review (v0.1)

12 December 2026, written 14:40 to 14:55 by the Claude web chat on **Opus 5.5** (the Fable allowance ran out at
about 13:25), so the reviewer is asked to read it with extra care. It answers the owner's message of 14:32 and the
reviewer's review of the RAT-167 candidates (Parts A to D, received by relay, not committed). **Nothing is changed
by it.** No candidate is amended until the two AIs have reconciled (step 2c), the owner has decided (2d) and he
gives his go; no code is written before his separate go for coding.

## 1. Where "every BAT has a Python program beside it" came from

Checked in the decision log:
- **Entry 945** (10 December, relayed by the reviewer): the owner wishes to minimise substantive logic in BAT files
  and prefers thin BAT entry points invoking Python, wherever practical.
- **Entry 946** (17:43), his words: "I meant if something is simple and easy in a .bat then OK, if it is a bit more
  complex than that I suggest we consider the .py which should always accompany the .bat even it if does little or
  nothing it is a placeholder for the day we do need it to do more."
- **Claude's reading, written in the same entry:** "every BAT entry point has a Python program beside it, always,
  even where that program does little or nothing yet".

His words bear two readings: "always accompany" can belong to the second case only (a BAT whose job is a bit more
complex), or to every BAT. Claude took the wider reading, wrote it down "for the whole design", and did not put the
narrower reading back to him. The reviewer did not question it either. From there it went into S1 section 1, S6
section 4, the frame's point 1, S7 and S8, and into code: B1 put a Python program beside every BAT at the tree's
root, two of them pure placeholders, and B2 added `Make_Release.py` the same way. **The misreading is Claude's.**
His message of 12 December settles which reading he meant.

**The principle proposed in its place** (the reviewer's wording, with one sentence added by Claude so that it
cannot be misread the same way again):

> A simple BAT stays a BAT on its own. Where the work needs real logic, the BAT stays thin and starts a Python
> program that does it. That program need not share the BAT's name or lie beside it: a command launcher starts the
> command's program with a word, as before B1. No Python program is made only to match a BAT.

Entry 945 stands: logic that is more than simple goes into Python, not into long BAT lines.

## 2. Every BAT and its Python program, before B1 and now

Before B1 (commit `1948f7b1`): 15 BATs and no Python program at the tree's root. Now (`e818b264`): 13 BATs at
DEV's root, each with a Python program of its name, and the 2 start programs in `installer\start\`, each with its
Python program. Lines counted in the files. Blob ids are in section 8.

| BAT | Before B1 | Now: BAT + Python | What the Python program does | Recommendation | Reviewer |
|---|---|---|---|---|---|
| `activate_venv` | 9 lines | 9 (unchanged) + 18 | nothing: prints that the BAT does the work; its own docstring calls it a placeholder | **BAT alone; delete the .py** | PYS-03, agrees |
| `deactivate_venv` | 9 lines | 9 (unchanged) + 18 | the same | **BAT alone; delete the .py** | PYS-04, agrees |
| `create_venv` | 92 lines, one embedded `python -c` | 25 + 102 | refuses unless this PC's Python is the version the list names (the list read as data); makes `.venv`; never over an existing one | **keep the pair** | PYS-01, agrees |
| `install_upgrade_dependencies_into_venv` | 166 lines, five embedded `python -c` lines | 19 + 187 | holds `THE_LIST`, which five other programs read as data; installs, checks, writes its record | **keep the pair** | PYS-02, agrees |
| `Run_Research`, `Run_Reports`, `Run_Results_Updater`, `Backup` | each a thin BAT starting `src\research_command.py` with its word | 23 or 24 + 35 each | a hop: reads `src\research_command.py` and runs it with the word; its only addition is one plain line, in place of Python's own error, if that program is damaged | **BAT alone again**, starting `src\research_command.py` with its word as before B1 (B1's clearer BAT messages kept); delete the .py | not assessed (new) |
| `Retire_Method`, `Reinstate_Method` | new in B1 | 24 + 35 each | the same hop, words `retire` and `reinstate` | **the same** | not assessed (new) |
| `Make_Installable`, `Who_Uses` (DEV only) | each a thin BAT starting `deploy\dev_command.py` with its word | 24 or 23 + 35 each | the same hop, to `deploy\dev_command.py` | **the same** | not assessed (new) |
| `Make_Release` (DEV only) | new in B2 | 24 + 35 | the same hop, word `make_release` | **the same, in the B2 rework** | not assessed (new) |
| `Install_Release`, `Copy_From_Backup` (in the release) | new in B2 | 19 or 21 + 36 each | checks the Python running; puts the release's own code first on Python's path (with `-I`, Python does not add the script's folder); hands over to `installer\start_programs.py` | **keep the pairs**: real work, not placeholders | in Part C's scope; not listed |

**If adopted:** two Python programs remain at a tree's root (`create_venv.py` and
`install_upgrade_dependencies_into_venv.py`) instead of thirteen, and the two start programs keep theirs. Eleven
files go: two placeholders and nine hops.

**Why the nine hops count as placeholders.** The nine files are the same 35 lines, differing only in their name, a
one-line description, the program and the word (checked by `diff`). Each says in its docstring that it exists
because "every BAT has a Python program of its name beside it (945, 946)". The BATs before them already did what
the clarified principle asks: thin, and starting the Python program that does the work. Their one addition, a plain
line if the command's program cannot be read, covers a damaged install, which the owner would see as an error in
any case; it is not worth a file per command.

**Why the two environment pairs stay.** The work is Python's: the old dependency BAT carried it as five long
`python -c` lines, which is what entry 945 asked to end. `THE_LIST` must be read as data by five programs
(`research\package_list.py`, the receiver, `deploy\release_tools.py`, `installer\copying.py`,
`src\research_command.py`), which is natural in a Python file and awkward in a BAT. `create_venv`'s check that this
PC's Python is the listed one reads that list, and saves the owner from building a `.venv` the dependency script
would then refuse. Both work now: they built DEV's new `.venv` in the SAME proof (entry 1032). The owner's words of
12 December leave this open ("adding a py in some cases could just add complexity (or not)"), so it is put to him.

## 3. What adopting it touches

**The engine, flagged first.** The list of root files that run, `LAUNCHER_FILES`, is in
`src\research\code_identity.py`, which is part of the engine's fingerprint (blob `d2153b55`). Taking any file off
that list, even only the two placeholders, changes the fingerprint (now `c02ca880...`). The list names six of the
nine hops and both placeholders; `Make_Installable`, `Who_Uses` and `Make_Release` are not on it. **So the cost is
the same whether two names go or eight.**
- No calculation reads the list: the science cannot change.
- DEV: its next research job finds a new fingerprint and makes everything again, about 26 minutes at 10 workers
  (entry 1032, step 5).
- QA and PROD: no extra cost. Their engine is still the first system's, so their first install of the new system
  makes everything again anyway.
- The INFRA flag must be made again. It must be anyway after B2, because the root files change.
- **A proportionate proof, with no session of its own:** when DEV next runs its job (step 7, or B2's acceptance),
  take a backup just before and run `compare_science_with_backup.py` after it. RESULT: SAME is expected; the
  comparison takes minutes.
- The only way to avoid the engine change is to leave the eight names on the list, so that their fingerprint lines
  say MISSING for ever. It works, but a list naming files that must never exist misleads every later reader. Not
  recommended.

**Other code (none of it engine):**
- the root BATs: eight `TOOL=` lines go back to the command's program with its word (`Make_Release` in the B2
  rework);
- `installer\layout.py` (B2): `ROOT_FILES` follows the list by itself; `ENVIRONMENT_PAIRS` becomes the six
  environment files; `START_PROGRAMS` is unchanged;
- the installed record: its launchers part covers 12 files instead of 20; same format;
- what the pause puts in: the six environment files and the two example settings files, eight in all (the
  reviewer's count; ten today);
- the docstrings and the one code comment that cite "every BAT has a Python program" (the comment in
  `code_identity.py` changes with the list).

**Tests,** five places, all small: `test_research_job.py` (about line 771, the launcher's text);
`test_research_updater.py` (about line 1237, the same); `test_research_tree_commands.py` (lines 428 to 436, which
run `Run_Reports.py`); `test_research_installed_record.py` (lines 84 to 86, `Run_Research.py` as the example root
file); `test_research_release.py` (lines 684 to 688, B2's test that each launcher has its Python program; the B2
rework).

**The manual:** its launchers and environment sections.

**Requirements and design** (line numbers in the RAT-167 candidates):
- baseline v1.4: REQ-18's *From* (line 331) keeps entries 945 and 946 and adds his clarification of 12 December;
  appendix rows 945 and 946 keep his words, and a row for 12 December is added; line 316 (the start programs, each
  a thin BAT with its Python program) stays true;
- frame v0.9: point 1 (line 181, "Every BAT is thin and has a Python program beside it") restated; the pause's
  "environment pairs" (line 216);
- S1 v0.7: lines 28, 38, 46 (section 1's rule, its list and the placeholders) and 159 (the provenance line);
- S6 v0.5: lines 31, 96, 102 and 151: "four BAT and Python pairs" becomes "two pairs and two BATs";
- S7 v0.7: line 47 (`Make_Release` starts `deploy\dev_command.py`); lines 149, 167, 244, 247 and 257
  ("environment pairs" becomes "environment scripts"); line 55 stays true;
- S8 v0.7: line 104;
- cross-check v0.6: lines 168 and 254 to 260;
- the list of differences: one new line (draft in section 5).

**B1.** All of this except `Make_Release` and `installer\layout.py` is B1's code, accepted on entry 1032: these are
the B1 fixes the owner foresaw. One more B1 fix comes from his L2 (an extra package is a warning only):
`install_upgrade_dependencies_into_venv.py` now reports an extra package as a failure (exit 1) and says "exactly the
list"; it has to warn and exit 0 when all else matches. **Checked: L2 needs no engine change.** The start of every
command (`environment_warnings` in `src\research_command.py`) already gives each difference, an extra package
included, as a warning, and already names the tree's own environment scripts as the remedy.

## 4. Claude's answer to the reviewer's Part A

**All findings accepted.** Each was checked against the candidates. None adds a mechanism, so none is
over-engineering; Claude asks only that each stays a sentence or two in the amendment.

| Finding | Claude | Note |
|---|---|---|
| R167-B01 (1): the tree's job runs its own installed code | accept | list line 1 reads as if the release's code ran the job; reword so that the job is plainly the tree's installed code |
| R167-B01 (2): "no program deletes or builds a `.venv`" is wrong | accept | `create_venv` builds one. Proposed words: "Neither start program, nor the receiver, nor any ordinary command deletes, makes or fills a `.venv` by itself; the owner does, with the tree's environment scripts." Fresh versus existing kept |
| R167-B02 (1): S7 section 5, "shown before acting" | accept | where the pause applies, only the preliminary plan is shown |
| R167-B02 (2): the frame's point 8, the order of steps | accept | |
| R167-B02 (3): the frame's section 4, install row: the backup comes before the pause | accept | as S7 step 3 before step 4 |
| R167-B02 (4): a failed recheck in stage 2 refuses, changes nothing and never pauses | accept | add: the backup stage 1 made stays and is named. The same check, run twice; no new mechanism |
| R167-B03 (1): REQ-22 states the STOP (L1) | accept | |
| R167-B03 (2): one rule for "at the list" | accept | proposed: "The `.venv` is at the list when its Python is the version the list names, every listed package is installed at its listed version, and pip finds nothing inconsistent. A package not on the list is named in a warning and changes nothing." The same words in S6, for VERIFY, for `Make_Release`'s check and for stage 1's check |
| R167-B03 (3): L3 shown as confirmed by the owner | accept | |
| R167-B03 (4): REQ-30, a local drive (L4) | accept | |
| R167-B03 (5): the frame's summaries | accept | |
| R167-B04 (1): a named tree whose `.venv` cannot run the pair check: "not completed" | accept | one line: the pairs were not checked, and why; the backup's own check is still reported |
| R167-B04 (2): a copy of data alone with a bad `.venv` is refused with instructions | accept | no software arrives, so there is nothing to put in; a pause would mean nothing |
| R167-B04 (3): the settings requirements are not bypassed by the pause | accept | |
| R167-B04 (4): an ordinary command's remedy names the tree's own scripts | accept | the code already does (section 3); words only |
| R167-B04 (5): cross-check section 12, "installed record now differs" | accept | only if the arriving environment scripts differ from the tree's |
| R167-C01, DP-D01: RAT-142's `.sh` exception kept | accept | |
| R167-C01, DP-D02: "LAST by default" | accept | explicit ALL, DRAW n and `--workbooks` not narrowed |
| R167-C01, DP-D03 and DP-D04: PASS | noted | |
| R167-C01, DP-D05: the boundary refusal's exact cases | accept | the frame's table and cross-check P8; the code already behaves so (checked in Claude's earlier review) |
| R167-C02 (1): the list's section D | accept | Claude's error: only lines 1 and 5 corrected unmarked sentences of v1.2; line 8 (L2) came from the B1 review, the owner's decision of entry 1036 |
| R167-C02 (2): the frame's section 5, the copy location and no facts file confirmed by the owner | accept | |
| R167-C02 (3): the RAT-162 candidate not shown as authoritative | accept | |

## 5. Draft line for the list of differences

> **17. The BAT rule.** Carried since 10 December as "every BAT has a Python program of its name beside it, even a
> placeholder" (entry 946, as Claude read it). Corrected to his meaning (12 December): a simple BAT stands alone;
> where real logic is needed, a thin BAT starts a Python program; no Python program only to match a BAT. Effect:
> two placeholders and nine hops deleted; the two environment pairs and the two start programs kept; the engine's
> fingerprint changes once, and no calculation changes.

Line 8 (L2) gains its effect on B1's code: the dependency script warns on an extra package and exits 0.

## 6. Draft decisions for the owner (step 2d, after the reviewer's turn)

**P1. The clarified principle.** *Question:* adopt the wording of section 1? *Why:* the old wording made eleven
files that do nothing useful and will mislead later readers. *Recommendation:* adopt.

**P2. Which Python programs go.** *Question:* which of the thirteen root Python programs are deleted? *Why:* the
principle decides it, but the line between "simple" and "real logic" is a judgement. *Recommendation:* (a).
*Options:*
- (a) the two placeholders and the nine hops; keep the two environment pairs and the two start programs (Claude);
- (b) the two placeholders only (both AIs agree on these); the engine changes anyway, so this saves only a few
  lines of edits and keeps nine files that exist only to match their BATs;
- (c) as (a), and also return `create_venv` and `install_upgrade_dependencies_into_venv` to single BATs. Not
  recommended: their work is Python, the list has to be read as data by five programs, and they work now.

**P3. The engine's fingerprint.** *Question:* how is the change proven? *Why:* any deletion in P2 changes it.
*Recommendation:* (a). *Options:*
- (a) no separate session: the next DEV job (step 7, or B2's acceptance) makes everything again, with a backup
  before it and `compare_science_with_backup.py` after it;
- (b) a proof run of its own as soon as the code is in (about 35 minutes on the PC);
- (c) avoid the change by leaving the names on the list. Not recommended.

**P4. When the B1 fixes are coded.** *Question:* with the B2 rework, or before it? *Recommendation:* (a).
*Options:*
- (a) in the same coding go as the B2 rework, reviewed with it: one review, one acceptance;
- (b) as a small B1 fix of its own first: one more round of review for about the same total work.

**Uncertainty.** His words "those 4 .bat files do not need an associated .py" may mean he would rather all four
environment scripts stood alone (P2 (c)). Both AIs recommend keeping two of them as pairs, for the reasons in
section 2; it is his call.

## 7. What the reviewer is asked to do next (step 2c)

1. Check section 2's table and its claims against the files (blobs in section 8), above all the nine hops, which
   it did not assess.
2. Check the engine point of section 3: that `LAUNCHER_FILES` is engine, and that any deletion changes the
   fingerprint.
3. Say where it differs from section 4's answers and the drafts of sections 5 and 6.

Then the owner's decisions (2d), the amendments with this list's new line and a focused confirmation (2e), and
RAT-167.

**How it went (Claude, briefly).** The rule adopted this morning (entry 1036) would have caught this: a reading
that widens the owner's words is a difference, and goes to him on the list.

## 8. Blob ids (`git rev-parse`; DEV paths)

| File | BAT at `1948f7b1` | BAT at `e818b264` | Python at `e818b264` |
|---|---|---|---|
| `activate_venv` | `13016c71` | `13016c71` | `4e49e4ec` |
| `deactivate_venv` | `f8222a2e` | `f8222a2e` | `50d4b03d` |
| `create_venv` | `a62bbd1c` | `f3665fc7` | `72461de5` |
| `install_upgrade_dependencies_into_venv` | `73a484a9` | `9daab27c` | `4d1afa7b` |
| `Run_Research` | `8e3325bc` | `d2dbc470` | `58ea8d63` |
| `Run_Reports` | `3dd961be` | `7cb3af4b` | `8d19f56b` |
| `Run_Results_Updater` | `05a9fe49` | `ef17feea` | `3786c2d4` |
| `Backup` | `4ca49c31` | `5887d6d2` | `63db906b` |
| `Retire_Method` | - | `754ee493` | `568e9fcc` |
| `Reinstate_Method` | - | `f3fec3ac` | `0ffbd1a9` |
| `Make_Installable` | `22cb2aa8` | `117ea7b8` | `5b3fa023` |
| `Who_Uses` | `572ee7dc` | `32ea53a1` | `5c39f390` |
| `Make_Release` | - | `296edd0a` | `f5513144` |
| `installer\start\Install_Release` | - | `4384d5c3` | `df59ab9b` |
| `installer\start\Copy_From_Backup` | - | `c44caba3` | `7d8c1092` |
| `src\research\code_identity.py` | | | `d2153b55` |

END.
