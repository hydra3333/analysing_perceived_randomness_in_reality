# The worker-spreading investigation program v0.1: covering note for the reviewer

**From:** the Claude web chat, **written on Opus** (the Fable allowance ran out before any code was written; by the
owner's direction the reviewer reads it with extra care). **For:** the reviewer's review, then the owner.
**File:** `exchange/CLAUDE_WEB_TOOLS/worker_spreading/worker_spreading_probe.py` (1336 lines, CRLF, ASCII; SHA-256
`75ccebf7f01a159c7027dd988644a21ae8dd5c4d3ce9e49efafea12bdd9aac2d`). **Authority:** the owner's GO of 21:13 to
build the one standalone program (entry 716). **Requirements:** C6-01 with C7-01 to C7-06 (the joint discussion).
Nothing of the project changed; nothing has run on either PC.

## 1. What it is

One file, four commands, standard library plus NumPy (in the workers only) and threadpoolctl if installed (read
only). The header is the full account, in the project's form, with the 3900X worked through.

- `topology` (P): read only, no worker, nothing numerical imported. One `RelationAll` query (bounded retries on
  `ERROR_INSUFFICIENT_BUFFER`), the records walked by their own Size with every length checked against the
  buffer, the decoded layout, the program's own and the system's masks, the versions (by `importlib.metadata`),
  a plan for every count 1 to the cap, the refusal of the cap plus one, and the raw buffer in hexadecimal (the
  fixture). Unsound records, overlaps, gaps, a core outside one level-3 cache, a cache outside one die, or more
  than one processor group: a PROBLEM, and nothing would be placed.
- `run` (S, A, B): `--workers N --spread auto|off --tasks T`, `--ceiling` (default 720 s, at most 3600),
  `--task-limit` (default 120 s, at most 600). Workers spawned by the program itself; the sequence of the header's
  section 3: ready report (PID, own mask, the four variables as found, NumPy at entry, libraries before import) ->
  identity triple (`GetProcessId(sentinel)`, `process.pid`, the worker's own PID) -> mask within the parent's and
  the worker's -> `SetProcessAffinityMask` on the sentinel -> parent readback -> go -> worker readbacks before
  and after `import numpy` with `threadpool_info()` -> verdict VERIFIED / NOT PLACED / UNVERIFIED -> APPLIED
  printed and flushed -> tasks. Any identity fault, or any UNVERIFIED worker, makes the run FAILED before a task is
  given out. With `off` (or a plan that places nothing) no set call is made and every reading must equal the
  inherited mask.
- `compare FILE1 FILE2`: SAME only for two complete runs of the same task set, task by task and aggregate.
- `selftest`: the parser on built buffers (3900X with and without die records, i5, a 9900X-like part, unequal
  groups, a restricted mask, incomplete SMT, two efficiency classes, the older cache form, three damaged buffers,
  overlapping caches), every count 1 to 24 of the 3900X layouts (all placed, within one of even, the expected
  counts of the header's table, the die split within one when dies are reported), the placement verdicts (seven
  cases), the far-apart orders, the aggregate, and the task's known answers and repeatability.

## 2. Choices the reviewer should judge

1. **Plan:** whole-L3 masks; physical cores first, then logical processors; dealing alternates the dies when
   Windows reports them, else the far-apart order; without dies the split by die is said UNVERIFIED whenever the
   groups' counts are not all equal (so 9 on the 3900X says UNVERIFIED although any pairing gives 5 and 4: the
   simple, honest rule; it can be refined if wanted). Count 1 and cores of two efficiency classes: not placed.
2. **The work:** task t: 1.2 million steps of a pure-Python LCG, an exact integer product of two 160x160 patterns,
   and a 24-step `tanh` chain of float products (summation order matters there). Known answers checked in the
   worker by separate pure-Python formulas (a sum of squares; the product's total by column and row totals). A
   task's SHA-256 over its raw bytes (`<f8`, fixed shapes, task id and LCG total packed); the aggregate over the
   task digests in task order. About 0.47 s a task here (cloud, one thread).
3. **Ending:** normal stop -> final report -> bounded join. A failure (a worker dead, a wrong message, a task held
   past `--task-limit`) -> FAILED; the owner's Ctrl+C (the parent alone handles it; workers ignore SIGINT) ->
   STOPPED; both: no more tasks, stop asked, bounded wait, then `Process.terminate()` (its own handle) for a worker
   still alive, then a bounded wait again; not gone -> UNPROVED END (exit 6). The ceiling stops dispatch only;
   tasks in hand finish; INCOMPLETE (exit 5). No retry, nothing chained.
4. **Observation:** `GetCurrentProcessorNumberEx` at each task's start and end; samples outside the worker's
   planned mask are counted (should be 0); pairs of samples of two workers on one core within 50 ms are counted
   as an indication only. CPU to wall is printed as information only.
5. **A test-only hook:** `WORKER_SPREADING_TEST_FAIL_TASK` = `exit:N` or `hang:N`, read by a worker, to prove the
   failure and force-end paths here. The reviewed commands never set it.
6. **Records:** one JSON (UTF-8, CRLF) in the working folder or `--out`; a failure to write is said after the
   result, never instead of it. Each record carries the program's own SHA-256.

## 3. Tried here (Linux, Python 3.15.0b4, NumPy 2.5.5, threadpoolctl 3.8.0, 2 processors)

`selftest` PASS, and FAIL (exit 1) when one expectation was planted wrong. `run` off and auto (auto: "not placed:
not 64-bit Windows"), 2 workers, 6 tasks: COMPLETE, the same aggregate, `compare` SAME; the workers' OpenBLAS at
1 thread, NumPy not loaded at entry. Planted `exit:3`: FAILED, exit code 7 reported, the other worker ended
normally (exit 3). Planted `hang:2` with `--task-limit 5`: FAILED, the hanging worker ended through its handle
after the stop wait, proved gone (exit 3). `--ceiling 3`: INCOMPLETE (exit 5), compare refuses it. The parent's
SIGINT: STOPPED (exit 4), both workers ended normally, none left. Refusals: too many workers, a bad ceiling,
topology off Windows (exit 2).

**Not tried, and only the owner's PCs can try:** every Windows call (the layout query and its real buffer, the
masks, the set on the sentinel, the readbacks, `GetCurrentProcessorNumberEx`), Windows' Ctrl+C to the whole
console, and the timings there. P is read only and comes first for that reason.

## 4. The commands proposed for the owner's later GO (outline; the task file follows the review)

- **3900X (the local runner, a task file, scratch `D:\DELETE_ME\a_p_r_i_r\T040`, DEV's interpreter `-I -B`):**
  P `topology`; then S `run --workers 8 --spread off --tasks 32` and `run --workers 8 --spread auto --tasks 32`
  (a few seconds each, cool), then `compare` (SAME expected).
- **i5 (the owner himself; the interpreter's path and NumPy to be confirmed then):** P `topology` (no domain:
  every plan "not placed"); S `run --workers 4 --spread auto --tasks 16` and `--spread off --tasks 16`, then
  `compare`.
- **A and B (3900X):** only after P and S are reviewed; the owner fixes T from S's suggestion (median task time),
  `run --workers 8 --spread off --tasks T` then, after a cool-down, `--spread auto --tasks T`, then `compare`; he
  watches both CCDs; 90 C or anything unusual is a STOP.
