# ChatGPT independent review - E_56 Fortunes of Simple Predictors v0.1

16 December 2026. CONDITIONAL PASS. All three proposed algorithms
mathematically PASS; retain the three variants, panel and memories.
One substantive reference correction E56-B01 and small C01-C03
clarifications below. No additional production variant or framework
recommended. No code/native/release GO. Owner RAT182 after recheck.

## 1. Sources and scope

Actual complete candidate
exchange/Claude_E56_Method_Specification_v0_1_20261216.md
commit5b895de blob11819dc303771f2233b6cc294b706964dcf62e85,
reported SHA256 7a06b91a7714a8304951395032a6c9d69736bfbca7c979b555e92e01f6209bd6.
Not superseded first push544f871. Actual complete scratch
exchange/CLAUDE_WEB_TOOLS/e56/scratch_e56_fortunes.py
blobeab4c85936ecad19beb53744783010a0f253f9f8 and
scratch_e56_outputs_v0_1_20261216.txt
blob307f1169b683fc04756ff40c8c3c5f2c05c3d7f2,
read at5b895de. Actual log1232 at f8897f9
blobf7cf70959af8b14bc86406a06f14de012a50a985.
Owner specification GOs16:14/16:16 (1231/1232), Fable High.
H1v114 and H2v103 in force. 93/35 in all four trees.
Read actual R040 turn2 C3.1-3 and joint list/reviewer agreement.
No real draws/sites accessed, no actual production code read or
changed for E56, no full rerun of Claude's synthetic campaigns.
This is a design review, not a build or native review.
The owner's separate Smith-chart discussion is held until E56
finishes, as directed; no interruption or new method GO.
Next1233, RAT182, EX334 Claude, T052 per cutoff.

## 2. Calculation: PASS

At origin t (1-based), all three spans correctly partition available
earlier draws: LAST t-1, RECENT max(1,t-13)..t-2,
LONG1..t-14. Empty ranges silent. Scratch zero-based rolling
route moves old last to RECENT, draw12 earlier to LONG;
cumulative-incidence route independently computes both cuts.
First active LAST2 RECENT3 LONG15. L_m(1)=0, strict N-1,
feature formed before current outcome, score then update. Full
available history of eligible origins from start. No hidden
warm-up, no target leakage, no cross-barrel/game or stored forecasts.
Agree identity E_056/E_56 self-contained realization, original
catalogue broader lead retained. Minimum104, both games,
unordered sets, score only, same TOP/WORST, no probability.

Scale exact: d=n*r-sum(r), Q=sum d^2, c=k(n-k)/(n(n-1)).
s=d/sqrt(cQ) if Q>0, else exact zeros. Sum s=0 and
c*sum s^2=1 for active rule. For uniform k-set X,
Cov(X) has diagonal p(1-p), off-diagonal -p(1-p)/(n-1).
Consequently E[a|past]=0 and Var(a|past)=1 or0 silent.
Given the same history the conditional cross-covariance of
different successes is c*(s_m dot s_l), not generally0.
Feature f=sum L_m*s_m, centred in exact arithmetic. V includes
ALL cross-products, as required, not a diagonal approximation.
G=sum L*a, exact equivalent to sum drawn f. Signed Newton
step beta=G/V correct for legal product-weight law at0.
Neutral G=0 with V>0 or zero target feature; positive zeros.
No change to engine/evaluator or shared helper justified.

V>0 proof for every real barrel with T>=3: at origin3 only
LAST can have nonzero fortune (RECENT was silent at origin2,
LONG silent). L_LAST(3)=a_LAST(2) for ALL lambda, independent
of discount. LAST always active with legal 0<k<n. Overlap
o is integer; o-k^2/n nonzero for35/7,20/1,47/7.
Origin3's variance contribution exactly a_LAST(2)^2>0.
No later cancellation of nonnegative true V contributions.
Refusal remains meaningful for short toy histories/other n,k
and malformed arithmetic. Not a claim about floating error
or universal n,k. No unnecessary production special case.

Memory1 lambda0 is within hypothesis: G is pooled lag-one
success product, L(t)=a(t-1) (first origin zero).
Memory13 lambda12/13 mean lifetime sum weights13, not hard
13-draw window. Full memory lambda1 nonfading. All three
defensible, no automatic 26/52 or age/per-rule additions.
Do not require absence of correlation for validity.

