# Spreading a job's workers across the processor's cache groups: specification for discussion (v0.1)

5 December 2026. Written by the Claude web chat (on Fable), at the project owner's word of 17:47 ("pls create a spec
doc for discussion with chatgpt on our new proposal which is then to go through the normal cycle"). Basis: what was
agreed with the owner in the chat (decision log entry 707), his requirement of thorough comments (entry 708), and the
measurements of TASK_T037 and TASK_T039. **Status: a candidate for the reviewer's discussion; nothing is ratified,
nothing is built, and it authorises nothing.** Where this paper departs from entry 707 it says so (section 9, D1 and
D3) and asks.

## 0. Summary

- **The problem is heat, not speed.** On the owner's 3900X Windows packs a job's workers onto one of the two
  chiplets. At 8 workers that chiplet reached 88.3 C while the other idled near 52 C (TASK_T039). The work itself is
  fine at 8: the reports took 579 s against 1041 s at 4, every file the same bytes.
- **The proposal:** when a job starts its workers, it gives each worker a part of the processor to run in, dealing
  the workers evenly over the processor's **cache groups** (the sets of cores that share a level-3 cache: four of
  three cores on a 3900X, two to a chiplet). Inside its group a worker is scheduled by Windows as now.
- **Automatic, with one switch:** `spread = auto` (also when the line is absent) or `spread = off` in the tree's
  own `ENVIRONMENT.ini`. On a processor with one cache group (the owner's i5-4670) nothing is placed.
- **It cannot change a result.** Placement decides where a calculation runs, never what it calculates or the order
  in which the job combines the answers. Every existing equality proof stands; the proof stage repeats the real-data
  comparison all the same, at 8 workers.
- **Small, but it touches qualified code:** one new module of pure functions and two Windows calls; one hook in
  `work_pool.py` (the Windows-qualified worker mechanism), which therefore needs its Windows gate again.
- **No new dependency:** the standard library's `ctypes` only.
- **The owner has decided that the installs wait for this** (5 December, 17:51): one rebuild a tree, with the
  workers spread, at 8 workers on the 3900X.

## 1. What was measured

| Run (scratch tree, real results, `Run_Reports ALL --workbooks`) | Elapsed | Worker time summed | Hottest chiplet |
|---|---|---|---|
| 4 workers, cooler's fan low (T036, stopped by the owner) | - | - | about 99 C |
| 4 workers, fan high, then an external fan (T037) | 1041 s | 3646.7 s | about 80 C, then 71 to 82 C |
| 8 workers, both fans (T039) | 579 s | 3690.7 s | 88.3 C (the other chiplet about 52 C, 79.5 C at most) |

- The owner's stop line is 90 C (the reviewer's T037-O01). At 8 workers the margin was under 2 C.
- The power plan is AMD Ryzen High Performance with every core unparked (`CPMINCORES` 100 per cent): the packing is
  Windows' own placement (the processor's preferred cores and keeping related work near one cache), not parking.
- At 8 workers each draw took barely longer than at 4 (3690.7 s against 3646.7 s summed). **So spreading is not
  expected to make a job much faster on this PC; its purpose is to share the heat between the chiplets.** Whether it
  costs or gains time is measured in the proof stage (section 8), not promised.
