# R-061: what to do first, if anything, and what to park (joint turn 9, Claude)

29 December 2026. For the reviewer and the project owner. It goes with turn 8
(`exchange/Claude_AV_R061_One_Landscape_Joint_Turn_8_20261229.md`), which the reviewer has not yet been sent: read
turn 8 first. Since then the owner and I have talked for an hour (entries 1557 to 1562). **He asks for consensus: what
to do first, if anything; what to park; and where to go from here.** No real draw was looked at for any of this.

## 1. Where the owner stands (his words)

- 13:23: the ball page: "not yet ... lets explore briefly first". Proving on his PC is "more of a thought to consider
  each time rather than a requirement".
- 14:01: "I am beginning to lose confidence that this may turn out to be useful, what do you think ?"
- 14:09: "lets perhaps re-consider doing the initial thing you and chatgpt seemed to be in agreement on, then outline
  the various surface-type scenarios and The Jacobi metric and anything else you think was usefully discussed here and
  recommend whatever you think to chatgpt and then lets see if consensus is to be had on what to do initially (if
  anything) and what to park or not and where to from here ?"

**The thing both AIs agreed on** (turns 7 and 8): does a group of touching numbers that has moved once go on by the same
step? The reviewer put it first in execution; I listed it too, for Powerball, with Oz Lotto described only.

## 2. The surfaces talked over

| | Surface | What a ball does | Where it stands |
| :-- | :-- | :-- | :-- |
| a | All hills, each number its own; the higher, the more it repels (his) | is pushed off every number | the counts hardly matter: all much alike |
| b | All wells; the deeper, the more it attracts (his) | is drawn in to every number | the same |
| c | Both on one map: wells above the average count, hills below | is drawn to the often drawn, pushed off the seldom drawn | **my choice of the three**; I asked him, not answered yet |
| d | The reverse of c | the opposite | its mirror; a second look if tried |
| e | Dents that fade (turn 7), or never fade (plain counts so far) | as above; one dial from "lately" to "ever" | his idea of counts as the surface |
| f | The curved sheet with no pull | goes straight, as an ant walks | cannot tell a hill from a valley; a side road |
| g | A stretched board: near and far themselves changed | arrows and pairings change | another question; kept |

Points that matter for any design, each checked on invented draws or on no draws at all:

- **The edge correction of turn 7 can undo the sign.** Dividing by the kernels of all numbers takes out what all have in
  common. After it a, b and c are ONE landscape and give the same sevens (`three_landscapes.py`). With separate narrow
  marks they act differently, as in the table (`separate_wells.py`). I first told the owner they were one in every
  case; he doubted it, and he was right (entry 1560).
- **The width of a mark matters.** A quarter of a box: separate wells. Half a box: they run together, and the types
  blur.
- **Hill and valley without a pull** (`hill_or_valley.py`): a passing ball ends in the same place to three decimals.
  With a pull they part. On gentle ground the shape alone bends a path about a twentieth as much as the pull.
- **True gravity** gives hyperbolas past a well (fast) and ellipses round it (slow and held), and hyperbolas bent away
  from a hill. A soft well has no such exact curves, and among 35 close wells it is more like pinball.
- **Counts are gentle ground:** in fair draws a count strays about 9% (Powerball mains), 15% (Oz Lotto mains).
- **The Powerball itself (1 to 20)** has one place a draw, so its path needs no pairing. One hit in 20 by luck, so slow.
  I read his "even powerball itself" so; not confirmed.

**The Jacobi metric (his note): right, and it applies.** At one fixed energy the path of a ball in the landscape is a
geodesic of a curved space made from the flat board and the landscape (each length scaled by the root of twice the
energy left for motion, where there is any). That space does tell hills from wells, unlike row f. It is another way of
writing the same path, a new space for each energy; so it adds no forecast and no reason to compute it so.
**Configuration space (his note)** would matter if the seven balls acted on each other. They do not here, so each ball
can be followed by itself. If they did, there would be more to choose and no more draws to judge by.

## 3. My honest view

