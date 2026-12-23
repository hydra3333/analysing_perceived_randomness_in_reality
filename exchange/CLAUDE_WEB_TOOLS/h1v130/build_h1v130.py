"""Build H-1 v130 from H-1 v129 by named replacements (no other line changes). Run from the repository root.

    python build_h1v130.py HH:MM
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v130.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v129.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v130.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v129_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v130_introductory_blurb.md'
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
old_header = h[h.index('Version v129, 24 December 2026'):h.index("H-1 v128's header, kept")]
kept = fill("H-1 v129's header, kept: " + old_header)
new_top = (
    '# H-1 v130 - the Claude web chat\'s handover (H-1 v129 with section 6ZF: R-052 stage 4, the build, under way)\n\n'
    + fill('Version v130, 24 December 2026, ' + NOW + ': H-1 v129 with a new section 6ZF (entries 1413 to 1415) '
           'and its stale lines put right: sections 7, 8 and 9 now give **the owner\'s GO for R-052 stage 4, "large '
           'code only" while he is away; the build plan of seven slices; slice 1, the reader of the two lists, '
           'built; NEXT, slice 2, the definitions**. Nothing else changed. Read 6A to 6ZF after section 6. '
           '**Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry '
           '1181, on Opus 5.6.')
    + '\n\n')
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

new_section = '''\
## 6ZF. Since H-1 v129: the owner's GO for stage 4; the build plan; slice 1 built (1413 to 1415)

**Read section 6ZE first: it has the ratified design, the rules that must not be lost, and what to read before
coding. This section says where the build stands.**

- **THE GO (entry 1413; the owner, 00:52 on 24 December):** "i will be away, so go large code only and we compensate
  by doing robust reviewing and testing perhaps with claude in vscode ... then we download the tools as you say
  ready for testing." **Stage 4, the build and its review, is authorised, to be coded without his approval between
  slices. Do not ask him for the GO again. No install, release, trial or run in any tree of his is authorised.**
- **THE BUILD PLAN: `exchange/Claude_R052_Stage_4_Build_Plan_20261224.md`. Read it whole.** Seven slices: 1 the
  reader of the two lists; 2 the definitions in full width; 3 the loader, science; 4 the loader, reports; 5 working
  in the database; 6 delivery (the installer and the release tools), **in one commit, late, and he is told first,**
  because an installer change makes `Make_Release.bat` refuse until `Make_Installable.bat INFRA` is run again; 7 the
  documents. Each slice is committed when its own tests pass, with its planted faults shown, and recorded in the
  decision log. A design question the build raises is recorded and put to him, never decided in code.
- **SLICE 1 IS BUILT (entry 1414, commit `9e06e23e`):** `a_p_r_i_r_DEV/deploy/db_lists.py` and
  `a_p_r_i_r_DEV/tests/test_research_db_lists.py` (20 tests; 16 planted faults caught:
  `exchange/CLAUDE_WEB_TOOLS/r052_build/`). New files only; nothing uses the reader yet.
- **NEXT: SLICE 2, the definitions.** `DB/system/definition_<GAME>.sql` and `check_<GAME>.sql` for each game, from
  the sketch `exchange/CLAUDE_WEB_TOOLS/r052/model_sketch_v0_3_<GAME>.sql` with the two wide tables and the hit-rate
  table given every column the reporting part really writes (its own column functions; the mapping of headings to
  field names is `exchange/CLAUDE_WEB_TOOLS/r052/map_report_headings_v0_3.py`); the dictionary's source; a test that
  holds the definitions equal to the reporting part; and `.sql` added to `deploy/file_form.py`, whose checker
  refuses a kind it does not know. Paper A sections 3, 4 and 5 are the specification.
- **Testing on his PC** is by task files for Claude Code in scratch trees; the rulebook's next version, with the
  four ratified lines, comes before the first such task. He downloads the SQLite tools then.
- **How a chat ends its part:** the decision log, `exchange/CONTINUITY_NOW.md` and, at a milestone, this handover.
- **Entry 1415:** this handover.

## 7. Where everything is'''
h = swap(h, '\n## 7. Where everything is', '\n' + new_section)
h = swap(h, '(H-1 v129; H-2 v139 or later)', '(H-1 v130; H-2 v139 or later)')
h = swap(h, '1. **R-052 (sections 6ZA to 6ZE).**', '1. **R-052 (sections 6ZA to 6ZF).**')
h = swap(h, "**0. Now (entry 1412): R-052's design is ratified; stage 4 waits for his GO; see 6ZE.**",
         "**0. Now (entry 1415): R-052 stage 4, the build, is under way on his GO; see 6ZF.**")
h = swap(h, '**Next: stage 4, the build and its review, only on his separate GO;** then',
         '**Stage 4, the build, is under way on his GO (section 6ZF);** then')
h = swap(h, 'Section 6ZE says what to read and do before the first line. Nothing is authorised yet.',
         'Sections 6ZE and 6ZF say what to read and where it stands. Only the build is authorised.')
h = swap(h, '''next decision log entry 1413 (1412 records this handover,
  v129); the next free RAT is RAT-194;''', '''next decision log entry 1416 (1415 records this handover,
  v130); the next free RAT is RAT-194;''')
h = swap(h, 'design ratified, RAT-193; stage 4 on his GO; R-051 is closed),',
         'design ratified, RAT-193; stage 4 being built; R-051 is closed),')
assert h.isascii()
old_long = {l for l in read(SRC).split('\n') if len(l) > 120}
new_long = [l for l in h.split('\n') if len(l) > 120 and not l.startswith('|') and l not in old_long]
assert not new_long, new_long
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

b = read(BLURB_SRC)
b = b.replace('v129', 'v130').replace('6A to 6ZE', '6A to 6ZF')
b = span(b, 'WHERE THINGS STAND (24 December 2026, ', '): QA and PROD', 'WHERE THINGS STAND (24 December 2026, ' + NOW)
b = swap(b, '''\
NEXT: STAGE 4, THE BUILD AND ITS REVIEW, ONLY ON MY SEPARATE GO. H-1 v130 section 6ZE says what to read first and
what must not be lost.''', '''\
I HAVE GIVEN MY GO FOR STAGE 4, THE BUILD, AS "LARGE CODE ONLY": code it slice by slice without waiting for my
approval between slices, commit each slice when its tests pass, and do not ask me for the GO again. The build plan
is exchange/Claude_R052_Stage_4_Build_Plan_20261224.md; H-1 v130 section 6ZF says which slice is next and section
6ZE what must not be lost. Tell me before any installer file changes. No install, release, trial or run in a tree
of mine is authorised.''')
assert b.isascii() and 'v129' not in b
for line in b.split('\n'):
    assert len(line) <= 120, line
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
