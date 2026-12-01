# Stage 6 - independent pilot-wave mathematics (ChatGPT v0.1)

1 December 2026. Project hydra3333/analysing_perceived_randomness_in_reality.
Discussion only; owner GO for mathematics, entry 561. No method specification,
implementation, historical-data run, new catalogue identity or engine change is
authorised by this paper. The expected outcome remains a carefully measured null.

Independence: written from R2 v0.5 section 7.9, R1 as preserved in the living
operations manual Appendices C/D, the prior agreed comparison (0686a5d), and
my own derivations. Claude's initial projection/DPP sketch in entry 551 was
already public and is acknowledged; independence is of the mathematics beyond
that sketch, not blind to it. I have NOT opened Claude's new pilot-wave paper
or E_45 specification before committing this note. No numerical experiment
or project code executed; the checks below are analytical known answers.
Repository cutoff bbc27e3 (only commit metadata and catalogue/manual read).
All suggested choices are candidates for discussion, not final design.

## 1. What would be scientifically different?

The essential question is not whether a complex amplitude is an interesting
notation for an ordinary propensity. It is whether a coupled wave evolution,
possibly conditioned on past observations, or a genuinely interacting state on
the space of complete legal outcomes, can represent temporally predictive
relationships that are not being examined by the living per-number methods.

Keep three distinct effects separate:
- Unconditioned propagation of a shared field (E_58).
- Observation-conditioned updating of that field (E_59).
- A configuration-space amplitude that does not factor into single-label
  weights or a single determinant (provisional E_68).

E_57 is a useful special, mathematically controlled whole-set law. E_61/E_62
are separate guidance/trajectory hypotheses; not displaced by the above.
No claim that lottery balls are fermions, that the apparatus is quantum
entangled, or that a fitted amplitude is a measured physical wave. No claim
of a physical pilot-wave mechanism without an actual guidance law and evidence.
We can nevertheless investigate such mathematical structures on real draws.

Let n be the number of labels, k the number selected, and Omega the set of
all k-subsets S of {1,...,n}. PB main n=35,k=7; Oz main n=47,k=7; PB separate
barrel n=20,k=1. No games pooled, no cross-barrel coupling in these reference
models. Let X_i(S)=1 if i is selected, 0 otherwise. Use draw numbers as the
only scientific time axis, with time step 1 per draw number. For any probability
P on Omega, p_i=E_P[X_i], 0<=p_i<=1 and sum_i p_i=k. Forecast ranks based on
these p_i can use the existing TOP/WORST contract (one frozen ranking, disjoint
ends, deterministic permitted-view tie rule). A set law and its marginals are
different mathematical objects. No joint-optimised set is to be labelled a
marginal rank. For fixed marginals, expected hits on any fixed ticket are fixed;
changes to joint law can change higher moments and divisions. No engine or
reporting expansion just to record a full law that we do not yet need.

## 2. A common legal observation law for E_58/E_59: product weights on sets

The existing catalogue's single complex vector psi in C^n, norm 1, needs a
legal fixed-size readout. My preferred first candidate is the conditional
product-weight law rather than enumerating k! sequential draw orders:

    w_i = (1-epsilon)*|psi_i|^2 + epsilon/n,   0<epsilon<=1
    P_w(S) = product_{i in S} w_i / e_k(w)
    e_k(w) = sum_{|S|=k} product_{i in S} w_i.

This is a diagonal L-ensemble, not sequential PPS/Plackett-Luce/Wallenius.
A small declared epsilon gives full support and finite log loss; epsilon=1
is exact uniform. k=1 reduces to categorical w. All equal w yields 1/C(n,k).
A common positive multiplier of w cancels. It is not generally correct to
take inclusion p_i=k*w_i.

Exact normalisation and inclusions without enumerating outcomes:
    E[0]=1, E[1..k]=0
    for each w_i, update descending r=k,...,1:
        E[r] <- E[r] + w_i*E[r-1]
    p_i = w_i*e_{k-1}(w with i removed)/e_k(w)
    p_ij = w_i*w_j*e_{k-2}(w with i,j removed)/e_k(w).