- The PC runs a fixed 4 GHz (the reviewer's note): the processor does not slow itself as it warms, so sharing the
  heat matters more there than on a PC at its stock settings.

## 2. The rule

### 2.1 What the program learns about the processor (Windows)

From `GetLogicalProcessorInformationEx` (kernel32, called through `ctypes`):
- the **logical processors** and which of them are the two threads of one core (`RelationProcessorCore`);
- the **level-3 caches** and which logical processors share each (`RelationCache`, level 3): each is a **cache
  group**;
- the **processor groups** (`RelationGroup`): a PC with more than one (more than 64 logical processors) is left
  alone;
- each core's **efficiency class** (kept and printed; not used in this version: section 9, D1).

And from `GetProcessAffinityMask` for the job itself: the logical processors the job may use. If the owner started the
job restricted (`start /affinity`), only those are used, and a cache group with none of them drops out.

Windows does not say which cache groups share a chiplet. The rule below does not need to know.

### 2.2 When nothing is placed

The workers run wherever Windows puts them, exactly as today, when any of these holds:
- `spread = off`;
- `workers = 1` (no worker is started at all);
- the system is not Windows;
- the PC has more than one processor group;
- fewer than two cache groups are usable (one level-3 cache, as on the i5-4670; or none reported);
- the layout could not be read (said in one line; section 4.4).

### 2.3 The deal

1. The usable cache groups are numbered G0, G1, ... in the order of their lowest logical processor.
2. They are taken in the **far-apart order**: the group numbers written in binary with their digits reversed, in
   rising order, leaving out numbers that are not groups. For 2 groups: G0, G1. For 3: G0, G2, G1. For 4: G0, G2,
   G1, G3. For 8: G0, G4, G2, G6, G1, G5, G3, G7. Neighbouring groups are the likeliest to share a chiplet, so this
   order fills the halves of the processor in turn, whatever the nesting is.
3. Worker 1 gets the first group of that order, worker 2 the second, and so on, going round again when the groups
   run out. So the counts of any two groups never differ by more than one, for any number of workers.
4. A worker may run on **every usable logical processor of its group** (both threads of each of its cores). It is
   not pinned to one core: inside the group Windows schedules as now (a free core first, then a core's second thread,
   then turns, if a group has more workers than threads).

The job's own process is not placed (section 9, D2).

### 2.4 Worked examples

**The owner's Ryzen 9 3900X** (12 cores, 24 logical processors; 2 chiplets, each of 2 cache groups of 3 cores).
Expected layout (TASK_T040, section 8, records the real one): G0 = logical processors 0 to 5 and G1 = 6 to 11 on the
first chiplet; G2 = 12 to 17 and G3 = 18 to 23 on the second. Affinity masks: G0 `0x00003F`, G1 `0x000FC0`, G2
`0x03F000`, G3 `0xFC0000`.

| `workers` | G0 | G1 | G2 | G3 | First chiplet | Second chiplet | Note |
|---|---|---|---|---|---|---|---|
| 1 | - | - | - | - | - | - | no worker is started |
| 2 | 1 | 0 | 1 | 0 | 1 | 1 | one a chiplet |
| 3 | 1 | 1 | 1 | 0 | 2 | 1 | |
| 4 | 1 | 1 | 1 | 1 | 2 | 2 | one a cache group |
| 6 | 2 | 1 | 2 | 1 | 3 | 3 | |
| 8 | 2 | 2 | 2 | 2 | 4 | 4 | the owner's intended setting; no core shared |
| 12 | 3 | 3 | 3 | 3 | 6 | 6 | one worker a core |
| 16 | 4 | 4 | 4 | 4 | 8 | 8 | 4 workers on each group's 3 cores: second threads used |
| 30 | 8 | 7 | 8 | 7 | 15 | 15 | more workers than threads: Windows gives turns |

**A Ryzen 9 9900X** (the owner's coming PC: 2 chiplets, each one cache group of 6 cores): 2 groups; at 8 workers 4
and 4.

**The owner's Core i5-4670** (4 cores, one level-3 cache): one group, nothing is placed, at any `workers`.

**An Intel processor with performance and efficiency cores:** all its cores share one level-3 cache, so nothing is
placed and Windows' own choice between the two kinds of core stands (section 9, D1).

## 3. The setting

In each tree's own `ENVIRONMENT.ini`, section `[environment]`, beside `workers` (which is unchanged):

- `spread = auto`: spread the workers when the processor has two or more usable cache groups; otherwise not.
- `spread = off`: never place a worker.
- Absent: `auto`.
- Anything else: the settings are refused, naming the file, the line and the two words allowed (as a bad `workers`
  value is refused today), before anything runs.

Like `workers`, it is the tree's own, is never copied between trees, and has nothing to do with where trees lie.
`Create_Tree.bat`'s `settings_text` writes neither line (absent means `auto`).

**What the owner asked about the worker counts (17:51):** they are per tree and per PC, in that file: `workers = 8`
in each tree's `ENVIRONMENT.ini` on the 3900X; `workers = 4` on the i5-4670 (its four processors are the most that
PC allows). Absent means 2. Nothing in Git names either number.

## 4. How it is built

### 4.1 A new module, `src/research/processor_layout.py`

No module of the project is imported by it. Its parts:

- `Layout` (a frozen dataclass): the logical processors usable by this process; the cores (each a set of logical
  processors, with its efficiency class); the level-3 cache groups (each a set of logical processors); the number
  of processor groups.
- `parse_windows_layout(buffer: bytes, usable_mask: int) -> Layout`: **pure**. It walks the variable-length records
  of the buffer `GetLogicalProcessorInformationEx` returns and builds the `Layout`. Every length and offset is
  checked against the buffer; a record it cannot read is `LayoutUnreadable` (an ordinary exception), never a guess.
  Because it is pure, it is tested on every system from recorded buffers (section 7).
- `read_layout() -> Layout`: on Windows, the two calls (`GetLogicalProcessorInformationEx` with `RelationAll`,
  `GetProcessAffinityMask` on the current process) and the parser; elsewhere `LayoutUnreadable('not Windows')`.
- `far_apart_order(count: int) -> list[int]`: the order of section 2.3, pure.
- `plan(layout: Layout, workers: int) -> Plan`: pure. A `Plan` holds, for each worker, the affinity mask it is to
  have (or none), and the words of the one line the job prints (section 4.3).
- `place(process, mask: int) -> str`: on Windows, `SetProcessAffinityMask` on the worker's process handle
  (`multiprocessing.Process.sentinel`, which on Windows is that handle and is already used by `work_pool.py` to
  wait), then `GetProcessAffinityMask` on the same handle to prove that the mask took. Returns '' if it did, else
  the reason. It never raises.
- `spread_plan(setting: str, workers: int) -> Plan`: what the jobs call: `off` or one worker gives the empty plan;
  otherwise `read_layout` and `plan`, with every failure turned into the empty plan and its reason in the line.

Every `ctypes` call declares its argument and result types (handles and masks at pointer width) and reads
`GetLastError` through `ctypes.get_last_error` (`use_last_error=True`).

### 4.2 The hook in `work_pool.py` (the qualified mechanism)

- `Workers(count, say=..., ..., places=None)`: `places` is a list of `count` affinity masks (or `None` for a worker
  not to be placed), from the caller's `Plan`. Absent, nothing changes.
- In `__enter__`, inside the existing block that starts one worker with a Ctrl+C deferred, after the worker is
  started and registered and the child's end of the pipe is closed: if that worker has a mask, `_place_process`
  (kept apart, like `_start_process`, so that the tests can plant one) calls `processor_layout.place`. A reason
  returned, or anything raised, is said in one line through `say` and **the worker carries on unplaced**.
- Nothing else in the file changes: the protocol, the states, the wait, the ending, the proofs of gone, the
  messages, `_worker_main` and its arguments are as qualified. A worker does not know that it was placed.
- A worker's first moments (before the parent's call) may run anywhere; that is harmless.

