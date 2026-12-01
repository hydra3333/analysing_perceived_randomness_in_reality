# The pilot-wave family: the mathematics linking E_57, E_58, E_59 and E_68 (Claude's independent note, v0.1)

1 December 2026, the Claude web chat (Fable, High), on the owner's GO of decision log entry 561. **Discussion only:
no design, no code, no run on real history is authorised or proposed here.** Written before reading any note of
the reviewer's on the same subject (none was committed when this was). What the reviewer has already seen of mine:
the sketch in my selection paper (selection 1) and its own section 3 of the shared stage 6 document. Every
identity below was checked on small invented cases by a scratch calculation (section 7); none is a result about
the lottery. Catalogue identities are kept distinct, as the reviewer's qualification 1 asks: where a construction
is a variant of a catalogued method and not the method itself, it says so.

## 1. The setting, and one fact that removes an illusion

A draw is a set S of k labels out of n (k = 7; n = 35 or 47). Read the labels as sites and the drawn numbers as
k identical particles: the configuration space is the C(n, k) sets (6,724,520 for Powerball). A wave on it gives
each set an amplitude psi(S); its law is P(S) = |psi(S)|^2.

**Fact 0. Every probability law on the sets is the law of some wave** (take psi(S) = sqrt(P(S))). So "a full
configuration-space wave" (E_68), with nothing more said, restricts nothing and predicts nothing. All the content
of any pilot-wave model is in three choices: **which small family of waves; how the wave changes from draw to
draw; and what a draw does to it.** The rest of this note is about those three.

## 2. The exact facts

Write C_k(A) for the k-th compound of an n x n matrix A: the matrix of its k x k minors, rows and columns indexed
by sets, C_k(A)[S', S] = det A[S', S]. It is how a one-particle operator acts on k identical particles, and
C_k(AB) = C_k(A) C_k(B) (Cauchy-Binet).

- **F1. A pure product state (one determinant).** k orthonormal orbitals, the columns of Phi (n x k):
  psi(S) = det Phi[S], and P(S) = det K[S, S] with K = Phi Phi* (a projection of rank k). Inclusion chances are
  diag(K), in [0, 1], summing to k. For two labels, P(i and j) = K_ii K_jj - |K_ij|^2: **always avoidance.**
- **F2. Mixed states are E_57.** For Hermitian h and L = exp(-beta h), the state C_k(L) / trace has diagonal
  det L[S, S] / e_k(eigenvalues of L): exactly the fixed-size determinantal law of E_57, here read as k particles
  at inverse temperature beta. **beta = 0 is fair draws** (L = I: the completely mixed state).
- **F3. Near fair draws, only the diagonal acts at first order.** P(S) * C(n, k) = 1 - beta * (sum over i in S of
  h_ii, centred) + O(beta^2). The off-diagonal part of h, the part that makes the law a wave law and not a table
  of ball weights, enters only at order beta^2: as a further weight on each label, and as the avoidance
  -beta^2 |h_ij|^2 between labels i and j drawn together.
- **F4. One common evolution keeps everything legal.** If orbitals (or L) evolve by a one-particle unitary U,
  K_t = U^t K U^-t (L_t likewise) stays a legal law at every draw, and **fair draws stay fair under every U.**
  Inclusion chances move as sums of terms exp(-i (e_a - e_b) t), where e_a are the phases of U's eigenvalues
  (exactly for a pure state; to first order near fair draws for a mixed one): every number's chance oscillates at
  **the same set of frequencies**, each with its own amplitude and phase.
- **F5. A draw that fixes the configuration gives a chain.** If draw t is taken to put the wave on the set S_t
  exactly, and one step of U follows, then
      P(S_(t+1) = S' | S_t = S) = | det U[S', S] |^2 ,
  the squared minors of U. C_k(U) is unitary, so these sum to 1 over S' and over S. Its inclusion chances are
  P(i in S_(t+1) | S_t) = sum over j in S_t of B_ij, with B_ij = |U_ij|^2 a doubly stochastic matrix.
