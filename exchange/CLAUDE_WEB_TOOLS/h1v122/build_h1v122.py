"""Build H-1 v122 from H-1 v121 by named replacements (no other line changes). Run from the repository root.

    python build_h1v122.py HH:MM
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v122.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v121.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v122.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v121_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v122_introductory_blurb.md'
NOW = sys.argv[1]


def read(path):
    return open(path, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(text, old, new):
    if text.count(old) != 1:
        sys.exit('not found exactly once: ' + old[:80])
    return text.replace(old, new)


def fill(text, indent=''):
    return '\n'.join(textwrap.wrap(' '.join(text.split()), 120, initial_indent=indent, subsequent_indent=indent,
                                   break_long_words=False, break_on_hyphens=False))


h = read(SRC)
old_title = h[:h.index('\n\n') + 2]
old_header = h[h.index('Version v121, 20 December 2026'):h.index("H-1 v120's header, kept")]
kept = fill("H-1 v121's header, kept: " + ' '.join(old_header.split()))
new_top = (
    "# H-1 v122 - the Claude web chat's handover (H-1 v121 with section 6X: RAT-188 released; RAT-190 the same-range fix)\n\n"
    + fill('Version v122, 20 December 2026, ' + NOW + ': H-1 v121 with a new section 6X (entries 1309 to 1320) and its '
           'stale lines put right: sections 0, 1, 7, 8 and 9 now give **task T052 PASS on Windows (confirmed by the '
           'reviewer)**, **RAT-188 gates 3 to 5 done: DEV\'s old E_68 reports compared and kept aside, DEV\'s proof '
           'SAME, the release installed in QA and both PRODs**, **the finding that E_68 refuses after an updater run '
           'that adds no draw (a NO_CHANGE ledger line)**, and **its fix RAT-190: designed, reviewed (FINAL PASS), '
           'ratified, built in DEV (`a285e42e`), now with the reviewer for its build review**, then DEV\'s check and '
           'the release with each tree\'s check; and **the reviewer on H-2 v123**. B waits behind them. Nothing else '
           'changed. Read 6A to 6X after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the '
           'Claude chat that took over at entry 1181, on Opus (the owner\'s Fable allowance ran out at 15:49).')
    + '\n\n')
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

h = swap(h, '''**DEV's copy is
   ahead of the trees' (entries 1305, 1306):** it puts right the R-040 programme paragraph (ideas 6 to 10 parked)
   and E_68's catalogue line, and adds `Run_Studies.bat` (Appendix A) and `Run_Research.bat`'s studies step; every
   tree receives it with RAT-188's release (section 8, item 1).''', '''**Since RAT-188's
   release (entry 1314) every tree has the copy** that puts right the R-040 programme paragraph (ideas 6 to 10
   parked) and E_68's catalogue line, and adds `Run_Studies.bat` (Appendix A) and `Run_Research.bat`'s studies
   step. RAT-190 does not change the manual.''')

h = swap(h, '''**Its handover in force: H-2 v121**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v121_20261220.md`, `fd2ec7bf`,
  SHA-256 `15818c7cc84439ef399efffc3038c1873cc7cac98096281d50813c516ef98525`;
  blurb `406ecfb0`, SHA-256 `44ae1edaf416602a6257fb18568b90db2c29fc7b9797da015127f58cc043e2a5`;
  recorded at entry 1306).''', '''**Its handover in force: H-2 v123**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v123_20261220.md`, `376e8c7c`,
  SHA-256 `ab5e1ffd2d67e5f0d19d8b7821181778b19bf59143b66ae41ef9de0f8e82c92b`;
  blurb `aacd70c3`, SHA-256 `ff63617746424f59b1be5e27fdf16e3eb17c1ad6fb68b7305031586040623fed`;
  recorded at entry 1321).''')
h = swap(h, '''**Still owed
  to it:** T052's report (the native Windows evidence it asked for).''', '''T052's report
  confirmed (`faaa411a`, entry 1312). **RAT-190 (E_68's same-range fix):** its design review CONDITIONAL PASS
  (R190-C01 to C05, `002c6031`) and focused recheck FINAL PASS (`65643dd8`). **Still owed to it:** RAT-190's build
  review (commit `a285e42e`, blurb sent 16:45).''')

six_x = '''## 6X. Since H-1 v121: T052 PASS; RAT-188 released; the NO_CHANGE refusal and its fix RAT-190 (1309 to 1320)

- **Entry 1309:** H-1 v121. **Entries 1310, 1311: task T052** (`inbox/TASK_T052.md`, program
  `TASK_T052_bat_check.py`): in `D:\\DELETE_ME\\a_p_r_i_r\\T052`, a stand-in tree with the two BATs byte for byte, a
  stand-in research job and stand-in studies; 25 cases by `cmd.exe /d /s /c`, every line and exit code compared;
  every `Run_Research.bat` case with `--no-update`. **PASS on Windows** (report `d9b97175`): all 25 cases; DEV's
  whole suite at `a9fc4129` 1633 tests OK in 1420.8 s, 3 skips (the POSIX test; two E_068 tests needing a file
  symbolic link, which the PC does not allow; both pass in the cloud). The cloud's own whole-suite run (743 s) had
  two Ctrl+C failures only because it was started in the background (SIGINT ignored); both pass in the foreground.
  The reviewer confirmed (`faaa411a`).
- **Entry 1312: gate 3.** DEV's old E_68 report pairs moved, kept, to `T:\\a_p_r_i_r_kept\\E68_DEV_reports_before_RAT188`;
  `Run_Studies.bat` DONE both games; Claude's read-only `exchange/CLAUDE_WEB_TOOLS/e68_gate3/compare_kept_with_new.py`:
  every scored line equal byte for byte, every NEXT law equal at its draw: GATE 3 COMPARISON PASS. Readings
  unchanged (run 3 in the E_68 record).
- **Entry 1313: gate 4, DEV's proof RESULT: SAME** (backup `DEV_3900X_20261220_115923_on_demand.zip`; engine
  `1aa98511` to `821891e4`; TIME on every line; methods 104/104, nothing missing, unexpected or changed). The flag
  commit is `9ddf55be`. The root-files fingerprint on the owner's disk differs from the committed files' (as at 17
  December; most likely his `requirements.txt`); not the engine. MEASURE not done (no reporting code changed).
- **Entry 1314: gate 5, the release, installed everywhere** (the owner: "IT IS INSTALLED EVERYWHERE"). Then, in DEV,
  a `Run_Research.bat` with the updater and no new draw: the updater's `if not new:` branch appends a NO_CHANGE
  ledger line (version + 1; the file unchanged); E_68's TXT records the version, so the study refused both games
  ("exists with other bytes"), exit 3, WARNING. With RAT-188 this would happen after every such run in every tree.
- **Entries 1315 to 1319: the fix, RAT-190.** The owner: "i need a fix". Designed on Fable, which ran out after one
  read-only step (nothing mangled: checked), then on Opus with the reviewer extra vigilant. The owner chose option
  A modified: the superseded E_68 report pairs are deleted in each tree (not kept), for this transition only. The
  reviewer's CONDITIONAL PASS (R190-C01 withdraw the advice to ignore the warning; C02 identical E_68 output is not
  identical draws, equal ring totals; C03 two validated values substituted for an exact byte comparison, the
  continuity guard first; C04 more test variations; C05 the deletion limited to superseded pairs, the README not
  generalised) and FINAL PASS with a rollout clarification (check each tree's log and reports before deleting; a
  disputed pair compared first). The owner ratified v0.4 as RAT-190 with the TXT's amendment line naming RAT-190:
  `doc/Predictive_Randomness_E68_Operational_Amendment_RAT190.md`.
- **Entry 1320: RAT-190 built** (`a285e42e`): `study_e68.py` (`same_output_as_on_disk`, the note, the amendment
  line), README, twelve tests and five planted faults; 202 tests OK; the demonstration (old program REFUSED, new
  LEFT AS IS, CSVs identical; the transition comparison PASS, and DIFFERENT with one byte changed). The rollout's
  tool: `exchange/CLAUDE_WEB_TOOLS/e68_fix/compare_e68_transition.py`.
- **Until RAT-190 is installed:** an E_68 refusal "exists with other bytes" after an updater run with no new draw is
  this case; keep the files; anything else goes to Claude. The owner copied no data since helper 4 (19 December).
- **How the process went (Claude):** the T052 and gate steps ran cleanly. The NO_CHANGE interaction was missed by
  both AIs at RAT-188 (entry 1296 saw it once); RAT-190's review tightened my first design well (C02's equal-total
  point was a real correction). Lesson: when a study is made to run automatically, follow an ordinary second run
  of every input it records all the way through.

## 7. Where everything is'''
h = swap(h, '''  the console. Designed on Opus with the reviewer extra vigilant; it was.

## 7. Where everything is''', '''  the console. Designed on Opus with the reviewer extra vigilant; it was.

''' + six_x)

h = swap(h, '''| Handovers | in force in `doc/HANDOVER/` (H-1 v121; H-2 v121 or later); earlier ones in Git |''',
         '''| Handovers | in force in `doc/HANDOVER/` (H-1 v122; H-2 v123 or later); earlier ones in Git |''')
h = swap(h, '''and RAT-189's `doc/Predictive_Randomness_E68_Operational_Amendment_RAT189.md`**; RAT-188's evidence the `_rat188` files''',
         '''and RAT-189's `doc/Predictive_Randomness_E68_Operational_Amendment_RAT189.md`**, and RAT-190's (a report for the same draw range from another version of the results file) `doc/Predictive_Randomness_E68_Operational_Amendment_RAT190.md`; RAT-188's evidence the `_rat188` files; RAT-190's `exchange/CLAUDE_WEB_TOOLS/e68_fix/`''')

h = swap(h, '''**0. Now (entry 1308): RAT-188's remaining gates, then RAT-187's B.**''',
         '''**0. Now (entry 1320): RAT-190's build review and rollout, then RAT-187's B.**''')
h = swap(h, '''**RAT-188 makes it run by itself in every tree** (built
and passed in DEV, section 6W; RAT-189 the operational amendment); not yet released.''',
         '''**RAT-188 makes it run by itself in every tree** (released
everywhere, entry 1314); **RAT-190** (built, entry 1320) stops it refusing after an updater run with no new draw.''')
start = h.index("1. **RAT-188's remaining gates, in the owner's order (entry 1308), each on his word:**")
end = h.index('2. **B: one exit-order specification**')
item1 = '''1. **RAT-190's steps, each on the owner's word** (doc/Predictive_Randomness_E68_Operational_Amendment_RAT190.md,
   sections 3 and 5):
   (a) **the reviewer's build review** of `a285e42e` (blurb sent 16:45 on 20 December); corrections if any.
   (b) **DEV:** the owner pulls, shows Claude DEV's `results\\studies\\E_068` folder and `E68_STUDY_LOG.txt`; DEV's
   two pairs (Powerball to 1596, Oz Lotto to 1713) are disputed (refused at 14:58), so he moves them into
   `D:\\DELETE_ME\\E68_DEV_reports_before_RAT190`, runs `Run_Studies.bat` (DONE both), runs
   `compare_e68_transition.py <that folder> results\\studies\\E_068` with DEV's Python; Claude confirms TRANSITION
   CHECK PASS (pairs, counts, one NEXT per pair, DONE in the log); then he deletes that folder.
   (c) **the release:** helper 1 (flag and release; the reporting part only, no recalculation), then
   `2a_Update_QA_3900X.bat`, `2b_Update_PROD_3900X.bat`, then on the i4670 `3_Update_PROD_I4670.bat` (Claude gives
   the i4670's steps separately, as the owner asked). In each tree, right after the install and before any study
   runs: the folder and log shown to Claude; superseded pairs deleted where none is disputed; a disputed pair moved
   aside and compared first; an unresolved pair kept on `T:\\a_p_r_i_r_kept\\`; the log and `.writing` files never
   deleted; then `Run_Studies.bat` (DONE).
   (d) afterwards a run with the updater and no new draw shows LEFT AS IS in every tree. E_68's forward test then
   grows after each clean job; the 3900X PROD's reading is the project's; Claude appends readings to the add-only
   record when the owner brings a TXT.
'''
h = h[:start] + item1 + h[end:]
h = swap(h, '''**The E_68 study** (RAT-127): built, run and assessed (section 6V); run in every tree
by RAT-188 and RAT-189 once released (section 6W; item 1); its forward test open.''',
         '''**The E_68 study** (RAT-127): built, run and assessed (section 6V); run in every tree
by RAT-188 and RAT-189 (released, sections 6W, 6X); RAT-190 its fix (item 1); its forward test
open.''')
h = swap(h, '''next decision log entry 1310 (1309 records this handover,
  v121); the next free RAT is RAT-190; the next local-runner task is T052;''',
         '''next decision log entry 1322 (1321 records this handover,
  v122); the next free RAT is RAT-191; the next local-runner task is T053;''')

assert h.isascii()
old_long = [l for l in read(SRC).split('\n') if len(l) > 120 and not l.startswith('|')]
new_long = [l for l in h.split('\n') if len(l) > 120 and not l.startswith('|')]
assert len(new_long) <= len(old_long), [l for l in new_long if l not in old_long]
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

b = read(BLURB_SRC)
b = swap(b, 'H-2 v121 or later', 'H-2 v123 or later')
b = b.replace('v121', 'v122').replace('6A to 6W', '6A to 6X')
start = b.index('WHERE THINGS STAND (20 December 2026, ')
b = b[:start] + 'WHERE THINGS STAND (20 December 2026, ' + NOW + '):' + b[b.index('\n', start):]
start = b.index('(RAT-187): A, E_68')
end = b.index('C closed. I have also asked for a later joint')
b = b[:start] + fill('(RAT-187): A, E_68\'s ratified study, is DONE (the expected null so far; record: '
                     'exchange/E68_STUDY/E68_Study_Record.md). RAT-188 makes it run by itself after every clean '
                     'research job in every tree, and is RELEASED everywhere (20 December). Its first run after an '
                     'updater run with no new draw refused both games (the updater adds a NO_CHANGE ledger line; the '
                     'study\'s TXT records the version): RAT-190 fixes that, ratified and built in DEV, now with the '
                     'reviewer for its build review; then DEV\'s check and the release with each tree\'s check (H-1 '
                     'v122 section 8, item 1). After them, B, one short exit-order specification (E_29 against E_30), '
                     'parked if it adds nothing E_31 and E_22 do not (design work; my Fable allowance ran out on 20 '
                     'December: we weigh the options then).') + '\n' + b[end:]
assert 'v121' not in b, [l for l in b.split('\n') if 'v121' in l]
assert b.isascii()
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
