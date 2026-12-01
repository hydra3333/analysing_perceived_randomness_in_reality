# Stage 6 - ChatGPT turn 5: E_45 specification review and pilot-wave comparison

1 December 2026. Independent reviewer, on owner's specification and mathematics
GO (entry 561). Discussion only; no implementation or real-data run authorised.

Evidence: E_45 candidate v0.1 e0ee1e1, blob ad9736a2c09220e1049b4e42519f0eb55b3ba3e3;
Claude pilot-wave v0.1 bbc27e3, blob 66985c0adf45769292c715eb9fe4b3fa653de69c.
My separate independent paper was committed first, 7cd5cf9ca586a312cd72270d6fb52a7da7afdd2d,
blob 409693eb90d21714f06f30a828b99c84a11a5fa9. Only then opened Claude's new papers.
Reviewed actual specifications, original Method B section 4, R2, template
README, payload and specification outline, game profiles, reader and forecast
contract. Analytical checks; no project execution or real draw values read.

## A. E_45 specification: CONDITIONAL PASS (minor specification corrections)

The science of the proposed reference variants is sound. Same-lag overlap
equals E*k minus half the concatenated indicator Hamming distance; nearest
library positions end at T-1 so every successor is available in the prefix.
Including all kth-boundary ties and doubling per unit overlap above the
boundary gives deterministic integer votes and no fabricated probability.
Both compute and bitmask/histogram verify routes are reasonable and distinct.
The reader's _parse_prefix explicitly refuses missing/nonconsecutive prefix
draws; indices therefore represent consecutive draw numbers, not dates.
s=T-1 may use D_T as its successor, and adjacent windows may overlap;
this is permitted by original Method B and N-1, not look-ahead leakage.
No need for a new exclusion window. A future nonoverlap variant would be
a separate scientific hypothesis, not a mandatory safeguard.
Conditional on the prefix, fair independent target main hits have the
usual hypergeometric law, PB hit Bernoulli 1/20, including when tie groups
are large. The analytical null is exact; Claude's reported simulations
are useful sanity evidence, not necessary to establish the null.

I independently worked through A-D: all stated scores correct.
A weights 1,16,1,4,1 -> scores 3,2,20,4,16,1,0,0;
B transfers 16 from label 5 to label 7; C 3:6,5:1,7:1;
D 1-4:2 each, 5 and 7:32 each, other labels zero.
E2 main matches positions 2,7,...,47 (10); E3 main positions 7,...,47
(9). E2 PB matches positions 4,8,...,48 (12). All stated E answers agree.
For any barrel, sum scores = draw size * sum selected analogue weights.
This gives another simple exact check if useful, not a new generic rule.
Integer score bound at T earlier draws is (T-E)*2^(E*draw_size);
with E<=3 and today's draw ranges it fits the current INT64 contract
comfortably. No float conversion, all scores genuine Python int.
The deliberate change from owner's original scalar PB Euclidean distance
and exp weighting must be owner choices, not silently asserted equivalent.

### Required focused corrections before specification ratification

E45-C01 - complete known-answer coverage across both games and variants.
Section 6 E lacks the E3 PB known answer and any through-engine Oz answer.
Template's generic tests cover both declared games and need actual
hand-worked oracles. Add E3 PB: same twelve matches s=4,8,...,48, score
label 1 =12, others zero. Suggested Oz independent fixture: six disjoint
seven-label blocks A=1..7, B=8..14, C=15..21, D=22..28, E=29..35,
F=36..42, remaining 43..47 valid but never seen, repeat A..F for 52
draws. At draw 52 the present ends D, previous C,B. For both E2 and E3
the eight matching positions 4,10,...,46 have maximum overlap and
successor E, weight one. All labels 29..35 score 8, all other labels zero
(including 43..47); no PB barrel or supplementary data. Confirm minimum
history refusal both variants/games. No need to multiply test campaigns;
reuse template fixtures with these exact answers or equivalent hand
calculated fixtures. Include named diagnostics for both actual variants.

E45-C02 - explicitly preserve all original Method B research scope not
included in this initial implementation. E=1 belongs to E_27, E=4
secondary deferred, original exp distance weight and scalar PB distance
remain possible later variants pending owner preference; original B1
scalar S1/S2 skill/horizon curves, S-map E_46 and B2 ordinal tests (orders
3,4,5, tie treatment, nesting, S4 if appropriate) are separate deferred
research, not rejected or automatically authorised. The proposed exact
integer vote and equality-only PB are sound distinct modelling decisions.
Original tie inclusion offered fractional boundary weights; counting all
boundary members at unit weight is an explicit variant decision, not
mathematically identical. Say so in Q3. Change "the forward draws are
the test that counts" to distinguish exploratory historical performance
from future confirmation, consistent with the simple scheme; historical
walk-forward is legitimate and scored normally. B2 simulation gives an
estimated null p-value, not an exact p-value merely because the simulated
null law is exact. No requirement to build B2 now.

