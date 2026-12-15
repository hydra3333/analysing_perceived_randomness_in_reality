# Predictive Randomness - Suggested Reconsidered Order of Future Methods

**Version:** v0.1 DRAFT
**Date:** 25 November 2026
**Author:** ChatGPT (independent reviewer), at the project owner's request
**Status:** Original discussion draft retained; section 0.15 records the owner-ratified RAT-179 programme. No development GO beyond the specific recorded authority.

## 0. Evolving priorities - owner direction, through 16 December 2026

**Read 0.16 for the current E74 milestone, 0.15 FIRST for RAT-179 and the live programme, 0.14 for R040 process history, 0.13 for R042 and 0.11 for software resources.** Sections 1-6 below preserve the original 25 November
discussion draft and its historical counts and nominations; they are not the current
installation status or a newly approved development sequence.

### 0.1 Current batch and next focused investigation

- E_33 (whole history, 104 and 52 draws) and E_11 (exact uncapped full history,
  hazards 1/52 and 1/208): current five-variant batch, specification GO given.
  Complete the current authorised work through the usual approval points.
- After these are implemented, open a focused E_37 (Spline and Local-Polynomial
  Extrapolation) discussion with Claude. The owner wants the two AIs to agree
  on a ranked shortlist of preferably five, at most ten, interesting as-yet
  unexplored E_37 approaches, recommend a development order, and put the choice
  of which to develop to the owner. This is a priority direction, not a design
  or coding GO for E_37.
- Starting ideas (not yet a specification or a ranked list):
  1. Parametric spline fitting (the owner's particular interest; MUST be retained
     on the shortlist).
  2. Cubic smoothing spline extrapolation.
  3. Local polynomial regression.
  4. Spline-gradient forecasting, alongside spline endpoint forecasts.
- Explore other worthwhile E_37 formulations. Compare with the installed E_3/E_4
  polynomial endpoint and gradient methods (including Chebyshev-node interpolation
  and minimax). Distinguish scientific hypotheses, not merely different numerical
  implementations. Address extrapolation at the next draw, not just interpolation.
- Assess scientific interest, meaningful measurability, simplicity, cost and fit
  with the existing template. The owner decides acceptable computational cost.
  Use full history where scientifically justified; explain any limits. Null
  findings are valuable. No existing method or shared helper may be changed to
  accommodate new methods without the owner's formal decision after a pause and
  joint impact assessment. No new infrastructure campaign.

### 0.2 Return to adventurous research

The current preference for simpler methods is temporary while Claude's Fable
capacity is unavailable. When capacity returns (expected in a couple of days,
not a fixed date), resume joint consideration of the really interesting far-out
research directions, including the remaining de Broglie-Bohm-inspired leads and
other unconventional hypotheses. Revisit sections 2-3 below and the current
catalogue, H-1 and selection discussion against what has actually been installed.
Do not treat completion of E_37 as a prerequisite to reconsidering those priorities;
the owner decides the order and any interleaving. Preserve all existing candidates
and the standing RAT-112 process. E_71 (NL-means) remains last unless the owner
changes that direction. No new scientific design or build GO is implied.

Keep discussion and records lightweight. This section is the evolving priorities
record; there is no need for a separate new priorities document for each batch.

### 0.3 OPEN reminder - E_33 performance reassessment after testing

Owner direction, 14 December 2026: accept the present E_33 computational cost
for now; do not spend Claude's scarce allowance optimising it. After native
DEV testing, raise this item for a joint assessment and the owner's decision.
Use measured full-fill and ordinary new-draw timings to decide whether a
change is worthwhile. Consider the existing optimised E_58/E_59 wave helper
as a possible source of ideas or unchanged reusable public functionality,
and local exact per-step elimination with multiple right-hand sides as an
alternative. Preserve E_33's independent verification and exact mathematical
results. No change to existing shared code is authorised: entry 1119 requires
a pause, joint impact assessment (including affected methods and recalculation)
and a formal owner decision before any such modification. Leaving the current
implementation alone is a valid outcome. Reference the combined RAT-172 code
review (2cd9b573), E33-COST01. No optimisation GO. Claude to carry this into
the ordinary owner reminders and handover refresh.

### 0.4 Live update - 14 December 2026

E_011 and E_033 scientific code accepted, DEV first fill completed
(entry1126, 24ea2d2); 69 variants in DEV, QA/PROD remain 64.
The agreed E_37 shortlist (entry1127):
1. Parametric spline (mandatory owner interest).
2. Penalised P-spline, endpoint and gradient.
3. Spline of recurrence gaps.
4. One-sided local linear regression.
5. Monotone spline of cumulative occurrences, endpoint slope.
Owner 01:45 GO to specify items 1 and 2 together, on Opus, not code.
Items 3-5 retained, not authorised. v0.1 850d367, review 094dc84d.
No separate selection paper.

**Revised trigger for 0.3:** the owner explicitly wants the joint
performance review after coding AND reviewing this E_37 batch.
Native DEV first fill about 9 minutes (all held reports also remade);
E_033 PB FULL 1.47s/call, W104 1.26, W52 1.15; OZ 1.0-1.1;
E_011 PB .24, OZ .07. Worker-summed times, not elapsed.
Assess exact verification efficiency and unchanged helper reuse
against actual timings, including recalculation effects; no shared
modification without entry1119 assessment and owner decision.
No optimisation GO. No release/install GO.

