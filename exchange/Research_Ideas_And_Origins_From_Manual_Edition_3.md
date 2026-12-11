# Research ideas and their scientific origins (edition 3 of the operations manual, Appendix D)

Moved here unchanged on 11 December 2026 when the operations manual was made concise (RAT-165, decision log entry
1019): it is a research reference, not operating instructions. The text below is edition 3's Appendix D, word for
word, from `a_p_r_i_r_DEV/OPERATIONS_MANUAL.md` as it stood before that change (Git holds that edition whole).
Its section references (to "this manual", "Appendix C" and so on) are to edition 3; edition 4's Appendix B is the
methods list.

---

## Appendix D. Research ideas and their scientific origins

This appendix preserves the substantive research record, with the source mathematics, distinctions and open
questions, including ideas not yet given permanent method numbers. It is a research reference, not an
operational procedure, ratification of a new method, or authority to develop one. The source papers remain
retained and authoritative in their proper scope; the current ratified scientific and operational requirements
take precedence over historical proposals. The two games remain separate, with legal outputs appropriate to
each game and barrel, strict N-1 method-facing history, and TOP/WORST from the same ranking. Both OV-1 series are
exploratory. Historical Powerball-only sample sizes, estimates, proposed diagnostics, holdout language, and
operational arrangements in source extracts below are historical, not newly adopted obligations; adapt any
future implementation to the current system and both games. No predictive advantage or physical mechanism is
established by the analogies. Synthetic research, where useful, is separate from real data and never a gate.

### D.1 Pilot-wave (de Broglie-Bohm) inspired research: E_57-E_62

The six numbered families and the six additional leads below originate in R1 v0.4 section 4.7:
`doc/Predictive_Randomness_Experimental_Methods_Research_R1_v0_4.md`. The following is the complete substantive
section, retained in ASCII form (typographic substitutions only, heading levels adapted). R1 is a historical
research catalogue; its provisional designs are not implementation specifications. E_57-E_62 remain unbuilt.
The source's original Powerball examples do not restrict eventual separate Oz Lotto designs.

#### 4.7 Pilot-wave / de Broglie-Bohm-inspired mathematical family - accepted/provisional for R1 (E_57-E_62)

**User decision:** all four proposed C-PW1-C-PW4 candidates were added without exclusions; the subsequent
guided-trajectory family E_61 and E_62 is also provisionally accepted with mathematical corrections. All preceding
numbered experiments remain untouched. They are **analogy-inspired modelling experiments**, not assertions that the
lottery machine exhibits quantum wave functions or Bohmian trajectories. The shared provenance of these ideas is
scientifically interesting but cannot by itself confer predictive validity. This distinction is about the strength of
the *claim*, not a rule for excluding a heterodox experiment.

**Physics background and interpretation.** de Broglie-Bohm theory describes particles with definite trajectories guided
by a wave function. Quantum equilibrium can yield Born-rule statistics and an associated notion of absolute uncertainty
[S27]. Valentini investigated non-equilibrium distributions and relaxation toward Born-rule statistics [S28]. The
existence of these physical theories does **not** supply a measured pilot wave for the draw apparatus. These papers
inspire precise mathematical *structures* worth testing on lottery histories. Determinantal point processes (DPPs) and
tensor-network Born machines have independent mathematical/machine-learning literatures [S29, S30]. Neither is a
validated physical explanation for lottery balls.

**Scope:** the primary sample is unchanged (Draw 1144 onward, seven distinct main numbers from 35 plus one Powerball
from 20). The sequence preserved in the Lotterywest-derived CSV is **operator-labelled drawn order**, supported by The
Lott's documentation (section 1.1a). Ordered likelihoods may be used where a model truly specifies sequential sampling,
with the choice of ordered versus unordered observation governed by a common R2 policy. The evidence does not provide
independent filmed verification for every historical draw, and no old-rule draws are used.

##### E_57 - Fixed-Size Determinantal Seven-Set Model (C-PW1; Fermion-Style Diversity)

*Built on 2 December 2026 in a restricted form, a diagonal plus one direction, with a dynamic (predictive) and a
static variant (RAT-124; Appendix C). The profile below is the catalogue's research origin; a general or
likelihood-fitted kernel is kept for later.*

- **Family / inputs:** Quantum-inspired set probability and subset repulsion; `U` main-barrel sets. **Development
  effort:** H; in-memory 35x35 linear algebra is feasible, but valid learning and probability computation require care.
- **Hypothesis:** the propensity of a *whole* seven-number set may contain structured pairwise exclusion/diversity
  beyond the combinatorial fact of seven unique numbers. This allows a legal set-level forecast, unlike independent
  Bernoulli picks.
- **Mathematical construction:** let `L` be a real positive-semidefinite 35x35 matrix. For any seven-element set `S`,
  define the **fixed-size L-ensemble DPP**:

  `P(S | |S|=7, L) = det(L[S,S]) / Z_7(L)` where `Z_7(L) = sum_{|T|=7} det(L[T,T])` (equivalently the seventh elementary
  symmetric polynomial of the eigenvalues of `L`).

  Taking `L = I` yields **exactly uniform probability for every legal seven-set**: `1 / C(35,7)`. A diagonal unequal `L`
  controls item propensities; off-diagonal entries describe similarity and lead to diversity/repulsion **subject to the
  positive-semidefinite requirement** [S29]. The sample-size constraint itself also introduces negative association, so
  reported repulsion must not be conflated with mere sampling without replacement.
- **Proposed next-draw output:** full seven-set score/probability; optionally per-number inclusion marginals for
  compatibility with ranking-based experiments. For a joint draw, select the Powerball via an independently defined
  one-of-20 model or a separately registered combination method. The Powerball barrel has no interesting seven-set DPP
  analogue when only one number is drawn.
- **Experiment families / controls to discuss at R2:** identity `L`, diagonal `L`, low-rank-plus-diagonal `L`,
  constrained similarity features, rolling parameter fits, and comparisons against E_16, E_23-E_24 and E_31. Preserve
  each variant's identity, regardless of correlation.
- **Critical technical limits:** a standard DPP is *repulsive*; it cannot represent all forms of positive co-selection
  attraction, and the fixed-size constraint complicates interpretation. An unrestricted 35x35 matrix has far more
  flexibility than a 444-draw history can identify reliably. Use explicit parameterisation and regularisation as
  *implementation choices*, not as exclusion gates. Ordinary NumPy/SciPy are potential dependencies; no new package
  needs installation at the R1 stage.
- **Evidence status:** DPP mathematics is established [S29]; its claimed advantage on Powerball is **unverified**. The
  quantum/fermion analogy establishes no physical mechanism.

##### E_58 - Unconditioned Coupled Latent-Wave Field (C-PW2)

*Built on 2 December 2026 in its first-order, one-rhythm form (RAT-117; Appendix C). The profile below is the
catalogue's research origin.*

- **Family / inputs:** Latent field, complex amplitudes, coupled oscillations; `U`, with optional covariates only as a
  separately declared variant. **Development effort:** H.
- **Hypothesis:** a hidden shared dynamical state may contain coupled, phase-dependent temporal structure that can be
  inferred from past draws and extrapolated, even where each individual number's history is weak.
- **Provisional construction:** define a 35-component complex state `psi_t` and a norm-preserving evolution `psi_(t+1) =
  U psi_t`, with `U` a constrained unitary matrix (a separate 20-component state for Powerball, if used).
  Number-specific *weights* are `w_i(t) = |psi_i(t)|^2`. The coupling and phases can create interference-like patterns
  and common spectral components. A fixed evolution matrix makes norm conservation precise; a time-varying rule would
  need its own declaration.
