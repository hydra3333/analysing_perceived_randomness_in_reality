# RAT-187 B | Exit order v0.1 | Independent review, turn 2

20 December 2026. CONDITIONAL PASS on 3c0fa794, entry 1327.
Reviewed Claude_Exit_Order_Specification_v0_1_20261220.md
(SHA-256 2586bf555b80dafabfccd752fa4c8bd72614f632ecf5a9d292faf030a2de9b66).

Recommend D1(i) and D2(i) after the corrections below. Each proposed score changes next-draw inclusion tickets in circumstances where the installed comparators give the same forecast. Keep both formulas. A short v0.2 clarification and focused recheck will do. No additional world, power gate, input, measure or build. Decisions belong to the owner.

## EO-C01 | Condition on the whole sequence of sets

Amend sections 2.2, 3.1 and 7. Given the entire sequence of sets, independently permute each uniformly. Then each E_29 increment has zero conditional mean. For E_30, also condition on all orders through T-1. The links now are fixed, including the last successor SET. Each current weight has conditional mean zero. This proves the claimed result even given the links. The enumeration used that reference, 7,776 permutations per history.

Uniform order given each set alone is insufficient. Fix sets 123, 123, 145. Randomly order the first, reverse for the second, and relabel the first by 1,4,5 respectively for the third. All three are marginally uniform. Only trigger 1 can contribute to ball 2. Its library weights are w and -w, responses 1 and 0. For w nonzero its slope is 1/(2w) and current contribution 1/2. Otherwise it contributes zero. Mean 1/3. To extend to T=52 prepend 49 independently ordered copies of 456. Trigger 1 is unaffected and 4 and 5 have current mean-zero weights independent of their links (their earlier successor sets are fixed).

Keep the fair-middle weight. Subtracting the trigger's historical mean would lose the simple conditional-on-training argument. Avoid claiming that this necessarily destroys the weaker sets-only result. Given the sets and a trigger's multiset of library weights, their assignment to occasions is exchangeable, the denominator is fixed and the centred numerator averages to zero. Its product with that historical mean therefore also averages to zero.

Section 9 item 4 is a clarification. I would correct my own earlier caution here. Zero conditional mean implies zero covariance with any finite set-history statistic by iterated expectation, including each raw unordered score under the fair reference. It gives neither independence nor the same conclusion after ranking. The static race changes the order law too. It does not isolate a frequency mechanism.

## EO-C02 | State the laws and the quantity being measured

In 3.2 specify persistent first-exit worth 8/5 against five unit weights, then a fair remainder. This gives q=8/33, contrast 2/11 and inclusion 6/11. The sign link needs that remainder and persistence. For the pure-order case specify fresh fair sets conditional on the entire observable past and first-exit worth 3 among the selected three for the favourite. Its conditional first chance when selected is 3/5 and the contrast is (3 times 3/5 minus 1)/2 = 2/5. Equal marginal inclusion alone would allow prediction. For expected hits it suffices that every next inclusion given the past is k/n.

In 3.3 spell out the previous fair draw, baseline k/n when 1 is absent, a uniform remainder given 2's inclusion or absence, and a fresh uniform order. With I indicating trigger 1, Y the next inclusion of 2 and w its trigger weight, the direct E_22 population contrast E[I(Y-k/n)] vanishes. The reported -1/15 is E[I w Y] = -(k/n) e Var(w)/(k-1), with Var(w)=8/3. The population slope given I=1 is -e/(k-1) = -1/20. Neither figure promises a particular fitted score. A finite sample can give a nonzero E_22 estimate. Fixed size requires the other changes to sum to the opposite change. Sharing it equally, hence the -1/(n-1) own echo, requires the symmetric remainder. The partner race of section 4 is a separate law.

## EO-C03 | Demonstrate separation without claiming exclusive detection

Use these two short examples in place of categorical blindness in sections 0, 4, 5 and 8. Both use 52 earlier draws on either main barrel. A, B, C, D are consecutive disjoint blocks of seven starting at 1, 8, 15, 22. All E_22 lags are set-only. E_31 PREV has no repeats. For LAST each previously seen block contributes one exposure per position at each step and a returning block contributes one hit per position. Thus both E_31 vectors vanish throughout these comparisons.

* E_29. Cycle ABCD thirteen times. In each of A, B, C alternate the first two labels as first out. In D always use its first label. Compare with using labels three and four instead and label three in D. The seven designated labels have positive scores and every other score is nonpositive. The TOPs are disjoint. Persistence of the first-out law in EO-C02 supplies the link to inclusion.
* E_30. Alternate B,A,C,A for thirteen cycles. Before B use A in natural order, before C swap its positions 2 and 6. Vary only that swap on the final A. Only two triggers have varying weights. Each contributes +1/2 to every B label and -1/2 to every C label in the natural final order. The swap reverses both signs. TOP and WORST exchange B and C. E_29 is identical. No boundary tie affects either example.

