"""Build H-1 v121 from H-1 v120 by named replacements (no other line changes). Run from the repository root.

    python build_h1v121.py HH:MM
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v121.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v120.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v121.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v120_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v121_introductory_blurb.md'
NOW = sys.argv[1]


def read(path):
    return open(path, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(text, old, new):
    if text.count(old) != 1:
        sys.exit('not found exactly once: ' + old[:80])
    return text.replace(old, new)


h = read(SRC)

# --- the title and header (v120's header kept, flattened)
old_title = h[:h.index('\n\n') + 2]
old_header = h[h.index('Version v120, 19 December 2026, 23:24'):h.index("H-1 v119's header, kept")]
flat = ' '.join(old_header.split())
kept = '\n'.join(textwrap.wrap("H-1 v120's header, kept: " + flat, 120, break_long_words=False, break_on_hyphens=False))
new_top = (
    "# H-1 v121 - the Claude web chat's handover (H-1 v120 with section 6W: E_68 to run in every tree, RAT-188, RAT-189)\n\n"
    'Version v121, 20 December 2026, ' + NOW + ': H-1 v120 with a new section 6W (entries 1298 to 1308) and its stale\n'
    "lines put right: sections 0, 1, 7, 8 and 9 now give **RAT-188 (E_68 runs by itself after every clean research job\n"
    "in every tree, through a new root command `Run_Studies.bat`; the study moved into the reporting part) built in\n"
    "DEV and passed by the reviewer (FINAL PASS after R188-C01 to C05)**; **RAT-189 (RAT-127's operational amendment)\n"
    "ratified into `doc/`**; **the owner's order of the remaining gates: task T052 (the native Windows check of the\n"
    "two BATs and the full suite), DEV's old E_68 reports moved aside, DEV's proof, the release**; and **the reviewer\n"
    "on H-2 v121**. B (the exit-order specification) waits behind them. Nothing else changed. Read 6A to 6W after\n"
    "section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry\n"
    "1181, on Opus, as recorded at entry 1308 (\"H-1 v121 ... at the start of the next session, before T052\").\n\n")
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

# --- section 0, item 2: the stale words are now put right in DEV's copy
h = swap(h, '''**Stale words to
   correct with the next manual change:** Appendix B's R-040 programme paragraph still lists ideas 6 to 10 as
   waiting (parked, entries 1273 and 1274), and the catalogue line of E_68 still reads "to specify" (it is now
   built as a study, entry 1289). **E_68's own wording to correct at its next real change** (a study file change
   makes the next run CONTINUITY UNCERTAIN until its old reports are moved aside): its README's and TXT report's
   mention of `Copy_From_Backup.bat` should say "from an unpacked release" (entry 1292).''',
         '''**DEV's copy is
   ahead of the trees' (entries 1305, 1306):** it puts right the R-040 programme paragraph (ideas 6 to 10 parked)
   and E_68's catalogue line, and adds `Run_Studies.bat` (Appendix A) and `Run_Research.bat`'s studies step; every
   tree receives it with RAT-188's release (section 8, item 1). E_68's README was rewritten and its TXT report made
   tree-neutral at the move into the reporting part, so the `Copy_From_Backup.bat` wording of entry 1292 is gone.''')

# --- section 1: the reviewer's handover and what it has reviewed
h = swap(h, '''- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v120**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v120_20261219.md`, `abb0509d`,
  SHA-256 `6ca0190050ad0b49cca9669a56c558df0e9f6d5835d1d14b5bde194c351defba`;
  blurb `9a7cfe16`, SHA-256 `abaa537e1920e55406340b4eba8d1ba0c2f70a250a2077858d536d1654a5019f`;
  recorded at entry 1297).''', '''- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v121**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v121_20261220.md`, `fd2ec7bf`,
  SHA-256 `15818c7cc84439ef399efffc3038c1873cc7cac98096281d50813c516ef98525`;
  blurb `406ecfb0`, SHA-256 `44ae1edaf416602a6257fb18568b90db2c29fc7b9797da015127f58cc043e2a5`;
  recorded at entry 1306).''')
h = swap(h, '''(entry 1297, with an addendum to the study record). **Not yet reviewed by it:**''',
         '''(entry 1297, with an addendum to the study record). **RAT-188 (E_68 in every tree):** its turns 2 and 4
  (`19d8fdcc`, `be1fbea4`), its build review CONDITIONAL PASS (R188-C01 to C05, `7a7bc24a`) and its focused
  recheck FINAL PASS (`76ec2d91`), which also accepted the amendment candidate ratified as RAT-189. **Still owed
  to it:** T052's report (the native Windows evidence it asked for).
  **Not yet reviewed by it:**''')

# --- section 6W, after 6V
h = swap(h, '''  notices. Both are now named for the owner's later assessment.

## 7. Where everything is''', '''  notices. Both are now named for the owner's later assessment.

## 6W. Since H-1 v120: E_68 to run in every tree after each clean job (RAT-188, built, passed); RAT-189 (1298-1308)

- **Entry 1298:** H-1 v120.
- **Entry 1299: the owner's ask.** E_68 must not sit in DEV "unremembered to be run": it should run by itself in
  PROD (and QA) after each research job, in plain English. Claude's turn 1
  (`exchange/Claude_E68_In_PROD_Options_Turn_1_20261219.md`) proposed one line in `Run_Research.bat` and a new
  release part `studies` (S1); **that was wrong:** the part list lives in `src/research/installed_record.py`
  (engine), so S1 would recalculate every tree. The reviewer's turn 2 (`19d8fdcc`) found it and proposed **S4, the
  study inside the reporting part**, which is already carried, checked and copied; Claude checked it in the code
  and agreed (entry 1300), adding one cost: a reporting-part change makes every held report stale once (each tree
  remakes its reports, minutes). Claude's challenges: C1 no hook on the receiver's own job (the next ordinary run
  catches the study up whole), C2 no buried launcher, C3 proportionate evidence.
- **Entries 1301 and 1302: the owner simplified it.** No study after `--help` or a failed job; **one top-level
  command to run every study at any time, warning on a failure and carrying on, "something simple ... no
  multitasking"**; then, with Claude: no Python runner (the BAT's own exit code and a word scan do the job);
  **`Run_Studies.bat` the one list of studies, a study switched off by REM-ing its line**; each study keeps its
  own small BAT, called only by `Run_Studies.bat`; no status per study (it rides on the reporting part's INFRA
  approval); a study's continuity identity narrowed to its scientific files. The owner asked how a new or changed
  study reaches QA and PROD; Claude showed the chain in the code: `Make_Installable INFRA` fingerprints every file
  under `src\\reporting\\` (recursive), `Make_Release` refuses unless those match and ships every file of every part,
  the install plans file by file, and the installed record is checked at every command's start in QA and PROD.
  **The owner: "I am happy now" (00:44).**
- **Entry 1303:** the reviewer's turn 4 (`be1fbea4`) agreed r2 with small amendments, all accepted (the job's code
  kept first and a non-zero code skipping the word scan; help as any word beginning `-h` or `--h`/`--he`/`--hel`/
  `--help`; each study's call and its warning bound in one label so a REM leaves nothing stale; `Run_Studies.bat`
  exiting 0 or 1; two identity lists; a Windows check). The joint recommendation
  `exchange/E68_In_PROD_Joint_Recommendation_20261220.md`: thirteen items, eleven differences.
- **Entry 1304: RAT-188 ratified, build GO on Opus.** **The one engine line** (`Run_Studies.bat` added to
  `code_identity.LAUNCHER_FILES`, so it is a root file of the release and of the installed record) means DEV's proof
  (manual 6.3) and one recalculation in every tree at the release: an accepted cost (the owner, entry 898).
- **Entry 1305: built in DEV.** E_68 moved to `a_p_r_i_r_DEV/src/reporting/studies/E_068/` (DEV's `studies\\`
  gone): the law module unchanged but its header; `study_e68.py` finds the tree four folders up, accepts any role,
  and **in QA and PROD runs the existing installed-record check under the lock before any work** (refused: console
  only, exit 2); `IDENTITY_FILES` (the law module and the program) for the TXT and the continuity guard,
  `STUDY_FILES` (all four) still required present; plain-English lines, FORWARD then PAST per game; RAT-188 named in
  every report. **New root `Run_Studies.bat`:** `call :study "<BAT>" <name>` per study; the label calls it, saves
  its code, and on a missing BAT or a non-zero code prints a WARNING, notes the failure and returns; the end line
  and exit 0 (all clean) or 1. **`Run_Research.bat`:** saves the job's code; a non-zero code skips the studies; a
  SHIFT loop over the words skips them on help; otherwise calls `Run_Studies.bat`; always exits with the job's code.
  Tests: the study's (moved, extended) and the tree commands' (twelve root files). Documents: the manual (edition
  line, folders, `Run_Research.bat`'s note, a `Run_Studies.bat` entry, the stale lines put right) and DEV's README.
  **Checks executed:** the study's tests and 271 targeted shared tests OK; the moved code's CSV byte-identical. **The
  whole suite was not run in the cloud** (the owner asked; the shared change is one name in a list, one BAT and
  reporting files): it runs natively in T052.
- **Entry 1306: the reviewer's CONDITIONAL PASS** (`7a7bc24a`), all five accepted and corrected: **C01** the
  console's band words per reading (a PAST peak at 10 or 20 bits is "exploratory ... warrants attention only",
  never evidence; at 20 "the forward test decides"); **C02** an explicitly empty word (`""`) no longer ends the word
  scan, so `--rebuild "" --help` cannot start the studies; **C03** each study's code saved on the line after its
  call and compared with 0 (a negative code counts as a failure), `set "ERRORLEVEL="` under `setlocal` in both BATs,
  a neutral closing line; **C04** the code before and after the move gives byte-identical CSVs for both games;
  **C05** the README (the owner's codes first; E_68's 0/2/3 labelled internal), the manual and the amendment
  worded exactly. 64 study tests OK. **Entry 1307: FINAL PASS** (`76ec2d91`).
- **Entry 1308: RAT-189** ratifies the operational amendment as committed:
  `doc/Predictive_Randomness_E68_Operational_Amendment_RAT189.md` (where and when E_68 runs: every tree after each
  clean ordinary job while switched on; the 3900X PROD's reading is the project's; RAT-127's science unchanged).
  **The owner's order of the remaining gates:** (2) T052 in the morning of 20 December; then, when he is ready,
  (3) DEV's old E_68 reports moved aside, (4) DEV's proof, (5) helper 1 and the release. Section 8, item 1.
- **Until gate 3, in DEV:** an ordinary clean `Run_Research.bat` in DEV now calls `Run_Studies.bat`, and E_68
  there will say CONTINUITY UNCERTAIN (its identity lines changed with the move): a WARNING line, the job's own
  code unchanged. Harmless; gate 3 ends it.
- **How the process went (Claude):** the owner's simplifications were each right (no Python runner, the list as the
  switch) and cut the design by a third; the reviewer caught my S1 error by reading the part list in the engine,
  which I should have checked before proposing; its C01 found a real fault in how a past peak would have read on
  the console. Designed on Opus with the reviewer extra vigilant; it was.

## 7. Where everything is''')

# --- section 7
h = swap(h, '''| Handovers | in force in `doc/HANDOVER/` (H-1 v120; H-2 v120 or later); earlier ones in Git |''',
         '''| Handovers | in force in `doc/HANDOVER/` (H-1 v121; H-2 v121 or later); earlier ones in Git |''')
h = swap(h, '''`src/evaluation/divisions.py`, `studies/E_068/` (E_68's study, entry 1289), `installer/`''',
         '''`src/evaluation/divisions.py`, `src/reporting/studies/` (the studies, in the reporting part: E_068, entries 1289, 1305; listed in `Run_Studies.bat`), `installer/`''')
h = swap(h, '''**built in DEV `a_p_r_i_r_DEV/studies/E_068/`** (run by `Run_Study_E68.bat` there; reports under DEV's `results\\studies\\E_068\\`, never committed but the owner's TXTs as he chooses)''',
         '''**built in DEV, now `a_p_r_i_r_DEV/src/reporting/studies/E_068/`** (its `Run_Study_E68.bat` called only by the root `Run_Studies.bat`, which every clean `Run_Research.bat` calls; reports under each tree's `results\\studies\\E_068\\`, never committed but the owner's TXTs as he chooses); **where and when it runs: RAT-188's joint recommendation `exchange/E68_In_PROD_Joint_Recommendation_20261220.md` and RAT-189's `doc/Predictive_Randomness_E68_Operational_Amendment_RAT189.md`**; RAT-188's evidence the `_rat188` files''')

# --- section 8
h = swap(h, '''**0. Now (entry 1297): RAT-187's B.** All four trees hold 104 methods in 38 families (E_077's release, entry
1268); results through Powerball 1596 and Oz Lotto 1713 (DEV's data copied from PROD, entry 1295).''',
         '''**0. Now (entry 1308): RAT-188's remaining gates, then RAT-187's B.** All four trees hold 104 methods in 38
families (E_077's release, entry 1268); results through Powerball 1596 and Oz Lotto 1713 (DEV's data copied from
PROD, entry 1295).''')
h = swap(h, '''the expected null so far; its forward test stays open.

1. **E_68's forward test (the owner, when he wishes):** after new draws, bring DEV's data up to date (helper 4)
   and run `Run_Study_E68.bat BOTH` in `a_p_r_i_r_DEV\\studies\\E_068\\`; Claude appends each new reading to the
   add-only record by the bands, and the reviewer reads it. The first Oz Lotto report after 1713 resolves the
   refusal of entry 1296. No rerun is scheduled.''',
         '''the expected null so far; its forward test stays open. **RAT-188 makes it run by itself in every tree** (built
and passed in DEV, section 6W; RAT-189 the operational amendment); not yet released.

1. **RAT-188's remaining gates, in the owner's order (entry 1308), each on his word:**
   (a) **task T052** for the local runner, in a throwaway folder under `D:\\DELETE_ME`: the native Windows check of
   `Run_Research.bat` and `Run_Studies.bat` with stand-ins (a job ending 0 then 1; no words; help in its forms;
   `"" --help`; `--rebuild "" --help`; one game; a rebuild word; a study failing with 3 and one ending `exit /b -1`,
   each followed by another study; a REM-ed study after a failure; `Run_Studies.bat`'s own code), then DEV's whole
   suite natively; its report to the reviewer.
   (b) **DEV's old E_68 reports moved aside** by the owner (kept; Claude gives the exact commands); then a DEV run of
   the moved code, and Claude compares the old and new scored lines and NEXT laws.
   (c) **DEV's proof** (manual 6.3) for the engine line.
   (d) **helper 1 and the release** into QA and both PRODs: one recalculation per tree and one remake of reports.
   After (d), E_68's forward test grows by itself after each clean research job in every tree; the 3900X PROD's
   reading is the project's. Claude appends each new reading to the add-only record by the bands when the owner
   brings its TXT, and the reviewer reads it. The first Oz Lotto report after 1713 resolves the refusal of entry
   1296.''')
h = swap(h, '''**The E_68 study** (RAT-127): built, run and assessed (section 6V; item 0, 1); its forward test
open.''', '''**The E_68 study** (RAT-127): built, run and assessed (section 6V); run in every tree
by RAT-188 and RAT-189 once released (section 6W; item 1); its forward test open.''')

# --- section 9: the numbers
h = swap(h, '''next decision log entry 1299 (1298 records this handover,
  v120); the next free RAT is RAT-188; the next local-runner task is T052;''',
         '''next decision log entry 1310 (1309 records this handover,
  v121); the next free RAT is RAT-190; the next local-runner task is T052;''')

lines = h.split('\n')
assert h.isascii()
long_new = [l for l in lines if len(l) > 120 and not l.startswith('|')]
old_long = [l for l in read(SRC).split('\n') if len(l) > 120 and not l.startswith('|')]
assert len(long_new) <= len(old_long), [l for l in long_new if l not in old_long]
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

# --- the introductory blurb
b = read(BLURB_SRC)
b = swap(b, 'Introductory blurb for H-1 v120', 'Introductory blurb for H-1 v121')
b = swap(b, 'independent reviewer (its handover is the newest H-2 in doc/HANDOVER: H-2 v120 or later)',
         'independent reviewer (its handover is the newest H-2 in doc/HANDOVER: H-2 v121 or later)')
b = swap(b, '''The previous Claude chat left you a handover, H-1 v120: doc/HANDOVER/Claude_Primary_Handover_H1_v120.md (H-1 v98,
the full refresh at the end of the build and install phase, with sections 6A to 6V added on 13 to 19 December).
Its sections 0 to 10 and 6A to 6V are current; its Appendix H keeps the previous handover's history unchanged.''',
         '''The previous Claude chat left you a handover, H-1 v121: doc/HANDOVER/Claude_Primary_Handover_H1_v121.md (H-1 v98,
the full refresh at the end of the build and install phase, with sections 6A to 6W added on 13 to 20 December).
Its sections 0 to 10 and 6A to 6W are current; its Appendix H keeps the previous handover's history unchanged.''')
b = swap(b, 'WHERE THINGS STAND (19 December 2026, 23:24):', 'WHERE THINGS STAND (20 December 2026, ' + NOW + '):')
b = swap(b, '''RESEARCH (H-1 v120 sections 6A to 6V):''', '''RESEARCH (H-1 v121 sections 6A to 6W):''')
b = swap(b, '''(RAT-187): A, E_68's ratified study, is DONE: built in DEV (a_p_r_i_r_DEV/studies/E_068), passed by the
reviewer, run by me and assessed: no band reached in either game, the expected null so far; its forward test stays
open as I rerun it after new draws (record: exchange/E68_STUDY/E68_Study_Record.md). B, one short exit-order
specification (E_29 against E_30), parked if it adds nothing E_31 and E_22 do not, is NEXT on my word (design
work; my Fable allowance may be short: we weigh the options then). C closed. I have also asked for a later joint''',
         '''(RAT-187): A, E_68's ratified study, is DONE: built in DEV, passed by the reviewer, run by me and assessed: no
band reached in either game, the expected null so far (record: exchange/E68_STUDY/E68_Study_Record.md). So that it
is never forgotten, RAT-188 makes it run by itself after every clean research job in every tree (it now lives in
a_p_r_i_r_DEV/src/reporting/studies/E_068, listed in a new root command Run_Studies.bat), and RAT-189 amends
RAT-127 operationally; built and passed, NOT yet released. The remaining gates, in my order: task T052 (the local
runner's native Windows check of the two BATs and the full suite), DEV's old E_68 reports moved aside, DEV's
proof, then the release. After them, B, one short exit-order specification (E_29 against E_30), parked if it adds
nothing E_31 and E_22 do not (design work; my Fable allowance may be short: we weigh the options then).
C closed. I have also asked for a later joint''')
b = b.replace('H-1 v120 section 2', 'H-1 v121 section 2').replace('H-1 v120 section 9', 'H-1 v121 section 9')
b = b.replace('then read H-1 v120 and', 'then read H-1 v121 and')
assert 'v120' not in b, [l for l in b.split('\n') if 'v120' in l]
assert b.isascii()
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
