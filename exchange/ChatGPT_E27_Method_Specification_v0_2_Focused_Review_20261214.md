# E27 specification v0.2 - focused confirmation

14 December 2026. Actual v0.2 df44711, blob
c132fb41e71c15352b7feb26d2c9f64bf9ce044d, entry1159.
Compared actual v0.1 and v0.2. Scientific design FINAL PASS,
subject to one factual wording correction before publication.

Difference7 incorrectly says that at current Powerball
single-ball history length every candidate is usually a
neighbour for K12. The review's fair-null simulation shows
the opposite: at T452, K3/K12 coincide about99.51%,
K12 selects all only about0.49%, K3 all observed0%.
Usually both select the same matching-ball predecessors,
not all candidates, so uplift need not be zero.
At T52, K12 selects all in all40000 simulated trials
(rounded100%, not a mathematical certainty), K3 about52.39%.
Replace the offending clause with this distinction. Section8
"often uninformative" should similarly qualify early history
and distinguish identical variants from zero scores.
No design or setting change.

All other substantive corrections confirmed: exact successor
baseline, integer-to-Python-int conversion, independent
neighbourhoods/routes, rational sum zero, 52-draw pins for
all three barrels, explicit 51/52, legal seeded cases and
refusal tests. Minor editorial: remove "(theta = 0)" from
"When every candidate is a neighbour" in section3 step6
because the following sentence correctly states implication,
not equivalence. Cost wording "one pass" informal; sorting
is O(T log T), no performance guarantee. No blockers.

Recommend owner ratify corrected v0.2 RAT176 with seven
differences, E027 NN_OVERLAP_K3_V1 and NN_OVERLAP_K12_V1,
minimum52 both games, then separate build GO. No further
full spec review needed if factual correction confirmed.
No new tests run in focused confirmation; actual document
comparison and prior independently calculated simulation
and pins used. Standing rule1119 PASS. No code authorised.

END.
