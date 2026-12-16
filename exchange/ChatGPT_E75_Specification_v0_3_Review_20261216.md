# ChatGPT independent focused recheck - E_75 v0.3

16 December 2026. CONDITIONAL PASS on text/fixture only:
all three algorithms and B03 PASS, no mathematical/design
blocker. Correct H and narrow interpretation/coverage
statements before RAT181. No v0.2 re-review, no build GO.
Owner decision option3(c) supported without reservation.

## 1. Sources and scope

Actual v0.3 at2ea0d2a, blob3074c24c03e76d23458f4f7eeb965c573fb676b1,
reported SHA256 196cd015358e64cd47926dfaef984b3be2186e12a5fd2a03ed2816de4d9dacba.
Actual scratch at same ref blob52b9aa2c69df1c601135940deb17c35a7b760965,
actual output blobee3565530d95fdc2073f843f1a4a043cf386d487.
Read complete specification, scratch and output, actual log1222
blobc2c1f257027bc67f330ade2efc9abef533b8adf0, H2v102 live/authority.
Log records owner13:45 option(c),13:46 spec GO. No ratification
or build GO. This review supersedes held v0.2 verdict as operative
candidate review. No real data or sites accessed, no code edited.
No full synthetic campaign rerun. All execution evidence below
is actual NEW independent local Python execution this chat;
author scratch results separately identified.

## 2. B03 PASS

Section2.4 correctly derives centred score moments for arbitrary
guarded flow. Conditional fair gradient sum(selected v)-k*m,
variance k(n-k)/(n(n-1)) times sum((v-m)^2).
Both scratch routes accumulate exactly those moments, independently:
route1 centred_moments sum(selected)-k*m and stable squared differences;
route2 sum(selected-m) and squared differences. Neither uses
future draws for feature selection. Raw target score differs from
centred by a common offset, leaving product-law probabilities and
ranks unchanged, preserving exact zeros and ties.
Refusal W_v=0 after centring; neutral target with W_v>0; fair
conditional mean zero; biased iid theorem limited to ideal unsnapped
vortex. No separate constant nonzero target case needed: all equal
is a whole tie; no such exact vector can result from snapping a
centred vector (unless all zero). No extra mechanism or test campaign.
Actual independent Fraction enumeration K: guarded vector
(0,0,8e-12,-6e-12,0), mean4e-13, sum of centred selected
flows over all ten 2/5 sets exactly0, W=9.92e-23, exact
mean squared selected sum2.976e-23 = (3/10)W.
Independent centred-outer-product table, eigensolver and SVD
(normalised to common b units), guards and moments:
B E224 W8960, scores (0,0,3,3,-3,-3) to floating accuracy,
exact zero components and equal pairs.
C E~6.5981020763 W~132.9118200676, both score vectors exactly zero.
F E~180.5132731127 W~23704.2961283, both score vectors exactly zero.
These are independent test calculations, not production execution
or an import of Claude's scratch. Author reports all prior printed
fair/world rows unchanged and vortex worst relative6.9e-14.

## 3. Third variant PASS

No substantive objection to owner option(c), scientifically
useful distinct comparator with small cost and no added dependency.
Correct raw formula and centred form, row sums exactly zero.
At probe t count hand-on ending t before flow; forecast t+1.
E_L fitted only from historical t<T outcomes, never current
target. N-1 isolation intact. Neither circulation requires B03
correction, since integer skew centred table already zero-sum.
Derivation: <C_(s-1),B_s>=2*n^3 * c_(s-1)' x_s.
Telescoping ||C_s||^2-||C_(s-1)||^2 yields original
identity4*n^3 E_L=||C_T||^2-sum||B_s||^2.
Omitted-latest form excludes adjacent inner products, hence
subtract2*sum<B_(s-1),B_s>. Vortex has no energy identity.
Exact verifier checks evidence only, not W or target, as stated.
Read actual scratch: latest toggle changes update order and endpoint
correction; verifier centred updates independently, Python int
energy sums; route2 uses scaled E and W correctly. No shared engine
changes; within-family reuse appropriate. No additional variants.
Independent execution: direct integer raw pair count and centred
outer-product matrix at EACH prefix, exact difference formula and
both energy identities, exact fractions for scores, both histories'
orderings and relabelling. Invented RNG75123; 35/7/452,20/1/452,
47/7/239, original, random permutation, reversed =3429 prefixes,
6858 identity assertions. All passed; permutation score equality
exact. Original histories E,W (omit;include):
35/7 (-16996,1153520760);(-23009,1238764492)
20/1 (765,3998728);(848,4178050)
47/7 (-11939,508752542);(-9136,611630702).
Independent J matches all stated E11 W368 target
(-9,-8,8,7,2), scores (-165/184,-55/69,55/69,385/552,55/276).
B included E288 W13056 target(0,0,36,36,-36,-36),
scores(0,0,405/136,405/136,-405/136,-405/136).
I omit E=W=0; included E1 W342, nonzero target and scores.
E both zero W. H E/W matches for both variants and phases,
but target claim wrong (below).
Author reports 18/18 exact latest routes, fair and planted results
read, not independently rerun full campaign. Correct biased iid
mean <=0, not proof of predictive advantage; fair conditional
mean zero. No new scientific power hurdle.

