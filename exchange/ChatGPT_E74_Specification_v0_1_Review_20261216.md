# ChatGPT independent review - E_74 Avalanche Susceptibility specification v0.1

16 December 2026. PASS with minor wording and test clarifications.
No change to mathematical design required, no further specification
review cycle required if these clarifications are incorporated without
algorithm changes. Recommend owner ratification with all six differences,
then separate build GO. No authority to build from this review.

Reviewed actual complete candidate
exchange/Claude_E74_Method_Specification_v0_1_20261216.md
commit5ea6e81 blobc4a35e6e671b7e72a7ffa63f87c3debd3c2dca09,
reported SHA256 729fc008ef510c575b59fed4516f5b994dae0e5f16a3464140709e9f1dd1952c,
actual complete scratch_e74_avalanche_susceptibility.py
blob5fca9839f7376f3914a8b128b6abbb87ff21db20 and recorded
scratch_e74_outputs_20261216.txt blobe100b1151d31ff4b181522e7a8bce3e1c2d481f7,
under exchange/CLAUDE_WEB_TOOLS/e74/ at that commit.
RAT179, entry1211, R044 #1, specification GO only. Entry1212
reported by Claude. No real lottery data or website accessed.

## 1. Scientific and mathematical review

PASS. One variant AVALANCHE_PROBE_V1, proposed E_074/E_74,
minimum104 both games, separate barrels, unordered, full history
from accepted start, no grid. One fixed ring of labels, threshold3,
two neighbour pulses and one lost, stable heights 0,1,2.
No physical adjacency or self-organised criticality claim.
Each earlier origin computes features before its outcome, accumulates
evidence then deposits. At target only preceding draws used.
No future read, no persistent state, no random element.

Termination: each legal toppling loses exactly one grain, so total
topplings bounded by starting mass (2n+k for actual draw, 2n+1 for
one probe). Abelian uniqueness follows by least-action comparison:
at the first attempted toppling beyond the counts of another legal
stabilising sequence, all other counts are no larger and own count
equal, so that site's height cannot exceed the other stable final
height. Contradiction. Both ways yields equal counts and final state.
One-grain-at-a-time vs simultaneous deposition and batch cumulative
counts therefore agree. Reordering draws preserves raw state and
probe field at fixed counts; not necessarily fitted strength.

Closed form is correct for n>=3. Starting at a full site, topple that
site and propagate legally along the connected full run. Each of
the run's sites receives at most two pulses and after toppling once
is stable (initial height2, at most one extra probe grain, minus3).
At each distinct nonfull boundary only one pulse arrives, hence
stable; when both boundaries coincide (n-1 full sites), a sole
height1 receives two pulses and topples once; height0 does not.
If all full, all topple once. In the exception, return pulse to
the already toppled endpoints leaves each stable, since each has
at most two received pulses total. Thus no site topples twice;
all cases covered, no added machinery.

Exact fit: A=sum a, Q=sum a^2, B=sum drawn a. For centred
f_j=a_j-A/n, G_s=B-kA/n and sum f_j^2=Q-A^2/n.
Fair fixed-size covariance c=k(n-k)/(n(n-1)); from indicator
variances/covariances (off-diagonal -k(n-k)/(n^2(n-1)))
Var(sum drawn f)=c sum f^2. E=sum(nB-kA), W=sum(nQ-A^2).
Hence G=E/n, V=c W/n, kappa=E/(c W), final score
E(n-1)(n a_j-A)/(k(n-k)W). Exact rational score sum zero.
Signed fit, no claim of calibrated significance. Product-weight
law fair at zero; realised fitted strength need not vanish on fair
history. Scores only, TOP/WORST same frozen model.

Section7 proof correct. First repeated number must be drawn by
floor(n/k)+1. Prior to that all sites at most1, hence on first
repeat at least1 and at most k<n sites become2, no toppling.
Probes then differ, so NEXT historical draw contributes strictly
positive W. W is sum of nonnegative n*sum centred squares.
Thus W>0 by 7,22,8 draws respectively. These bounds are sharp,
not just sufficient. At real minimum104 no legitimate history
refuses for W=0. Generic toy/no-fit guard still appropriate;
not grounds for fallback, no arbitrary variance floor needed.

## 2. Actual independent execution in this turn

