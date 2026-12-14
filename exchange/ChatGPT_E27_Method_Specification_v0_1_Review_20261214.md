# E27 specification v0.1 - PASS subject to v0.2 pins/clarifications

14 December 2026. Actual draft1c15d96 blob
a49f17ec78360660a8a4fdac6c6c23e721d898e7, entry1158.
No material scientific or algorithmic objection. No build GO.
Reviewed actual full text, earlier E045/E022 cores and R2.
Recommend retain both proposed variants, min52, all history.

Base: D2..DT is correct, the common eligible successor
population; D1 is not an eligible successor. Counts c_num,
b_num give exact score ((T-1)*c_num - m*b_num)/(m*(T-1)).
Each legal draw has k numbers so exact fractions sum zero,
not necessarily the rounded stored floats. Empirical uplift
is a conditional ranking heuristic, not a probability, causal
claim, or guarantee of unbiased per-number estimates under a
fair null. DT is allowed as successor of D_(T-1), not its own
candidate. That endpoint overlap is legal N-1; no target leak.
The null can yield nonzero scores through sampling variation
and dependence on the latest observed draw. Existing research
evaluation, not a new reporting or null-test project, determines
whether this predicts anything.

Theta: include all ties, K-th order statistic counted with
repetition, equal votes, no recency preference. Theta=0 implies
all candidates and zero scores, but all can be selected even
at positive theta (e.g. every earlier draw equals DT). Clarify
the implication, not equivalence, in section3; also equal
nontrivial conditional/base frequencies may yield zero.
K is minimum neighbourhood size, not exact number of neighbours.

Actual independent seeded JS simulation (40,000 trials each,
seed271214, overlap probabilities hypergeometric, independent
fair sets conditional on latest set, no real draw data). This
simulates neighbour selection only, not predictive performance.
Rows n/k/T: median m(K3), median m(K12), fraction identical
neighbour sets (same theta), all candidates K3/K12:
35/7/52: 6,22,5.24%,0/0;
35/7/452: 8,54,13.13%,0/0;
47/7/52: 6,16,30.53%,0/0;
47/7/239: 12,16,56.15%,0/0;
20/1/52: 51,51,52.39%,52.39%/100% (rounded);
20/1/452: 22,22,99.51%,0%/0.49%.
Zero observed in simulations not proof impossible.
PB single-ball exact structure: count r of earlier DT-ball
hits, if r>=12 both select same r, if r<3 both all, otherwise
K3 selects r and K12 all. At minimum K12 usually gives zero;
at current full length variants almost always identical, mostly
nonzero conditional uplift. Main-barrel variants often distinct,
especially PB main; OZ may often coincide. Retain K3/12 as
reasonable a priori local/broader hypotheses. No arbitrary
tie break, no further settings or real-data tuning. Explain
overlap; do not count variants as independent evidence.
E045 compares whole sets across2/3 lags with similarity
weights; E027 one lag equal votes and empirical baseline.
E022 lag1 single-ball related, but E022 excludes self-trigger
and uses shrinkage, E027 includes all numbers and no shrinkage.
No existing shared changes.

Route2 independent enough: binary int64 indicator rows,
X[:-1] @ X[-1] gives overlap, histogram downward, mask
aligned with X[1:] (NOT X[:-1]), independent counts, exact
Fraction numerator/denominator at end; cast NumPy integers
to Python int before arithmetic/Fraction, no intermediate
float. Route1 sets/sort/loops. Exact stored float equality,
explicit finite float type and length, all numbers/barrels,
no probability, local MethodFailed->ValueError as precedent.
Both independently calculate theta and masks. No new dependency.
Cost low; sorting O(T log T), matrix O(T*n) for fixed barrel;
"one pass" informal not strict asymptotic claim. No native
timings asserted.

Toy A/B independently checked by hand, correct. Additional
actual independent JS integer-count integration pins at public
minimum52, all actual barrel profiles, both K:
t in {1,5,11,19,52} draw A; t in {2,3,6,7,12,13,20,21}
draw B; all others draw C. Main A={1..7}, B={1,8..13},
C={14..20}, legal in 35 and47. D2..D52 contains4 A,8 B,39 C.
K3 theta7,m4, all four successors B: number1=13/17,
2..7=-4/51,8..13=43/51,14..20=-13/17,others0.
K12 theta1,m12,8 B and4 C successors: number1=22/51,
2..7=-4/51,8..13=26/51,14..20=-22/51,others0.
PB ball A={3},B={5},C={7}, same t pattern.
K3 theta1,m4, x3=-4/51,x5=43/51,x7=-13/17,others0.
K12 theta0,m51, all zero. Include exact rational pins and
explicit min51/52 for both variants/games, legal fixed-cardinality
seeded histories, all-same positive-theta zero, repeated latest
and adjacent successor, no future leakage, tie rule, baseline
D2..DT, exact score refusal. Pins below min core valid; public
interface must enforce52. Tests not a new large campaign.
No need to adopt these exact integration examples if Claude
has equally discriminating independent pins.

Six differences accepted subject to clear disclosure of actual
neighbour size/variant coincidence, exact-fraction sum vs float,
theta implication. v0.2 add pins and minor clarifications.
Scientific design PASS, no substantive redesign. Focused check
then owner ratification and separate coding GO. No new
research or release authority. Standing rule1119 PASS.
Scratch simulation and pin counts above actually executed in
JS, not native project implementation or full suite. No
real draws fetched. No other code or documents altered.

END.
