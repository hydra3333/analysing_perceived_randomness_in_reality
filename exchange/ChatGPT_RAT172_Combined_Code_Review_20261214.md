# RAT-172 combined E_011 and E_033 code review

14 December 2026. Independent reviewer, heightened Opus scrutiny.
Reviewed f4a545b (pieces 5436cae and 33ccc93), against RAT-172
and earlier E_011 review a1c20020. Scientific implementation PASS;
combined acceptance conditional on owner's cost and verification
scope decisions below. No pull, run, release or install authorised.

## E_011 focused confirmation

E11-B01 CLOSED. Core blob 9f48d2bc4258da599add580d97972c1e430f71e5.
Science up to barrel_chances is byte-identical to reviewed b81dbf2.
Finite and range checks correct. second_route_chances translates only
MethodFailed into ValueError, used by verify; stored nonfinite scores
refused. E11-C01 substantially addressed: priors for all three actual
barrels, both hazards, exact enumeration, earlier mutation, exact tie,
NaN failure, core-only binary history label. Minimum branches and
declarations correct on read; explicit 51/52 assertion still wanted
but can be part of consolidated acceptance testing, not a reason
to stop scientific development. The existing named diagnostic checks
positive first target, deterministic repeat, later-draw isolation and
altered-score refusal, but reports rather than asserts the short case.

## E_033 independent cold review

Core blob 3724b3212db27db96d0d7d4b6b4f462a78f4c0f2;
settings 5bb7f7e98ad115817524baa4aa228375da2bebbf.
All three entry files and declarations read. FULL and W104 need 104,
W52 needs 52 as ratified. Both games, all their barrels separately,
no dates, N-1 identity guard, no probability vector or persistent state.
lags_by_number correctly reverses chronological rows and excludes
observations outside span. Grid, frozen cosine and phase, Nyquist
two-column case and eligibility correct. Route 1: scaled centred sums,
Cramer coefficients, explained sum times L; same L for every candidate.
Route 2: raw normal matrix and RHS, independent fraction elimination,
ESS = b dot X'y minus count squared/L. Both ascending strict comparison
correctly retain lowest tied step, and score cosine coefficient times
COSINE[0]. Constant histories give zero. Float conversion once.
E_033 verify correctly translates mathematical MethodFailed locally.
No scientific defect found.

E33-C01 (owner confirmation, not redesign): section 5 specifies exact
agreement of chosen steps and scores. Both routes return (step,Fraction)
and all eight pinned tests compare those exactly. Runtime verify receives
only the published float scores, and compares exact float equality,
not exact fractions or chosen steps. This is the actual existing engine
interface and no frequency is published. Recommend explicitly accepting
the existing runtime score-only verification and exact step/fraction
comparison in tests, rather than adding diagnostics or recomputing
route 1 inside verify. Record this qualification with owner's agreement.
A multi-number invented history equality test at ordinary lengths is
useful during consolidated acceptance; no extra framework.

## E33-COST01: material timing estimate qualification

The implementation's route_two solves a fresh fraction system for
EVERY number and step; existing E_58 helper instead inverts a matrix
once per step and uses integer products per number. The earlier
20-second combined elapsed estimate by analogy is not supported.
I transcribed the actual E_033 route-two numerical loops into an
isolated Python scratch check, reconstructed the cosine table and
verified its frozen SHA-256 8f4425a979028a1030991445770e04b1d342f714e7ccbc3f2ba3f161c58ba3f0.
Random legal invented draws, seed 172, single core; approximate
seconds per barrel for route 2 alone:
PB main 452 .996, PB ball 452 .557, OZ main 239 .981;
104 draws respectively .695, .397, 1.000;
52 draws respectively .680, .418, .869.
Extrapolating across current eligible target counts (including next
target, upper representative FULL lengths) gives approximately 1796
core-seconds, or 3 minutes at ideal ten-worker scaling for route 2
alone. Actual full job, actual native hardware and overhead unknown.
This is an indicative scratch measurement, NOT a native benchmark
or execution of the repository suite. Request owner's acceptance
of a plausible several-minute E_033 fill and ordinary native timing
when authorised. No scientific simplification requested. If owner
wants lower cost, a local per-step elimination of multiple RHSs
would preserve exact mathematics and independence, but do not
spend scarce allowance optimising unless warranted and authorised.

## Standing rule and evidence

PASS: compare 8afdf72^..f4a545b independently confirms 18 DEV files:
16 new family files, new test file and sole README change replacing
retired install command with the current release sequence.
Existing wave_fit_v1.py blob unchanged
6cb47a34d527fc30d231b4e710691185c531102a. All three new declarations
include it; public names only. Existing E58/E59 test pins actual
cosine digest against fixed literal; no need to duplicate.
Test blob 9e7b2bbda53f23e57cb82dafba5749156e0381c9 read: 16 tests,
all eight pinned E33 step/fraction cases by both routes; earlier
specification independent arithmetic agreed. Full suite 1348 OK,
5 skipped, 919 s, and all five named interface checks PASS are
Claude's reported cloud evidence, not independently rerun. Need
native suite/job evidence and existing forecast preservation at
the later combined operational boundary. No new infrastructure.

## Disposition and proposed next work

Scientific code review PASS; E11-B01 closed. Owner decisions:
accept E33-C01 verification scope and revised indicative cost.
Explicit boundary tests and small multi-number exact check may be
deferred to consolidated acceptance without holding E_37 selection.
No more E33 coding required if owner accepts these qualifications.
No DEV pull or operational run, release or install yet.

Owner's proposed capacity plan (relay follows): complete scientific
reviews and developer tests family by family, regular coherent commits;
defer Windows acceptance and release/install to one consolidated
campaign; brief E_37 selection now, no separate research paper.
See evolving priorities section 0, commit 746eef9e. Return to far-out
research when Fable recovers; R-037 only at owner-approved transition.

END.
