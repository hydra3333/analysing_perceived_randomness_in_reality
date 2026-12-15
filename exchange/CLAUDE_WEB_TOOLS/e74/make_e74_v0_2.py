"""Make the ratified E_74 specification v0.2 from v0.1 by named replacements (the reviewer's E74-C01 to C03 and
the ratification's status lines; no algorithm change). Run from the repository root."""
import sys

SRC = 'exchange/Claude_E74_Method_Specification_v0_1_20261216.md'
OUT = 'doc/Predictive_Randomness_E74_Method_Specification_v0_2.md'

s = open(SRC, 'rb').read().decode('ascii').replace('\r\n', '\n')


def swap(old, new):
    global s
    if s.count(old) != 1:
        sys.exit('not exactly once: ' + old[:90])
    s = s.replace(old, new)


swap('# Method specification v0.1 (candidate, for review): E_74 - Avalanche Susceptibility (a sandpile on the ring of '
     'labels)\n\nVersion v0.1, 16 December 2026.',
     '# Method specification v0.2 (RATIFIED, RAT-180): E_74 - Avalanche Susceptibility (a sandpile on the ring of labels)\n\n'
     '**Status: RATIFIED by the project owner as RAT-180** (16 December 2026, 08:24, decision log entry 1214: "if you\n'
     'agreed with that then it is ratified and go for build"), with the six differences of section 0A, after the\n'
     'reviewer\'s PASS (`exchange/ChatGPT_E74_Specification_v0_1_Review_20261216.md`, commit `13537bf`). **v0.2 is v0.1\n'
     'with the reviewer\'s three clarifications E74-C01 to C03 written in** (wording, interpretation and the build\'s\n'
     'test requirements; no change to the algorithm, as the reviewer asked), by Claude on Opus. The build GO was given\n'
     'with the ratification. v0.1 stays in `exchange/` as reviewed.\n\n'
     'Version v0.1, 16 December 2026.')
swap('**It authorises no code:** the build needs the reviewer\'s review, the owner\'s ratification with the differences '
     'of\nsection 0A, and then a separate build GO.',
     '(v0.1 authorised no code; the build GO came with the ratification above.)')

# E74-C01: probe against score; what a toppling does; ties
swap('A place can hold two grains. A third\n  makes it topple: it gives one grain to each neighbour, one grain is lost, '
     'and it is left empty; a neighbour that\n  now holds three topples in its turn.',
     'A place can hold two grains. At three or\n  more it topples: it loses three grains, one to each neighbour and one '
     'lost (so a place of exactly three is left\n  empty); a neighbour that now holds three topples in its turn.')
swap('That count is the\n  number\'s score, and the earlier draws decide whether a high count is favoured or avoided, '
     'and how strongly.',
     'That count is the\n  number\'s **probe**. Its **score** is the probe less the barrel\'s mean probe, times one '
     'strength learned from the\n  earlier draws, which decides whether a high probe is favoured or avoided, and how '
     'strongly (so a probe of\n  nought does not mean a score of nought).')
swap('the piles are what is left over. On invented fair draws the score has nothing to do with how\n  recently or how '
     'often a number came up.',
     'the piles are what is left over. On invented fair draws the probe was nearly uncorrelated with\n  how recently or '
     'how often a number came up (a measurement on those draws, not a mathematical independence: the\n  probe is a fixed '
     'nonlinear function of all the lifetime counts).')
swap('Where the piles moved a number\'s true chance by about 5% it\n  was seen in the main barrels (Powerball: 1.51 hits '
     'a draw against 1.40) but hardly in the one-ball barrel;\n  at about 15% plainly everywhere. A world of "hot '
     'numbers" it does not see at all, as intended.',
     'Where the piles moved a number\'s true chance by about 5% it\n  was seen in the main barrels (Powerball: 1.51 hits '
     'a draw against 1.40) but hardly in the one-ball barrel;\n  at about 15% plainly everywhere. In the one world of '
     '"hot numbers" tried it gained nothing material, as\n  intended (not a proof that no static bias could show). '
     'These describe the settings and lengths tried, no more.')
swap('- **What I ask of you** (after the reviewer\'s review): ratify with the six differences of section 0A.',
     '- **Ratified** (RAT-180) with the six differences of section 0A.')

