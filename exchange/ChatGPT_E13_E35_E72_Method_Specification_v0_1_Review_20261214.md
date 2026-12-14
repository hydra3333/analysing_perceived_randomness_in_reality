# E13/E35/E72 specification v0.1 - CONDITIONAL PASS

14 December 2026. Actual draft939f795 blob
7b7d0703c70ed0ec823111474b94be5278ea665e, entry1144.
Scientific directions accepted; amend before owner ratification.
No code GO. Actual source specification read; numerical scratch
checks below used invented inputs only, not project implementation,
real results, Windows, or full test suite.

## E13 - state-space drift

B13-01 (material numerical issue). The batch posterior's last
state is indeed the filter's last state in exact arithmetic.
Specify initial state at t=0, prior P0, first transition before
observation1: m1=F m0, P1=F P0 F' + Q; batch on states1..T
must use this P1, not P0. F=[[1,1],[0,1]], H=[1,0],
Q=s2 diag(M^-2,M^-4), R=s2. Common scale s2 cancels;
can calculate with R=1 and scaled covariances. Gaussian working
model for binary responses is acceptable as ranking score, not
probability; no clipping. Both M choices and same initial slope
variance1/52^2 are a priori choices, acceptable explicitly as
common prior; M is a variance-ratio label, not exact memory length.
Use ALL earlier draws in both; draft already implies this in
steps3 and5. No extra full-history variant needed.

Direct normal-equation/information solve is insufficiently stable
at agreed tolerance. Actual scratch: Python scipy.linalg.solveh_banded,
float64, 2T states, lower bandwidth3, exact model with common
variance cancelled, initial P1 as above. M208, T52, q=1/20,
hits at 1-based draws3,10,12,22,31, else0. Valid single-number
history in PB ball barrel. Kalman score 0.000006117343919902034,
batch information solve 0.000006117352710680035, absolute error
8.79e-12 >1e-12. Other invented histories at T53,64,104 also
exceeded tolerance. This is not a proposed-code bug; it demonstrates
the risk in specifying normal equations with very disparate
precision weights (M^4=1,871,773,696 for208). Do not loosen the
tolerance or cap history to make the check pass.

Recommend square-root batch weighted least squares, banded QR
elimination instead of forming information normal equations.
Same model, independent algorithm, linear in T, shared small
factorisations for all numbers. In units R=1, initialise whitened
prior R1=chol(P1)^-1, d1=R1*m1, W=diag(M,M^2).
At each t<T form 5x4 design rows [R_t,0], [H,0], [-W F,W],
RHS [d_t,y_t,0]. Reduced QR, transformed RHS U' rhs; eliminate
first two columns and retain trailing 2x2 triangular block and
last two transformed RHS rows as next prior residual. Final QR
of [R_T;H] with [d_T;y_T], triangular solve, score level+slope.
This minimises the whitened batch objective; not same covariance
recursion. No persistent state, no full dense 2T solve. Scratch
actual numpy QR and scipy triangular solve: for each M52/208 and
T52,104,239,452,1000, 5000 invented binary histories (q=.05,
including all-zero/all-one), 50,000 scores all within same
tolerance, maximum error/tolerance ratio0.046. Counterexample
also passes. This is indicative numerical evidence, not guarantee
all inputs or native timing. Measure actual cost. If Claude
has simpler equally robust independent route, propose it.
Dense observation-covariance conditioning scratch passed at
current lengths but failed some at1000; not preferred.
Retain agreed tolerance. Include counterexample and stress
near-zero scores, actual three barrels, full histories, longer
invented history, slope sign, first prediction.

C13-02. q=1/5, one observation with state0 prior as above,
exact score pins derived using Fraction:
M52 y=0 2703/27050, y=1 8119/13525;
M208 y=0 43248/432725, y=1 259733/432725.
These are core-only pins below public minimum52. Add nontrivial
sequence pin and minimum51/52. All-one approaches1 but can
overshoot; all-zero may be negative (T52 M208 q=.2 roughly
-.00551, all-one1.02204). Do not claim monotonic convergence.
No probability interpretation. Explicit first-step convention,
common prior and full-history semantics in v0.2.

## E35 - SSA

Mathematics PASS: Hankel matrix, rank3 projection and diagonal
averaging, recurrent coefficients and target indexing correct.
LRF is a real-valued linear continuation heuristic, not a Bernoulli
model or probability. Basis rotations/signs within retained
subspace do not affect projection or R (use projector identities
if helpful); cutoff through repeated eigenvalues is the issue.
Mean fallback reasonable fixed hypothesis, but clarify:
all rank<3 sequences fall back, including alternating binary
rank2 (a genuine rhythm), not merely ill-separated rank3.
No additional variants or adaptive rank required now; owner
accepts this limitation knowingly. Period4 can fall back or
recur depending on L,N, so pin both branches; do not call a
period4 fallback evidence that recurrent forecast works.

B35-01 (specification precision and proof): explicitly define
X[i,j]=y(i+j+1) for zero-based i,j; eigenvalues sorted descending,
roundoff-negative eigenvalues clipped to zero before sqrt
(with material invalid/nonfinite results refused); all-zero
s1=0 -> mean fallback, before division. Same stated inclusive
thresholds both routes; use singular values not raw eigenvalue
differences. Clarify first L-1 entries and last L-1 reconstructed
values in chronological order. At s3/s4 boundary and nu2 near1,
small differences amplified; separation1e-6 and denominator
1e-9 guards are heuristic, not a numerical guarantee. Test
actual boundary/sparse and degenerate cases, near-zero scores,
both routes' branch decisions and output; no tolerance widening
or shared chosen branch. Keep current thresholds if evidence
supports; if failures occur, pause for simple robust agreed
correction, not silent route-dependent fallbacks. No mandatory
redesign on current evidence.