### 0.5 Current position - 14 December 2026, after both installations

Supersedes the status and open directions in 0.1, 0.3 and 0.4; their
historical reasoning is retained. RAT172/173/174 accepted. E37 items
1 and 2 implemented as six variants. E33 performance reassessment
CLOSED: local exact adjugate verify route, no shared modification,
all scientific fields unchanged; combined native worker-seconds
1906 -> 452 (4.22x), entry1138, reviewer confirmation4961262e.
No further E33 optimisation recommended.

Owner reversed the temporary release deferral (1140); all eleven
variants E011(2), E033(3), E037(6) flagged d3afcf84. QA and PROD
installed RELEASE_3900X_20261214_110430 cleanly, entry1143 and
owner's actual console transcript: 75 variants/27 families in
each of DEV/QA/PROD, PB1595/OZ1712, no outstanding accepted method
release. Each install 4101/4090 PB and1758/1747 OZ new forecasts/
scores; ten workers verified; no infrastructure change.
R038: manual Appendix B, DEV README, example settings transfer
root D:\DELETE_ME\a_p_r_i_r_transfer and manual examples deferred
to NEXT release; reflag INFRA when root files change. Deferred
small history-boundary/refusal tests remain; E33 multi-number
agreement satisfied by RAT174.

**Next batch, agreed and SPECIFICATION GO in force (entry1143):**
owner 11:23 "no go until after installs finished. after that yes
to those, the same path as E_37: specification, review, your
ratification, then a separate build GO". Both installs finished
cleanly. One combined specification, on Opus, committed drafts,
heightened independent review. No build GO.
1. E_13 latent state-space drift: local-linear-trend Kalman model.
   Distinguish from fixed exponential forgetting, abrupt changepoints
   and discrete regimes; specify observation model, state evolution,
   initialisation, deterministic parameters, score interpretation,
   independent verifier, finite checks, and actual barrel profiles.
2. E_35 singular spectrum analysis: data-driven decomposition,
   small fixed embedding/rank candidates, meaningful next-step
   recurrence, degeneracies and exact/near-tie handling. Measure both
   routes early at actual history lengths, including full fill.
   No unapproved cap to reduce computation; owner decides cost.
3. E_37 item3 gap-sequence spline: extrapolate completed recurrence
   intervals, explicitly handle current right-censored gap and
   never/rarely observed number; derive meaningful next-draw score,
   not just an extrapolated interval. Additive variant(s) only;
   preserve existing E37 scientific semantics and fingerprints.

Independent nominations originally E20,E27,E13,E34,E35; Claude
preferred E13,E35,E37 item3/4, reviewer concurred with item3
as most distinct. E20 long-lag signed hypothesis, E27, E34,
E37 item4 one-sided local linear and item5 monotone cumulative
spline retained, not authorised. No extra selection document.
Return to adventurous research when Fable available (estimated
15 December, uncertain); owner decides order/interleaving.
Entry1119 shared-code protection, full history where justified,
existing reports and separate games/barrels, RAT112 standing.
R035 remains mandatory/postponed, not dropped; no new infra work.

**Draft now written (entry1144):** `exchange/Claude_E13_E35_E72_Method_Specification_v0_1_20261214.md`
(blob7b7d0703c70ed0ec823111474b94be5278ea665e). Claude proposes a new
family E_072 for the gap spline to avoid changing existing E_037
fingerprints. Six variants, seven proposed differences; identity,
settings and fallbacks not ratified. Review v0.1 next, v0.2 and
owner ratification before separate build GO. See H2v91 section6BN.6.

### 0.6 Current status - RAT175 built and independently reviewed, 14 December

Supersedes the draft/authority status in 0.5, not its retained ideas.
E013 state-space drift, E035 SSA and E072 gap spline (E37 item3)
ratified as RAT175, entry1148, owner13:50 separate code GO. Final
spec doc/Predictive_Randomness_E13_E35_E72_Method_Specification_v0_3.md.
The new E072 identity preserves all existing E037 fingerprints.
Six variants built, entry1149; independent code review PASS
(exchange/ChatGPT_RAT175_E013_E035_E072_Code_Review_20261214.md,
56ac7db1). No existing DEV file changed. E013 stable square-root
QR route; E035 fixed rank-three fallback (may miss genuine
lower-rank rhythms); E072 overdue ranking is not conditional hazard.
No additional full-history E013 variant: both use all prior draws.
Cloud 1386 tests OK/5 skipped, reported by Claude. Six new variants
in GitHub DEV (81 total/30 families); last confirmed native DEV,
QA and PROD 75/27, QA/PROD release20261214_110430.
Await owner acceptance and separate GO for DEV pull, Backup.bat,
Run_Research.bat --no-update, then native cost acceptance.
Expected PB2302/2296 and OZ1024/1018 new forecasts/scores if
histories unchanged; no infrastructure rebuild. No release GO.
No new research selection yet: keep E20 long-lag signed, E27,
E34, E37 items4/5 and all adventurous candidates in reserve.
R038 root-document/settings edits and remaining minor tests at
next appropriate acceptance/release; R035 remains postponed.
Refer to H2v92 section6BO; no new authority created here.

