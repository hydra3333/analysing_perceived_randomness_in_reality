"""Build H-1 v112 from H-1 v111 by named replacements (no other line changes). Run from the repository root.

    python build_h1v112.py
Writes doc/HANDOVER/Claude_Primary_Handover_H1_v112.md and its introductory blurb (CRLF, ASCII).
"""
import sys
import textwrap

SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v111.md'
OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v112.md'
BLURB_SRC = 'doc/HANDOVER/Claude_Primary_Handover_H1_v111_introductory_blurb.md'
BLURB_OUT = 'doc/HANDOVER/Claude_Primary_Handover_H1_v112_introductory_blurb.md'


def read(path):
    return open(path, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(text, old, new):
    if text.count(old) != 1:
        sys.exit('not found exactly once: ' + old[:80])
    return text.replace(old, new)


h = read(SRC)

old_title = h[:h.index('\n\n') + 2]
old_header = h[h.index('Version v111, 16 December 2026, 02:15'):h.index("H-1 v110's header, kept:")]
flat = ' '.join(old_header.split())
kept = '\n'.join(textwrap.wrap("H-1 v111's header, kept: " + flat, 120, break_long_words=False,
                               break_on_hyphens=False))
new_top = (
    "# H-1 v112 - the Claude web chat's handover (H-1 v111 with section 6N: E_74 released; E_75 in specification)\n\n"
    'Version v112, 16 December 2026, 12:20: H-1 v111 with a new section 6N (entries 1213 to 1219) and its stale lines\n'
    'put right: sections 0, 1, 5, 7, 8 and 9 now give **90 methods in 34 families** in all four trees, the release in\n'
    'force `RELEASE_3900X_20261216_104146`, R-043 done, **idea 1 of the R-040 programme (E_74) released and idea 2\n'
    "(E_75, time's arrow) specified at v0.1 and reviewed, CONDITIONAL PASS: v0.2 is the next thing to write**, and\n"
    "the reviewer's position: its chat ended after that review, its handover in force is H-2 v101 with Claude's\n"
    'addendum, and a new reviewer chat is to write H-2 v102. Nothing else changed. Read 6A to 6N after section 6.\n'
    "**Status: RATIFIED under RAT-153** as committed. Written by the Claude chat that took over at entry 1181, at the\n"
    "owner's request (12:05), so that the reviewer too can read the latest status here.\n\n")
h = swap(h, old_title + old_header, new_top + kept + '\n\n')

h = swap(h, '   the release, the receiver and the checklists; Appendix A every command; Appendix B the methods (all 86, with\n'
            '   R-041), and **a guide before section 1',
         '   the release, the receiver and the checklists; Appendix A every command; Appendix B the methods (all 90, with\n'
         '   R-043), and **a guide before section 1')
h = swap(h, 'Every tree holds the copy its last install gave it (`RELEASE_3900X_20261215_215358`).',
         'Every tree holds the copy its last install gave it (`RELEASE_3900X_20261216_104146`).')
h = swap(h, '**In force in QA and both PRODs:\n'
            '  `RELEASE_3900X_20261215_215358`:** engine `1aa985112c27`, updater `643fb965d5b3`, reporting `27c95da6a476`, root\n'
            '  files `66864d45c25f`, installer `0db4dad36e62`; 89 methods in 32 + 1 = 33 families, 0 retired.',
         '**In force in QA and both PRODs:\n'
         '  `RELEASE_3900X_20261216_104146`:** engine `1aa985112c27`, updater `643fb965d5b3`, reporting `27c95da6a476`, root\n'
         '  files `9519283e3c86`, installer `0db4dad36e62`; 90 methods in 34 families, 0 retired (section 6N has the\n'
         '  evidence, and what of it is still to be seen).')

h = swap(h, '- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v100**\n'
            '  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v100_20261216.md`, `8915595`, entry 1212; through RAT-179; H-2 v99,\n'
            '  `a1d9c90`, was its full refresh through entry 1204);\n',
         '- **The ChatGPT chat:** the independent reviewer. **Its handover in force: H-2 v101**\n'
         '  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v101_20261216.md`, `39674bf`, cutoff entry 1213), **read with\n'
         "  Claude's addendum** (`exchange/Claude_Addendum_To_H2_v101_For_New_Reviewer_Chat_20261216.md`, `0575fd3`,\n"
         '  entry 1219): the reviewer\'s chat ended on 16 December after its E_75 review, and a new reviewer chat is to\n'
         '  take over on those two and write H-2 v102 (H-2 v99, `a1d9c90`, was its full refresh through entry 1204);\n')
h = swap(h, 'reviewer findings: none** (E_73 and E_40 passed every stage;\n  E_74\'s specification v0.1 is with it).',
         'reviewer findings: E75-B01, E75-B02 and E75-C01 to C03** on E_75\'s specification v0.1 (section 6N; E_73,\n'
         '  E_40 and E_74 passed every stage).')

section_6n = '''## 6N. Since H-1 v111: E_74 ratified, built and released; R-043; E_75 specified and reviewed (entries 1213-1219)

- **RAT-180 (entry 1214; the owner, 08:24: "if you agreed with that then it is ratified and go for build"):** E_74
  ratified with its six differences, with the build GO. The reviewer's review of v0.1 was a PASS with three
  clarifications (`13537bf`); the ratified copy is `doc/Predictive_Randomness_E74_Method_Specification_v0_2.md`
  (`2bfc978`, `b1fc1d8`; SHA-256 `17e37eb0...f741`): v0.1 with them written in, no algorithm change.
- **E_074 as built (Opus; code `8cb6f36`, then `7ad3f63`; tests `62c85da`):** `a_p_r_i_r_DEV/src/methods/E_074/`,
  one variant `AVALANCHE_PROBE_V1`, the standard library only. Route 1: heights a grain at a time with a stack,
  probes by the closed form (`probes_by_runs`), E and W whole numbers, `score = E (n-1) (n a - A) / (k (n-k) W)`.
  Route 2: whole draws by parallel sweeps, probes by real toppling, Fraction sums at every earlier draw, and
  `_batch_state` (the lifetime counts stabilised at once must give the carried heights). 20 tests; 21 planted
  faults caught; whole suite 1452 OK, 5 skipped (in two parts in the cloud); no INFRA flag.
- **The reviewer's code review: PASS (entry 1215; `5a70d79`).** E74-N01 (a docstring example) corrected before any
  run (`7ad3f63`, comment only). **A slip of Claude's:** a failed command chain truncated the decision log to
  nothing and that was pushed (`e5ea823`); restored byte for byte and verified by the reviewer (`406f597`).
  **Lesson, now the habit: write the text to be appended to a file first, check it exists, read the log, assert
  its size, then write; and look at a chain's result before the next push.**
- **DEV's native run (entry 1216; the owner's go, 08:58):** 09:01 to 09:08, 90 methods, no REBUILD, E_074 "worked
  as usual", **Powerball 349 forecasts and 348 scores, Oz Lotto 137 and 136**, as predicted; clean.
- **R-043 done (entry 1216; `7779461`):** the manual's Appendix B to 90 variants in 34 families (E_40 as item 23,
  E_74 as item 34, E_40 off the catalogued list, the R-040 programme after the leads) and the README's status
  lines; checked against every VARIANT.json; the reviewer's documentation PASS (in chat, 10:45). The root-files
  fingerprint became `9519283e3c86`; the other four are unchanged.
- **The release (entry 1217): `RELEASE_3900X_20261216_104146`** (the owner's flags `44ba0bf`): E_074 and the root
  files. The i5's output was seen: plan one infrastructure file and add E_074; counts as DEV; clean. **The outputs
  of scripts 2b (3900X PROD) and 3 (QA) were not kept: the owner reports both done.** Their evidence is deferred
  to his ordinary runs at Powerball 1596 ("90 methods in the tree"; the first prevailing Powerball line equal on
  both PCs), with script 3 run again afterwards. **Idea 1 of R-044 is done.**
- **Idea 2, time's arrow: the owner's GO for its specification (entry 1218; 11:05).** E_75 v0.1 (Fable):
  `exchange/Claude_E75_Method_Specification_v0_1_20261216.md` (`9900e30`, SHA-256 `a57cf5d2...9a09e5`), scratch in
  `exchange/CLAUDE_WEB_TOOLS/e75/`. Family `E_075` proposed, minimum 104, two variants:
  - the current table `F_t(i,j) = sum over s = 2..t of [x_(s-1)(i) x_s(j) - x_(s-1)(j) x_s(i)]`; the own trend
    out in closed form; `M_t = n F_t(i,j) - k (x_t(j) - x_1(j)) + k (x_t(i) - x_1(i))`;
  - the flow before draw t+1, probe `D_t`, **table `M_(t-1)` (the hand-on into the probe left out):**
    `b_t(j) = n sum over i in D_t of F_(t-1)(i,j) - k^2 (x_(t-1)(j) - x_1(j)) + k (|D_t&D_(t-1)| - |D_t&D_1|)`;
  - `E = sum over t < T of sum over j in D_(t+1) of b_t(j)`, `W = sum of b_t(j)^2`,
    `score(j) = E n (n-1) b_T(j) / (k (n-k) W)`; no fading, no grid;
  - `ARROW_CIRCULATION_V1`: exact whole numbers. `ARROW_VORTEX_V1`: `v_t = Q Q' b_t`, Q the top plane of
    `M_(t-1) M_(t-1)'` (numpy); neutral where the plane is not clear of the next by 1e-3;
  - route 1 the raw counts (plane by eigh), route 2 the centred outer products `C = n M` (plane by SVD) with the
    energy identity `4 n^3 E = ||C_T||^2 - sum ||B_s||^2 - 2 sum <B_(s-1), B_s>`;
  - invented draws: fair hits at chance; a one-plane direction seen in Powerball's main barrel at about 12% of
    chance moved, not at about 6%; Oz Lotto about 20%; the one-ball barrel close to blind.
- **The reviewer's review of E_75 v0.1: CONDITIONAL PASS (entry 1219;
  `exchange/ChatGPT_E75_Specification_v0_1_Review_20261216.md`, `60e3d3a`).** Passed: the formulas, indexing,
  scaling, identity, known answers A and B, two variants. To do in v0.2:
  - **E75-B01:** the owner had questioned leaving out the last hand-on, and the reviewer found him right to. The
    omission is kept as a defensible choice (expected evidence exactly nought under any fixed law of independent
    draws), but it does not isolate a direction in time: 110 draws alternating between two balls give E = +972
    (reproduced by Claude). Correct sections 0, 0A item 3, 2.2, 2.5 and 8; give the exact increment
    `b_in - b_out = (n |D_(t-1)&D_t| - k^2) d_t' - k (n-k) d_(t-1)'` and the counterexample; no "asks only whether
    order matters"; keep the included form as a named future lead.
  - **E75-B02:** a small explicit scale-invariant numerical policy for the vortex, with fixtures: a narrow
    roundoff band at the 1e-3 cutoff (neutral if ambiguous); a projected flow at roundoff scale beside the whole
    flow snapped to nought before any sum; exact structural ties (equal rows, zero rows) kept or the limit stated;
    a whole-route neutral target with `W_v > 0`. The review gives two executed counterexamples to reproduce.
  - **C01 to C03:** W = 0 does not need identical draws (108 of ball 0, then 1, then 2); known answers A and C
    and the E_22 wording; the invented worlds describe the settings tried only, with no ranking against E_74.
  - Claude accepts all of it. **No build GO.**
- **The reviewer's chat ended (the owner, 11:56).** Its H-2 v101 stops at entry 1213, so Claude wrote the
  addendum named in section 1 (not an edit of its file; precedent entry 655).
- **How the process went (Claude):** E_74 went from GO to release in nine hours with one review cycle a stage; the
  whole-number design made both reviews quick. E_75's first paper claimed more for one design choice than was
  true, and the owner's own doubt, put to the reviewer, is what caught it: a reason given for a choice needs the
  same testing as the choice.

'''
h = swap(h, '## 7. Where everything is\n', section_6n + '## 7. Where everything is\n')

h = swap(h, '`src/methods/` (89 methods in 33 families)', '`src/methods/` (90 methods in 34 families)')
h = swap(h, '| Handovers | in force in `doc/HANDOVER/` (H-1 v111, H-2 v100 or its successor); earlier ones beside them and in Git |',
         '| Handovers | in force in `doc/HANDOVER/` (H-1 v112; H-2 v101 with Claude\'s addendum, or H-2 v102); earlier ones in Git |')
h = swap(h, "E_74's candidate `exchange/Claude_E74_Method_Specification_v0_1_20261216.md`, its scratch in "
            "`exchange/CLAUDE_WEB_TOOLS/e74/`**;",
         "E_74's ratified `doc/Predictive_Randomness_E74_Method_Specification_v0_2.md` (RAT-180; v0.1 in `exchange/`), "
         "its scratch in `exchange/CLAUDE_WEB_TOOLS/e74/`; E_75's candidate "
         "`exchange/Claude_E75_Method_Specification_v0_1_20261216.md`, the reviewer's review of it beside it, its scratch "
         "in `exchange/CLAUDE_WEB_TOOLS/e75/`**;")

i = h.index('**0. Now (entry 1212):')
j = h.index('**1. Stage 6, now (the owner is keen to do more research):**')
item0 = '''**0. Now (entry 1219): the R-040 programme (RAT-179; R-044), idea 2.** All four trees hold 90 methods in 34
families (`RELEASE_3900X_20261216_104146`; for the 3900X's PROD and QA on the owner's word until Powerball 1596,
section 6N), results through Powerball 1595 and Oz Lotto 1713. The programme is worked one idea at a time ahead of
the earlier selections, every gate kept, each step on its own GO:

1. Avalanche susceptibility, E_74: **done** (ratified RAT-180, built, reviewed, released; section 6N).
2. **Time's arrow, E_75 (in hand):** v0.1 reviewed, CONDITIONAL PASS. **Next: write v0.2 (Fable)** to the
   reviewer's E75-B01, E75-B02 and C01 to C03 (section 6N): the circulation's algorithm unchanged; the reason for
   leaving out the last hand-on corrected and the included form kept as a future lead; a small numerical policy for
   the vortex with its fixtures (reproduce the review's two counterexamples first); the difference list revised
   (items 3 and 5). Then the reviewer's focused recheck (by a new reviewer chat, once it has written H-2 v102);
   the owner's ratification, RAT-181; then, on a separate GO, the build (Opus: `a_p_r_i_r_DEV/src/methods/E_075/`,
   seven family files and one test file, numpy and the standard library), the code review, DEV's native run and a
   release on his GO (92 methods in 35 families).
3. The fortunes of simple predictors (realising E_56; a first-order reference; a fixed small panel). 4. Reflection
memory (last 2, a middle length, the whole history). 5. Record envelope (per number). 6. Growing surface (squared
slope with the curvature reference). 7. Barrel echo (realising E_67; the cross-barrel reading permitted at RAT-179
B). 8. Ink and mass. 9. Binary syndromes.

Each idea's turn 1 page and its turn 2 challenge hold what both AIs agreed about its form; read them, and the joint
list (section 6M), before specifying it. **Model:** specifications and reviews of them on Fable; builds, records and
handovers on Opus. Then, when the owner calls it, the priorities reconsidered (with R-042 and every earlier
candidate). **Due on Thursday 17 December (Powerball 1596):** on both PCs' ordinary runs, "90 methods in the tree"
and the first prevailing Powerball OV-1 line equal on both; then script 3 again on the 3900X. Kept as history:
E_73, E_40 and E_74 specified, ratified, built and released (6J to 6N); R-040's turns (6M); R-041 and R-043 done.
Kept: the deferred consolidated tests and R-035 (postponed). The text of item 1 below is H-1 v98's, kept.

'''
h = h[:i] + item0 + h[j:]

h = swap(h, "- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1214 (1213 records this handover,\n"
            "  v111); the next free RAT is RAT-180; the next local-runner task is T052; the open reminders are R-031, R-032, R-035\n"
            "  (postponed by the owner), R-037, R-042, R-043 and R-044 (the programme), with the older carried items.",
         "- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 1221 (1220 records this handover,\n"
         "  v112); the next free RAT is RAT-181; the next local-runner task is T052; the open reminders are R-031, R-032, R-035\n"
         "  (postponed by the owner), R-037, R-042 and R-044 (the programme; R-043 is done), with the older carried items.")

src_long = {len(line) for line in read(SRC).split('\n') if len(line) > 120}
for n, line in enumerate(h.split('\n'), 1):
    if len(line) > 120 and len(line) not in src_long:
        print('new long line', n, len(line))
open(OUT, 'wb').write(h.replace('\n', '\r\n').encode('ascii'))

b = read(BLURB_SRC)
b = b.replace('H-1 v111', 'H-1 v112').replace('H-2 v100 or later', 'H-2 v101 or later')
b = swap(b, 'doc/HANDOVER/Claude_Primary_Handover_H1_v111.md', 'doc/HANDOVER/Claude_Primary_Handover_H1_v112.md')
b = swap(b, '6A to 6M added on 13 to 16 December', '6A to 6N added on 13 to 16 December')
b = swap(b, 'Its sections 0 to 10 and 6A to 6M are current;', 'Its sections 0 to 10 and 6A to 6N are current;')
i = b.index('WHERE THINGS STAND (16 December 2026, 02:15):')
j = b.index('DO THIS FIRST')
b = b[:i] + '''WHERE THINGS STAND (16 December 2026, 12:20): All four trees (DEV, QA and PROD on the 3900X; the i5's PROD) run
Python 3.15.3 and the release RELEASE_3900X_20261216_104146: 90 methods in 34 families, results through Powerball
1595 and Oz Lotto 1713. I lost the output of the 3900X's PROD and QA installs of that release: their proof comes at
my ordinary runs after Powerball 1596 on Thursday 17 December ("90 methods in the tree"; the first prevailing
Powerball line equal on both PCs). I flag, release and install with my helper BATs (exchange/OWNER_SCRIPTS; the
manual's guide before section 1 says how). The operations manual (edition 4) is a_p_r_i_r_DEV/OPERATIONS_MANUAL.md.

RESEARCH (H-1 v112 sections 6A to 6N): I want imaginative, far-out hypotheses, rigorously tested. Both AIs conceived
new hypotheses by turns (R-040) and I adopted their joint ordered list of nine as the programme (RAT-179;
exchange/OWNER_REMINDERS.md R-044), one at a time, every gate kept, each step on its own GO. Idea 1, avalanche
susceptibility (E_74), is ratified (RAT-180), built and released. IN HAND: idea 2, time's arrow (E_75): the
specification v0.1 (exchange/Claude_E75_Method_Specification_v0_1_20261216.md) was reviewed, CONDITIONAL PASS
(exchange/ChatGPT_E75_Specification_v0_1_Review_20261216.md: E75-B01, E75-B02, C01 to C03). NEXT: you write v0.2 to
those findings (on Fable, on my go); the reviewer rechecks; I ratify (RAT-181); then a separate build GO. The
reviewer's chat ended after that review: its handover is H-2 v101 with Claude's addendum
(exchange/Claude_Addendum_To_H2_v101_For_New_Reviewer_Chat_20261216.md) until a new reviewer chat writes H-2 v102.
Ideas 3 to 9, repulsive clocks (R-042) and every earlier candidate wait. Nothing else is authorised.

''' + b[j:]
for n, line in enumerate(b.split('\n'), 1):
    if len(line) > 120:
        print('blurb long line', n, len(line))
open(BLURB_OUT, 'wb').write(b.replace('\n', '\r\n').encode('ascii'))
print('written')