## 3. Actual independent execution this review

Local Python/NumPy direct-slicing oracle (each origin recounts
three spans independently, integer centring, forward recursion,
G drawn feature sum, V norm) versus independently written
cumulative-incidence/dense discount definition with Gram V.
These are own calculations, not an import/rerun of Claude's
actual scratch package. Read his code and recorded outputs
separately. No real draws.

Seed56182: invented35/7/452,20/1/452,47/7/239, original and
reversed, all3 lambdas:18 full calculations, compared every
rule table and fortune at every origin. Maximum discrepancies:
G/max(1,|G|) 4.73e-14, relative V1.24e-14, target feature
relative to max(1,max|f|)1.45e-14, absolute score2.23e-15.
4572 prefix square-identity residual checks for lambda12/13
and1 (2*(452+452+239)*2); max scaled residual2.25e-14
on 2lambda*G, scale max(1,cumulative sum a^2).
All consistent. Illustrative original full-memory G,V:
35/7 -11.7676363901,141685.528845;
20/1 779.755680475,466341.033922;
47/7 49.6460028362,52300.9440654.
A exact rational known scores all confirmed independently:
full (1/32,5/32,-1/16,-1/16,-1/16), G1 V40;
13 (5523/167752,25683/167752,-5201/83876 x3),
G14/13 V6452/169; 1 (-3/40,-3/40,1/20 x3),G2 V20.
Additional toy enumerations, 48 active rule-origins over
6/2,7/3,9/1, all legal next draws; max mean error5.59e-16,
max second moment error4.45e-16. Earlier boundary and silent
rules correct. No need to duplicate entire author campaign.

## 4. E56-B01 - reference interpretation and modest remedy

Full-memory is NOT a pure first-order fixed-direction reference.
It is still precisely the same second-order mechanism, lambda1.
A_m(t)=sum_{u<t}a_m(u) is its L_m(t); but the final sign
comes from G=1/2 sum_m(A_m(T+1)^2-sum_u a_m(u)^2).
That can be negative even when cumulative successes have
positive signs. It flips the entire first-order direction.
Also changing weights and historical scaling are retained.
For long histories under a suitable stationary law and
nonzero stable means, A_m(t)/t can approach a settled mean;
this explains why full memory can often behave like a
first-order panel under persistent effects, but it is not
a theorem for arbitrary fixed bias or finite data, and is
not an independent first-order comparator.

Concrete independently executed toy (n5 k1, history0,0,1,0,
lambda1). At target:
  A=(1,3/2,0), G=-11/4, V=55/8;
  f=(37/8,1/4,-13/8,-13/8,-13/8);
  score=(-37/20,-1/10,13/20,13/20,13/20).
The positive direct accumulated successes favour label0;
the fitted full-memory strength -2/5 makes label0 uniquely
worst. This is a real algebraic distinction, not roundoff.
Even before considering directional changes, the comparator
is not a first-order-only method. The ball alternating world
in the reported output itself illustrates full-memory success
under switching as well.

Recommendation: retain all three production variants and
all their equations, call lambda1 the NONFADING memory
reference/comparator, not a pure first-order reference.
Add a small DIRECT first-order scratch comparator to honour
C3.2, without building a fourth variant or new evaluator.
A simple suggested formula on the same panel:
    N_m(t) = number of earlier active rule-origins u<t;
    b_m(t) = sum_{u<t} a_m(u) / N_m(t), or0 if N_m(t)=0;
    h_t(j) = sum_m b_m(t) s_m(j,t).
Each b is the one-step marginal first-order fitted coefficient
using unit conditional fair variance per active origin.
No success-of-success multiplier and no tuning/selection.
This is a diagonal (marginal) reference, not a joint covariance
fit. Coefficients frozen at each forecast, re-estimated only
from earlier draws; sign can change as earlier evidence
changes, so do not call them immutable over the whole study.
For the above toy active counts3,2,0, h=(95/48,5/24,
-35/48,-35/48,-35/48), label0 best. A simple alternative
if Claude prefers a perfectly matched mixture is positive
normalization of the full cumulative-success feature itself
(no G sign flip), explicitly described as the first-order
gradient-direction reference. A single fixed-sign LAST
control in repeat/avoid worlds is also useful; no fitting a
sign with knowledge of subsequent draws. Choose one clean
direct panel comparator rather than many controls.