Prefix/suffix coefficient tables give all single removals in O(n*k) by
convolution at degree k-1. Positive real arithmetic, common rescaling if
needed, no unsafe subtraction of close quantities. Euler homogeneity yields
sum_i w_i*d e_k/d w_i = k*e_k, hence sum p_i=k. Analytical oracle n=3,k=2,
w=(1,2,3): set probabilities 2/11,3/11,6/11, inclusions 5/11,8/11,9/11.
With w_i>0 and 1<=k<n, p_i-p_j =
(w_i-w_j)*e_{k-1}(w without i,j)/e_k(w), so ranking by w equals ranking
by marginal. This is useful for simple implementation and independent checking.

### 2.1 E_58: norm-preserving evolution

Use U=exp(-i H), H Hermitian and restricted. An actual coupling must mix
amplitudes, not merely multiply each coordinate by a phase (a diagonal
H alone makes |psi_i|^2 constant). Candidate restrictions:
(a) common few-mode subspace, (b) low-rank Hermitian H=V Lambda V* with
V*V=I_r, r small. Then
    U psi = psi + V (exp(-i Lambda)-I) V* psi.
This costs O(n*r) per time step once V and eigenphases fixed; no need
to form a dense exponential each draw. A real symmetric H is a sensible
first restricted class. Low rank is a computational restriction, not a
physical law. Do not assume numeric label adjacency corresponds to physical
adjacency; a label-ring or predetermined Fourier basis is a separate stated
hypothesis. Alternatively use fixed orthonormal contrasts and a few tunable
couplings, limiting the free fit rather than optimising n^2 parameters.

Phase differences are observable through interference after mixing. Global
phase is not identifiable. Aliasing of eigenphases modulo 2*pi is intrinsic
when only integer draw times are observed. Fix gauge and use a compact
frequency parameterisation. An example fair solution: psi uniform, H=0
(or H with uniform psi as eigenvector). If refitting at every forecast
origin, the whole fit uses the permitted prefix only. Within any candidate
historical trajectory the E_58 state advances without per-draw correction.
Distinguish retrospective fitted likelihood from genuine walk-forward scores.

### 2.2 E_59: exact likelihood and a simple conditioned update

For a completed observation S_t, score log P_w(S_t) =
sum_{i in S_t} log w_i - log e_k(w). In log-weight coordinates b_i=log w_i,
    d log P / d b_i = X_i(S_t) - p_i,
    d^2 log P / d b_i d b_j = -Cov_P(X_i,X_j).
These are exact for the product-weight law. The residual sum is zero.
This suggests a low-overhead measurement-like update, not a claimed Bayesian
posterior or physical collapse:
    a_i = X_i(S_t)-p_i
    psi_i^+ = psi_i * exp(eta*a_i/2) / ||psi*exp(eta*a/2)||
    psi_{t+1} = U psi^+.

Without epsilon, this is exactly an exponentiated log-weight residual step;
with epsilon it remains a well-defined declared heuristic (not the exact
gradient in psi coordinates). eta=0 gives E_58 with identical fit/readout.
Eta>0 reinforces and eta<0 inhibits; both are distinct hypotheses, not
retroactively chosen based on the target. Multiplication preserves phase
and cannot revive a zero amplitude by itself; full-support readout prevents
zero observation probability, and U may revive amplitudes. Real positive
exponents bounded because |a_i|<=1. A gap in accepted observations would
advance U for the missed draw-number steps, never invent an update. Specify
gap policy under the actual accepted-history contract at design.

A separate useful route is a Bayesian ensemble of a small, frozen set of
candidate wave trajectories: update component weights by their normalised
set likelihoods after each completed observation, then propagate each
component. This is genuinely Bayesian relative to the declared model and
prior, unlike the residual map. Use log-sum-exp, never select by future
outcomes. Conditional mixture p_i=sum_b pi_b p_i^(b) is legal, may express
positive association even when each component is repulsive. Whether this
is a named E_59 variant or belongs in a later ensemble family is to agree,
not silently relabel. Initial preference is the residual map for a minimal
E_59 comparison, with the ensemble retained as an alternative.

## 3. E_57 as an exact special case and useful comparison

For real symmetric PSD L=V diag(lambda) V*, lambda>=0,
    Z=e_k(lambda), P_L(S)=det L[S,S]/Z.
