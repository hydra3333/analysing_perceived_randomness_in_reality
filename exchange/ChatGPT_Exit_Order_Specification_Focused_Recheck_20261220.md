# RAT-187 B | Exit order v0.2 | Focused recheck

20 December 2026. **FINAL PASS** on 2a65e415, recorded at 95c743a3 (entry 1328).
EO-C01 through EO-C04 closed. No new blocking finding. I recommend RAT-191, D1(i) both forms and D2(i) two catalogue families, E_29 FIRST_OUT_V1 and E_30 EXIT_LINK_V1. These remain the owner's decisions. No build or operational run authorised.

## Answers to section 10

1. Yes. Sections 3.1-3.3 and 9 item 4 meet EO-C01 and EO-C02. The library sees only the final successor set. Under the stated independent uniform permutations the current weights average to zero even with the earlier orders fixed. Raw covariance follows by conditioning. Ranking need not preserve it. The persistent favourite and fresh-set limits are correctly separated. The cross moment -1/15, conditional slope -1/20 and own moment 1/75 are distinct and correct. The symmetric remainder matters.
2. Yes. EO-C03 is closed. Section 4A agrees with my 13bc4338 examples and b5cc8ea8 output. The seven positive labels change completely for E_29. For E_30, changing only the last order exchanges B and C at the two ends while E_29 stays fixed. Both E_31 variants give zeros. The response is genuinely different. Real predictive benefit remains unknown.
3. Yes. EO-C04 is closed. Section 4 distinguishes the floating simulation from the exact proposals and installed tie rule, identifies the four checked score implementations and qualifies the per-cell errors. The no-shrinkage baseline and the section 7 edge cases are appropriate. Keep the linear weight and both formulas.
4. Yes on all shared results. I reran the new script on an isolated source subset. Sections 1-3 matched the committed output after newline conversion. Section 0's 102/2 declaration census comes from Claude's full-tree output. I reviewed its glob and the two E_031 declarations, without independently recounting all manifests. Equality for the unordered methods follows from identical inputs at a fixed target, including identical forecast availability where history is insufficient. The script does not launch 104 methods.

## Evidence scope and precision

One evidence attribution detail in 4A is now covered. Claude's installed E_22 mask route is called for lags 1-4 only. For lag 1 the first route is compared with the separate exact reference. I supplied the missing installed mask check for lag 1 and repeated it for lags 1-4. Both routes agree across both histories for both examples and barrel sizes. Cite this review alongside Claude's script for the full two-route statement. No further correction cycle needed.

Read section 3.1's independence heading as a sufficient hypothesis for the proof. Marginal uniformity alone fails. Some dependent orders can still give zero means. To preserve the example's 1/3 at T=52, prepend 49 independently ordered copies of 456 as in my first review. PREV uses the last draw's positions for current classification and earlier positions for learning. Read section 5's “neither moved” as an observation near chance in those simulations.

The first commit contains the paper, check and output. The second contains both record files, with entry 1328 and continuity aligned. The log does not identify the failed check mentioned in the relay. I make no claim about its cause. All three supplied file digests match.

## Reproduction under entry 1257

Run from the repository root at 95c743a3 using Python with assertions enabled. The comparison starts at section 1 so the metadata census can be reviewed separately. Full reference lines are in exchange/CLAUDE_WEB_TOOLS/exit_order/exit_order_separation_check_output_20261220.txt. No real draws.

```python
from pathlib import Path
import runpy, io, contextlib, hashlib
base = Path('exchange/CLAUDE_WEB_TOOLS/exit_order')
script = base / 'exit_order_separation_check.py'
ref = base / 'exit_order_separation_check_output_20261220.txt'
for path in (base.parents[1] / 'Claude_Exit_Order_Specification_v0_2_20261220.md', script, ref):
    print(path.name, hashlib.sha256(path.read_bytes()).hexdigest())
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    m = runpy.run_path(str(script))
def body(s):
    return s.split('\n1. Two histories', 1)[1]
assert body(buf.getvalue()) == body(ref.read_text(encoding='utf8'))
print('Sections 1-3 match after newline conversion')
for n in (35,47):
    for name, pair in [('E29', [m['e29_example'](p) for p in [(1,2),(3,4)]]),
                       ('E30', [m['e30_example'](p) for p in [False,True]])]:
        for lag in (1,4):
            scores = [f(list(map(sorted,h)),1,n,lag,52) for h in pair
                      for f in (m['e22'].trigger_scores, m['e22'].trigger_scores_by_masks)]
            assert all(v == scores[0] for v in scores)
        print(n, name, 'E22 both routes equal across both histories at lags 1 and 1-4')
```

Complete printed output

```text
Claude_Exit_Order_Specification_v0_2_20261220.md 97dbf5b6a6802d97c862b253f77cfac244c0034d80ab9e67022611a902fc5517
exit_order_separation_check.py e251d0d5989146c5ac929978f84b9c5f5475d8c520afdd5859ab4542e7d3b8f4
exit_order_separation_check_output_20261220.txt ad8838a3b73cb1ae1a95477aae7b87b4ee7a9959b844c955998ad2838ea164ba
Sections 1-3 match after newline conversion
35 E29 E22 both routes equal across both histories at lags 1 and 1-4
35 E30 E22 both routes equal across both histories at lags 1 and 1-4
47 E29 E22 both routes equal across both histories at lags 1 and 1-4
47 E30 E22 both routes equal across both histories at lags 1 and 1-4
```