These prove a different ranking response even against ORDER_LAST_V1. They establish no real advantage. The simulation compared ORDER_PREV_V1 and TRIGGER_LAG1_C52_V1 only. Say which columns were near chance in the displayed worlds. Allow indirect effects, including the echo. Treat the static-world explanation as plausible. E_31 LAST does use individual last places, so specify the distinctive E_29 statistic as accumulated first-out excess for each label.

## EO-C04 | Evidence wording and choices

Four floating implementations were compared with exact scores on three histories. Frequency was outside that loop. Random permutation ties and floating computations approximate the adapter. The installed readout uses TIE_SHA256_V1 and one ranking. Close scores alone do not prove identical tickets. The strict boundaries above remove this concern for the separation proof. Cluster errors 0.007 and 0.009 are rounded maxima per cell, not paired errors or strict upper bounds. Keep the tables and illustrative Z values. The 1.43 and 1.67 first-chance ratios refer to 7/35. Worth 2 gives 1.74 times fair on 7/47 (94/54). The size comparison to the earlier oracle is approximate.

Section 9 covers the material differences I found, subject to item 4 above. The two-family choice needs the owner's explicit D2. Keep the linear weight. It uses all positions, changes sign cleanly under reversal and can respond when first place never changes. Keep unshrunk slopes as the simple baseline. Equal expected counts do not imply equal precision. At T=52 a current trigger has only 51k/n earlier occasions on average under fair draws (10.2 or 7.6), with variable spread. At build time include V=0 with repeated identical positions, two distinct positions, exclusion of the diagonal, the final successor boundary and the one-ball case. The section 7 running moments, worked links and both answer vectors check out. No reason to park either form. E_30 adds a cross-number relationship. E_29 meets the narrower efficiency condition in its own law.

## Evidence under entry 1257

Invented histories only. Independent reruns with Python 3.12.16 and NumPy 2.3.5 of the scripts at 3c0fa794 in exchange/CLAUDE_WEB_TOOLS/exit_order. Complete printed outputs are identical after CRLF to LF conversion to the two committed files exit_order_exact_checks_output_20261220.txt and exit_order_invented_worlds_output_20261220.txt there. This includes all tables and Z rows. Seed 20261220, 1,000 worlds per kind and size. Reproduction from that folder and comparison code follow.

```sh
python -I -B exit_order_exact_checks.py >exact.txt
EXIT_ORDER_WORLDS=1000 python -I -B exit_order_invented_worlds.py >worlds.txt
```

```python
from pathlib import Path
from hashlib import sha256
for name, local in [('exact_checks','exact'), ('invented_worlds','worlds')]:
    b = Path(local+'.txt').read_bytes().replace(b'\r\n',b'\n')
    ref = Path('exit_order_'+name+'_output_20261220.txt').read_bytes().replace(b'\r\n',b'\n')
    print(name, 'equal', b == ref, len(b), sha256(b).hexdigest())
    assert b == ref
```

```text
exact_checks equal True 5714 541dbbcad8363426e68b1f3490171e1ef92ec2e8c1a5d8e32a27ce6a89267eec
invented_worlds equal True 4002 365210b3723a6b945ace27c92d86d5f6477900c92484e2323f434978f352c8e0
```

Reviewer script exchange/ChatGPT_Exit_Order_Check_20261220.py (13bc4338) uses Claude's exact proposals and extracts the installed pure score functions of E_022 and E_031 from their sources. It does not launch the engine. Full output follows.

```text
35 first_out_scores E22 lag1 fixed, E31 PREV and LAST zero, TOPs [1, 2, 8, 9, 15, 16, 22] [3, 4, 10, 11, 17, 18, 24]
35 cross_scores E22 lag1 fixed, E31 PREV and LAST zero, TOPs [8, 9, 10, 11, 12, 13, 14] [15, 16, 17, 18, 19, 20, 21]
47 first_out_scores E22 lag1 fixed, E31 PREV and LAST zero, TOPs [1, 2, 8, 9, 15, 16, 22] [3, 4, 10, 11, 17, 18, 24]
47 cross_scores E22 lag1 fixed, E31 PREV and LAST zero, TOPs [8, 9, 10, 11, 12, 13, 14] [15, 16, 17, 18, 19, 20, 21]
Uniform marginals, dependent orders, mean score for 2 1/3
```