- **Crucial sample-space requirement:** `sum_i |psi_i|^2 = 1` describes **one categorical choice**, not a
  seven-without-replacement selection. To generate seven main numbers, **an explicitly specified legal fixed-size
  selection rule is mandatory**: e.g., sequential probability-proportional-to-weight sampling without replacement, or a
  set-level kernel derived from the weights. These options are mathematically distinct variants with distinct
  probabilities. Multiplying `|psi_i|^2` by seven is **not generally a valid inclusion-probability formula**, since an
  entry can exceed one and the dependence among seven choices is not defined. A Powerball-only amplitude state directly
  supports a one-of-20 categorical distribution.
- **What 'unconditioned' means:** given previously fitted initial state and evolution parameters, the latent field
  evolves without an additional draw-by-draw *state correction*. Past draws are used for **historical model fitting**,
  so this is not a claim that observed results are ignored entirely. It is also **not** a physical reproduction of
  Bohmian guidance.
- **Proposed testable output:** next-draw seven-set score/marginals and Powerball score, with explicit comparison
  against E_33 and other harmonic models whose oscillations are per-number rather than coupled. Record whether measured
  apparent improvements are due to coupling or merely the added flexibility of a larger parameter family.
- **Model capacity:** a free dense complex coupling model is strongly underconstrained by ~444 historical draws.
  Consider a sparse/neighbor-coupled, low-rank, banded or few-mode version for an initial *implementation*, but retain
  unconstrained versions as research leads rather than deleting them. NumPy/SciPy are candidate dependencies.
- **Evidence status:** Schrodinger-style amplitude mathematics and Born-type generative modelling exist [S30]; their
  **proposed time-evolving use here is a project-specific construction**, not a direct published recipe for forecasting
  lottery draws.

##### E_59 - Draw-Conditioned Coupled Latent-Wave Field (C-PW3)

*Built on 2 December 2026 as finite-window re-estimation (RAT-117; Appendix C). The profile below is the catalogue's
research origin; the residual-map and Bayesian forms are kept for later variants.*

- **Family / inputs:** Latent dynamics with observation-conditioned state update; `U`. **Development effort:** H.
- **Hypothesis:** observed draw outcomes might provide information that updates an underlying hidden-field state, and
  that update could improve next-draw prediction over the unconditioned propagation in E_58.
- **Provisional construction:** start with the constrained field and legal fixed-size observation likelihood in E_58. At
  each completed draw `t`, update a filtered estimate of the hidden state using **only the observed draw available by
  t**; propagate that posterior/filtered state to make the forecast for `t+1`. An observation-conditioned Bayesian
  update, measurement-like map or learned state-space filter are possible **distinct, versioned variants**. This is an
  *analogy* to conditioning and does not claim that a lottery observation physically collapses a Bohmian wave function.
- **Proposed outputs:** one-step-ahead seven-set and Powerball rankings or probabilities; a direct paired comparison
  with E_58 that isolates the contribution of observation conditioning.
- **Critical constraints:** the next target draw must **never** enter its own latent-state filter or initialisation. A
  freely learned update rule may memorize the history; specify parameter counting, regularisation and temporal fitting
  windows at R2. If an update breaks state normalisation or the seven-set sampling rule, re-normalisation and legal-set
  probabilities must be explicitly defined.
- **Evidence status:** observation-conditioned hidden-state methods are legitimate; the wave-labelled adaptation and
  claimed predictive potential remain speculative and untested.

##### E_60 - Post-Change Non-Equilibrium Relaxation Analogue (C-PW4)

- **Family / inputs:** Transient non-stationarity, change-point and decay models; `U`, optional `X` for **documented,
  time-available** equipment, ball-set or maintenance events. **Development effort:** M/H.
- **Hypothesis:** a process may exhibit a transient deviation in selection propensities after a change and subsequently
  relax toward a reference pattern. Motivated by non-equilibrium relaxation analogies in pilot-wave theory [S28], but
  **not** asserted to be a quantum process in a lottery machine.
- **Provisional mathematical structure:** for ball `i` after an epoch-start or independently documented event `t0`,
  define a time-dependent deviation such as `delta_i(t) = A_i exp(-(t-t0)/tau_i)`; combine this with a valid probability
  model for seven-number sets and a separate model for Powerball. Other decay laws (stretched-exponential, oscillatory
  decay, regime mixtures) may become named variants. The reference tendency need **not** be assumed uniform in all
  variants.
- **No equipment-data barrier:** first examine **observable** dates within the same-rule period (including the 19 April
  2018 rule/equipment transition) as explicitly declared epochs; independently documented apparatus events can improve
  interpretation if available, but are optional. The primary same-rule dataset has no preceding observations under the
  *same* conditions before Draw 1144, which limits what an initial-transient model can claim. A variant may infer latent
  change points using only historical data available at each forecasting origin. Never use a post-event future draw to
  select a past change point for that forecast.
- **Proposed outputs:** next-draw propensities conditioned on time since a declared/inferred event, plus diagnostic
  estimates of whether and how a transient changes. Compare with E_11 and E_15, retaining all even if very correlated.
- **Evidence status:** Valentini studies relaxation toward equilibrium in a pilot-wave context [S28]; exponential decay
  of *lottery draw-number bias* is an **independent speculative hypothesis**, not a result established by that paper.
  Without documented event metadata, causal claims about equipment are not warranted.

##### 4.7.1 E_61 - Guided-Particle Circulation Model (C-PW5A; provisional)

*Built on 2 December 2026 in a restricted form, the places on the ring being the numbers' own order (RAT-123;
Appendix C). The profile below, with hidden places, is the catalogue's research origin, deferred and kept.*

**Research character:** deliberately speculative but mathematically operational hidden-trajectory model, inspired by the
form of Bohmian guidance rather than by observed quantum physics in a lottery machine. **Applicability:** real observed
same-rule Powerball draws, separately for 35 main-number particles and 20 Powerball particles. Artificial datasets are
only additional, separately reported diagnostics.

**Hypothesis.** Each number labels a particle at an unknown position on an abstract one-dimensional circular ring. All
particles move under a common time-dependent complex guiding field. A fixed capture region favours particles near it at
the next draw. Historical draws provide indirect evidence about latent positions; in the reference variant, they do not
physically alter the guiding field or particles. This may yield shared oscillations, persistent neighbours,
attraction/co-occurrence, linked recurrence, and a **fixed latent cyclic ordering** despite apparently irregular
observed numbers. Nothing asserts that lottery balls literally follow a quantum pilot wave.

**Proposed state and dynamics (reference):** at a draw time `t` each number `j` has hidden position `theta_j(t)  in  [0,
2pi)`. For a small truncation `K` (initial candidate `K  in  {1,2,3}`):

```text
psi(theta,t)     = sum[k=-K..K] c_k * exp(i*(k*theta - alpha*k*k*t))
normalisation    = sum[k=-K..K] |c_k|^2 = 1
reference        = |c_0| > sum[k!=0] |c_k|  ; psi is nowhere zero
reference beta   = 2*alpha ; epsilon = 0
v(theta,t)       = beta * Im(conj(psi)*dpsi/dtheta) / |psi|^2
dtheta_j / dt    = v(theta_j,t)
```

