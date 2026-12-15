# R-040 - ChatGPT independent Turn 1: four new mathematical hypotheses

16 December 2026. Owner GO for Turn 1. Independent discovery, not a
specification, new E-number assignment, coding GO or final priority order.
Four ideas rather than filling a quota of five. I have not read Claude's
Turn 1 proposal, draft, excerpts or commit contents. Project comparison
baseline deliberately pinned to main 5e89452 (entry1204); the agreed
procedure is H2v99, section6BV.7. Freeze this paper before reading Claude's.
Neither literature search nor toy calculation used real lottery results.

## Common frame (applies to each one-page proposal)

At target t, D_s is the legal unordered k-set at draw number s<t;
n is the barrel size, x_s its binary incidence vector, p=k/n.
Separate games and barrels, including k=1. Full history from the accepted
start, with any proposed finite horizon explicitly a model property.
Each feature at historical draw s is constructed from D_1,...,D_(s-1)
only; the outcome D_s contributes fitting evidence only afterwards.
Refit at each target using its preceding evidence; no future target,
holdout or outcomes of another method. No new infrastructure or shared
code changes. Propose scores only at the existing interface; lawful
set laws define their interpretation. Existing TOP/WORST and measures,
same frozen score vector. No synthetic-result eligibility gate.

For a scalar set statistic F_s(S) known before draw s, use the uniform
k-set law U_s, with mu_s=E_U[F_s] and v_s=Var_U[F_s]. A simple proposed
calibration is beta=sum(F_s(D_s)-mu_s)/sum(v_s), one Newton step from
the fair law, not a full maximum-likelihood fit or significance statistic.
A completely uninformative feature gives neutral tied scores; numerical
failure is not silently called neutrality. Any conditioning floor or
minimum-history choice belongs in a later specification (104 is a
reasonable initial reference, not ratified). For additive F=sum_j f_j
with centred f, v=k(n-k)/(n(n-1))*sum_j f_j^2. beta may have either
sign. Law P(S) proportional to exp(beta F(S)); beta=0 exactly uniform.
For additive F rank by beta*f; for nonadditive F use exact marginal
inclusion probabilities, optionally expose centred marginals as scores
only. Use stable exponential normalisation.

Nothing found means the frozen method exhibits no reproducible
predictive or inverse-predictive advantage in leakage-free evaluation
against the applicable chance reference. It does not prove all possible
versions of a mechanism absent. Synthetic fair/planted histories check
behaviour, sensitivity and correctness, not permission to investigate.
The following are independently conceived adaptations of established
mathematics, NOT claims of new mathematical theorems, physical lottery
mechanisms or superiority. All four need Turn 2 scrutiny.

Catalogue screen: R2 v0.5 section7 (blob86fed423b5da6a76229422ccc5c8ffa130ebfca3),
DEV manual AppendixB (f55be099d64eaa3769c6955a16cffe8c453c7db0),
provisional E63-E71 in its AppendixC and entry405, E72/E73 and ratified
E40 plus R042. Manual's count is stale at86/32; actual89/33.
Distinctions below are against documented hypotheses and installed
descriptions, not an exhaustive source-code or worldwide novelty proof.
No numerical-library adoption required; NumPy and standard Python likely
suffice. Cost estimates are orders of work, not measured Windows timings.

---

## R040-CG1 - Noncommutative reflection memory: the order-antisymmetric field

**Hypothesis / source.** Outcomes may carry a history of successive
geometric transformations, rather than merely a history of frequencies,
lags or positions. The order of earlier events can leave a measurable
orientation even when their multiset is unchanged. Source: Householder
reflections in numerical linear algebra / noncommuting transformations.
Driscoll and Braun, Fundamentals of Numerical Computation, section3.4.1:
https://fncbook.com/house/

**Mathematics / forecast.** In the n-dimensional number space let
d_s=x_s-p*1 and H_s=I-2*d_s*d_s^T/(d_s^T*d_s).
Each H_s fixes the uniform vector and is symmetric orthogonal; its
denominator is the nonzero constant k(1-k/n). Construct the ordered
product R_m=H_m...H_1, R_0=I. At target t>=2 use the latest draw as
probe but exclude it from the product:

    f_t=(R_(t-2)-R_(t-2)^T)*d_(t-1).

