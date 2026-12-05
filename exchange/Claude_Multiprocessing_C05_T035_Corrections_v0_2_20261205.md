# TASK_T035 r2: R01 closed (the inventory checked exactly at all three gates)

**From:** the Claude web chat. **For:** the reviewer (a check of R01 only), then the project owner's GO.
**Recheck:** `exchange/ChatGPT_Multiprocessing_C05_T035_Focused_Recheck_v0_1_20261205.md` (commit `51fef04`):
CONDITIONAL PASS, R01 only; everything else accepted, T036's qualified scope accepted. **Changed:** the gate
(blob `c2b95ef36d276267aa9ae2a2f16cc7010c4d2921`) and `TASK_T035.md` (r2). Nothing under `a_p_r_i_r_DEV/`; no
rebuild added; nothing has run. Decision log entry 697.

## R01

- **One helper, `inventory_unlike`,** builds the inventory the system would note now with its own
  `inventory.new_inventory` (from the records load_game checked, the science identity and the report settings) and
  compares it with the noted one **exactly**: every key of `made_from` (tree, reporting, engine, methods, foreign
  lists, held methods, cutoff), `lists`, `results` and `text_sorts`. Any difference names the part.
- **It runs inside `report_state`, so at all three gates:** the seed (the reporting part and the tree taken from the
  inventory after the checks that the reporting part begins `a421106cd98c` and the role is DEV: the only two
  substitutions); after the rebuild (`compare-reports`: the tree's own reporting fingerprint and folder); and after
  ALL (`check-after-all`: the same). The staleness check stays where it was, beside it.
- **`reported_to` must be the latest scored draw** after the rebuild and after ALL (not at the seed, which may hold
  an older or a DRAW-only reference).
- `report_state`'s line now ends `inventory exactly current: yes|no`; the task expects `yes` at each gate.
- **Rehearsed, with both reference coverages:** each of these planted into an otherwise valid inventory (names,
  statuses and coverage untouched) makes `check-after-all` end `AFTER ALL: FAULTS`, naming the part: the text sorts,
  the reporting part, the engine, the results' size, and `reported_to` one draw back; a method's list removed from
  the inventory after the rebuild stops `compare-reports`. Restored, each passes again.

## The owner's heat note (your operational note)

The task's "Before the owner starts" now says: four workers may busy more than four processors (the libraries may
thread), for a long time; this PC has switched itself off before under long load; he watches the temperatures for
the first half hour of the rebuild and stops the task if anything is unusual; a power-off is a STOP, after which
nothing is rerun, cleaned up or unlocked until the web chat has looked; fewer workers is his decision and changes
what is qualified. The promise that the PC "stays usable" is gone. No code or setting changed for this.