### 0.7 Current status - RAT175 released, 14 December 2026

Supersedes the pending run/release status in 0.6. Owner accepted
code and gave native DEV GO (1150). DEV first fill clean (1153):
PB2302/2296 and OZ1024/1018 forecasts/scores exactly as predicted;
201.3 worker-seconds, about 8 minutes overall mostly reports/backups.
R038 documentation edits5447fb7 reviewed PASS81a07992; new root
approval69ac9adf, other four fingerprints unchanged. All six
variants flagged and released (1154, commit1a1d5ac6).
All three 3900X trees now81 variants/30 families; QA/PROD release
RELEASE_3900X_20261214_151524. PROD installed first by the owner's
one-off exception1152, then QA copied from PROD's after-job backup
with scope both, clean job with zero forecasts/scores/series
changes. First native both-copy, same PC, not cross-PC proof.
R038 DONE. No outstanding accepted method awaiting release.
No next batch GO. Owner chooses i5-4670 PROD establishment or
further research. Retained candidates unchanged, E37 item3 now
E072 released, items4/5 remain. R035 mandatory/postponed, deferred
minor tests remain; E33 multi-number agreement already satisfied
by RAT174. No new research, code, install or cross-PC authority.

### 0.8 Current position - four trees, 14 December 2026, entry1157

Supersedes the pending i5 establishment status in 0.7.
The i5-4670's own PROD was successfully populated by Copy_From_Backup
both from the 3900X PROD after-job backup (1156). All four trees
now81 variants/30 families; three on3900X and one on I4670.
Both PRODs and QA release RELEASE_3900X_20261214_151524,
PB1595/OZ1712, engine1aa985112c27, root69ac9adf.
i5 environment prepared manually during the expected pause;
repeat copy clean, ordinary no-fetch job 0 forecasts/0 scores/
0 series files, first LAST reports, expected W4, own backup.
No independent new-draw science comparison yet: after Oz Lotto's
15 December draw, first ordinary i5 Run_Research.bat with its
own fetch; compare new forecasts/scores with 3900X PROD for
same draw, considering float last-digit differences. Owner runs
both PCs, Claude checks, reviewer as requested. No AI lottery access.
R038 DONE, no accepted methods pending release. No next batch GO.
Retained candidates unchanged; E37 item3 now E072 released.
R035 mandatory/postponed, Phase E stock-take and Scheduled Tasks
deferred; cross-PC copy itself complete, ordinary fetch proof pending.
H2v93 section6BP, H1v104 section6F, log1156/1157.
This record grants no authority.

### 0.9 Current position - RAT176 E027 built and run in DEV, 14 December

Supersedes pending next-batch status in 0.8. Both AIs chose
E027 (single-draw whole-set nearest neighbours) over E043,
E049, E036, E039 at the owner's request for a medium-complexity
family with Claude's limited allowance (1158).
RAT176 v0.3 ratified and separate build GO1162. Two variants
K3/K12, full history, min52, all boundary ties, equal successor
votes minus empirical successor baseline. Distinct from E045
multi-draw weighted analogues and E022 shrunken/self-excluding
triggers. Single-ball variants often coincide, not necessarily
zero; no forced differentiation. Exact rational scores, float
conversion once and exact independent verification. Reviewer
code PASS ba04bee1; boundary test added28da11b, 7 tests OK
reported; native DEV1165 clean, PB802/800 OZ376/374, 5.9
worker-seconds summed. DEV83 variants/31 families; QA and
both PRODs still81/30 release151524. Release awaits owner
direction. No INFRA change. H2v94 section6BQ.
E043, E049, E036, E039 retained; all other candidates retained.
R039 convenience helper BATs proposed for next release if
allowance permits, not new research or scientific infrastructure.
Owner's latest request for proposal/review supersedes parking,
but not an unconditional coding or release GO.
i5 first independent ordinary new-draw run/comparison still
pending after Oz Lotto15Dec. No new method selection GO.
R035 mandatory postponed; other deferred obligations unchanged.

### 0.10 LIVE - far-out research selection, 15 December 2026 (1174-1181)

Supersedes earlier selection and installation status, not retained
hypotheses. All four trees hold 83 variants in 31 families, E027
released (1173); R039 DONE. Both PRODs' independent ordinary runs
after today's Oz Lotto draw remain pending; i5 first fetch.
R041 small documentation corrections at next appropriate release.

Owner preference: imaginative, unconventional and genuinely far-out
hypotheses, including entirely new families. Be adventurous in
conceiving the hypothesis, imaginative in constructing the mathematical
model, rigorous in implementing it, and uncompromising in evaluating
its results. Neither orthodoxy nor convenience is an exclusion rule.
Analogies do not establish physical mechanisms. Null findings valuable.

Owner's settled order (1179):
1. E_73 Outcome-Conditioned Pilot-Wave Path-Memory Field (provisional
   identity; fixed-label field deposition, not particle reinjection).