Actual scratch Python scipy SVD gesdd vs numpy eigh(XX'),
projector reconstruction and diagonal averaging, both L26/52,
N104 and current full length for each legal invented barrel
7/35(452),1/20(452),7/47(239). 12 barrel/span cases,408
number forecasts, zero branch mismatches or tolerance failures,
max abs difference2.98e-14. Additional constructed all0/all1,
alternating, period3/4, last-only at N104,105,239,452 each L.
Pins: y(t)=1 iff t=1 mod3, N104 -> target105 score0, N105 ->
target106 score1 (both L, genuine recurrent branch).
Period4 y(t)=1 iff t=1 mod4, N104 and452 -> mean1/4 for both
L, fallback; N239 L26 recurrent ~0, L52 mean60/239 fallback.
All0 mean0, all1 mean1, alternating N104 mean1/2. Test both
fallback causes, including exact/near nu2=1 via sparse histories
or a small synthetic subspace unit check. Nontrivial nonperiodic
pin also desirable, not only easy zero/one cases.

C35-COST. Actual illustrative one-process scratch timing with
OPENBLAS_NUM_THREADS=1, current length, all numbers, seconds
route1/route2 (not native, no production build): PB main L52
.162/.079, ball .074/.035; OZ L52 .055/.023; PB main L26
.035/.021, ball .042/.010; OZ L26 .079/.035. No precise runtime
guarantee; L52 PB both barrels ~.35s combined, L26 ~.11s;
measure both actual implementation routes/barrels and full-fill
cost before committing build. Do not assume BLAS thread behaviour
under ten workers; use existing environment policy, no new
thread-control infrastructure. Economy opportunity: only the
last L-1 reconstructed values are used, can evaluate exact same
anti-diagonal sums for those positions without full reconstruction
if specified simply. Not required. Keep full history, no cap.

## E72 - gap-sequence spline

Agree new family E_072 proposed to preserve E037 fingerprints
and avoid shared modifications; owner ratifies identity/names.
Clarification: changing family source changes fingerprint and
forces recomputation, not necessarily scientific scores. No
existing files need change. Completed intervals exclude left-
censored initial stretch; right-censored current gap not entered
as a completed interval. A=T-last appearance, or T if never
observed (only observed absence, not actual known age).
Score log((A+1)/h) valid relative overdue heuristic: increasing
with absence, predicted interval h floored1. Not conditional
hazard, not calibrated chance, assumes overdue implies higher
rank even long after predicted gap; no conditional survival
adjustment. Never seen or <6 gaps uses common n/k, can rank
very overdue; rare-number selection bias and fallback explicit.
Keep simple score (do not clamp h to A+1, which would erase
overdue signal); owner accepts hypothesis. Gap forecast trained
only on completed intervals; survival information used only
through current age. Distinct from E2 by ordinal gap trend
rather than mean/median; fallback partly overlaps existing ideas,
fine. Score has same ranking as ratio, log compresses scale.
FULL vs LAST26 windows in gaps not draws; use full history to
find last hit and gaps before truncation.

B72-01. Freeze exact knot/basis/boundary convention, not just
"as E37". Recommend E37-like extended uniform cubic basis:
G selected gaps, N=ceil(G/4), knots 1+4j j=-3..N+3,
N+3 coefficients, p=1..G, target G+1 within extended
support, correct final boundary value when G divisible by4,
second-difference penalty100 on coefficients. LAST26 reindex1
after selection. Independent Cholesky vs augmented lstsq valid;
do not call E037's code or change it. Explicit basis indexing,
constant/linear reproduction and floor applied before log.
Ensure finite fitted value before flooring; do not mask NaN.
Pin actual curved/nonconstant, floor, 5/6 completed-gap boundary,
26/27 history selection, G divisible4, and never/current
incomplete interval (same gaps but different A), both barrels.
Actual independent exact rational Cox-de Boor/normal equations
under recommended convention: G6 gaps[5]*6 h5;
[2,4,3,7,6,9] h78485844079642522867/8119084909313843235
=9.666833757287986; [9,7,6,3,2,1] raw
-9200225486367232028/8119084909313843235 then floor1;
G8 [8,7,6,5,4,3,2,1] raw0 floor1. Core pins can be below
public minimum but integration examples should satisfy52.
Use ln, e.g. with A=9 for first curved pin log(10/h).
All expected-gap fallbacks 5,20,47/7 as draft.

## Owner differences and disposition

Seven differences substantially right, with explicit amendments:
E13 both full histories, common prior and unconstrained score;
stable independent square-root batch route; E35 fixed rank
fallback excludes lower-rank genuine rhythms and guards are
heuristic; E72 overdue score is not conditional hazard, new
family E072 only proposed, same E37-like basis precisely fixed.
Pin all variants and measure costs, no additional methods,
dependencies, shared code or reporting/engine change. Standing
rule1119 PASS, template unchanged. E13 numerical issue requires
resolution before ratification, E35/E72 precision/pin corrections
in v0.2. No owner decision to loosen tolerance. Recommend v0.2
focused review, then owner decision/ratification and separate
build GO. Current installations unaffected.

END.
