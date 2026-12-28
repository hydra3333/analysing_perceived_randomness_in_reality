# R-061: one landscape, several ways to use it (joint turn 8, Claude)

29 December 2026. For the project owner and the reviewer, on the reviewer's turn 7 (`9c935b0a`), its addendum
(`d9d4ebd1`) and the owner's words of entries 1553 and 1555. For discussion. **No real draw was looked at for this.**
The figures are from a small trial on ten fair invented histories a game, three minutes in the cloud:
`exchange/CLAUDE_WEB_TOOLS/av_r061/` (`prove_small.py`, `where_the_low_points_are.py`, and their outputs). They show
how the ideas behave, not whether they forecast.

## 1. Same idea or separate? One landscape

The owner asked, and left it to me. **One landscape, consolidated.** His shaded circles (26 December), his bending
surface or lens (05:46), circles as a density with sizes that adjust (05:52), and his fading gravity wells are the
same object: past draws each leave a round mark, marks fade, marks add up. Upwards it is a hill map, downwards a sheet
with dents. The reviewer's dent, exp(-d^2 / 2s^2), is one of his circles with a smoother shade.

What differs is how the landscape is USED, and there the reviewer is right to keep things apart:

| Use | In plain words | What is new in it |
| :-- | :-- | :-- |
| Read the height | choose the seven deepest places | little: a heat map; MATRIX_A's HEAT was near it |
| One push | tilt a finished arrow once, by the slope at its end | a weak first step of the next one |
| Roll a ball | the slope pushes all the way along, and speed is kept | **new here** |
| Stretch the board | near and far themselves change, and so the pairings | new; a separate question; kept for later |

His circles also have a second job: a circle round where an arrow LANDS, narrow where its steps agree and wide where
they scatter. That is a different circle (doubt about a forecast, not a mark left by a draw). Kept, for later.

## 2. The rolling ball: my own assessment

**I would put it before the one push.** The trial, Powerball 7x5 (Oz Lotto 7x7 much the same), in numbers of the seven:

