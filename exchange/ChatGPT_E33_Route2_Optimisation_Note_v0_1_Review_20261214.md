# E_033 verify-route optimisation note v0.1 - PASS

14 December 2026. Review of actual note d3a0447, blob
e50fe2226cc2cb004b73e704e16768bf1dd427c4, owner choice1135.
Read current E_033 core (3724b3212db27db96d0d7d4b6b4f462a78f4c0f2),
frozen shared wave helper, engine and readout. Agree option1;
no code GO yet.

Mathematics: with G=X'X, r=X'y, c=sum(y), d=det(G), A=adj(G),
the fitted coefficients are A r/d; explained sum of squares
is r' A r/d - c*c/L = (L r' A r - c*c*d)/(L*d).
The score is row index1 (second row) of A dotted with r,
times COSINE[0]/d. Valid for both ordinary 3x3 and Nyquist 2x2.
Eligibility d!=0; exact integers throughout, positive comparison
denominators, strict greater-than in ascending step order.
No floats or approximate equality in selecting the frequency.
One Fraction for the selected score. Use arbitrary-precision
Python ints, not fixed-width integer arrays. No reuse of route1's
centred fit, coefficient or chosen step. Existing shared
regressor/grid functions unchanged, independent raw normal
equation solve retained. Runtime verifies exact published floats,
as owner accepted1125.

Independent scratch execution (Python, invented binary histories,
not the proposed project implementation): reconstructed cosine
table and verified SHA256
8f4425a979028a1030991445770e04b1d342f714e7ccbc3f2ba3f161c58ba3f0.
Generic cofactor adjugate and determinant, independent Fraction
Gauss-Jordan solve. At spans52,104,105,239,452, eight histories
each: never, always, both alternations, pattern P, and seeded
binary histories at fair marginal rates1/20,7/35,7/47.
For every eligible frequency, verified G*A=d*I, exact ESS and
cosine score agreement; all40 selected step/Fraction pairs equal.
Constant histories choose lowest eligible step; alternations
choose256 with +/-1/2. All passed. Not the forthcoming code,
native timing or a full legal-barrel test. Claude's prototype
timings are its own reported evidence.

Small clarifications, not another specification round:
1. Section3 "both barrel sizes" means ALL THREE actual barrels:
   PB main7/35, PB ball1/20, OZ main7/47. Keep at least24 legal
   invented barrels across spans/lengths, plus single-number
   pinned edge cases; include exact ties and a nonzero curved
   case. Freeze BOTH old route_two and its elimination solver
   in test code, not references to the replacement calculation.
   Keep existing tests. No production fallback or extra helper.
2. "Every stored forecast and score unchanged" means SCIENTIFIC
   content (scores, rankings, TOP/WORST, outcomes, OV-1 etc);
   configuration fingerprint, record digests and provenance
   legitimately change. Before/after DEV backup compare the
   three recalculated variants' science exactly, and confirm
   all other method science untouched, using existing comparison
   facilities where suitable or proportionate read-only check.
   No bypass of the normal fingerprint-driven recalculation.
3. Measure identical invented inputs in cloud, and native
   per-variant per-game worker-summed mean against1126.
   Distinguish calculation from elapsed job/report regeneration.
   Five-minute DEV job is estimate only. No fixed speedup gate
   beyond owner deciding whether the measured benefit warrants it.

Scope: only E_033 route2 and its local tests/comments; route1,
compute, existing helpers, engine, reporting and template
unchanged. Entry1119 satisfied, no shared-code impact assessment
needed unless scope changes. No route1 optimisation now.
No extra review cycle for these clarifications. Recommend owner
ratify note and give separate code GO, then ordinary code review
and DEV run on owner GO. No release/install authorised.

END.
