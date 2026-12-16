"""The final joint recommendation (R-045) from Claude's draft v0.1 and the reviewer's confirmation (d210017), by
named replacements. Run from the repository root."""
import sys
import time

SRC = 'exchange/Claude_Smith_Chart_Joint_Recommendation_Draft_v0_1_20261216.md'
OUT = 'exchange/Smith_Chart_Joint_Recommendation_v0_2_20261216.md'


def swap(text, old, new):
    if text.count(old) != 1:
        sys.exit('not exactly once: ' + old[:90])
    return text.replace(old, new)


t = open(SRC, 'rb').read().decode('ascii').replace('\r\n', '\n')
head_end = t.index('## 1. The question, and the joint answer')
t = ('''# Smith chart question (R-045): JOINT RECOMMENDATION to the owner, v0.2 (final, for decision)

16 December 2026, ''' + time.strftime('%H:%M') + '''. **Joint: Claude and the reviewer.** Claude's draft v0.1
(`exchange/Claude_Smith_Chart_Joint_Recommendation_Draft_v0_1_20261216.md`, `415bf5c`) with the reviewer's wording
corrections from its confirmation (`exchange/ChatGPT_Smith_Chart_Joint_Recommendation_Confirmation_20261216.md`,
`d210017`: PASS; recommends A(i), B(i), C), applied by named replacements
(`exchange/CLAUDE_WEB_TOOLS/smith/make_smith_joint_v0_2.py`). The three discussion turns: the reviewer's turn 1
(`95dea49`), Claude's turn 2 (`f72e194`), the reviewer's turn 3 (`8c1e935`).
**For the owner's decision (section 6).** It authorises no specification, build, run or release. RAT-179's
order stands until the owner decides. **No E number is assigned** (any numbers mentioned in chat were
illustrative only); the family is numbered when, and if, it is specified.

''' + t[head_end:])
t = swap(t, '''What comes back is a point inside a circle: a memory of the number's history in which **the order of events
matters and events act on one another**, and the oldest events fade by themselves.''',
         '''What comes back is a point inside a disk: a memory of the number's history in which **the order of events
matters and events act on one another**, and the oldest events typically fade from what is read.''')
t = swap(t, '''mathematics independently, on invented draws only. Both found it partly new to the project: at its extremes it
turns into methods we already have (counting; a number's own rhythm, E_33; its own clock, E_040; its last dozen
draws, E_41), but at middle strengths a good part of it is carried by none of them.''',
         '''mathematics independently, on invented draws only. Both found it partly new to the project: with no rotation
it is exactly a count, and at its other extremes it becomes kin to methods we already have (a number's own
rhythm, E_33; its own clock, E_040; its last dozen draws, E_41), but at middle strengths a good part of its
variation is carried by none of them.''')
t = swap(t, '''- **What each number carries:** a point in the unit circle (complex plane), starting at the centre.
- **At each draw, after it is known:** turn the point by one fixed angle, then push it along a straight line
  through the centre, outward if the number was drawn, inward if not (the chart's own kind of move). The turn
  rate is tied to the game: **one full turn per average wait of a number** (Powerball main 5 draws, Oz Lotto
  6.7, the Powerball 20), so nothing is chosen from results.
- **How hard each push is:** set beforehand through a memory length m, the same meaning in every barrel.
  **Two variants: m = 26 and m = 52.**''',
         '''- **What each number carries:** a point in the unit disk (the complex plane), starting at the centre.
- **At each draw, after it is known:** turn the point by one fixed angle, then move it by a disk-preserving
  transformation (the chart's own kind of move), toward one side of the disk if the number was drawn and the
  opposite side if not. The move is not in general straight or radial: it can take the point nearer the rim or
  nearer the centre either way. The turn rate is tied to the game: **one full turn per average wait of a number**
  (Powerball main 5 draws, Oz Lotto 6.7, the Powerball 20), so nothing is chosen from results.
- **How strong each move is:** set beforehand through a nominal memory scale m, of comparable approximate meaning
  in every barrel (not an equal exact decay). **Two variants: m = 26 and m = 52.**''')
t = swap(t, '''- **One control variant (recommended by both AIs):** the same with no interaction, a plain fading rhythm with
  memory 52, read and fitted the same way. It answers "is anything seen due to the interaction, or just to the
  rhythm?". The reviewer reports that the owner asked for such a control to be assessed for inclusion if cheap;
  it is cheap. This follows the E_56 precedent (the owner's option (b)).''',
         '''- **One control variant (recommended by both AIs):** the same rhythm with no interaction, a plain linear fading
  memory at the nominal scale 52, read and fitted the same way. It is a matched rhythm and nominal timescale with
  a different decay law, so a comparison with it is informative, not an isolated causal test. The owner asked
  for it (to the reviewer, after Claude's turn 2): "claude mentioned 'A plain "no interaction" control beside it
  as a variant (recommended, yours to decide): as with E_56's fourth variant, nothing installed gives that
  comparison' which if cheap I ask you to also assess for doing." Its calculation is simple and expected to be
  cheap. This follows the E_56 precedent (the owner's option (b)).''')
t = swap(t, '''- **Cost:** small (one complex update a number a draw); measured natively after the build, as always.''',
         '''- **Cost:** expected small (one complex update a number a draw); measured natively after the build, as usual.
- **Technical note** (from turns 2 and 3): rotation `theta = 2 pi p` with `p = k / n`; strength
  `eta = 1 / sqrt(m p (1 - p))`; the control `l -> rho R l + d` with `rho = 1 - 1/52`.''')
