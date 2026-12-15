# R-040, turn 1: Claude's independent ideas (five hypotheses, one page each)

16 December 2026. The Claude web chat, **on Fable (High)**. R-040 (decision log entries 1175, 1204, 1205): both AIs
conceive entirely new hypotheses; turn 1 is each AI's own paper. **Written without sight of the reviewer's turn 1
paper.** (Its commit `62c6b97` reached the repository while this was being written; I saw only its one-line subject,
which says it holds four hypotheses, and have not opened the file or its diff.) Ideas only: this authorises no
specification, code or run. No lottery result was read or searched for; every number below is arithmetic from the
barrels' sizes (35 and 7, 20 and 1, 47 and 7) and history lengths of about 450 and 240 draws. Citations are from
memory and are to be checked before any specification.

## The frame every idea uses (so that a page can be a page)

- **Forecast:** for one barrel and one target, a float score for every number, from that game's earlier draws only
  (N-1, by draw number, games never pooled, no dates, nothing random). One ranking gives TOP and WORST.
- **The law and the fair null:** each idea defines features `f_t(j)` of number j built from draws before t and
  centred over the barrel. The legal reading is the product-weight law of E_58, E_73 and E_40: a set S has weight
  `exp(kappa . sum over j in S of f_t(j))`. **`kappa = 0` is fair draws whatever the features do.** `kappa` is
  estimated by one Newton step from forward evidence (`G = sum over t of the features of the numbers drawn at t`,
  `V` its fair covariance, `kappa = V^-1 G`); the score is `kappa . f_(T+1)(j)`. The sign is learned, so each idea
  covers its own inverse: "anti-prediction" needs no separate family.
- **Nothing found** means: hits at chance on fair histories by construction; a small `G . V^-1 G`; and the method's
  ordinary record under the existing measures. No synthetic result gates anything.
- **Second check:** each idea names a second route written differently; the tolerance and tie rules of E_73 and
  E_40 would apply, or exact whole numbers where the idea allows them.
- **Rule 1119 holds for all five:** a family of its own files, numpy and the standard library, no engine change.

## Idea 1. Time's arrow: probability currents, their circulation, and the dominant vortex

**Source:** stochastic thermodynamics (broken detailed balance, entropy production: Seifert 2012); combinatorial
Hodge theory (Jiang, Lim, Yao and Ye 2011, "HodgeRank"); spike-timing-dependent plasticity (Bi and Poo 1998).

**Hypothesis.** The sequence of draws has a direction in time. A process in equilibrium looks the same run
backwards: "i then j" is as common as "j then i". A driven process carries net currents round closed loops (i
tends to precede j, j to precede m, m to precede i). Fair draws, and also every static bias however large, every
within-draw structure, and every symmetric lagged effect, are reversible in this sense and carry no current.

**Mathematics.** With `x_t(i)` the 0/1 indicator, the current matrix is antisymmetric:
`F(i,j) = sum over t < T of rho^(T-1-t) [ x_t(i) x_(t+1)(j) - x_t(j) x_(t+1)(i) ]` (rho = 1: whole numbers).
On the complete graph of the numbers the Hodge decomposition is closed-form. The gradient part has potential
`phi(j) = (1/n) sum over i of F(i,j)`, which works out to `k/n` times a discounted sum of `x_(t+1)(j) - x_t(j)`:
**a function of the number's own history alone** (with rho = 1 it is only "in the last draw, less in the first").
So the gradient part is own-trend, the territory of E_4 and E_13, and is set aside. **The circulation**
`R(i,j) = F(i,j) - phi(j) + phi(i)` is what no ranking by level can make. Feature: the circulation flowing in from
the numbers just drawn, `f_(T+1)(j) = sum over i in D_T of R(i,j)`. Label-free: renaming the numbers renames it.

**Variants.** (A) the whole circulation at lag 1; (B) **the dominant vortex:** an antisymmetric matrix splits into
planar rotations, `R = sum over p of s_p (u_p v_p' - v_p u_p')`; keep only the strongest (p = 1). Its pair
`(u_1(j), v_1(j))` places every number on a plane: a clock face learned from the draws, round which the draws
turn; rock-paper-scissors among groups of numbers is the simplest case. (C) lags 1 to 4 weighted by halves (the
plasticity window). If one number tended to hand on to one heir (a hidden conveyor), that is pure circulation too.

