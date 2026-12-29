# Probabilistic capture | Parked as a separate experiment, 29 December 2026

Addendum to ChatGPT_Probabilistic_Capture_Owner_Idea_20261229.md (04012a6b).
The owner wants both variants kept. Use the same trajectories and fields. In one, average
exposure over a finite path. In the other, evaluate the capture field at each site's closest
point on that path. Both still draw probabilistically. This is not nearest-site assignment.
The owner asked for small timing simulations, then to park this and return to R-061.

One target means one forthcoming draw number. A simulated ticket starts empty. Its seven exit
slots fill sequentially, with an occupied position unavailable for all subsequent slots.
A full ticket is one possible forecast. For rankings, reset occupancy and repeat the whole
seven-slot process on the SAME information. A label's fraction of tickets is the average of
its zero/one inclusion indicators. Keep first and final tickets as illustrations. Never feed
simulated tickets into the next historical forecast. Move on using the next actual frame in
that history only after forecasting. A single evolving simulated world is another possible
question. Repeated tickets are optional for a single sample and useful for stable rankings.

Evidence in exchange/CHATGPT_WEB_TOOLS/pcf/pcf_timing.py and pcf_timing_output.txt.
Reviewer ran only this standalone invented benchmark on cloud Linux. Fixed seed, one process,
30 targets per game size, 3 timings per cell, 100 and 1,000 complete tickets per target.
Same inputs and random variates across rules. Straight non-wrapped segments, 1:2 old:new
steps from three frames by exit slot. Gaussian width one cell with a small frequency tilt.
50 midpoint samples versus exact closest point. Cache seven fields per target and mask
occupied cells anew for each slot. Arbitrary demonstration choices, no design agreement.

At 1,000 tickets, average top-seven overlap 5.70/7 and 5.27/7 across 30 targets. Sampling
variation contributes. No accuracy measured. Counts and distinctness checked. Serial
projections for BOTH rules over 448 and 235 targets combined (illustrative AV lengths):
100 tickets about 0.48 s, 1,000 about 2.64 s. For 999 pairs of histories, roughly 8 and
44 minutes. Excludes generating histories, validation, scoring, disk and reporting. Neither
a full history run nor a Windows timing. No claim that 1,000 suffices for close ranks.
No further work authorised. Retain in its own right outside the R-061 batch.