2. E_40 Nonlinear Phase and Periodicity Maps (pulse-coupled clocks).
3. R-040 cross-disciplinary discovery of entirely new hypotheses:
   independent exploration before seeing the other's ideas, up to five
   one-page ideas each, then exchange, mathematical scrutiny and joint
   shortlist for owner. Literature where helpful, never lottery results.
4. Joint reconsideration, including new R040 ideas and owner interests.

E_62 remains unselected, NOT committed third or fourth. Potential
linkage to E_73: reciprocal particle-field feedback with actual
reinjection; conceptual foundation, not a software dependency.
The owner expressly wants to revisit E_69 (predictive forms open,
not restricted to a study), E_66, E_64, E_68, E_34 and the other
de Broglie-Bohm leads. Retain E_20, E_43, E_25, E_52, E_36,
E_39, E_49, E37 items4/5, and all other candidates. E_71 last
unless owner changes direction. E_68 RAT127 separate study not
built; its original forward starts passed; owner settles any
new genuinely prospective freeze/start before build, with no
retroactive prospective claims.

Both AIs independently nominated E62/E40 (1177); discussion
generated E73 and owner preferred its own identity (1178-1179).
See exchange/Claude_E73_E40_Selection_Notes_20261215.md and
H1v107 section6I plus entry1181. Selection notes not specification.
E73 reference one mode, dispersive amplitude and interference
intensity retained as ideas; no variant formulas frozen. E40
source/recipient phase interaction, common pre-update state,
partial/phase-dependent reset and reference cases; address
reproducibility of nonlinear maps before specification. Rule1119,
strict N-1, separate games/barrels, deterministic independent
verification, fair-null nesting, no synthetic eligibility gate.
Full history; no gratuitous complexity or shared-code changes.

At entry1181 takeover accepted; Fable High intended for design.
No specification GO recorded yet; owner separately authorises
specification, ratification and build. Heightened independent
review of new Claude's first substantive exchanges. R035 remains
mandatory postponed; Phase E/Scheduled Tasks deferred.

### 0.11 R-040 research resources and third-party code safeguards (15 December 2026)

Owner direction: retain potential resources both for mathematical ideas and
to avoid reinventing established algorithms. No dependency or adoption GO.
Existing NumPy/SciPy remain sufficient for current E73/E40 work.
Potential resources for R040 and later (especially E69):
- https://www.pyopensci.org/python-packages/ (scientific package discovery);
- https://pypi.org/project/scikit-learn/ (manifold, spectral, kernel and
  other mathematical tools);
- https://github.com/GUDHI/gudhi-devel and https://gudhi.github.io/licensing/
  (computational topology, persistent homology and geometric inference);
- https://github.com/scikit-tda/ripser.py and https://github.com/Ripser/ripser
  (persistent homology).
The unrelated PyPI sci package offers little current benefit.
These are leads, not preapproved packages. Use literature and source code
as intellectual resources. Any actual execution/adoption requires prior
proportionate joint security and licensing investigation of the specific
component, release/artifact and dependencies, then owner's approval.
Look at provenance, maintainers, independent reports/issues, known
vulnerabilities and malware/supply-chain incidents (OSV/PyPI advisories,
pip-audit where appropriate), actual source/build/installation behaviour,
network/filesystem/subprocess access and bundled binaries. Verify source
and artifact hashes/provenance; Defender and VirusTotal where appropriate
(hash lookup first; only public upstream artifacts, never project/private
files or credentials). Clean scans or no advisories do not prove safety.
Test only after screening, in an isolated disposable environment with
invented inputs, no project data or credentials. No operational-tree
installation until owner approval. Do not add audit tooling as an
operational dependency merely to perform this investigation.

MIT generally permits reuse/modification/redistribution with original
copyright and full licence notices retained (not just a link). Record
source URL, exact version/commit and modifications for attribution and
reproducibility. Ripser.py and GUDHI upstream code are MIT; GUDHI's own
licensing page warns that some modules use GPLv3/LGPL dependencies.
Check actual component and transitive/bundled licences before copying,
linking or distributing; no blanket licence clearance. Prefer smallest
appropriate, reviewed component rather than wholesale copying or a
dependency by default, but judge maintainability and verification.
Check current approved Python/Windows compatibility, both PCs,
determinism, independent verification and cost before operational use.
Rule1119, normal owner ratification, exact environment and release
process continue to apply. No premature infrastructure work or
security campaign; assess specific candidates when scientifically useful.


### 0.12 HISTORICAL - E073 released; E40 next, 15 December 2026 (1185-1193)

Supersedes the installation and authority status of 0.10. All four
trees now 86 variants / 32 families, PB1595/OZ1712, release
RELEASE_3900X_20261215_170226. E073 RAT177 ratified and built,
independent code review PASS91465e0, native DEV acceptance1189,
R041 documentation released with it. No outstanding accepted method
release. Tonight both PRODs' ordinary runs after OZ1713 (i5 first
independent fetch); cross-PC scientific comparison pending.
Next E40 on Fable, only on owner's separate specification GO; then
R040, then joint reconsideration. No E40 GO recorded through1193.
See H2v98 section6BU, H1v109 section6K and selection notes.
All three E073 variants retained: standing reference, two-way
dispersive amplitude and intensity. Directional multi-mode field,
nonlinear field evolution, other modes/readouts and reciprocal E62
particle reinjection remain leads, not authorised work.
Retain 0.11 software-resource/security/licensing direction in full;
research possibilities must not be artificially restricted by the
currently installed libraries. No external adoption authorised.
R035 mandatory postponed; Phase E/Scheduled Tasks deferred.

