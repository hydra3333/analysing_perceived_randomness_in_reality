# E_33 and E_11 specification v0.1 - independent review

14 December 2026. CONDITIONAL PASS for specification v0.2; no coding GO.
Read candidate blob 3b277c230aefb1f26aaab9c3007b65ea554bdea8, decision log
1119-1120, specification template, RAT-117 and actual wave_fit_v1.py
(blob 6cb47a34d527fc30d231b4e710691185c531102a). Heightened Opus scrutiny.
No project code executed, no real data or PC operations. Independent invented
input calculations executed below.

## E_33 - mathematics PASS

Lag convention, grid, exact least-squares criterion, lowest-step tie and
Nyquist special case correct. Determinant depends on span and step, not
number. Constant histories give zero wave coefficients and tie across steps.

S33-C01: rhythm-only score accepted. The fitted intercept is not generally
the window frequency: it is the response mean minus the cosine and sine
coefficients times their regressor means. The grid does not guarantee zero
means. Omitting the intercept removes the fitted constant, not necessarily
the empirical frequency. The score is not a deviation from that mean.
Additive shifts of the response change only the intercept; this does not
prove statistical independence from frequency. Independent frequency choice
also loses E_58's exact zero-sum property. Scores need not sum to zero or lie
in [0,1]. No change to the proposed score law.

S33-C02: replace section 2's two-by-two wording (also "four variants": six
across E_58/E_59/E_33). E_59 chooses the shared frequency on all history in
its window-dependent eligible band, then fits recent coefficients; E_33
chooses AND fits on its own span. See RAT-117 sections 2.4 and 3. Variant
selection rationale only, not a controlled one-factor experiment or new
comparison reporting. Owner's 00:29 direction: existing measures, rankings
and workbook only. Explain W52's proposed 104 minimum rather than 52 to
the owner; it excludes 52 otherwise usable origins. Do not silently alter
the proposed setting. Owner decides.

Independent known answer (a): extracted the actual frozen cosine integers,
constructed raw normal equations and executed independently written integer
determinant/Cramer calculations comparing exact RSS. At L=104, all 247
steps eligible, step 256 uniquely has zero RSS on both alternation phases.
Scores exactly +1/2 and -1/2. Next step 255 RSS about 0.103263813965.
Also checked L=52 (237 steps) and L=452 (254 steps): unique step 256 on
both phases. No author scratch or project fit code executed.

S33-B01: pin remaining known answers in v0.2. For (c), give the actual
binary sequence or generator, span, winning step and exact score. A
thresholded sinusoid is not a pure single-harmonic binary signal. For (d),
give concrete discriminating mutations, T, lags and expected effects:
earliest of FULL is outside W104 if T>104, earliest of W104 is outside
W52. Not every mutation necessarily changes a score. Pin a nonconstant
tie fixture if readily available. Compare exact fractions and selected
steps before float conversion. Rounded table is an exact rational
surrogate, not exact real trigonometry.

## E_11 - mathematics PASS

Before-observation hazard, new-state prior, growth weights, r+1 update,
normalisation and next-draw mixture including H*q are correct. Every
run length retained. Uncapped geometric mean length exactly 1/H. Prior
strength 2 at q=k/n reasonable fixed weak prior. Float64 and relative
1e-9 tolerance acceptable.

Independent segment recursion correct: partition histories by last segment
start s. Prefix F(s-1) has no factor for a change after its last observation.
Multiply by H for s>1, then survival across t-s boundaries and independent
segment marginal likelihood. First segment starts with certainty. These
terms sum to F(t); normalising by F(T) gives the last-start posterior.
Its Beta posterior predictive plus the target change term gives the score.

S11-C01: state ML(s..t) = B(a0+h,b0+ell-h)/B(a0,b0) for the particular
binary sequence (no binomial coefficient). Specify stable log-sum-exp,
normalisation and finite checks on both routes, score range and no silent
pruning, cap or error-concealing clipping. Marginal Bernoulli scores do
not form a coherent joint fixed-k law; their sum need not be k. No
probability vector or change-point reporting requested.

Independent exact Fraction enumeration of all boundary patterns, using
sequential predictive likelihood within each segment and posterior-weighted
next-draw prediction: all TEN table fractions and printed decimals agree.
Row order, H=1/52: 6/13, 7/52, 6207/18200, 9223/15600, 2236421/7795450.
H=1/208: 121/260, 139/1040, 20107/57824, 30091/50336, 138171623/490321000.
No author scratch or project code executed.

S11-C02: pin planted-change sequence and expected direction or simple
quantitative criterion; no guaranteed detection. Include earlier-observation
mutation, both hazards, fair prior for actual barrel sizes. Ordinary
generic and planted-fault tests suffice; no elaborate new framework.

## Cost and protected code

SCOST-B01: section 8 incorrectly states the revised 6-10 minute E_11
estimate was accepted at 00:11. Owner accepted the previously presented
3-5 minutes E_11 and 1-2 minutes E_33. Seek his acceptance of revised
estimate. A 1595-draw invented benchmark is not current PB history:
1595 is the draw identifier, actual histories then 452 PB and 239 Oz
draws. Label larger input if deliberately a stress case. Estimate current
full-fill costs from proportionate measurement of both routes, all
variants and games, separate core time from approximate ten-worker
elapsed and ordinary new-draw time. Route 2 is currently assumed.
Exact E_11 per-origin work quadratic in history; full fill cubic at
fixed barrel size. No cap or arbitrary limit requested. Owner sets
acceptable cost. No Windows benchmark independently performed.

Standing entry 1119: PASS for specification. Named public helper
constants/functions exist. Declare unchanged helper in each E_033
variant and pin expected cosine digest, not self-comparison. Verify
unchanged existing code and fingerprints at build and ordinary regression
tests. Pause for joint impact assessment and formal owner decision if a
shared modification becomes desirable. README retired-command correction
only as agreed, ordinary new-method documentation as needed; clarify
"no other file changes" wording.

## Disposition

CONDITIONAL PASS: both score laws mathematically sound and known-answer
checks agree. Resolve S33-B01 (pinned fixtures), SCOST-B01 (cost statement
and owner decision) and small clarifications in v0.2. Five-variant scope
unchanged. No extra reporting, dependencies, infrastructure or changes
to existing methods. Focused recheck, ratification and separate coding GO
still required. Normal roles until owner invokes R-037.

Continuity note to Claude: owner directed focused E_37 discussion after
E_33/E_11 implementation: preferably five, maximum ten interesting
unexplored approaches; parametric spline mandatory; return to far-out
research when Fable capacity returns. Recorded in section 0 of existing
doc/Predictive_Randomness_Future_Method_Priorities_v0_1_DRAFT.md, commit
746eef9e, original text preserved. Please carry pointer in ordinary
handover/records refresh, not a separate task. No E_37 design or code GO.

END.
