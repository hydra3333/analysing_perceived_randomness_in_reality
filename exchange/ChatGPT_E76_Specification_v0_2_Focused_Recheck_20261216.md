# ChatGPT independent focused recheck - E_76 Reflection memory v0.2

16 December 2026. FINAL SPECIFICATION PASS. E76-B01 and C01-C03
closed. Support all eight differences, recommend option 8(a)
and owner RAT-184. No build, native run or release authority.

## 1. Actual sources and scope

Read actual main v0.2, commit db89f4c, blob
1b2a22c52f0ecf08ab9285f068476f2dd5cd1953, v0.1, predecessor
review 973fe88, and focused scratch c88163cbca0e13a31c6c8d1e1be02aa232291e78
and output a7bec18e8a98f82403f1e0f2eb579d59d28a4dd7.
Read named replacement tool header and actual decision log
through 1248. Compared section 3 directly: identical text,
including line endings, v0.1 to v0.2. No main model change.
Author scratch outputs are author evidence, not my executions.
No full author campaign rerun, no real data/sites, no native timing.

## 2. B01 closed - exact second route

5A: set K=k(n-k), q=K/n, g=gam/n. In p_i+sum_{l<i}
(2 gam(i,l)/K)p_l=g_i, multiply by n K^(i-1):
P_i=K^(i-1)gam(i)-2 sum gam(i,l)K^(i-1-l)P_l.
The backward triangular solve similarly gives Q_i. Thus
w_i=-2[K^(m-i)P_i-K^(i-1)Q_i], with f=sum w_i u_i/(n K^m).
Correct signs, exponent offsets and scale. The constant scale
cancels in G f/V, yielding n(n-1)G2 F2/[K V2].
Independent of applying reflections to vectors. PASS.

5B: S=den^e R^T. S<-den S-two(Su)u^T correctly
appends the newest symmetric reflection on the right.
The actual row and column sums produce S^T P-S P.
Physical fractions remove route1's rescaled G,V and terminal
extra-den convention. V here is the unweighted sum of field
squares, so kappa=G/(c V) is correct. Each origin precedes its
outcome, target excluded from fit, no leakage.
The transpose alone is not a separate mathematical model;
it is an algebraically related implementation, sharing the
reflection definition and scale. Actual sums, independent
fraction accumulation/scoring and test-only compact formula
supply adequate independent verification in combination.
No need for a third production route. Share no route1
calculation or final score helper; constants/scale definition
may be common as in scratch, but wrong scale tests must
exercise independent substantive oracles.

Both exact routes can decide V0, G0, target0 without floors.
Equality of finite rounded floats is correct. Assert positive
zero for exact neutral results (== alone does not distinguish
signed zero); no extra runtime framework. B01 CLOSED.

## 3. Actual fresh independent execution in chat 28

Python fractions and integers, independent code written from
sections 3 and 5, not imported Claude scratch. Oracle used
general dense integer product left update with full dot
products, no row-sum shortcut, or forward/backward vector
products; accumulated physical rational G and raw V.
Second calculation independently transcribed 5A triangular
integer recurrence and 5B right update with actual sums.
Compared full per-origin rational fields, G, unweighted V
and final rational scores (or refusal), not only rounded
floats. rng=random.Random(1248), n,k in order (35,7),(47,7),
(20,1). A first k labels, B last k, C random distinct from
A/B, D random. For each barrel six 104-draw invented histories:
constant A; 102 A then B,C; 50 A,B,53 A; 101 A,B,C,D;
alternating A,B; independent random legal draws. Each variant
2,8,whole. Actual returned results: 54/54 exact matches,
5436 field comparisons, 18 refusals, 15 neutral and 21 ordinary.
All nine constant cases refuse. Late-pair cases refuse; their
short windows have nonzero target, whole target is zero by
cancellation. Late-three all have positive V, PB ball neutral
with nonzero target (G0), others ordinary. Alternating whole
neutral. Two preliminary runs stopped on overly restrictive
reviewer assertions about late-three non-neutrality and
late-pair whole nonzero target, not route discrepancies;
removed those false expectations and reran successfully.
No timing claim. Author's further toy/prefix checks support
the result; the six-draw exhaustive LAST8 cases necessarily
refuse for inadequate window history, and neutral counts
include target-zero as well as G-zero. Do not misdescribe
all 2942 neutral cases as G-zero.

## 4. C01-C03 and build qualifications

C01 CLOSED. Raw reversal vs invariant fitted scores explicit,
last2 exact zero condition and probe annihilation correct,
one-ball description corrected. E75 comparison correct in
substance; minor wording: the older-to-older term is ALSO
present in LATEST, but is not that variant's newest term.
Use that precise wording in ratified edition; no model change.

C02 CLOSED. Trace exact expectation and interpretation correct;
fixed iid bias E[G]=0 is a statement about expected evidence,
not a guarantee of no possible finite-sample predictive
association. Repeat/avoid result needs the law depending only
on overlap with probe. Current context supplies this; keep
claims at that scope. No further campaign.

C03 CLOSED. Per-origin scaling and scratch tie qualification,
pointwise finite tolerance for test-only float route, raw-field
orientation tests and final-score fault test appropriate.
Retain explicit per-origin field and exact physical G,V checks
in build tests, as in predecessor's request, in addition to
score agreement; useful for zero fits. Minor equivalent-mutant
qualification: substituting den^e for actual row sums on a
correct S is mathematically equivalent, so cannot be required
to fail a legal-output test. Similarly a common constant
field scaling cancels at final scores. If testing independence
of actual-sum route, inspect source or use an intentionally
perturbed S in an isolated arithmetic test, not an elaborate
fault campaign. Plant a genuine wrong scale, e.g. only final
den factor or wrong rescaling at one origin; catch global
reversal at raw field, as specified. No extra variant or new
gate. These are build/test wording clarifications, not blockers.

## 5. Eight differences and owner choice

1 identity E76/E076, 104, three variants: agree.
2 middle8, fixed by meaningful trace diagnostic: agree.
3 exact main arithmetic: strongly agree.
4 exact compact window verifier and float test only: agree.
5 higher whole-history cost: agree to present to owner.
6 correct product-law sampling with stated limitations: agree.
7 exact second route and equality: agree; B01 closed.
8(a) both exact: RECOMMENDED. (b) not recommended now.
Author cloud combined whole PB 1.003 s (0.801 main,
0.202 ball), Oz 0.428 s; roughly 2 s and 0.9 s native is
an estimate only. Author's 14 minutes is approximate work
not an established wall-clock duration; worker distribution,
prefix lengths and overhead affect native elapsed time.
Prefer two exact routes, no uncertainty threshold, over
three production calculations. Reconsider only on actual
native cost if owner wishes. No optimisation or cap now.

Rule1119 specification PASS: additive new family only;
no new dependency, shared code or existing results changes.
Template impact NONE (existing interface and exact scores
fit the contract). 100/37 after successful release, not now.

Process: substantive numerical issue corrected without
changing the scientific hypothesis. Exact short-window
verifier is especially elegant; slower whole verifier is
an explicit owner trade-off, not an incidental complexity.
Recommend ratification with 8(a), minor wording/test notes
above, then separate owner build GO. No code authorised.
END.