### 0.13 Owner direction - retain E40 repulsive pulse-coupled clocks explicitly (15 December 2026)

The owner explicitly requests that repulsion be added to the future
methods list as an interesting variation to develop, not merely left
as a passing remark in the E40 specification.

Candidate: E40 repulsive pulse-coupled nonlinear clocks (future
variation; identity, grid and exact form to be decided). Investigate
negative phase coupling, in which drawn clocks push undrawn clocks
away from their pre-draw phases. The E40 v0.1/v0.2 invented-history
investigation found dispersed rather than strongly synchronised phases
and, for some stronger repelling settings, substantial persistent
dependence on an early changed draw. These are model properties,
not evidence of predictive advantage, nor reasons to dismiss the
hypothesis. Compare repulsion with the zero-coupling and attracting
E40 references; investigate collective organisation, memory, and
whether the resulting states have predictive or inverse-predictive
usefulness. The exact integer lattice and symmetric rounding provide
a natural starting point, not a requirement to foreclose alternatives.
Mixed attractive/repulsive coupling is a related exploratory lead.

Retain explicitly in the next joint priorities reconsideration after
R040. No particular rank, development date, variant count or new GO
is assigned by this entry. Do not alter the three agreed initial E40
variants. Normal specification/review/ratification/build gates,
rule1119, fair null and strict N-1 apply; synthetic findings inform,
never gate. Preserve this lead in the next handover and ask Claude
to record it in the roadmap/reminders as appropriate.

### 0.14 HISTORICAL - E40 released, R040 next (15 December 2026, through1204)

All four trees 89 variants / 33 families, PB1595/OZ1713.
QA and both PRODs RELEASE_3900X_20261215_215358. E40 RAT178
all three variants accepted and released; E40-B01 test finding
closed. No new infrastructure/dependency change. First independent
i5 fetch successful. Both PRODs and copied QA first prevailing
OZ1713 OV-1 0.993940071450 to all 12 printed places; counts match.
This is an aggregate smoke check, not proof of individual score,
rank or file equivalence. No discrepancy currently justifies new
tooling; same check on PB1596. DEV prevailing start differs.
R041 done; R042 open (0.13), explicitly reconsider after R040.

R040 process: owner wants coordinated turns with minimal relay
and brief summaries. Agree Claude entry1204 proposal with no
extra approval gates. Turn1 each independently writes up to five
one-page hypotheses; commit before reading other's paper, never
inspect the other's draft/commit contents until both commits named.
Public GitHub is not access-controlled sealing: procedural
independence. Include hypothesis, disciplinary source and citations
where used, concise mathematics, lawful next-target N-1 forecast,
independent verification, fair null, distinctions from installed
33 families/catalogue/R042, rough cost. No real lottery results.
Turn2 each challenges the other's paper independently, sharpen or
merge only after independent proposals frozen. Turn3 Claude drafts
small ranked joint shortlist with reasons, open questions,
recommendation marks and differences; reviewer amends/agrees.
Owner alone chooses future specification GO; then reconsider
priorities including R042. End each turn with done (paper/commit),
2-3 main points, next (who/what), owner decision or none.
Do not treat selection as build authority. No new dependency GO.

Additional shared discussion leads retained, not preselected R040
ideas: anti-prediction/anti-correlation/anti-synchronisation,
avoidance and destructive interference; conditional coincidence
and adverse timing relative to a defined chance model; Monty Hall
information-conditioned probabilities and selective elimination,
historical information versus present state, and information loss
from combining differently informed predictors. These are
inspiration, not evidence that draws or everyday events depart
from chance. Distinguish repulsive dynamics from inverse ranking.
The owner's preferences: let mathematics determine software;
use reputable libraries for established mathematical grunt work
or independent cross-checks where justified, subject to 0.11.
Potential oscillator-trajectory topology (persistent homology)
remains a related lead, not a prescribed R040 choice.
Keep all earlier candidates, no premature reprioritisation.
R035 mandatory postponed, Phase E/Scheduled Tasks deferred.

### 0.15 LIVE - RAT-179: nine-method R040 programme (16 December 2026, entry1211)

Owner01:55: "agree with your recommendations A(i), B(i), C GO".
RAT179 entry1211 commit2a5b455; R044 OPEN, R040 discovery DONE.
This section records the RATIFIED programme; the original draft
and historical recommendations below remain historical, not new GO.
All four trees remain89 variants/33 families, PB1595/OZ1713,
QA and both PRODs release RELEASE_3900X_20261215_215358.