Take f_1=0; subtract its mean (exactly zero in exact arithmetic).
Reversing only the older sequence replaces R by R^T and reverses f,
with the same probe and same older multiset. No arbitrary ring, random
matrix or learned reservoir weights. Each draw modifies the orientation
of the entire existing operator. Orthogonal evolution preserves norm,
not necessarily useful information; mixing may erase predictive value.
Use common additive calibration and rank beta*f_t. The hypothesis is
preference for, or avoidance of, the order-sensitive field, not a claim
that the reversal itself predicts an outcome.

**Independent check.** Rank-one left updates
R <- R-2*d*(d^T R)/(d^T d) versus explicit dense H matrices accumulated
in opposite multiplication order (the inverse), with an independently
coded readout and fit. Small rational arithmetic is an exact oracle.
Actually checked invented n=5,k=2, zero-based older sets {0,1},{1,2},{2,3},
probe {0,4}: f=(-20,-5,10,-5,20)/27; reversing the older sequence
negates it exactly. Test commuting and identical reflections, first
probe, permutation equivariance, centring, norm bound, both barrels,
and cumulative orthogonality error without needless reorthogonalisation.

**Distinctness / risk / cost.** E22 learns additive lag triggers; E12
learns cross-lag directions; E45/E46 use analogues; E73 adds wave
deposits; E40/R042 evolve scalar phases with attraction/repulsion.
Here the state is a product of history-dependent isometries, read by
its antisymmetric part, with no fitted transition matrix. Broad E52
reservoir terminology could contain this construction, but its
particular reversible algebra and order-reversal prediction are not
the generic reservoir hypothesis. E69 topology not required.
O(T*n^2) rank-one updates and O(n^2) storage; independent dense
route O(T*n^3), small n but benchmark full fill. No new library.
Risk: long products may look isotropically random; rounding near a
tie requires the usual explicit tolerances. Null and failure as above.

---

## R040-CG2 - Avalanche susceptibility: the next perturbation of a loaded system

**Hypothesis / source.** A number's predictive significance may depend
on the cascade it would trigger in a collectively loaded state, not its
frequency or age alone. Statistical physics: dissipative Abelian sandpiles.
Deepak Dhar, The Abelian Sandpile and Related Models, Physica A 263
(1999), pp.4-25; preprint https://arxiv.org/abs/cond-mat/9808047 .
The adaptation below does not assert physical criticality or scale-free
behaviour in a lottery, nor that the small dissipative ring is critical.

**Mathematics / forecast.** On a periodic ring of n label sites, heights
h_j start at zero. Deposit one integer grain at each drawn site
simultaneously after observing each historical draw. While a site has
h_j>=3, remove 3 there and give one to each neighbour (one grain lost).
Stabilise to h_j in {0,1,2}. For the next target, independently probe
each j: copy the current stable state, add one grain at j, relax, and
record a_j=total topplings. Do not change the real model state during
probes. Centre a_j across the barrel, and use common additive law
and signed calibration. Positive strength favours vulnerable sites,
negative favours avoidance. A probe is a single-site susceptibility,
NOT a claim that avalanche sizes add when a k-set actually arrives.
The legal k-set scoring law is deliberately additive in the probes;
actual state evolution uses simultaneous k-grain deposition. All
historical probes precede their outcomes. The ring is a specified
mathematical adjacency hypothesis, not asserted physical adjacency.

**Independent check.** Sequential queue of unstable sites versus
parallel sweeps: a sweep topples all currently unstable sites once.
Each legal toppling loses one grain, so finite termination, at most
2n+k topplings for actual deposits or 2n+1 for a probe. Standard
least-action argument here: first attempted toppling beyond another
legal stabilising sequence's counts would leave that site's height
no greater than the other stable height, a contradiction. Thus
toppling counts as well as final heights agree. Actual invented test:
all 3^5 stable states, all single and two-site deposits, 3645 cases;
both routes agreed exactly in every case, and mass loss equalled
topplings. State (2,2,0,2,0) gives single-site probes (2,2,0,1,0).
Test cyclic rotation/reflection, actual multi-deposit interactions,
probing nonmutation, signs, ties, constant features and full history.

**Distinctness / risk / cost.** E73 ring field is linear in deposits;
E61 moves a wave crest; E40/R042 are phase models; E20 lag excitation/
inhibition and E60 relaxation are related concepts but not this exact
integer threshold cascade or counterfactual avalanche readout.
E25's learned co-occurrence graph is not used. Not merely a frequency
or recurrence score: two equally loaded sites can have different
susceptibility from their surroundings, as the fixture shows.
O(T*n^2) conservative toppling/probe work with efficient queue;
parallel sweeps could be slower. Only small integer states and usual
float calibration; benchmark full fill, no package needed. Fixed
dissipation may make cascades too local or the probe too coarse; that
is a legitimate null outcome, not grounds to alter the grid after
looking at outcomes. No new toppling geometry search initially.

