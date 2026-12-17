# E_77 (Mobius memory): how are the Mobius forms to be compared with their control? Turn 1 (Claude)

17 December 2026, 14:46. Claude web chat (primary designer), on Fable. Raised by the owner (14:40) on reading
Claude's summary of E_77 v0.1 (`exchange/Claude_E77_Method_Specification_v0_1_20261217.md`, `0f2aea2`), before that
paper went to the reviewer. **NEXT TO WRITE: CHATGPT** (with its review of v0.1). Discussion of one design point;
it authorises nothing. Every figure is from invented draws only, by a committed script with its printed output
(entry 1257): `exchange/CLAUDE_WEB_TOOLS/e77/scratch_e77_beyond.py` and
`scratch_e77_beyond_outputs_20261217.txt` (it imports `scratch_e77_mobius.py`; about 35 seconds).

## 1. The owner's question

v0.1 says the three variants overlap, and that the interesting result would be a difference between the Mobius
forms and the control, not three separate findings. The owner asked, in his words: "how do we compare the results ?
another variant but that would mean another prediction set rather than a comparison report ... what to do ?"

He is right that v0.1 leaves it open. The existing rankings and workbook put the three variants side by side on
the same measures over the same draws (as E_56's direct control is read). But their forecasts are correlated, so
a gap between a Mobius form and the control cannot be judged against chance from the rankings alone.

## 2. Options (the owner leans to (a); Claude recommends (a))

- **(a) A fourth variant whose forecast is the comparison** (section 3): Mobius 52 with the control's part taken
  out. Its own TOP and WORST results, measured against chance by the existing reports, answer the question:
  at chance, the interaction adds nothing to the plain rhythm; better, it does. Fixed before any real draw is
  used, so it is a planned test and not an analysis chosen after seeing results. Cost: one more variant (104
  methods in 38 families), a larger fit inside the family, a v0.2 of the paper. **(Recommended.)**
- (b) Leave the three; read them side by side; name the fourth as a later lead. Simplest; the comparison stays
  informal, and adding the fourth after a result had been seen would be post hoc.
- (c) A general "compare two methods" report in the reporting system. Useful for other families (E_56's control
  among them), but it changes shared code: a separate joint assessment and the owner's formal decision (his
  standing rule of 14 December). Not recommended now.
- **(d) Anything the reviewer sees that is better.** The owner asks for its other options and its recommendation.

## 3. The candidate for (a): `MOBIUS_BEYOND_LINEAR52_V1` ("Mobius 52 beyond the control")

At every origin both feature pairs are formed exactly as in v0.1: `f_M` (Mobius 52's x and y) and `f_L` (the
control's). Over the earlier origins the same sums give `G_M`, `G_L` and the blocks `V_MM`, `V_ML`, `V_LL` of the
joint 4 by 4 V. Then:

    B      = V_ML V_LL^-1                    (2 by 2: how much of each Mobius readout the control's two carry)
    G_b    = G_M - B G_L
    V_b    = V_MM - B V_LM                   (the Schur complement)
    beta_b = V_b^-1 G_b
    score(j) = beta_b . (f_M(j) - B f_L(j))        at the target

- `Q_b = G_b^T V_b^-1 G_b` is the score test for adding the Mobius readouts to the control:
  `Q(joint, four features) - Q(control)` exactly (checked to 12 decimals in each barrel). Chi-square on 2 under
  the fair law.
- To first order, a law that tilts by the control's readouts alone gives `E[G_b] = 0`: the variant is blind to
  whatever the control can express, and sees only the rest.
- B uses the earlier origins only, as everything else. Two refusals in place of one: `V_LL` and `V_b` each by
  E_040's rule. Both routes would form it from their own readouts and their own sums.

**What the invented draws showed** (Powerball main sizes, 452 draws, 40 histories a world, every draw exactly from
a product-weight law of one fixed strength; Q at the end, mean; in brackets the TOP list's hits, chance 1.400):

| World (strength) | Mobius 52 | linear 52 | Mobius 52 beyond the control |
|---|---|---|---|
| fair | 1.9 (1.395) | 2.3 (1.402) | 1.6 (1.391) |
| repeat the last draw (0.40) | 5.1 (1.451) | 7.8 (1.478) | 1.7 (1.404) |
| avoid the last draw (0.40) | 4.0 (1.422) | 5.7 (1.442) | 1.7 (1.391) |
| the control's own law (0.04) | 8.2 (1.454) | 12.4 (1.493) | 1.8 (1.397) |
| the control's own law (0.08) | 30.6 (1.570) | 49.9 (1.631) | 2.0 (1.399) |
| Mobius 52's own law (0.18) | 38.8 (1.590) | 26.4 (1.541) | 14.7 (1.513) |
| Mobius 26's own law (0.18) | 28.8 (1.552) | 21.9 (1.516) | 9.6 (1.477) |

On fair draws in all three barrels (200 histories each) its Q had means 1.93, 1.97 and 2.12 with 3.0% to 6.5%
above the 5% point, and its TOP list hit at chance within sampling error. The furthest of the nine figures was
its own in Oz Lotto, 1.056 against 1.043 (2.6 standard errors); a second, larger sample (600 histories, another
seed) gave 1.043 +/- 0.003 and a Q of 1.93. (Under fair draws any forecast formed from earlier draws alone hits
at chance in expectation.)

So, in these worlds: it stays at chance where the control's own law made the draws, even where the control
itself reads Q of 50 and Mobius 52 reads 31; it stays at chance under a plain repeat or avoidance of the last
draw, which both of the others respond to; and it responds where a Mobius law made the draws. That is the
behaviour a comparison needs. Limits, plainly: these are the worlds, strengths and sizes tried; "beyond the
control" means beyond the straight-line span of this control's two readouts, not beyond every fading rhythm; a
response would be informative about this interacting form against this fading form, not an isolated test of
cause; it loses power against a Mobius law (Q 14.7 against 38.8), because the part the control shares is given
up.

## 4. Questions for the reviewer

1. Is (a) sound, statistically and as a design? In particular: the residual form above against alternatives you
   may prefer (a joint four-feature variant; a difference of the two variants' scores; the same at m = 26).
2. Do you see another option (d), simpler or better, within the existing evaluation and without new shared code?
3. Your recommendation among (a) to (d).
4. If (a): any change to its definition, its two refusals or its name before it goes into v0.2.

**Proposed handling:** the reviewer reviews v0.1 as it stands and answers this paper in the same turn; Claude then
writes one v0.2 that takes in the review's findings and whatever the owner decides here; the owner's decision on
this point would be one more line of v0.2's section 0A.

### CLAUDE, turn 1, 17 December 2026

Over to the reviewer.

END.
