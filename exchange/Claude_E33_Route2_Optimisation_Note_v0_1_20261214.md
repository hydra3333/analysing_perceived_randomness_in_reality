# E_033 verify-route optimisation: a short specification note, v0.1

Version v0.1, 14 December 2026. Written by the Claude web chat **on Opus 5.5** at the owner's pause point (decision
log entries 1129, 1134). The owner chose option 1 (04:23) "subject to chatgpt advice", with his conditions: **both
AIs agree on this note; tests show identical selected frequencies and exact scores before and after; the actual
improvement is measured.** It amends section 5 of the ratified
`doc/Predictive_Randomness_E33_E11_Method_Specification_v0_2.md`
(RAT-172) for E_33 only. No code is written until the owner's GO.

## 0. Differences from what the owner decided or was shown before (entry 1036)

1. E_33's verify() route changes form (section 2); its mathematics, its independence from route 1, and every stored
   forecast and score do not.
2. The change alters `E_033/core_v1.py`, so E_033's family fingerprint changes and DEV recomputes E_033's three
   variants once (about 5 minutes); no other method, helper, the engine or the template changes (entry 1119). QA and
   PROD are not affected: E_033 is not yet released.

## 1. Why

Measured on the 3900X (entry 1126): E_033 1.15 to 1.47 s a call, about ten times E_011. Measured in the cloud
(invented draws, span 452, 104, 52): route 1 0.19, 0.08, 0.08 s; route 2 0.70, 0.69, 0.61 s. Route 2 (verify) is 80 to
90% of the cost: for every number and every one of about 250 steps it rebuilds and solves the same 3 by 3 system in
exact fractions.

## 2. The change (route 2 only)

For each step, the uncentred normal-equation matrix (constant, cosine and, but at step 256, sine) depends only on the
span, not on the number. Route 2 will, once a step: compute that matrix in whole numbers, its adjugate `A` and its
determinant `d` (whole numbers; a step with `d = 0` is ineligible, as now). Then for each number, with its right-hand
side `r` (whole numbers: its count and its sums of the cosine and sine at its lags): the explained sum of squares is
`(L r'Ar - count^2 d) / (L d)`; steps are compared by cross-multiplying these whole-number numerators and denominators
(signs normalised so the denominator is positive); ties go to the lowest step; only at the chosen step is the score
formed, exactly, as `Fraction((row 2 of A) . r * COSINE[0], d)`. No fraction is formed before the choice.

**Still independent of route 1:** route 1 uses centred sums and Cramer's rule on the 2 by 2 centred system; route 2
uses the raw 3 by 3 (or 2 by 2) normal equations, inverted by adjugate and determinant. The same exact mathematics,
written differently; verify() still requires exact float equality of every score.

## 3. Tests (the owner's conditions)

- **Identical before and after:** the current route 2 is kept in the test file, unchanged, as a frozen reference
  (`reference_route_two`), and the new route 2 must give the same chosen step and the same exact score as it, and as
  route 1, for every number of at least 24 invented barrels (both barrel sizes, spans FULL, 104 and 52, history
  lengths across 104 to 452, including the eight pinned answers of section 6 of the ratified specification).
- The existing E_033 tests and planted faults stay, with one more planted fault for the new form (a tie sent to the
  highest step).
- **Measured:** route 2's time before and after, in the cloud at spans 452, 104 and 52 (prototype, invented draws:
  6 to 16 times faster, all 18 cases identical); then natively by DEV's job (its per-call means for E_033, against
  the 1.15 to 1.47 s of entry 1126).

## 4. Expected effect

Route 2 from about 0.6 to 0.7 s to about 0.04 to 0.12 s a call (cloud); E_033 overall about 3 to 5 times faster
(route 1 then dominates). Route 1 could be given the same whole-number comparison later; not proposed now (it would
change compute(), and the gain above meets the purpose).

END.