**Second check.** Route 1: the closed form above. Route 2: the potential by least squares (the graph Laplacian's
normal equations) and the currents counted pair by pair; the vortex by the eigenvectors of `R R'` against a
singular value decomposition (singular values come in equal pairs, one pair a plane; the plane is unique when
the first pair is clear of the second; otherwise the variant is silent).

**How it differs.** E_22 scores each ordered pair's lagged rate against the follower's own rate: symmetric and
antisymmetric parts together, pair by pair. This keeps only the irreversible part, and of that only the part with
no level explanation: it is blind to everything E_1 to E_13 and E_22's symmetric half can see, and sees the one
thing they cannot. E_43 (transfer entropy, catalogued) is directional but not a flow decomposition. R-042 concerns
clocks, not currents.

**Honest power.** Thin, pair by pair: about `T k^2 / n^2` = 18 transitions an ordered pair in Powerball's main
barrel, so only a strong cycle shows in variant A. Variant B pools all n^2 pairs into one plane and is where any
realistic chance lies. **Cost:** an n by n matrix updated a draw; negligible.

## Idea 2. Ink and mass: physical covariates of the printed balls

**Source:** granular physics (size and mass segregation in agitated mixtures: Rosato and others 1987, the
"Brazil-nut effect"; Ottino and Khakhar 2000) and plain metrology: operators weigh ball sets because mass matters.

**Hypothesis.** The only thing that physically distinguishes one ball from another is what is printed on it. A
numeral with more ink, or two digits where others have one, is a slightly different object in an air-mix or
paddle machine. If that matters at all it gives a small **static tilt along a physical covariate**, the same for
every draw, instead of n unrelated biases.

**Mathematics.** Two covariates fixed now, before any data: `d(j)`, the number of digits of j (1 or 2); `s(j)`,
an ink proxy, the summed seven-segment stroke counts of its digits (0:6, 1:2, 2:5, 3:5, 4:4, 5:5, 6:6, 7:3, 8:7,
9:6). Features: `d` and `s`, centred. `kappa` has one or two components (2 by 2, as E_40). Because the features
never change, `G` is the covariate dotted with the count table and everything is exact in whole numbers and
fractions.

**Variants.** (A) digits; (B) ink; (C) both.

**Second check.** Route 1 accumulates draw by draw; route 2 forms the count table first and takes one dot product;
exact equality is demanded.

**How it differs.** It is a one- or two-parameter projection of E_1's frequency table, and says so. The point is
power: the frequency families estimate n free levels and cannot see a 3 per cent tilt in 450 draws; pooled along
one covariate the evidence is about `z = kappa * sd(covariate) * sqrt(c n T)`, 51 times the fractional tilt for
Powerball's main barrel: a 5 per cent tilt gives z near 2.6, and it grows with every draw. E_29 (catalogued)
concerns the position a ball came out in, not the ball. Nothing installed uses a physical property of the object.

**Honest limits.** The forecast is one fixed ticket (the most-inked numbers, or the least: the sign is learned)
until the sign changes. Real balls carry the numeral several times in a font I have not seen; the seven-segment
count is a declared proxy. Ball sets and machines are rotated and replaced, which dilutes any static effect.
**A question for the owner, if this goes further:** what the balls and machines actually are (he may know). The
prior is small; the test is nearly free and the mechanism is the only physical one on this list.
**Cost:** nil.

## Idea 3. The fortunes of simple predictors: momentum, or the adversary

**Source:** prediction with expert advice and games against Nature (Hannan 1957; Blackwell 1956; Cesa-Bianchi and
Lugosi 2006); volatility clustering (Engle 1982). The owner's leads "anti-prediction" and "adverse timing".

**Hypothesis.** A second-order one. Take a few simple rules of thumb (rankers). Against fair draws each one's
running success is a martingale: its past says nothing of its future. The hypothesis is that it does: either
**momentum** (a rule that has been working keeps working: the process has epochs) or **reversion** (a rule that
has been working is about to fail: Nature keeps the books balanced, as an adversary would against a
follow-the-leader gambler). Both are invisible to every fixed-sign method, because an effect that favours recent
numbers in one epoch and shuns them in the next averages to nothing. A change of ball set or machine with
opposite small biases would produce exactly the momentum form.