# E74-C02: the relationship to E_1, the correlations
swap('kernel (to within about one unit), and the piles are what that smoothing leaves. A method of frequencies (E_1)\n'
     '  or a linear field on the ring (E_73) reads the smooth part; this reads only the remainder. On invented fair\n'
     '  draws the probe\'s correlation with the number\'s own lifetime count was +0.04, and with its recency nil.',
     'kernel (to within about one unit), and the piles are what that smoothing leaves. A method of frequencies (E_1)\n'
     '  reads the raw counts; a linear field on the ring (E_73) reads a smooth linear function of its deposits; this\n'
     '  reads only the remainder, a deterministic nonlinear function of the whole vector of lifetime counts. On\n'
     '  invented fair draws the probe\'s correlation with the number\'s own lifetime count was +0.04, and with its\n'
     '  recency nil: measurements, not independence.')
swap('- **E_1** (lifetime frequency): the piles are a function of the same lifetime counts, but of their remainder\n'
     '  after smoothing, with which frequency is uncorrelated. Not a frequency ranking.',
     '- **E_1** (lifetime frequency): the piles are a function of the same lifetime counts, but of their remainder\n'
     '  after smoothing (nearly uncorrelated with a number\'s own count on invented fair draws). Not a frequency\n'
     '  ranking.')

swap('- **Ties.** Equal probes give exactly equal scores by either route. About 55% of a barrel\'s numbers have a probe\n'
     '  of nought and tie, and the rest take about four values (section 8); the engine\'s tie rule (TIE_SHA256_V1)\n'
     '  orders each tie, as for every method with ties.',
     '- **Ties.** Equal probes give exactly equal scores by either route. On average over the invented final states\n'
     '  sampled (not at every target), about 55% of a barrel\'s numbers had a probe of nought, and a barrel showed about\n'
     '  four distinct probe values, the nought class included (section 8). A probe of nought scores\n'
     '  `-E (n - 1) A / (k (n - k) W)`, which is nought only when `E = 0` or `A = 0`. The engine\'s tie rule\n'
     '  (TIE_SHA256_V1) orders each tie, as for every method with ties.')

# section 8: the tests (E74-C03), the tie paragraph (C01), the scratch's lists (C02)
swap('earlier forecasts unchanged. Either sign of strength; `E = 0`; all probes equal at the target. The refusals of\n'
     'section 7. Planted faults in each route (a wrong threshold; a neighbour missed at the join of the ring; the\n'
     'exception of 2.2 dropped; a sum taken over the wrong draw; the batch check removed) each caught by a test. The\n'
     'template\'s generic tests.',
     'earlier forecasts unchanged. Either sign of strength. The refusals of section 7. Planted faults in each route (a\n'
     'wrong threshold; a neighbour missed at the join of the ring; the exception of 2.2 dropped; a sum taken over the\n'
     'wrong draw; the batch check removed) each caught by a test. The template\'s generic tests (identity, finite\n'
     'scores, the target and view boundary, 103 and 104 earlier draws, malformed records).\n\n'
     '**And, from the reviewer\'s E74-C03:**\n\n'
     '- **The two neutral fixtures** (a ring of 5, two a draw, the minimum waived): draws {0,1}, {0,1}, {0,1}: `E = 12`,\n'
     '  `W = 24`, heights (1,1,1,0,1), every probe nought: every score exactly nought though `E` is not; and {0,1},\n'
     '  {0,1}, {0,2}, {0,1}: `E = 0`, `W = 28`, heights (2,1,2,0,1), probes (1,0,1,0,0): every score exactly nought\n'
     '  though the probes differ.\n'
     '- **The sharp bounds of `W`** on all three real barrel sizes, the minimum waived: consecutive disjoint groups of\n'
     '  k numbers until fewer than k remain, then that remainder (perhaps none) filled up to k from the lowest labels,\n'
     '  then the draw of the k lowest labels: `W = 0` until the last draw and positive with it. Powerball main 7\n'
     '  draws, `E = 1372`, `W = 9604`; the ball 22 draws, `E = 19`, `W = 19`; Oz Lotto main 8 draws, `E = 160`,\n'
     '  `W = 360` (all reproduced by Claude). And `W = 0`\n'
     '  (MethodFailed) told apart from too short a history (the public empty return).\n'
     '- **Exact ties:** equal probes give exactly equal scores, unequal probes unequal scores, by both routes.\n'
     '- **The routes at every earlier origin:** both routes\' sums equal at every prefix of an invented history, from\n'
     '  the first draw to the last, and on the same history reversed; whole draws against single grains; the batch\n'
     '  state at the end.\n'
     '- **The batch check is caught by a controlled wrong state:** a test gives route 2 a carried state that is wrong\n'
     '  (for example by replacing its stabilisation of the lifetime counts) and asserts the specific MethodFailed and\n'
     '  its conversion to ValueError in verify on an otherwise clean record; no test may pass merely through an\n'
     '  unrelated score mismatch (the lesson of E40-B01).\n'
     '- **Scores between the routes are compared for equality** in the tests; the record\'s tolerance is unchanged. The\n'
     '  sign of an exact nought is not required to match.')
