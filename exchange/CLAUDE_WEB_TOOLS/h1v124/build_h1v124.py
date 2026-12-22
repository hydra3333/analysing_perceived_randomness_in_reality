"""Build H-1 v124 from H-1 v123 by named replacements (no other line changes). Run from the repository root.

    python build_h1v124.py HH:MM
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v124.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v123.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v124.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v123_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v124_introductory_blurb.md'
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
old_header = h[h.index('Version v123, 20 December 2026'):h.index("H-1 v122's header, kept")]
kept = fill("H-1 v123's header, kept: " + ' '.join(old_header.split()))
new_top = (
    "# H-1 v124 - the Claude web chat's handover (H-1 v123 with section 6Z: RAT-191 released; R-051 turn 1; R-052)\n\n"
    + fill('Version v124, 22 December 2026, ' + NOW + ': H-1 v123 with a new section 6Z (entries 1335 to 1358) and its '
           'stale lines put right: sections 1, 7, 8 and 9 now give **RAT-191 complete: E_029 and E_030 built, the '
           'reviewer\'s code review PASS, the DEV run and the release into QA and both PRODs exactly as predicted; all '
           'four trees at 106 methods in 40 families**; **a new reviewer chat inducted on 21 December, now on H-2 '
           'v129**; **R-051 turn 1 done (the factual inventory; the reviewer\'s F01 to F06 accepted); its turn 2, the '
           'options paper, is next, on its own merits**; and **R-052 brought to an agreed conceptual position (the '
           'reviewer\'s position paper v0.4) and PAUSED, to be designed, built and released separately from R-051**. '
           'Nothing else changed. Read 6A to 6Z after section 6. **Status: RATIFIED under RAT-153** as committed. '
           'Written by the Claude chat that took over at entry 1181, on Fable 5.2.')
    + '\n\n')
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

h = swap(h, '''**Its handover in force: H-2 v126**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v126_20261220.md`, `f334ad7c`,
  SHA-256 `0aba260a926a903594cf432fdcfe76532c50b1fc20f15104468076d4be813c3e`;
  blurb `0fecfcfd`, SHA-256 `7761c607532bc4a3580e6ccb7ee491523cfc4d6de08be3081d297e60b0b043c5`;
  recorded at entry 1334). The chat ("chat 28") that took over on
  H-2 v106 with Claude's addendum on 16 December is still the reviewer.''', '''**Its handover in force: H-2 v129**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v129_20261222.md`, `5d097984`,
  SHA-256 `cc2525c4da9eae135e9b4b7f26d00f01c5d830b392c1f0c85011d9c7c0c74be8`;
  blurb `6a78881a`, SHA-256 `75683a4a74d63741ff60366ff1f75a7445f8ce37963b2682b76750b5991b5391`;
  recorded at entry 1358). The chat ("chat 28") that took over on H-2 v106 ended on 21 December at 00:49 (entry
  1336); **a new reviewer chat was inducted that day** on H-2 v126 with the blurb version a that Claude wrote at
  the owner's request (entries 1337, 1338), and is the reviewer now. Its induction blurbs are concise, with
  reading pointers, by the owner's guidance of 22 December (H-2 v129).''')

six_z = '''## 6Z. Since H-1 v123: RAT-191 built and released; a new reviewer; R-051 turn 1; R-052 to its pause (1335 to 1358)

- **Entry 1335: RAT-191 built** (commit `6c157d6c`, on Opus): `src/methods/E_029/` (`FIRST_OUT_V1`: k times a ball's
  first-out count less its drawn count) and `src/methods/E_030/` (`EXIT_LINK_V1`: the weight 2p - (k + 1); each link
  the slope of the follower's next appearance on the trigger's weight, centred within the ball; the score the sum
  over the last draw's other balls of weight times link), each with two exact routes, the drawn-order view, 52
  earlier draws, both games. Tests: 32 and 39, with planted faults (15 and 16). The manual's Appendix B: 106
  variants in 40 families.
- **Entries 1336 to 1338: the reviewer's chat ended (21 December, 00:49); a new one inducted** on H-2 v126 with the
  blurb version a (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v126_20261220_introductory_blurb_a.md`). Its code
  review of both families: **PASS** (`0cb4e39f`); its clarifications made (`375bb9c3`: one test renamed, the
  manual's and README's wording).
- **Entries 1339, 1340, 1343: RAT-191 run and released, exactly as predicted.** DEV: Powerball 804 forecasts and 802
  scores, Oz Lotto 378 and 376. The release `RELEASE_3900X_20261221_221916` into QA (Powerball 802 and 800; QA is a
  draw behind), the 3900X PROD and the i5's PROD. **All four trees hold 106 methods in 40 families;** the two PRODs'
  OV-1 values identical. E_68 LEFT AS IS everywhere; no band reached. **RAT-191 is complete.**
- **Entries 1341, 1342: R-051 turn 1**, the factual inventory of commands that are hard to find
  (`exchange/Claude_R051_Commands_Inventory_Turn_1_20261221.md`, with `exchange/CLAUDE_WEB_TOOLS/r051/`). The
  reviewer's factual review (`exchange/ChatGPT_R051_Commands_Inventory_Review_20261221.md`, `3b1bc043`): counts and
  locations PASS; **R051-F01 to F06 accepted for turn 2** (F02: stage 2 runs the release's own program and reader on
  the tree's Python, so a root shortcut keeps its dependency on a release; F03 the exact allowed directions; F04
  the bare `--check` must work with no healthy tree; F05 tasks as well as BATs, and an edit of an engine file means
  a full rebuild; F06 the W3 lines under REQ-10 and REQ-15). Turn 1's section 2 was wrong on who checks a copy.
- **Entries 1344 to 1350: R-052 started** (the owner, 21 December, 23:15). His objectives (a) to (g); Mode H "not
  in the DB"; kept for a draw and earlier, rebuilt at the next. The reviewer's aims paper (`61d54577`). **His
  decisions of entry 1347:** "as at" a draw means the present method versions' history through it; coverage is the
  draw-level evidence plus the report figures available, with a list of what is in and out put to him before any
  design; "three" may mean leaders or a group. The field inventory v0.1
  (`exchange/Claude_R052_Field_Inventory_And_Coverage_v0_1_20261222.md`; options H1 to H3 for historical rankings).
  **His own structure (entry 1350):** an aim, objectives O1 (the tool), O2 discovery, O3 predictive usefulness, O4
  comparative performance, O5 data quality and traceability, with requirements and tasks beneath.
- **Entries 1351 to 1357: to an agreed position.** The reviewer's review (F01 to F13, all accepted; five correct
  errors of Claude's, among them Oz Lotto's raw supplementary labels, now out, and the track CSV's physical column
  order) and its consolidated drafts. **The owner's directions:** the facility works in the prevailing tree (DEV,
  QA, either PROD) on that tree's own evidence, read-only; its files in an area inside the tree, backups may carry
  them; "I install nothing ... everything must be portable"; a change confined to it never makes methods
  recalculate; "I am unfussed about a rebuild"; studies and saved analyses may read the database, forecasting
  methods never; **no over-engineering, "including automated admin checks and controls"**: a free work area and
  installed things; at most 75% of a machine's physical RAM for trialling an in-memory copy; **R-051 and R-052 kept
  completely separate.** Claude's turns 3 and 5 (`exchange/Claude_R052_Turn_3_...`, `..._Turn_5_...`): the tree's
  own lock for a load; a message saying which evidence matches; a game must positively finish; the installed
  record names exactly four parts, so whoever adds one keeps today's records and backups readable; any new root
  command or new word in `research_command.py` changes the engine's fingerprint (one full rebuild a tree).
- **Entry 1358: R-052 PAUSED at the reviewer's position v0.4**
  (`exchange/ChatGPT_R052_Aims_Objectives_And_Requirements_Draft_v0_4_20261222.md`, `01c5993d`), agreed in concept
  by the owner ("yes in concept like that"; "yes to do their designs/implementations separately"): a `DB` folder
  beneath the tree's root where he works after one `cd DB`, his own files directly in it, supplied files there
  named `DB_...`, managed `system` and `examples` subfolders, an optional `archived` of his own; the installer
  manages only explicitly named supplied files and never replaces `DB` wholesale. Routes P1 (a part under `src`) and
  P3 (outside `src`) are both to be examined at the design. Nothing is built, and no name or layout is frozen.
- **How the process went (Claude):** the new reviewer was productive from its first day; its checks of the
  inventory found real errors, one by running Claude's own script against the real header. The owner and the
  reviewer working directly moved R-052 faster than relaying. Claude twice proposed more than was needed (a naming
  and promotion scheme for kept analyses; shared groundwork in R-051) and the owner cut both back.

## 7. Where everything is'''
h = swap(h, '''  command; commits now stop on any failed check.

## 7. Where everything is''', '''  command; commits now stop on any failed check.

''' + six_z)

h = swap(h, '''| Handovers | in force in `doc/HANDOVER/` (H-1 v123; H-2 v126 or later); earlier ones in Git |''',
         '''| Handovers | in force in `doc/HANDOVER/` (H-1 v124; H-2 v129 or later); earlier ones in Git |''')
h = swap(h, '''**R-052's living notes:** `exchange/R052_Results_Database_Notes.md`''',
         '''**R-052's living notes:** `exchange/R052_Results_Database_Notes.md` (its statement, agreed in concept: the reviewer's `exchange/ChatGPT_R052_Aims_Objectives_And_Requirements_Draft_v0_4_20261222.md`; the inventory `exchange/Claude_R052_Field_Inventory_And_Coverage_v0_1_20261222.md`, to be corrected as v0.2). **R-051:** `exchange/Claude_R051_Commands_Inventory_Turn_1_20261221.md` and the reviewer's `exchange/ChatGPT_R051_Commands_Inventory_Review_20261221.md`''')

start = h.index('**0. Now (entry 1334): the build of E_029 and E_030 (RAT-191)')
end = h.index('3. **The leads list, for the owner\'s later review:**')
now = '''**0. Now (entry 1358): R-051's turn 2, the options paper, on its own merits.** All four trees hold 106 methods in
40 families (RAT-191's release, entries 1340 and 1343); results through Powerball 1596 and Oz Lotto 1713 (QA is a
Powerball draw behind). The R-040 programme is closed (section 6U); R-046 is closed (RAT-186); the morph spacetime
lines are halted (entry 1284). **A, E_68's study, is done** (section 6V) and runs by itself in every tree (RAT-188,
RAT-190); its forward test stays open. **B, the exit order, is built and released** (RAT-191, section 6Z).

1. **R-051, turn 2 (next; design work, on Fable):** options and recommendations for the owner's formal decision
   (shared code: his rule of 14 December), each paper with its list of differences: (a) the routine uses of
   `Copy_From_Backup` from a tree (a copy of data into a tree that exists; `--check` of a backup); (b) other tasks
   that are hard to find; (c) the W3 notices after a data copy. It takes in R051-F01 to F06 (section 6Z). **R-051
   proceeds on its own merits:** it owes R-052 no command, part, file rule or shared release; it only avoids
   making the later facility harder (copies already replace only the folders they name). If it changes installed
   identities, records and backups that are valid today stay readable, and the release-order safeguard is kept.
   Then the reviewer's review, then the owner's decision.
2. **R-052, PAUSED (entry 1358)** at the reviewer's position v0.4, agreed in concept. **When it resumes, in this
   order:** the field inventory v0.2 (v0.1 with the reviewer's F09 to F13 applied) as the single in and out list;
   the owner's coverage choice; a read-only counting script, on his go; then the design on Fable (the data model
   from `doc/draft_data_model_thoughts`, the loader, the `DB` folder, routes P1 and P3), each paper with its list of
   differences. The standing caution: simplicity first, and no administrative controls on the owner's own analyses.
'''
h = h[:start] + now + h[end:]
h = swap(h, '''test open. E_29 and E_30: ratified as RAT-191, the build item 1.''',
         '''test open. E_29 and E_30: built and released (RAT-191, 6Z).''')
h = swap(h, '''next decision log entry 1335 (1334 records this handover,
  v123, and the build GO); the next free RAT is RAT-192;''',
         '''next decision log entry 1359 (1358 records this handover,
  v124, and R-052's pause); the next free RAT is RAT-192;''')
h = swap(h, '''R-051 (commands that are hard to
  find), R-052 (a results database; parked), with the older carried items;''', '''R-051 (commands that are hard to
  find; turn 2 next), R-052 (a results database; paused at an agreed position), with the older carried items;''')

h = swap(h, """(104 methods in 38 families in all four trees since E_077's release, entry 1268)""",
         """(106 methods in 40 families in all four trees since RAT-191's release, entries 1340 and 1343)""")