**Why the parent places the worker, and not the worker itself:** the worker's code and greeting stay byte for byte
as qualified; the parent already owns the handle; and one place decides and reports. **Why not let the workers
inherit a restriction of the job's own:** that gives every worker the same set, so Windows would still fill the
first chiplet's cores first (uneven: the owner's objection of 17:36).

### 4.3 The two jobs

`research_job.py` and `report_job.py` each make their workers in one place (`with Workers(settings.worker_count,
say=say)`). Each first calls `spread_plan(settings.spread, settings.worker_count)`, prints its line, and passes
`places`. The phases (`run`, `share`) are untouched. The inner `Workers(1)` fallbacks stay as they are.

The line, printed once where the workers start, for example:

- `Workers: 8, spread evenly over this PC's 4 processor cache groups (2 to a group).`
- `Workers: 4, not spread: this PC's processor has one cache group.`
- `Workers: 8, not spread: spread = off in ENVIRONMENT.ini.`
- `Workers: 8, not spread: the processor's layout could not be read (<reason>). The job runs as it did before.`
- `Workers: 1 (no worker processes).`

It goes to the console and the job's output only: never into a list, a digest, a report, the science identity or
the inventory. (Whether the job log should note it is question Q3.)

### 4.4 Failure never stops a job

Placement is a convenience. If the layout cannot be read, or a worker cannot be placed, the job says so in one line
and runs as it runs today. It is never `PoolFatal`, never an exit code, never a refusal. (A bad `spread` value in
the settings file is different: that is the owner's line, and it is refused before anything runs, as `workers` is.)

## 5. What changes, and what cannot

- **No result can change.** A task's arguments, its function, the order of delivery and every byte the job writes
  are as now. The suite's equality tests (1 worker against 2 and 4) run with the workers spread wherever the PC has
  two cache groups, and the proof stage compares a whole rebuild with the stored results (section 8).
- **The engine's fingerprint changes** (`settings.py`, `work_pool.py`, `research_job.py`, the new module), and the
  reporting part's (`report_job.py`): each tree's first job after the install rebuilds, which the multiprocessing
  build needs anyway. One rebuild a tree covers both.
- **`work_pool.py` is no longer the blob `4da129c2`** that passed its Windows gate (TASK_T033, TASK_T034) and C05's
  real-data part: its gate is run again (section 8). `ov1_numeric.py`, the canonical encoding and the updater are
  not touched.
- **The manual** gains a short paragraph in its section on worker processes and the two settings lines; its words
  are the owner's to ratify, as before.

## 6. The comments the owner requires

**In `processor_layout.py`:** the header in the project's form (what the file is for; which part of the design; how
it works; what it must not be assumed to do; what it uses; what uses it), and in "How it works" the whole of section
2.3 and the 3900X example of section 2.4 **with its table**, the masks, and the i5-4670 as the one-group case; at
`far_apart_order` the worked orders for 2, 3, 4 and 8 groups and the reason; at the parser a drawing of the records
it walks (the fields read, their offsets and sizes, which are fixed by Windows) and what each check guards against;
at `place` why the handle is the worker's `sentinel` and why the mask is read back.