The dominant-constant-mode condition is **sufficient, not necessary** for avoiding zeros. It makes the exact reference
mathematically well-defined. The `beta = 2*alpha` condition matches the continuity equation for this free-wave
dispersion and yields **Bohmian-form equivariant transport** without the previous `epsilon` regulariser. With `epsilon >
0`, or freely chosen `beta`, this is a valid alternative **regularised or generic guided-flow** model but should not be
called exactly Bohmian. Coefficients with wave nodes are not forbidden research ideas; they require an explicit
different treatment. A single nonzero Fourier mode gives constant-velocity rotation; `K = 1` **does not** imply rigid
rotation because modes `-1,0,+1` can interfere. Equal-magnitude counter-propagating modes may yield a zero-current
standing wave; report frozen dynamics as a possible fitted outcome, never automatically as a discovery. The above
one-dimensional smooth, periodic deterministic system should **not** be advertised as a chaos detector; two-dimensional
variants are a distinct research question.

**Selection and legal draw rule.** Let `theta_c = 0` fix the rotational reference. Give each particle positive weight
`w_j(t) = exp(kappa*cos(theta_j(t) - theta_c))`, then draw **seven different main labels without replacement**,
sequentially according to the remaining weights. For Powerball, draw **one of 20** by its normalised weight, in an
entirely separate model. With `kappa = 0`, the seven-set model is exactly uniform regardless of the hidden dynamics. A
separate Born-style variant is `w_j = |psi(theta_j,t)|^(2*kappa)` where well-defined. These are operational *weight
functions*, not proof of quantum mechanics. The sequential weighted model and E_57's fixed-size determinantal model are
**not equivalent**, including when E_57's matrix is diagonal.

**Observational likelihoods.** For a genuine observed ordered sequence `a_1,...,a_7`, the sequential model assigns:

```text
P(a_1,...,a_7) = product[r=1..7] w_(a_r) / sum[j not in {a_1,...,a_(r-1)}] w_j
```

For the unordered seven-set `S`, sum this expression over the `7!` possible orders; a validated Wallenius
noncentral-hypergeometric integral is a possible computational alternative. The Lotterywest sequence is supported as
**operator-labelled drawn order** by The Lott documentation (section 1.1a). The unordered and ordered observational
likelihoods are both legitimate model options wherever mathematically compatible. R2 shall define one common data-use
and provenance rule covering both, and models must record which likelihood was used. This does not assert independent
video confirmation of all historical sequences. The single Powerball likelihood is a normalised 20-class weight. All
seven-number outputs remain legal and all probabilities normalised.

**Inference and forecasting.** Fit field coefficients, dispersion, capture sharpness and latent positions **only on
historical observations available before each forecast target N**. Integration may use validated substepped ordinary
differential equation solvers. Avoid naive 35-dimensional particle filters as a presumed solution: sample degeneracy and
static-parameter estimation are material risks. Examine sliding/windowed fitting of latent initial positions and
parameters by multistart optimisation, Markov chain Monte Carlo, resample-move or advanced sequential Monte Carlo;
warm-start updates are allowed only from preceding forecasts. N-1 temporal boundaries, optimiser randomness and model
version are recorded. Produce full 35-number inclusion ranks, top seven, one-of-20 Powerball ranks, and optional legal
joint-set probability or score. Fitting and predicting are separate timed operations.

**Falsifiable signatures:** (i) a single latent cyclic order persists under smooth deterministic shared flow, (ii)
nearby hidden neighbours can co-occur, allowing **attraction-like** patterns that E_57's repulsion model does not
directly express, (iii) coupled recurrence intervals and short-lag persistence, (iv) any fitted circulation/phase
pattern may transfer to a future forecast. A fitted latent ordering is defined only up to ring rotation and other
justified symmetries; that must be accounted for before judging recovery.

**Noise and dimensionality:** the initial reference is **zero independent particle noise** to preserve ordering. A
shared stochastic disturbance or capture-port jitter could preserve ordering in a specified model. Independent particle
noise may permit crossings and therefore becomes a versioned, separately reported variant. Two-dimensional torus and
cross-barrel field coupling are retained *leads* without being assumed as part of this reference method.

**Synthetic identifiability diagnostic, not eligibility gate:** on artificial histories produced by the model, assess
(a) hidden ordering and parameter recovery subject to symmetries, (b) actual forecast quality, (c) repeatability, (d)
sample-size sensitivity, and (e) resource requirements. Synthetic fitting states and records must remain outside
real-data fitting. **Failure to recover synthetic truth or forecast the model's own artificial data cannot bar a
real-data run or delete the method**; it informs interpretation and suggests additional model variants. If a real-data
model forecasts well while synthetic self-recovery fails, explicitly report that its stated hidden-particle explanation
is unsubstantiated by the recovery diagnostic.

**Challenges:** initial hidden-order configuration has vast combinatorial freedom; optimisation may be expensive, many
parameterisations may be observationally equivalent, and apparent arcs may emerge by chance. Maintain a fixed and
versioned inference budget rather than opportunistic retrospective changes. Exact runtime and feasibility are **unknown
until benchmarked**, with the same agreed method-retention rights as all other E-methods. NumPy and SciPy are probable
baseline packages; further numerical acceleration only if benchmarked.

##### 4.7.1a E_62 - Guided-Particle Circulation with Reinjection (C-PW5B; provisional)

**Purpose:** a distinct real-data forecasting hypothesis based on E_61's mathematical framework, but permitting draw
outcomes to **alter the subsequent hidden state**. Selected particles undergo a prespecified repositioning or
reinjection rule after the draw (for example to a re-entry arc or phase distribution); unsampled particles continue
under the field. This explicitly tests historical feedback, rather than E_61's observation-only conditioning.

- **State transition:** define the reinjection rule *before* observing a target draw, including whether it preserves or
  changes the latent cyclic order. No fixed-order assertion survives automatically when reinjection crosses other
  particle positions.
- **Selection:** maintain legal main seven-without-replacement weighted draws and single-ball Powerball selection, with
  separate barrel systems, null nesting at `kappa = 0`, and both unordered and explicitly labelled operator-drawn-order
  likelihood options governed by the common R2 policy.
- **Inference:** adapt E_61's sliding/warm-start inference to the fact that the latent transition now depends on past
  observed outcomes. Every target N must use only draws through N-1; data assimilation is not hindsight access to target
  N.
- **Predictions:** ranks, valid main seven-set and Powerball choices, probability/score metadata and an explicit
  comparison with E_61 while preserving both permanent method identities.
- **Distinct predicted effects:** reinforcement, depletion, reinjection delays, recurrence shifts and potentially
  changing latent adjacency. Which occur depends on the frozen reinjection rule, not the quantum-inspired label.
- **Versions retained:** reinjection location/distribution, timing, shared versus independent noise, dimensionality and
  coupling can produce separately tracked variants, with model-definition changes disclosed.
- **Synthetic diagnostics:** self-recovery and planted-effect studies may refine engineering and interpretation but
  **never** substitute observations or synthetic fitted states into a real historical forecast or act as a hard
  eligibility gate.
- **Resource and dependencies:** potentially as expensive as or more expensive than E_61; benchmark before committing to
  computational schedules. Full-window estimation and complex state filtering may require later acceleration, not
  mandatory at R1.

##### 4.7.1b Remaining pilot-wave-inspired research leads, not deleted