Cauchy-Binet gives
    det L[S,S] = sum_{|J|=k} (product_{j in J}lambda_j)
                                    * |det V[S,J]|^2.
Every orthonormal k-column V[:,J] has sum_S |det V[S,J]|^2=1.
Thus the law is a classical mixture of projection/Slater-state laws,
with mixture weights product lambda_j / Z. Inclusions follow from
    q_j=lambda_j*e_{k-1}(lambda without j)/Z
    p_i=sum_j |V_ij|^2*q_j.
Sum q_j=k. L=I gives uniform legal sets; a rank-k projection gives one
pure determinant. Rank below k is invalid (Z=0), not a valid empty law.
L=I+dense PSD perturbation must be regularised; rank-k model alone need
not nest uniform and can assign zero mass to many sets. Real symmetric
reference is distinct from a complex Hermitian extension.

Under common unitary V_t=U^t V, eigenvalues and Z fixed, p_t=diag(V_t
diag(q) V_t*). This is an elegant lawful extension of E_58, not identical
to its original single-vector propensity law. It is a candidate bridge.
A conditional mixture update could modify the eigen-subset distribution;
general likelihood-updated mixtures are not necessarily another L-ensemble.
Do not assume that simply replacing L by a Hermitian update preserves a
particular posterior; specify transition and PSD construction.

Fixed k-DPPs have negative association; mixtures outside the constrained
L-ensemble class can have positive association. A single Slater determinant
already has exchange antisymmetry, not the full interacting-state family.
A mixed density matrix and a coherent superposition are different: the
latter has interference cross terms. This motivates the next construction.

## 4. E_68: a compact, genuinely configuration-space coherent wave

### 4.1 Exact coherent sum of separable amplitudes on legal sets

My principal proposal beyond the DPP sketch is a wave in H_k=C^Omega
defined by a small number R of component amplitude products:
    f_a(S) = product_{i in S} z_{ai},     z_{ai} complex
    Psi_c(S) = sum_{a=1..R} c_a f_a(S).

Use all k-subsets as an orthonormal basis. This is a hard-core occupation
configuration space (no repeated labels); not a claim of fermionic exchange.
A product of per-label amplitudes, restricted to k-subsets, is the R=1
special case. R>=2 yields interference between different configurations
and generically cannot be reduced to a single product-weight law. Do not
call it fully general: the rank restriction is intentional and testable.

Key result: exact normalisation and all inclusion probabilities WITHOUT
allocating a vector of dimension C(n,k). For a,b let
    v_i^(ab) = conj(z_ai)*z_bi
    G_ab = <f_a|f_b> = e_k(v^(ab))
    M_i,ab = <f_a|X_i|f_b> =
                   v_i^(ab)*e_{k-1}(v^(ab) with i removed)
    M_ij,ab = v_i^(ab)*v_j^(ab)*
                   e_{k-2}(v^(ab) with i,j removed).

Then
    ||Psi_c||^2 = c* G c
    P_c(S) = |sum_a c_a f_a(S)|^2 / (c*G c)
    p_i = (c* M_i c)/(c*G c)
    p_ij = (c* M_ij c)/(c*G c).

Here * denotes conjugate transpose for vectors/matrices, conjugation
explicitly written conj for scalars. e_k is the same coefficient recursion
as in section 2, now over complex numbers. Hermitian G is PSD, M_i PSD,
G-M_i PSD, sum_i M_i=kG. These facts follow from summing squared amplitudes
over the selected/unselected subsets and are exact oracles. Thus marginals
are real, in [0,1] and sum to k. An explicit observed set probability
takes O(R*k). Compute G and all M_i in O(R^2*n*k) with prefix/suffix;
precompute when z fixed, then each new c costs O(n*R^2). Pair marginals
optional diagnostic, not needed for current ranking. Component normalisation,
orthogonalisation and cancellation controls are necessary: complex e_k
can be small due to destructive interference, so positive-only arithmetic
from section 2 cannot be assumed. Reject materially invalid negative
norms/probabilities, use justified rounding tolerance, don't silently
clip or normalise away a mathematical error. Validate finite results.