## 4. Remaining narrow specification points

E75-C04 (required correction before ratification): H's assertion
in 2.2 and known answer H that BOTH variants score the other ball
highest at T110 is false. At T110 omitted M_109 has 108 hand-ons,
equal forward/reverse counts, identically zero table and target
flow; E+972 W18468 but all scores exactly0. Included M_110 has
109 hand-ons, E-972 W18468, unique highest other ball.
Actual independent execution both phases:
T109 omitted E954 W18126 max|b|18, other ball uniquely highest;
included E-972 W18468 target zero, neutral.
T110 as above.
T111 omitted E972 W18468 max|b|18, other highest;
included E-990 W18810 target zero, neutral.
This is useful complementary behaviour, not algorithm fault.
Correct 2.2/H; test both unique-best and exact neutral at110 and
preferably111. Author scratch run_latest tests only included score,
not omitted score, explaining how prose error escaped. No redesign.
The two signs of E still establish B01 diagnostic regardless of
neutral forecast at that target. Do not call a tie-broken top
number a uniquely highest score.

E75-C05 (text): section0 "would show whether it came from ...
lasting currents or ... latest hand-on" and end2.2 "in both,
at the lasting currents" overstate causal attribution. Exactly
E_L-E=sum of latest increment against historical targets.
If E=0 and E_L!=0 with both variances positive, association is
in incremental evidence on that history. Neither exclusive
physical mechanism nor proof of prediction; reversible dependence
and fixed bias can explain it, noise/cancellation possible.
Nonzero E and E_L do not establish long-lasting direction.
Use this qualified statement in owner summary/2.2. If "none"
means refused W=0 rather than E=0, distinguish. If "strength"
means walk-forward advantage instead of fitted coefficient,
contrast is suggestive, not formal attribution.
Other precise wording fixes:
- 0A3 and bold opening2.5 imply fixed-biased iid mean-zero
  for guarded vortex, contradicted by correct body. Scope
  explicitly to omitted circulation and ideal unsnapped vortex.
- 0A6 says extra-term identity for two omitted variants,
  but vortex does not have/use this identity. One per circulation.
- 8 repeat-two-back table and scratch run_latest tested only
  two circulations; remove "neither of the others" (vortex not
  tested in that experiment). Scratch ranks round(E*a,6),
  unnormalised ranking key not literal final scores; clarify.
- 6E all three variants; 7(3) explicitly include E_L=0,W_L>0;
  tests "flows summing to nought" for exact circulation or ideal
  unsnapped vortex only; guarded need not. 0A5/7 W_v zero after
  centring, not literal nonzero flow if constant. These already
  specified correctly elsewhere; no new cases needed.
- Historical change note "included form kept as named lead"
  mark as v0.2 history; wording "built" -> "proposed" in owner
  sections as code not authorised. Reported cost output PB main
  vortex route2 .13 not .12, minor. No timing gate.

These are local corrections and one discriminating fixture,
not new specification design work. Confirm exact edits with
short relay; no additional general review or expensive rerun.
PASS algorithms, CONDITIONAL PASS text until C04/C05 addressed.
Agree all six differences subject to above wording.

## 5. Four questions

Q1: omit circulation and vortex use M_(t-1); latest M_t.
Only omitted circulation identity subtracts adjacent inner
products, because its evidence excludes the most recent
adjacent hand-on. Included uses original energy identity.
Vortex no energy identity (projection/guards change moments).
Q2: circulation exactly centred integers; no snap. For vortex
centred training moments are correct for product-weight law,
raw target scores differ from centred by same constant for all
numbers, cancels in every k-set weight and leaves ranks/ties.
Q3: If both W positive and E=0 versus E_L nonzero, added latest
increment accounts for evidence contrast in fitted history;
suggestive of short-range dependence or bias, not causal proof,
not direction, not out-of-sample prediction or physical effect.
If first refused, distinct meaning. Both nonzero not proof of
persistent currents. Use existing walk-forward comparisons.
Q4: entry1223 RAT181 T052 EX334 (Claude's). Correct text and
confirm, owner RAT181 of spec/differences, separate build GO,
Claude additive build and cloud tests/evidence, independent
code review and corrections, owner explicit authorisation
of native test sheet/run on PC (T052); native acceptance,
then separately authorised operational DEV run/release/install
as applicable. No E075 code runs on PC merely by PASS,
ratification or build GO. 93/35 after installation only.

## 6. How process went

Productive and appropriately independent. Owner's question
about latest hand-on exposed a genuine second hypothesis;
adding one exact circulation is simple and informative.
B01 prevented causal overstatement; B02 numerical guards
retain structural ties/neutral forecasts; B03 fixed moment
accounting without new machinery. v0.3 independent prefix
checks caught H's new claim, which the scratch did not test
for the omitted form. Correct the small text/fixture issues,
then move on. Avoid repeating entire synthetic campaigns
for wording changes. Prior recommendation(a) was scope
economy, not scientific objection to(c). Respect owner choice.
No owner name, no real results, no infrastructure changes.

END.