The constrained free-`beta` field, regularised wave-node motion, independently noisy positions, two-dimensional torus,
cross-barrel coupling, and full configuration-space/entangled wave remain separate *research leads*. Their unnumbered
state is not a rejection or a reason to give them less evidentiary consideration; assign new stable E-identities when
sufficiently specified. The original unrestricted guided-trajectory concept has been realised provisionally by
E_61/E_62, rather than falsely retained as if still undefined.

##### 4.7.2 Distinctions to preserve in R2/R3

1. **Do not infer a mechanism from a fit.** A fitted DPP, coupled oscillation or post-event relaxation is a statistical
   claim about recorded observations, not evidence that de Broglie-Bohm theory governs the draw mechanism.
2. **Avoid a false equivalence with Pauli exclusion.** Drawing seven distinct lottery balls is sampling without
   replacement; fermionic antisymmetry motivates a *mathematical* analogy only.
3. **Keep outcome constraints exact.** Seven unique main balls, one Powerball, legal ranges and valid probability
   normalisation hold for every candidate claiming full probabilities. Candidates may still output non-probability
   scores if that is explicit.
4. **Keep the original experiments and correlated methods.** E_57 may be related to E_16/E_23; E_58/E_59 to E_33/E_52;
   E_60 to E_11/E_15. Similarity is a reporting variable, never a veto or reason to discard a model.
5. **Preserve separate synthetic and real observations/outputs.** Synthetic research may inform feasibility, model
   construction, method priority, debugging and interpretation, provided it is declared. Synthetic generated draws,
   synthetic fitted states and synthetic-only result scores must never be substituted into real predictive fitting or
   represented as real-data performance. Method retention and real-data eligibility never depend on passing synthetic
   diagnostics.
6. **Keep the implementation order flexible.** Inclusion of E_57-E_60 is accepted and E_61/E_62 are accepted
   provisionally for R1. We may discuss order based on software dependencies, testability or user preference, but
   **not** exclude an idea because accepted physics would predict no advantage.

---

**R1 bibliography for this family** (source reference labels retained):

- **[S27]** Durr, Goldstein & Zanghi (1992), *Quantum Equilibrium and the Origin of Absolute Uncertainty*, *Journal of
  Statistical Physics* 67, 843-907 - https://doi.org/10.1007/BF01049004 ; accessible manuscript
  https://arxiv.org/abs/quant-ph/0308039 . Relevant for physical interpretation and its constraints, not lottery
  forecasting.
- **[S28]** Valentini (1991), *Signal-locality, uncertainty, and the subquantum H-theorem. I*, *Physics Letters A* 156,
  5-11 - https://doi.org/10.1016/0375-9601(91)90116-P . Establishes a theoretical non-equilibrium / relaxation proposal
  in pilot-wave foundations; it does **not** study mechanical lottery equipment.
- **[S29]** Kulesza & Taskar (2012), *Determinantal Point Processes for Machine Learning*, *Foundations and Trends in
  Machine Learning* 5, 123-286 - https://doi.org/10.1561/2200000044 ;
  https://mlanthology.org/ftml/2012/kulesza2012ftml-determinantal/ . Establishes DPP subset-diversity mathematics and
  tractable operations.
- **[S30]** Han, Wang, Fan, Wang & Zhang (2018), *Unsupervised Generative Modeling Using Matrix Product States*,
  *Physical Review X* 8, 031012 - https://doi.org/10.1103/PhysRevX.8.031012 . Demonstrates Born-rule-inspired generative
  modelling; **not** the time-varying coupled field proposed for E_58/E_59.

### D.2 Provisional identities for the remaining pilot-wave leads

R1 section 4.7.1b names all six separately but supplies no finished specifications. The following explanations
expand the original short titles using the neighbouring E_61/E_62 discussion; they are interpretations and
questions for design, not claims that the mathematical or inference choices have already been settled.

**E_63 (temporary) - Constrained free-beta field.** R1's exact node-free ring reference has dispersion alpha
and beta = 2*alpha. Investigate beta chosen independently within a declared constrained model. The reference
velocity is beta*Im(conj(psi)*dpsi/dtheta)/|psi|^2; changing beta alters the relation to the continuity equation.
Specify permissible coefficients, beta range, identifiability and comparison with the reference. Do not claim
exact Bohmian equivariance when its conditions fail. Keep a uniform-selection control.

**E_64 (temporary) - Regularised wave-node motion.** Relax the reference sufficient condition
|c_0| > sum[k!=0]|c_k| and investigate nodes, near-zero amplitudes and possible regularised guidance, e.g.
denominator |psi|^2 + epsilon with a declared epsilon > 0. The treatment of singular velocities, integration
accuracy, boundary conditions, and the effect of regularisation on equivariance remain open. This is a
distinct mathematical analogue, not the exact reference dynamics.

**E_65 (temporary) - Independently noisy positions.** Extend the shared smooth deterministic flow with
independent particle disturbances. Specify the stochastic process, correlations, integration and seed
handling. Independent noise may allow crossings and destroys the automatic cyclic-order invariant. Compare
with zero-noise and shared disturbances; do not presume identifiability or interpret fitted noise physically.

**E_66 (temporary) - Two-dimensional torus.** Extend the abstract periodic ring to two periodic coordinates.
Consider a field on a torus and a corresponding vector-valued guidance rule, with a declared capture/selection
geometry. One-dimensional cyclic ordering does not carry over; investigate dynamics, recurrence, possible
mixing and computational cost without presuming chaos. Field basis, integrator and fitting are unresolved.

**E_67 (temporary) - Cross-barrel field coupling.** Investigate coupling between the latent main and
supplementary Powerball systems (or past cross-barrel observations used in prediction), preserving their
different label spaces, legal selection and separate scoring. The games themselves must never be pooled.
Specify whether coupling is through shared parameters, state evolution or past observations; distinguish it
from the independent models in E_58/E_61. No such coupling is assumed by the reference method. Applicability
where only one barrel exists must be addressed explicitly.

**E_68 (temporary) - Full configuration-space / entangled wave.** A shared field on one coordinate is not
the same as a wave over the entire configuration Q = (q_1,...,q_n). The Bohmian guidance form
v_j(Q,t) = (hbar/m_j)*Im(grad_j psi(Q,t)/psi(Q,t)) motivates a separate, potentially non-factorisable
configuration-space construction. Investigate how a tractable representation of that wave could guide
labelled particles jointly, how to normalise it, treat nodes, impose legal observation/selection rules, and
infer parameters using only earlier draws. A product-separable reference versus genuinely coupled state is a
possible comparison, not a decided design. The dimensionality and identifiability problem is substantial;
resource feasibility, state representation and likelihood remain unresolved. No physical entanglement of
lottery balls is asserted. Retain the lead irrespective of anticipated feasibility.

These descriptions do not impose a development order. No extra permanent E-identity is assigned to each
possible subvariant. The earlier unrestricted guided-trajectory concept is represented provisionally by E_61
and E_62, as R1 explicitly says. The future-priorities draft of 25 November is a discussion input only, not an
amendment to the roadmap.

### D.3 Methods A and B: recurrence-gap spectrum and delay-embedding analogues