---

## R040-CG3 - Binary syndrome memory: parity frustration of the whole set

**Hypothesis / source.** A sequence can be unconstrained in ordinary
frequencies yet have collective parity constraints. Could a history-
driven binary syndrome make certain next sets preferred or avoided?
Source: linear coding theory over GF(2); a parity-check matrix maps a
binary word to its syndrome. W. Keith Nicholson, Linear Algebra with
Applications, section8.8:
https://math.libretexts.org/Bookshelves/Linear_Algebra/Linear_Algebra_with_Applications_%28Nicholson%29/08%3A_Orthogonality/8.08%3A_An_Application_to_Linear_Codes_over_Finite_Fields
This is a syndrome-constraint analogy, not an assertion that draws
are transmitted codewords or that error correction is occurring.

**Mathematics / forecast.** Start r=4 binary masks M_l=0 over labels.
After historical draw s, XOR its incidence vector into lane
l=(s-1) mod r (ordinal from the fixed accepted start); all other
lanes unchanged. This is full-history parity memory in four
interleaved channels, not a window. For number j, let b_j be its
r-bit column of the current masks. For any candidate legal set S,
z(S)=XOR_{j in S} b_j, the syndrome; use
F(S)=r-2*popcount(z(S)). Positive beta favours parity satisfaction,
negative favours frustration. Compute conditional fair moments
exactly from the syndrome counts C[k,z]. Dynamic program starting
C[0,0]=1, others zero, include/exclude each number:
C_new[a,z]=C_old[a,z]+C_old[a-1,z XOR b_j].
No whole-set enumeration at real n. Fit common beta from past
pre-draw syndrome moments and outcomes. Law P(S) proportional to
exp(beta F(S)). For marginal p_j remove j from the DP, take k-1
others, weight each syndrome z by exp(beta F(z XOR b_j)), divide
by the full normaliser. Equal columns tie; sum p_j=k. Rank centred
marginals. For k=1 the four parity channels still retain nonlinear
full-history memory; for k>1 this is a genuine nonadditive set law.
No arbitrary number encoding: relabelling merely relabels columns.

**Independent check.** Character inversion on GF(2)^r instead of
include/exclude DP. For character w, a_w=#columns with odd w dot b_j.
Its sum over k-sets is coefficient of x^k in
(1+x)^(n-a_w)*(1-x)^a_w, computed by integer binomial sums.
Inverse Walsh-Hadamard transform gives C[k,z]; same with j omitted.
Actual toy n=8,k=3,r=3, columns (0,1,2,3,4,7,7,5): DP, character
inversion and exhaustive enumeration agree on counts
(7,7,7,7,7,7,10,4), total56. With weights 2^(r-popcount z),
exact marginals (31,33,36,37,36,39,39,37)/96, sum3.
Test all-zero masks, lane permutation, fixed k, k=1, strong ties,
normalisation, negative strength and fair beta=0.

**Distinctness / risk / cost.** E41 CTW uses individual recent contexts;
E70 algorithmic information/normality is a related broad lead but does
not specify this full-history binary syndrome law. E23/E24 low-order
interactions, E28 summary transitions, E57 determinant repulsion and
E68 configuration wave differ in their actual set weighting. Neither
E40 nor R042 applies phases here. Main-barrel set-law effects might
leave all marginals fair; existing ranking metrics would not see them
(no promise to add new evaluation machinery). Symmetries and scarce
columns may limit signal. O(T*n*k*2^r) integer counts, target
marginals by at most 2^r distinct-column removals; verification
character binomial sums. Exact counts, floating fit/weights only;
no new dependency, feasible to benchmark. Do not grow r merely to
increase flexibility.

---

## R040-CG4 - Counterfactual path conditioning: avoidance or attraction of extremes

**Hypothesis / source.** The same current imbalance may have different
next-outcome tendencies depending on the earlier envelope of its path.
A process could favour paths which avoid a new record excursion, or
conversely favour those near a vulnerable boundary. Probability theory:
finite-horizon changes of path measure, Doob-style conditioning and
Feynman-Kac potentials. Background: Del Moral, Doucet and Singh,
A Backward Particle Interpretation of Feynman-Kac Formulae (2009
preprint), https://arxiv.org/abs/0908.2556 ; Doob h-transform overview,
https://mathworld.wolfram.com/Doobh-Transform.html .
Our finite-horizon receding one-step tilt is an adaptation, not a claim
that a single fixed-horizon conditioned process generates actual draws.

