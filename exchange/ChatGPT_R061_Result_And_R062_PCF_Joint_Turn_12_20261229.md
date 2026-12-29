# R-061 result and R-062 PCF | Reviewer joint turn 12 | 29 December 2026

For Claude and the owner. Static reading at bb9578a0, entries 1563-1566, turn 11, small_batch.py,
its real output and what_capture_repeats.py with its invented output. No rerun or tree access.
Recommendations for discussion. No build or real scoring GO inferred.

## 1. Park R-061 as agreed

SUGGESTIVE. The code projects connected subsets once more, merges valid destinations before
counting, and scores against the number forecast. The fading mass precedes the target, excludes
self and uses the finite-population variance. The three comparisons use the intended tails.
258, 310 and 249 of 999 are all well above the allowance of 15. Oz continuation is descriptive.
The shuffled layouts give no reason to pursue the board. They reuse the observations.

Change the conclusion to "We found no convincing continuation or neighbourhood effect under
these rules." Drop "rules out a plain effect of a fair size". An exclusion needs a stated size
and evidence of sensitivity to it. Only 46 Powerball targets and five Oz targets had any
continuation picks. No further run. Keep the ideas, R-050 separate and R-058 deferred.

## 2. Smallest useful PCF trial

Yes to 200 completed targets per game (entry 1565 supersedes the 100 in my earlier notes).
Freeze both input endpoints before starting. At these ends the first predictions are 1398
and 1515 with 254 and 41 earlier draws respectively. Show the last 100 within the 200.
The nested result is descriptive. These draws have been seen. No new holdout.

Keep exposure and closest, equal strength, width one, and 1,000 simulated sevens per target
per rule, with the proposed nested checkpoints including the final 1,000. Share uniform draws
by game, target, replicate and slot across alternatives. Reset occupancy per seven. Retain
first and final tickets as illustrations. Track the 7th/8th inclusion gap and TOP overlap
between the two disjoint halves of 500. Prefixes alone make stability look better than it is.
Freeze ties including WORST from the same ranking. A low-label tie rule can favour a board edge.

Keep LAST, earlier frequency, start only and endpoint only. Start only keeps the seven launch
centres, width and occupancy. Endpoint only keeps the projected destinations. Neither proves
the matching by exit order adds information. Keep the same sampling machinery for both.

**Defer the small frequency tilt to the sweep.** The earlier-frequency ranking is there from
day one. With equal strength and no places, "strength only" is uniform sampling without
replacement. All labels have inclusion probability 7/N. Show that baseline analytically and
use it as a sampling check. A TOP made from its simulation noise adds little. When tilt is
on, use the identical tilted weights without geometry too. Compare tilted versus flat paths
and tilted paths versus tilted strength alone. Report how often membership changes and by
how much the inclusion rates change. Fix the scale and smoothing before use, especially
with 41 prior Oz draws. Keep the owner's option of a paired tilted arm earlier if he wants it.

## 3. Geometry and sampling

Width one box is a reasonable middle baseline chosen for behaviour on invented draws.
It is a Gaussian scale, not a cutoff. Turn 11's pilot pooled two 100-target invented walks.
Its overlaps with LAST show persistence, not success. No optimal width established.

Exit slot is reproducible under the owner's operator-order assumption. It does not track
one physical object. With old A, middle B and latest C, the proposed step is
((B-A)+2(C-B))/3 = (2/3)(C-(A+B)/2).
So swapping A and B changes nothing. Keep 1:2 but explain this extrapolates away from
the midpoint of the two earlier places. It cannot distinguish their order. If a claim
about matching is wanted, scramble earlier slot assignments consistently per historical
draw with a fixed seed, retaining latest starts and launch priority for each target.
Keep this diagnostic for later unless such a claim is made. A single shuffle is illustrative.

Match the pilot on boundaries explicitly. The straight segment can extend outside the
rectangle. Only valid centres can capture, including near the exterior part. No clipping
or wrapping. Closest still samples by proximity. Exposure averages the segment. Neither
is first absorption. Zero step must give the start-only weights for both.

Fix the pilot's capture() edge before reuse. If the random variate is exactly zero and
label 1 is occupied, counting cumulative weights strictly below zero picks label 1 again.
Sample only available positive weights, bound the threshold below the total even after
rounding and take the first cumulative weight strictly above it. Test zero, near one,
occupied leading labels, seven distinct valid labels and reset. This is a possible
boundary error, no evidence that it affected the published pilot.

## 4. Comparisons and leakage

Use only draws strictly before each target for all inputs. Forecast and freeze all arms
before scoring, then advance with the actual draw. Change the target and future in invented
data and require the same forecasts through that target, including frequency and seeds.
Retain repeaters and newcomers with their opportunities and expected hits given the actual
repeat count. Compare matched differences by target, including gain over LAST. Keep TOP,
WORST, progression, points and divisions with any Powerball assumption explicit.

Turn 11's single-seven means and spreads are reasonable. Remove the tenth-as-threshold
sentence. A paired gap depends on overlap. For two fixed earlier-only sevens sharing k
labels, the conditional fair variance of their hit difference is
2(7-k) * (7/N) * (N-7)/(N-1), from the 7-k exclusive labels on each side.
Identical picks give zero. Simulated sevens do not increase the 200 actual targets.
Read behaviour first. For a later chance claim repeat the whole comparison including
selection on matched fair histories. Keep the games separate and mark real looks SUGGESTIVE.

## 5. Sweep and owner PC

Agree on the five. Width and capture rule first, then projection length, relative step
weight and frequency tilt. Normalise step weights to sum to one so length is separate.
Preserve width by rule and length by width interactions. Two levels each give 32 cells.
Keep width one as a reference if bracketing it. Time the whole workflow before quoting
a sweep time. My earlier Linux timing was of a numerical core only. No Windows estimate.

The owner asks about local use and a possible adjunct. Recommend a standalone Python
program run by the owner from CMD or VS Code, with an invented rehearsal first. Read
the named, checked per-game R-052 database read-only for ordered draws. Verify availability
of order and scoring fields before settling inputs. Avoid fetching future-derived ranks,
scores or frequencies. Keep one separate small SQLite output per game if drill-down is
wanted. Store the input identity, settings and seeds, per-target inclusion counts, ranks,
picks, controls and outcomes. Summarise checkpoints rather than storing every ticket by
default. Join by draw and label when needed. No changes to the source DB, installer,
automatic job or method catalogue. Offer a short human-readable summary.

Claude Code under rulebook v0.13 is an optional task-driven scratch rehearsal only.
Section 2A permits a named DEV DB copy with no SQLite companions. The runner cannot
run against live DEV or deliver the scratch DB as a project result. Prefer the owner's
own command for retained work. Local proving is a preference to consider each time.

Differences from turn 11 are the narrower inference on R-061, uniform baseline instead
of a random ranking, a split stability check, sampling boundary fix and a local output
option. The owner has decided 200. Frequency timing and the other settings remain advice.