Source: `doc/GASI_thought_experiments/Proposal_Methods_A_and_B_FROM_GAIS_v0.1.md`, sections 1-4 and 8;
also OWNER_REMINDERS R-001. The following preserves the original research detail, including corrections to the
GAIS proposal, diagnostic statistics, prediction construction, numerical settings and limitations.
It is a historical proposal extract, not a fresh mandate for sample counts, simulation campaigns, old holdouts,
runtime estimates or reporting protocols. The owner has since mapped Method A to E_17 (the log-age variant is
installed) and Method B to E_45 (built on 1 December 2026, RAT-113; the forbidden ordinal patterns question kept for
later). The wider original ideas remain available for discussion. The original order-data caveat is superseded by the
accepted operator-labelled drawn-order policy. In particular, the original suggested within-draw spacing construction
was rejected, not all spacing research. The original rejection of a physical pilot-wave interpretation is not a veto
on the subsequently catalogued mathematical analogues. The original optional predictive use of forbidden patterns
remains an idea, not an automatic synthetic-performance gate. The original proposal and its references retain the full
historical record.

#### 1. Summary of the two methods

##### Method A - "Recurrence-gap spectrum: do ball numbers repel or cluster across weeks?"

**How it works**

- Each ball number (1-35 main, 1-20 Powerball) has its own history of the weeks in which it was drawn.
- Treat each history like the "energy levels" or "zeta zeros" studied in random-matrix theory.
- Ask whether a number that has just appeared is less likely to reappear soon ("repulsion", the Riemann/random-matrix
  signature) or more likely ("clustering"), compared with fair draws.
- Also ask whether appearances are more regular or more bunched over longer windows than fair draws allow.

**Prediction:** a fitted "chance of appearing next week, given weeks since last appearance" curve ranks the numbers. The
top 7, plus the top Powerball, are the prediction.

**Under fair draws:** the curve is flat and the method has no edge.

##### Method B - "Delay-embedding analogues and forbidden patterns: is there week-to-week dynamical memory?"

**How it works**

- Build a "recent situation" from the last few weeks of draws.
- Find the past weeks whose recent situation most resembled it, and use what followed them as the prediction. This is
  the method of analogues, the practical predictive form of Takens' theorem.