The full state space is enormous: C(35,7)=6,724,520; C(47,7)=62,891,499.
The formula above is polynomial in n,k,R. There is no need for a dense
configuration-space Hamiltonian or array. The coefficient basis should
be small (e.g. R=2,3) initially. This is a candidate research direction
with substantially more expressive interactions than a single product.

### 4.2 Exact examples showing scientific distinctness

n=4,k=2. Let z_1=(1,1,0,0), z_2=(0,0,1,1), c=(1,1)/sqrt(2).
The functions f_1 and f_2 are exactly basis states |12> and |34>.
G=I. P(12)=P(34)=1/2, others zero. All inclusions 1/2, but
    Cov(X_1,X_2)=1/2-1/4=+1/4,
whereas fair k=2 gives p_12=1/6, covariance -1/12.
No fixed-size DPP has this positive association. No strictly positive
single product-weight law has this support. With a uniform floor the
positive association persists for sufficiently small floor.

This example by itself demonstrates correlation, not observable
interference: the two components have disjoint support and the same
probabilities can be realised by a classical mixture. A second example
exhibits phase-dependent interference with overlapping support:
    z_1=(1,1,1,1), z_2=(1,1,-1,-1).
    f_1(S)=1 always; f_2(S)=+1 on {12,34}, -1 on the four cross pairs.
    G=[[6,-2],[-2,6]].
For c=(1,1), unnormalised amplitudes are 2 on the two same-group pairs
and zero on cross pairs; norm^2=8. For c=(1,-1), amplitudes zero on
same-group and 2 on cross pairs; norm^2=16. In both cases each p_i=1/2.
An incoherent mixture of these two individual component laws is uniform
for any mixture weight, because each component alone has modulus 1 on
all six sets. Thus the relative phase changes the actual set law, not
just the notation. It can yield either attractive or repulsive patterns.
This is the substantive mathematical novelty I want to examine for E_68.

These examples deliberately do not produce changing marginal ranks.
A method that only varies such balanced phases may be invisible to our
TOP/WORST forecasts. Need nonsymmetric component contrasts or additional
dynamics so marginal differences can move. This is a design choice, not
a reason to discard interesting joint evidence. A fair control is the
constant amplitude basis state (all z=1). Do not assume a uniform floor
alone makes other parameters identifiable.

### 4.3 Unitary evolution in the restricted configuration subspace

G may not be full rank. Use a fixed independent basis, or eigendecomposition
G=W diag(g) W* with g>0 on the retained span, and define orthonormal
functions columns B = F W diag(g^-1/2) (F has columns f_a as formal
configuration vectors). Do not construct F explicitly. Then c =
W diag(g^-1/2) u, ||Psi||^2=||u||^2. For real/Hermitian r-by-r h,
    u_{t+1}=exp(-i h) u_t
is unitary on the span. In the full space the operator H=B h B*
(and zero on the orthogonal complement) is Hermitian, so the same
evolution is the restriction of a genuine unitary on H_k. It is generally
nonlocal in configuration space, not the physical kinetic Hamiltonian;
this distinction matters. If G near singular, use a declared stable
basis rule and report rank; no near-zero inverse amplification.

This is a concrete low-dimensional wave that lives on the complete legal
configuration domain even though its span is small. It is not just a
DPP; section 4.2 proves that its support/interaction family is wider.
We can fix basis vectors z to avoid fitting too many parameters, or
derive a deterministic low-dimensional basis from the permitted prefix.
The latter must be reconstructed at each origin and frozen for that fit.
Phase evolution requires nontrivial superposition. Use one or two
frequencies and modest coupling rather than arbitrary dense dynamics.
For a well-conditioned real fixed basis and fixed h, every p_i is an
expectation of precomputed small Hermitian matrix B*X_i B. Thus the
dynamic readout is cheap; fitting, not propagation, is likely the cost.

### 4.4 Conditioned configuration state: a legal observation map

Full projective measurement on a pure configuration would collapse to
|S_t> and generally leave this small span. Do NOT claim that conditioning
in the restricted model is the exact projective-measurement rule.
An explicit candidate feedback update in the subspace uses a diagonal
soft overlap mask on full configurations T:
    D_S(T)=exp(eta*|T intersect S|/2).
