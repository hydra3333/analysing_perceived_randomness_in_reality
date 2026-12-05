# The worker-spreading investigation program v0.2: covering note for the reviewer's focused recheck

**From:** the Claude web chat, **written on Opus** (no Fable allowance; by the owner's direction the reviewer reads
it with extra care). **For:** the reviewer's focused recheck (turn 8: CONDITIONAL PASS of direction, HOLD ALL PC RUNS
on v0.1), then the owner. **Files** (`exchange/CLAUDE_WEB_TOOLS/worker_spreading/`, CRLF, ASCII, lines of 120 or
fewer):
- `worker_spreading_probe.py` v0.2, 1827 lines, SHA-256
  `27eed450bc1263e9ae7705cd40c37ce80bafd5cb340d4db89444a6cc47657e6b`;
- `worker_spreading_probe_tests.py` (new: the offline lifecycle tests, refuses on Windows), 531 lines, SHA-256
  `840b3b320fe1d703381abb49844e4ae75da1c57a6c5d4554780a767491aebdad`;
- `worker_spreading_probe_v0_2_offline_evidence_20261206.txt`: the tests' whole output, 20 of 20 cases passed.

**Authority:** the owner's GO of 5 December (entry 716) and the reviewer's turn 8. Nothing of the project changed;
nothing has run on either PC. The approach is v0.1's; the changes are the corrections below.

## 1. R8-B01 to B06: what changed, and the evidence

- **B01** false COMPLETE. COMPLETE needs every task done and checked AND, per worker: exactly one well-formed final
  report, its final mask equal to the expected one (the plan if placed, else what it inherited), exit code 0, not ended
  by force, and no sample outside the expected mask (group-aware). Messages still waiting are drained from every worker,
  even one that has exited (`drain`, called during and after the stop wait). Startup verdict (`judge_placement`) and
  final proof (`final_problems`) are separate. `final_proof` in the record.
  *Evidence:* tests `missing_final`, `changed_final_mask`, `exit_after_final`, `worker_hang` (forced -> FAILED);
  selftest: `final:` checks (8) and `observe:` (a sample outside, another group)
- **B02** lifecycle. A worker is registered before `start()`; the child's pipe end closed in `finally`. Ctrl+C handler
  sets a flag only; checked between spawns, placements and every dispatch round. Faults: `WorkerFault` (failure;
  identity-proved workers may be forced after the stop wait), `IdentityFault` (that worker never forced), `RunFault`
  (unverified placement, wrong known answer), owner stop, any other exception = a fault of the program (no force at all;
  asked only). A failed send to a worker is a worker failure. `end_workers` deals with every started worker, each step
  guarded. Ctrl+C during the ending: STOPPED. UNPROVED END: record written, flushed, `os._exit(6)` (no wait at exit for
  that worker).
  *Evidence:* tests `worker_death`, `death_at_go`, `identity_fault` (never forced, both asked, exit 0),
  `owner_stop_startup`, `owner_stop_ending`, `second_start_fails` (worker 1 registered, not started; worker 0 asked,
  exit 0), `parent_fault` (not forced), `terminate_fails` (the other worker still ended, exit 6 after 6.7 s, the
  leftover still running then, and ending by itself 6 s later: nothing ended it)
- **B03** ceiling and bounds. One absolute deadline from the run's start; every startup wait is `min(limit, time left)`;
  no task given out once less than `--task-limit` is left; a task held longer than `--task-limit` is a worker failure.
  Ending has its own bound (STOP_LIMIT 30 s then END_LIMIT 15 s), reported as `beyond_ceiling`. Bounds: `--ceiling` 0 to
  720 (default 720), `--task-limit` 0 to 60 (default 20) and below the ceiling, `--tasks` 1 to 50000, given out one at a
  time.
  *Evidence:* tests `ceiling_startup` (INCOMPLETE, nothing given out), `ceiling_in_flight` (5 s ceiling: 16 given, 16
  finished, elapsed 3.4 s, beyond 0.0 s), `worker_hang`, `refusals` (11 refusals, no record, no worker)