swap('Where a positive strength is learned the top list is drawn from the full places and the worst list from the many\n'
     'tied at nought; where a negative one, the other way about: so one of the two lists always leans on the tie\n'
     'order, and shows less. A world of hot numbers leaves it at chance (its evidence z was nil): it is not a\n'
     'frequency method. These tables inform and never gate.',
     'Where a positive strength is learned the top list tends to come from the full places and the worst list from\n'
     'the many tied at nought; where a negative one, the other way about. Depending on the counts, the tie boundary\n'
     'and the sign, either list may hold full and non-full places, and one end often has a large tie group, which\n'
     'the tie order fills. In the hot-number world tried there was no material advantage (its evidence z was nil):\n'
     'it is not a frequency method, though no single world proves that no static bias could show. The scratch broke\n'
     'ties at random and scored lists of k numbers (one in the ball barrel); the project\'s evaluator orders ties by\n'
     'TIE_SHA256_V1 and has measures of its own. These tables describe the settings and lengths tried, inform, and\n'
     'never gate; the fair null stays valid whatever they show.')
swap('- Effects that move chances by less than about 5% are not expected to show in a record of this length; the\n'
     '  one-ball barrel sees only larger ones.\n'
     '- More than half the numbers tie at nought at every target: the tie order fills one of the two lists (above).',
     '- Sensitivity is limited at the lengths and strengths tried: about 5% was seen in the main barrels and hardly\n'
     '  in the one-ball barrel. No threshold of detection is claimed from two planted strengths.\n'
     '- About half the numbers tie at nought on average (not at every target): one end of the ranking often has a\n'
     '  large tie group, which the tie order fills (above).')
swap('About 45% of places are full and 55% of probes are\nnought; a barrel shows about four distinct probe values (3.5 in the ball barrel).',
     'Averaged over the invented final states sampled, about 45% of places\nwere full and 55% of probes nought, '
     'and a barrel showed about four distinct probe values, the nought class included\n(3.5 in the ball barrel).')
swap('**Files** (the build, on its own GO):', '**Files** (the build; GO given with RAT-180):')

import textwrap


def rewrap_paragraph_holding(text):
    global s
    lines = s.split('\n')
    at = next(i for i, line in enumerate(lines) if text in line)
    first = at
    while first > 0 and lines[first - 1].strip() and not lines[first].startswith('- ') and not (
            lines[first].startswith('**') or lines[first - 1] == ''):
        first -= 1
    last = at
    while last + 1 < len(lines) and lines[last + 1].strip() and not lines[last + 1].startswith('- '):
        last += 1
    bullet = lines[first].startswith('- ')
    body = ' '.join(line.strip() for line in lines[first:last + 1])
    if bullet:
        body = body[2:]
        wrapped = textwrap.wrap(body, 118, initial_indent='- ', subsequent_indent='  ', break_long_words=False,
                                break_on_hyphens=False)
    else:
        wrapped = textwrap.wrap(body, 120, break_long_words=False, break_on_hyphens=False)
    lines[first:last + 1] = wrapped
    s = '\n'.join(lines)


for marker in ('Averaged over the invented final states sampled', '(v0.1 authorised no code', 'lost (so a place of exactly three', 'nonlinear function of all the lifetime',
               'not a proof that no static bias'):
    rewrap_paragraph_holding(marker)

for n, line in enumerate(s.split('\n'), 1):
    if len(line) > 120:
        print('long', n, len(line))
open(OUT, 'wb').write(s.replace('\n', '\r\n').encode('ascii'))
print('written')
