"""Build H-1 v113 from H-1 v112 by named replacements (no other line changes). Run from the repository root.

    python build_h1v113.py
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v113.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v112.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v113.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v112_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v113_introductory_blurb.md'


def read(path):
    return open(path, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(text, old, new):
    if text.count(old) != 1:
        sys.exit('not found exactly once: ' + old[:80])
    return text.replace(old, new)


h = read(SRC)

old_title = h[:h.index('\n\n') + 2]
old_header = h[h.index('Version v112, 16 December 2026, 12:20'):h.index("H-1 v111's header, kept:")]
flat = ' '.join(old_header.split())
kept = '\n'.join(textwrap.wrap("H-1 v112's header, kept: " + flat, 120, break_long_words=False,
                               break_on_hyphens=False))
new_top = (
    "# H-1 v113 - the Claude web chat's handover (H-1 v112 with section 6O: E_75 ratified, built as E_075)\n\n"
    'Version v113, 16 December 2026, 15:20: H-1 v112 with a new section 6O (entries 1220 to 1224) and its stale lines\n'
    'put right: sections 1, 7, 8 and 9 now give **idea 2 of the R-040 programme, E_75 (time\'s arrow), ratified as\n'
    'RAT-181 with three variants and built in DEV as E_075 (`ed686c1`), with the reviewer for its code review**;\n'
    'the reviewer\'s handover in force H-2 v102; and no open specification findings. QA and both PRODs are unchanged\n'
    "(90 methods in 34 families); DEV's source now holds 93 in 35, not yet run. Nothing else changed. Read 6A to 6O\n"
    "after section 6. **Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at\n"
    "entry 1181, on Opus, at the owner's request (15:06, \"yes write handover now\").\n\n")
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

h = swap(h, '- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v101**\n'
            '  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v101_20261216.md`, `39674bf`, cutoff entry 1213), **read with\n'
            "  Claude's addendum** (`exchange/Claude_Addendum_To_H2_v101_For_New_Reviewer_Chat_20261216.md`, `0575fd3`,\n"
            '  entry 1219): the reviewer\'s chat ended on 16 December after its E_75 review, and a new reviewer chat is to\n'
            '  take over on those two and write H-2 v102 (H-2 v99, `a1d9c90`, was its full refresh through entry 1204);\n',
         '- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v102**\n'
         '  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v102_20261216.md`, `a8d81c9`, entry 1221), written by the new\n'
         '  reviewer chat that took over on 16 December on H-2 v101 and Claude\'s addendum; that chat has since reviewed\n'
         '  E_75 v0.2 to v0.4 (section 6O) (H-2 v99, `a1d9c90`, was its full refresh through entry 1204);\n')
h = swap(h, 'reviewer findings: E75-B01, E75-B02 and E75-C01 to C03** on E_75\'s specification v0.1 (section 6N; E_73,\n'
            '  E_40 and E_74 passed every stage). When Claude designs on\n'
            '  Opus, tell the reviewer to be extra vigilant (the owner\'s rule).',
         'reviewer findings: none.** E_75\'s specification findings B01 to B03 and C01 to C05 are closed (FINAL PASS,\n'
         '  `841c1a9`); its code review of `ed686c1` is awaited (section 6O). E_73, E_40 and E_74 passed every\n'
         '  stage. When Claude designs on Opus, tell the reviewer to be extra vigilant (the owner\'s rule).')

section_6o = '''## 6O. Since H-1 v112: E_75 v0.2 to v0.4, a third variant, RAT-181, E_075 built (entries 1220 to 1224)

- **Entry 1220:** H-1 v112. **Entry 1221:** a new reviewer chat (the owner, 12:14) wrote **H-2 v102** (`a8d81c9`)
  and found stale lines in Claude's records (put right). **E_75 v0.2** (Fable; `72ddf4c`) answered the v0.1 review:
  - **B01:** the omission of the last hand-on is a choice with two stated grounds (any fixed law of independent
    draws gives the left-out circulation evidence of exactly nought on average; in the "repeat two back" world it
    did not respond), not a pure test of direction (the alternating history gives strong evidence).
  - **B02, three vortex guards, fixed beforehand:** (1) a weight `w = 0` for `rho = (s1 - s2)/s1 <= SEPARATION =
    1e-3`, rising linearly to 1 at `2e-3` (Claude chose a ramp rather than the reviewer's band: no rounding can
    switch the vortex wholly on or off); (2) numbers with identical rows of the integer table get one common value
    (the mean); (3) components at most `SNAP = 1e-12` times the whole flow's size are set to exactly 0.0.
- **The reviewer's recheck of v0.2 (`faf252c`): CONDITIONAL PASS, one blocker E75-B03:** the snap can remove one
  component without those that balanced it, so a guarded flow need not sum to nought; the vortex's evidence and
  scale must be taken from the flow less its mean, the score from the guarded flow itself. Accepted.
- **Entry 1222, the owner's decision (13:45, "yes to (c) Add it now as a third variant"):** he asked whether the
  last hand-on is in the design and whether a variant with it could be added. **E_75 v0.3** (Fable; `2ea0d2a`):
  - third variant **`ARROW_CIRCULATION_LATEST_V1`**: the hand-on into the probe counted before the flow:
    `c_t(j) = n sum over i in D_t of F_t(i,j) - k^2 (x_t(j) - x_1(j)) + k (k - |D_t & D_1|)`, `c_1 = 0`; exact;
    its identity the reviewer's original `4 n^3 E_L = ||C_T||^2 - sum over t = 2..T of ||B_t||^2` (no cross term);
    the left-out form keeps `... - 2 sum <B_(t-1), B_t>`; under a fixed bias its mean evidence is at or below 0;
  - B03 put in: `E_v = sum (sum over the next draw of v_t(j) - k m_t)`, `W_v = sum over j of (v_t(j) - m_t)^2`;
  - invented draws: fair hits at chance; in "repeat two back" it fitted a negative strength and gained hits
    (Powerball main 1.437 against 1.398) where the left-out form stayed at chance; with a direction the two
    circulations were much alike.
- **Entry 1223, the recheck of v0.3 (`8cc8216`):** all three algorithms and B03 PASS; option (c) agreed without
  reservation (its earlier "not now" was scope economy). **E75-C04:** Claude's v0.3 said both circulations score
  the other ball highest on the alternating history; wrong. At 110 draws the left-out form is neutral (its table
  at the probe is exactly 0) and the included form favours the other ball; at 109 and 111 the reverse (E/W:
  109 +954/18126 and -972/18468; 110 +972/18468 and -972/18468; 111 +972/18468 and -990/18810). **C05:** wording
  (comparing the two circulations is suggestive only; scopes; one identity per circulation, none for the vortex).
  **E_75 v0.4** (`9cdcbdc`): text only. **FINAL PASS** (`841c1a9`).
- **Entry 1224, RAT-181 (the owner, 14:11: "If you concur then it is now ratified, and GO to build"):** the ratified
  copy `doc/Predictive_Randomness_E75_Method_Specification_v0_5.md` (`7f755cb`; v0.4 with status lines only).
  **E_075 built on Opus (`ed686c1`):** `a_p_r_i_r_DEV/src/methods/E_075/` (`__init__.py`, `core_v1.py`, `variants.py`;
  folders `ARROW_CIRCULATION_V1`, `ARROW_VORTEX_V1`, `ARROW_CIRCULATION_LATEST_V1`), numpy and the standard library;
  `a_p_r_i_r_DEV/tests/test_research_method_E_075.py`, 31 tests.
  - `VariantSettings(minimum_earlier_draws=104, flow=CIRCULATION|VORTEX, latest_hand_on)`.
  - Route 1 (`compute`): `flows_by_counts` (raw F, the own trend in closed form), `circulation_by_counts`;
    vortex: `circulation_table`, `plane_by_eigenvectors` (eigh of M M'), `weight_of_plane`, `vortex_flow_by_counts`,
    `moments_by_counts`, `vortex_by_counts`.
  - Route 2 (`verify`): `_centred_draws`, `_scaled_hand_on`, `circulation_by_centred` (energy identity in Python
    ints, else MethodFailed); vortex: `vortex_flow_by_centred` (SVD of C, `np.unique` rows), `moments_by_centred`,
    `vortex_by_centred`. Circulation scores one int/int division; vortex scores `+ 0.0` (never -0.0).
  - Checks: circulations bit-equal to the scratch and between routes; vortex routes within 2.4e-14; known answers
    A to K; 27 planted faults all caught (`exchange/CLAUDE_WEB_TOOLS/e75/plant_e075_faults.py`; one plant first
    broke the syntax and was redone); 93 variants in 35 families found, none refused; suite 1,483 OK, 5 skipped.
  - Found before the commit: two wrong docstring examples, put right; and where the vortex's evidence is 0 in
    exact arithmetic (a 6-draw toy history), rounding leaves scores of about 1e-16 of either sign by each route:
    verify's absolute floor (1e-12) covers it, as specification 2.4 says.
  - Cost (cloud): circulations about 0.01 s a route a forecast; vortex 0.09 s (route 1) and 0.12 s (route 2); a
    first fill about two to three minutes summed for the three.
- **How the process went (Claude):** five review rounds from v0.1 to the build in about five hours; each found
  something real (one arithmetic fault, B03; one wrong claim of Claude's, C04). The owner's question added a
  genuine second hypothesis cheaply. Lessons: print every form a claim is about, not just the new one; and check a
  planted fault really plants (a syntax error "catches" nothing).

'''
h = swap(h, '## 7. Where everything is\n', section_6o + '## 7. Where everything is\n')

h = swap(h, '`src/methods/` (90 methods in 34 families)',
         '`src/methods/` (93 methods in 35 families in the source since `ed686c1`, E_075 not yet run; 90 in 34 installed '
         'in QA and both PRODs)')
h = swap(h, '| Handovers | in force in `doc/HANDOVER/` (H-1 v112; H-2 v101 with Claude\'s addendum, or H-2 v102); earlier ones in Git |',
         '| Handovers | in force in `doc/HANDOVER/` (H-1 v113; H-2 v102 or later); earlier ones in Git |')
h = swap(h, "E_75's candidate `exchange/Claude_E75_Method_Specification_v0_1_20261216.md`, the reviewer's review of it beside "
            "it, its scratch in `exchange/CLAUDE_WEB_TOOLS/e75/`**;",
         "E_75's ratified `doc/Predictive_Randomness_E75_Method_Specification_v0_5.md` (RAT-181; v0.1 to v0.4 and the "
         "reviewer's four reviews in `exchange/`), its scratches and the planted-fault tool in "
         "`exchange/CLAUDE_WEB_TOOLS/e75/`**;")

i = h.index('**0. Now (entry 1219):')
j = h.index('**1. Stage 6, now (the owner is keen to do more research):**')
item0 = '''**0. Now (entry 1224): the R-040 programme (RAT-179; R-044), idea 2 built.** QA and both PRODs hold 90 methods
in 34 families (`RELEASE_3900X_20261216_104146`; the 3900X's PROD and QA on the owner's word until Powerball 1596,
section 6N), results through Powerball 1595 and Oz Lotto 1713. DEV's source holds E_075 as well (93 in 35), not yet
run. The programme is worked one idea at a time ahead of the earlier selections, every gate kept, each step on
its own GO:

1. Avalanche susceptibility, E_74: **done** (ratified RAT-180, built, reviewed, released; section 6N).
2. **Time's arrow, E_75 (in hand): ratified (RAT-181) and built as E_075 (`ed686c1`; section 6O).** Next, in order:
   the reviewer's code review of `ed686c1` (findings answered by Claude on Opus); then, **on the owner's separate
   GO**, DEV's native run (expect 93 methods, E_075's three variants first used, no REBUILD, Powerball 349
   forecasts and 348 scores and Oz Lotto 137 and 136 for each, as E_074 had); then the release with his helper BATs
   and, at that release, the manual's Appendix B and DEV's README lines for E_075 (93 methods in 35 families: three
   new items; Claude writes them, the reviewer reads them, as R-043 did).
3. The fortunes of simple predictors (realising E_56; a first-order reference; a fixed small panel). 4. Reflection
memory (last 2, a middle length, the whole history). 5. Record envelope (per number). 6. Growing surface (squared
slope with the curvature reference). 7. Barrel echo (realising E_67; the cross-barrel reading permitted at RAT-179
B). 8. Ink and mass. 9. Binary syndromes.

Each idea's turn 1 page and its turn 2 challenge hold what both AIs agreed about its form; read them, and the joint
list (section 6M), before specifying it. **Model:** specifications and reviews of them on Fable; builds, records and
handovers on Opus. Then, when the owner calls it, the priorities reconsidered (with R-042 and every earlier
candidate). **Due on Thursday 17 December (Powerball 1596):** on both PCs' ordinary runs, the method count of the
release then installed ("90 methods in the tree", or 93 if E_075 has been released by then) and the first
prevailing Powerball OV-1 line equal on both; then script 3 again on the 3900X. Kept as history: E_73, E_40 and
E_74 specified, ratified, built and released (6J to 6N); E_75's specification rounds (6O); R-040's turns (6M);
R-041 and R-043 done. Kept: the deferred consolidated tests and R-035 (postponed). The text of item 1 below is
H-1 v98's, kept.

'''
h = h[:i] + item0 + h[j:]

h = swap(h, "- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1221 (1220 records this handover,\n"
            "  v112); the next free RAT is RAT-181;",
         "- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1226 (1225 records this handover,\n"
         "  v113); the next free RAT is RAT-182;")

src_long = {len(line) for line in read(SRC).split('\n') if len(line) > 120}
for n, line in enumerate(h.split('\n'), 1):
    if len(line) > 120 and len(line) not in src_long:
        print('new long line', n, len(line))
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

b = read(BLURB_SRC)
b = b.replace('H-1 v112', 'H-1 v113').replace('H-2 v101 or later', 'H-2 v102 or later')
b = swap(b, 'doc/HANDOVER/Claude_Primary_Handover_H1_v112.md', 'doc/HANDOVER/Claude_Primary_Handover_H1_v113.md')
b = swap(b, '6A to 6N added on 13 to 16 December', '6A to 6O added on 13 to 16 December')
b = swap(b, 'Its sections 0 to 10 and 6A to 6N are current;', 'Its sections 0 to 10 and 6A to 6O are current;')
i = b.index('WHERE THINGS STAND (16 December 2026, 12:20):')
j = b.index('DO THIS FIRST')
b = b[:i] + '''WHERE THINGS STAND (16 December 2026, 15:20): QA and PROD on the 3900X, and the i5's PROD, run Python 3.15.3 and
the release RELEASE_3900X_20261216_104146: 90 methods in 34 families, results through Powerball 1595 and Oz Lotto
1713. I lost the output of the 3900X's PROD and QA installs of that release: their proof comes at my ordinary runs
after Powerball 1596 on Thursday 17 December (the method count; the first prevailing Powerball line equal on both
PCs). DEV's source also holds the new family E_075 (93 methods in 35 families), not yet run. I flag, release and
install with my helper BATs (exchange/OWNER_SCRIPTS; the manual's guide before section 1 says how). The operations
manual (edition 4) is a_p_r_i_r_DEV/OPERATIONS_MANUAL.md.

RESEARCH (H-1 v113 sections 6A to 6O): I want imaginative, far-out hypotheses, rigorously tested. Both AIs conceived
new hypotheses by turns (R-040) and I adopted their joint ordered list of nine as the programme (RAT-179;
exchange/OWNER_REMINDERS.md R-044), one at a time, every gate kept, each step on its own GO. Idea 1, avalanche
susceptibility (E_74), is ratified (RAT-180), built and released. IN HAND: idea 2, time's arrow (E_75), ratified
(RAT-181; doc/Predictive_Randomness_E75_Method_Specification_v0_5.md) with three variants and built in DEV as E_075
(commit ed686c1). NEXT: the reviewer's code review of ed686c1 (you answer any findings); then, on my separate GO,
my DEV run and the release, with the manual's and README's lines for E_075 at that release. The reviewer's
handover is H-2 v102. Ideas 3 to 9, repulsive clocks (R-042) and every earlier candidate wait. Nothing else is
authorised.

''' + b[j:]
for n, line in enumerate(b.split('\n'), 1):
    if len(line) > 120:
        print('blurb long line', n, len(line))
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