- **B04** compare and records. `compare` refuses unless both records are run records with outcome COMPLETE,
  `final_proof` true, `tasks_complete` true, digests exactly tasks 0 to T-1, the stored aggregate recomputing from them,
  the same program SHA-256, the same work and T. A record that cannot be written turns COMPLETE into FAILED; `topology`
  is FAILED for an untrusted layout or an unwritten record. `--out` is required, a plain file name (letters, digits, `_
  - .`, ending `.json`, no folder, drive or stream), created exclusively, never over a file.
  *Evidence:* test `normal` (A and B COMPLETE, SAME; then a tampered aggregate, a changed SHA, a failed run, a missing
  digest, no final proof, a missing file: each NOT COMPLETE refusal; one changed digest with a consistent aggregate:
  DIFFERENT; an existing `--out`: refused), `record_write_fails`; selftest: 8 `--out` names
- **B05** fail-closed topology. The layout is trusted only if: one active group, mask non-zero with as many processors
  as it says; cores, level-3 caches and packages each cover the group without overlap; every core within one level-3
  cache; dies, if any, cover the group and each cache lies in one die; the system's mask equals the group's; the
  program's own mask non-zero and within it. Otherwise `topology` prints and records it but is FAILED, and `run` refuses
  (no worker). The returned length must lie within the buffer given; the size asked for is capped at 1 MB. Before a set:
  the parent's and the worker's masks read again (the worker's through the owned handle), the worker's must equal what
  it reported, the plan must lie within both; with spread off the handle is read too and must equal the worker's own
  reading. The header's T039 claim now says observed asymmetric heat, placement not measured.
  *Evidence:* selftest: 14 untrusted fixtures (incl. a core outside the group, a zero group mask, a count unlike its
  mask, no package, overlapping packages, a core in another group, a cache across two dies), 4 mask checks, 4
  buffer-length checks (beyond the buffer, beyond the cap, zero, sound), 11 placement verdicts (incl. handle unreadable,
  handle and worker disagree, mask zero). Mutation check: removing each guard makes the selftest FAIL
- **B06** test hook. Removed. The probe reads no test variable. Failure paths are planted only by the separate
  `worker_spreading_probe_tests.py`, which refuses on Windows, runs each case in its own process and folder, and
  replaces one probe function in that process and its workers (they import it as their main module).
  *Evidence:* `grep TEST` in the probe: none. The evidence file names the probe's SHA-256 that every case ran

## 2. R8-C01 to C05

- **C01 planner:** each worker goes to the least-assigned die among those with room, then that die's least-assigned
  domain; ties by the far-apart order. Dies are Windows' records when credible (two or more, each holding whole
  domains); otherwise each domain is its own die and the split by die is UNVERIFIED unless every domain has the same
  count. One die over all: not credible. Unequal 2 and 6 cores at 10: 4 and 6 (v0.1: 3 and 7). Header: LP numbers
  illustrative, capacities nominal, 9/13 pair 5/4 and 7/6 whatever the pairing. Selftest: 3900X 1 to 24 with and
  without dies, 9 by die 5 and 4, one die, restricted to one thread of every core (2 2 2 2, cap 12).
- **C02 diagnostics:** the worker reports the four variables as found and as effective, NumPy at entry, libraries
  before and after import and at the end; APPLIED prints the observed masks and ATTENTION for NumPy loaded early, a
  pool of more than one thread, "no recognised pool (not proof)", or UNKNOWN. A wrong known answer stops dispatch at
  once (test `known_wrong`: 4 of 40 given). Selftest without NumPy: PARTIAL, exit 1 (test `selftest_partial`).
- **C03 observation:** an index loop with a moving 50 ms window; group-aware; samples outside fail B01.
- **C04:** stdout and stderr UTF-8 with CRLF; header names the commands, scratch working folder, `--out` rules, no
  hook. **C05:** the access-rights page cited at `set_mask` and in the header; no change of mechanism.

## 3. Owner decision after turn 8 (entry 719)

A and B on the 3900X at 8 workers: about **3 minutes each** (not 8), identical finite work, cooldown between, both
CCDs watched, the 90 C STOP. The hard ceiling is set after S. The probe's timing line now suggests a 3-minute count;
the program's limit of 720 s stays as the outer bound.

## 4. Not provable here

Every Windows call (layout query, masks, set and readbacks, processor numbers), Windows' console Ctrl+C, and the
timings there. P is read only and comes first on both PCs; its raw buffer is the parser's real fixture.

## 5. Next, if the recheck passes

The task file T040 (P, then S: `run --workers 8 --spread off` and `auto`, a few tasks, a short ceiling such as 60 s
with `--task-limit 20`, scratch folder, DEV's interpreter `-I -B`, one command per GO) for the reviewer's review; the
owner's exact i5 commands (P, S at 4) beside it. A and B only after S, with T and the ceiling fixed then.