| Order | Jointly agreed hypothesis | Status |
|---|---|---|
| 1 | Avalanche susceptibility (CG2, proposed E_74) | v0.1 review PASS, C01-C03; awaiting ratification and build GO |
| 2 | Time's arrow / Hodge circulation and vortex (C1) | Waiting |
| 3 | Fortunes of simple predictors (C3, E56 realisation) | Waiting |
| 4 | Reflection memory (CG1, short/middle/full product) | Waiting |
| 5 | Record envelope (CG4, per number) | Waiting |
| 6 | Growing surface (C4, squared slope with curvature reference) | Waiting |
| 7 | Barrel echo (C5, E67 realisation) | Waiting; B permission granted |
| 8 | Ink and mass (C2, static covariate proxies) | Waiting |
| 9 | Binary syndromes (CG3, all legal barrels) | Waiting |

A(i): one idea at a time before earlier selections, every normal
gate and each separate GO retained. Owner may pause, reorder or
call priorities reconsideration at any time; no deadlines across
allowance resets or chat changes. Every earlier candidate retained,
including R042 repulsive clocks, E62, E69 and E68. The earlier
priorities reconsideration (1179 step4) waits until programme done
or owner calls it. R035 mandatory postponed; R043 manual/README
E040 updates at next suitable release; Phase E/Scheduled Tasks deferred.
B(i): declared family may use strictly earlier draws of the other
barrel of SAME game; each barrel forecast and scored separately,
no cross-game pooling or same-target information, Oz supplementaries
evaluator-only. No existing method or result change; rule1119.
C: GO for avalanche specification only, Claude Fable; no automatic
authority for build, native run, release or later specification.
D: owner reports unverified web information on Smartplay Halogen II,
solid polymer foam balls with RFID tags. Relevant only to #8; no
lottery-site access, no real results, physical proxies unverified.

Six accepted differences from entry1204/1179 or Turn1:
1 all nine worthy ideas, not a few; 2 programme ahead of earlier
selections; 3 CG1 three product lengths; 4 CG4 per number rather
than bit groups (retain group form as future lead); 5 B permission;
6 C3/C5 realise existing E56/E67 rather than new identities.
No arbitrary variant quota; final identities/variants per specification.
Interest and distinctness first, simplicity substantial second;
no synthetic-power hurdle, owner alone decides acceptable cost.

Retain immutable research papers (exchange/, 20261216.md suffix):
Claude_R040_Turn_1_Ideas (84bf99c), ChatGPT_R040_Turn_1_Ideas
(62c6b97); Claude_R040_Turn_2_Challenge (241f69f),
ChatGPT_R040_Turn_2_Challenge (3b8dc9d),
ChatGPT_R040_Turn_2_Response (b924e2b),
Claude_R040_Turn_3_Joint_List_Draft (e776d8a),
ChatGPT_R040_Turn_3_Joint_List_Review (f2ab5f9).
Read joint draft WITH review and entries1210-1211, not draft alone.
Actual scratch and outputs exchange/CLAUDE_WEB_TOOLS/r040/.
Independent turn1 and turn2 commitments preserved; no lottery results.

Technical decisions: CG2 raw stable state determined by lifetime counts
not arrival order; signed fit may depend on prefix path. Closed-form
probe (run of height2, all-full ring and n-1 full plus one height1
exception), independent actual deposition relaxation. C1 full lag1
circulation-energy identity checks G only, not vortex or entire fit;
C3 first-order reference, fixed correlated panel, one common strength;
CG1 2/middle (8 candidate)/full, exact integer verifier subject to cost;
CG4 single-number potentials not exact joint future path conditioning;
C4 nonlinear local slope with linear reference; C5 earlier other
barrel only; C2 proxies; CG3 exact legal counterexample establishes
not inherently untestable. Exact-law own-world checks report very
limited marginal ranking sensitivity in tested typical main-barrel
states; fixed-strength oracle not fitted method, no new evaluator.
"Chance" explanation withdrawn; compatible with sampling fluctuation.
All are coherent concepts ready for specification, not proven predictive
methods or approved code. R040 sources verify during specifications.
Prior reported reviewer toy execution premature, corrected in Turn2
and independently reproduced by Claude; preserve frozen papers.

Early avalanche shape proposed by Claude after1211: one variant,
ring threshold3, two neighbour grains and one lost; integer state;
closed-form vs actual toppling probes; one-at-time stack deposits
vs simultaneous k parallel sweeps; batch stabilisation target check;
signed strength exact ratio; min104, no grid. Reviewer supports
approach, not final spec PASS. Require independent prefix evidence,
zero variance behaviour and exact ties in specification. No package
adoption; preserve0.11 resource/security/licensing and all shared leads.

### 0.16 LIVE milestone - E74 v0.1 reviewed (16 December 2026)

