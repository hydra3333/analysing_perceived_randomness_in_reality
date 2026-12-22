"""Build H-1 v125 from H-1 v124 by named replacements (no other line changes). Run from the repository root.

    python build_h1v125.py HH:MM
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v125.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v124.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v125.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v124_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v125_introductory_blurb.md'
NOW = sys.argv[1]


def read(path):
    return open(path, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(text, old, new):
    if text.count(old) != 1:
        sys.exit('not found exactly once: ' + old[:80])
    return text.replace(old, new)


def span(text, first, last, new):
    if text.count(first) != 1:
        sys.exit('not found exactly once: ' + first[:80])
    start = text.index(first)
    return text[:start] + new + text[text.index(last, start):]


def fill(text):
    return '\n'.join(textwrap.wrap(' '.join(text.split()), 120, break_long_words=False, break_on_hyphens=False))


h = read(SRC)
old_title = h[:h.index('\n\n') + 2]
old_header = h[h.index('Version v124, 22 December 2026'):h.index("H-1 v123's header, kept")]
kept = fill("H-1 v124's header, kept: " + old_header)
new_top = (
    '# H-1 v125 - the Claude web chat\'s handover (H-1 v124 with section 6ZA: R-051 closed; R-052 stage 1 passed)\n\n'
    + fill('Version v125, 22 December 2026, ' + NOW + ': H-1 v124 with a new section 6ZA (entries 1359 to 1372) and '
           'its stale lines put right: sections 1, 7, 8 and 9 now give **R-051 CLOSED by the owner, nothing built**; '
           '**R-052 RESUMED, with a jointly agreed seven-stage roadmap; its coverage list v0.5 has the reviewer\'s '
           'PASS; the owner\'s six choices are next**; and **the reviewer on H-2 v131**. Nothing else changed. Read 6A '
           'to 6ZA after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that '
           'took over at entry 1181, on Opus 5.6.')
    + '\n\n')
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

h = span(h, '**Its handover in force: H-2 v129**', 'The chat ("chat 28") that took over', '''**Its handover in force: H-2 v131**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v131_20261222.md`, `d8c6f132`,
  SHA-256 `a0ce857e285c89ab9ed34b80af256c283cf18abce02bc9f9ce80f381efb46f0d`;
  blurb `248009cc`, SHA-256 `2e028a6126eaaa76e8712a6e902d1c0385ea3de5be4b70d7f6fc600857f5f12d`;
  recorded at entry 1372). ''')

new_section = '''## 6ZA. Since H-1 v124: R-051 closed; R-052 resumed, its roadmap agreed and its coverage passed (1359 to 1372)

- **Entries 1359 to 1361: R-051 CLOSED by the owner, nothing built.** Claude wrote the options (turn 2,
  `exchange/Claude_R051_Options_Turn_2_20261222.md`, never reviewed). He asked why it had arisen, judged that he can
  restore a tree by hand from a backup, and closed it as no longer needed. Three stale lines of the manual, found
  on the way, wait for its next edit (six helpers, not five; section 1's pairing of BATs and Python; helper 4).
- **Entries 1362 to 1364: R-052 RESUMED.** The roadmap in larger steps
  (`exchange/R052_Results_Database_Notes.md`, section 0.9), **jointly agreed by the two AIs (entry 1367):** 1 coverage;
  2 a small read-only count; 3 design (two linked papers, the model and loader leading); 4 build and review; 5 the DEV
  trial, with the mandatory clone into memory and back on both PCs, at most 75% of physical RAM; 6 release; 7 first
  investigations. **The owner's standing direction to both AIs (entry 1363): guard against unintended narrowing,
  both ways,** by judgement, with no machinery. **R-052-DMD (entry 1364):** a mostly 3NF model, a Crow's Foot
  diagram with keys and both ends' counts, and a compact field report, for stage 3.
- **Entries 1365 to 1371: the coverage list, v0.3 to v0.5.** The one in and out list is
  `exchange/Claude_R052_Field_Inventory_And_Coverage_v0_5_20261222.md`; **the reviewer: PASS** (`f26de7b3`, section 6 of
  `exchange/ChatGPT_R052_Coverage_v0_4_Focused_Recheck_20261222.md`; position amendments A-1 to A-6 at `9dc2ea3a`, A-7
  there). Claude's answers: turns 7, 8 and 9 (`exchange/Claude_R052_Turn_7_...`, `..._8_...`, `..._9_...`).
- **What the owner has decided for R-052 (do not ask again):**
  - only active, unretired variants; everything else omitted, and named in the loader's validation report only;
  - reported ranks kept as reported: "no renumbering, gaps in sequence are ok"; both OV-1 series whole;
  - a separate database for each game; Mode H and dates out;
  - `has_drawn_results`: a stored, non-null Boolean in the draw record, set at import, never from a view; true
    through the last accepted draw N, false for N+1; a missing result through N is a fault;
  - ranking values belong to the key draw, method and type (TOP or WORST); a tall view is supplied beside it
    (`exchange/Claude_R052_DMD_Companion_Keys_And_Tall_View_20261222.md`, an example that settles nothing);
  - names are not settled: each field begins with its table's acronym; for rankings he has in mind the acronym,
    `_RANKING_`, then the thing;
  - both AIs examine `doc/draft_data_model_thoughts` at stage 3 and recommend, with brief reasons (notes 0.12).
- **The six choices put to him (22 December, 22:19; both AIs recommend yes to each):** 1 the list; 2 every
  statistical column of every valid ranking CSV held; 4 Oz Lotto's three supplementary numbers in, for looking,
  prizes and pattern research, never for forecasts (a new permission); 5 no reading of workbooks; 6 the method
  figures draw by draw, with three fair variances, by calling the reviewed reporting code (M-1; M-1b open); 7 a
  report-only failure does not stop a game's science loading. **Look for his answer in the log after 1372.**
- **Retirement is of the method, in both games** (REQ-13): the file holds a starting draw for each game only
  because the games number their draws separately. Claude had told the owner otherwise and corrected it.
- **How the process went (Claude):** the reviewer's three rounds each found real errors, most of them Claude's
  confident statements about code read only in part (which cells are empty, what one call returns, what a copy leaves
  behind, how retirement works). Read the code before explaining it. The owner's short messages settled in minutes
  what the papers had left open.

## 7. Where everything is'''
h = swap(h, '\n## 7. Where everything is', '\n' + new_section)

h = swap(h, '(H-1 v124; H-2 v129 or later)', '(H-1 v125; H-2 v131 or later)')
h = swap(h, 'the inventory `exchange/Claude_R052_Field_Inventory_And_Coverage_v0_1_20261222.md`, '
            'to be corrected as v0.2). **R-051:** ',
         'the one coverage list `exchange/Claude_R052_Field_Inventory_And_Coverage_v0_5_20261222.md`, '
            'passed by the reviewer). **R-051 (closed):** ')

h = span(h, "**0. Now (entry 1358): R-051's turn 2, the options paper, on its own merits.** All four trees",
         ' hold 106 methods in\n40 families (RAT-191',
         "**0. Now (entry 1372): R-052, the end of stage 1: the owner's six choices.** All four trees")
h = span(h, '1. **R-051, turn 2 (next; design work, on Fable):**', "3. **The leads list, for the owner's later review:**",
         '''1. **R-052 (section 6ZA).** The coverage list v0.5 has passed review; the owner makes choices 1, 2, 4, 5, 6 and 7.
   Then, on his separate GO, **stage 2, the count:** a small read-only script, in a named tree run by him or on a
   scratch copy by the local runner, saying which ranking CSVs are held for which draws, of each kind, with the gaps
   and sizes. Say exactly what it reads and where it runs before asking. If there are gaps, `Run_Reports.bat ALL` is
   a separate decision of his. Then **stage 3, the design, on Fable:** two linked papers, each with its list of
   differences, meeting R-052-DMD, with recommendations on his draft data model. Nothing is authorised yet. The
   standing cautions: simplicity first; no administrative controls on his own analyses; no unintended narrowing.
2. **R-051: CLOSED** (entry 1361). Nothing is owed but the three manual lines of section 6ZA.
''')
h = swap(h, '''next decision log entry 1359 (1358 records this handover,
  v124, and R-052's pause);''', '''next decision log entry 1373 (1372 records this handover,
  v125, and H-2 v131);''')
h = swap(h, '''R-051 (commands that are hard to
  find; turn 2 next), R-052 (a results database; paused at an agreed position),''', '''R-052 (a results
  database; stage 1, the owner's six choices next; R-051 is closed),''')

assert h.isascii()
old_long = {l for l in read(SRC).split('\n') if len(l) > 120}
new_long = [l for l in h.split('\n') if len(l) > 120 and not l.startswith('|') and l not in old_long]
assert not new_long, new_long
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

b = read(BLURB_SRC)
b = swap(b, 'H-2 v129 or later', 'H-2 v131 or later')
b = b.replace('v124', 'v125').replace('6A to 6Z', '6A to 6ZA').replace('on 13 to 20 December', 'on 13 to 22 December')
b = swap(b, 'WHERE THINGS STAND (22 December 2026, 18:30)', 'WHERE THINGS STAND (22 December 2026, ' + NOW + ')')
b = span(b, 'NEXT is R-051, my joint assessment', 'Standing rules: any check either AI calls executed', '''R-051 is
CLOSED; nothing was built.

NOW: R-052, a relational database of the results for data mining, one for each game, in a DB folder of each tree.
Its seven-stage roadmap is jointly agreed. Stage 1, the list of what is in and out, is passed by the reviewer
(exchange/Claude_R052_Field_Inventory_And_Coverage_v0_5_20261222.md). SIX CHOICES ARE MINE TO MAKE (1, 2, 4, 5, 6, 7);
look in the decision log after entry 1372 for my answer. Then a small read-only count on my separate GO, then the
design, on Fable. What I have already decided is in H-1 v125 section 6ZA: do not ask it again. Guard against
unintended narrowing of aims, options or information, both ways. Keep it simple: no over-engineering, and no
administrative controls on my own analyses.
''')
assert 'v124' not in b
assert b.isascii()
for line in b.split('\n'):
    assert len(line) <= 120, line
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