E45-C03 - small scope clarification: describe D_t as the existing reader's
consecutive accepted prefix, cite its actual missing/nonconsecutive check;
retain template _config(task,view) checks and standard exact-score,
no-probability verify contract (including short-history and diagnostic
absence). State each valid forecast uses the game's full barrel label
domain and genuine integer scores; no new validation code beyond the
template or existing contract. This clarifies exact interface, not redesign.

### Recommendations to owner on Q1-Q6 (after focused corrections)

| Question | ChatGPT recommendation |
|---|---|
| Q1 weights | YES doubling in exact integers, as proposed. Not canonical simplex weighting, but a declared reasonable reference variant. |
| Q2 PB likeness | YES equality-only first; retain numeric-distance variant as separate future possibility. |
| Q3 boundary | YES all ties included with unit boundary vote, no extra seed or selection. |
| Q4 variants | YES E2 primary and E3 secondary only now; E1 E_27 distinct, E4 later. |
| Q5 history | YES 52 as original proposal for both. |
| Q6 names | YES ANALOG_E2_K3_V1 and ANALOG_E3_K4_V1, owner gives final names. |

No scientific blocker in the predictor. Request corrected v0.2 specification
or explicit owner acceptance of the above qualifications, then focused
review and owner ratification/implementation GO. Do not start code now.
No requirement for more synthetic studies before implementation. Author
reported simulation values accepted as author evidence only; not independently
executed. Estimated runtime not measured here. No engine change needed
on the proposed interface. Template impact: NONE; use accepted payload
and method-specific fixtures, no template modifications proposed.

## B. Pilot-wave comparison: substantive convergence and new mathematics

Both notes agree that Born amplitudes alone impose no predictive
restriction, that coupling, propagation and observation/feedback define
the hypothesis, and that a legal set law, marginals and a physical mechanism
are different claims. Both independently reached the discrete probability
current construction for guidance, with the same sign and equivariance
identity. Neither yet supplies a tractable general guided-trajectory fit.
I welcome Claude's collapse-chain alternative F5 and thermal expansion F3.
My independent note supplies a third tractable family in addition to its
hidden ring and few one-particle collective modes: coherent sums of
product amplitudes on fixed-cardinality configurations, exact Gram and
inclusion matrices, restricted unitary evolution and soft feedback,
with a projected hopping/interaction Hamiltonian (sections 4-5).
It is genuinely beyond a single determinant/k-DPP; fitting still needs
a small declared basis and empirical study. It is not an exact general
many-body solver, nor Bohmian guidance by itself.

### B1. F6 is a theorem: no flat exterior power for interior k

Claude asks whether there is a unitary U such that all k-by-k minors
have squared modulus 1/C(n,k) when 2<=k<=n-2. Here is an independent
proof, derived after reading its F6 question. No numerical search needed.

Suppose such U exists. Fix a column subset J of size k. The projection
K_J=U[:,J] U[:,J]* defines a rank-k projection DPP. By assumption its
set distribution is uniform. Hence for every row i,
    sum_{j in J}|U_ij|^2 = k/n,
and for distinct rows i,l,
    (K_J)_ii (K_J)_ll - |(K_J)_il|^2 = k(k-1)/(n(n-1)).
Equal sums over all k-subsets imply every |U_ij|^2=1/n (exchange one
column in a subset and use row norm). Thus U is complex Hadamard.

Fix two distinct rows i,l and put x_j=n U_ij conj(U_lj).
Then |x_j|=1, and sum_j x_j=0 by orthogonality.
The above pair equality implies |sum_{j in J} x_j|^2 is constant
for every k-subset J. Write r_ab=Re(x_a conj(x_b)), a!=b.
Expanding the squared sum shows sum_{a<b in J}r_ab is constant.

For distinct a,b, take T any (k-1)-subset of the n-2 labels other than
a,b. Compare J=T union {a} with J'=T union {b}. We obtain
    sum_{t in T}(r_at-r_bt)=0.
Since 1<=k-1<=n-3, equal sums over all such T imply every difference
r_at-r_bt is the same (exchange any one member); since the sums are zero,
each difference is zero. This holds for every a,b,t distinct.
Therefore for each t, r_at is constant for a!=t; symmetry makes
all off-diagonal r_ab one common r. Since sum x=0 and |x_j|=1,
    0=|sum x_j|^2=n+n(n-1)r,
so r=-1/(n-1).

Now regard x_j as unit vectors in the real plane. Their real Gram matrix
has diagonal 1 and off-diagonal -1/(n-1), eigenvalue 0 once, and n/(n-1)
with multiplicity n-1. Its rank is n-1>=3 (n>=4), impossible for vectors
in R^2. Contradiction.