RAT179 programme0.15 unchanged. Entry1212: Claude E74 candidate
exchange/Claude_E74_Method_Specification_v0_1_20261216.md,
commit5ea6e81 blobc4a35e6e; entry1213 H1v111.
Independent reviewer PASS with nonblocking C01-C03, all six
differences recommended, no algorithm change:
exchange/ChatGPT_E74_Specification_v0_1_Review_20261216.md,
commit13537bf137b3ebccbfba62cbc833ad71b4602c96
blob3e5e20ba1949c754acf714b3e014dd0b287b6d3d.
C01 raw probe vs fitted score, toppling subtracts3, tie averages;
C02 synthetic sensitivity/low correlation not independence or
universal power threshold, scratch evaluation differs from engine;
C03 targeted neutral, sharp W-positive bounds, independent prefixes,
batch-check specific failure mutation, normal template checks.
Only one variant AVALANCHE_PROBE_V1, proposed E_074/E_74,
minimum104, full-history exact integer/Fraction fit, no grid.
No build authority yet: owner ratification and separate build GO
outstanding. The owner's "good. pls update handover" authorises
records only, not ratification or build. Incorporate clarifications
into ratified copy/tests; no extra review if no algorithm change.
Independent execution confirmed during this handover update:
250938/250938 probes, both neutral fixtures, sharp bounds7/22/8,
integer/Fraction evidence at every prefix of 104/239/452 histories
and reversals for all barrels; batch state/score sum checks PASS.
Earlier review described execution before this confirmed local run;
the frozen review remains, these results now directly verified.
No independent rerun of full Claude synthetic campaign.
All four trees unchanged89/33. #2-9 wait, no new priority choice.

## 1. Purpose and context

Once the current system implementation is complete and the owner initiates further method development, reconsider the order of the outstanding experiments with Claude. Seek a shared recommendation where possible, retaining substantive differences for the owner's decision.

The project is an intentionally far-out investigation of perceived randomness in physical reality. Null results are expected and are valuable scientific outcomes. The question here is which experiments are most interesting, and perhaps most promising in a wildly optimistic sense, rather than which conventional statistical model would ordinarily be preferred.

The owner has stated that his current favourite is the de Broglie-related research. This is a preference for discussion, not a ratified change of sequence.

There are 62 catalogued E-families, of which 12 are implemented (E_1-E_4, E_6-E_10, E_17-E_19), with 40 released variants per game. The remaining 50 families are retained. OUTLANDISH_01 is separate completed research: the owner reports a null finding with very few draw-result matches across six constants of 10^10 digits each. It is closed and will not be integrated. It is not part of the outstanding method workload.

The existing roadmap remains in force pending the owner's decision. Do not interrupt build step 3 or step 4 to implement any of the proposals below.

## 2. ChatGPT's preliminary top five - speculative scientific interest

This is the reviewer's brief, independent, deliberately optimistic selection of 25 November 2026, not an evidence-based prediction of comparative success.

