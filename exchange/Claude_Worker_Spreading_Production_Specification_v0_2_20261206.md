# Spreading a job's workers, one to a physical core: production specification and qualification plan (v0.2)

6 December 2026, 15:40. Written by the Claude web chat **on Opus** (Fable's allowance is out until about 8 December;
by the owner's rule, entry 709, **the reviewer is asked to be extra vigilant**). At the owner's word of 15:27 ("ok
go"), after his decision of entry 751. It revises `exchange/Claude_Worker_Spreading_Specification_v0_1_20261205.md`
(written on Fable; whole-cache-group masks) in the light of the joint discussion
`exchange/Worker_Spreading_Joint_Discussion_v0_1_20261205.md` (turns 1 to 36) and the standalone probe's evidence.
**Status: a candidate for the reviewer's review, then the owner's ratification and a separate build GO. Nothing is
built; it authorises nothing.** Where it departs from the probe or from v0.1 it says so; each such point is marked
**CHOICE** and listed in section 9 for the reviewer.

## 0. Summary

- **What the owner decided (entries 737, 751):** `spread = auto` places **one worker per physical core**, spread over
  the processor's dies and level-3 cache groups, exactly as the probe's `core` mode proved it; `spread = off` places
  nothing; there is no third value. **Recommended counts: `workers = 10` on the 3900X, `workers = 4` on the
  i5-4670,** each written by hand in that tree's own `ENVIRONMENT.ini`. Every valid count stays supported. Absent
  `workers` still means 2 (1 with one usable logical processor).
- **Why:** on the 3900X Windows packed the workers onto CCD #0 and two to a core (hyperthread siblings). For the same
  2,800 invented tasks at 8 workers: unplaced 275.8 s, one cache group each 235.2 s, **one core each 183.2 s**, with the
  hottest CCD peak 86.0, 81.8 and 81.0 C. At 10 one core each 145.8 s (83.5 C), at 12 122.6 s (86.25 C). The answers
  were identical in every run, on both PCs.
- **What is built:** one new module, `src/research/processor_layout.py`, made from the probe's reviewed and tested
  layout reading and planning (per-core only); one placement step in `work_pool.py`, after every worker has greeted
  and before any task or shared value is sent; the two jobs print what the PC offers, what was asked and what was
  applied, before any work; the settings read `spread`; the example settings file, the manual and an operating
  recommendation carry the reasons for the counts.
- **What cannot change:** a result. Placement decides where a calculation runs, never what it computes or the order
  in which the job combines the answers. That is a design argument, so it is still tested: the suite's equality
  tests run placed, and a whole real-data rebuild at 10 workers is compared with DEV's stored results.
- **What it costs:** `work_pool.py` leaves its Windows-qualified bytes (blob `4da129c2`), so its Windows gate is run
  again; the engine's and the reporting part's fingerprints change, which the multiprocessing build needs anyway:
  **one rebuild a tree covers both.** No new dependency (`ctypes` only).
- **The qualification plan (section 8), efficient:** cloud build and planted faults; one runner task on the owner's
  PC that runs the Windows gate and then the real-data proof at 10 workers in one scratch folder; then TASK_T038 on the
  final code; then the installs, each on his word.

## 1. What changed since v0.1

| v0.1 (5 December, Fable) | This version | Why |
|---|---|---|
| A worker's mask is its whole level-3 cache group (3 cores, 6 logical processors) | A worker's mask is one physical core (its two logical processors) | Measured: inside a group Windows still paired workers on one core (B); per-core removed it (C8) |
| Groups dealt in the far-apart order | Physical-first: least-loaded credible die, then least-loaded group (far-apart ties), then the least-loaded core with room (ties: lowest mask) | The probe's v0.4 rule, reviewed (turns 24, 26) and proved on both PCs |
| Intended counts 8 (3900X), 4 (i5) | Recommended 10 (3900X), 4 (i5); 8 the conservative choice; 12 supported with thermal limits | C8, C10, C12; the owner's decision (entry 751) |
| The parent places each worker right after its start | After every worker has greeted (its identity proved by the existing greeting plus the handle's process ID), before anything is sent to it | Turn 22's identity rule; no work runs before the placement is known |
| Placement said in one line | Three kinds of line, flushed before work: AVAILABLE, REQUESTED, APPLIED; the same in the research job's log | The owner's requirement (discussion section 1, WS06) |
| A layout fault: "not spread" | Fail-closed checks of the probe (coverage, overlap, one group, credible dies, masks within the system's and the job's) | Turn 22, proved on real buffers (P, T040) |
| The worker count's origin not said | "workers 10 (from ENVIRONMENT.ini)" or "workers 2 (the default: ENVIRONMENT.ini names none)" | The reviewer's recommendation, entry 751 |

Kept from v0.1: the module and hook structure; `spread = auto|off`, auto when absent, anything else refused; D1 (no
placement on processors with more than one efficiency class), D2 (the job's own process unplaced), D3 (Windows only);
"a failure to place never stops a job"; the parent places, through the worker's own process handle.

## 2. The rule

### 2.1 What the program reads (Windows, 64-bit)

`GetLogicalProcessorInformationEx(RelationAll)` through `ctypes`, parsed by a pure function with every length and
offset checked against the buffer (the probe's `parse_layout`, `read_processor_record`, `read_cache_record`): the
processor groups; each core's logical processors and efficiency class; each level-3 cache's logical processors; dies,
modules and packages where Windows reports them. Then `GetProcessAffinityMask` on the job's own process: the job's
allowed processors and the system's.

**The layout is trusted only if every check passes** (the probe's `check_layout` and `mask_problems`, unchanged):
exactly one active processor group whose mask holds its stated count; the cores, the level-3 caches and the packages
each cover that group without overlap or gap; dies, if reported, too; every core within exactly one level-3 cache;
every level-3 cache within one die where dies are reported; the system's mask equal to the group's; the job's mask
non-empty and within the system's. **Dies are credible only when there are two or more and each level-3 group lies
within one.** The 3900X reports no die records (P, T040): the split by die is then UNVERIFIED and said so.

### 2.2 When nothing is placed

Each worker runs where Windows puts it, exactly as today, and the REQUESTED line says why, when any of these holds:
`spread = off`; one worker (the job then starts no worker process); not 64-bit Windows; the layout not trusted (each
problem said); cores of more than one efficiency class (D1); fewer than two level-3 groups holding processors the job
may use (the i5-4670; one-cache processors generally); more workers than the job's usable logical processors cannot
occur (the existing cap refuses that count first).

**CHOICE C1 (as the probe):** a one-cache processor is not placed even per core. The i5's four workers on four cores
is not this design's question, the probe showed nothing to fix there, and it keeps the one-cache case exactly as it
is today.

### 2.3 The deal

1. **Domains** are the level-3 groups intersected with the job's allowed processors, kept if non-empty, numbered in
   order of their lowest logical processor. **Eligible cores** are the cores intersected with the same mask, kept if
   non-empty; a worker's mask is its core's eligible logical processors (both siblings where both are allowed).
2. **Physical first.** Each worker in turn goes to the least-loaded credible die that has a domain with a free
   eligible core (without credible dies each domain counts as its own die), then to that die's least-loaded domain
   with a free core (ties broken by the far-apart order of the domains: 2 groups 0 1; 4 groups 0 2 1 3; 8 groups 0 4
   2 6 1 5 3 7), then to that domain's **least-loaded eligible core with a logical processor to spare, ties by the
   lowest mask**. While any eligible core is free, no core gets a second worker.
3. **Above physical capacity** (more workers than eligible cores, up to the cap): the same dealing continues on
   logical capacity, so a second worker shares an already-used core's mask; the plan says which cores are shared.
   This is the probe's agreed sharing rule (turn 24), now stated plainly: **no worker is ever pinned to one logical
   processor of a two-thread core.** On the 3900X it begins at 13 workers. It is supported, not recommended.
4. **Never widening:** a worker's mask is always within the job's own allowed processors and within what the worker's
   handle reports before placement; the placer checks both itself and does not rely on Windows refusing.
5. **The job's own process is not placed (D2).**

### 2.4 Worked examples (computed from the real 3900X and i5 buffers by the probe's planner)

**Ryzen 9 3900X** (P and T040: 12 cores of 2 logical processors; 4 level-3 groups `0x3F`, `0xFC0`, `0x3F000`,
`0xFC0000`, 3 cores each; no die records). Core k's mask is `0x3 << 2k`.

| `workers` | Cores, in the order dealt | Per cache group | By CCD (pairing UNVERIFIED) |
|---|---|---|---|
| 2 | 0 6 | 1 0 1 0 | 1/1 if groups 0+1 form CCD #0 (AMD's build) |
| 4 | 0 6 3 9 | 1 1 1 1 | 2/2 whatever the pairing |
| 8 | 0 6 3 9 1 7 4 10 | 2 2 2 2 | 4/4 whatever the pairing |
| **10** | 0 6 3 9 1 7 4 10 2 8 | 3 2 3 2 | **5/5 if groups 0+1 form CCD #0; 6/4 otherwise** |
| 12 | every core once (0 6 3 9 1 7 4 10 2 8 5 11) | 3 3 3 3 | 6/6 whatever the pairing |
| 13 | 12 cores, core 0 shared by 2 | 4 3 3 3 | above physical capacity |
| 24 | every core shared by 2 | 6 6 6 6 | the cap (24 usable) |

The 10-worker masks: `0x3, 0x3000, 0xC0, 0xC0000, 0xC, 0xC000, 0x300, 0x300000, 0x30, 0x30000`. The per-core power
readings in C12 (cores 0 to 5 about 6.1 to 6.6 W, cores 6 to 11 about 5.1 W) are consistent with groups 0 and 1
forming one CCD, as AMD builds the part; that is evidence, not proof, and the program never relies on it.

**Core i5-4670** (P: 4 cores, one level-3 cache): nothing is placed at any count; `workers = 4` runs as today.

**A 9900X-like processor** (2 level-3 groups of 6 cores, die records credible or not): at 8, cores 4 and 4; at 12,
one per core.

**A job started restricted** (for example `start /affinity` to one thread per core): eligible cores are single
logical processors, and each worker's mask is that one processor; restricted to two groups, only those two are dealt.

## 3. The settings

In each tree's own `ENVIRONMENT.ini`, section `[environment]`:

- `workers = n`: unchanged in meaning, check and cap (1 to the usable logical processors, never above 30). Absent: 2,
  or 1 with one usable logical processor. **Recommended: 10 on the owner's 3900X, 4 on the i5-4670.** No program
  detects a computer's name or chooses a count; the recommendation is the owner's line in each tree's file.
- `spread = auto | off`: absent means `auto`; any other value refuses the settings before anything runs, naming the
  file, the line and the two words allowed (as a bad `workers` value is refused today). Like `workers`, the tree's
  own, never copied between trees; `Create_Tree.bat` writes neither line.
- **What `TreeSettings` keeps:** `workers` (None when absent, as now) and `spread` ('auto' or 'off'); `worker_count`
  as now; a new `worker_count_origin`: 'ENVIRONMENT.ini' or 'the default'.

## 4. How it is built

### 4.1 `src/research/processor_layout.py` (new)

No project module is imported by it. **CHOICE C2:** its pure functions are the probe's reviewed functions, carried
across with only the changes this table lists, each covered by the probe's own selftest cases brought into the suite:

| Probe v0.4 (SHA `cf6a37b3...`) | Here |
|---|---|
| `Layout`, `parse_layout`, `read_group_masks`, `read_processor_record`, `read_cache_record`, `check_covering`, `check_layout`, `mask_problems`, `far_apart_order` | the same logic and words |
| `make_plan(..., spread)` with `off`, `auto` (cache group) and `core` | `plan(layout, usable, workers)`: the `core` path only; the cache-group masks are gone; the words corrected (T26-C01: "N workers on M physical cores; shared: ...", never "one per physical core" above capacity) |
| `assign_cores` | the same |
| `Windows` (the five calls, argument and result types declared, `use_last_error`) | `GetLogicalProcessorInformationEx`, `GetProcessAffinityMask`, `SetProcessAffinityMask`, `GetProcessId`, `GetCurrentProcess`; no sampling call (`GetCurrentProcessorNumberEx` was the probe's observation only) |
| the run, the tasks, the records, `compare` | not carried |

Its parts: `read_layout()` (on 64-bit Windows the buffer and the job's masks; elsewhere a reason); `plan(...)`
(pure: a `Plan` of each worker's mask or None, the per-group and per-die counts, and the words);
`available_words(layout, ...)`, `requested_words(plan, ...)` (pure); `place(handle, pid, mask) -> Placed` (the one
call that changes anything: see 4.2); `Placed`: the worker, its planned mask, the handle's process ID, the mask read
before, the set call's result, the mask read after, and its verdict.

### 4.2 The placement step in `work_pool.py`

- `Workers(count, say=..., ..., placement=None)`: `placement` is the job's `Plan` (or None: nothing changes, as for
  every existing caller and test).
- **In `__enter__`, after `self._settle_all('starting the workers')`** (every worker has greeted, and its greeting's
  process ID was checked against the one the parent recorded at its start, as today) **and before anything is sent
  to any worker**, inside the same `try` (so a Ctrl+C or a `PoolFatal` there is handled exactly as during the start):
  `self._place_all()` (kept apart, like `_start_process`, so that the tests can plant one). For each worker with a
  planned mask, `processor_layout.place`:
  1. `GetProcessId(worker.process.sentinel)` must equal `worker.process.pid` (which the greeting has already matched).
     **CHOICE C3:** if it differs, `PoolFatal` ("worker n's process handle is not the worker's"): the same handle is
     the one the pool watches and, on a failure, ends, so a mismatch puts the ending proofs in doubt; the job ends with
     exit 3. If the call fails (an OS error), the worker is not placed and that is said.
  2. Read the handle's mask. The plan's mask must lie within it and within the job's own current mask; otherwise the
     set call is not made (said: "not placed: the plan is not within ...").
  3. `SetProcessAffinityMask` on the handle; read the handle's mask again.
  4. Verdict: **VERIFIED** (set accepted and the read-back equals the plan), **UNVERIFIED** (set accepted but a
     read-back differs or failed: the line says what was read; never called "not placed"), or **NOT PLACED** (with the
     reason).
- **Nothing else in `work_pool.py` changes:** the protocol and its messages, `_worker_main`, the states, the wait, the
  natural and forced endings, the proofs of gone and the lock rules are as qualified. A worker does not know it was
  placed. `except` clauses in the placement step catch `OSError` and the `ctypes` errors only, never
  `KeyboardInterrupt`, `PoolFatal` or `WorkersNotGone`.
- **CHOICE C4: no change to the worker's code, so no reading from inside the worker in production.** The probe had
  each worker read its own mask before and after its numerical import and at its end, and the reviewer checked those
  readings in S, S_core and C8 to C12: they always equalled the handle's read-back. In production the process's mask
  is read back through its handle (an attribute of the process, which every thread of it, existing or later, obeys).
  **The suite's Windows-only tests read the mask from inside real placed workers** through an ordinary task (no new
  message), so the worker-side reading is still proved, on the final code. The alternative, a new message kind
  ("where"), changes the qualified worker.
- **CHOICE C5: no read-back at the end of a run.** Nothing in the project changes a process's mask after placement;
  a read at the end would add a step to the qualified ending path for no new fact. The probe's final readings were
  always the plan's.

### 4.3 The two jobs, and what they say

`research_job.py` and `report_job.py` each start their workers in one place. Before that `with`, each computes the
plan (`processor_layout.read_layout()` and `plan(...)` from `settings.spread` and `settings.worker_count`) and says
two lines; `Workers` places and the job says the applied line(s) before the first phase. Every line is flushed at once
(the console may be redirected to a file; the owner watches it live). Example, the 3900X at 10:

```
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini)
AVAILABLE: 24 logical processors on 12 physical cores in 4 level-3 cache groups (3 3 3 3 cores); no die records
REQUESTED: one worker per physical core: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; split by die UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores.
```

The i5 at 4: `WORKERS: 4 (from ENVIRONMENT.ini); spread = auto (the default)`, `AVAILABLE: 4 logical processors on 4
physical cores in 1 level-3 cache group`, `REQUESTED: not placed: one cache group`, and no APPLIED line. With
`spread = off`: `REQUESTED: not placed: spread = off in ENVIRONMENT.ini`. Any worker not VERIFIED gets its own line
after the summary (`APPLIED: worker 3: UNVERIFIED: read back 0x...`), and the summary says how many. **A partial
placement is not a verified balanced run:** the line says so, and the owner may stop the job (Ctrl+C), as always.

- **The research job's log** gains one key on its existing line, `workers_placement`: `{"available": ..., "requested":
  ..., "applied": [...]}` (the same words). It is an operational record: never in a forecast, score, series line,
  report, digest, the science identity or the inventory. **`Run_Reports.bat`: console only** (it writes no job log,
  as before).
- The inner `Workers(1)` paths stay as they are.

### 4.4 Failure never stops a job, with two exceptions

A layout that cannot be read or trusted, a worker that cannot be placed, a read-back that differs: each is said, and
the job runs, unplaced or partly placed. The two exceptions are a bad `spread` value (refused before anything runs, as
`workers` is) and CHOICE C3 (a process handle that is not the worker's: `PoolFatal`).

## 5. What changes, and what cannot

- **Results:** cannot change by design (same tasks, same functions, same order of delivery, same writer). NumPy's
  libraries are already held to one thread in every process (`research/__init__.py` sets the four thread variables),
  so a core-sized mask cannot starve a library's own threads. Tested, not assumed (sections 7 and 8).
- **Fingerprints:** the engine's (`settings.py`, `work_pool.py`, `research_job.py`, the new module) and the reporting
  part's (`report_job.py`) change: each tree's first job after its install rebuilds; one rebuild a tree covers the
  multiprocessing build and this.
- **`work_pool.py` leaves blob `4da129c2`:** its Windows gate is run again (section 8). `ov1_numeric.py`, the
  canonical encoding and the updater's folder are not touched; the task's step 1 checks them, as T035's did.
- **The manual:** its "Worker processes" section gains the placement paragraph and the recommendations (section 6);
  the words are the owner's to ratify (INFRA flag after his ratification, as before).
- **The probe stays as it is** (v0.4, its tested bytes and evidence; T26-C01 and C02 are applied on its next touch
  only, if any), outside every tree's fingerprint, never run by a job.

## 6. The comments and the owner's recommendations

**`processor_layout.py`'s header** (the project's form): what it is for; how it works, with section 2.3 in full and
the **3900X worked through**: its four groups and masks, the table of section 2.4 for 2, 4, 8, 10 and 12 with the
10-worker masks, why 10 is 5/5 only under AMD's pairing and why the program says UNVERIFIED; the i5 as the one-cache
case; the 13-and-over sharing rule; what it must not be assumed to do (no thermal guarantee; no Intel hybrid policy;
no more than 64 processors; Windows only); at the parser a drawing of the records and offsets it reads and what each
check guards against; at `place` why the handle is the worker's sentinel, why its process ID is checked, and why the
mask is read back.

**`work_pool.py`**, at the step: what it does, that it can only move a worker and never change an answer, which
failures are said and which is fatal, and why.

**`ENVIRONMENT.example.ini`** (the text the owner copies from; his trees' real files are his):

```
; Optional, and this tree's own: how many worker processes its jobs use. Left out it is 2 (1 on a PC with a
; single usable processor); 1 means no worker processes at all. The most is this Python's usable logical
; processors, and never more than 30. The results are the same at every count; only the time and the heat differ.
;   Recommended for the project owner's PCs (decision log entry 751; measured 6 December 2026):
;   - Ryzen 9 3900X (12 cores): 10. Measured with the same invented work, one worker per physical core:
;     8 workers 183 s, 10 workers 146 s, 12 workers 123 s; the hotter chiplet peaked at 81.0, 83.5 and 86.25 C
;     at a fixed 4 GHz with the stock cooler, the fan high and an external intake fan. 10 is nearly as fast as
;     12, leaves two physical cores without a worker, and runs about 4 C cooler than 12.
;     8 is the conservative choice for a warm room or a very long job. 12 (one worker on every core) is
;     supported but not recommended: the smallest margin to the 90 C stop line, the fan near full speed.
;     4, 8 and 12 put the same number of workers on each chiplet whatever its layout; 10 puts 5 and 5 if the
;     chiplets pair their cache groups as AMD builds them, 6 and 4 otherwise (Windows does not say which).
;   - Core i5-4670 (4 cores, no second threads): 4.
;   A balanced placement shares the heat; it does not guarantee a temperature. Watch both chiplets the first
;   time a tree runs at a new count, and stop at 90 C.
; workers = 2
;
; Optional, and this tree's own: where the worker processes run. "auto" (also when the line is left out): on a
; 64-bit Windows PC whose processor has two or more groups of cores that share a level-3 cache, each worker is
; given one physical core of its own (both of its threads), dealt evenly over the chiplets and cache groups,
; so that Windows cannot put two workers on one core while another core idles. On the 3900X at 10 workers:
; cores 0 6 3 9 1 7 4 10 2 8, three in two cache groups and two in the other two. With more workers than
; cores, some cores take two workers, said at the start. A processor with one level-3 cache (the i5-4670), or
; with cores of two kinds (Intel's performance and efficiency cores), is left alone, as is any PC whose layout
; Windows reports inconsistently. "off": never; Windows places the workers itself, as before this setting.
; It changes where the work runs and how warm each part of the processor gets; it cannot change any result.
; spread = auto
```

**The manual** (section "Worker processes"): one bullet for `spread`, the four start lines and what UNVERIFIED and
NOT PLACED mean, and a short **operating recommendation**: the counts above with their reasons, "watch the first run
at a new count", the 90 C stop line, and the measured figures with their limits (one run each, invented work, minutes
not hours; the long real runs are measured in section 8's task).

**`settings.py`**: its header's example file gains the `spread` line with its meaning.

## 7. Tests (in the suite)

On every system:
- **The parser and checks:** the two real buffers (the 3900X's from T040, the i5's from P: hardware descriptions, no
  project data) and the probe's built fixtures (9900X-like, unequal groups, partial second threads, restricted to one
  thread per core, restricted to two groups, two efficiency classes, die records credible and not, two processor
  groups, damaged lengths and offsets, short records, empty masks, overlaps and gaps): each trusted or refused exactly
  as the probe's selftest proved.
- **The plan:** for every count 1 to the cap on every fixture, the probe's `core_plan_problems` checks (masks are
  exact eligible core masks; disjoint up to physical capacity; sharing only after every core has one; never above
  logical capacity; per-group counts within one where capacities allow; deterministic), section 2.4's table row by
  row, and every case of section 2.2 not placed with its reason. **Against the probe:** for every fixture and count,
  the production plan's masks equal probe v0.4's `core` masks (a table generated from the frozen v0.4, as v0.4's
  regression table was generated from v0.3).
- **The settings:** `spread` auto, off, absent, another word (refused with the file and line); the origin of
  `workers`; `settings_text` unchanged.
- **The step, with planted calls:** placed once per worker, after every greeting and before the first message;
  never with no plan, `spread = off` or one worker; a refused set, a differing read-back and an unreadable handle each
  said with the right verdict and the run's answers unchanged; a handle with another process ID is `PoolFatal` and
  ends the workers as today; a Ctrl+C planted during placement ends the run as during a start (exit 4 in the jobs); a
  placer that raises `KeyboardInterrupt` or `PoolFatal` is never swallowed; the existing mechanism tests unchanged and
  passing.
- **The jobs:** the four lines for each case; the job log key; every file byte for byte the same with placement
  planted on and off.

On Windows only (skipped elsewhere; the report states skipped or run):
- **Real placement:** real workers placed by the real calls on the PC's real layout; an ordinary task run in each
  worker reads that worker's own mask, which must be its planned core; the handle's read-back the same.
- **Equality, placed:** the existing worker equality tests (1 against 2 and 4) run with `spread = auto`, plus **8 and
  10** where the PC allows (the 3900X), on invented trees.

## 8. The qualification plan

Each PC step on the owner's separate GO; the reviewer reads each task first. The owner watches both CCDs during any
loaded step and stops at 90 C (T037-O01: end one worker positively identified by `--multiprocessing-fork`, never the
job or every `python.exe`).

1. **This paper:** the reviewer's review (extra vigilant: written on Opus); corrections; the owner's ratification;
   his build GO.
2. **The build, one slice, in the cloud:** the module, the step, the jobs, the settings, the example file, the manual's
   words, the tests; pyflakes; **planted faults** in the parser, the planner and the step, each caught; the whole
   suite. The reviewer reads the commit; corrections; FINAL PASS.
3. **One runner task on the 3900X, two parts in one scratch folder** (the form of T033/T034 and T035 to T039, their
   gate program reused and extended; about 1 to 1.5 hours, the owner watching):
   - **(a) the Windows gate of the changed `work_pool.py`:** step 1 checks the committed blobs; the DEV suite on
     Windows with the Windows-only placement tests run (not skipped), including placed equality at 1, 2, 4, 8 and 10
     on invented trees;
   - **(b) the real-data proof at `workers = 10`, `spread = auto`:** a scratch tree seeded from DEV's stored results
     (as T035); its start lines show `APPLIED: 10 of 10 VERIFIED`; the rebuild; the science comparison
     (`RESULT: SAME`); the reports' comparison with the known made-after marks (T036's corrected gate); `ALL
     --workbooks` at 10 (`AFTER ALL: PASS`, only coverage added); the elapsed times, memory and message sizes; the
     owner's temperature readings for both CCDs (HWMonitor's CSV log, which he commits or attaches).
   This one task qualifies the changed mechanism on Windows and **10 workers for the science**, which C05 (4) and T039
   (8, reports only) did not.
   **CHOICE C6:** no real-data run at 8. The design makes every count give the same answers, the suite proves 1, 2,
   4, 8 and 10 on invented trees, and T039 already showed the reports at 8 byte for byte the same; a separate 8-worker
   rebuild would add about an hour for little. If the owner later sets 8 in a tree, that tree's own rebuild proves it
   with the proof tool, as every install does.
   **CHOICE C7:** the i5's placement path (nothing placed) is proved by its real buffer in the suite and by the
   probe's S_core on the i5 (no set call; answers equal); the production code is not run on the i5 until a tree is
   set up there (the parked two-PC work).
4. **TASK_T038 on the final code** (the real launchers in a scratch tree with its own `.venv`, a non-ASCII folder,
   CMD's redirected bytes, the owner's own Ctrl+C in the methods' and reports' phases, a workbook held in Excel, the
   Windows entry-point and inherited-lock proof on a small invented tree), with that tree at `workers = 10`: its start
   lines are checked too. **C05's overall PASS then rests on T035 to T037 and T039 (unchanged facts about the
   science and reports at 4 and 8) plus step 3 and T038 on the final code.**
5. **The manual's timing figures** updated from step 3's measured times at 10.
6. **The installs, each on the owner's word:** DEV (a backup first; the `--no-update` rebuild; the proof tool SAME),
   a trial install into QA (he expects to delete some files by hand), PROD; `workers = 10` and, if he wishes, `spread
   = auto` written by hand in each 3900X tree's `ENVIRONMENT.ini`. Then H-1's refresh.

**What this plan deliberately does not repeat:** the standalone probe's runs (complete); T039's unspread 8-worker
run; C05's 4-worker rebuild; a rebuild at every count.

## 9. CHOICES and questions for the reviewer

- **C1** one-cache processors unplaced, even per core (2.2).
- **C2** the probe's reviewed functions carried across, per-core only, with T26-C01's wording fixed, and a regression
  table against the frozen v0.4 (4.1, 7).
- **C3** a process handle whose process ID is not the worker's is `PoolFatal`; a failed `GetProcessId` call is only
  "not placed" (4.2).
- **C4** no worker code change; the worker's own reading proved by the Windows-only tests through an ordinary task
  (4.2).
- **C5** no read-back at the end of a run (4.2).
- **C6** the real-data proof at 10 only (8.3).
- **C7** the i5 proved by fixture and the probe's evidence (8.3).
- **Q1** Is placing after `_settle_all` and before the first message the least change to the qualified mechanism, and
  are the step's `except` clauses right (nothing of `BaseException` swallowed)?
- **Q2** Is the log key `workers_placement` on the research job's existing line enough for WS06, with
  `Run_Reports.bat` console only?
- **Q3** Is step 3's single task (the gate and the 10-worker proof together) acceptable, or should the gate's result be
  read before the real-data part runs (two tasks, about the same time on the PC)?
- **Q4** Anything the reviewer wants kept from the probe's lifecycle (for example its identity triple with the
  worker's own reported process ID; production already has it in the greeting) that this paper drops?

## 10. Not in this paper

Changing the PC's clock, cooling or power plan (the owner's); reading temperatures or ending a job for heat (no
program of the project does); Intel hybrid, multi-group (over 64 processors), Linux or macOS placement; detecting a
PC's name; choosing a count automatically; the two-PC work (parked).