**In `work_pool.py`:** at the hook, what it does, that it can only move a worker and never change an answer, and why
a failure there is said and not fatal.

**In `settings.py`:** the header's example file gains the `spread` line with its meaning.

**In `ENVIRONMENT.example.ini`** (each tree's real file is the owner's; this is the text he copies from):

```
; Optional, and this tree's own: how many worker processes its jobs use. Leave it out for the default, 2 (1 on a PC
; with a single processor); 1 means no workers. This PC's processor count is the most allowed, and never above 30.
; workers = 2
;
; Optional, and this tree's own: whether the workers are spread over the processor. "auto" (also when the line is
; left out): if the processor has two or more groups of cores that each share a cache (a Ryzen 9 3900X has four
; groups of three cores, two groups to each of its two chiplets), each worker is given one group to run in, and the
; workers are dealt evenly over the groups, so that the heat is shared between the chiplets. Example, 3900X,
; workers = 8: two workers in each group, four on each chiplet. A processor with one such group (a Core i5-4670) is
; left alone. "off": never; Windows puts the workers where it likes, as before this setting existed. It changes
; where the work runs and how warm each part of the processor gets; it cannot change any result.
; spread = auto
```

## 7. Tests (in the suite; all but the last run on every system)

- **The parser, from recorded buffers:** the 3900X's real buffer (recorded by TASK_T040, section 8, and committed
  as a test fixture: it describes hardware and holds nothing of the project's data); invented buffers for one cache
  group (4 cores, no second threads), two groups of 6 cores (a 9900X), performance and efficiency cores under one
  cache, two processor groups, no level-3 record; and damaged buffers (a length past the end, a zero length, a
  short record), each `LayoutUnreadable`.
- **The order and the plan:** `far_apart_order` for 1 to 8 groups; the whole table of section 2.4, row by row; a
  restricted job (usable processors in two of four groups; in one); every case of section 2.2.
- **The settings:** `auto`, `off`, absent, another word (refused, naming the line), and `settings_text` unchanged.
- **The hook, with a planted placer:** called once for each worker with that worker's mask, after its start; not
  called at one worker or with no `places`; a placer that returns a reason or raises is said and the phase's
  results are the same as without it; the mechanism's existing tests unchanged and passing.
- **The jobs:** the line printed for each case; the job's output otherwise and every file byte for byte the same
  with `spread = auto` and `spread = off` (on a PC with one group both are unplaced; the test plants a two-group
  layout and a recording placer).
