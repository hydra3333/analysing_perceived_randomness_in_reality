# The worker-spreading probe v0.4 (the `core` mode): covering note for the reviewer's focused source review

**From:** the Claude web chat, **written on Opus** (Fable unavailable; the owner asks for extra vigilance). **For:**
the reviewer's focused source review of v0.4 and its offline proof; then, separately, the owner's GO for S_core on
each PC. **Authority:** the owner's GO of 13:30 (entry 739) for the standalone build and offline checks only.
Nothing of the project changed; nothing has run on either PC.

**Files** (`exchange/CLAUDE_WEB_TOOLS/worker_spreading/`, CRLF, ASCII, lines of 120 or fewer):
- `worker_spreading_probe.py` v0.4, 2048 lines, SHA-256
  `cf6a37b379d4e045df942f671d186d5e6b9da44de6fc4a93f9360738d94bbf57`, git blob
  `0564aef0cb17dac05cd006e6683a8792894cc23c`. **Focused diff: this commit's diff of the probe against
  v0.3 (blob `f2141902`): 132 lines added, 5 changed** (the version line, two usage lines and the header note, the
  `--spread` choices). Hunks: header (v0.4 note; usage; "How it works" 2 gains the `core` paragraph with the 3900X
  worked through); `assign_cores` (new, after `Plan`); `make_plan` (one `if spread == 'core':` block after the
  existing dealing and `words`, nothing above it touched); `core_plan_problems` and `core_checks` (new, before
  `selftest`); one call of `core_checks` in `selftest`; `main`'s `--spread` choices.
- `worker_spreading_probe_tests.py`, 699 lines, SHA-256
  `47278d39f0ae5b8517c7211368b20aa75143e08af28c41f7220748a26ce4259b`: three new cases (`plan_regression`,
  `real_fixtures`, `core_linux`) and one corrected expectation (below).
- `make_v0_3_plan_baseline.py` (new, 104 lines, SHA-256 `404cf994...e8274a`): imports the FROZEN v0.3 (refuses any
  other SHA) and records its plans; `worker_spreading_probe_v0_3_plan_baseline.json` (SHA-256 `fa7bbcb0...ee1ca`,
  1,120 plans from 12 buffers, the buffers' bytes included): made by
  `git show f21419021e16f73e31118d67f9920764e4434727 > v03_frozen.py` then
  `python -I -B make_v0_3_plan_baseline.py v03_frozen.py worker_spreading_probe_v0_3_plan_baseline.json`.
- `worker_spreading_probe_v0_4_offline_evidence_20261206.txt`: the tests' whole output, **27 of 27 cases** (Linux,
  Python 3.13.18, 2 processors); the selftest PASS within it.

## How v0.4 meets turn 24's qualifications

- **Capacity by count, not a presumed two:** a core's capacity is `len(bits_of(core & usable))`; a second (or
  further) worker goes to a core only while it has an eligible processor to spare. Fixture "single and double cores
  in one group" proves it (a mutation dropping the capacity test fails it, as do mutations of the tie order).
- **Reuse of v0.3's dealing, then the least-assigned eligible core with capacity, ties by ascending mask:** exactly
  so (`assign_cores` takes v0.3's `dealt` list). Because v0.3's dealing fills every domain to its count of eligible
  cores before any domain gets more, no core is shared while an eligible core is free (checked for every count).
- **`off` and `auto` identical to v0.3:** `plan_regression` compares v0.4's Plan fields (placed, masks, domains,
  counts, die_counts, words) with the frozen v0.3's for all 1,120 plans: equal. A planted change to `auto`'s tie
  order is caught (114 plans differ).
- **Counts and die_counts agree with the masks; masks never confused with domains:** `core_plan_problems` checks,
  for every count, that `core`'s counts and die_counts equal `auto`'s, every mask is an exact eligible core mask lying
  inside the domain `auto` gave that worker, no core exceeds its processors, sharing only when every eligible core has
  a worker, one worker per core within physical capacity, and the same plan twice.
- **Real P fixtures as well as invented:** `real_fixtures` parses the two raw buffers P read (from the baseline file,
  copied from REPORT_T040 and `evidence/topology_i5.json`): 3900X 8 -> 0x3 0x3000 0xC0 0xC0000 0xC 0xC000 0x300
  0x300000; 10 adds 0x30 0x30000 (per cache group 3 2 3 2, split by die UNVERIFIED); 12 one per core; every count
  under three allowed masks (whole, one thread per core, two groups) passes `core_plan_problems`; the i5 places
  nothing at 1 to 4.
- **Unplaced cases unchanged:** `core` returns before its block wherever `auto` would (off, one worker, not Windows,
  untrusted, hybrid, fewer than two domains): the i5, hybrid and untrusted fixtures say so for every count.
- **Shared cores reported with multiplicity:** above physical capacity the plan line names each shared core and how
  many workers it has ("core 0 by 2"); a shared mask does not bind workers to separate siblings (header says so).
- **Nothing else changed:** run, placement proofs, readbacks, final proof, samples, ending, STOP, ceiling, compare
  (which still refuses records of a different program SHA), records and topology are v0.3's, line for line.

## One correction to the offline tests (not to the probe)

`known_wrong` failed once in the first full run: it expected at most 4 tasks given out, but with 2 workers the other
worker's result for task 3 can arrive before task 2's wrong answer, so 5 were given correctly (tasks 0 to 4; none
after the wrong answer). The check now says what the probe guarantees: tasks given out no more than the results
received plus the one other worker's task in hand. Three repeats and the full run pass.

## Not provable here

The `core` masks on Windows (set and read back as `auto`'s were in S); the per-core effect on speed and heat.
Those are S_core (3900X 8/32, i5 4/16) and C8, each on the owner's separate GO after your review.
