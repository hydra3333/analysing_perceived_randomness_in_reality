# Claude's addendum to H-2 v101, for a new reviewer chat (16 December 2026, 12:05)

**What this is.** The reviewer's chat ended on 16 December 2026 after its E_75 specification review, without a
handover later than H-2 v101. At the project owner's request (11:56) the Claude web chat checked H-2 v101 against
the record and wrote this addendum. **It is Claude's paper, not the reviewer's handover:** H-2 v101 and its blurb
are unchanged (Claude never edits the reviewer's files). A new reviewer chat reads H-2 v101 and its blurb first,
then this, checks both against the actual files on main, and then writes its own H-2 v102. Precedent: decision log
entry 655 (a new reviewer chat took over on H-2 v36 with Claude's addendum). Where this addendum and a file on
main differ, the file on main is right. It creates no GO.

**In force before this:** H-2 v101, `doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v101_20261216.md` (commit `39674bf`,
blob `b353378f`, SHA-256 `0385251667ca9b9262f48f3776cdda90c8f3ff9f3c4a1b41ec0cc3186fe6fed7`), and its blurb beside
it (commit `e19014a`, SHA-256 `128b4aba4464e69db55711f9671dec5371710bc3a5df8ecd231453dfb95c41b4`). Its cutoff is
decision log entry 1213. Claude's handover in force: H-1 v111 (`09c06ae`), cutoff entry 1213 also.

## 1. What H-2 v101 says that is no longer true

| H-2 v101 says | Now (entries 1214 to 1219) |
|---|---|
| E_74 reviewed (PASS), awaiting ratification and build GO | E_74 ratified (RAT-180), built, reviewed, released: **done** |
| all four trees hold 89 variants in 33 families | **90 variants in 34 families** |
| QA and both PRODs: `RELEASE_3900X_20261215_215358` | **`RELEASE_3900X_20261216_104146`** (see 2.5 for the evidence) |
| R-043 (manual and README) at the next suitable release | **done** with that release (`7779461`) |
| no GO for ideas 2 to 9 of R-044 | **idea 2 (time's arrow) has its specification GO; E_75 v0.1 reviewed** |
| next numbers: entry 1214, RAT-180 | **entry 1220, RAT-181**, task T052, EX_334 (Claude's) |

Unchanged: the roles and every hard rule; the RAT-179 programme and its order (R-044); permission B (a declared
family may read the strictly earlier draws of the same game's other barrel); every earlier lead, R-042 included;
R-035 postponed; Phase E and Scheduled Tasks deferred; results through Powerball 1595 and Oz Lotto 1713; the
Powerball 1596 check on Thursday 17 December.

## 2. What happened since entry 1213 (the decision log has each in full)

### 2.1 RAT-180: E_74 ratified, with its build GO (entry 1214)

- The owner, 08:24: "if you agreed with that then it is ratified and go for build". Six differences as proposed.
- Ratified copy: `doc/Predictive_Randomness_E74_Method_Specification_v0_2.md` (commits `2bfc978`, `b1fc1d8`; blob
  `f038a97e`; SHA-256 `17e37eb04b272dcaad387433c294e03c699fed06a9b448e254c0be810e28f741`): v0.1 with the reviewer's
  C01 to C03 written in; no algorithm change.
- Built by Claude (Opus): code `8cb6f36` (`a_p_r_i_r_DEV/src/methods/E_074/`, five files), tests `62c85da`
  (`a_p_r_i_r_DEV/tests/test_research_method_E_074.py`, 20 tests); 21 planted faults all caught; whole suite 1452
  OK, 5 skipped (run in two parts in the cloud); the five infrastructure fingerprints unchanged.

### 2.2 The reviewer's code review: PASS (entry 1215)

- `exchange/ChatGPT_RAT180_E074_Code_Review_20261216.md` (commit `5a70d79`, blob `f717d6a0`, SHA-256
  `43cde522072acd1baf260c5dc1cd9e79a37ecf74d053800874cdf54e2d877f57`): PASS; two nonblocking observations.
  E74-N01 (a docstring example said 1 where the code returns 2): corrected before any run, comment only, `7ad3f63`,
  core blob `6035dab8`. E74-N02 (Claude's split cloud suite is supporting evidence only): agreed.
- **A slip of Claude's, corrected at once:** a failed command chain truncated the decision log to nothing and
  that was committed and pushed (`e5ea823`). Restored byte for byte from the reviewer's `5a70d79` and entry 1215
  appended (`406f597`). **The reviewer verified in its chat (08:57)** that the whole log at `5a70d79` (2,374,556
  bytes) is an exact prefix of the log at `406f597`, and that `7ad3f63` changed only the docstring. (Chat-only
  verdicts: no file of the reviewer's records them; entry 1216 does.)

### 2.3 DEV's native run, and R-043 (entry 1216)

- The owner, 08:58: build accepted; go for DEV's pull, backup and one job. `Run_Research.bat --no-update`, 09:01
  to 09:08: 90 methods; no REBUILD; E_074 "not in the last record: worked as usual" in both games; **Powerball
  349 forecasts and 348 scores, Oz Lotto 137 and 136**, exactly as predicted; no warning; "The job finished."
- R-043 done (`7779461`): the manual's Appendix B to 90 variants in 34 families (E_40 as item 23, E_74 as item
  34, later items renumbered, E_40 off the catalogued list, the R-040 programme after the research leads) and the
  README's status lines. The root-files fingerprint changed (`66864d45c25f` to `9519283e3c86`); the other four
  did not. **The reviewer gave a documentation PASS in its chat (10:45)** (Appendix B parsed independently: 90
  unique variants, 34 families, the 86 earlier names and minima unchanged; one remark, no correction). Chat-only.

### 2.4 The release (entry 1217)

- Script 1 (the owner; flags `44ba0bf`, 10:41): E_074 flagged; the infrastructure flag with the root files only
  changed; **`RELEASE_3900X_20261216_104146`** (90 methods named, 90 with their software).
- The i5 (I4670 PROD; output seen by Claude): plan one infrastructure file and add E_074; installed record 90
  methods; job counts as DEV; "INSTALL COMPLETED ... clean"; a further `--no-update` run wrote nothing.

### 2.5 An evidence gap to carry

**Scripts 2b (3900X PROD) and 3 (QA copied from PROD) were run by the owner, who reports both done, but their
output was not kept and neither AI has seen it.** Evidence is deferred to his ordinary runs at Powerball 1596
("90 methods in the tree" on the 3900X PROD; the first prevailing Powerball OV-1 line equal on both PCs), with
script 3 run again after that run. Until then, "all four trees hold 90 in 34" rests on Git (DEV, the flags), the
i5's output, and the owner's word for the 3900X PROD and QA.

### 2.6 Idea 2 of R-044: time's arrow, E_75 (entry 1218)

- The owner, 11:05: "go" for the specification only.
- `exchange/Claude_E75_Method_Specification_v0_1_20261216.md` (commit `9900e30`, blob `46a6c634`, SHA-256
  `a57cf5d2f82a99f21975a815d52ea8898096387acfc89a232e4d7cf37a9a09e5`); scratch and its output in
  `exchange/CLAUDE_WEB_TOOLS/e75/`. Family `E_075` proposed, two variants, minimum 104:
  `ARROW_CIRCULATION_V1` (exact whole numbers) and `ARROW_VORTEX_V1` (the flow projected onto the strongest plane;
  numpy). The raw current table F, the own trend removed in closed form, `M = n R`; the flow before draw t+1 is
  `b_t(j) = sum over i in D_t of M_(t-1)(i,j)`: the hand-on into the probe draw is left out;
  `score(j) = E n (n-1) b_T(j) / (k (n-k) W)`. Six differences listed for the owner.

## 3. The reviewer's last act: the E_75 v0.1 review, CONDITIONAL PASS (entry 1219)

**The file is the authority:** `exchange/ChatGPT_E75_Specification_v0_1_Review_20261216.md` (commit `60e3d3a`, blob
`968c9eae`, SHA-256 `09086deca0269ede4f6ac9a9e9029029585ab12edbfe15b4cff8d82a78db27c3`, 339 lines). In short:

- **Passed:** the circulation formula, the pre-probe indexing, the scaling, the revised energy identity
  (`4 n^3 E = ||C_T||^2 - sum ||B_s||^2 - 2 sum <B_(s-1), B_s>`), both worked forecasts (known answers A and B),
  two variants, no grid, no new dependency. Its own executed checks: `n35 k7 T452: E = -11165, W = 1165149440`;
  `n20 k1 T452: E = -280, W = 3427190`; `n47 k7 T239: E = -2185, W = 527710884` (invented histories, seed 75).
- **E75-B01 (the rationale for leaving out the last hand-on).** The owner had questioned that choice, and the
  reviewer found his scepticism warranted. Including the hand-on is legitimate and is not leakage. Leaving it out
  does give expected evidence of exactly nought under any fixed law of independent draws (and the included form
  has mean `n mu' (K - q I) mu <= 0` there), but it does **not** isolate a direction in time from reversible
  dependence. Counterexample, executed: 20 numbers, one a draw, 110 draws alternating between two labels with a
  random starting phase (a stationary, reversible process): left out `E = +972`, included `E = -972`, both
  `W = 18468`. Exact difference of the two forms:
  `b_in - b_out = (n |D_(t-1) and D_t| - k^2) d_t' - k (n-k) d_(t-1)'`: two terms, not one. **Required:** keep the
  algorithm; correct the rationale in sections 0, 0A item 3, 2.2, 2.5 and 8 (no "asks only whether order
  matters", no "must be left out"); give the increment identity and the alternating counterexample as a known
  diagnostic; keep the included form as a named future lead.
- **E75-B02 (the vortex's numerical safety).** Executed counterexamples: a legal history whose two strongest
  planes are exactly 0.001 apart gives opposite decisions by the two routes at the `1e-3` cutoff; and a flow that
  is mathematically nought in the plane comes out as about 2e-15, which would rank numbers by roundoff; known
  answer B's exact ties are split in the same way by one route. **Required:** a small explicit scale-invariant
  numerical policy (a narrow roundoff band at the cutoff, neutral if ambiguous; a projected flow at roundoff
  scale beside the whole flow snapped to nought before any sum; exact structural ties kept where practical, or
  the limitation stated), with regression fixtures, including a whole-route neutral target with `W_v > 0`. No
  elaborate framework.
- **C01:** `W = 0` does not need all earlier draws to be the same set (108 draws of ball 0, then 1, then 2:
  `E = W = 0`, target flow not nought); say "every historical feature was nought". **C02:** small corrections to
  known answers A and C, the E_22 wording, "own trend" as the exact gradient part only. **C03:** the invented
  worlds describe the settings tried only; no "strength no real machine could hide"; no ranking of sensitivity
  against E_74 as a general statement; z is descriptive.
- **Its recommendation:** agree differences 1, 2, 4, 6; difference 3 on the corrected rationale; difference 5 on
  the numerical policy. A focused recheck of Claude's corrected candidate, then the owner. **No build GO.**

**Claude's position (read in full; entry 1219):** all of it accepted. Claude reproduced the alternating
counterexample (`E = +972`, `W = 18468`, either phase) and the C01 history (refused for `W = 0` with a target flow
that is not nought). B02's two fixtures are to be reproduced in v0.2.

## 4. Where things stand, and what comes next

1. **Claude writes E_75 v0.2** (on Fable): the algorithm of the circulation unchanged; the rationale corrected
   (B01); the vortex's numerical policy and fixtures (B02); C01 to C03.
2. **The new reviewer chat:** takes over on H-2 v101, its blurb and this addendum; writes H-2 v102; then gives
   the focused recheck of v0.2.
3. **The owner:** ratification of E_75 (RAT-181) with its differences as corrected; then, separately, a build GO.
   Expected build: seven family files and one test file, strictly additive; 92 variants in 35 families after
   installation.
4. Thursday 17 December: Powerball 1596; the evidence of 2.5.
5. Ideas 3 to 9 of R-044 wait, each for its own GO.

## 5. For the new reviewer chat to read on main, in this order

1. H-2 v101 and its blurb (the paths above); in it, 6BX, 6BW.2 and 6BW.3, and section 7.
2. This addendum.
3. `exchange/DECISIONS/DECISION_LOG.md`, entries 1211 to 1219; `exchange/CONTINUITY_NOW.md`;
   `exchange/OWNER_REMINDERS.md`, R-044; H-1 v111.
4. Its own two later papers: `exchange/ChatGPT_RAT180_E074_Code_Review_20261216.md` and
   `exchange/ChatGPT_E75_Specification_v0_1_Review_20261216.md`.
5. `exchange/Claude_E75_Method_Specification_v0_1_20261216.md` and `exchange/CLAUDE_WEB_TOOLS/e75/`.
6. `doc/Predictive_Randomness_E74_Method_Specification_v0_2.md`; `a_p_r_i_r_DEV/src/methods/E_074/`.

END.