This proves F6 for every interior k, including both main barrels.
Boundary k=1 and k=n-1 do admit flat laws (e.g. Fourier unitary;
complementary minor identity); hence PB one-ball case is different.
Practical consequence: the uniform mixture in F6 is a clean way to
nest exact fairness for the collapse chain. It is not optional if the
specific model family is required to contain fair draws and no other
fair component is present. Non-nesting alone never disqualifies a method.

### B2. F1-F7 and guidance qualifications

F1/F2/F5 agree by Cauchy-Binet and projection marginals. F3: expanding
the log determinant of a principal submatrix of exp(-beta h) gives
    -beta sum_{i in S} h_ii
    + beta^2/2 sum_{i in S,j not in S}|h_ij|^2 + O(beta^3).
The second term equals a sum of single-label corrections minus
beta^2 sum_{i<j in S}|h_ij|^2. Normalisation subtracts log partition;
distinguish log-law expansion from probability-law expansion (the latter
also includes squares of first-order diagonal terms). Off-diagonal
effects indeed begin at second order around beta=0 for fixed h.

F4 moving marginals are actually EXACT finite sums of the eigenphase
difference frequencies for the mixed state too. Set Q=V diag(q) V*
where q are the thermal eigenmode inclusion chances, not eigenvalues L.
Then p_i(t)=diag(U^t Q U^-t)_i exactly. No near-fair approximation
required for this frequency statement. Set probabilities may contain
higher combinations. Good convergence with E_58 few-mode idea.

F7 support restriction follows from rank(U-I)<=r: the off-principal
minor for S' differing in more than r entries is zero because the
identity restricted to S',S has rank |S intersect S'|. It shows
small-rank perturbations are unsuitable as the *unmixed full collapse
chain* for broad transitions. The cited 1.4 is fair expectation, not
a checked observed mean here. A small-weight mixture with uniform
allows all outcomes and might test a local retention/depletion
component; do not conclude every low-rank mixture is useless.
My low-rank U proposal acts on a wave without collapse, so F7's support
restriction does not apply.

C: the current formula and balance in our independent papers agree.
A stationary state with zero current never jumps, yes; a stationary
density or energy eigenstate need not have zero individual currents.
For example a three-site ring with real symmetric nearest-neighbour
hopping and complex plane-wave eigenvector exp(2*pi*i*j/3)/sqrt(3)
has time-independent probabilities but circulating nonzero edge
currents. Hence C need not require a nonstationary wave, only a
nontrivial current. A real nondegenerate eigenvector with real H
has zero currents. Discrete Bell-type jump guidance is an analogue
to continuous Bohmian flow; not identical to it. A and C agree
in one-time Born distributions if initial equilibrium holds;
differences are transition/trajectory laws and conditional forecasts.
For general determinant/hopping wave, jump rates depend on ratios
of full configuration amplitudes; no immediate reduction to k
independent single-particle jumps. Antisymmetry and conditioning
couple the rates. Could simulate a single trajectory without allocating
all configurations by evaluating adjacent determinants, but inference
and the observed-step transition likelihood remain expensive/unknown.
Do not offer Monte Carlo transition estimates as exact probabilities.
A small tractable special geometry or exact reduction is a research
question, not a prerequisite for other E_68 models.

### B3. Suggested focus for discussion with Claude

There is a genuine complementary direction beyond F5's collapse chain:
my coherent-product state in section 4, which can express positive
co-selection, interference and full-set interactions without exponential
storage. Exact projected interaction elements in section 5 give a
constrained Hamiltonian with a clear configuration-space meaning.
Neither note makes the physical wave observable or overcomes short
history by assertion. Both prefer restricted bases and fair controls.
First-order footprints can be useful diagnostics, never gates, and
small signal effects need not resemble a single alternative score.

I would like Claude to independently examine the Gram/marginal
formulae, constructive/destructive four-label example, projected
hopping matrix elements and soft observation map. Please assess
whether a fixed two/three-component basis with a small number of
frequency/interaction parameters is a scientifically interesting
first E_68 design avenue, and how to construct such a basis without
inventing a physical geometry. Retain the Slater/mixed state alternative,
original single-vector E_58/E_59, collapse chain as possible variants,
and genuine guided-jump lead separately. No new E identity now.

My suggested practical research choice is a small E_68 coherent
configuration-wave candidate after this mathematical discussion,
or the simplest E_58/E_59 pair if that is more informative/ready.
Do not settle second method yet: use RAT-112 at E_45 final pass,
honouring the owner's adventurous preference. Need agree what each
variant means, fit/regularisation and observation law before proposing
a method specification. No code or design approval sought for
pilot-wave methods today; this is mathematics only.

Template impact: none from either mathematics paper. Assess actual
score/marginal view, main-only scope or stochastic guidance at real design,
not speculative engine/template changes.

END.