- **On Windows only (skipped elsewhere, and a skip there is expected):** real workers started with real masks; each
  worker's task reports its own process's affinity mask, which must be the mask it was given; a mask outside the
  job's own is refused by Windows and said, and the worker still works.

## 8. The order of work, and the proof

1. **This paper:** the reviewer's discussion; corrections; the owner's ratification of the design.
2. **TASK_T040, a probe on the owner's PC** (a minute; read-only; no data of the project): it prints the layout as
   the parser will see it (logical processors, cores, cache groups, processor groups, the job's own mask) and the
   raw buffer in hexadecimal, which becomes the test fixture. It confirms or corrects section 2.4's expected layout
   before anything is built on it. It needs the owner's GO, like any run.
3. **The build**, one slice: the module, the hook, the two jobs, the settings, the example file, the tests, the
   manual's words. The reviewer reads it.
4. **The Windows gate of `work_pool.py` again** (the form of TASK_T033 and TASK_T034: the suite on Windows, the
   mechanism's tests repeated, the Windows-only placement tests not skipped).
5. **The real-data proof at 8 workers, spread** (the form of TASK_T035 to T037, its gate program reused): a scratch
   tree seeded from DEV's stored results; the rebuild at `workers = 8`, `spread = auto`; the science comparison
   (`RESULT: SAME`); the reports comparison; `ALL --workbooks`; the suite. **This also qualifies 8 workers for the
   science**, which C05 (at 4) did not. The owner watches the temperatures of both chiplets (T037-O01's rules).
6. **A measured pair, for the owner's information:** the reports' run at 8 workers with `spread = off` and with
   `spread = auto`: elapsed time, memory, and the two chiplets' temperatures as he reads them. No pass mark: if
   spreading is slower or no cooler on his PC, `spread = off` is one line.
7. **TASK_T038** (the launchers, his own Ctrl+C, a workbook held in Excel, the entry-point and inherited-lock
   proof), on the final code.
8. **The installs**, each on his word: DEV, a trial QA, PROD, with `workers = 8` on the 3900X.

## 9. Decisions and questions

**For the owner (each with my recommendation):**

- **D1. Intel processors with performance and efficiency cores: not placed in this version.** Entry 707 said
  "performance cores first". Looking closer: on those processors every core shares one level-3 cache, so by the
  rule there is one group; there are no chiplets to share heat between, which is this paper's purpose; Windows
  already prefers the performance cores; and no PC of the project has one, so the code could not be tried.
  **Recommended: leave them unplaced now** (the layout line still shows the efficiency classes), and add a rule if
  such a PC ever joins. Alternative: build "performance cores first" now, untried.
- **D2. The job's own process is not placed.** It reads the answers and writes the files, and is busy too; Windows
  puts it where it likes. **Recommended: leave it** (simplest; nothing depends on it). Alternative: give it the
  whole of the least-loaded group.
- **D3. Windows only.** Entry 707 mentioned Linux. Every tree and launcher of the project is on Windows; the cloud
  has two processors and one cache group. **Recommended: Windows only now**; elsewhere the line says "not spread".

**For the reviewer:**

- **Q1.** Is the hook in `work_pool.py` (section 4.2) the least change to the qualified mechanism, and is "said,
  never fatal" (4.4) right for a failure to place? Is anything of S1's gates put in doubt beyond what step 4 of
  section 8 repeats?
- **Q2.** The far-apart order (2.3) assumes that cache groups with neighbouring processor numbers are the likeliest
  to share a chiplet. Is a better rule available from what Windows reports, on Windows 10 and 11 alike?
- **Q3.** Should the job log note the plan (it would be one more varying key), or only the console line?
- **Q4.** A worker's mask is its whole group, both threads of each core. Numerical libraries inside a worker may
  start threads of their own; they stay inside the group. Is there a reason to cap them, or to measure first
  (section 8, step 6)?
- **Q5.** Is section 8's proof enough, and in the right order, for `work_pool.py` to be relied on again and for 8
  workers to be used in the real trees?

## 10. Not in this paper

Changing the PC's settings (its fixed clock, its cooling, its power plan): the owner's. Ending or throttling a job
for heat: no program of the project reads a temperature. More than 64 logical processors, other operating systems,
performance and efficiency cores: left unplaced. The number of workers: `workers` is unchanged.