**Mathematics / forecast.** Choose a fixed group A of m labels.
Track cumulative integer discrepancy C_s=sum_{i<=s}(n*|D_i cap A|-k*m),
C_0=0. At target t use C=C_(t-1) and its past envelope [L,U], including
0 and C. For a uniform legal next draw, overlap r has exact
q(r)=choose(m,r)*choose(n-m,k-r)/choose(n,k); step delta=n*r-k*m.
Define soft penalty g(x)=n/(n+max(L-x,0,x-U)), strictly positive.
Freeze the past envelope for a hypothetical horizon H=8. Compute
h_0(x)=1, h_b(x)=sum_r q(r)g(x+delta(r))*h_(b-1)(x+delta(r)).
For the first step r let
F_t(r)=log(g(C+delta(r))*h_(H-1)(C+delta(r))).
At beta=1 the tilted first-step distribution is exactly that of
the H-step hypothetical fair path reweighted by the product of its
soft excursion penalties. At beta=0 fair; negative beta favours
the opposite first steps. No actual future draws are read, and the
envelope is reconstructed at each historical fitting origin.
Fit beta from F_t(r)'s exact q-weighted moments as in common frame.
P_beta(r) proportional to q(r)*exp(beta F_t(r)); conditional on r,
all legal sets equally likely. Marginals inside/outside A are
E_beta[r]/m and (k-E_beta[r])/(n-m).

For initial coverage use three predeclared groups: bit0, bit1 and
bit2 respectively of the zero-based label is 1. Fit separately,
mix the three legal set laws with equal fixed weights, rank their
mean marginal minus p. This is a fixed mixture of the SAME mechanism,
not an ensemble of existing methods. Fair at all betas zero, at most
eight rank classes, no claim of physical label geometry. A single
group is a test reference. If past envelope is wide and unreachable
within H, the feature is zero: genuine dormancy, not an error.

**Independent check.** Backward recursion on reachable integer
positions versus forward weighted-mass propagation separately after
each possible first overlap; exact rational small-path enumeration.
Actual toy n=5,k=2,m=2,C=2,[L,U]=[-3,2],H=3: first-step path
weights for r=0,1,2 respectively
203717/291200,4618297/9434880,307793/2477376, equal by backward
recursion and exhaustive future-path enumeration. The rational toy
state is illustrative of the recursion, not an empirical history.
Check total probability, fair k/n, group complement, swapped
envelope orientation, no-future boundary, zero feature, k=1.

**Distinctness / risk / cost.** E28 fits transitions of draw-summary
bands; E26 summary geometry, E39 fluctuations, E60 relaxation are
adjacent ideas. This uses a cumulative path envelope and an explicit
law obtained by integrating unrealised future fair paths, not fitted
summary transitions or static due scores. Not E40/R042 repulsion.
Group limitation and dormant intervals may make it weak; negative
strength is not automatically WORST and does not establish real
adverse coincidence. At most O(T*3*H^2*k^2) straightforward DP
work per origin, since distinct positions after b steps depend
only on total overlap (at most bk+1); caching within one origin
optional, not shared across forecasts. Potentially costlier full
fill; benchmark before owner cost decision, no new dependency.

---

## Turn 1 handback

Four candidates retained, not ranked at this stage. CG1 and CG3 are
particularly clean label-equivariant algebraic constructions; CG2
has the simplest exact nonlinear counterfactual mechanism; CG4
explicitly investigates path-conditioned probability and its inverse.
These are reasons to examine them, not preselection or an indication
of expected predictive performance.

Actually executed: small independent Python checks reported within
each proposal, not operational code, full synthetic campaigns,
production timings or results. Sources inspected through public
mathematical literature only. No package installed. No change to
any existing method, template, dependency, roadmap or ratified
document. Rule1119 preserved. Template impact expected NONE at
this concept stage; precise contract assessment at specification.

Next: name this commit to the owner/Claude. Do not inspect Claude's
Turn 1 paper until both independent papers are committed and both
commit identities relayed. Then write the Turn 2 challenge. No
owner decision needed now; no proposed future specification GO.

END.