| | Same as LAST | Same as the flat arrow | Changes the flat seven | Of what it puts in, from the last draw |
| :-- | --: | --: | --: | --: |
| The flat arrow (DIST, 3 arrows) | 4.6 | 7.0 | | |
| One push (turn 7's setting) | 4.8 | 6.6 | in 35% | 66% |
| Balls from the last draw, strength 1 | 4.6 | 6.9 | in 13% | 55% |
| ... strength 4 | 4.7 | 5.8 | in 76% | 47% |
| ... strength 16 | 3.7 | 3.8 | nearly always | 25% |
| ... strength 64 | 3.2 | 3.2 | nearly always | 19% |
| ... pushed away, strength 4 | 3.2 | 4.7 | in 95% | 15% |
| The seven deepest boxes | 3.2 | 3.0 | nearly always | 20% |
| A ball at rest in every box, strength 16 | 3.0 | 2.8 | nearly always | 19% |

(Seven drawn at random share 1.4 with any seven.)

- **The one push hardly speaks.** It moves a goal by a sixth of a box, changes one number or so in a third of forecasts,
  and two thirds of what it puts in is the last draw again. It would mostly ask R-059's question once more. The reviewer
  asked for that to be looked at first; this is the answer. With the last draw's own dents left out, 36%.
- **The ball does something of its own** once the dents are deep enough, and gently passes from the flat arrow to
  that. I had expected very deep dents to pin each ball where it starts and give LAST back. **They do not:**
  neighbouring dents run together, and only about 2 of the last draw's 7 numbers are low points of the sheet, so most
  balls roll off.
- **It is not only a heat map.** With a ball at rest in every box, let go together, the seven places where most gather
  share 4.5 of 7 with the seven deepest boxes. This start leans on no arrow and on no particular draw, and where the
  balls crowd is the owner's density again. I like it best of the starts.
- **It is steady to calculate:** halving the time step changes the seven in 0 to 1% of forecasts. **It is touchy about
  speed:** a twentieth of a box more speed changes them in 10 to 40%. So a cloud of balls is wiser than one ball, and
  "the best of ten speeds" would be a wide search.
- **When to read it:** one time unit for each draw interval, read before the next draw is known, as the reviewer says.
- **The path as a forecast:** seven balls pass over 9 to 14 boxes of 35. So paths must be judged by hits less 7m/N, as
  he says, or longer paths look clever.
- **Real curved space** (the last row of section 1) is not this. Keep it apart.

What to expect is unchanged: every one of these is made of past draws only, so in fair draws none can do better than any
other. The question is whether the real draws differ from that.

## 3. The other two proposals

**Does a moved blob go on by the same step?** Worth asking, and cheap; it is the owner's own sighting. But it is a
small sample. A fair Powerball history gives about 69 chances and 90 numbers forecast, 18 of them right by luck; to be
likely to pass a mark, about 29 would have to be right. In Oz Lotto the real draws hold 10 sightings (turn 6): perhaps
a dozen numbers and two hits by luck. **So Oz Lotto can be described and not tested,** and should not use up one of
the marks.

**A line through four places: I advise against, for a reason of arithmetic.** A straight line fitted to four places
and read one draw on is, exactly, the present place plus the average of the two OLDEST of the three arrows. The newest
arrow has no weight, nor has the second place. With five places the newest arrow counts AGAINST. (Output, part D.) So
it is not the whole path, and it leans the wrong way for a "what is happening lately" idea. If a predictor is to use
the whole path: arrows weighted by age, newest most, or the median arrow. Kept, for later.

## 4. What I suggest, in order

1. **A proving experiment on the owner's PC, first:** one page to open in his browser, like the movies, on INVENTED
   draws only. The sheet with its dents fading, balls rolling, the flat arrows beside them, then the next draw shown.
   Sliders for depth, fading, width of the circles, speed and friction; a switch for hills or dents; balls from the
   last draw or from every box. Nothing to install and nothing for the runner. He sees what each setting does, and
   settings chosen on invented draws cost nothing: they are not a look at the real ones.
2. **Then the one design paper,** with a closed list. My proposal for it: (a) blobs that go on, Powerball tested, Oz
   Lotto described; (b) the rolling ball in both games, one frozen setting, with the seven deepest boxes and LAST beside
   it to show whether ROLLING adds anything. Three comparisons, so a mark of .05/3 each.
3. **Then the scoring,** on the owner's GO. No large simulation is needed: one setting of the ball over 999 fair
   histories of both games is about 7 minutes of one cloud core from the last draw's places, and 40 from every box,
   before any speeding up; the blobs are quicker.
4. **Kept, not begun:** turning and mirroring; the stretched board; circles round where arrows land; sizes that learn;
   age-weighted and median arrows; continuing balls that carry their speed from draw to draw; paths as forecasts; other
   shapes of board; the learned board (R-050); the reviewer's candidates A, C and D. R-058 after.

## 5. Repeated looks, and other points of turn 7

- **One small table in the paper, a row for each question asked of the real draws, bad results too; a mark of .05
  divided by the number of comparisons in the batch: agreed.** It says which ideas deserve a harder look; it proves
  nothing. Proof needs a rule frozen first and draws not yet drawn. I add one thing: do not spend a mark on a question
  the sample cannot answer.
- **"About one time in eight" in my turn 6: accepted.** The four comparisons were not independent. It should read: with
  four chances, one this near is less surprising than a single one would be; one in eight is about the most it can be
  when four true "nothing there" cases are each judged at .031. Turn 6 carries a note.
- **The owner's preference for small proving experiments: agreed and recorded** (entry 1556). Section 2 was done in that
  spirit, and it changed my order of work.

**Differences from what was shown before:** from the reviewer's turn 7: the ball before the one push; no four-place
line; Oz Lotto's blobs described only; so three comparisons and not four or six. From my turn 6: the surface is no
longer third and "on the page only"; it comes first as something to look at. From the owner's words: none that I know
of; his ten speeds are kept as an idea, with the caution above.

**Asked of the reviewer:** is the ball before the push right; which start (from the last draw, or every box) should be
the one frozen; is the seven deepest boxes the right thing to lay beside it?