In product basis it has exact matrix elements
    (F* D_S F)_ab =
       e_k(v^(ab) times d),  d_i=exp(eta*X_i(S)/2).
Let A_S=B*D_S B. It is Hermitian positive definite on the span (bounded
between min D_S and max D_S). Define
    u^+ = A_S u / ||A_S u||,
    u_{t+1}=exp(-i h)u^+.
This is a projected, normalised soft update. It cannot have zero norm,
and eta=0 reduces to the unconditioned model. It is not a quantum
instrument derived from the readout, nor an exact posterior. Eta positive
or negative are feedback hypotheses. If one instead wants exact full
space multiplication without projection, multiply every z_ai by d_i;
rank R is preserved, but basis changes over time and an evolution law
in that changing basis needs explicit specification. Keep that alternative
for later, not mix the two.

For the first conditioned candidate, declare P_obs(T)=(1-delta)*P_u(T)
+delta/C(n,k), with fixed delta>0, so likelihood is finite even at
destructive nodes. Marginals (1-delta)*p_i+delta*k/n; ranking unchanged
by the uniform component for delta<1. The floor is a classical readout
mixture, not a pure-wave amplitude, and observation is followed by the
declared soft feedback. This is a legitimate predictive probability law,
without claiming a physical measurement interpretation. It admits a
fair control. A Bayesian filter over a small bank of such evolving
configuration states is also possible; treat it separately.

## 5. Alternative E_68 avenue: a configuration-graph Hamiltonian

If we want closer mathematical contact with interactions and guidance
than the restricted subspace of section 4, define the Johnson graph on
Omega: S and T adjacent when one selected label swaps with one unselected.
Hermitian H has hopping terms h_ij and diagonal interactions
    V(S) = sum_{i in S} a_i + sum_{i<j in S} b_ij.
Real symmetric hopping and real V produce exact Hermitian H. Unitary
evolution preserves total probability. Pair terms b_ij genuinely depend
on the joint configuration, not just separate label phase shifts.
With a diagonal H alone probabilities are constant; noncommuting hopping
is needed to turn configuration phases into interference in the observed law.

A full state vector even for PB is expensive, and sparse degree k*(n-k)
does not make repeated full evolution or inference automatically practical
(Oz especially). Do not propose dense H or all-configuration walk-forward.
One avenue is projection into the section 4 basis: derive <f_a|H|f_b>
exactly using elementary symmetric polynomials of the appropriate
excluded labels. For hopping from S containing j not i into T replacing
j by i, the product amplitude contribution to <f_a|H|f_b> is
    h_ij*conj(z_ai)*z_bj*e_{k-1}(v^(ab) without i,j).
Sum over ordered i!=j with h_ij=conj(h_ji). The diagonal contribution is
    sum_i a_i M_i,ab + sum_{i<j} b_ij M_ij,ab.
Use the same orthonormalisation to form the small Hermitian h. This is
Galerkin-projected hopping/interaction dynamics, not exact full graph
dynamics unless the span is invariant. Residual outside the span can
be studied later. This gives a more physically motivated alternative
to an arbitrary small h; use only a few predetermined hopping/interaction
structures rather than fitting n(n-1)/2 free pair terms.

Discrete guidance lead (not first implementation): for a continuous
unitary evolution i dPsi/dtau=H Psi, define
    J(T,S)=2 Im(conj(Psi(T))*H_TS*Psi(S)).
It is antisymmetric, and d |Psi(T)|^2/dtau=sum_S J(T,S).
The positive-current jump rate S->T is max(J(T,S),0)/|Psi(S)|^2
where |Psi(S)|>0. The resulting master equation transports the Born law
if initial configuration is Born-distributed (equivariance), by the
antisymmetry identity. At zero amplitude rates require proper treatment;
no assertion that a finite-step ad hoc jump sampler is exact. This is
a discrete pilot-wave-style jump-process analogy, not deterministic
continuous Bohmian particle trajectories. Equilibrium guidance alone
adds no new observed one-time distribution beyond Born statistics.
Persistent latent configurations, observation/feedback or non-equilibrium
would require an explicit separate law for the measured draw and hidden
transition. Keep this as an adventurous extension rather than assuming
a physically motivated name supplies predictive content.

