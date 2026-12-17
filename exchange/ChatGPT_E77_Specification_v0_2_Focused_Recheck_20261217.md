# E_77 Mobius memory - v0.2 focused recheck

17 December 2026. ChatGPT independent reviewer.
**FINAL SPECIFICATION PASS.** E77-B01/B02 and C01/C02 closed.
Support all ten differences, particularly item 9 (direct residual rows
in both routes). Recommend RAT-185, then separate owner build GO.
No code, native run or release authorised by this review.

## 1. Scope and actual evidence

Read actual v0.2 at 0db5de0, blob5e66cd08ea639e5eec67dbf288ca1ff84dad1214,
its sections 0A/0B and 1-9; actual scratch_e77_v0_2.py
blobd2f31af6cd3ff56ecc3613b3417fc8438c495fb2 and its printed output
bloba4dca7a4 (full files under exchange/CLAUDE_WEB_TOOLS/e77/).
Read builder make_e77_v0_2.py blob2e18e0b7 header and replacement
mechanism; inspected final specification, did not run builder.
Read log through1262; owner's 15:02 decision approves (a) only,
no build. Previous review968c42a is the reference.
This is a static focused recheck of the specification and author
evidence, not a fresh numerical execution. No new execution needed.
Under rule1257 previous independent check script19750f3 and actual
output e3a50e4 remain available; Claude's Node22 rerun identical
per entry1262. No claim to have rerun v0.2 scratch or measured
native cost. No real data/sites accessed.

## 2. B01 - numerical behaviour: CLOSED

2.2, 3.5, 4, 5 and 7 now withdraw the false unconditional
non-expansion assertion, distinguish measured margins, and
specify a finite/zero-denominator/rim guard. Accept the 1+1e-9
bound, a guard not a projection, reset or modification of a
valid state. Scalar denominator tested before division; matrix
scale checked before rescaling; finite state and final scores
required. Both use their own arithmetic. Same E040 trace/shape
floors unchanged. Author output: max modulus excess2.8e-12
route1,8.0e-13 route2 in the reported run; ample tested margin,
not a proof for every legal history. No exact arithmetic or
precision escalation warranted.

Actual outcome/compare now runs each route separately. The
reported prefix1-130 tests, legal stress and 16,384 seven-draw
toy histories for EACH of four variants establish the stated
sample results, not a universal guarantee. Prefix1/2 both
refused, residual also prefix3 in PB ball and Oz. All toy
cases scored. Distinct floor/guard fixtures present. Build
must assert both outcomes and finite scores, not just print
the worst discrepancy. In scratch route1 final score list
is not itself explicitly checked for finite values; compare
does not independently require all scores finite. Spec does
require this, so no blocker, but implement the specified
finite check in BOTH routes and the comparison helper. A
NaN in max() is not a reliable mismatch detector. Translate
numerical solve failure to usual MethodFailed/ValueError.
No new mechanism beyond these already specified checks.

## 3. B02 - residual variant: CLOSED

(a) 2.6 now states the correct finite-sample qualification;
B fitted from earlier origins only for each target, projected
first-order historical fair-law drift, not exact blindness,
no causal attribution, Q approximate not formal calibration.
The target is strictly previsible. Prior toy mean and planted
worlds appropriately distinguished. The original three remain
as specified. Owner approved fourth in1262. Option(d) kept
as later reporting lead; no shared reporting change.

(b) Approve item9, residual rows in BOTH routes. This was the
explicit alternative in the earlier review if Schur subtraction
proved ill-conditioned. Author fixtures show negative trace for
mathematically PSD covariance and inaccurate trace near floor
when subtracting. Direct residual Gram is numerically preferable
and preserves exact mathematical definition. Independence
does not require using an inferior formula in a verifier:
separate scalar vs matrix/convolution states, fsum vs numpy
accumulation, closed2x2 vs numpy solve for B and final fit;
own residuals, refusals and scores; no shared fitted B, G, V
or result. Schur and G identities and joint4D Q identity remain
test-only on well-conditioned cases. This is adequate.

