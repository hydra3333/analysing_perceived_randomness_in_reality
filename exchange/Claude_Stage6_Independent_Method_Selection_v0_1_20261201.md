# Roadmap stage 6: Claude's independent selection of five methods (v0.1)

1 December 2026, the Claude web chat (Fable, High), at the owner's direction of 14:19 (decision log entry 551).
**Status: a nomination for discussion. Nothing is decided, designed or authorised by it.** No method is excluded;
NL-means (E_71) stays last; the owner decides the order after the three of us have discussed.

**Independence.** Made from the catalogue alone: R2 v0.5 section 7, R1's section 4.7 as kept in the operations
manual's Appendices C and D, and decision log entry 405. Not opened before or while choosing: the reviewer's
selections, the future-priorities draft of 25 November, and the reviewer's new-method workflow paper.

## 1. What I looked for

All 40 built variants ask one kind of question: does a single number's own history (its frequency, its gaps, a
curve through its occurrences) say anything about that number next time? Each number is scored on its own, the
draws are read as unordered sets, and no method reads how the numbers of one draw relate to each other, how one
number's appearance relates to another's later, or the order the balls came out in. So "potential for unexpected
discovery" is, to me, mostly a matter of **which kinds of relationship have never been looked at**:

- (a) the structure of a whole draw as a set (which numbers come out together);
- (b) the drawn order (the datum closest to the machine; the results files keep it, no built method reads it);
- (c) coupling between different numbers across draws (one shared hidden state);
- (d) any finite pattern at all in the recent history, without naming it in advance.

The expected outcome of every one is still a carefully measured null. Histories are short: 450 Powerball draws
(1144 to 1593) and 237 Oz Lotto draws (1474 to 1710), so only pooled, low-dimensional structure is detectable.

## 2. The five, in order of scientific interest and potential for unexpected discovery

### 1. E_57 Fixed-Size Determinantal Seven-Set Model (and through it E_58, E_59, E_68)

- **Rationale.** The first model of a whole draw: an exact, legal, normalised probability for every seven-set, with
  fair draws nested at L = I. It is also the tightest de Broglie-Bohm link in the catalogue, by a standard fact
  (Macchi 1975): **the squared modulus of an antisymmetric wave of k particles on n sites is exactly a
  determinantal law.** Seven "particles" on the 35 labels, in seven orthonormal orbitals Phi (35 x 7), give
  P(S) = |det Phi[S]|^2 = det K[S,S] with K = Phi Phi*. So E_57 is the equilibrium (Born) statistics of an E_68
  configuration-space wave. If the orbitals evolve under one common unitary, K_t = U^t K U^-t, that is E_58 with
  the legal seven-set law built in: diag(K_t) are inclusion chances in [0, 1] that sum to exactly 7, which answers
  R1's "crucial sample-space requirement" without an invented selection rule. A general L (and L = I, the fair
  case) is a mixture of such waves, a mixed state. (Checked numerically on a toy case, 3 on 8 sites: the set
  chances sum to 1, the marginals are diag(K), and both survive a unitary step.)
- **Speculative predictive potential.** A fixed kernel moves no number's long-run rank beyond its frequency. What
  it changes is **which numbers go on one ticket together**: joint structure alters the spread of the hit count,
  not its mean, and the project's hit-rate, division, rarity and run measures read exactly that spread. The evolving
  form (E_58) would move the marginals from draw to draw as well. Limit, said plainly: a determinantal law can
  express only mutual avoidance, never attraction.
