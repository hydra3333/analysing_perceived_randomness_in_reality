# PCF | Future experimental design option | 29 December 2026

Owner to reviewer chat 29:

> OK. back on the walk-forward investigation of probability densities when the time comes we should identify/guess the most important (maybe 5 or 10?) variables and then do the walk-forward process a number of  times under [Full Factorial Design/Grid Search/Parameter Sweep] dependng on the computation cost ... a thought for later.

Keep with ChatGPT_R061_Then_PCF_Walk_Forward_20261229.md (5a52eee3).
R-061 stays first. The owner has suggested an option for the PCF design discussion.
No choices of factors, levels, scoring, budget, implementation or run are settled here.

- Identify perhaps 5-10 influential factors with reasons. Distinguish model choices such
  as the two capture rules, field width, frequency tilt, projection length and weighting
  of the two previous displacements from numerical accuracy and replication settings.
- Time a small representative slice including scoring and reporting before estimating
  cost. A complete two-level grid needs 32 configurations at five factors and 1,024 at
  ten. If the grid is too large, consider a fractional factorial screen with explicit
  interaction limitations. A grid need not be a search for a single winning setting.
- For each configuration repeat the same final-100 walk separately per game. Use matched
  historical targets and reproducible random streams. Repeat seeds where needed to
  distinguish simulation noise from differences between settings. Keep both capture rules.
- Ask which factors matter, which interact and whether conclusions are stable. Keep
  weak results too. The same 100 outcomes reused across settings remain 100 targets.
  Treat tuning and rankings as exploratory. To assess a selected best against chance,
  repeat the search on fair histories. Reserve later unseen draws for confirmation.