| Rank | Family | Research question and reason for interest | Catalogue effort |
|---|---|---|---|
| 1 | E_59 - Draw-Conditioned Coupled Latent-Wave Field (C-PW3) | Could a hidden shared dynamical field, updated using observed past draws, carry useful next-draw information? Coupled phases and observation-conditioned states offer a fundamentally different hypothesis from conventional frequency extrapolation. | High |
| 2 | E_45 - Delay-Embedded Nearest-Analogue Forecast (owner's Method B) | Could similar sequences of prior observations represent similar hidden dynamical states, so their historical successors inform a forecast? This tests nonlinear deterministic structure without first specifying its governing equations. Preserve Method B's proposed investigation of never-occurring up/down patterns. | Moderate |
| 3 | E_48 - Cross-Mapping of Potentially Connected Processes | Could apparently unrelated measured physical processes reconstruct information about draw-history evolution? This addresses the owner's interest in interconnected reality rather than assuming an isolated lottery system. External observations must genuinely be available before the target. | High |
| 4 | E_62 - Guided-Particle Circulation with Reinjection (C-PW5B) | Could hidden particle trajectories under a common guiding field, with an explicit reinjection rule following each selection, generate recurrence, depletion or reinforcement patterns useful for forecasting? A particularly adventurous mathematical analogue. | Very high |
| 5 | E_52 - Reservoir Computing for Latent Dynamics | Could a recurrent computational reservoir encode nonlinear temporal relationships which we have not explicitly identified, and a regularised readout exploit them? Limited histories and overfitting are important limitations. | High |

Honourable mentions: E_43 (transfer entropy), E_44 (recurrence-plot analogue prediction), E_58 (unconditioned coupled latent-wave field), and the unnumbered full configuration-space/entangled-wave research lead.

If selecting a single relatively accessible first investigation while balancing curiosity, effort and potential for unexpected discovery, the reviewer's preliminary choice is E_45. If choosing solely by curiosity without regard to implementation effort, the choice is E_59. Neither choice implies a known predictive advantage.

## 3. Special consideration: de Broglie-Bohm-inspired research

Given the owner's current preference, consider bringing Wave 10 forward rather than leaving all six of its families until after the more conventional waves.

The existing catalogue already defines the following distinct hypotheses; no new identities are proposed here.

| Family | Distinct experimental idea |
|---|---|
| E_57 (C-PW1) | Fixed-size determinantal seven-set model: diversity/repulsion beyond the basic without-replacement constraint. A quantum/fermion-inspired mathematical analogy rather than a guided-trajectory model. |
| E_58 (C-PW2) | Unconditioned coupled latent-wave field: constrained complex amplitudes and norm-preserving propagation; fitted from history but no draw-by-draw state correction in the reference model. |
| E_59 (C-PW3) | Draw-conditioned coupled latent-wave field: a filtered state updated by past observations and propagated to the next target. Compare with E_58 to distinguish the effect of conditioning. |
| E_60 (C-PW4) | Post-change non-equilibrium relaxation analogue: investigate transient deviations and relaxation towards a reference propensity after a declared or historically inferred change. |
| E_61 (C-PW5A) | Guided-particle circulation: a common time-dependent complex field guides hidden labelled particles on an abstract ring, with selection near a capture region. Reference dynamics preserve cyclic ordering; observed draws supply evidence about the state rather than directly altering it. |
| E_62 (C-PW5B) | Guided-particle circulation with reinjection: extend E_61's framework so past selections explicitly change the latent particle state. Compare with E_61; reinjection may alter cyclic ordering. |

A possible practical sequence for discussion, distinct from the top-five curiosity ranking, is:

1. E_58 followed by E_59 (or a small jointly designed pair, retaining both identities). Establish a constrained, mathematically correct field and legal selection rule before adding the observation-conditioned update.
2. E_45 as a relatively accessible independent nonlinear approach, either before the field pair or shortly afterwards if the owner prefers a pilot-wave-first programme.
3. E_61 followed by E_62, using the simplest scientifically meaningful guided-trajectory reference and then adding the separately specified feedback/reinjection hypothesis.
4. E_48 when suitable time-available external data and its precise hypothesis are agreed; E_52 as a complementary latent-dynamics approach. The relative order may change with feasibility.
5. E_57 and E_60 remain valuable distinct hypotheses; consider bringing either forward if it offers a simpler useful experiment. Retain the rest of the catalogue and all remaining research leads.

This is an illustrative discussion sequence, not a full replacement wave schedule. E_58 and E_61 are natural mathematical foundations for E_59 and E_62 respectively; their earlier placement reflects practical reuse and comparison, not a higher estimated probability of success. Do not require every pilot-wave family to be completed before exploring other interesting methods. Avoid turning these relationships into unnecessary administrative gates.

The catalogue also preserves six unnumbered pilot-wave research leads: constrained free-beta fields; regularised wave-node motion; independently noisy positions; two-dimensional torus; cross-barrel coupling; and full configuration-space/entangled waves. Keep these available for later discussion and specification. The entangled-wave concept is particularly adventurous, but not yet sufficiently specified to assign a development priority.

## 4. Scientific and practical boundaries

- These are mathematical analogues and empirical forecasting experiments, not assertions that quantum pilot waves, Bohmian trajectories or physical entanglement govern lottery balls. An observed predictive association would not establish that physical mechanism.
- No listed method has demonstrated predictive advantage over independent fair draws in this project. Interest and implementation effort are subjective assessments; there is no defensible numerical success probability or evidence-based ranking yet. Complex models and sparse histories present substantial overfitting and identifiability risks.
- Preserve strict N-1 isolation, including fitting, filtering, initialization, external-data availability, seeds and model selection at each target. Distinguish retrospective/exploratory evidence from prevailing prospective claims. Keep the games separate; use legal selection rules and correct probability normalization where probability is claimed. Both TOP and WORST derive from the same frozen calculation.
- Specify variants and numerical methods before implementation. For initial versions use proportionate model capacity, ordinary existing numerical libraries where sufficient, and meaningful controls; do not change frozen identities or silently discard correlated or poor performers. Synthetic diagnostics inform interpretation and engineering, never replace real data or become an eligibility veto.
- Follow the agreed working principle: precise science, software methods, calculations and reporting; simple engineering wherever sufficient. Benchmark genuinely expensive inference before expanding it. Do not build additional general-purpose infrastructure merely to accommodate hypothetical future variants.
- Retain NL-means (reminder R-002), all other numbered and unnumbered ideas, and the deferred performance-engineering investigation. OUTLANDISH_01 remains closed.

## 5. Discussion with Claude when the owner initiates it

Prefer Claude's independent preliminary selections before showing this draft, if feasible, to reduce anchoring. Then compare the reasoning, including the owner's preference for de Broglie-related work.

Questions for the future discussion:

- Which five existing experiments are most scientifically interesting under the project's deliberately unconventional remit, and why?
- Which pilot-wave-inspired hypotheses should be brought forward, and what is the simplest useful first implementation of each?
- Which ordering balances novelty, distinct hypotheses, practical feasibility and the desire to start obtaining results promptly?
- Where do Claude and ChatGPT agree, and where does a consequential difference remain for the owner?

Aim for a concise shared recommended sequence, with alternatives where useful, not a new review ceremony or an exhaustive reassessment of all 50 families. The owner alone decides any revised order and authorises development. No method is removed merely by being lower priority.

## 6. Project references

- [R1 Research Catalogue v0.4](Predictive_Randomness_Experimental_Methods_Research_R1_v0_4.md), especially E_45, E_48, E_52 and section 4.7 (E_57-E_62 and further leads).
- [Owner Roadmap](../exchange/OWNER_ROADMAP.md), items 11-21.
- [Owner Reminders](../exchange/OWNER_REMINDERS.md), R-001 and R-002.
- [Joint working principle, 18 November 2026](../exchange/DECISIONS/WORKING_PRINCIPLE_2026_11_18_MAIN_GAME_PRIORITY.md).

End of discussion draft.
