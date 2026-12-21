# RAT-191 | E_029 and E_030 independent build review

21 December 2026. **PASS for both families** at 6c157d6c881202913bcef79724729af7267aa9a6.
Reviewed against the ratified v0.3 sections 2, 3.1, 4A and 7, the template and E_031.
Records ecf437a5, entry 1335. No later build changes through 85bda48d.
No blocking finding. No operational GO. No change proposed to a ratified choice.

## Findings

1. **E_029 FIRST_OUT_V1 passes.** The running counts include the last permitted draw. The independent
   exit lists count firsts and appearances and check T and kT. Each first earns k-1, each other exit
   loses one. This proves zero total and zero for the one-ball barrel. The section 4A figures follow
   from 7, 6 or 13 firsts among 13 appearances, giving 36, 29 or 78. The rest give -13 or 0.
2. **E_030 EXIT_LINK_V1 passes.** With m occasions, W the weight sum, Q the square sum and y the
   successor indicator, expanding sum (mw-W)^2 gives m(mQ-W^2). The running numerator before the
   final factor m is m sum(wy) - W sum(y). The occasion route computes both centred sums directly.
   Its second identity follows because each successor has k members and sum u is zero. Both routes
   give zero for absent, single or constant-position triggers. The library ends at T-1 with D_T
   contributing membership only. The query uses D_T's actual 2p-(k+1) and excludes self. No own
   link enters either map or score, although intermediate counts can include self. For k=1 every
   weight is zero. Swapping positions 2 and 6 reverses the two active query contributions in 4A.
3. **Interface and isolation pass.** IDs, wrappers, manifests, settings and both games agree. The
   reader supplies the assumed operator order, no dates, no supplementary numbers, strictly earlier
   draw numbers. The 52-draw minimum is a threshold, not a rolling window. Verified the task/view
   guards and the 51/52 boundary. Scores only, no probabilities. The engine owns the tie order and
   both ends of one ranking. Both mathematical routes are exact. Production verify compares the
   float list exactly after conversion. It cannot distinguish rational differences rounding alike.
   The two E_030 link calculations are separate but share the final query. The independent check
   below covers the whole calculation before conversion, including that shared step.
4. **Test evidence passes.** The two modules contain 32 and 39 tests. The 7,776 orders are for one
   fixed five-draw set sequence per family on the first route. The fixed-earlier E_030 check uses
   all final orders at selected prefixes. These are checks of the proof in section 3.1. Hand answers,
   the separate definition, the nonzero own-link sum, changed successor membership, final order,
   reversal, renaming and the engine fixtures test distinct errors. The diagonal sum alone would
   not establish each link. The toy map and the independent full-map checks cover that distinction.
   All 15 + 16 plants discriminate. Because answers_by also accepts exceptions as differences,
   I traced the mutants. The two closed-form plants hit the intended guards. The other calculation
   plants returned results and failed the comparison or relabelling property. The 14 interface
   plants produced the expected case failures. The two status plants accepted the wrong status
   that the originals refused. The E_029 test named drawn_count_not_weighted_by_k actually removes
   k from the first-out term. Its planted change is valid.
5. **Documentation, non-blocking.** The Appendix B count, numbering, order view and catalogue
   changes and the README release history are consistent. For item 19 prefer "Under fair orders,
   the expected score is zero for any fixed history of sets." Its variance can depend on the drawn
   count. For item 20 prefer "For each candidate, multiply each other last-draw ball's learned
   slope by its latest exit weight and add the products." Summing slopes alone would be wrong.
   The same shorthand occurs in the E_030 manifest description. The README's "from the order
   alone" omits successor membership. Clarify the prose at a convenient edit. No manifest change
   requested for this review. The code and ratified formulas agree.

## Scope and next step

Coding practices met in substance. Template impact NONE. The drawn-order adaptations follow E_031
without a shared change. No extra Windows or full-suite run recommended under entry 1264.
The source discovery returned 106 variants in 40 families, none refused. Engine identity excludes
the two method directories (research/code_identity.py, installer/layout.py and deploy/tree_parts.py).
On unchanged data with current existing results, only these two methods need initial forecast
computation. Ordinary scoring, reporting and study processing still apply. A new draw or corrected
input would independently change the work. The owner decides the DEV run and separately any release.

## Reproduction under entry 1257

In an isolated scratch copy of the above commit, from the repository root, Python 3.12.16 on Linux,
assertions enabled, OPENBLAS_NUM_THREADS=1. Invented inputs only. The reviewer script and outputs
are in exchange/CHATGPT_WEB_TOOLS/e29_e30/. The suite script is already committed in Claude's folder.
I used a byte copy of that runner at the scratch root. Use a fresh disposable temporary folder.

```text
python -B exchange/CHATGPT_WEB_TOOLS/e29_e30/check_exit_order.py
python -B exchange/CLAUDE_WEB_TOOLS/e29_e30/run_tests_e29_e30.py a_p_r_i_r_DEV tmp_tests
```

- check_exit_order_output_20261221.txt covers the four supplied digests, discovery, exact oracle
  and plant tracing. All four hashes match. For E_029 each first beats each other exit once.
  For E_030 the slope is sum of pairwise weight differences times outcome differences divided
  by sum of squared weight differences. Both sums multiply their centred counterparts by m,
  so the ratio agrees. The query weight is the forward index minus the reversed index.
  All 55 invented histories agreed on 41,998 off-diagonal links and 1,276 scores per family,
  including both main sizes and the one-ball barrel. Short histories here exercise the pure
  functions. The actual engine threshold is tested separately.
- run_tests_e29_e30_output_20261221.txt records the unmodified runner. 356 tests counted,
  355 passed, one 3900X placement test skipped, zero failures or errors. Same outcome as
  Claude's Python 3.13.18 run. I read the runner's summary because it does not propagate
  unittest failure via its process exit code.

No claims of a native Windows run or predictive benefit.

END.