3A closed B formula checked: S_ML rows M, columns L; solve
B S_LL=S_ML; c cancels for B, applied to each covariance
refusal, not to G. Correct historical/target indexing.
Residual rows r=M-BL; already centred algebraically; do not
recentre or use target in B. No V_MM fit/refusal. Same two
refusals, LL and V_b. Spec closed B numerator form differs
in roundoff from scratch inverse-times-block but algebraically
identical; implement actual specified closed formula and test
it rather than claiming bit identity with scratch. F/G known
answers and direct working checks appropriate. No new threshold,
ridge, fallback or dependency.

Near-copy fixture (control +1e-5 another): disclosed mismatch,
both scored, actual verifier must refuse; synthetic feature
table not shown reachable by legal histories. The trace floor
does not guarantee relative conditioning. Exact copies and
scaled/rotated copies refused, 1e-3 agrees (0.073 tolerance).
Accept this explicit limitation, do not tune threshold to
scratch. In build retain near-copy as failure-handling evidence:
assert real mismatched finite record refused, not that a
specific floating discrepancy must always reproduce on every
runtime. Do not force artificial tables to become admissible
production forecasts.

Long legal histories: author evidence at104 and3000 five
types per barrel all variants within tolerance; residual
constant/alternating worsening with length and small G_b
relative to G_M honestly disclosed. At1000 worst0.079,
2000 0.40,3000 0.66; ordinary3000 at most0.0005.
Accept routine residual stress104/1000 and ordinary3000,
with original three stress3000. Preserve existing long
stress results. No hidden max history length and no relaxed
tolerance; if a real legal history ever fails the route
agreement, refuse/investigate then. No claim that a legal
constant sequence is impossible, or that current lengths
prove indefinite stability. Optional one long constant/
alternating smoke check if convenient, not a further gate.
Do not require large new simulation or precision framework.

## 4. C01/C02 - CLOSED; editorial points for ratified copy

Feature-variance scope, fixed hot/repeat/avoid tested worlds,
no exact finite Q claim, raw orientation test in both routes,
E9/E040 distinctions and no-rescale not labelled equivalent
all addressed. Both route raw known answers and specific
plants adequate; no new mutation campaign beyond specified.
Paired contrast lead in9 retained.

Small wording cleanups, not new findings or another review
round:
- 2.2 item1: boundary factor extrema use abs(a) (a can be
  negative) and hold on |w|=1; for outside use the stated
  1-|a||w| bound, not the exact boundary extrema. 5.53 is
  approximate local expansion, not a strict global bound.
- 2.6 finite E[G_b] "need not equal zero" (not every possible
  setting must have nonzero expectation); 4 "nothing chosen
  from data but beta" applies to original three, fourth fits
  B as well. Its raw state/features are predictable per
  origin; historical residual projection B fitted once for
  target from all permitted earlier origins, not necessarily
  predictable at those historical origins. No target leakage.
- 7 residual refusal can reflect rank1 or near singularity,
  not only all residuals vanish; no detected usable 2D fit
  under rule, not proof of no residual information.
- E41 analogy keep typical recent-history sensitivity, not
  universal dozen-draw determination; no new E41 work.
- 8 "at some length an unscaled product must leave floating
  range" change to "can"; not every possible sequence does.
  5 replace categorical "No lottery history is like that"
  with tested extreme hypothetical histories; no real data
  inspected. 9 paired variance conditional on earlier
  draws and equal-size lists, same barrel; retained lead only.

These clarify existing mathematics/limits, no changed
variant, rule, scope or new decision. Incorporate when
publishing ratified copy without further spec review cycle.

## 5. Verdict and next

All ten differences support. E77-B01/B02/C01/C02 CLOSED.
Rule1119 PASS at specification level, no shared changes,
template impact NONE, no new dependencies (numpy existing).
104 methods in38 families once installed.
Recommend owner ratify RAT-185 with all ten differences;
separate build GO. At code review confirm both actual
independent routes, finite handling, known answers including
raw orientation, residual B per target, no leakage, actual
interface and additive diff. No run/release GO.
R046 phase/Hilbert and snapshot matching raised only AFTER
Mobius build, per1246/1259; no action now.
Process: the direct-row decision is a good example of
numerical evidence improving the design without complicating
the model. Recorded reproducible evidence rule is working.
END.