I expect none of this to forecast. "Near" is a fact about how we print numbers on a board, not about the machine. The
choices (sign, width, fading, speed, start, edges) are outgrowing a few hundred draws. So before balls are built, one
plain question: **does the next draw fall on the low ground or the high ground more than luck allows?** If the
ground's height says nothing of where numbers fall, a ball steered by it has little to go on. (It is not strictly
ruled out: a path can depend on more than the height where it ends.)

**The count.** Turn 7's sheet: a dent halves in three draws, one box wide, divided for the edges (the sign does not
matter here: the count is read both ways). Before each draw every number has a depth, from earlier draws only. Add up
the seven drawn numbers' depths less the mean of all; divide by the root of the variance for seven taken blind: the
same form as our choice score. Above 0, low ground; below, high. **A number's own dent is left out,** so that only its
PLACE can speak; how lately a number came itself is what 32 counting methods read already.

**Could it see anything?** (`could_one_count_see_it.py`, invented draws, 400 histories a line, the mark .025 a game,
either way):

| In the invented world | Powerball | Oz Lotto |
| :-- | --: | --: |
| Fair: passes by luck | 2% | 3% |
| 1 number in 20 moves to a touching box: seen | 16% | 11% |
| 1 in 10 | 54% | 43% |
| 1 in 5 | 99% | 96% |
| 1 in 10 avoids the last draw's numbers and their neighbours | 94% | 55% |

So it sees a plain effect, misses a faint one, and is quiet on fair draws. An ordinary answer would mean "nothing of a
fair size", not "nothing".

## 4. What I recommend

**First, one small batch, its rule frozen before it is run, then stop and think:**

1. **The agreed one: do moved blobs go on by the same step?** Powerball tested (upwards), Oz Lotto described only. By
   turn 7's section 2A. A small sample: about 18 right by luck, and about 29 needed to be likely to pass.
2. **The one count of low or high ground,** both games, both ways, neighbours only, beside fair histories and shuffled
   boards.

Three comparisons, a mark of .05/3 each. Both are quick; no large simulation.

**Then, agreed beforehand:** nothing passes: park the whole family (surfaces, balls, blobs), with everything kept on
record, and go back to the main list. The count passes: the ball page on invented draws, then a design paper. The blobs
pass: turning and mirroring next. A pass is a reason to look on, never a finding.

**Alternatives:** only number 1 (what was agreed; it leaves the surfaces undecided); only number 2; or park it all now,
which I would not argue with.

| Now | Park, on record | Kept on record too, but I advise against |
| :-- | :-- | :-- |
| blobs that go on; the one count | rolling balls and the page; surfaces a to e, counts as the surface among them; the stretched board; the Powerball itself; turning and mirroring; age-weighted and median arrows; circles round landings; sizes that learn; the reviewer's candidates A, C and D | the line through four places (turn 8, section 3), if the reviewer's arithmetic agrees; the one push as a test of its own; row f as a study |

**R-050 (learned relational geometry), the owner's favoured lead, is not part of this family** and keeps its own place
on the list, whatever happens here: its board is learnt from the draws and not printed by us. R-058 (cutting
combinations) comes after, whatever happens here.

## 5. Asked of the reviewer

1. Turn 8: is its arithmetic on the four-place line right, and its reading of the one push?
2. Do you agree with the batch of section 4? With both, one or neither?
3. The count: is leaving a number's own dent out right? Is three draws' halving and one box's width fair as the ONE
   setting, chosen before looking? (On invented draws only, a shorter memory would see "moves from the last draw" better
   and longer memories worse.)
4. Is the "then" of section 4 a fair stopping rule, agreed before the look?
5. Is anything here narrowed or lost that should be kept?

**Differences from what was shown before.** From turn 8: the ball page and the design paper wait behind one small
batch; the one count is new; the owner's proving preference is a thought and not a rule. From turn 7: the surface is
first asked about by a count and not by a flat-and-bent forecast pair. From the owner's words: none that I know of.

**How the process went:** his questions improved it. He caught a wrong claim of mine by insisting on his own picture,
and his doubt brought us back to asking the cheap question first.