h = swap(h, """ **Still owed by the owner:** the two PROD lines after Powerball
   1596 ("104 methods in the tree" and the first prevailing Powerball OV-1 line equal on both PCs).""",
         """
   **The two PRODs agree** (entry 1343: 106 methods in each, and the same
   OV-1 values for both games), so the lines once owed by the owner are no longer owed.""")
h = swap(h, """and README's lines (its new value not seen by Claude); **104 methods in 38 families**, 0 retired (sections 6P,
  6R, 6S and 6U).""",
         """and README's lines (its new value not seen by Claude); **104 methods in 38 families**, 0 retired (sections 6P,
  6R, 6S and 6U). **Since then: `RELEASE_3900X_20261221_221916` (RAT-191: E_029 and E_030) in all four trees, 106
  methods in 40 families (section 6Z).**
 """)

assert h.isascii()
old_long = [l for l in read(SRC).split('\n') if len(l) > 120 and not l.startswith('|')]
new_long = [l for l in h.split('\n') if len(l) > 120 and not l.startswith('|')]
assert len(new_long) <= len(old_long), [l for l in new_long if l not in old_long]
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

b = read(BLURB_SRC)
b = swap(b, 'H-2 v126 or later', 'H-2 v129 or later')
b = b.replace('v123', 'v124').replace('6A to 6Y', '6A to 6Z')
start = b.index('WHERE THINGS STAND (20 December 2026, ')
end = b.index('At my next ordinary runs:')
b = b[:start] + fill('WHERE THINGS STAND (22 December 2026, ' + NOW + '): QA and PROD on the 3900X and the i5\'s PROD run '
                     'Python 3.15.3 and hold 106 methods in 40 families (RAT-191\'s release of 21 December: E_29 and '
                     'E_30, the exit order), results through Powerball 1596 and Oz Lotto 1713.') + '\n' + b[end:]
