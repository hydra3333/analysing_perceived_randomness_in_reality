"""Build H-1 v115 from H-1 v114 by named replacements (no other line changes). Run from the repository root.

    python build_h1v115.py
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v115.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v114.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v115.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v114_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v115_introductory_blurb.md'


def read(path):
    return open(path, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(text, old, new):
    if text.count(old) != 1:
        sys.exit('not found exactly once: ' + old[:80])
    return text.replace(old, new)


h = read(SRC)

old_title = h[:h.index('\n\n') + 2]
old_header = h[h.index('Version v114, 16 December 2026, 16:25'):h.index("H-1 v113's header, kept:")]
flat = ' '.join(old_header.split())
kept = '\n'.join(textwrap.wrap("H-1 v114's header, kept: " + flat, 120, break_long_words=False,
                               break_on_hyphens=False))
new_top = (
    "# H-1 v115 - the Claude web chat's handover (H-1 v114 with section 6Q: E_56 specified, ratified and built)\n\n"
    'Version v115, 16 December 2026, 19:30: H-1 v114 with a new section 6Q (entries 1231 to 1235) and its stale lines\n'
    "put right: sections 1, 7, 8 and 9 now give **idea 3 of the R-040 programme, E_56 (the fortunes of simple\n"
    "predictors), ratified as RAT-182 with four variants and built in DEV as E_056 (`38405fc`), with the reviewer for\n"
    "its code review**; the reviewer's handover in force H-2 v103. QA and both PRODs are unchanged (93 methods in 35\n"
    "families); DEV's source now holds 97 in 36, not yet run. Nothing else changed. Read 6A to 6Q after section 6.\n"
    "**Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry 1181, on\n"
    'Opus, at the owner\'s request (17:27, "if you concur then go for build. then update handover").\n\n')
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

h = swap(h, '- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v102**\n'
            '  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v102_20261216.md`, `a8d81c9`, entry 1221), written by the new\n'
            '  reviewer chat that took over on 16 December on H-2 v101 and Claude\'s addendum; that chat has since reviewed\n'
            '  E_75 v0.2 to v0.4 (section 6O) (H-2 v99, `a1d9c90`, was its full refresh through entry 1204);\n',
         '- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v103**\n'
         '  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v103_20261216.md`, `9506d8c`, through entry 1230; recorded at\n'
         '  1232), written by the reviewer chat that took over on 16 December; it has since reviewed E_56 v0.1 to v0.3\n'
         '  (section 6Q) (H-2 v99, `a1d9c90`, was its full refresh through entry 1204);\n')
h = swap(h, "  E_73, E_40, E_74 and E_75 passed every stage. When Claude designs on Opus, tell the reviewer to be extra\n"
            "  vigilant (the owner's rule).",
         "  E_73, E_40, E_74 and E_75 passed every stage; E_56's specification findings (E56-B01, C01 to C03) are closed\n"
         "  (FINAL PASS, `f3ec5ef`) and its code review of `38405fc` is awaited (section 6Q). When Claude designs on Opus,\n"
         "  tell the reviewer to be extra vigilant (the owner's rule).")

section_6q = '''## 6Q. Since H-1 v114: E_56 specified (v0.1 to v0.3), ratified (RAT-182) and built as E_056 (entries 1231 to 1235)

- **Entry 1231:** H-1 v114; the owner's GO for idea 3's specification (16:14), on Fable (16:16).
- **Entry 1232, E_56 v0.1** (`exchange/Claude_E56_Method_Specification_v0_1_20261216.md`, `5b895de`; the first push
  `544f871` went out before three corrections had applied: an edit step failed and the chain went on; **commands
  now stop at the first error**). The reviewer's H-2 v103 recorded. The design, which stands:
  - three rules on spans that share no draw: LAST (in draw t-1), RECENT (count in draws t-13 to t-2), LONG (count
    in draws 1 to t-14); each `s = (n r - R) / sqrt(k (n-k) Q / (n (n-1)))`, silent (nought) where Q = 0; they speak
    from origins 2, 3 and 15; success `a_m(t)` = sum of s over draw t (fair mean 0, variance 1);
  - fortune `L_m(t+1) = lambda L_m(t) + a_m(t)`, only after draw t is scored; feature `f = sum of L_m s_m`;
    `G = sum of f over D_t`, `V = c sum of f^2` (with every cross-product); `kappa = G / V`; score `kappa f`;
  - variants: lambda 0 (memory 1), 12/13 (memory 13), 1 (full memory); floating point; the reviewer's identity
    `2 lambda G = sum_m [L_m(T+1)^2 + (1 - lambda^2) sum_{t=2..T} L_m(t)^2 - sum_t a_m(t)^2]` in route 2.
  - Finding kept: G has mean exactly nought under fair draws, but for the full memory G / sqrt(V) leans below nought
    (about -0.2 to -0.3 at the real lengths; of the unit-root type); descriptive only, confirmed by the reviewer.
- **Entry 1233, the reviewer's review of v0.1 (`9106b40`): CONDITIONAL PASS, all algorithms PASS.** E56-B01: the
  full memory is not a first-order reference (its sign comes from G and can turn its running totals round; the
  reviewer's toy n 5, k 1, draws 0 0 1 0: G -11/4, V 55/8, number 0 scored worst though the totals favour it); call
  it a non-fading comparator and add a direct first-order comparator: `b_m(t)` = summed earlier successes of rule m
  over the earlier origins at which it spoke, `h = sum of b_m s_m`, ranked as it stands. C01 to C03: wording,
  scopes, one identity convention (`|G_sq - G| <= 1e-9 max(1, sum a^2)`), a fault the identity itself must catch.
  **v0.2** (`b40545b`) accepted all, with the direct comparator in the scratch only; never relayed.
- **Entry 1234, the owner's question (17:09):** why both AIs kept the direct comparator out of the variants. Claude:
  only scope; and changed its recommendation: on real draws it is the matched first-order control for the memories
  (same rules), which nothing installed gives. **The owner (17:11): option (b).** **v0.3** (`9120766`) adds
  `FORTUNES_DIRECT_V1` (the reviewer's formula; no strength fitted on top; refusal only if no rule has spoken).
  The reviewer's **FINAL PASS** (`f3ec5ef`), supporting (b) without reservation.
- **Entry 1235, RAT-182** (the owner, 17:27, "if you concur then go for build. then update handover"): ratified copy
  `doc/Predictive_Randomness_E56_Method_Specification_v0_4.md` (`21e4180`; v0.3 with status lines and the reviewer's
  wording polish). **E_056 built on Opus (`38405fc`):** `a_p_r_i_r_DEV/src/methods/E_056/` (`core_v1.py`,
  `variants.py`, `__init__.py`; folders `FORTUNES_MEMORY1_V1`, `FORTUNES_MEMORY13_V1`, `FORTUNES_FULL_MEMORY_V1`,
  `FORTUNES_DIRECT_V1`); `a_p_r_i_r_DEV/tests/test_research_method_E_056.py`, 26 tests.
  - `VariantSettings(minimum_earlier_draws=104, form=FORTUNES|DIRECT, memory)`.
  - Route 1 (`compute`): `_Spans`, `scaled_by_counts`, `fortunes_by_counts` (returns a trace of (G, V) for the
    leakage test), `direct_by_counts`; final arithmetic `_strength_scores`, `_direct_scores`.
  - Route 2 (`verify`): `rule_tables`, `_discounts`, `fortunes_by_definition` (identity required for lambda > 0),
    `direct_by_definition`; its own final arithmetic `_scores_by_strength` and inline direct scoring.
  - Checks: known answers A (four variants) and G exact; routes within 1.4e-14; 25 planted faults all caught, none
    broken (`exchange/CLAUDE_WEB_TOOLS/e56/plant_e056_faults.py` now compiles each plant first); 97 variants in 36
    families found; suite 1,512 OK, 5 skipped.
  - Found during the build: an over-strict comparison of Claude's (bit equality with the scratch, which sums G in
    another order) and an inert planted fault (it touched the first draw's success, always nought); both put right.
- **How the process went (Claude):** E_56 went from GO to a built family in about three hours with three review
  rounds. The owner's question at 17:09 was the most valuable step: both AIs had dropped a useful control for
  scope alone, and asking "why not" recovered it. Lessons: stop command chains at the first error; check that a
  planted fault can bite (compile it, and make sure it touches something that is not nought).

'''
h = swap(h, '## 7. Where everything is\n', section_6q + '## 7. Where everything is\n')

h = swap(h, '`src/methods/` (93 methods in 35 families; the same in QA and both PRODs)',
         '`src/methods/` (97 methods in 36 families in the source since `38405fc`, E_056 not yet run; 93 in 35 installed '
         'in QA and both PRODs)')
h = swap(h, '| Handovers | in force in `doc/HANDOVER/` (H-1 v114; H-2 v102 or later); earlier ones in Git |',
         '| Handovers | in force in `doc/HANDOVER/` (H-1 v115; H-2 v103 or later); earlier ones in Git |')
h = swap(h, "its scratches and the planted-fault tool in `exchange/CLAUDE_WEB_TOOLS/e75/`**;",
         "its scratches and the planted-fault tool in `exchange/CLAUDE_WEB_TOOLS/e75/`; E_56's ratified "
         "`doc/Predictive_Randomness_E56_Method_Specification_v0_4.md` (RAT-182; v0.1 to v0.3 and the reviewer's two "
         "reviews and confirmation in `exchange/`), its scratches and planted-fault tool in "
         "`exchange/CLAUDE_WEB_TOOLS/e56/`**;")

i = h.index('**0. Now (entry 1230):')
j = h.index('**1. Stage 6, now (the owner is keen to do more research):**')
item0 = '''**0. Now (entry 1235): the R-040 programme (RAT-179; R-044), idea 3 built.** QA and both PRODs hold 93 methods
in 35 families (`RELEASE_3900X_20261216_154756`), results through Powerball 1595 and Oz Lotto 1713. DEV's source
holds E_056 as well (97 in 36), not yet run. The programme is worked one idea at a time ahead of the earlier
selections, every gate kept, each step on its own GO:

1. Avalanche susceptibility, E_74: **done** (section 6N). 2. Time's arrow, E_75: **done** (sections 6O, 6P).
3. **The fortunes of simple predictors, E_56 (in hand): ratified (RAT-182) and built as E_056 (`38405fc`; section
   6Q).** Next, in order: the reviewer's code review of `38405fc` (findings answered by Claude on Opus); then, **on
   the owner's separate GO**, DEV's native run (expect 97 methods, E_056's four variants first used, no REBUILD,
   Powerball 4 x 349 = 1396 forecasts and 4 x 348 = 1392 scores, Oz Lotto 4 x 137 = 548 and 4 x 136 = 544); then
   the release with his helper BATs and, at that release, the manual's Appendix B and DEV's README lines for E_056
   (97 methods in 36 families: Claude writes them by named replacements, as `exchange/CLAUDE_WEB_TOOLS/e75/
   e75_doc_edits.py` did; the reviewer reads them).
4. Reflection memory (last 2, a middle length, the whole history). 5. Record envelope (per number). 6. Growing
surface (squared slope with the curvature reference). 7. Barrel echo (realising E_67; the cross-barrel reading
permitted at RAT-179 B). 8. Ink and mass. 9. Binary syndromes.

Each idea's turn 1 page and its turn 2 challenge hold what both AIs agreed about its form; read them, and the joint
list (section 6M), before specifying it. **Model:** specifications and reviews of them on Fable; builds, records and
handovers on Opus. Then, when the owner calls it, the priorities reconsidered (with R-042 and every earlier
candidate). The reviewer holds a discussion of the owner's (a "Smith chart" idea) until E_56 is finished, at his
direction. **Due on Thursday 17 December (Powerball 1596):** on both PCs' ordinary PROD runs, the method count of
the release then installed ("93 methods in the tree", or 97 if E_056 has been released) and the first prevailing
Powerball OV-1 line equal on both. Kept as history: E_73, E_40, E_74 and E_75 specified, ratified, built and
released (6J to 6P); E_56 specified and built (6Q); R-040's turns (6M); R-041 and R-043 done. Kept: the deferred
consolidated tests and R-035 (postponed). The text of item 1 below is H-1 v98's, kept.

'''
h = h[:i] + item0 + h[j:]

h = swap(h, "- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1232 (1231 records this handover,\n"
            "  v114); the next free RAT is RAT-182;",
         "- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1237 (1236 records this handover,\n"
         "  v115); the next free RAT is RAT-183;")

src_long = {len(line) for line in read(SRC).split('\n') if len(line) > 120}
for n, line in enumerate(h.split('\n'), 1):
    if len(line) > 120 and len(line) not in src_long and not line.startswith('|'):
        print('new long line', n, len(line))
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

b = read(BLURB_SRC)
b = b.replace('H-1 v114', 'H-1 v115').replace('H-2 v102 or later', 'H-2 v103 or later')
b = swap(b, 'doc/HANDOVER/Claude_Primary_Handover_H1_v114.md', 'doc/HANDOVER/Claude_Primary_Handover_H1_v115.md')
b = swap(b, '6A to 6P added on 13 to 16 December', '6A to 6Q added on 13 to 16 December')
b = swap(b, 'Its sections 0 to 10 and 6A to 6P are current;', 'Its sections 0 to 10 and 6A to 6Q are current;')
i = b.index('WHERE THINGS STAND (16 December 2026, 16:25):')
j = b.index('DO THIS FIRST')
b = b[:i] + '''WHERE THINGS STAND (16 December 2026, 19:30): QA and PROD on the 3900X, and the i5's PROD, run Python 3.15.3 and
the release RELEASE_3900X_20261216_154756: 93 methods in 35 families, results through Powerball 1595 and Oz Lotto
1713. DEV's source also holds the new family E_056 (97 methods in 36 families), not yet run. At my ordinary runs
after Powerball 1596 on Thursday 17 December: the method count in the tree and the first prevailing Powerball line
equal on both PCs. I flag, release and install with my helper BATs (exchange/OWNER_SCRIPTS; the manual's guide
before section 1 says how). The operations manual (edition 4) is a_p_r_i_r_DEV/OPERATIONS_MANUAL.md.

RESEARCH (H-1 v115 sections 6A to 6Q): I want imaginative, far-out hypotheses, rigorously tested. Both AIs conceived
new hypotheses by turns (R-040) and I adopted their joint ordered list of nine as the programme (RAT-179;
exchange/OWNER_REMINDERS.md R-044), one at a time, every gate kept, each step on its own GO. Ideas 1 (E_74) and 2
(E_75) are released. IN HAND: idea 3, the fortunes of simple predictors (E_56), ratified (RAT-182;
doc/Predictive_Randomness_E56_Method_Specification_v0_4.md) with four variants and built in DEV as E_056 (commit
38405fc). NEXT: the reviewer's code review (you answer any findings); then, on my separate GO, my DEV run and the
release, with the manual's and README's lines for E_056. The reviewer's handover is H-2 v103. Ideas 4 to 9,
repulsive clocks (R-042) and every earlier candidate wait. Nothing else is authorised.

''' + b[j:]
for n, line in enumerate(b.split('\n'), 1):
    if len(line) > 120:
        print('blurb long line', n, len(line))
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