- **Effort.** High for a general kernel; medium for a low-rank one (a 35 x r feature matrix, r of 1 to 3, plus a
  diagonal), fitted on N-1 draws. Needs a decision on how a set law becomes the one ranking TOP and WORST come
  from (a greedy most-probable-set ranking fits today's interface; a native joint selection does not exist yet).
- **Precursor.** The 595 pair co-occurrence counts against their exact fair chance (42/1190 a draw; 15.9 expected
  in 450 draws), and the eigenvalues of the centred co-occurrence matrix against simulated fair histories. It
  says cheaply whether there is any set-level structure and its sign: avoidance points here, attraction to E_23
  and E_61. Oz Lotto is thin for this (1,081 pairs, 4.6 expected each).

### 2. E_31 Plackett-Luce Sequential Selection (with E_29 and E_30: the drawn order)

- **Rationale.** The order the balls came out in is the only datum nearer the machine than the set itself, and it
  carries log2(7!) = 12.3 bits a draw on top of the set's 22.7 that nothing built has read. Any mechanical cause
  (a ball's weight or wear, how the balls are loaded, incomplete mixing) must act through the order of extraction.
  I rate this the likeliest place for a real, mundane, unexpected finding.
- **Speculative predictive potential.** Under Plackett-Luce a "stronger" ball is both drawn more often and drawn
  earlier, so the order sharpens the estimate of each ball's strength beyond frequency alone; that feeds straight
  into the inclusion ranking. E_30's question (does the ball just extracted bear on the next one) predicts sets
  only if it also makes numbers co-occur, which links back to selection 1.
- **Effort.** Medium. The likelihood is closed-form and the fit well behaved (Hunter 2004, an MM algorithm). The
  engine's reader already offers the drawn-order view; no living method uses it and the template's proof does not
  check it, so the first such method extends the proof. To confirm at design: no engine file changes.
- **Precursor.** Two tests with an **exact** null, by shuffling the order within each draw (every order of a fair
  draw's seven is equally likely, whatever the set): each ball's positions against uniform on 1 to 7, pooled; and
  the mean difference between consecutively extracted numbers. They hold even if inclusion were biased.

### 3. E_61 Guided-Particle Circulation Model (then E_62; leads E_63 to E_66)

- **Rationale.** The catalogue's most literal pilot-wave construction, and the owner's particular interest: hidden
  positions on a ring, one shared guiding wave, a capture region. Its scientific content is that **one hidden flow
  would couple every number's recurrences**, a structure no per-number method can see, and that numbers would hold
  a fixed hidden cyclic order.
- **Speculative predictive potential.** High if true (who is near the capture region next draw is the forecast),
  and the claim is falsifiable. The risk is identifiability: 35 hidden positions and the field from 450 draws.
- **Effort.** High: a non-convex fit of hidden positions at every origin; it needs seeds or a fixed deterministic
  optimiser (seeds are documented in the template, not built), a fixed budget, and benchmarking first.
- **Precursor.** Its own simplest case. With one Fourier mode the flow is a rigid rotation, and then every number's
  propensity is a sinusoid in the draw number with **one common frequency** and its own phase. Test: the pooled
  periodogram of the 35 centred indicator series (Method A's A5), its largest peak against simulated fair histories.
  Power, checked on invented histories of 450 draws: a shared swing of the inclusion chance of +/-0.045 around 0.20
  is found 97 times in 100 at the 1 per cent level, +/-0.036 about half the time; smaller swings are missed. A
  second, cheaper look: can the numbers be laid on a ring so that neighbours co-occur (the leading eigenvectors of
  selection 1's matrix)? Neither replaces the full model; non-rigid flows need it.

### 4. E_41 Context-Tree and Compression Prediction (E_70 is its information-theoretic reading)

- **Rationale.** The net for what nobody thought to name. Context-tree weighting (Willems, Shtarkov and Tjalkens
  1995) predicts as well, in the long run, as the best finite-context rule of any shape, with a proven bound on
  what it loses. It generalises the built hazard methods (which condition on one thing, the absence age) to every
  pattern of the recent draws.
- **Speculative predictive potential.** Whatever any fixed-memory rule could have, less a known learning cost. With
  15,750 pooled indicators (35 x 450) only contexts of depth about 6 to 8 can be learned.
- **Effort.** Medium: exact integer or rational arithmetic, deterministic, the unordered view; it fits the accepted
  template as it stands. One design point: turning per-number chances into a legal seven-set law.
- **Precursor.** Its running likelihood ratio against fair draws. When the method's set chances are legal and
  normalised, that ratio is a non-negative martingale of mean 1 under fair draws, so by Ville's inequality the
  chance it ever exceeds 1/a is at most a: **evidence valid at every draw, exact, with no simulation.** The
  Powerball barrel (one of 20) is the cleanest first case. It is the sequential cousin of MR12.

### 5. E_45 Delay-Embedded Nearest-Analogue Forecast (the owner's Method B; E_27 is its one-draw case)

- **Rationale.** Memory of whole situations: find the past draws whose recent history most resembled now, and read
  what followed (Lorenz's analogues; Sugihara and May 1990). With it, the forbidden ordinal patterns diagnostic.
  It is the non-parametric partner of selection 3: any low-dimensional deterministic component, with no model.
- **Speculative predictive potential.** Low a priori, and for a known reason recorded in the proposal: two fair
  draws share 1.4 numbers on average, so the "nearest" past draws are barely nearer than random ones. A null here
  would still be informative, and it is the owner's own idea.
- **Effort.** Low to medium: integer overlaps, deterministic, the unordered view; fits the template unchanged.
- **Precursor.** Over all pairs of past draws: does the overlap of two draws predict the overlap of the draws
  that followed them? One correlation, against simulated fair histories; and the ordinal pattern counts of the
  draw sum at orders 3 and 4.

**Close behind:** E_22 Lagged Event-Trigger Matrices in low rank (the linear shadow of E_59); E_60 Post-Change
Relaxation (the cheapest pilot-wave lead, and both games' histories begin at a change); E_62.

## 3. What I would develop first in practice

**E_45, with E_27 as its first variant; different from my curiosity ranking.** Reasons: it is the first real use of
the accepted method template and of the workflow from specification to review, so the first method should fit the
template unchanged (unordered view, deterministic, a score for every number, both games, no engine change and so no
rebuild); it is the cheapest; it is the owner's own Method B, long carried; and it opens kind (c) at once.
E_41 would be my second for the same practical reasons and far more reach. The three most interesting (E_57, the
drawn order, E_61) each need one thing designed first (how a set law becomes a ranking; the proof for the drawn-order
view; seeds and a fitting budget), and each has a cheap precursor that could be specified and reviewed as a small
diagnostic in the meantime.

## 4. Cautions that apply to all five

- Each precursor is a look at the real history. It should be declared before it is run, run by a reviewed
  program, and counted when the forward results are read; anything worked out in a chat is "suggestive" only.
- Games are never pooled; N-1 isolation as always; TOP and WORST from one ranking; draw number the only time axis.
- Method template impact: E_45 and E_41 none; E_31 extends the proof to the drawn-order view; E_57 needs the
  set-to-ranking decision (or a native joint selection); E_61 needs seeds or a fixed optimiser and a budget.

END.