start = b.index('(RAT-187): A, E_68')
end = b.index('Standing rules: any check either AI calls executed')
b = b[:start] + fill('(RAT-187): A, E_68\'s ratified study, is DONE (the expected null so far; record: '
                     'exchange/E68_STUDY/E68_Study_Record.md) and runs by itself after every clean research job in '
                     'every tree. B, the exit order (RAT-191: E_29 FIRST_OUT_V1 and E_30 EXIT_LINK_V1), is built, '
                     'reviewed and released everywhere. C closed. NEXT is R-051, my joint assessment of commands that '
                     'are hard to find: turn 1 (the facts) is done and the reviewer\'s findings F01 to F06 are '
                     'accepted; turn 2, the options paper for my formal decision, is the next deliverable (H-1 v124 '
                     'section 8, item 1); design work, on Fable. R-052 (a relational database of the results for '
                     'mining, in a DB folder of each tree) is PAUSED at a position I agreed in concept '
                     '(exchange/ChatGPT_R052_Aims_Objectives_And_Requirements_Draft_v0_4_20261222.md; notes in '
                     'exchange/R052_Results_Database_Notes.md). R-051 and R-052 are designed, built and released '
                     'separately. Keep it simple: no over-engineering, and no administrative controls on my own '
                     'analyses.') + '\n' + b[end:]
b = swap(b, """At my next ordinary runs: the method count and the first prevailing Powerball line equal on both
PCs. I flag,""", """The two PRODs agree: 106 methods in each and the same OV-1 values (entry 1343).
I flag,""")
assert 'v123' not in b, [l for l in b.split('\n') if 'v123' in l]
assert b.isascii()
for line in b.split('\n'):
    assert len(line) <= 120, line
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
