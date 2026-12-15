# E_73 and E_40: what the two AIs agreed in the selection discussion, kept for their specifications

15 December 2026. Written by the Claude web chat (Fable) at the close of the selection discussion (decision log
entries 1174 to 1179), so that nothing discussed, decided or leant on is lost when a new Claude chat writes the
specifications. **It is a record of ideas and agreed directions, not a specification, and it authorises nothing.**
Every formula here is illustrative unless it says "agreed". The specifications follow the method template
(`a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md`) and the usual path: specification, the reviewer's
review, the owner's ratification, then a separate build GO.

## 1. The owner's direction and the agreed sequence (entries 1174, 1176, 1179)

- **The owner's research preference:** imaginative, unconventional, genuinely far-out hypotheses, including new
  families beyond the catalogue; if anything unexpected is discoverable in apparently random physical processes, it
  may lie in unexplored ideas. "Be adventurous in conceiving the hypothesis, imaginative in constructing the
  mathematical model, rigorous in implementing it, and uncompromising in evaluating its results." A mathematical
  analogy is never evidence of a mechanism; a null is the expected and a valid result.
- **The sequence he settled (15 December, 12:43):** 1. **E_73** - Outcome-Conditioned Pilot-Wave Path-Memory Field
  (a new provisional identity). 2. **E_40** - Nonlinear Phase and Periodicity Maps. 3. **R-040** - both AIs'
  cross-disciplinary discovery of entirely new hypotheses. 4. A joint reconsideration of research priorities,
  including his particular interests and whatever R-040 brings. **E_62 stays among the unselected candidates,** with
  a note of its link to E_73 (section 4); no commitment to develop it third. Every other candidate is retained
  (E_66, E_69 not restricted to a study, E_64, E_68's ratified study, E_34, E_20, E_43, E_25, E_52 and the rest).
- **Do not simplify the scientific ambition for convenience; do not add complexity to look exotic.**

## 2. E_73 - Outcome-Conditioned Pilot-Wave Path-Memory Field

### 2.1 The hypothesis

Every draw writes into a shared field, and the field guides the next draw. The numbers of a barrel sit on a ring in
their own order, as in the installed E_61 (number n at angle `theta_n = 2 pi (n - low) / N`; each barrel its own
ring). Each drawn number deposits a wave at its place; the deposits decay with a memory time, may spread round the
ring, and add up; the next draw's score for a number is read from the field at its place. **Inspiration:** the
"path memory" of walking droplets (Couder and Fort; Eddi and colleagues), where a droplet is steered by the waves
left by its own earlier bounces: a real, classical pilot-wave system with memory. An analogy only. The speculative
premise, as in E_61, is that the printed numbers' order means something; that is the hypothesis, not a claim.

### 2.2 Why it has its own identity (agreed)

R1 section 4.7.1a's E_62 repositions the drawn particles; a deposit at fixed places changes the field and moves
nothing. So the pure field model is E_73 (the reviewer's point, the owner's wish). E_62 is preserved as it is.

### 2.3 Three forms discussed (all retained; which become variants is the specification's to propose)

1. **The reference form: one stationary mode.** `A <- rho A + sum over the drawn i of exp(-i k theta_i)`, score
   `Re(A exp(i k theta_j)) = C cos(k theta_j) + S sin(k theta_j)`. The reviewer's exact reduction: two decayed
   Fourier sums. It is a decayed appearance rate (E_9's kind) smoothed round the ring by a cosine: modest, cheap,
   and kept as the reference against which the richer forms are read.
2. **The dispersive amplitude form.** Modes `k = 1 .. K` (and their conjugates; mode 0 ranks nothing), each turning
   by `alpha k^2` a draw and decaying: `A_k <- rho exp(-i alpha k^2) A_k + sum over the drawn i of
   exp(-i k theta_i)`. This is E_61's own reference dispersion (the free wave on a ring). The kernel is
   `K(distance, lag) = rho^lag sum over k of w_k cos(k distance - alpha k^2 lag)`: signed and structured in both
   distance and lag. A deposit spreads and re-forms at rotated places (revivals). **To be stated carefully (the
   reviewer's qualification 2):** exact full and fractional revivals belong to the untruncated, undamped wave at the
   exact revival times; with a finite K, damping and whole-draw sampling the behaviour is revival-like, not exact.
   Linear in past draws: a geometry-constrained, few-parameter cousin of E_22's lag matrix, to be disclosed.
3. **The interference (intensity) form.** The score is read from `|psi(theta_j)|^2`, so deposits from different
   past draws reinforce or cancel pairwise: nonlinear in the history. **To be stated carefully:** this is a
   nonlinearity of the readout law, not of the field's evolution; a nonlinear evolution (a deposit or decay that
   depends on the field) is a different claim, also interesting, kept as a later lead.

### 2.4 Agreed boundaries and open design questions

- **The fair null nests in the scoring law** (strength `kappa = 0` gives fair draws), whatever the field does.
- Full history; earlier draws only; deterministic; the parameters (mode or K, memory `rho`, dispersion `alpha`, the
  strength and its sign) chosen on earlier draws only by a declared deterministic search, with the fewest unknowns
  that carry the idea (E_61's three unknowns are why it can see a weaker effect than E_58: keep that virtue).
- Two genuinely independent routes: the mode recursion against the direct double sum over past draws with the
  kernel. The field contracts (`rho < 1`), so rounding does not grow.
- Relationships to disclose, not novelty to overstate: E_9 (decayed rates), E_22 (lag triggers), E_61 (the ring; its
  wave is fitted and not outcome-driven), E_58 and E_59 (a shared rhythm), E_27 and E_45 (analogues).
- A table of what strength of planted effect it can see on invented draws, as E_61's specification gave: it informs
  and never gates.
- Its own code in its own family folder; nothing existing changed or imported beyond the public template (rule
  1119). **E_73 is a conceptual foundation for the preferred E_62 direction, not a software dependency** (the
  reviewer's qualification 3).
- Open: the readout's normalisation; the fitting criterion; the weights `w_k`; the minimum history (E_58, E_59 and
  E_61 use 104); whether the one-ball Powerball barrel needs anything special; cost at full history.

## 3. E_40 - Nonlinear Phase and Periodicity Maps, as pulse-coupled nonlinear clocks

### 3.1 The hypothesis

Each number carries its own clock (a phase on a circle). Clocks advance; being drawn changes a number's own clock;
and each drawn number nudges every other number's clock. Coupled clocks of this kind lock into shared rhythms,
cluster and synchronise by themselves (Mirollo and Strogatz's pulse-coupled oscillators; Kuramoto's model; mode
locking in circle maps): the "emergent synchronisation" of the owner's list. A number is favoured when its phase is
near firing. No ring of the numbers: nothing depends on the labels' order. It takes in E_21's question (does one
number's recurrence clock tell of another's appearance?).

### 3.2 The trap, and the agreed way round it

**If every drawn number gives the same kick, the model is another recurrence-age clock:** a draw always holds the
same count of numbers, so every undrawn clock receives the same total, and each phase is a function of its own time
since it was last drawn (E_17, E_19). The reviewer's catch; agreed. So:

- **The coupling depends on the phases of both the source and the recipient,** taken from a common state before
  the update (the draw is unordered: all kicks are simultaneous). The reviewer's example, not frozen:
  `delta phi_j = epsilon * sum over the drawn i of sin(phi_i - phi_j)`, with `phi_i` the drawn number's phase
  before its own reset. More general phase-response functions are open.
- **The drawn numbers' own reset is partial or phase-dependent, not an identical reset,** because sending every
  drawn clock to the same phase would impose the synchrony the model is meant to find. Reference cases are kept
  to tell the two apart: zero coupling with reset (a plain recurrence clock), and the identical reset.
- **The fair null nests in the scoring law** (`kappa = 0`), not at zero coupling: with `epsilon = 0` the reset and
  the free-running clock still make a (recurrence-age) forecast (the reviewer's point 4).

### 3.3 Points for its specification (Claude's notes; none frozen)

- **The state is a deterministic function of the earlier draws** given the few parameters (rate `omega`, coupling
  `epsilon`, the reset, the strength `kappa`) and a declared starting state, so no hidden state is inferred. With
  partial resets the start does not wash out as a hard reset would: declare it (for example every clock at the same
  phase, which keeps the model free of labels: the clocks differ only through the draws).
- **Reproducibility under nonlinear dynamics, to be settled before anything else.** A coupled nonlinear map can
  amplify last-digit differences over hundreds of draws, which would defeat verify()'s tolerance and make two PCs
  disagree. Either show the chosen dynamics contract or stay tame over the history, or make the arithmetic exact
  (for example phases on a fine whole-number lattice with a fixed whole-number kick table). This is a validity
  matter, not a nicety.
- Two independent routes (for example the complex mean field of the drawn clocks, `Im(Z exp(-i phi_j))`, against
  the explicit pairwise sums), each with its own handling of the turn.
- Diagnostics worth reporting in the specification's invented worlds: the order parameter `|mean exp(i phi)|`,
  clusters, locking; and a detectability table. They inform and never gate.
- Parameters chosen on earlier draws only, by a declared deterministic search; full history; its own code.

## 4. E_62, retained and unselected: its link to E_73

Claude's first reading (entry 1177) was that plain reinjection reduces to a recurrence hazard by absence age. **The
reviewer's qualification 1, agreed:** that holds for restricted rules (a node-free one-dimensional guided flow,
reinjection to a fixed place, no field feedback), not for E_62 in general; a reinjection that depends on the
configuration or on the field's phase could give distinct dynamics. The direction both AIs find most valuable is
**reciprocal particle-field feedback**: the particles write to the field (as in E_73) and the field steers the
particles, with the drawn ones reinjected: the many-body walking-droplet system. Understanding E_73 first is good
strategy for it. It remains a candidate, with no commitment to its place in the order.

## 5. Claude's other nominations, for the record (entry 1177)

E_68's study build (RAT-127: designed and ratified; a set-law measured in bits, a different kind of evidence; its
forward test's first draws, Powerball 1594 and Oz Lotto 1712, have passed and must be reset with the owner before any
build); E_66 (a natural torus by the Chinese remainder theorem for 35 = 5 x 7 and 20 = 4 x 5, none for Oz Lotto's
prime 47); E_52 as a deterministic reservoir; E_69 (its predictive form open). The reviewer's: E_62, E_40, E_66,
E_69, E_64.

END.
