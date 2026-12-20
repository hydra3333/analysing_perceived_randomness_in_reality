"""Build H-1 v123 from H-1 v122 by named replacements (no other line changes). Run from the repository root.

    python build_h1v123.py HH:MM
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v123.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v122.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v123.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v122_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v123_introductory_blurb.md'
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
old_header = h[h.index('Version v122, 20 December 2026'):h.index("H-1 v121's header, kept")]
kept = fill("H-1 v122's header, kept: " + ' '.join(old_header.split()))
new_top = (
    "# H-1 v123 - the Claude web chat's handover (H-1 v122 with section 6Y: RAT-190 released; the exit order, RAT-191)\n\n"
    + fill('Version v123, 20 December 2026, ' + NOW + ': H-1 v122 with a new section 6Y (entries 1321 to 1334) and its '
           'stale lines put right: sections 1, 7, 8 and 9 now give **RAT-190 complete: its build review FINAL PASS, '
           'DEV\'s transition PASS and live check LEFT AS IS, released into QA and both PRODs with each tree\'s check**; '
           '**RAT-187 B complete: the exit-order specification written on Opus, the reviewer\'s CONDITIONAL PASS '
           '(EO-C01 to C04) and FINAL PASS, ratified as RAT-191 (both forms, as two families: E_29 FIRST_OUT_V1 and '
           'E_30 EXIT_LINK_V1)**; **the owner\'s build GO (entry 1334): the build of E_029 and E_030 is next**; '
           '**R-052 parked with its living notes** (a throw-away results database; choosing the current best 3 '
           'methods); and **the reviewer on H-2 v126**. Nothing else changed. Read 6A to 6Y after section 6. '
           '**Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry 1181, '
           'on Opus (the owner\'s Fable allowance ran out at 15:49).')
    + '\n\n')
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

h = swap(h, '''**Its handover in force: H-2 v123**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v123_20261220.md`, `376e8c7c`,
  SHA-256 `ab5e1ffd2d67e5f0d19d8b7821181778b19bf59143b66ae41ef9de0f8e82c92b`;
  blurb `aacd70c3`, SHA-256 `ff63617746424f59b1be5e27fdf16e3eb17c1ad6fb68b7305031586040623fed`;
  recorded at entry 1321).''', '''**Its handover in force: H-2 v126**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v126_20261220.md`, `f334ad7c`,
  SHA-256 `0aba260a926a903594cf432fdcfe76532c50b1fc20f15104468076d4be813c3e`;
  blurb `0fecfcfd`, SHA-256 `7761c607532bc4a3580e6ccb7ee491523cfc4d6de08be3081d297e60b0b043c5`;
  recorded at entry 1334).''')
h = swap(h, '''**Still owed to it:** RAT-190's build
  review (commit `a285e42e`, blurb sent 16:45).''', '''Its build review
  CONDITIONAL PASS (R190B-C01 to C03, `6546cb4c`) and recheck FINAL PASS (`b6c16faf`). **RAT-187 B (the exit
  order):** CONDITIONAL PASS on v0.1 (EO-C01 to C04, `b5cc8ea8`, its script `13bc4338`) and FINAL PASS on v0.2
  (`dec802c7`). **Still owed to it:** the news of RAT-191's ratification, the build GO and this handover (the next
  blurb); then the code review of E_029 and E_030.''')

six_y = '''## 6Y. Since H-1 v122: RAT-190 released; the exit order specified and ratified (RAT-191); R-052 (1321 to 1334)

- **Entry 1321:** H-1 v122. **Entries 1322, 1323: RAT-190's build review.** CONDITIONAL PASS (`6546cb4c`):
  R190B-C01 the transition checker did not establish whole-CSV equality; C02 an empty or absent moved folder, or an
  older disputed pair, could pass; C03 the README's "may". All three right (C01 and C02 real gaps); corrected in
  `c88a1e77` (`compare_e68_transition.py` takes the expected pairs GAME:LAST; same-range pairs RESOLVED only with the
  CSV byte for byte; an older pair PREFIX ONLY, not resolved; bad input DIFFERENT, never a traceback); twelve
  demonstration cases as expected; 202 tests OK. FINAL PASS (`b6c16faf`).
- **Entries 1324 to 1326: RAT-190 rolled out.** DEV: the two disputed pairs moved aside, `Run_Studies.bat` DONE, the
  checker TRANSITION CHECK PASS, the folder deleted; then `Run_Research.bat` with the updater and no new draw: LEFT AS
  IS for both games (stored ledger version 5, read 6). The release `RELEASE_3900X_20261220_181849` (flag `be8d39d7`):
  QA had no E_68 folder; the 3900X PROD and the i4670 PROD each had one undisputed pair a game, deleted directly (the
  logs kept); `Run_Studies.bat` DONE everywhere. **The project's reading (3900X PROD): Powerball forward 3 draws
  -0.105 bits, past -12.684; Oz Lotto forward 2 draws 0.061, past -4.472; no band reached.** RAT-190 is complete.
- **Entry 1327: RAT-187 B, the exit-order specification v0.1**
  (`exchange/Claude_Exit_Order_Specification_v0_1_20261220.md`), written on Opus with the reviewer told to be extra
  vigilant: E_29 FIRST_OUT (k times a ball's first-out count less its drawn count) and E_30 EXIT_LINK (for each
  ordered pair, the slope of the second ball's next appearance on the first ball's exit position, centred within the
  ball; the last draw's weights 2p - (k + 1) centred on the fair middle). Exact checks and 1,000 invented worlds of
  each kind (`exchange/CLAUDE_WEB_TOOLS/exit_order/`).
- **Entry 1328: the reviewer's CONDITIONAL PASS** (`b5cc8ea8`, script `13bc4338`; both of Claude's scripts rerun
  identically): EO-C01 the fair reference needs the orders independent from draw to draw given all the sets (an exact
  counterexample with mean 1/3); C02 state the laws and quantities; C03 exact separation examples (two 52-draw
  histories with the same sets: every installed method's forecast the same, the form's TOP changed) in place of
  categorical blindness; C04 evidence wording, the shrinkage note, build-time tests. All accepted after Claude rebuilt
  the examples independently with the installed modules (`exit_order_separation_check.py`: 102 of the 104 methods
  read the unordered view, the other two are E_31's, which score nought there). v0.2 written.
- **Entry 1329: FINAL PASS on v0.2** (`dec802c7`; the reviewer added E_22's second route at lag 1). The failed check
  behind entry 1328's split commit was a heading of 121 characters. **R-052 parked** (the owner's diversion of 21:10
  to 21:30): a throw-away relational database rebuilt from the reports after each `Run_Research.bat`, to query by
  hand and to help a joint view on choosing the current "best" 3 methods. **Entries 1330 to 1332:** its living notes
  `exchange/R052_Results_Database_Notes.md` (SQLite first, DuckDB second; the owner's approach: the schema kept as
  versioned SQL files, the database always rebuilt from them, never altered in place; his settings: foreign keys and
  recursive triggers on, STRICT tables with data types chosen with care, journal and synchronous off while loading,
  single access; the start-up file used through `sqlite3.exe -init` from a launcher beside the database). Parked;
  nothing installed or run.
- **Entry 1333: RAT-191 RATIFIED** ("yes ratify per your joint recommendations"): D1(i) both forms; D2(i) two catalogue
  families, E_29 `FIRST_OUT_V1` and E_30 `EXIT_LINK_V1`; the five differences approved. The ratified copy
  `doc/Predictive_Randomness_E29_E30_Method_Specification_v0_3.md` (made by `exit_order/make_v0_3.py`; no algorithm
  changed). **RAT-187 B is complete.**
- **Entry 1334:** this handover, and **the owner's build GO** for E_029 and E_030 (section 8, item 1).
- **How the process went (Claude):** RAT-190's rollout ran cleanly, tree by tree, with each tree's folder checked
  before anything was deleted. On the exit order the reviewer's turn 2 was sharp: its counterexample found a real gap
  in my statement of the fair reference, and its exact examples were a better proof than my wording. Nothing
  over-engineered crept in. My slip: a commit that went out without its records when a check failed in the same
  command; commits now stop on any failed check.

## 7. Where everything is'''
h = swap(h, '''  of every input it records all the way through.

## 7. Where everything is''', '''  of every input it records all the way through.

''' + six_y)

h = swap(h, '''| Handovers | in force in `doc/HANDOVER/` (H-1 v122; H-2 v123 or later); earlier ones in Git |''',
         '''| Handovers | in force in `doc/HANDOVER/` (H-1 v123; H-2 v126 or later); earlier ones in Git |''')
h = swap(h, '''RAT-190's `exchange/CLAUDE_WEB_TOOLS/e68_fix/`''',
         '''RAT-190's `exchange/CLAUDE_WEB_TOOLS/e68_fix/`. **The exit order (RAT-191):** the ratified `doc/Predictive_Randomness_E29_E30_Method_Specification_v0_3.md`; v0.1 and v0.2 and the reviews in `exchange/`; the evidence `exchange/CLAUDE_WEB_TOOLS/exit_order/`. **R-052's living notes:** `exchange/R052_Results_Database_Notes.md`''')

h = swap(h, '''**0. Now (entry 1320): RAT-190's build review and rollout, then RAT-187's B.** All four trees hold 104 methods in 38
families (E_077's release, entry 1268); results through Powerball 1596 and Oz Lotto 1713 (DEV's data copied from
PROD, entry 1295).''',
         '''**0. Now (entry 1334): the build of E_029 and E_030 (RAT-191), on the owner's GO.** All four trees hold 104
methods in 38 families (E_077's release, entry 1268); results through Powerball 1596 and Oz Lotto 1713 (DEV's data
copied from PROD, entry 1295).''')
h = swap(h, '''entry 1314); **RAT-190** (built, entry 1320) stops it refusing after an updater run with no new draw.''',
         '''entry 1314);
**RAT-190** (released everywhere, entry 1326) stops it refusing after an updater run with no new draw (LEFT AS
IS). **B, the exit order, is ratified as RAT-191** (section 6Y).''')
start = h.index("1. **RAT-190's steps, each on the owner's word**")
end = h.index('2a. **The assessment of commands that are hard to find')
items = '''1. **The build of E_029 and E_030 (the owner's GO, entry 1334)**, from the ratified
   `doc/Predictive_Randomness_E29_E30_Method_Specification_v0_3.md`, by the method template (RAT-102), on Opus:
   two families, `src/methods/E_029/FIRST_OUT_V1/` and `src/methods/E_030/EXIT_LINK_V1/`, each with its
   `core_v1.py`, `variants.py`, `VARIANT.json` (the `OPERATOR_DRAWN_ORDER` view, 52 earlier draws, both games) and
   `method.py`; E_031's `_config` and view check; both routes exact (E_29: draw by draw, and ball by ball; E_30:
   running moments, and explicit occasion lists); the tests of the specification's section 7 (the fair reference by
   enumeration, the sums, the one-ball barrel, renaming, the order matters, reversal, the known answers, the
   build-time tests for E_30, refusals), with planted faults; the manual's and README's lines. Testing: the two
   families' own tests and the method checks; nothing shared changes, so the whole DEV suite is assessed, not
   assumed (entry 1264). Then the reviewer's code review; the DEV run and the release each on the owner's word (as
   E_077's: 104 methods become 106 in 40 families).
2. **B is done** (RAT-191, entry 1333).
'''
h = h[:start] + items + h[end:]
h = swap(h, '''   the W3 notice flood after a data copy (entry 1295). Design work; not started; on the owner's word.''',
         '''   the W3 notice flood after a data copy (entry 1295). Design work; not started; on the owner's word.
2b. **R-052, parked:** a throw-away relational database of the results (SQLite), rebuilt after each run, and a joint
   view on choosing the current "best" 3 methods; the living notes `exchange/R052_Results_Database_Notes.md`; a
   joint discussion on the owner's word.''')
h = swap(h, '''by RAT-188 and RAT-189 (released, sections 6W, 6X); RAT-190 its fix (item 1); its forward test
open. E_29 and E_30: item 0, B.''', '''by RAT-188 and RAT-189 (released, sections 6W, 6X); RAT-190 its fix (released, 6Y); its forward
test open. E_29 and E_30: ratified as RAT-191, the build item 1.''')
h = swap(h, '''next decision log entry 1322 (1321 records this handover,
  v122); the next free RAT is RAT-191; the next local-runner task is T053;''',
         '''next decision log entry 1335 (1334 records this handover,
  v123, and the build GO); the next free RAT is RAT-192;
  the next local-runner task is T053;''')
h = swap(h, '''R-051 (commands that are hard to
  find), with the older carried items;''', '''R-051 (commands that are hard to
  find), R-052 (a results database; parked), with the older carried items;''')

assert h.isascii()
old_long = [l for l in read(SRC).split('\n') if len(l) > 120 and not l.startswith('|')]
new_long = [l for l in h.split('\n') if len(l) > 120 and not l.startswith('|')]
assert len(new_long) <= len(old_long), [l for l in new_long if l not in old_long]
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

b = read(BLURB_SRC)
b = swap(b, 'H-2 v123 or later', 'H-2 v126 or later')
b = b.replace('v122', 'v123').replace('6A to 6X', '6A to 6Y')
start = b.index('WHERE THINGS STAND (20 December 2026, ')
b = b[:start] + ('WHERE THINGS STAND (20 December 2026, ' + NOW + '): QA and PROD on the 3900X and the i5\'s PROD run '
                 'Python') + b[b.index('\n', start):]
start = b.index('(RAT-187): A, E_68')
end = b.index('C closed. I have also asked for a later joint')
b = b[:start] + fill('(RAT-187): A, E_68\'s ratified study, is DONE (the expected null so far; record: '
                     'exchange/E68_STUDY/E68_Study_Record.md); it runs by itself after every clean research job in '
                     'every tree (RAT-188), and RAT-190 (LEFT AS IS after an updater run with no new draw) is released '
                     'everywhere. B, the exit order, is ratified as RAT-191 (both forms, as two families: E_29 '
                     'FIRST_OUT_V1 and E_30 EXIT_LINK_V1; doc/Predictive_Randomness_E29_E30_Method_Specification_v0_3.md), '
                     'and I gave the GO for their build (H-1 v123 section 8, item 1): coding from a ratified '
                     'specification, on Opus.') + '\n' + b[end:]
b = swap(b, '''assessment of commands that are hard to find (R-051; not started). ''',
         '''assessment of commands that are hard to find (R-051; not started), and parked R-052 (a throw-away results
database and choosing the current best 3 methods; notes in exchange/R052_Results_Database_Notes.md).
''')
assert 'v122' not in b, [l for l in b.split('\n') if 'v122' in l]
assert b.isascii()
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
