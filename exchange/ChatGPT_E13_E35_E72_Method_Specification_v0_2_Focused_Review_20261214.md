# E13/E35/E72 specification v0.2 - focused review

14 December 2026. Actual draft7fa1e19 blob
fa91a55c984e13774ae16d6a3238511bde2e78df, entry1146.
Scientific design PASS subject to the explicit text corrections
below before publication/ratification. No build GO.

B13-01: underlying square-root route accepted; first-state
convention and full histories correct. IMPORTANT precise indexing
correction to section5: for COMPLETE QR of 5x4, transformed RHS
has FIVE rows. Retain zero-based R[2:4,2:4] and b[2:4] where
b=Q.T@rhs. Do NOT retain "last two" rows b[-2:] (rows3,4).
Row4 is residual independent of remaining states, discard it.
Same correction applies for matrix RHS. Actual independent
Python scratch run on M208 T52 counterexample using complete
QR: Kalman 6.117343919902034e-06; correct QR
6.117343953010966e-06 (abs3.31e-14, PASS); literal last-two
rows -2.2169959358120257e-09 (FAIL). This is a wording/indexing
defect, not a new algorithm or owner choice. Pin exact counterexample.
C13-02 closed: full history both variants, M responsiveness not
window; common prior, no clipping, nontrivial and integration pins.

B35-01: tail reconstruction is mathematically correct: minimum
column index for p=N-L+2 is K-L+1, zero-based. Actual scratch
check both L on N120 nonperiodic pin: full vs tail exactly same
in this execution, scores .729029276309254 (L52),
.7448439495386068 (L26). Correct fallback wording in section0
and3B: an isolated hit at the END (or beginning) is rank1,
not every isolated hit. Actual N104, single hit at index52
(zero-based) has rank26 or52 respectively; cutoff still may
fall back for other reasons, not rank<3. All-zero falls at (a),
other rank<3 at (b). Fixed rank limitation explained to owner:
can miss real lower-rank rhythm; null not exclusion of all
periodicity, no effect on other methods. Accept as limited
hypothesis. No adaptive rank requested.
Branch decision: section5 says different branch fails. Existing
engine stores only float scores, so runtime verify cannot
reliably know route1's branch without extra calculation or
metadata. As E33 owner precedent, explicitly require branch
agreement in independent route tests; runtime verify score-only
at fixed tolerance, refuses numerical failure, no engine/contract
change. If branch agreement at runtime wanted, owner would need
separate decision; not recommended. No shared branch/fallback.
Negative covariance eigenvalues: specify finite values and
roundoff-only clipping; material negative refuse. No new
tolerance or threshold mechanism beyond a simple scale-relative
roundoff check if needed. C35-COST acceptable indicative
evidence, measure actual both routes and full-fill cost before
owner acceptance; clarify cloud precommit vs native DEV after
authorised pull/run. No cap or thread infrastructure.

B72-01 closed. Uniform extended basis formula, N=ceil(G/4),
indexing and u=1 right end correct; D shape correct, unique
penalised solution, finite before floor, natural log score.
Same gap list/different A; never seen is observed age only;
all complete gaps from full history before LAST26. Independent
known-answer evidence from Claude sufficient at spec boundary;
test exact rational pins, min and 5/6,26/27 cases, nonconstant
and floor. Note 26/27 integration example must specify first
appearance at draw1 (last119, T121, A2) to avoid ambiguity.
No change to E037 code, E072 proposed identity accepted for
owner ratification. Score not conditional hazard.

Disposition: no substantive design change. Correct the QR row
slice, SSA rank wording and runtime branch-verification wording
as above, plus small editorial clarifications, in final candidate.
No need further full review cycle if exact corrections confirmed
in relay. Recommend owner ratify corrected v0.2 RAT175 and
separate build GO; not automatic. Six variants, names/minima,
fourteen differences (seven new plus seven carried), no shared
code/engine/template functional change. Rule1119 PASS.
Claude numerical reproduction and timings are reported evidence;
reviewer's actual focused scratch checks above, not native or
production execution. No independent full suite run.

END.
