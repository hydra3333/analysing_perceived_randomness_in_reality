"""Build H-1 v114 from H-1 v113 by named replacements (no other line changes). Run from the repository root.

    python build_h1v114.py
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v114.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v113.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v114.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v113_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v114_introductory_blurb.md'


def read(path):
    return open(path, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(text, old, new):
    if text.count(old) != 1:
        sys.exit('not found exactly once: ' + old[:80])
    return text.replace(old, new)


h = read(SRC)

old_title = h[:h.index('\n\n') + 2]
old_header = h[h.index('Version v113, 16 December 2026, 15:20'):h.index("H-1 v112's header, kept:")]
flat = ' '.join(old_header.split())
kept = '\n'.join(textwrap.wrap("H-1 v113's header, kept: " + flat, 120, break_long_words=False,
                               break_on_hyphens=False))
new_top = (
    "# H-1 v114 - the Claude web chat's handover (H-1 v113 with section 6P: E_075 reviewed, run and released)\n\n"
    'Version v114, 16 December 2026, 16:25: H-1 v113 with a new section 6P (entries 1225 to 1230) and its stale lines\n'
    'put right: sections 0, 1, 5, 7, 8 and 9 now give **all four trees at 93 methods in 35 families**, the release in\n'
    "force `RELEASE_3900X_20261216_154756`, **ideas 1 and 2 of the R-040 programme (E_74, E_75) done**, and **idea 3\n"
    "(the fortunes of simple predictors, realising E_56) next: the owner's GO for its specification given (16:14),\n"
    'to be written on Fable**. Nothing else changed. Read 6A to 6P after section 6. **Status: RATIFIED under RAT-153**\n'
    "as committed. Written by the Claude chat that took over at entry 1181, on Opus, at the owner's request (16:14,\n"
    '"please update handover then go e_56").\n\n')
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

h = swap(h, 'Appendix B the methods (all 90, with\n   R-043)', 'Appendix B the methods (all 93, with\n   E_075)')
h = swap(h, 'Every tree holds the copy its last install gave it (`RELEASE_3900X_20261216_104146`).',
         'Every tree holds the copy its last install gave it (`RELEASE_3900X_20261216_154756`).')
h = swap(h, "  `841c1a9`); its code review of `ed686c1` is awaited (section 6O). E_73, E_40 and E_74 passed every\n"
            "  stage. When Claude designs on Opus, tell the reviewer to be extra vigilant (the owner's rule).",
         "  `841c1a9`); its code reviews passed (`1941dd2`); its documentation and release checks passed (section 6P).\n"
         "  E_73, E_40, E_74 and E_75 passed every stage. When Claude designs on Opus, tell the reviewer to be extra\n"
         "  vigilant (the owner's rule).")
h = swap(h, '**In force in QA and both PRODs:\n'
            '  `RELEASE_3900X_20261216_104146`:** engine `1aa985112c27`, updater `643fb965d5b3`, reporting `27c95da6a476`, root\n'
            '  files `9519283e3c86`, installer `0db4dad36e62`; 90 methods in 34 families, 0 retired (section 6N has the\n'
            '  evidence, and what of it is still to be seen).',
         '**In force in QA and both PRODs:\n'
         '  `RELEASE_3900X_20261216_154756`:** engine `1aa985112c27`, updater `643fb965d5b3`, reporting `27c95da6a476`, root\n'
         '  files `4fe37c18191d`, installer `0db4dad36e62`; 93 methods in 35 families, 0 retired (section 6P has the\n'
         '  evidence).')

section_6p = '''## 6P. Since H-1 v113: E_075 reviewed, run in DEV and released; the status check (entries 1225 to 1230)

- **Entry 1225:** H-1 v113. **Entry 1226, the reviewer's code review of `ed686c1` (`3033c06`): CONDITIONAL PASS**
  (science and the additive boundary PASS; its oracle passed 4,572 prefix identities). Three findings, accepted:
  - **E75-B01:** both routes called the same final score functions, against section 5's "they share no part of
    the calculation". Route 2 now has `_scores_by_fractions` (kappa as an exact Fraction times a / n^2, rounded
    once: bit-equal to route 1) and `_vortex_scores_by_strength`, each with its own refusal. A test holds a wrong
    scale or sign in route 1's scoring through compute and verify and requires verify to refuse. **Claude's slip:**
    the first version of that test applied the fault only while the record was made and could not see sharing;
    the planted fault "route 2 shares route 1's scoring" exposed it. **Lesson: plant the very fault a test is for.**
  - **E75-C01:** evidence 0 with W > 0 and an unequal target flow (left out [0,1,1,1], included [0,0,1,1], n 5, k 1:
    E 0, W 12, flow (-3, 0, 1, 1, 1)): every score +0.0, no refusal; each route's vortex arithmetic at 0.0 and -0.0.
  - **E75-C02:** the vortex tests compare the guarded flow's exact noughts, not score noughts (rounding can leave
    evidence exactly 0.0 by one route, about 1e-16 by the other: the reviewer's toy [[3],[2],[1],[0]]); B's +3/-3
    within rounding, its exact ties kept.
  - Code `3bf7f11` (34 tests); planted faults `6a5c003` (33, all caught). **The reviewer's FINAL PASS (`1941dd2`).**
- **Entry 1227:** the owner (15:26, "if you concur then ratified and go to build"): E_075 accepted; read as his go
  for DEV's pull, backup and one job. The manual's Appendix B (93 variants in 35 families, E_75 as item 35) and
  DEV's README (`ce4fad5`; `exchange/CLAUDE_WEB_TOOLS/e75/e75_doc_edits.py`); the reviewer: documentation PASS.
- **Entry 1228, DEV's native run (15:31 to 15:39):** 93 methods, no REBUILD, each E_075 variant "not in the last
  record: worked as usual"; Powerball 1047 forecasts and 1044 scores (3 x 349, 3 x 348), Oz Lotto 411 and 408.
  **Speed (the owner asked):** `ARROW_VORTEX_V1` mean 0.338 s a call (Powerball), 0.197 s (Oz); the circulations
  0.035 s and 0.018 s. Beside E_033 (1.15 to 1.47 s), E_011 (0.24 s), E_074 (0.084 s): the second slowest; two to
  three times Claude's cloud estimate, cause unknown (perhaps numpy's small calls under ten pinned workers). About
  0.7 s a game a new draw; no change proposed; the reviewer agrees.
- **Entry 1229, the release `RELEASE_3900X_20261216_154756`** (the owner's flags `d9f8774`; root files
  `4fe37c18191d`): 3900X PROD by script 2b and QA by script 2a (an install, not script 3's copy): the three E_075
  variants added, the same counts, clean; the i5 by script 3: already applied by an earlier run whose output was
  not pasted, this run owing nothing. **Oz Lotto 1713's prevailing line 0.993940071450 equal on all three
  installed trees;** Powerball's first prevailing line starts at 1596. **Idea 2 of R-044 is done.**
- **Entry 1230, the reviewer's status check (16:01):** PASS; it found stale items on `exchange/CONTINUITY_NOW.md`
  (the numbers line, the reviewer status, the open-items table, an overstatement about the i5's evidence, a long
  line), all put right. **Lesson: read the whole page at each record update, not only the lines being changed.**
- **The owner (16:14): "please update handover then go e_56".** This handover, then idea 3's specification on
  Fable (section 8, item 0).
- **How the process went (Claude):** E_75 went from its first specification to all four trees in one day with
  seven review rounds, each finding something real; the reviewer's independent oracle and the planted faults were
  what made the corrections trustworthy. Two lessons above, both about checking that a check can fail.

'''
h = swap(h, '## 7. Where everything is\n', section_6p + '## 7. Where everything is\n')

h = swap(h, '`src/methods/` (93 methods in 35 families in the source since `ed686c1`, E_075 not yet run; 90 in 34 installed '
            'in QA and both PRODs)',
         '`src/methods/` (93 methods in 35 families; the same in QA and both PRODs)')
h = swap(h, '| Handovers | in force in `doc/HANDOVER/` (H-1 v113; H-2 v102 or later); earlier ones in Git |',
         '| Handovers | in force in `doc/HANDOVER/` (H-1 v114; H-2 v102 or later); earlier ones in Git |')

i = h.index('**0. Now (entry 1224):')
j = h.index('**1. Stage 6, now (the owner is keen to do more research):**')
item0 = '''**0. Now (entry 1230): the R-040 programme (RAT-179; R-044), idea 3.** All four trees hold 93 methods in 35
families (`RELEASE_3900X_20261216_154756`; section 6P), results through Powerball 1595 and Oz Lotto 1713. The
programme is worked one idea at a time ahead of the earlier selections, every gate kept, each step on its own GO:

1. Avalanche susceptibility, E_74: **done** (section 6N). 2. Time's arrow, E_75: **done** (sections 6O, 6P).
3. **The fortunes of simple predictors, realising E_56 (in hand): the owner's GO for its specification (16:14).**
   Write v0.1 **on Fable** (say "Suggest switching to Fable (High) for this" and wait if on Opus). Read first:
   Claude's turn 1 idea 3 (`exchange/Claude_R040_Turn_1_Ideas_20261216.md`), the reviewer's challenge C3.1 to C3.3
   (`exchange/ChatGPT_R040_Turn_2_Challenge_20261216.md`), the joint list's entry 3 and its review, and R2 v0.5's
   E_56 profile (Adaptive Temporal Method Mixtures). The form agreed: a fixed panel of label-free rankers
   `s_m(j, t)` from draws before t, centred and scaled to unit fair variance (recency; count in the last 13; count
   in all earlier draws; in the last draw or not); success `a_m(t) = sum over j in D_t of s_m(j, t)`; fortune
   `L_m(t) = sum over u < t of lambda^(t-1-u) a_m(u)`, updated only after draw t is scored; feature
   `f_t(j) = sum over m of L_m(t) s_m(j, t)`; one shared strength kappa = G / V, of either sign (follow or fade).
   **Agreed constraints:** a static bias also raises a fortune, so the family carries a first-order reference and
   never calls success proof of switching (C3.2); the panel fixed beforehand and disclosed as correlated; the
   reviewer's identity `2 lambda g_t = L_(t+1)^2 - lambda^2 L_t^2 - a_t^2` (g_t = L_t a_t) for the second route;
   reads no other method's forecasts (rule 1119 untouched). **Open for v0.1:** the panel (four, or a smaller
   recency-against-frequency pair); lambda and the number of variants; the reference (a variant, or a fixed
   comparison); the scale, never-seen and warm-up cases. The reviewer was offered (16:10) to give a short view on
   these before v0.1, or to review it cold. Then its review, the owner's ratification (RAT-182), a separate build
   GO (Opus), code review, DEV run and release, as for E_75.
4. Reflection memory (last 2, a middle length, the whole history). 5. Record envelope (per number). 6. Growing
surface (squared slope with the curvature reference). 7. Barrel echo (realising E_67; the cross-barrel reading
permitted at RAT-179 B). 8. Ink and mass. 9. Binary syndromes.

Each idea's turn 1 page and its turn 2 challenge hold what both AIs agreed about its form; read them, and the joint
list (section 6M), before specifying it. **Model:** specifications and reviews of them on Fable; builds, records and
handovers on Opus. Then, when the owner calls it, the priorities reconsidered (with R-042 and every earlier
candidate). **Due on Thursday 17 December (Powerball 1596):** on both PCs' ordinary PROD runs, "93 methods in the
tree" and the first prevailing Powerball OV-1 line equal on both. Kept as history: E_73, E_40, E_74 and E_75
specified, ratified, built and released (6J to 6P); R-040's turns (6M); R-041 and R-043 done. Kept: the deferred
consolidated tests and R-035 (postponed). The text of item 1 below is H-1 v98's, kept.

'''
h = h[:i] + item0 + h[j:]

h = swap(h, "- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1226 (1225 records this handover,\n"
            "  v113); the next free RAT is RAT-182;",
         "- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1232 (1231 records this handover,\n"
         "  v114); the next free RAT is RAT-182;")

src_long = {len(line) for line in read(SRC).split('\n') if len(line) > 120}
for n, line in enumerate(h.split('\n'), 1):
    if len(line) > 120 and len(line) not in src_long:
        print('new long line', n, len(line))
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

b = read(BLURB_SRC)
b = b.replace('H-1 v113', 'H-1 v114')
b = swap(b, 'doc/HANDOVER/Claude_Primary_Handover_H1_v113.md', 'doc/HANDOVER/Claude_Primary_Handover_H1_v114.md')
b = swap(b, '6A to 6O added on 13 to 16 December', '6A to 6P added on 13 to 16 December')
b = swap(b, 'Its sections 0 to 10 and 6A to 6O are current;', 'Its sections 0 to 10 and 6A to 6P are current;')
i = b.index('WHERE THINGS STAND (16 December 2026, 15:20):')
j = b.index('DO THIS FIRST')
b = b[:i] + '''WHERE THINGS STAND (16 December 2026, 16:25): All four trees (DEV, QA and PROD on the 3900X; the i5's PROD) run
Python 3.15.3 and the release RELEASE_3900X_20261216_154756: 93 methods in 35 families, results through Powerball
1595 and Oz Lotto 1713. At my ordinary runs after Powerball 1596 on Thursday 17 December: "93 methods in the tree"
and the first prevailing Powerball line equal on both PCs. I flag, release and install with my helper BATs
(exchange/OWNER_SCRIPTS; the manual's guide before section 1 says how). The operations manual (edition 4) is
a_p_r_i_r_DEV/OPERATIONS_MANUAL.md.

RESEARCH (H-1 v114 sections 6A to 6P): I want imaginative, far-out hypotheses, rigorously tested. Both AIs conceived
new hypotheses by turns (R-040) and I adopted their joint ordered list of nine as the programme (RAT-179;
exchange/OWNER_REMINDERS.md R-044), one at a time, every gate kept, each step on its own GO. Ideas 1 (avalanche
susceptibility, E_74) and 2 (time's arrow, E_75, three variants) are ratified, built and released. IN HAND: idea 3,
the fortunes of simple predictors, a self-contained realisation of catalogued E_56: I gave my GO for its
specification on 16 December; you write v0.1 on Fable (H-1 v114 section 8, item 0, has the agreed form and the open
points). Then the reviewer's review, my ratification (RAT-182), a separate build GO. The reviewer's handover is
H-2 v102. Ideas 4 to 9, repulsive clocks (R-042) and every earlier candidate wait. Nothing else is authorised.

''' + b[j:]
for n, line in enumerate(b.split('\n'), 1):
    if len(line) > 120:
        print('blurb long line', n, len(line))
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