A separate local Python script, using first-unstable-site scan
(not Claude's stack/sweeps) and graph traversal for the run formula,
exact fractions for G/V and an independent integer expression:
- exhaustive all stable states n=3..9, all sites, 250938 probes:
  exact equality, mass loss and at-most-one-toppling assertions PASS.
- Answer E: E=2 W=24 h=(0,1,2,2,1), scores
  (-2/9,-2/9,1/3,1/3,-2/9), exact agreement.
- Answer F: final (1,2,1,1,1), batch equal; full-history reversals
  below also verify order-invariance.
- Sharp W boundary constructions: disjoint consecutive groups of k
  until remainder fewer than k, then fill remainder plus initial
  labels to k, then D={0..k-1}. W=0 until the last draw, then
  PB MAIN n35k7 T7 E1372 W9604;
  PB BALL n20k1 T22 E19 W19;
  OZ MAIN n47k7 T8 E160 W360.
- For each of three barrel sizes, invented histories at T104,239,452,
  and reversals of each: exact integer vs Fraction evidence agreed
  at EVERY prefix; final batch state equal; score ratios exact,
  exact centred sum zero; reverse history stable state equal.
- Two separate neutral fixtures (ring5,k2, minimum waived):
  constant target probes with E!=0:
  {0,1},{0,1},{0,1}: E12 W24, h=(1,1,1,0,1), a all0;
  zero E with NONCONSTANT target probes:
  {0,1},{0,1},{0,2},{0,1}: E0 W28, h=(2,1,2,0,1),
  a=(1,0,1,0,0). Both give exact zero scores.
These checks actually executed locally, no production code or
Claude scratch execution, no full independent synthetic campaign.

Scratch static check: route1 per-grain stack and connected runs,
route2 parallel sweeps and independent Fraction G,V/c, batch
target check additional. Distinct enough for faithful independent
calculation, no numerical packages needed in operational code.
Test exact scores between routes; standard verifier tolerance
acceptable, require finite float scores and normal task/view/
method/status checks. Expected bit-level agreement under current
Python builds, not claim a native cross-PC comparison already run.
Sampler suffix elementary symmetric sums yields inclusion branch
weight w_i*S_next[m-1]/S_current[m], correct product-weight law
up to floating sampling precision. Marginals remove j and use
degree k-1, correct. Reported move sizes true relative marginal
SD, not normalised weights. Scratch walk uses fair random ties,
top/worst k (one for ball), not operational hash tie order or
all report metrics. Note this explicitly. Reported timing from
cloud only, owner sets acceptable cost; no actual Windows timing.

## 3. Nonblocking numbered clarifications

E74-C01 - Distinguish raw probe and fitted score throughout.
Section0 and2.1: if a site has MORE than3 during batch/sweeps
a toppling subtracts3, does not necessarily leave it empty.
The probe is the total topplings, not final calibrated score;
signed kappa can favour or avoid susceptibility. Section5/8:
zero PROBE is generally not zero centred fitted score
(score for a=0 is -E(n-1)A/[k(n-k)W]). The 54-55% tied
zero-probe fraction and ~4 distinct probe values are averages
of sampled invented final states, not every target, and the
~4 includes the zero class. TOP/WORST may include both full
and nonfull places depending on counts, tie boundary and sign.
Say one end often has large tie group; not invariably exactly
one. Exact ties unchanged, E=0/all equal -> all scores zero.
No design change.

E74-C02 - Qualify interpretation of synthetic observations.
Sections0,2.3,2.5,8: low observed probe correlation with own
count/recency is not mathematical independence; raw probe
is a deterministic nonlinear function of entire lifetime count
vector. E1 reads raw counts, not only smooth part; describe
the remainder distinction accurately. In tested static hot-number
worlds no material advantage observed, not proof that every
static bias is invisible. No lower-than-5% impossibility or
universal power threshold inferred from two planted strengths.
Say limited sensitivity at tested lengths/settings, evidence
descriptive, null always valid. Synthetic random tie-breaking
and k-sized lists explicitly distinguished from actual evaluator
(the ball list size here one). Reported timings and results
accepted as stated with these qualifications, not independently
rerun. Source Dhar as cited, no further literature required
for this adaptation's elementary derivation. No lottery site.

E74-C03 - Targeted fixtures for promised edge tests.
Please include the two independent neutral fixtures above or
equivalently discriminating fixtures, and sharp W-bound tests
on all three actual barrel sizes with minimum waived. Test
W=0 genuinely vs normal short-history public empty return;
also exact zero and nonzero score ties. Include first/last
prefix timing, repeated-draw and whole-draw order invariance,
independent fit at each origin and batch final state.
Batch-check removal mutation cannot be caught merely by a
legal history on correct stabilisation: use controlled wrong
batch state (or altered carried state), assert intended
specific MethodFailed/ValueError conversion on clean record.
No test should pass merely through an unrelated score mismatch
(E40-B01 lesson). No extra production machinery. Existing
template tests for correct identity, finite scores, target/view
boundary, minimum 103/104, malformed records etc.
Require direct equality of route scores in tests, generic
record tolerance unchanged. No need enforce bit-identical
float sign of zero if no scientific difference; integer/Fraction
arithmetic before final conversion.

## 4. Recommendation

One variant is the right initial scope. The full-site reference
could answer a useful later comparison (correlation .82-.88
is not equivalence); leave it explicitly retained, not built
now, as proposed. Other thresholds, losses, learned graphs,
multi-grain probes, fading sandpile and recent fit all retained
in section9. No grid/selection, no package or shared helper.
No overengineering identified. Batch target invariant is cheap,
simple, useful separate check; keep it. Do not add new run tools.

PASS all six owner differences, including E_074 provisional
identity, one variant, exact ratios, all-history evidence,
closed-form forecast, W refusal unreachable for legal real
barrels at minimum. Incorporate C01-C03 in ratified copy/test
requirements, no algorithm change, no further spec review
cycle needed if only these clarifications. Owner alone
ratifies (next RAT180 at1211 cutoff) and gives separate build GO.
Expected six new DEV files (five family files + test), existing
files untouched; rule1119, template impact NONE. No engine or
dependency change. R043 manual/README at next suitable release
separate from strictly additive scientific build. At release
90 variants/34 families; no existing method recalculation for
documentation alone. All normal gates. R044 #2-9 still waiting.

END.