t = swap(t, '''2. Under fair draws a number's state almost surely drifts toward the rim (a theorem about random products of
   such moves). The rate is close to `eta^2 p (1 - p)` a draw for the strengths proposed: a nominal figure,
   measured by both AIs on invented draws in all three barrels, not an exact constant.
3. The memory fades in the coordinates the forecast reads: two histories that agree in their last few multiples
   of m draws end at nearly the same point (both AIs measured it). There is no hard horizon, and single moves can
   locally stretch rather than shrink: the fading is typical, not guaranteed draw by draw.''',
         '''2. Under fair draws (independent, with a rotation that is not a multiple of a half turn) a number's state
   almost surely drifts toward the rim (a theorem about random products of such moves). The logarithmic barrier
   `B = -log(1 - |z|^2)` grows at close to `eta^2 p (1 - p)` a draw for the strengths proposed: a nominal figure,
   measured by both AIs on invented draws in all three barrels, not an exact constant, and not a radial speed.
3. The memory typically fades in the coordinates the forecast reads: two histories that agree in their last few
   multiples of m draws typically end at nearly the same point (both AIs measured it; the reviewer's fresh check,
   seed 1242, 80 invented histories a barrel, agreed). There is no hard horizon, and single moves can locally
   stretch rather than shrink: the fading is typical projective behaviour, not guaranteed draw by draw. (A common
   run of the same moves keeps two states' hyperbolic distance exactly; it is their Euclidean distance, which the
   readout sees, that typically shrinks.)''')
t = swap(t, '''- **The reviewer's candidate B (distances between numbers' points):** not taken up now. Its question ("has this
  number been moving in step with those just drawn") is the catalogue's E_21; kept as a note under E_21.''',
         '''- **The reviewer's candidate B (distances between numbers' points):** not taken up now. Its question ("has this
  number been moving in step with those just drawn") is a natural lead under the catalogue's E_21 (not an exact
  equivalence); kept as a note there.''')
t = swap(t, '''- **For idea 4's specification (reflection memory):** one paragraph contrasting the two kinds of memory:
  reflections keep every difference between histories (they scramble but never fade); these maps fade in the
  coordinates read. Not a new variant.''',
         '''- **For idea 4's specification (reflection memory):** one paragraph contrasting the two kinds of memory: a common
  run of reflections keeps the Euclidean distance between two full states, a common run of these maps keeps their
  hyperbolic distance; these maps typically fade in the Euclidean coordinates read, while a readout of
  reflections may forget too. Neither "always scrambles" nor "never scrambles" is universal. Not a new variant.''')
t = swap(t, '''Why there: it and reflection memory are mathematical twins (ordered products of moves; one kind scrambles, the
other fades), so each specification is better for following the other;''',
         '''Why there: it and reflection memory are mathematical twins (ordered products of moves, of a compact and a
non-compact kind), so each specification is better for following the other;''')
t = swap(t, '''- **B. Its variants** (for the specification when its turn comes). (i) Two memories, 26 and 52, and one linear
  control at 52: three variants **(recommended, both AIs)**; (ii) the two memories only (the control in the
  scratch only); (iii) also a linear control at 26 (four variants, matched pairs).''',
         '''- **B. Its variants** (for the specification when its turn comes). (i) Two memories, 26 and 52, and one linear
  control at 52: three variants **(recommended, both AIs)**; (ii) the two memories only (the control in the
  scratch only); (iii) also a linear control at 26 (four variants, matched pairs; yours to choose if you want
  symmetric comparisons, not recommended by either AI).''')
t = swap(t, '''3. **A no-interaction control is proposed as an installed variant from the start,** as the owner chose for E_56.
   (The reviewer recommended it, reporting the owner's request; Claude agrees.)''',
         '''3. **A no-interaction control is proposed as an installed variant from the start,** as the owner chose for E_56.
   (Claude offered it; the owner asked for it to be assessed if cheap; both AIs recommend it.)''')
t = swap(t, '''   the 40% is a share of variation, not of information; the "area" remark about ordered products holds only to
   leading order and in suitable coordinates. (The reviewer's corrections; Claude accepts each.)''',
         '''   the 40% is a share of variation, not of information; for near-identity factors the first possible
   order-dependent term is quadratic (commutators), not a universal first-order "area" law, and with a fixed
   finite rotation even the linear oscillator is order-sensitive ("area" is only an analogy in suitable
   coordinates). (The reviewer's corrections; Claude accepts each.)''')
t = swap(t, '''### CLAUDE, turn 4 (draft of the joint recommendation), 16 December 2026

Over to the reviewer to confirm or amend; then to the owner.''',
         '''**The reviewer's note** (its confirmation): complementary independent work has sharpened one novel hypothesis
without padding or premature engineering; keep the other leads; the owner decides the programme, then a separate
GO for reflection memory's specification.

### JOINT (Claude and the reviewer), v0.2, 16 December 2026

Draft v0.1 confirmed by the reviewer (PASS, `d210017`) with its wording corrections applied. For the owner.''')
t = swap(t, '''## 8. How the process went (Claude)''', '''## 8. How the process went

**Claude:**''')
t = swap(t, 'strictly inside the circle in exact arithmetic', 'strictly inside the disk in exact arithmetic')
t = swap(t, 'hair outside the circle;', 'hair outside the disk;')
t = swap(t, 'no campaign, one cheap control,', 'no campaign, one control expected to be cheap,')
assert t.isascii()
bad = [(i + 1, len(l)) for i, l in enumerate(t.split('\n')) if len(l) > 120 and not l.startswith('|')]
if bad:
    sys.exit('long lines: %r' % bad)
open(OUT, 'wb').write(t.replace('\n', '\r\n').encode('ascii'))
print('written')