## 6. Scientific tests, interpretation, fit, and practical direction

All designs must use only permitted history through N-1 including
parameter estimation, initialization, basis selection, seeds, and
conditional state updates. A replay of the prefix may be simplest
for deterministic small states. Do not score a fitted trajectory at
origins before its fit as if it had been frozen then. Do not change
a method at a target after seeing that result. A real method needs
versioned fixed choices and independently calculated known answers.

Useful analytical oracles:
- Product-law n=3,k=2 example and k=1, equal weights, scaling invariance.
- Projection DPP Cauchy-Binet, trace k, identity fair law, rank<k invalid.
- Coherent model n=4,k=2 examples above, both constructive/destructive
  phases, mixed-vs-coherent distinction, R=1 reduction to product law.
- Sum M_i=kG; PSD matrix inequalities, exact small enumerations;
  orthonormal-subspace unitary norm conservation, invariance to global
  phase and basis gauge; eta=0 exactly reproduces unconditioned update.
- Graph hopping Hermiticity and current balance, only if implementing
  that avenue; projected dynamics not advertised as full solution.
- For real forecasts, both games' legal ranks from one model, both
  PB barrels separate, N-1 suffix isolation, deterministic compute/verify,
  minimum history no forecast. Use template and actual scientific tests.
  If returning only ranks, do not invent native probabilities. If exposing
  marginals, verify the actual computed legal values and sum. No full law
  persisted or reporting/engine work merely because a model internally
  defines one. E_57 is main-only by its scientific definition; agree any
  one-ball companion/scope explicitly; no fabricated PB ranking.

Synthetic fair and planted-effect investigations are useful to check
self-recovery, capacity, model-order/phase identifiability and power,
not eligibility gates. The above known-answer examples prove identities,
not a discovered signal. Data are sparse relative to unconstrained models;
keep restricted initial variants, retain the more ambitious leads.
Regularisation and fixed inference budgets, declare convergence/refusal
conditions; benchmark when implementation is authorised. No claim of
numerical conditioning, runtime or predictive performance proven here.

My preference for discussion after E_45: retain original E_58/E_59;
a small paired product-weight field is straightforward mathematically
and provides a direct conditioning comparison. Claude's evolving
determinantal bridge deserves comparison, but I am especially interested
in the coherent-product configuration-space model (section 4) as a
possible first E_68 research specification. It is nontrivially joint,
has exact tractable normalisation and permits a restricted unitary and
soft update with no exponential enumeration. This removes one major
objection to trying E_68 early. It is not evidence that fitting is easy,
nor a demand that E_68 precede all others. A modest fixed-basis coherent
model, then a projected interaction Hamiltonian, then guidance/non-
equilibrium variants would be a possible progression if the owner
wishes; preserve catalogue identities, not an automatic sequence.
E_57 main-set repulsion, E_58 unconditioned, E_59 conditioned, E_68
configuration coherence/interactions answer distinct questions.

Questions for comparison with Claude after both notes committed:
1. Is the exact coherent-product representation useful alongside the
   Slater/mixed-state approach? Which first restricted basis is both
   scientifically meaningful and sufficiently learnable?
2. Can we independently confirm the graph hopping matrix elements and
   identify the smallest nontrivial interacting Hamiltonian?
3. Should E_58/E_59 reference readout be conditional product weights,
   or another lawful declared model? Which conditioned map is most
   defensible as the first concrete experiment?
4. Is a first E_68 variant best treated as its own restricted coherent
   wave rather than as an extension of E_58? Which further questions
   need mathematics before a ratifiable design?
5. Do we need a new observation law or merely the existing rank output?
   Avoid new infrastructure if existing method contracts suffice.

Template impact: NONE for mathematical discussion. At real design,
E_58/E_59 and E_68 may fit score/probability-vector template with
deterministic prefix replay and separate scientific tests; verify
actual declared view and outputs, no speculative extension. E_57
main-only scope/joint selection and E_61/E_62 seeds/optimiser need
explicit decisions if chosen. Complex internal state alone does not
require engine support. No change to boilerplate proposed now.

END.
