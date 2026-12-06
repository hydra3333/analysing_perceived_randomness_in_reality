# Spreading a job's workers, one to a physical core: production specification and qualification plan (v0.4)

6 December 2026, 17:15. Written by the Claude web chat **on Opus** (Fable's allowance is out until about 8 December;
by the owner's rule, entry 709, **the reviewer is asked to be extra vigilant**). v0.4 is v0.3 (beside it) with a
short normative amendment only: the reviewer's turn 40 (`0a13608`: CONDITIONAL PASS; blocker R40-B01; clarifications
R40-C01 to C04) and the owner's direction of entry 757 (the local runner in VS Code runs the qualification task,
loaded steps included; a full normal run in QA before PROD). Each change is marked in the text, for example
**[R40-B01]** or **[757]**; section 12 lists them; section 11 keeps v0.3's map of turn 38's findings. Basis: the
owner's decisions (entries 737, 751, 757), the joint discussion
`exchange/Worker_Spreading_Joint_Discussion_v0_1_20261205.md` (turns 1 to 40) and the standalone probe's evidence.
**Status: RATIFIED as RAT-154 by the owner (6 December 2026, 16:46; decision log entry 761), after the
reviewer's FINAL DESIGN PASS (turn 42, `ab304cd`). It authorises no build, run or install by itself.**

## 0. Summary

- **What the owner decided (entries 737, 751):** `spread = auto` places **one worker per physical core**, spread over
  the processor's dies and level-3 cache groups, by the probe v0.4 `core` mode's exact rule; `spread = off` places
  nothing; there is no third value. **Recommended counts: `workers = 10` on the 3900X, `workers = 4` on the
  i5-4670,** each written by hand in that tree's own `ENVIRONMENT.ini`. Every valid count stays supported. Absent
  `workers` still means 2 (1 with one usable logical processor).
- **Why** **[C01]:** for the same 2,800 invented tasks on the 3900X at 8 workers: unplaced (A) 275.8 s; one cache
  group each (B) 235.2 s; **one core each (C8) 183.2 s**; hottest CCD peak 86.0, 81.8 and 81.0 C. A and B are
  **consistent with** the hypothesis that Windows put two workers on one core's two threads while other cores idled;
  they do not prove simultaneous sharing, the scheduler's reasons or the chiplets' pairing. At 10 one core each 145.8
  s (83.5 C), at 12 122.6 s (86.25 C). The answers were the same in every run where they could be compared: each
  task's digest equal to A's, task by task, in C8, C10 and C12; B's record was lost, so B is compared by its printed
  aggregate only; across the two PCs, corresponding tasks only.
- **What is built:** one new module, `src/research/processor_layout.py`, carried from the probe's reviewed layout
  reading and planning (per-core only); one placement step in `src/research/work_pool.py`, after every worker has
  greeted and before any task or shared value is sent, with a narrow, separate ending for a worker whose process handle
  is contradicted **[B01]**; the two jobs print what the PC offers, what was asked and what was applied before any
  worker task; the settings read `spread`; the example settings file, the manual and an operating recommendation
  carry the reasons for the counts; the probe is kept permanently in `a_p_r_i_r_DEV/cpu_topology_tester/` **[C05]**.
- **What cannot change:** a result. Placement decides where a calculation runs, never what it computes or the order
  in which the job combines the answers. That is a design argument, so it is tested: the suite's equality tests run
  placed, and a whole real-data rebuild at 10 workers is compared with DEV's stored results.
- **What it costs:** `work_pool.py` leaves its Windows-qualified bytes (blob `4da129c2`), so its Windows gate is run
  again; the engine's and the reporting part's fingerprints change, which the multiprocessing build needs anyway:
  **one rebuild a tree covers both.** No new dependency (`ctypes` only).
- **Qualification (section 8):** a cloud build with planted faults; then one local-runner task on the 3900X, in VS
  Code as before, in one scratch folder, in two parts with machine-checked gates and the owner's thermal go between
  them; his emergency stop ends only a worker whose process ID he has matched to the job's own start lines **[757,
  B02]**; then TASK_T038 on the final code; then the installs, each on his word, **with a full normal run in QA
  before PROD** **[757]**.

## 1. What changed since v0.1

| v0.1 (5 December, Fable) | Now | Why |
|---|---|---|
| A worker's mask is its whole level-3 cache group (3 cores, 6 logical processors) | A worker's mask is one physical core (its eligible logical processors) | Measured: per-core (C8) faster and no hotter than per-group (B); B is consistent with two workers sharing a core inside a group **[C01]** |
| Groups dealt in the far-apart order | Probe v0.4's exact rule (section 2.3) | Reviewed (turns 24, 26, 38) and proved on both PCs |
| Intended counts 8 (3900X), 4 (i5) | Recommended 10 (3900X), 4 (i5); 8 the conservative choice; 12 supported with thermal limits | C8, C10, C12; the owner's decision (entry 751) |
| The parent places each worker right after its start | After every worker has greeted, before anything is sent to it; a contradicted handle ends the job with the lock kept, nothing ended or proved through that handle | Turn 22's identity rule; **[B01]** |
| Placement said in one line | Four lines, always, flushed before any worker task: WORKERS, AVAILABLE, REQUESTED, APPLIED; the same in the research job's log | WS06; **[C03]** |
| A layout fault: "not spread" | The probe's fail-closed checks, plus a check against Python's own count of usable processors | Turn 22; **[C01]** |