Use a small paired subset of existing invented-world settings:
fixed hot, persistent repeat, 26-turn and every-draw turn
(e.g. the same stronger PB main settings already studied).
Report direct comparator and3 memories on same histories,
same warm-up/tie convention, disclose differences in weights.
No demanded advantage, no synthetic power gate, no need
to rerun every world or enlarge campaign. Reference comparison
only; normal project evaluation remains unmodified. Do not
assert that this isolates a physical switching cause. A
further residualized success test or jointly fitted reference
could be later if justified; no requirement now.

Owner difference4 should explicitly say full-memory is a
nonfading comparator, and a direct first-order reference in
scratch, not a new production variant. If owner wants an
installed separate first-order baseline, that is an optional
separate variant decision, not assumed authority. Original
0A4 option(a) as currently worded not agreed; recommend this
lightweight amended option. No disagreement with the three
fortune algorithms themselves.

## 5. E56-C01 - independence, duplication and interpretation

Agree three disjoint spans and omit age for now (difference2
option(a)). Under iid uniform draws the RANDOM raw/rule vectors
at a fixed origin depend on disjoint independent blocks and
are independent. This does not imply their realised across-
label vectors orthogonal, their simultaneous successes
conditionally independent, their fortunes independent, or
independence over origins (moving spans overlap through time).
Retain full Gram covariance. In particular known answer A
origin3 LAST and RECENT exactly equal on repeated draws;
so "none can double another at the start" is too strong.
Disjoint spans remove STRUCTURAL inevitable duplication of
old last13/all counts when history short, not accidental
equal vectors. Correct0A2/2.1; no whitening or exclusion
of duplicate vectors, no redesign.

Success martingale difference is about conditional mean;
"past says nothing" should mean no predictable signed mean
success under fair independent draws, not all aspects of
conditional distribution. Some higher moments and silence
depend on history. Fair expected hits conditional on past
k^2/n exact for any legal k-list, not every finite sample
exactly chance.

G is discounted sum of UNcentred lag products of standardized
successes, not centred autocovariance under alternative laws.
With nonzero stationary means mu, a product can contain
mu^2 as well as covariance. Fixed bias CAN raise fortunes/G,
not necessarily gives nonzero conditional mean of a fixed
sign at every draw, positive G at every prefix, or always
best full-memory performance. Positive G can arise without
spells; negative G not proof of adversary. In section0
remove "averages to nothing for any method with fixed
direction"; even if signs alternate, feature-dependent
conditional selection law can have net effects, including
author's one-ball example. Phrase the reference and world
summaries as observed settings, not universal separation.
Shared strength momentum/reversion MAY cancel, not must.
No causal claims, no prediction promise.

## 6. E56-C02 - the unit-root question: agree with qualification

For any lambda, G_t increments g_t=L_t^T a_t, predictable L,
so conditional expectation exactly zero under iid fair sets.
E[G_T]=0 exactly at any finite prefix. Its predictable
quadratic variation V_T=sum Var(g_t|past) is random; using
random V in G/sqrt(V) does not give a mean-zero normal z.
For lambda1, square identity exactly
    2G=sum_m L_m(T+1)^2 - sum_{m,t} a_m(t)^2.
This is the algebraic form familiar from unit-root regression
(Dickey-Fuller TYPE, not the exact ordinary single-series
statistic). V is the panel's actual predictable variance
including cross-products and silent rules. No claim of
an exact DF limiting distribution or usable DF critical
values; no need to prove asymptotic limit or add tests.
Finite-history negative mean plausible and independently
confirmed, not a defect. E[G]=0 does NOT imply E[G/sqrt(V)]=0,
nor 50% of strengths positive. Not a calibration theorem
that the ratio always leans left at every length.

Actual additional independent fair checks:
- enumerated all125 legal length3 histories for5/1:
  average G=0, ratio mean0 (exact theoretical conditional
  result at first nontrivial origin).
- all625 length4 histories: numerical mean G about-5.7e-18,
  mean ratio-0.01520. All3125 length5: mean G about-4.5e-17,
  mean ratio-0.04561. No general negative-sign theorem.