- Separately, check whether certain up/down orderings of consecutive weekly values never occur ("forbidden ordinal
  patterns"). Such patterns are a fingerprint of deterministic dynamics that random sequences do not leave.

**Prediction:** the weighted votes of the analogue weeks' successors rank the numbers. The top 7, plus the top
Powerball, are the prediction.

**Under fair draws:** past situations carry no information about the future and the method has no edge.

---

#### 2. Shared provenance and what was changed from the source

##### 2.1 Origin

Both methods come from the GAIS response in `GASI_thought_experiments_possibly_unexplored_areas.md`, specifically:

- Framework 1 (Riemann Hypothesis, random-matrix theory and quantum chaos) and its Phase 1 (spacing test, Brody
  distribution).
- Framework 3 (Takens' embedding and attractor reconstruction) and its Phase 3 (Bandt-Pompe permutation entropy,
  forbidden patterns).
- Phase 4 (surrogate-data testing), which is adopted for both.

##### 2.2 Corrections to the source (recorded so they are not carried into any spec)

1. **Within-draw spacing test (GAIS Phase 1) is rejected as constructed.**
   - Balls are drawn without replacement from whole numbers, so two balls in the same draw can never be closer than 1
     apart.
   - Normalised spacings therefore can never be near zero. Any fitted curve will show "repulsion" whatever the physics.
   - With only 6 integer gaps per draw, the "unfolding" step GAIS describes has no meaning.
   - Method A replaces this with an across-time construction (section 3.4) that has an exact, artefact-free null.
2. **Brody parameter mislabelled.**
   - GAIS says a Brody parameter near 1 indicates "Riemann zeros / GUE".
   - Brody parameter 1 reproduces the Wigner surmise for the orthogonal ensemble (GOE, linear repulsion). It does not
     reproduce the unitary ensemble (GUE, quadratic repulsion), which is the one matching the zeta zeros.
   - The GUE formula GAIS quotes, P(s) = (32/pi^2) s^2 exp(-4 s^2 / pi), is itself correct, but it is not the Brody-1
     case.
3. **No mechanism links the Riemann Hypothesis to lottery predictability.**
   - The Montgomery-Odlyzko result is a statistical resemblance between zeta zeros and random-matrix eigenvalues.
   - Nothing about it can be "applied" to predict draws.
   - What can be borrowed is the toolkit: spacing statistics, number variance, rigidity and form factor. Method A uses
     only that toolkit.
4. **Correlation-dimension estimation (GAIS Framework 3) is excluded.**
   - With N data points, the largest correlation dimension that can be credibly estimated is roughly 2 x log10(N)
     (Eckmann and Ruelle, 1992). That is about 5 for the ~446 draws in the current format.
   - A "finite fractal dimension" found at this sample size would be untrustworthy.
   - Method B uses analogue forecasting and ordinal patterns instead. Both are designed for short series.
5. **Smaller slips.**
   - "Solovay-Strassen" (GAIS Framework 4) is a primality test, not a normality test.
   - GAIS's draw count of ~1,040 over 20 years ignores the format change. Only the post-April-2018 draws are comparable
     (section 5.1).

##### 2.3 What was deliberately left out

- **Framework 2 (de Broglie-Bohm pilot waves, quantum non-equilibrium):** no observable in weekly lottery results could
  distinguish it from classical chaos.
- **Framework 4 (algorithmic information, normality in all bases):** needs far more data than exists. With ~446 draws it
  reduces to ordinary frequency tests.
- **Phase 2 (topological data analysis, persistent homology):**
  - Heavier dependencies (ripser or giotto-tda) and more compute.
  - Persistence diagrams of ~446 points in 7 dimensions are dominated by sampling noise.
  - It could be revisited later if the owner wants it, but it is not proposed here.

---

#### 3. Method A - Recurrence-gap spectrum

##### 3.1 One-line title

Recurrence-gap spectrum: do ball numbers repel or cluster across weeks?

##### 3.2 Provenance

- **H. Montgomery (1973):** derived the pair-correlation function of the Riemann zeta zeros. F. Dyson recognised it as
  the pair correlation of eigenvalues of random unitary (GUE) matrices.
- **A. Odlyzko (1987 onward):** confirmed this numerically to extraordinary precision for very high zeros.
- **E. Wigner and F. Dyson (1950s-60s):** random-matrix theory as a model for energy levels of heavy nuclei. Eigenvalues
  "repel": small spacings are suppressed.
- **O. Bohigas, M.-J. Giannoni and C. Schmit (1984):** the conjecture that quantum systems with chaotic classical
  counterparts show random-matrix level statistics, while integrable systems show Poisson (independent) statistics.
- **T. Brody (1973):** a one-parameter spacing distribution interpolating between Poisson and the Wigner (GOE) surmise.
- **Standard spectral statistics:** nearest-neighbour spacing distribution, number variance Sigma^2(L), Dyson-Mehta
  spectral rigidity Delta_3(L), and the spectral form factor (Fourier-domain correlation).

The idea borrowed is diagnostic. Random-matrix statistics give a well-developed vocabulary for whether events along a
line are:

- independent (Poisson-like),
- mutually avoiding (repulsion, rigidity), or
- bunched (clustering).

Applied to "when does ball number n come up", that vocabulary becomes a sharp randomness test with an exact null.

##### 3.3 Why the within-draw version is not used

See section 2.2 item 1. Constraints of the game rules, not physics, would produce the effect GAIS proposed to look for.

##### 3.4 Construction (adopted)

1. **Data:** post-format draws only (Draw 1144, 19 April 2018, onward; section 5.1).
2. **Indicator histories.** For each main number n in 1..35, build a 0/1 series I_n(t) over draws t = 1..N, where I_n(t)
   = 1 if n was drawn in draw t. Do the same for each Powerball number m in 1..20 using the Powerball barrel only.
3. **Event "spectrum":** the draw indices where I_n(t) = 1. The gaps are the differences between consecutive indices
   (gap >= 1; gap = 1 means consecutive weeks).
4. **Exact null for a single number.**
   - Under fair draws, I_n(t) is independent Bernoulli(p) across draws, with p = 7/35 = 0.2 for main numbers and p =
     1/20 = 0.05 for Powerball numbers.
   - Gaps are therefore exactly geometric: P(gap = k) = p (1 - p)^(k - 1).
   - "Unfolding" is trivial: the mean gap is 1/p (5 draws main, 20 draws Powerball) and the rate is constant.
5. **Pooled statistics.** Across numbers, the series are not independent, because each draw contains exactly 7 main
   numbers. Pooled statistics therefore take their null from Monte Carlo simulation of the real game (section 5.2), not
   from a formula.
6. **Expected volume (to ~Oct 2026, ~446 draws):**
   - Main: about 89 appearances per number, about 88 internal gaps each, about 3,080 pooled gaps.
   - Powerball: about 22 appearances per number, about 420 pooled gaps.
7. **Censoring.** The stretch before a number's first appearance and the stretch since its last appearance are
   incomplete gaps.
   - Pre-declare: exclude them from gap-distribution statistics.
   - Include the current open gap only as the predictor input (section 3.6).

##### 3.5 Diagnostic statistics (pre-declared)

All are computed separately for the main barrel (pooled over 35 numbers) and the Powerball barrel (pooled over 20
numbers). Each is compared with the same statistic on at least 10,000 simulated fair histories of identical length.

- **A1. Short-gap ratio (primary).**
  - The observed fraction of gaps equal to 1, compared with the null (p: 0.2 main, 0.05 Powerball).
  - A deficit means repulsion (the random-matrix-like direction). An excess means clustering.
  - Also report gaps of 2 and 3 as secondary.
- **A2. Gap-distribution distance.**
  - A single goodness-of-fit distance between the pooled gap histogram and the geometric law, for example chi-square
    over bins 1, 2, 3, 4-5, 6-8, 9-13, 14+ for main.
  - Its p-value comes from the simulated envelope, not chi-square tables.
- **A3. Hazard profile.**
  - h(k) = P(number appears at gap k | it has not appeared for k - 1 draws). This is flat at p under the null.
  - Fit one slope, a logistic regression of appearance on log(gap) pooled across numbers.
  - Slope < 0: the longer since last seen, the less likely (clustering/"hot").
  - Slope > 0: the longer since last seen, the more likely (repulsion/"due").
- **A4. Number variance Sigma^2(L) (primary).**
  - For window lengths L = 5, 10, 20, 50 draws (pre-declared, overlapping windows), compute the variance of a number's
    appearance count across windows, averaged over numbers.
  - The null per number is exactly binomial: L x p x (1 - p).
  - Below null means more regular than chance (rigidity, the random-matrix signature, which grows only logarithmically
    with L). Above null means bunching.
  - Report the ratio observed/null for each L against the simulated envelope.
- **A5. Form factor / periodicity (secondary, optional).**
  - Compute the periodogram of each centred indicator series, normalise and average across numbers, then test the
    largest peak against the simulated envelope.
  - This is the closest cheap analogue of the spectral form factor.
  - Physical hook: if ball sets or draw machines rotate on a fixed cycle and one set or machine is slightly biased, a
    peak at that period is the expected signature (section 3.9).

##### 3.6 Predictor

For each target draw t + 1, using only draws 1..t (strict walk-forward):

1. **Fit the hazard model** of A3 on draws 1..t, pooled across numbers, separately for each barrel.
   - Two parameters (intercept and slope on log gap), with mild shrinkage toward the null (slope 0) so early fits on
     little data do not swing wildly.
   - Pre-declare the shrinkage, for example a ridge penalty fixed in advance.
2. **Compute each number's current open gap** g_n (draws since last appearance).
3. **Score each number** by predicted probability h(g_n + 1).
4. **Pick** the top 7 main numbers and the top Powerball number.
   - Ties are broken by a seeded random draw, with the seed recorded.
   - Do not break ties by lowest number: that silently biases toward low numbers.
5. **Burn-in.** No predictions before a pre-declared minimum history, for example 52 draws (one year). Before that the
   hazard fit is mostly noise.

The sign of any effect is learned from the data, not chosen by hand. If the fitted slope is about 0, the picks are
effectively random, which is the correct null behaviour.

This predictor is the formal, testable version of the folk "hot numbers" and "due numbers" beliefs. A clean null result
is itself informative: it tests the gambler's-fallacy claims directly.

##### 3.7 Measurement within the project

- **Predictions:**
  - One prediction record per target draw, produced walk-forward.
  - Scored by the project's existing scoring (matches, prize-division equivalents) exactly as other methods are.
- **Baselines:**
  - Under fair draws, 7 picks from 35 match on average 7 x 7/35 = 1.4 main numbers (hypergeometric). The Powerball
    matches with probability 0.05.
  - Compare the method's score with these expectations and with the score distribution obtained by running the identical
    predictor on simulated fair histories. This null includes any selection or fitting artefacts.
- **Diagnostics:** A1-A5 are reported as randomness-test outputs, separate from prediction scores, each with its
  simulated-envelope p-value or z-score.
- **Real-world forward predictions:** once the method is frozen, its next-draw predictions join the project's forward
  predictions. They are the test that counts.

##### 3.8 Effort and runtime

- **Code:**
  - About 200-300 lines: indicator building, gap extraction, A1-A5, hazard fit, predictor.
  - It reuses the shared fair-draw simulator (section 5.2).
- **Dependencies:** numpy, scipy.
- **Runtime:**
  - The diagnostics on 10,000 simulated histories take seconds; the indicator arithmetic is about 10^8 operations,
    vectorised.
  - The walk-forward predictor null (about 1,000 simulated histories x about 400 refits each) takes a few minutes if the
    hazard fit is kept cheap (closed-form or a few Newton steps on a two-parameter model).
  - Well under the half-hour budget.

##### 3.9 Expectations and things to watch

- **Expected outcome:** null. Mechanically mixed balls drawn weekly have no known way to "remember" last week's numbers.
- **What the data could detect (rough):**
  - With ~3,080 main gaps, the standard error of the short-gap ratio is about sqrt(0.2 x 0.8 / 3080), about 0.007.
  - A shift of about 0.02 (a 10% relative change) would reach about 3 sigma.
  - Such an effect would raise expected main matches only from 1.40 to about 1.5 per draw, which is detectable over ~400
    walk-forward draws at best marginally.
  - Any real effect is expected to be small.
- **Things to watch:**
  - *Era mixing:* never pool the pre-2018 formats into these statistics (section 5.1).
  - *Censoring handling* (section 3.4 item 7). Getting it wrong biases A1 and A2.
  - *Powerball sparsity:* ~420 gaps give much weaker tests than the main barrel. Expect wide envelopes.
  - *Cross-number dependence:* never use per-number binomial formulas for pooled p-values. Use the simulator.
  - *Cherry-picking:* do not report "number 17 is clustered" findings from 35 per-number tests without correction. The
    pre-declared statistics are pooled.
  - *Physical covariates:*
    - The current format was introduced with two Smartplay Halogen II draw machines (per public sources).
    - If per-draw machine or ball-set identity is available from any official source, record it as a covariate.
    - A real bias tied to one machine or one ball set would appear as periodicity (A5) or as a split between
      machine-specific subsets.
    - This is the single most plausible route to a genuine non-random finding, and it is a mechanical one, not an exotic
      one.

---

#### 4. Method B - Delay-embedding analogues and forbidden ordinal patterns

##### 4.1 One-line title

Delay-embedding analogues and forbidden patterns: is there week-to-week dynamical memory?

##### 4.2 Provenance

- **N. Packard, J. Crutchfield, J. D. Farmer and R. Shaw (1980); F. Takens (1981):** the state of a deterministic
  dynamical system can be reconstructed, up to a smooth change of coordinates, from delayed copies of a single observed
  quantity (delay embedding).
- **P. Grassberger and I. Procaccia (1983):** the correlation dimension. **J.-P. Eckmann and D. Ruelle (1992):** its
  data-size limits (section 2.2 item 4).
- **E. Lorenz (1969):** the method of analogues. Forecast by finding past states similar to the present one and seeing
  what followed.
- **G. Sugihara and R. May (1990):** simplex projection. Analogue forecasting in a delay embedding, used specifically to
  distinguish deterministic chaos from noise in short series. Later, S-maps test for state-dependent non-linearity.
- **C. Bandt and B. Pompe (2002):** permutation entropy, from the ordinal patterns of consecutive values.
- **J. Amigo, S. Zambrano and M. Sanjuan (2007):** "true and false forbidden patterns".
  - Deterministic systems have ordinal patterns that can never occur.
  - In random series a missing pattern is only a finite-sample accident.
- **L. Zunino and colleagues (2017):** tied values (equal consecutive values) can create spurious forbidden patterns and
  false conclusions.
- **J. Theiler and colleagues (1992):** surrogate-data testing for non-linearity.

The idea borrowed is this. If the weekly draw carried any deterministic memory, Takens says it is in principle
recoverable from the observed series. The tools that work at small N are analogue forecasting and ordinal patterns, not
dimension estimates.

##### 4.3 Why correlation dimension is not used

See section 2.2 item 4.

##### 4.4 Series (pre-declared; keep to this list)

- **S1 - Powerball value**, 1..20. Scalar. Many ties (section 4.6).
- **S2 - Sum of the 7 main numbers**, 28..224; null mean 126, null standard deviation about 24.2. Scalar, few ties.
  Diagnostic only; it does not map to picks.
- **S3 - Whole main draw as a 35-bit set.** Used for analogue forecasting of main picks.
- **S4 - Drawn-order series** (conditional on data availability; section 5.6), for example the first-drawn main ball.
  Physically the most meaningful series for dynamics. Include only if drawn order can be scraped reliably for the whole
  post-2018 era.

No other series without a recorded decision. Each added series is another chance for a false positive (section 5.3).

##### 4.5 B1 - Analogue forecasting (simplex projection) - predictor

**For S3 (main picks)**

1. **State at draw t:** the last E draws as E 35-bit sets.
   - Pack each draw into one 64-bit integer.
   - Hamming distance is then popcount(xor), summed over the E draws.
2. **Library for target t + 1:** all past (state at s, draw at s + 1) pairs with s + 1 <= t. This is strict walk-forward
   with no look-ahead.
3. **Neighbours:** the k = E + 1 nearest library states. Ties at the boundary distance are included with equal
   fractional weight, or by seeded random selection; pre-declare which.
4. **Votes:** each neighbour's successor draw votes for its 7 numbers, weighted exp(-d / d_min), the Sugihara-May
   weighting (guard against d_min = 0).
5. **Pick** the top 7 by weighted vote. Ties are broken by seeded random draw.

**For S1 (Powerball pick):** the same method on the scalar S1 delay vector (S1(t), S1(t-1), ..., S1(t-E+1)), with
Euclidean distance. Neighbours' successor Powerball values vote; pick the top value.

**Settings**

- Primary setting pre-declared as E = 2, tau = 1 (consecutive weeks).
- Also report E = 1, 3 and 4 in full as secondary, never selecting the best after the fact.
- Burn-in: no predictions before 52 draws.

**Skill measures**

- For prediction: the project's standard scoring, as for Method A.
- For the dynamics diagnosis on S1 and S2 (the Sugihara-May test):
  - the correlation rho between predicted and actual values;
  - mean absolute error relative to the naive "training mean" forecast.
- Report skill against E (and against forecast horizon 1-3 draws). A genuinely deterministic system shows skill that
  declines with horizon; noise shows none at any horizon.

**Optional (secondary): S-map on S2**

- Test whether skill improves as the locality parameter theta rises above 0.
- Improvement indicates state-dependent (non-linear) dynamics.
- Include only if cheap to add once B1 exists.

**An expected weakness, recorded in advance**

- Two fair 7-from-35 draws share on average 1.4 numbers, so Hamming distances cluster tightly around 11.
- "Nearest" past states are therefore barely nearer than random ones. This is the curse of dimensionality, and it is why
  E is kept small.
- If B1 shows no skill, this weakness is part of the honest interpretation. If it does show skill, leakage is the first
  suspect (section 4.9).

##### 4.6 B2 - Forbidden ordinal patterns - diagnostic

1. **Series:** S1 and S2 (and S4 if adopted).
2. **Orders:** d = 3, 4, 5, with tau = 1.
   - d = 6 is excluded: 720 patterns over ~440 vectors gives under one expected count per pattern, so about half would
     be "missing" by chance.
   - At d = 5 (120 patterns, about 3.7 expected each) about 3 patterns are expected to be missing by chance alone.
   - At d = 4 (24 patterns, about 18 expected each) a missing pattern would be remarkable.
3. **Tie rule (pre-declared).**
   - Equal values are ranked by order of occurrence; this is the common convention.
   - Under the null, ties are frequent for S1: about 27% of 4-value windows and about 42% of 5-value windows contain at
     least one tie.
   - Run a sensitivity version that drops tied windows, and report both.
4. **Statistics:**
   - (i) the number of missing patterns;
   - (ii) normalised permutation entropy H in [0, 1];
   - (iii) the chi-square of pattern counts.
   - All are compared with at least 10,000 simulated fair histories run through the identical pipeline, including the
     identical tie rule. This makes tie-induced bias appear equally in the null and cancel.
5. **Nesting check (key discriminator).**
   - A genuinely forbidden pattern at order d forces every order-(d + 1) pattern containing it to be forbidden too, so
     true forbidden patterns propagate and grow in number with d.
   - Chance misses do not nest consistently.
   - Report whether any pattern missing at d = 4 has all its d = 5 extensions missing.
6. **Optional predictive use (secondary):** given the last d - 1 values, rank next-value regions by how
   under-represented each continuation pattern is. This is only worth building if B2 shows a significant missing-pattern
   result.

##### 4.7 Measurement within the project

- **Predictions:** B1 produces one prediction record per target draw (7 main + 1 Powerball), walk-forward, scored by the
  project's standard scoring.
- **Baselines:** the same as Method A (1.4 expected main matches, 0.05 Powerball), plus the score distribution from
  running B1 unchanged on at least 1,000 simulated fair histories.
- **Diagnostics:** B1 skill curves (S1, S2) and B2 statistics, each with simulated-envelope p-values or z-scores,
  reported separately from prediction scores.
- **Forward predictions:** as for Method A.

##### 4.8 Effort and runtime

- **Code:**
  - B1: about 150-250 lines.
  - B2: about 100-200 lines; no ordpy needed, as the ordinal encoding is a few lines of numpy.
  - Reuses the shared fair-draw simulator.
- **Runtime:**
  - B1 per history: about 400 targets x up to about 446 library states x E popcounts, about 10^6 operations; trivial.
  - B1 over 1,000 null histories x 4 values of E: a few minutes in vectorised numpy.
  - Spread across the 3900X's 12 cores via multiprocessing if wanted; each history is independent.
  - B2 over 10,000 null histories: seconds to a minute.
  - Total well under the half-hour budget.

##### 4.9 Expectations and things to watch

- **Expected outcome:** null.
  - Each draw is a separately run physical event.
  - Two machines and possibly several ball sets are in use.
  - Nothing physical obviously carries a "state" from one Thursday to the next.
- **What the data could detect (rough):**
  - The standard error of a forecast-skill correlation over ~400 walk-forward targets is about 1 / sqrt(400) = 0.05.
  - Skill around rho = 0.15 would be about 3 sigma.
  - That is a fairly strong effect; weak memory would go undetected.
- **Things to watch:**
  - *Look-ahead leakage (most important):*
    - Any library pair whose successor is the target draw or later invalidates the result.
    - A positive B1 result should be presumed to be a leakage bug until proven otherwise.
    - Recommended test: run B1 on simulated fair histories and confirm the skill is at chance.
  - *Post-hoc choice of E or k:* report the full pre-declared grid. Never promote the best-looking setting to "primary"
    afterwards.
  - *Ties:* see section 4.6. Never interpret missing patterns in S1 without the matched simulated null.
  - *Sorted versus drawn order:*
    - Published sorted results destroy the within-draw time order.
    - S3 is unaffected, because it uses sets.
    - S4 depends on drawn order being available.
  - *Machine switching:* if per-draw machine identity is ever available, it is a natural split. Dynamics, if any, would
    live within one machine's sequence.

---

#### 8. References (for provenance; not required reading)

- Amigo, J. M., Zambrano, S., Sanjuan, M. A. F. (2007). True and false forbidden patterns in deterministic and random
  dynamics. Europhysics Letters 79, 50001.
- Bandt, C., Pompe, B. (2002). Permutation entropy: a natural complexity measure for time series. Physical Review
  Letters 88, 174102.
- Bohigas, O., Giannoni, M.-J., Schmit, C. (1984). Characterization of chaotic quantum spectra and universality of level
  fluctuation laws. Physical Review Letters 52, 1.
- Brody, T. A. (1973). A statistical measure for the repulsion of energy levels. Lettere al Nuovo Cimento 7, 482.
- Eckmann, J.-P., Ruelle, D. (1992). Fundamental limitations for estimating dimensions and Lyapunov exponents in
  dynamical systems. Physica D 56, 185.
- Grassberger, P., Procaccia, I. (1983). Characterization of strange attractors. Physical Review Letters 50, 346.
- Lorenz, E. N. (1969). Atmospheric predictability as revealed by naturally occurring analogues. Journal of the
  Atmospheric Sciences 26, 636.
- Montgomery, H. L. (1973). The pair correlation of zeros of the zeta function. Proceedings of Symposia in Pure
  Mathematics 24, 181.
- Odlyzko, A. M. (1987). On the distribution of spacings between zeros of the zeta function. Mathematics of Computation
  48, 273.
- Packard, N. H., Crutchfield, J. P., Farmer, J. D., Shaw, R. S. (1980). Geometry from a time series. Physical Review
  Letters 45, 712.
- Sugihara, G., May, R. M. (1990). Nonlinear forecasting as a way of distinguishing chaos from measurement error in time
  series. Nature 344, 734.
- Takens, F. (1981). Detecting strange attractors in turbulence. Lecture Notes in Mathematics 898, 366.
- Theiler, J., Eubank, S., Longtin, A., Galdrikian, B., Farmer, J. D. (1992). Testing for nonlinearity in time series:
  the method of surrogate data. Physica D 58, 77.
- Zunino, L., Olivares, F., Scholkmann, F., Rosso, O. A. (2017). Permutation entropy based time series analysis:
  equalities in the input signal can lead to false conclusions. Physics Letters A 381, 1883.
- Lotterywest media releases, 12-13 April 2018: Powerball format change to 7 from 35 plus 1 from 20, first draw Draw
  1144 on Thursday 19 April 2018.



### D.4 Other historical research avenues (provisional identities)

Source: `doc/GASI_thought_experiments/GASI_thought_experiments_possibly_unexplored_areas.md`, Framework 4
and Phase 2, and the corrections and historical disposition in the Methods A/B proposal section 2.3.
These remain visible, without silently reinstating the source's rejected claims or assigning a development order.

**E_69 (temporary) - Topological data analysis / persistent homology.** Represent draw observations as points
in a declared feature space, examine the persistent connected components, loops or other topology across a
range of scales, and compare any proposed structure with suitably matched fair histories. The original
proposal envisaged a seven-coordinate point cloud and possible ripser or giotto-tda tools. The follow-up
A/B proposal deferred it because small samples in high dimensions may be dominated by sampling noise and
the dependencies are heavier. A defensible metric, representation, control and mapping (if any) from
diagnostic to next-draw ranks remain open. This is not an established low-sample-size advantage.

**E_70 (temporary) - Algorithmic information / normality in multiple bases.** The GAIS proposal contemplated
unusual information/compressibility and normality-based diagnostics. The A/B follow-up set it aside as
requiring more observations; the original claim about Solovay-Strassen is erroneous (it is a primality
test, not a normality test). Investigate only if a distinct and well-defined representation and experiment
can be justified; distinguish it from E_41's context-tree/compression prediction and other existing
information-theory methods. This temporary identity is for retention and discussion, not a new accepted
predictive method.

### D.5 E_71 (temporary) - Pattern-spotting by non-local means (NL-means) - LAST

Source: `exchange/OWNER_REMINDERS.md`, R-002. The owner places this idea last, superseding the old reminder
about its timing after wave 3. It is deferred, not rejected. NL-means is an image-denoising technique that
averages pixels using similarities between surrounding patches, including patches far away in the image.
Ideas originally retained for discussion:

- What: discuss, even if only to record why it is set aside, whether non-local means (NL-means, an
  image denoising method that averages each pixel with others anywhere in the image whose
  surrounding patches look alike) or a similar "non-local" technique could say anything about the
  draws. Ideas to discuss:
  - viewing the draw history in different ways: as a series of images over time, as one large image
    (draws by numbers, for example), or other imaginative arrangements;
  - applying NL-means or similar to those views, and seeing whether any structure (edges, repeated
    patches, anything) emerges that fair draws would not produce;
  - whether any such structure could be turned into a testable way of ranking numbers for the next
    draw;
  - whether it suggests some other oddball method that is easy to code.
  The owner's own view: probably not feasible, but worth discussing and recording either way.

A future design would need a causal representation of historical observations, a patch-similarity rule and
a means of turning any discovered structure into testable next-target rankings; these are not yet specified.
No later target may enter a denoised feature or a similarity search for an earlier forecast. No feasibility
or predictive advantage is claimed. This is the last research lead in the inventory by owner direction.

END.