**Mathematics.** A fixed panel of label-free rankers `s_m(j, t)` from draws before t, each centred and scaled to
unit fair variance: (1) recency (minus the age); (2) the count in the last 13 draws; (3) the count in all earlier
draws; (4) in the last draw or not. A ranker's success at draw t is `a_m(t) = sum over j in D_t of s_m(j, t)`
(fair mean 0, variance 1). Its fortune is `L_m(t) = sum over u < t of lambda^(t-1-u) a_m(u)`. The feature is
`f_t(j) = sum over m of L_m(t) s_m(j, t)`: lean on each rule in proportion to its fortune. `kappa > 0` is
momentum, `kappa < 0` the adversary; fair draws give 0 because `f_t` is fixed before draw t. One `kappa`, or one
a ranker.

**Variants.** The memory lambda (13, 26 or 52 draws); one shared strength or one for each ranker.

**Second check.** Fortunes by the recursion against a plain double sum over the history.

**How it differs.** E_56 (catalogued: adaptive mixtures of the installed methods) is momentum only and would need
the engine to feed methods to a method, which rule 1119 forbids; this carries its own small panel and learns the
sign. It is not an inverse ranking: the sign applied to each ranker changes with its fortune. E_11 and E_12 look
for change in the numbers' rates, not in the rules' success. Not R-042.

**Honest power.** Second-order effects are smaller than first-order ones, and none of first order has been
established. Its one clear advantage: it can see sign-switching structure that no installed method can.
**Cost:** negligible.

## Idea 4. A growing surface: Edwards-Wilkinson and Kardar-Parisi-Zhang on the ring of the numbers

**Source:** the statistical physics of growing interfaces (Edwards and Wilkinson 1982; Kardar, Parisi and Zhang
1986; Barabasi and Stanley 1995).

**Hypothesis.** Stand the numbers round their ring (as E_61 and E_73: the highest next to 1) and let each
number's height be how often it has come. Every draw drops k grains. Fair draws are "random deposition", the
roughest surface there is. Real surfaces grow by other laws: grains settle toward lower neighbours
(Edwards-Wilkinson: valleys fill, hills are avoided), and growth is faster on slopes whichever way they face
(the Kardar-Parisi-Zhang term, the best-known nonlinearity in the subject). Is the surface of counts in one of
those classes?

**Mathematics.** Heights `h_j` = the discounted count of j (a memory of 52 draws, or none, the counts then
scaled). Two features, each centred: the curvature `C_j = h_(j-1) + h_(j+1) - 2 h_j` (positive in a valley) and
the squared slope `S_j = (h_(j+1) - h_(j-1))^2`. Log-weight `kappa_1 C_j + kappa_2 S_j`: the discrete KPZ growth
law read as a scoring law. With no discount the features are whole numbers.

**Variants.** (A) curvature alone, the linear reference; (B) curvature and squared slope.

**Second check.** Route 1 by differences on the ring; route 2 by the discrete Fourier transform (the curvature is
`-4 sin^2(pi m / n)` times each mode; the squared slope a convolution of modes) or by an explicit circulant
matrix.

**How it differs.** The curvature term is a linear field on the ring and so belongs to E_73's class, at the other
end of the spectrum (E_73 keeps the three longest waves; curvature weights the shortest most). It is kept as the
reference. **The squared slope is new:** no installed or catalogued family has a term that is nonlinear in the
neighbouring counts. It is not the label ring of E_61 (a moving run) nor E_57 (within-draw avoidance).

**Honest limits.** It leans on the order of the labels, as E_61 and E_73 do, and no mechanism is offered for
that. Two parameters, exact arithmetic, and a famous universality class make it a cheap and well-posed far-out
test. **Cost:** nil.

## Idea 5. Echo between the barrels (Powerball only)

**Source:** information-conditioned probability (the owner's Monty Hall lead: what a related reveal tells you);
generalised synchronisation of coupled systems.

**Hypothesis.** A Powerball draw is two events side by side: seven of 35, then one of 20. Every installed family
forecasts each barrel from that barrel's own past. **No method has ever asked whether one barrel's past says
anything about the other's future.** Two forms: a label echo (the Powerball's number turns up, or is shunned,
among the next main numbers; a main number of 1 to 20 turns up as the next Powerball), and a shared temperament
(when one barrel's last draw favoured overdue balls, the other barrel's next draw does too, or does the opposite).