- Seed56183,400 independent invented histories per actual
  barrel length, generated legal uniform sets by selecting
  k smallest iid uniforms. Own batched full-memory calculation,
  no author scratch import. End ratio mean (history SE),
  share of scored origins (104 earlier draws onward) G>0:
     35/7/452: -.27876 (.05041), .37761
     20/1/452: -.26184 (.04953), .41076
     47/7/239: -.17433 (.05049), .41048.
  Sample raw G mean -14.10,+/-25.21 SE; -6.27,+/-25.72;
  +26.65,+/-14.69 respectively, consistent with theoretical0.
  Reproduces broad reported phenomenon, not exact author
  figures or independent rerun of top/worst campaign.
No calibrated significance, no extra evaluator or action on
strength sign. Preserve interesting observation. Describe
negative ratio mean as observed finite settings; qualify
unit-root analogy. No mathematical objection to full memory.

## 7. E56-C03 - numerical/test precision and design record

Route2 PASS: cumulative counts, own mean/scale, explicit
discounts strict lower triangle (0^0=1), quadratic G,
Gram V, independently written final scoring/refusal.
Dense O(T^2) discount matrix at current lengths modest;
no optimization requested. Plain Python incremental route
O(T*n*3); author-reported cost, not reviewer measurement.
Use existing tolerance max(1e-9*|wanted|,1e-12).
Exact structural ties and zeros of silent rules; no exact
bit equality or forcing near-zero G to0, as E75 lesson.
No need for more guards in the actual formula.

Clarify identity tolerance in5: scratch compares
G_sq=RHS/(2lambda) with G, allowed
1e-9*max(1,sum a^2), not an unspecified residual of RHS.
Use one explicit convention in spec/build/tests. Identity
only G, no claim checks V or all broken states. At lambda1
telescopes to terminal L squared; corrupting only an
intermediate fortune leaving terminal L unchanged can evade
the identity. Select a discriminating controlled mutation
inside route2's fortune calculation affecting terminal L,
check clean record then specific MethodFailed -> ValueError
for both lambda>0 forms. Actual identity test should show
this fault fails by identity not mere score mismatch.
For lambda0 simple lag-one hand check (already A) plus
matrix/recursion agreement and wrong-origin plant, no
invented squares identity. Keep held shared-scoring fault
test and +/-0 neutral arithmetic fixture; no large new
test suite. G and V comparisons near zero use absolute
floor/appropriate scale, not pure relative to tiny G.
"No evidence V=0" means zero historical feature variance,
not lack of accumulated signed evidence; distinguish G=0.
No other numerical policy change requested.

Section3 "Nothing was tuned ... fixed beforehand ... no
setting fitted or chosen from data" ambiguous: the panel
and memory choices were informed by invented-world design
comparisons (including the reason to include lambda0).
Accurately say frozen before ANY real draws, synthetic
design-informed choices, not a data-selected setting at
each forecast or chosen by best synthetic hit figure.
Strength itself fitted as stated. No issue with exploration
on invented histories. No need for new sources/literature
exercise or extra full synthetic rerun.

## 8. Explicit answers and process

(a) Full-memory adequate as nonfading comparator, NOT
as pure first-order reference. B01 recommendation: retain
3 production forms, direct first-order scratch comparator.
(b) Agree3 disjoint spans, age later; C01 precise meanings.
(c) Agree memories1,13,all. Memory1 explicitly success
reversion/momentum at lag1, no extra variant demand.
(d) Scale/silence PASS; real barrel V>0 proof above.
(e) Independent route design PASS; identity/fault test
clarity C03, retain E75 lessons, no new framework.
(f) Five differences: agree1 identity/minimum/3 variants;
agree2(a) disjoint spans with C01; agree3; agree4 ONLY
as amended B01; agree5 one shared strength for fortune
forms, per-rule strength later. No requirement to install
the scratch baseline. Correct source wording and report
small direct comparison, then focused recheck. No redesign.

How the process went: productive and scientifically
interesting. Simplifying the panel removes an avoidable
structural duplicate; memory1 broadens the actual temporal
question. Independent route and test design incorporate
E75 lessons without bureaucracy. The full-memory fair
ratio observation is worth retaining. Main correction is
interpretation/reference, not the algorithms. Keep the
paper and correction modest, preserve all later leads,
ordinary project evaluator and owner cost decision.
No full campaign repeated by reviewer. No real data/sites,
no spec ratification/build GO given by this review.
Proposed nine family files + one test additive only,
96/36 only after future installations, rule1119 unchanged.
After Claude's focused correction/recheck, owner RAT182
and separate build GO; native/release later under normal gates.

END.
