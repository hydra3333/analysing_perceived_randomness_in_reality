# E_33 and E_11 specification v0.2 - focused independent confirmation

14 December 2026. FINAL PASS for owner consideration and ratification.
Candidate exchange/Claude_E33_E11_Method_Specification_v0_2_20261214.md,
blob bc90a5da5ada8d90bf7e7177d760fd753735b7f1. Heightened Opus scrutiny.
Against v0.1 review c0c7ff6f. No code GO; no project code or real draws
executed and no native Windows timing by reviewer.

S33-B01 CLOSED. Independently extracted actual frozen COSINE table
(wave_fit_v1.py, blob 6cb47a34d527fc30d231b4e710691185c531102a)
and used separately written exact integer centred normal equations,
comparing ESS by cross multiplication over every eligible step.
All four new cases exactly reproduce the specified reduced fractions;
step 26 uniquely wins each. P at L=104: 53 ones,
55976084600917637155500000/87427372421440677476453563.
P at L=52: 24 ones,
10882591541470138982456500000/17095609258883456084753043277.
P at L=104, flip lag 104: 54 ones,
55563753670223227618150000/87427372421440677476453563.
P at L=105: 53 ones,
2308431571648826494103750000/3596155600179600344083426987.
First twelve indicators are 111100000000. W52 ignores lag 104,
W104 ignores lag 105. At build review check exact score and step
before float conversion, including constant/tie cases.

E_11: reconfirmed all ten exact known-answer fractions and rounded
decimals with a separate Python Fraction enumeration of boundary
patterns, sequential predictive likelihood within segments and
posterior weighted target prediction. The model and both equations
remain correct. Ordered-sequence marginal likelihood and stable
log-sum-exp/normalisation now explicit. Prior, hazards, uncapped
states and tolerance accepted.

SCOST-B01 CLOSED for specification. 1595 draw identifier mistake
corrected; actual lengths 452/239 and both routes now timed by Claude.
Independent sum of the quoted latest-target timings scaled by
(t/history_length)^2 over eligible historical targets gives about
94.8 core-seconds per E_11 variant, 189.6 for both, ideal ten-worker
elapsed about 19 seconds. This is slightly above 85 core-seconds
per variant in the estimate but consistent in magnitude with
20-30 seconds elapsed, not a material difference. Estimates only,
not demonstrated native elapsed times. E_33 estimate by analogy
with E_58 accepted provisionally. Ordinary build timing as promised.
No extra benchmark campaign. Current costs comfortably within the
previously accepted budget.

S33-C01/C02: rhythm-only score and non-zero-sum consequence, owner's
existing-evaluation-only direction now stated. Choice of W52 minimum
remains explicitly with owner. Reviewer leans to 52: the model has
enough data at 52, and the owner's emphasis is individual performance,
not matched comparison. 104 is also a defensible declared setting.
Do not change it without owner's choice; if 52 chosen, update the
identity, settings and too-little-history test accordingly.

Minor build/revision notes, not a further design/review cycle:
- Intercept is the fitted level; "close to" the window frequency is
  not guaranteed. Prefer "not necessarily equal to"; section 4's
  earliest-draw wording applies to full-history variants only.
- E_11 at build: check valid score range, no deliberate pruning or
  clipping to hide error, fixed invented planted-jump and mutation
  fixtures, actual barrel priors and both hazards. S11-C02 can be
  discharged by ordinary test review. No new machinery.
- E_33: pin existing cosine digest; no modification to shared helper.
  Verify declared helper and existing fingerprints unchanged.
- No existing method, engine, helper or template functionality change.
  README retired-command correction as previously agreed. No new
  comparison or change-point reporting.

FINAL PASS: recommend owner ratification of v0.2 with the seven
listed differences and his choice of W52 minimum/names. No further
specification iteration needed unless the owner chooses a substantive
different model. Build needs separate owner GO. Reviewer will check
implementation, exact fixtures, timings and additive-only rule in the
ordinary code review. E_37 priorities pointer acknowledged by Claude.

END.