**Mathematics.** (A) Label echo. Main barrel: `f_t(j) = 1` if j was the Powerball at draw t-1 (lags 1 to 4,
halving), centred. Powerball barrel: `f_t(b) = 1` if b was among the main numbers at t-1, likewise. One `kappa` a
barrel. Whole numbers. (B) Shared temperament. In each barrel give every number its age rank, centred (label-free).
A draw's temperament is the mean age rank of what it drew. Feature in barrel X at t: (the other barrel's
temperament at t-1) times (the age rank of j in X). One `kappa`.

**Second check.** (A) direct counting against a table of "was flagged, was drawn" tallies; (B) ranks by sorting
against ranks by pairwise comparison.

**How it differs.** It is the only idea here, and the only family anywhere in the catalogue, that uses a second
information channel. It pools nothing across games. E_27 and the rest treat the barrels as strangers.

**Honest power and limits.** Arithmetic only: for the Powerball barrel about four of the 20 balls are flagged
each draw (the main numbers up to 20), so a relative lift of 20 per cent is about z = 2.1 in 450 draws and one of
30 per cent about 3.2; for the main barrel one number is flagged a draw and a lift of a quarter is about z = 2.7.
Only large effects would show. No mechanism is offered (two machines, two ball sets); it is a
question nobody has asked, nearly free to answer. Oz Lotto has no second barrel in the methods' view, so the
family would be Powerball's alone. **A point of principle for the owner:** this would be the first family to read
across barrels; the engine already hands both to a method, so nothing in it changes. **Cost:** nil.

## Considered and set aside (so that turn 2 need not rediscover them)

- **Causal states (computational mechanics, epsilon-machines):** speaks to "history against present state", but
  on a number's own 0/1 history it adds little to E_41 (context trees to depth 12) and the age and gap families.
- **Hysteresis (Preisach relays: memory of extremes, not averages):** a latch that outlives any window, but E_11's
  change-points already model a number entering and leaving a mode, and better.
- **A hidden arrangement by seriation** (ordering the numbers by who appears with whom, then a ring method on that
  order): close to E_25, to E_57's hidden attribute and to "E_61 with hidden places", all already catalogued. Idea
  1's vortex gives a learned arrangement by another road.
- **Cellular-automaton rules on the ring:** the main effects are recency and E_61's drift; the interaction
  patterns that would be new are too rare at one draw in five.
- **Linear recurrences and linear complexity (cryptanalysis of a generator):** belongs with E_70; an exact
  recurrence is brittle and the draws are physical.
- **Sandpiles and stress transfer:** with the draws imposing the topplings, the model is a linear field (E_73's
  class); on the complete graph it reduces to an age clock (E_40's trap).
- **Monty Hall as such:** I found no new forecast in it for a ranking of single numbers; its lesson is about
  conditioning and about combining predictors, which idea 3 and idea 5 take up in their own ways.

## My own first assessment (for turn 2 to challenge)

| Idea | New mathematics | Mechanism | Power at these lengths | Kin to watch |
|---|---|---|---|---|
| 1 Currents and the vortex | high | none claimed; a sharp symmetry test | low (A), fair (B) | E_22, E_43 |
| 2 Ink and mass | low | the only physical one | best of the five for its size | E_1 |
| 3 Fortunes of predictors | medium (second order) | epochs: ball sets, machines | low to fair | E_56, E_11 |
| 4 Growing surface | medium (the KPZ term) | none; label order assumed | fair (two parameters) | E_73, E_61 |
| 5 Echo between barrels | low, but a new channel | none | fair in the ball barrel | none |

## End of turn: for the owner

- **Done:** my turn 1 paper, `exchange/Claude_R040_Turn_1_Ideas_20261216.md`, written without opening the
  reviewer's.
- **Main points:** five ideas from five disciplines: the direction of time in the draws (currents and a learned
  "clock face"); the ink on the balls (the one physical mechanism); whether rules of thumb have runs of luck or are
  punished for success; whether the counts grow like a physical surface; and whether the two Powerball barrels
  echo each other. Each has a fair-draw null built in, a second check, and costs next to nothing to compute. I
  have said plainly where each is thin, and listed seven further ideas I looked at and dropped.
- **Next:** turn 2. Each AI reads the other's paper and writes its challenge.
- **Decision for you:** none now. Two questions wait for turn 3: whether a family may read across the two
  Powerball barrels (idea 5), and what you know of the actual balls and machines (idea 2).

END.
