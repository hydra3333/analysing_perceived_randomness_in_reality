"""Build H-1 v120 from H-1 v119 by named replacements (no other line changes). Run from the repository root.

    python build_h1v120.py HH:MM
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v120.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v119.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v120.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v119_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v120_introductory_blurb.md'
NOW = sys.argv[1]


def read(path):
    return open(path, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(text, old, new):
    if text.count(old) != 1:
        sys.exit('not found exactly once: ' + old[:80])
    return text.replace(old, new)


h = read(SRC)

# --- the title and header (v119's header kept, flattened)
old_title = h[:h.index('\n\n') + 2]
old_header = h[h.index('Version v119, 18 December 2026, 23:03'):h.index("H-1 v118's header, kept")]
flat = ' '.join(old_header.split())
kept = '\n'.join(textwrap.wrap("H-1 v119's header, kept: " + flat, 120, break_long_words=False, break_on_hyphens=False))
new_top = (
    "# H-1 v120 - the Claude web chat's handover (H-1 v119 with section 6V: E_68's study built, run and assessed)\n\n"
    'Version v120, 19 December 2026, ' + NOW + ': H-1 v119 with a new section 6V (entries 1288 to 1297) and its stale\n'
    "lines put right: sections 0, 1, 7, 8 and 9 now give **E_68's study built in DEV (`studies/E_068/`), passed by\n"
    "the reviewer (FINAL PASS after E68B-C01 to C04), run by the owner and assessed: no band reached in either\n"
    "game, the expected null; the forward test open**; **owner helper 4** (PROD data into DEV); the owner's later\n"
    "**assessment of commands that are hard to find** (entry 1292, not started); **the reviewer on H-2 v120**; and\n"
    "**B next, with the owner's Fable allowance nearly spent** (options to weigh when it begins). Nothing else\n"
    "changed. Read 6A to 6V after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude\n"
    "chat that took over at entry 1181, on Opus, at the owner's word (23:17, \"then update handover and all\n"
    "related/mentioned docs\").\n\n")
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

# --- section 0, item 2: one more stale-word note (the study's own wording)
h = swap(h, '''   waiting (parked, entries 1273 and 1274), and the catalogue line of E_68 still reads "to specify".''',
         '''   waiting (parked, entries 1273 and 1274), and the catalogue line of E_68 still reads "to specify" (it is now
   built as a study, entry 1289). **E_68's own wording to correct at its next real change** (a study file change
   makes the next run CONTINUITY UNCERTAIN until its old reports are moved aside): its README's and TXT report's
   mention of `Copy_From_Backup.bat` should say "from an unpacked release" (entry 1292).''')

# --- section 1: the reviewer's handover and what it has reviewed
h = swap(h, '''- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v116**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v116_20261218.md`, `c7fea03`,
  SHA-256 `8243e4fcb6ff8af577de7e36cbc0857a71776924dd210007ed18bf21c72dd4c3`;
  blurb `d768c89`, SHA-256 `825d58840a8feb25713f7424657606621998dbd1c94dc398a3de7931e029365c`;
  recorded at entry 1283).''', '''- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v120**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v120_20261219.md`, `abb0509d`,
  SHA-256 `6ca0190050ad0b49cca9669a56c558df0e9f6d5835d1d14b5bde194c351defba`;
  blurb `9a7cfe16`, SHA-256 `abaa537e1920e55406340b4eba8d1ba0c2f70a250a2077858d536d1654a5019f`;
  recorded at entry 1297).''')
h = swap(h, '''passed, the planted worlds' figures equal). **Not yet reviewed by it:** Claude's MORPH provers of entry 1280
  (suggestive, on the owner's files) and E_68's compatibility check (entry 1286).''',
         '''passed, the planted worlds' figures equal). **E_68's study:** its code review CONDITIONAL PASS (E68B-C01 to
  C04, `c26b3d5f`), corrected (entry 1290), FINAL PASS (`57e7c63e`); its reading of the first runs concurred
  (entry 1297, with an addendum to the study record). **Not yet reviewed by it:** Claude's MORPH provers of entry
  1280 (suggestive, on the owner's files).''')

# --- section 6V, after 6U
h = swap(h, '''  arms, only the best-of-many reading means anything.

## 7. Where everything is''', '''  arms, only the best-of-many reading means anything.

## 6V. Since H-1 v119: E_68's study built, reviewed, run and assessed; helper 4 (entries 1288 to 1297)

- **Entry 1288:** H-1 v119.
- **Entry 1289: E_68's study built in DEV** (`3f5626c`, on Opus, coding practices met): `studies/E_068/` holds
  `collective_law_v1.py` (the pure law; both routes; exact fractions), `study_e68.py` (the walk-forward program:
  enter_tree DEV, the tree lock for the whole run, the permitted view at every target up to last + 1, both routes'
  laws compared before `read_outcome`, PAST / FORWARD (restart at Powerball 1594, Oz Lotto 1712) / NEXT, the
  continuity guard, `.writing` then rename, one log line a run), `Run_Study_E68.bat` (POWERBALL, OZLOTTO or BOTH)
  and `README_E68_STUDY.md`; tests `tests/test_research_study_E_068.py`. It writes only under
  `results\\studies\\E_068\\`; it is not a method, is never released and moves no fingerprint. Exit codes 0 / 2
  (refused before any game: console only) / 3 (a game REFUSED or CONTINUITY UNCERTAIN: logged).
- **Entry 1290: the reviewer's CONDITIONAL PASS corrected** (`656618eb`): E68B-C01 the routes made independent
  (route 2 has its own rounding, candidates, sine, amp, cap, weights, normaliser, chance and factor; both laws kept
  until each route's factor is compared; both counts checked); C02 a strict byte-for-byte continuity guard; C03 the
  ratification commit `f8132462` in every report, a missing study file refused, the README's fair-game sentence
  corrected, the add-only record `exchange/E68_STUDY/E68_Study_Record.md` opened; C04 refusals stated exactly, the
  last draw kept on refusal. 52 tests; the invented end-to-end CSV byte-identical to the first build's. Evidence in
  `exchange/CLAUDE_WEB_TOOLS/e68_build/`. **Entry 1291: FINAL PASS** (`57e7c63e`).
- **Entry 1292: commands that are hard to find.** Looking for `Copy_From_Backup.bat` in DEV's top folder, the owner
  found it absent: it exists only in an unpacked release (RAT-163 S7; in DEV its source is `installer\\start\\`),
  and Claude's steps and the study's README had not said so. **His decision: a later joint assessment with the
  reviewer of commands that are hard to find, `Copy_From_Backup` first** (inventory in the entry: the two start
  programs; DEV's `compare_science_with_backup.py`, `method_template\\diagnose.py`, the test suite's typed command,
  `studies\\E_068\\Run_Study_E68.bat`, `cpu_topology_tester\\`; the owner's helpers outside the tree). Not started;
  design work. **Kept with it (entry 1295): the roughly 250 identical W3 notices after a copy of data into DEV.**
  R-051 holds it.
- **Entries 1293 to 1295: owner helper 4** `exchange/OWNER_SCRIPTS/4_DEV_Copy_From_PROD_DATA_3900X.bat` (helper 3
  by named replacements: target DEV, scope data). Run 1 of the study had read Powerball only to 1595; the owner ran
  helper 4: PROD's after-job backup of 17 December (pairs accepted, 1596 and 1713), DEV backed up first, data
  copied, DEV's own job clean. The W3 start notices are expected (each tree keeps its own `IN_PLACE_SINCE`; PROD's
  record brought other starts; DEV's files govern).
- **Entries 1296 and 1297: the first readings assessed.** Run 2: Powerball DONE to 1596; Oz Lotto REFUSED ("exists
  with other bytes": the copied results file has the same draws but another SHA-256 and ledger version, recorded in
  the TXT; the CSV identical; specified and harmless; the next draw resolves it). **Neither game reached the noting
  band in either reading:** PAST (exploratory) Powerball -12.684 bits final, peak 0.372, lowest -13.520, over 346
  draws; Oz Lotto -4.472 final, peak 0.617, lowest -4.472, over 134. FORWARD: Powerball 3 draws (-0.105, peak 0,
  lowest -0.216); Oz Lotto 2 draws (0.061, peak 0.061, lowest 0). **The finding as it stands: no evidence of a
  collective two-wave rhythm under the declared E_68 test so far; the exploratory readings are consistent with the
  expected null; the forward study remains open.** The reviewer concurred (H-2 v120) and its addendum (the lowest
  points, more exact wording) is in the record. The forward test grows when the owner reruns the study after new
  draws; no rerun is scheduled.
- **How the process went (Claude):** the specification was exact enough that the known answers matched on the first
  run; the reviewer's four findings were each right and narrow, and its recheck closed them without a further cycle.
  The snags were in operating the study, not its science: a command that is hard to find and a flood of expected
  notices. Both are now named for the owner's later assessment.

## 7. Where everything is''')

# --- section 7
h = swap(h, '''| Handovers | in force in `doc/HANDOVER/` (H-1 v119; H-2 v116 or later); earlier ones in Git |''',
         '''| Handovers | in force in `doc/HANDOVER/` (H-1 v120; H-2 v120 or later); earlier ones in Git |
| The owner's helper BATs | `exchange/OWNER_SCRIPTS/`: 1 flag and release, 2a and 2b update QA and PROD, 3 copy PROD into QA (3900X), 3 update the i5's PROD, **4 copy PROD's data into DEV** (entry 1294); the manual's guide before section 1 |''')
h = swap(h, '''| E_68's study | ratified `doc/Predictive_Randomness_E68_Study_Specification_v0_2.md` (RAT-127); the compatibility check `exchange/Claude_E68_Compatibility_Check_20261218.md` |''',
         '''| E_68's study | ratified `doc/Predictive_Randomness_E68_Study_Specification_v0_2.md` (RAT-127); the compatibility check `exchange/Claude_E68_Compatibility_Check_20261218.md`; **built in DEV `a_p_r_i_r_DEV/studies/E_068/`** (run by `Run_Study_E68.bat` there; reports under DEV's `results\\studies\\E_068\\`, never committed but the owner's TXTs as he chooses) and `a_p_r_i_r_DEV/tests/test_research_study_E_068.py`; build evidence `exchange/CLAUDE_WEB_TOOLS/e68_build/`; the reviewer's code review, recheck and reading in `exchange/ChatGPT_E68_*`; **the add-only record `exchange/E68_STUDY/E68_Study_Record.md`** |''')
h = swap(h, '''the E_68 study `doc/Predictive_Randomness_E68_Study_Specification_v0_2.md` (RAT-127, not built) |''',
         '''the E_68 study `doc/Predictive_Randomness_E68_Study_Specification_v0_2.md` (RAT-127; built and run, row above) |''')
h = swap(h, '''`src/evaluation/divisions.py`, `installer/` (the receiver, planner, copying, checks, start programs), `deploy/`''',
         '''`src/evaluation/divisions.py`, `studies/E_068/` (E_68's study, entry 1289), `installer/` (the receiver, planner, copying, checks, start programs), `deploy/`''')

# --- section 8
h = swap(h, '''**0. Now (entry 1287): RAT-187's work, A then B.** All four trees hold 104 methods in 38 families (E_077's release,
entry 1268); results through Powerball 1596 and Oz Lotto 1713. The R-040 programme is closed (five ideas built and
released, five parked; section 6U); R-046 is closed (RAT-186); the morph spacetime lines are halted (entry 1284).

1. **A: E_68's study, the build (GO, entry 1287).** From the ratified specification
   `doc/Predictive_Randomness_E68_Study_Specification_v0_2.md` (RAT-127) as checked at entry 1286: the pure module
   (both routes, closed-form counts, the frozen table checked against `wave_fit_v1.py`), the program
   `studies/E_068/study_e68.py` with its continuity guard, reports and log, the launcher `Run_Study_E68.bat`, the
   README (naming `Copy_From_Backup.bat ... DEV data`), and `tests/test_research_study_E_068.py` (with the
   text-form check of `studies\\E_068\\`). Forward start Powerball 1594, Oz Lotto 1712, kept by the owner. Then the
   reviewer's code review; **running it in DEV needs the owner's separate GO.** Builds on Opus.
2. **B: one exit-order specification** (E_29 first-out against E_30 order-conditioned; at most two variants; the
   reviewer's novelty condition; parked at the specification if it fails). On Fable.''',
         '''**0. Now (entry 1297): RAT-187's B.** All four trees hold 104 methods in 38 families (E_077's release, entry
1268); results through Powerball 1596 and Oz Lotto 1713 (DEV's data copied from PROD, entry 1295). The R-040
programme is closed (five ideas built and released, five parked; section 6U); R-046 is closed (RAT-186); the morph
spacetime lines are halted (entry 1284). **A, E_68's study, is done** (section 6V): built, passed, run and assessed,
the expected null so far; its forward test stays open.

1. **E_68's forward test (the owner, when he wishes):** after new draws, bring DEV's data up to date (helper 4)
   and run `Run_Study_E68.bat BOTH` in `a_p_r_i_r_DEV\\studies\\E_068\\`; Claude appends each new reading to the
   add-only record by the bands, and the reviewer reads it. The first Oz Lotto report after 1713 resolves the
   refusal of entry 1296. No rerun is scheduled.
2. **B: one exit-order specification** (E_29 first-out against E_30 order-conditioned; at most two variants; the
   reviewer's novelty condition; parked at the specification if it fails). Design work, by the owner's rule on
   Fable; **the owner's Fable allowance is nearly spent (19 December):** weigh the options with him when B begins
   (wait for the allowance to return, or write it on Opus with the reviewer told to be extra vigilant).
2a. **The assessment of commands that are hard to find (R-051, entry 1292):** a joint assessment with the reviewer
   toward a joint recommendation for the owner's formal decision; `Copy_From_Backup` first, then the inventory, and
   the W3 notice flood after a data copy (entry 1295). Design work; not started; on the owner's word.''')
h = swap(h, '''are not built. **The E_68 study** (RAT-127): build GO at entry 1287, forward start kept at Powerball 1594 and
Oz Lotto 1712 (item 0).''', '''are not built. **The E_68 study** (RAT-127): built, run and assessed (section 6V; item 0, 1); its forward test
open.''')
h = swap(h, '''R-048 (record envelope; the owner kept it parked on 18 December), R-050 (learned relational geometry), ideas''',
         '''R-048 (record envelope; the owner kept it parked on 18 December), R-050 (learned relational geometry), ideas''')

# --- section 9: the numbers
h = swap(h, '''- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1289 (1288 records this handover,
  v119); the next free RAT is RAT-188; the next local-runner task is T052; the open reminders are R-031, R-032, R-035
  (postponed by the owner), R-037, R-042, R-047, R-048 and R-050 (the leads), with the older carried items; R-044''',
         '''- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1299 (1298 records this handover,
  v120); the next free RAT is RAT-188; the next local-runner task is T052; the open reminders are R-031, R-032, R-035
  (postponed by the owner), R-037, R-042, R-047, R-048 and R-050 (the leads), R-051 (commands that are hard to
  find), with the older carried items; R-044''')

lines = h.split('\n')
assert h.isascii()
long_new = [l for l in lines if len(l) > 120 and not l.startswith('|')]
old_long = [l for l in read(SRC).split('\n') if len(l) > 120 and not l.startswith('|')]
assert len(long_new) <= len(old_long), [l for l in long_new if l not in old_long]
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

# --- the introductory blurb
b = read(BLURB_SRC)
b = swap(b, 'Introductory blurb for H-1 v119', 'Introductory blurb for H-1 v120')
b = swap(b, 'independent reviewer (its handover is the newest H-2 in doc/HANDOVER: H-2 v116 or later)',
         'independent reviewer (its handover is the newest H-2 in doc/HANDOVER: H-2 v120 or later)')
b = swap(b, '''The previous Claude chat left you a handover, H-1 v119: doc/HANDOVER/Claude_Primary_Handover_H1_v118.md (H-1 v98,
the full refresh at the end of the build and install phase, with sections 6A to 6U added on 13 to 18 December).
Its sections 0 to 10 and 6A to 6U are current; its Appendix H keeps the previous handover's history unchanged.''',
         '''The previous Claude chat left you a handover, H-1 v120: doc/HANDOVER/Claude_Primary_Handover_H1_v120.md (H-1 v98,
the full refresh at the end of the build and install phase, with sections 6A to 6V added on 13 to 19 December).
Its sections 0 to 10 and 6A to 6V are current; its Appendix H keeps the previous handover's history unchanged.''')
b = swap(b, 'WHERE THINGS STAND (18 December 2026, 23:03):', 'WHERE THINGS STAND (19 December 2026, ' + NOW + '):')
b = swap(b, '''RESEARCH (H-1 v119 sections 6A to 6U):''', '''RESEARCH (H-1 v120 sections 6A to 6V):''')
b = swap(b, '''(RAT-187): A, build E_68's ratified study (its compatibility check passed; forward start Powerball 1594 and Oz
Lotto 1712 kept; build GO given); B, one short exit-order specification (E_29 against E_30), parked if it adds
nothing E_31 and E_22 do not; C closed. NEXT: E_68's build, then the reviewer's code review; running it needs my
separate GO; then B.''', '''(RAT-187): A, E_68's ratified study, is DONE: built in DEV (a_p_r_i_r_DEV/studies/E_068), passed by the
reviewer, run by me and assessed: no band reached in either game, the expected null so far; its forward test stays
open as I rerun it after new draws (record: exchange/E68_STUDY/E68_Study_Record.md). B, one short exit-order
specification (E_29 against E_30), parked if it adds nothing E_31 and E_22 do not, is NEXT on my word (design
work; my Fable allowance may be short: we weigh the options then). C closed. I have also asked for a later joint
assessment of commands that are hard to find (R-051; not started).''')
b = b.replace('H-1 v119 section 2', 'H-1 v120 section 2').replace('H-1 v119 section 9', 'H-1 v120 section 9')
b = b.replace('then read H-1 v119 and', 'then read H-1 v120 and')
assert 'v119' not in b and 'v116' not in b, [l for l in b.split('\n') if 'v119' in l or 'v116' in l]
assert b.isascii()
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