Kept from v0.1: the module and hook structure; `spread = auto|off`, auto when absent, anything else refused; D1 (no
placement on processors with more than one efficiency class), D2 (the job's own process unplaced), D3 (Windows only);
"a failure to place never stops a job" (with section 4.4's two exceptions); the parent places, through the worker's
own process handle.

## 2. The rule

### 2.1 What the program reads (Windows, 64-bit)

`GetLogicalProcessorInformationEx(RelationAll)` through `ctypes`, parsed by a pure function with every length and
offset checked against the buffer (the probe's `parse_layout`, `read_group_masks`, `read_processor_record`,
`read_cache_record`): the processor groups; each core's logical processors and efficiency class; each level-3 cache's
logical processors; dies, modules and packages where Windows reports them (modules are read and shown, never used:
no module or CPUID guess at a chiplet). Then `GetProcessAffinityMask` on the job's own process: the job's allowed
processors and the system's.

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
may use (the i5-4670; one-cache processors generally) (C1); **[C01]** the number of logical processors in the job's
allowed mask differs from the count the pool already uses (`os.process_cpu_count`), so the two views of "usable" do
not agree: nothing is placed, the two numbers are said, and the count is never widened or changed.

**C1 (accepted, turn 38):** a one-cache processor is not placed even per core.

### 2.3 The deal (probe v0.4's `make_plan` and `assign_cores`, exactly) [C01]

1. **Domains** are the level-3 groups intersected with the job's allowed processors, kept if non-empty, numbered in
   order of their lowest logical processor; their far-apart ranks are 0 1 for 2 groups, 0 2 1 3 for 4, 0 4 2 6 1 5 3 7
   for 8. A domain's **physical capacity** is its number of eligible cores, its **logical capacity** its number of
   eligible logical processors. **Eligible cores** are the cores intersected with the allowed mask, kept if non-empty;
   a worker's mask is always one whole eligible core mask (both siblings where both are allowed; a single logical
   processor where the job was started restricted to one); eligible siblings are never split.
2. **Two global phases.** Every worker is first dealt against physical capacity; only when no domain has physical
   capacity left does dealing continue against logical capacity. Within a phase, each worker goes to the credible die
   with the fewest workers among dies that have an open domain (ties: the lowest far-apart rank among that die's open
   domains); without credible dies each domain counts as its own die; then to that die's open domain with the fewest
   workers (ties: the lowest far-apart rank).
3. **Cores.** In the order dealt, each worker takes its domain's eligible core with the fewest workers so far that
   still has an eligible logical processor to spare; ties by the lowest mask. So no core takes a second worker while
   a core is free.
4. **Above physical capacity** (more workers than eligible cores, up to the cap): a core may take as many workers as
   it has eligible logical processors (two on the 3900X's cores); the plan names every shared core and how many share
   it. **No worker is ever pinned to one logical processor of a core that has two eligible.** On the 3900X sharing
   begins at 13 workers; it is supported, not recommended.
5. **Balance, honestly stated:** per-domain counts differ by at most one only where credible-die-first dealing and the
   capacities allow it; with credible dies of unequal size, or domains of unequal capacity, counts may legitimately
   differ more. The plan says the counts it made; it never claims a balance it did not make.
6. **Never widening:** a worker's mask is always within the job's own allowed processors and within what the worker's
   handle reports before placement; the placer checks both itself and does not rely on Windows refusing.
7. **The job's own process is not placed (D2).**

### 2.4 Worked examples (computed from the real 3900X and i5 buffers by the probe's planner)

**Ryzen 9 3900X** (P and T040: 12 cores of 2 logical processors; 4 level-3 groups `0x3F`, `0xFC0`, `0x3F000`,
`0xFC0000`, 3 cores each; no die records). Core k's mask is `0x3 << 2k`.

| `workers` | Cores, in the order dealt | Per cache group | By CCD on the 3900X (pairing UNVERIFIED) |
|---|---|---|---|
| 2 | 0 6 | 1 0 1 0 | 1/1 if groups 0+1 form one CCD (AMD's build) |
| 4 | 0 6 3 9 | 1 1 1 1 | 2/2 whatever the pairing |
| 8 | 0 6 3 9 1 7 4 10 | 2 2 2 2 | 4/4 whatever the pairing |
| **10** | 0 6 3 9 1 7 4 10 2 8 | 3 2 3 2 | **5/5 if groups 0+1 (or 0+3) form one CCD; 6/4 if 0+2 do** [R40-C03] |
| 12 | every core once (0 6 3 9 1 7 4 10 2 8 5 11) | 3 3 3 3 | 6/6 whatever the pairing |
| 13 | 12 cores, core 0 shared by 2 | 4 3 3 3 | above physical capacity |
| 24 | every core shared by 2 | 6 6 6 6 | the cap (24 usable) |

"Whatever the pairing" holds for this processor's four equal groups; it is not a claim about other processors
**[C01]**. The 10-worker masks: `0x3, 0x3000, 0xC0, 0xC0000, 0xC, 0xC000, 0x300, 0x300000, 0x30, 0x30000`. The
per-core power readings in C12 (cores 0 to 5 about 6.1 to 6.6 W, cores 6 to 11 about 5.1 W) are consistent with
groups 0 and 1 forming one CCD; that is evidence, not proof, and the program never relies on it. **At 10, two
physical cores have no worker of the project; they are unassigned, not reserved** **[C01]**.

**Core i5-4670** (P: 4 cores, one level-3 cache): nothing is placed at any count; `workers = 4` runs as today.

**A 9900X-like processor** (2 level-3 groups of 6 cores): at 8, cores 4 and 4; at 12, one per core.

**A job started restricted** (for example `start /affinity` to one thread per core): eligible cores are single
logical processors, and each worker's mask is that one processor; restricted to two groups, only those two are dealt.

## 3. The settings [C03]

In each tree's own `ENVIRONMENT.ini`, section `[environment]`:

- `workers = n`: unchanged in meaning, check and cap (1 to the usable logical processors, never above 30). Absent: 2,
  or 1 with one usable logical processor. **Recommended: 10 on the owner's 3900X, 4 on the i5-4670.** No program
  detects a computer's name or chooses a count; the recommendation is the owner's line in each tree's file.
- `spread = auto | off`: absent means `auto`; any other value refuses the settings before anything runs or is
  written, by the settings reader's existing rules, naming the file, the section, the key and the value given and the
  two words allowed (no line number is invented). Like `workers`, the tree's own, never copied between trees;
  `Create_Tree.bat`'s `settings_text` writes neither line and is unchanged; nothing in an install, copy or restore
  carries one tree's settings into another.
- **What `TreeSettings` keeps:** `workers` (None when absent, as now) and `spread` (None when absent, else 'auto' or
  'off'); `spread_value` ('auto' when absent) and `worker_count` as properties; the start line says each origin
  ("from ENVIRONMENT.ini" or "the default"). **The count is read once:** each job takes `settings.worker_count` once
  into a local value and gives that same value to the plan, to `Workers` and to its log.

## 4. How it is built

### 4.1 `src/research/processor_layout.py` (new) [C01]

No project module is imported by it. **C2 (accepted with C01 and C05):** its pure functions are probe v0.4's reviewed
functions, carried across with only the changes this table lists:

| Probe v0.4 (SHA `cf6a37b3...`) | Here |
|---|---|
| `Layout`, `parse_layout`, `read_group_masks`, `read_processor_record`, `read_cache_record`, `check_covering`, `check_layout`, `mask_problems`, `far_apart_order`, `assign_cores` | the same logic, bounds and checks |
| `make_plan(..., spread)` with `off`, `auto` (cache group) and `core` | `plan(layout, usable, workers)`: the `core` path only (its two global phases, ties and capacities exactly); the cache-group masks are gone; the usable-count check of section 2.2 added; the words corrected (T26-C01: "N workers on M physical cores; shared: core k by j, ..." above capacity, never "one per physical core") |
| `Windows` (the calls with argument and result types declared, `use_last_error`) | `GetLogicalProcessorInformationEx`, `GetProcessAffinityMask`, `SetProcessAffinityMask`, `GetProcessId`, `GetCurrentProcess`; no sampling call |
| the run, the tasks, the records, `compare` | not carried (they stay in the probe, section 6.1) |

Its parts: `read_layout()` (on 64-bit Windows the buffer and the job's masks; elsewhere a reason); `plan(...)` (pure:
a `Plan` of each worker's mask or None, the per-group and per-die counts recomputed from the masks, and the words);
`available_words`, `requested_words` (pure); `place(handle, recorded_pid, mask) -> Placed` (section 4.2); `Placed`:
the worker's number and process ID, its planned mask, the handle's process ID or the error reading it, the mask read
before, the set call's outcome (not called with the reason, refused with the error, or accepted), the mask read after
(or "unknown" with the error), and its verdict.

### 4.2 The placement step in `work_pool.py`

- `Workers(count, say=..., ..., placement=None, record=None)`: `placement` is the job's `Plan` (or None: nothing
  changes, as for every existing caller and test); `record` is the job's own list, filled as each worker is dealt
  with, so that what happened is known even if the start fails part way **[C03]**.
- **Where:** in `__enter__`, after `self._settle_all('starting the workers')` (every worker has greeted, and its
  greeting's process ID was checked against the one recorded at its start, as today) **and before anything is sent to
  any worker**, inside the same `try`: `self._place_all()` (kept apart, like `_start_process`, so that the tests can
  plant one). Each worker's identity reading and placement run inside `_DeferredInterrupt()`, the guard already used
  while a worker starts, so a Ctrl+C cannot fall between reading an identity and acting on it; a Ctrl+C noted there is
  raised as soon as that worker's step is complete.
- **For each worker with a planned mask:**
  1. **Identity [B01].** `GetProcessId(worker.process.sentinel)`:
     - equal to `worker.process.pid` (which the greeting has already matched): go on;
     - **the call fails** (an OS error; no number, so no contradiction): **NOT PLACED** ("its handle's process ID could
       not be read: error n"); no set call; the worker stays the pool's as today, its ownership resting on its creation
       and its greeting; its later ending is proved as today (join and exit code through the handle; if that proof
       fails, the worker is kept and the job ends with exit 5, as today);
     - **a different number (an affirmative contradiction):** the worker is marked **suspect** before anything else
       happens, with the three numbers (recorded at start, greeted, read from the handle); no set call; nothing is
       sent to any worker; the step raises `PoolFatal` with those numbers, and the narrow ending below applies.
  2. Read the handle's mask. The plan's mask must lie within it and within the job's own current mask; otherwise no
     set call is made (NOT PLACED, with the masks).
  3. `SetProcessAffinityMask` on the handle (refused: NOT PLACED, with the error); then read the handle's mask again.
  4. **Verdict:** **VERIFIED** (accepted, and the read-back equals the plan); **UNVERIFIED** (accepted, but the
     read-back differs, given, or could not be made, with the error: never reported as "not placed", since the set
     was accepted);
     **NOT PLACED** (with the reason: not called, or refused).
- **The narrow ending for a suspect worker [B01].** Only three things change in the ending code, each guarded by the
  worker's `suspect` mark, which only step 1's contradiction sets:
  - `_force_end` makes **no** `is_alive()` or `terminate()` call through a suspect's handle; it closes the parent's own
    end of the suspect's pipe as for every worker (a genuine worker then reads the end of its pipe and ends by itself,
    exit code 2), and ends and proves every other started worker exactly as today (RAT-141: one has failed);
  - `_release` makes **no** `join()`, exit-code reading or `close()` through a suspect's handle, and keeps it unproved;
  - so `_release` raises `WorkersNotGone`, whose words name the suspect worker and its three process IDs.
  No handle is reopened, no process is looked up by number or name, the parent's own handle is never used in its place,
  and no time limit is added. The jobs already turn `WorkersNotGone` into **exit 5**: the tree's lock kept and marked,
  whether the job's own or one it inherited from an install or a copy; no job-log line; no backup; no retry. The job's
  last line says that worker n's process handle did not name the worker that greeted, gives the three IDs, and asks
  the owner to look in Task Manager for the IDs recorded and greeted before removing the lock **[R40-C01]**: he removes
  it only when the job's own process and every worker it started are known to have ended and the identity doubt is
  resolved with Claude; that the two numbers no longer appear is not enough. No automatic retry. A Ctrl+C before, during
  or after a contradiction ends the same way (the mark is made first, so `WorkersNotGone` replaces the stop): exit 5,
  never 4. **Exit 3 and 4 are given only when every started worker has been proved gone.**
- **The latch, from the contradiction to the lock [R40-B01].** The three guarded places keep the suspect's handle
  unused; the latch keeps the outcome. `Workers` takes one more argument from the job, `on_unproved`, a function the
  job builds from its lock and its own record. **At the contradiction, inside the same `_DeferredInterrupt()` guard
  and before `PoolFatal` is raised,** the pool marks the worker suspect and calls `on_unproved(words)`, which: (1)
  sets the job's `unproved` words; (2) calls the lock's new `keep_now()`: for the job's own lock (`FileLock`), `kept
  = True` first, then the lock file's `KEPT_MARK` line appended and flushed (an explicit change: until now the own
  lock was kept unmarked); for an inherited lock (`HeldLock`), the same `KEPT_MARK` appended now, rather than only
  when `WorkersNotGone` leaves its block. A failure to write the mark is said; `kept` (own lock) and the job's exit
  code 5 (inherited lock: the installing command already keeps its lock on exit 5) still hold. **From then on no
  exception can undo it:** `FileLock.__exit__` already leaves the file when `kept` is set or the file is marked,
  whatever exception leaves the block, a `KeyboardInterrupt` included; and both jobs check their `unproved` words
  first in every ending (the `KeyboardInterrupt`, `PoolFatal`, `WorkersNotGone` and ordinary-fault clauses alike)
  and, if set, end with **exit 5** and the unproved words, writing no job-log line and making no backup (the job-log
  writer and the backup step each check them too and do nothing). A second Ctrl+C at any seam (before `_force_end`
  quiets interrupts, after it restores them, or between the pool and the lock's block) can therefore change which
  exception travels, but not the lock, the log, the backup or the exit code. A Ctrl+C **before** a contradiction is
  found is an ordinary stop under today's ownership evidence (exit 4 once every worker is proved gone). Nothing else
  of the signal handling changes; no signal is ignored for the rest of a normal run.
- **Python's own clean-up at the job's exit [B01].** The suspect's `Process` object stays in Python's own list of
  child processes. When the job's interpreter exits, `multiprocessing`'s exit handler waits (`join`, through that
  handle) on every non-daemonic child still listed; the project's workers are non-daemonic, so it never terminates
  one. The job's last line is said and flushed before that, but **the job's process may then not end until whatever
  that handle refers to has ended.** Exit 5 is the code the job returns, not a promise that its process has ended:
  Python may still poll and join the suspect's handle, and nothing claims otherwise **[R40-C01]**. The program
  claims no ending it has not proved and no prompt exit: if the window does not return to its prompt, that is why,
  and the owner decides what to do, as for any exit 5. (Such a contradiction is not expected: Python takes the
  handle and the process ID from the same `CreateProcess` call. The path exists so that if it ever happens, nothing
  is ended or proved through a handle that is not the worker's.)
- **Nothing else in `work_pool.py` changes:** the protocol and its messages, `_worker_main`, the states, the wait, the
  natural ending, the forced ending of every non-suspect worker, the proofs of gone and the lock rules are as
  qualified, with only the latch above added. A worker does not know it was placed. The step's `except` clauses
  catch `OSError` and the `ctypes` errors of the five calls only, at the call; never `KeyboardInterrupt`,
  `PoolFatal` or `WorkersNotGone`. **[R40-C01]** Any other exception in the step (a fault of this code, not of a
  worker) is left to `__enter__`'s existing ordinary-`Exception` path, which ends the workers naturally (told to
  stop, proved gone) and re-raises it, as for any fault of the program today: no new broad catch and no forced
  ending for it. The identity mark is never affected: a contradiction is handled before anything else can raise.
- **C4 (accepted with C02): no change to the worker's code.** The process's mask is read back through its handle once,
  at the start (startup-only assurance: placement is not monitored during the run). The suite's Windows-only tests
  read the mask from inside every placed worker (section 7). **C5 (accepted):** no read-back at the end of a run.

### 4.3 The two jobs, and what they say [C03]

`src/research/research_job.py` (`run_locked`) and `src/reporting/report_job.py` each start their workers in one
place. Each takes the count once, computes the plan (`processor_layout.read_layout()` and `plan(...)`), says the first
three lines, creates its placement record, and starts `Workers` with both. `Workers` fills the record and the job says
the APPLIED line(s) after the start and **before the first task or shared value is sent.** (In the research job,
`settle_infrastructure` may read and rewrite files before the workers start, as today; the lines come before any
worker task, not before any work, and nothing is reordered.) **Every line is flushed at once**; the four lines are
said whenever the settings were read and the start was reached; a refused setting or a stop before the start says
only what it reached **[R40-C01]**. If the start fails part way (an ordinary `PoolFatal` before the job's block is
entered), APPLIED says so truthfully: "the start failed: n of m workers dealt with (their verdicts), the rest not
reached", never "all VERIFIED"; on exit 3 the job log keeps that record; on exit 5 there is no job log and the
flushed lines are the only record. Example, the 3900X at 10:

```
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 4120
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores in 4 level-3
  cache groups (3 3 3 3 cores); no die records
REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; split by die
  UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes 5512 7740 ...)
```

- The i5 at 4: `REQUESTED: not placed: one level-3 cache group`, `APPLIED: not placed (one level-3 cache group); 4
  workers started (processes ...)`. `spread = off`: `REQUESTED: not placed: spread = off in ENVIRONMENT.ini`,
  `APPLIED: not placed (spread = off)`. One worker: `APPLIED: inline: no worker processes`. A layout not trusted or
  not Windows: the reason in REQUESTED and APPLIED.
- **Anything other than all VERIFIED** gets one line per such worker after the summary (`APPLIED: worker 3 (process
  6188): UNVERIFIED: read back 0x...`), and the summary says how many of each: **a partial placement is not a
  verified balanced run**, said in those words. The owner may stop the job (Ctrl+C), as always.
- **The research job's log** gains one key on its existing line, `workers_placement`: the four lines' facts, with each
  worker's number, process ID, planned mask, set outcome, read-back mask (or "unknown") and verdict, or "not reached"
  for a worker the start never got to. Its existing write occasions are unchanged: written on a normal end and on exit
  3 (with whatever was recorded before the failure); not written on exit 4 or 5, as today. It is an operational
  record, never in a forecast, score, series line, report, digest, the science identity or the inventory. The one
  program that reads the job log, the proof tool, reads only each line's recorded Python and packages, so the added
  key changes nothing there (checked again in the build). **`Run_Reports.bat`: console only** (it writes no job log).
- The inner `Workers(1)` paths stay as they are.

### 4.4 Failure never stops a job, with two exceptions

A layout that cannot be read or trusted, a worker that cannot be placed, a read-back that differs or fails: each is
said, and the job runs, unplaced or partly placed. The exceptions: a bad `spread` value (refused before anything runs,
as `workers` is) and a contradicted handle identity (section 4.2: exit 5, the lock kept).

## 5. What changes, and what cannot

- **Results:** cannot change by design (same tasks, same functions, same order of delivery, same writer). The four
  thread variables are already set to one in every process of the engine (`research/__init__.py`), which holds NumPy's
  usual libraries to one thread; that is a setting, not a proof about every library **[C01]**, so it is tested
  (sections 7 and 8). **What "the same" means [C03]:** the canonical science bytes and their order, and every report
  byte, are the same placed and unplaced, under the established gates and their known exceptions (the made-after
  marks of a rebuild, the fingerprint and inventory fields an install or rebuild legitimately changes); the job log's
  operational fields (times, the new placement key) and the console are not compared. No blanket exemption beyond
  those.
- **Fingerprints:** the engine's (`settings.py`, `work_pool.py`, `tree_lock.py` [R40-B01], `research_job.py`, the new
  module) and the reporting part's (`report_job.py`) change: each tree's first job after its install rebuilds; one
  rebuild a tree covers the multiprocessing build and this. **Changing `workers` or `spread` alone changes no
  fingerprint and causes no rebuild** **[C02]**.
- **`work_pool.py` leaves blob `4da129c2`:** its Windows gate is run again (section 8). `ov1_numeric.py`, the
  canonical encoding and the updater's folder are not touched; the task's first step checks them.
- **The manual:** its "Worker processes" section gains the placement paragraph and the recommendations (section 6);
  the words are the owner's to ratify (INFRA flag after his ratification, as before).

## 6. The comments, the owner's recommendations, and the probe kept

**`processor_layout.py`'s header** (the project's form): what it is for; how it works, with section 2.3 in full and the
**3900X worked through**: its four groups and masks, the table of section 2.4 for 2, 4, 8, 10 and 12 with the 10-worker
masks, why 10 is 5/5 under the suggested pairing (groups 0+1, or 0+3) and 6/4 if groups 0+2 pair, and why the
program says UNVERIFIED [R40-C03]; the i5 as the one-cache case; the 13-and-over sharing rule; what it must not be
assumed to do (no thermal guarantee; no Intel hybrid policy; no more than 64 processors; Windows only; startup-only
assurance); at the parser a drawing of the records and offsets it reads and what each check guards against; at
`place` why the handle is the worker's sentinel, why its process ID is compared, what a contradiction leads to, and
why the mask is read back.

**`work_pool.py`**, at the step and at each of the three guarded places: what it does, that placement can only move a
worker and never change an answer, which failures are said and which end the job, and why a suspect handle is never
used to end or prove anything.

**`ENVIRONMENT.example.ini`** (the text the owner copies from; his trees' real files are his) **[C01]**:

```
; Optional, and this tree's own: how many worker processes its jobs use. Left out it is 2 (1 on a PC with a
; single usable processor); 1 means no worker processes at all. The most is this Python's usable logical
; processors, and never more than 30. The results are the same at every count; only the time and the heat differ.
;   Recommended for the project owner's PCs (decision log entry 751; measured 6 December 2026, one short run
;   each of invented work, minutes not hours, at a fixed 4 GHz, stock cooler, fan high, an external intake fan):
;   - Ryzen 9 3900X (12 cores): 10. One worker per physical core: 8 workers 183 s, 10 workers 146 s, 12
;     workers 123 s for the same work; the hotter chiplet peaked at 81.0, 83.5 and 86.25 C. 12 was about 19
;     per cent faster than 10; 10 ran cooler (its hotter chiplet's mean over the same 30 seconds of load 3.8 C
;     lower, its peak 2.75 C lower) and leaves two physical cores without a worker (unassigned, not reserved).
;     8 is the conservative choice for a warm room or a very long job. 12 (one worker on every core) is
;     supported but not recommended: the smallest margin to the 90 C stop line, the fan near full speed.
;     On the 3900X, 4, 8 and 12 put the same number of workers on each chiplet whichever way its cache groups
;     pair; 10 puts 5 and 5 if they pair as AMD builds the part (groups 0+1), and 5 and 5 or 6 and 4 otherwise,
;     depending on the actual pairing, which Windows does not report (the start line says UNVERIFIED).
;   - Core i5-4670 (4 cores, no second threads): 4.
;   A balanced placement shares the heat; it does not guarantee a temperature. Watch both chiplets the first
;   time a tree runs at a new count, and stop at 90 C, or earlier if a reading keeps climbing.
; workers = 2
;
; Optional, and this tree's own: where the worker processes run. "auto" (also when the line is left out): on a
; 64-bit Windows PC whose processor has two or more groups of cores that share a level-3 cache, each worker is
; given one physical core of its own (both of its threads), dealt as evenly over the chiplets and cache
; groups as Windows' layout and each group's cores allow (the chiplets only where Windows reports them), so that
; two workers are not put on one core while another core has none; the start lines say what was applied, and
; nothing here guarantees a temperature. On the 3900X at 10 workers: cores
; 0 6 3 9 1 7 4 10 2 8, three in two cache groups and two in the other two. With more workers than cores,
; some cores take two workers, said at the start. A processor with one level-3 cache (the i5-4670), or with
; cores of two kinds (Intel's performance and efficiency cores), is left alone, as is any PC whose layout
; Windows reports inconsistently. "off": never; Windows places the workers itself, as before this setting.
; The job says at its start what was asked and what was applied. It changes where the work runs and how warm
; each part of the processor gets; it cannot change any result.
; spread = auto
```

**The manual** (section "Worker processes"): one bullet for `spread`, the four start lines and what VERIFIED,
UNVERIFIED, NOT PLACED and "a partial placement is not a verified balanced run" mean, exit 5's new reason, and a short
**operating recommendation**: the counts above with their reasons and the measured figures with their limits (one
short run each, invented work; the long real runs are measured in section 8's task); "watch the first run at a new
count"; the 90 C stop line, or earlier on a climbing reading; changing a count needs no rebuild.

**`settings.py`**: its header's example file gains the `spread` line with its meaning.

### 6.1 The probe kept: `a_p_r_i_r_DEV/cpu_topology_tester/` [C05]

The owner's direction (relayed in the joint discussion during the probe's review, and repeated by the reviewer in
turn 38): the probe is kept permanently, alongside `src/`, as a standalone tool. In that folder,
added in the same build commit:
- `worker_spreading_probe.py`: **probe v0.4's exact bytes** (SHA-256 `cf6a37b3...`, blob `0564aef0`), not tidied;
  T26-C01 and T26-C02 stay deferred to its next real change, if any;
- its offline lifecycle tests `worker_spreading_probe_tests.py`, the v0.3 plan baseline and its maker, and
  `hwmonitor_log_summary.py`, each with its existing bytes. **[R40-C04]** The probe, its tests (which refuse to run
  on Windows: offline only, never on the owner's PCs) and the baseline beside them are self-contained; the maker is
  kept as archival source only: it reads the T040 report and the i5's topology record by paths relative to its
  original place, which do not resolve in the new folder, so the README says to regenerate the baseline only from
  `exchange/CLAUDE_WEB_TOOLS/worker_spreading/` with the frozen v0.3, never by running the copy;
- `README.md` (UTF-8, CRLF): what it is, that no job, launcher, test of the suite or install runs or imports it, how
  the owner runs it by hand (the commands of the S and C8 command files, in his own Command Prompt, with their STOP
  rules), and pointers to the committed evidence in `exchange/CLAUDE_WEB_TOOLS/worker_spreading/` (not duplicated).

It is outside every fingerprint (the engine's covers `src/` only, the updater's and reporting part's their own
folders) and outside every install (an install copies the engine, the updater, the reporting part and the root
launchers only), so **it lives in DEV and in Git, as `method_template/` and `tests/` do; it is not copied into QA or
PROD**, and nothing is rebuilt for it. (An install copies what `deploy/tree_parts.py`'s `infrastructure_paths` lists:
the engine's, the updater's and the reporting part's files under `src/`, and the root launchers; the build review
checks it again.) Keeping it in DEV and Git only is Claude's reading of the owner's direction, relayed to him
**[R40-C04]**. The originals in `exchange/` stay where they are. On another PC (the i5) the
owner copies the folder by hand when he wants it, as he did the probe.

## 7. Tests (in the suite)

On every system:
- **The parser and checks:** the two real buffers (the 3900X's from T040, the i5's from P: hardware descriptions, no
  project data) and the probe's built fixtures (9900X-like, unequal groups, partial second threads, restricted to one
  thread per core, restricted to two groups, a core of three eligible logical processors (a new fixture: its
  expected plans are made offline by the frozen v0.4 itself, not claimed from its old selftest; no PC run), two
  efficiency classes, die records credible and not, two processor groups, damaged lengths and offsets at both
  pointer widths' field sizes, short records, empty masks, overlaps and gaps): each trusted or refused exactly as
  the probe's selftest proved.
- **The plan [C01, R40-C03]:** placed invariants and unplaced plans (every mask None, with the reason) are checked
  apart. For every count 1 to the cap on every fixture, placed: the masks are exact eligible core masks;
  `len(masks) == workers`; per-domain and per-die counts recomputed from the masks equal the plan's; no core takes a
  second worker while any core is free, checked on every prefix of the dealing; a core's multiplicity never exceeds
  its eligible logical processors; never above logical capacity; deterministic; per-domain counts within one
  wherever credible-die-first dealing and the capacities allow; section 2.4's table row by row; every case of
  section 2.2 not placed with its reason, the usable-count disagreement among them. **Against the frozen probe:**
  for every fixture and count with a trusted layout and agreeing usable counts, placed or not, the masks, the
  per-domain counts and the per-die counts equal probe v0.4's `core` plan (the usable-count disagreement of section
  2.2 is new, places nothing by design, and is tested apart with that reason) (a table generated from the frozen
  v0.4, as v0.4's regression table was from v0.3); the words are compared only where they were not corrected.
- **The settings:** `spread` auto, off, absent, another word (refused naming the file, section, key and value, before
  anything is written); both origins; the count read once; `settings_text` unchanged.
- **The step, with planted calls (no real process outside the test's own is ever touched) [B01]:** placed once per
  worker, after every greeting and before the first message; never with no plan, `spread = off` or one worker; a
  refused set, a differing read-back and an unreadable read-back each give the right verdict and words, and the run's
  answers are unchanged; `GetProcessId` failing gives NOT PLACED and today's ending; **a planted contradiction**
  (the planted `GetProcessId` returns another number for one of the test's own workers, whose process object is
  wrapped to record calls): no set call, nothing sent to any worker, no `is_alive`, `terminate`, `join`, exit-code
  read or `close` through the suspect's handle, every other worker ended and proved, `WorkersNotGone` naming the
  three IDs; then the test itself joins its own worker (which has ended by itself on its closed pipe); **in both
  jobs**, the contradiction gives exit 5 with the lock kept and marked, the job's own and an inherited one, no job-log
  line, no backup and the last line's words; a contradiction with a planted Ctrl+C gives exit 5; a Ctrl+C planted
  during an ordinary placement gives exit 4 with every worker proved gone; an ordinary worker failure during the start
  gives exit 3 with the placement record so far in the job log; a placer raising `KeyboardInterrupt` or `PoolFatal`
  is never swallowed; the existing mechanism tests unchanged and passing. **[R40-B01]** The latch at the real
  boundaries, in both jobs and with both kinds of lock: a second `KeyboardInterrupt` planted (by the planted calls,
  not raised inside the guard) at the entry of `_force_end` after a contradiction, after `_force_end`'s `finally`
  has restored the handler, and between the pool's exit and the lock's exit (in the job's own clauses): each time
  the lock file stays, carries `KEPT_MARK`, no job-log line, no backup, exit 5 with the unproved words, no call
  through the suspect's handle and no task sent; a planted failure to write the mark: `kept` still holds the own
  lock and the exit code is 5; a stop before any contradiction: exit 4, the lock removed, as today. **[R40-C01]** A
  planted program fault in the step: the natural ending, every worker proved gone, the fault re-raised (no forced
  ending).
- **The jobs [C03]:** the four lines in every case of section 4.3, flushed before the first message (a planted
  output records the order); the job-log key and its "not reached" entries; science and report bytes the same with
  placement planted on and off, as section 5 defines "the same".

On Windows only (skipped elsewhere; the qualification task requires them run, not skipped):
- **Real placement, every worker covered [C02]:** real workers placed by the real calls on the PC's real layout; a
  test-only task that holds until every worker has taken one (a barrier through the test's own temporary folder, with
  the test's own time limit) and then returns its process ID and its own mask read from inside, so that **each
  worker's process ID appears exactly once** (missing or duplicated fails) and each mask equals that worker's planned
  core and the handle's read-back; then a second round after a representative numerical task (NumPy imported and
  used) in every worker, the same checks. No new message of the pool is used.
- **Equality, placed:** the existing worker equality tests (1 against 2 and 4) run with `spread = auto`, plus **8 and
  10** where the PC allows (the 3900X), on invented trees.

## 8. The qualification plan

Each PC step on the owner's separate GO; the reviewer reads each task file first. Nothing is retried after a STOP,
and the scratch folder is left as it is for evidence.

1. **This paper:** the reviewer's focused recheck; corrections if any; the owner's ratification; his build GO.
2. **The build, one slice, in the cloud:** the module, the step, the latch, the jobs, the settings, the example
   file, the manual's words, the probe kept, the tests; pyflakes; **planted faults** in the parser, the planner, the
   step, the suspect ending and the latch, each caught; the whole suite. The reviewer reads the commit; corrections;
   FINAL PASS.
3. **One local-runner task on the 3900X, two parts in one scratch folder, hard gates between them** **[757, B02,
   C04, R40-C02]** (the forms of T033/T034 and T035 to T039, their gate program reused where it fits; about 1 to 1.5
   hours, the owner present):
   - **Who runs what [757].** The local runner, in VS Code as for T035 to T039, runs every step, the loaded ones
     included, under its rulebook (section 2A). **It never ends a process and never presses Ctrl+C** (rulebook
     2A.6).
   - **The owner's emergency stop [757, T037-O01].** Only the owner acts, and only on a worker of this job
     positively identified: the job's start lines print its own process ID and every worker's (`WORKERS:` and
     `APPLIED:`), and he ends in Task Manager's Details view one process whose PID he has matched to a worker's PID
     in those lines of the job now running; never a process chosen by name, command line or pattern, never the job
     itself or `python.exe` wholesale. The job then ends its other workers, proves them gone and releases its lock
     (exit 3). If he cannot identify one positively, he does nothing to a process and tells Claude; there is no
     improvised alternative. **Any such stop is a STOP of the task:** the gate records it (an exit code other than
     0, or the owner's word), nothing further runs, the scratch folder and any lock stay for Claude to judge.
   - **Heat:** both CCDs watched in HWMonitor with its CSV log; stop at 90 C on any processor reading, or earlier on
     a reading that keeps climbing; never rely on the processor slowing itself. **Before part (b) the processor must
     be back near idle and the owner gives a positive thermal go at that checkpoint** (the task waits for his word).
   - **(a) The Windows gate of the changed `work_pool.py`:** first, machine checks of the committed blobs (the new
     module, `work_pool.py`, `tree_lock.py`, the jobs, the settings), the expected engine and reporting identities,
     and the unchanged `ov1_numeric.py`, canonical encoding and updater folder, and the before-state of what lies
     outside the scratch folder that the task reads; then the DEV suite on Windows, with the lifecycle, STOP, fault,
     identity, suspect-ending and latch cases, and the Windows-only placement tests **run, not skipped** (the gate
     counts them by name), including placed equality at 1, 2, 4, 8 and 10 on invented trees.
   - **The gate between (a) and (b), machine-checked, not an outer exit code:** every blob and identity as expected;
     the suite's own result OK with no failure or error; every named Windows-only test run; no lock in any scratch
     tree; no STOP recorded; the owner's thermal go. Anything else is a STOP: part (b) does not start.
   - **(b) The real-data proof at `workers = 10`, `spread = auto`:** a scratch tree seeded from DEV's stored
     results, the authoritative snapshot (as T035), its settings written in full under `D:\DELETE_ME\`; the rebuild
     with `--no-update`; **every loaded run in this part (the rebuild and each reports' run) must show `APPLIED: 10
     of 10 workers VERIFIED`, machine-checked from its kept output before the next step starts**: anything else is a
     STOP and that run counts for nothing (the owner may also stop it at once as above); the science comparison
     (`RESULT: SAME`); the reports' comparison with the known made-after marks (T036's corrected gate), side files,
     inventory and coverage; `ALL --workbooks` at 10 (`AFTER ALL: PASS`, only the intended coverage added); the
     elapsed times, memory and message sizes; the after-state outside the scratch folder unchanged; the owner's
     HWMonitor CSV, which he commits or attaches himself (the runner copies nothing out of the scratch folder but
     its report).
   - No new runner permissions. This one task qualifies the changed mechanism on Windows and **10 workers for the
     science and the reports**, which C05 (4) and T039 (8, reports only) did not.
   - **C6 (accepted):** no real-data run at 4 or 8. Changing a tree's count later needs no rebuild (section 5); a
     real-data check at another count would be the owner's separate choice.
   - **C7 (accepted, final i5 acceptance deferred):** the i5's path (nothing placed) is supported now by its real
     buffer in the suite and the probe's S_core on the i5. When the first tree is set up on the i5, the final code
     is proved there before that tree is accepted: a smoke run, placed-equality tests, no set call, the start lines.
4. **TASK_T038 on the final code**, its own GO (the real launchers in a scratch tree with its own `.venv`, a
   non-ASCII folder, CMD's redirected bytes, the owner's own Ctrl+C in the methods' and reports' phases, a workbook
   held in Excel, the Windows entry-point and inherited-lock proof on a small invented tree, the start lines), with
   that tree at `workers = 10`; no real tree is a target. C05's overall PASS then rests on T035 to T037 and T039
   (facts about the science and the reports at 4 and 8, unchanged) plus step 3 and T038 on the final code; nothing
   claims the earlier passes were of the final code.
5. **The manual's timing figures** updated from step 3's measured times at 10, under the ratified process, with
   their limits.
6. **The installs, each on the owner's word:** DEV (a backup first; the `--no-update` rebuild; the proof tool SAME);
   **then QA: `Install.bat QA` from DEV, then a full normal run there, QA's own `Run_Research.bat` and
   `Run_Reports.bat` as they are run in PROD, the start lines (10 of 10 VERIFIED) and the temperatures watched**
   **[757]**; then PROD. One rebuild a tree; no restamping; each tree's own settings kept; `workers = 10` written by
   hand in each 3900X tree's `ENVIRONMENT.ini`. Then H-1's refresh.

**What this plan deliberately does not repeat:** the probe's runs (complete); T039's unspread 8-worker run; C05's
4-worker rebuild; a rebuild at every count.

## 9. CHOICES and questions: the reviewer's answers (turns 38 and 40) and where each is met

| Item | Turn 38 | Met in |
|---|---|---|
| C1 one-cache unplaced | YES | 2.2 |
| C2 probe functions carried | YES with C01, C05 | 2.3, 4.1, 6.1, 7 |
| C3 contradicted handle | NO as written (B01); turn 40: sound in principle, R40-B01 the latch | 4.2's identity rule, narrow ending, latch and Python's clean-up; 7 |
| C4 no worker code change | YES with C02 | 4.2, 7 |
| C5 no end read-back | YES (startup-only assurance) | 4.2 |
| C6 real data at 10 only | YES with C04; no count-only rebuild | 5, 8.3 |
| C7 i5 by fixture | YES; final i5 acceptance deferred | 8.3 |
| Q1 after greetings, before the first message | YES; B01; narrow `except` | 4.2 |
| Q2 one log key; reports console only | YES with C03 | 4.3 |
| Q3 one task | YES with B02, C04 hard gates and a thermal checkpoint; turn 40 accepts entry 757's runner route | 8.3 |
| Q4 kept from the probe | identity, quarantine, owned handles, no widening, proof of ending, worker-side test | 4.2, 7 |

## 10. Not in this paper

Changing the PC's clock, cooling or power plan (the owner's); reading temperatures or ending a job for heat (no
program of the project does); Intel hybrid, multi-group (over 64 processors), Linux or macOS placement; detecting a
PC's name; choosing a count automatically; the two-PC work (parked; entries 754 and 755 note its drive letters).

## 11. The changes from v0.2, by finding

- **R38-B01:** 4.2 (identity: the API error and the contradiction told apart; the suspect mark under the
  deferred-interrupt guard; the narrow ending in three guarded places; exit 5 with the lock kept, own or inherited,
  no log, no backup; Ctrl+C with a contradiction is exit 5; Python's own exit clean-up and no claim of a prompt
  exit); 4.4; 7 (the planted contradiction, with no real process outside the test's touched).
- **R38-B02:** 8.3 (the owner runs every loaded command in his own window, Ctrl+C his stop, the gate never ends a
  process, no selection by name or pattern, the last resort; heat rule with a climbing reading; the thermal
  checkpoint; the machine-checked gate between (a) and (b); all 10 VERIFIED required; no retry).
- **R38-C01:** 0 and 1 (A/B consistent with the hypothesis, not proof; B by printed aggregate; across PCs
  corresponding tasks); 2.2 (the usable-count disagreement); 2.3 rewritten to v0.4's exact semantics (two global
  phases, ties, capacities, multiplicity, restricted cores, no sibling split, honest balance); 2.4 (3900X-specific
  "whatever the pairing"; unassigned, not reserved); 4.1 (counts recomputed from masks; corrected words); 5 (thread
  variables a setting, not a proof); 6 (the INI's figures: 12 about 19 per cent faster than 10; 10's matched-window
  mean 3.8 C and peak 2.75 C lower); 7 (T26-C02's checks; the frozen-v0.4 comparison of masks and counts, not words).
- **R38-C02:** 4.2 (startup-only assurance); 5 (no rebuild for a count change); 7 (every worker's process ID covered
  exactly once by a barrier task, a second round after numerical work); 8.3 (C6, C7 as accepted).
- **R38-C03:** 3 (spread kept as None when absent, both origins, refusal naming file, section, key and value, the count
  read once, settings never copied); 4.2 (the record filled as it goes); 4.3 (four lines always, the job's and every
  worker's process IDs, "not reached", the log's write occasions, before any worker task rather than any work, the
  proof tool's reading of the log, the actual path of the reports' job); 5 (what "the same" means).
- **R38-C04:** 8.3 (exact blobs and identities, the unchanged files, tests counted by name, no new runner
  permissions, the authoritative snapshot, side files, inventory and coverage, the owner's CSV); 8.4 to 8.6.
- **R38-C05:** 0 and 6.1 (`a_p_r_i_r_DEV/cpu_topology_tester/`: the exact v0.4 bytes and its tools, a README,
  outside fingerprints and installs, DEV only, no import or autorun, no duplicated evidence).

## 12. The changes from v0.3, by finding

- **R40-B01:** 4.2 (the latch: `on_unproved` called under the guard before `PoolFatal`; the lock's `keep_now()`,
  `kept` then `KEPT_MARK` for the own lock, `KEPT_MARK` at once for an inherited one; both jobs check the unproved
  words first in every ending, and the job-log writer and the backup step check them too; a stop before a
  contradiction stays ordinary); 7 (a second interrupt planted at the real seams, in both jobs and both kinds of
  lock; a failed mark write).
- **R40-C01:** 4.2 (exit 5 is a return code, not proof the process ended; the owner's rule before removing a kept
  lock; a program fault in the step takes the existing natural ending, not a forced one); 4.3 (the four lines only
  when the start is reached; a failed start's APPLIED words; what is recorded on exit 3 and 5).
- **R40-C02 and entry 757:** 0; 8.3 rewritten for the local runner in VS Code, loaded steps included; the owner's
  emergency stop by a PID matched to the job's start lines, never by name; any stop a STOP of the task; every loaded
  run of part (b) needs 10 of 10 VERIFIED, machine-checked before the next step; before and after checks outside the
  scratch folder; 8.6 the full normal run in QA before PROD.
- **R40-C03:** 2.4 and 6 (10 workers: 5/5 if groups 0+1 or 0+3 pair, 6/4 if 0+2; the INI's "dealt as evenly as ...
  allow" and no temperature guarantee); 7 (placed and unplaced invariants apart; no early reuse on every prefix; the
  frozen-v0.4 comparison only for trusted layouts with agreeing usable counts; the three-processor core a new
  fixture, its expected plans made offline by the frozen v0.4).
- **R40-C04:** 6.1 (the maker archival only, the baseline regenerated only from its original place; the install's
  copy list named; DEV and Git only, relayed to the owner).