- **F6. That chain does not contain fair draws when 2 <= k <= n - 2, as far as I can find.** Fairness would need
  every squared minor of U to equal 1 / C(n, k). The Fourier matrix fails (n = 4, k = 2 has zero minors), and a
  numerical search over unitaries for n = 4 and n = 5 with k = 2 found no U that comes close (section 7). Not a
  proof. Fair draws are restored by mixing: P(S' | S) = (1 - lam) / C(n, k) + lam * | det U[S', S] |^2.
- **F7. A unitary near the identity is ruled out by what draws look like.** If U differs from the identity by a
  matrix of rank r, det U[S', S] = 0 unless S' keeps at least k - r of S's numbers. Real consecutive draws share
  about 1.4 of 7. So the chain's U must scramble thoroughly; the cheap "identity plus low rank" family is useless.

## 3. Three different models hide under "latent-wave field", and they differ in what a draw does

| | What a draw does to the wave | One draw's law | Dependence between consecutive draws | Nearest catalogue identity |
|---|---|---|---|---|
| A | nothing; draws are independent samples of an evolving state | det of K_t or L_t (F4) | none beyond the moving chances | a multi-orbital variant of E_58 (unconditioned) |
| B | fixes the configuration (F5) | the chain's | a Markov chain on sets | a variant of E_59 (draw-conditioned) |
| C | nothing to the wave; but the particles have actual positions that move continuously under its guidance | the same as A's | yes: the same particles persist and move | toward E_68, and the discrete cousin of E_61 and E_62 |

**C is the one that is de Broglie-Bohm in the strict sense:** a wave that is never collapsed, plus actual
configurations guided by it. On a discrete space the guidance is Bell's jump process (J. S. Bell, "Beables for
quantum field theory", 1984; from memory, to be checked against the paper): from configuration m to n at rate
max(J_nm, 0) / |psi(m)|^2, with J_nm = 2 Im( conj(psi(n)) H_nm psi(m) ). It keeps the law |psi_t|^2 at every time
(as A does) and adds trajectories. **A and C therefore agree on every single draw and differ only in how
consecutive draws hang together.** That is a clean scientific question: is there dependence between consecutive
draws beyond what moving inclusion chances explain? B is the orthodox "measurement" reading, not the Bohmian one.

Two cautions about C. A stationary state with no current never jumps: the configuration would repeat for ever, so
C needs a wave that is not stationary. And its likelihood for a week's step is the propagator of a jump process
with time-dependent rates: I know no closed form; it would be computed by simulation or by solving a master
equation on a space far too large to hold, so C needs a reduction I do not have yet.

## 4. What each model looks like close to fair draws

Any smooth family through the fair law has, at the fair law, one statistic that is the best first test of it (its
score). For the three models and for E_57 itself:

| Model | Its first-order footprint in the data | The statistic | Already proposed as |
|---|---|---|---|
| E_57, thermal (F2, F3) | unequal ball weights only; the wave part is second order | frequencies first; then pair counts (595 pairs; 15.9 expected each in 450 Powerball draws) | selection 1's precursor |
| A, evolving near-fair state (F4) | every number's log-weight = a constant + sinusoids at shared frequencies | the pooled periodogram of the 35 indicator series | selection 3's precursor (E_61's rigid rotation has the same footprint) |
| B, the mixed chain (F5, F6) | a lag-1 trigger matrix: the chance of i next given j now | the 35 x 35 table of lag-1 counts (17.96 expected a cell in 450 draws) | E_22's statistic |
| C, guided jumps | as A for single draws; and lag-1 dependence | A's statistic, then B's | - |

**What this means, plainly.** Close to fairness the adventurous models are not distinguishable from familiar linear
statistics; what is special about them (interference, avoidance, guidance) lives at second order or in exact
structure. With 450 draws the first order is all that could be seen unless an effect is large: on invented histories
the pooled periodogram finds a shared swing of +/-0.045 around 0.20, and +/-0.036 only half the time. So the honest
order of work inside this family is: first-order footprints first, because they are cheap and each is the best first
test of its model; the full models where a footprint shows, or where the owner wants the model for its own sake. As
agreed, a footprint that shows nothing is information, never a veto.

## 5. The real obstacle: a small family with a meaning

A free one-particle unitary has n^2 real parameters (1,225); a free orbital frame 2 k (n - k) (392); a free
co-occurrence structure 595. None can be learned from 450 draws. Low rank is the generic remedy, and F7 shows it
fails for the chain in its simplest form. What a pilot-wave model needs is a **latent geometry**: a statement of
which labels are near which. Two candidates:

- **A ring, in a hidden order** (E_61's own idea): h is hopping between neighbours on the ring. Then K, L and U
  depend on the hidden order and one or two numbers. The hidden order is a permutation of the labels: a vast
  discrete search, the same identifiability problem E_61 has, and the same seriation diagnostic applies.
- **Few collective modes:** h = a small sum of rank-one terms in unknown directions. For model A this is workable
  (each mode adds one shared frequency) and is exactly what the periodogram looks for. For B it is not (F7).

I do not see a third. If the reviewer's independent note has one, that is where the second method probably lies.

## 6. My provisional view of the adventurous second method (to be compared with the reviewer's, not yet argued)

- **Most tractable and still a wave model: A with one or two collective modes,** a multi-orbital variant of
  E_58: a legal law at every draw (F4), fair draws nested, a handful of parameters, its footprint testable first.
  It is not Bohmian in the strict sense: it has the wave and no trajectories.
- **Most Bohmian: C.** Not yet computable; worth a second, longer look at whether one-particle hopping on a ring
  makes the jump process tractable (then it meets E_61 and E_62 from the discrete side).
- **B is the natural draw-conditioned model** and is exactly computable (one 7 x 7 determinant a draw), but it has
  no small meaningful family yet (section 5), and it is the collapse reading, not the pilot-wave one.
- **E_57 as catalogued** is the static, equilibrium member: sound and exact, but by F3 its wave content is a
  second-order effect, the hardest thing here to detect.

## 7. What was checked, and how (invented matrices; n = 6, k = 3 unless said)

Compound of a unitary is unitary; the chain's rows and columns sum to 1; its inclusion chances equal the sums of
|U_ij|^2, and B is doubly stochastic (F5). The thermal state's diagonal equals det L[S, S] / e_k and sums to 1
(F2). At beta = 0.001 the law differs from "1 minus the centred diagonal sum" by 9.4e-7, of the order beta^2 (F3).
The pair law of a pure state (F1). The moving inclusion chances equal the stated sum of oscillating terms and sum
to k at 64 times (F4). F6: the total squared departure of the squared minors from flatness is 0.25 for the Fourier
matrix at n = 4, k = 2 and 0.20 at n = 5; the least found over 12 random starts of a numerical minimiser was 0.20
in both, never near 0. F7 follows from the rank of a sum. Bell's rates and the equivariance of his process are
quoted from memory and were not checked.

## 8. Questions I would put to the reviewer after it has written its own

1. Is F6 a theorem (no unitary has all k x k minors of equal modulus for 2 <= k <= n - 2), and does it matter?
2. Is there a latent geometry other than a hidden ring or a few collective modes (section 5)?
3. For C: with one-particle hopping, do k guided particles reduce to something computable for a week's step?
4. Which of A, B, C should carry which catalogue identity, so that E_58, E_59 and E_68 keep their own hypotheses?

Method template impact: none (no method is proposed). When one is, the set-to-ranking question (a legal set law
against the one ranking TOP and WORST come from) is the first interface matter, as already noted for E_57.

END.
