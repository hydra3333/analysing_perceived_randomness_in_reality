"""The worker-spreading investigation program: one standalone probe, outside the project.

What this file is for
    The project's jobs run their calculations in worker processes. On the owner's Ryzen 9 3900X, running a job's
    reports at 8 workers made one of the processor's two compute dies (CCDs) much hotter than the other (TASK_T039:
    CCD #0 reached 88.3 C while CCD #1 stayed near 52 C, as the owner read them). Where Windows actually ran the
    workers was not measured. Before any change to the project, the owner and both AIs agreed to investigate with
    this one small program (exchange/Worker_Spreading_Joint_Discussion_v0_1_20261205.md: Claude's turn 6 C6-01, the
    reviewer's clarifications C7-01 to C7-06, and the reviewer's findings on v0.1, R8-B01 to B06 and R8-C01 to C05;
    decision log entries 707 to 720). It:
      - reads how the processor is laid out, as Windows reports it, and prints it with the raw bytes;
      - plans, for every worker count, which part of the processor each worker would be allowed to run on;
      - starts worker processes of its own (never the project's), places them as planned (or not, as asked),
        proves where they were placed and that each is the process it was meant to be, gives them a fixed,
        invented calculation, proves again at the end where they were, and records it all;
      - compares two complete, passed runs.
    It imports nothing of the project, reads none of its data or settings, installs nothing, changes no setting of
    the PC, and writes only its one JSON record, by a plain file name, in the working folder (which the reviewed
    commands make a scratch folder). It is NOT the eventual project code: whatever is learnt here is designed into
    the project separately, reviewed and qualified again.

    WRITTEN ON OPUS (the Fable allowance had run out): by the owner's direction the reviewer reads it with extra care.
    v0.2 corrects v0.1 for the reviewer's R8-B01 to B06 and R8-C01 to C05; v0.3 corrects v0.2 for R10-B01, B02 and
    C01 (the ending always runs and survives failed reporting; a short grace and collective force after the owner's
    Ctrl+C; grounds for force recorded; identity faults never counted as proved gone; small guards). v0.4 adds one
    spread mode, `core` (one worker per physical core: Claude's turn 23, the reviewer's turns 22 and 24, decision log
    entries 735 to 739); `off` and `auto` are unchanged, proved against v0.3's own plans (the tests' case
    `plan_regression`). `core` is an interim mode of this probe only: if it proves itself, the production design's
    `spread = auto` will mean it (owner, entry 737).

How it is run (always with the PC's approved interpreter, -I -B, from a scratch folder; one command a GO; never
chained)
    worker_spreading_probe.py topology --out NAME.json
        P: read only. No worker is started and no numerical library is imported. Prints the layout, the
        program's own and the system's allowed processors, the versions, a plan for every worker count from 1 to
        the cap (and the cap plus one refused), and the raw buffer (the parser's fixture).
    worker_spreading_probe.py run --workers N --spread off|auto|core --tasks T --ceiling SECONDS --task-limit SECONDS
                                  --out NAME.json [--label TEXT]
        S, A, B and C: N worker processes; with "auto" each is placed on a whole cache group (CCX) when the processor
        allows it, with "core" on one physical core of its own (2. below), with "off" never.
        Tasks 0 to T-1, the same calculation whatever N, the placement or the PC. A short run (a few tasks, a short
        ceiling) is the smoke run S; A (off) and B (auto) are the same command with the same agreed T, sized from S
        for about 3 minutes each at 8 workers on the 3900X (the owner, entry 719; the ceiling is set after S).
    worker_spreading_probe.py compare FIRST.json SECOND.json
        SAME only for two complete, passed runs of this same program and the same task set.
    worker_spreading_probe.py selftest
        The pure logic, offline (the parser on built and damaged buffers, the planner on every count of several
        layouts, the placement and final verdicts, the task's known answers).
    The lifecycle (failure, stop, ceiling, ending) is proved offline by worker_spreading_probe_tests.py beside this
    file, which plants faults by replacing functions of this module in its own processes; this file has no fault
    hook of any kind.
    Exit codes: 0 COMPLETE (every check passed and the record was written); 1 DIFFERENT (compare) or a self-test
    failure or partial self-test; 2 REFUSED (the arguments, the PC or the layout; no worker was started);
    3 FAILED (a check failed, a worker failed, the program itself failed, or the record could not be written);
    4 STOPPED by the owner (Ctrl+C); 5 INCOMPLETE (the ceiling came before the last task); 6 UNPROVED END (a
    worker could not be proved gone: the program leaves at once without waiting for it, so that the owner sees
    this; look in Task Manager before anything else runs). The worst outcome is the one reported.

How it works

  1. The layout. Windows' GetLogicalProcessorInformationEx(RelationAll) returns a buffer of variable-length
     records, each [Relationship (4 bytes), Size (4 bytes), body]. The program walks them by their own Size,
     checking every length against the buffer (and the length Windows returned against the space given), and
     keeps:
       - each core (Relationship 0): its logical processors (two on a core with simultaneous multithreading, SMT)
         and its efficiency class;
       - each level-3 cache (Relationship 2, Level 3): the logical processors that share it, a "cache group";
       - the processor groups (Relationship 4): more than one active group means more than 64 logical
         processors, which this program (and the eventual design) leaves alone;
       - each package (Relationship 3), die (Relationship 5) and module (Relationship 7);
       - NUMA nodes (Relationship 1) are counted only.
     Microsoft's enumeration: Core 0, NumaNode 1, Cache 2, Package 3, Group 4, Die 5, NumaNodeEx 6 (a request
     only), Module 7, SharedComputeUnit 8, RelationAll 0xFFFF. The byte offsets used, for 64-bit Windows (from
     Microsoft's structure pages for PROCESSOR_RELATIONSHIP, CACHE_RELATIONSHIP, GROUP_RELATIONSHIP,
     PROCESSOR_GROUP_INFO and GROUP_AFFINITY):
       record:   Relationship +0 (4), Size +4 (4), body +8
       core, package, die, module body: Flags +0 (1), EfficiencyClass +1 (1), GroupCount +22 (2),
                 GroupMask[GroupCount] from +24, each GROUP_AFFINITY 16 bytes: Mask +0 (8), Group +8 (2)
       cache body: Level +0 (1), Type +8 (4), GroupCount +30 (2), GroupMask[...] from +32. Microsoft's page names
                 GroupCount without describing it; a GroupCount of 0 (bytes that were Reserved in older layouts)
                 is read as one mask and reported, to be confirmed by the PCs' own buffers
       group body: ActiveGroupCount +2 (2), GroupInfo[] from +24, each 48 bytes: ActiveProcessorCount +1 (1),
                 ActiveProcessorMask +40 (8)
     A record of a kind not listed is passed over if its Size is sound. The layout is trusted only if: one active
     group, its mask non-zero and of as many processors as the group says; the cores, the level-3 caches and the
     packages each cover the group without overlapping; each core lies within one level-3 cache; dies, if any, also
     cover the group without overlapping and each level-3 cache lies within one die; and the system's allowed
     processors (GetProcessAffinityMask) are exactly the group's, and this program's own are a non-empty part of
     them (Windows can return 0 for a process across several groups). Otherwise the layout is untrusted: topology
     still prints and records it (a useful diagnosis), but it is not a pass, and run refuses to start.

  2. The plan. Only the logical processors this program may use count (its own allowed mask, normally all of
     them). Each level-3 cache group (restricted to those) is a "domain". Nothing is placed (every worker may run
     anywhere it could before) when: spread is off; there is one worker; the system is not 64-bit Windows; there
     are fewer than two domains; or the cores differ in efficiency class (Intel processors with performance and
     efficiency cores: decision D1, left unplaced). Otherwise the workers are dealt over the domains one at a time:
       - first up to each domain's count of physical cores, then up to its count of logical processors; this is
         nominal capacity (a mask does not reserve a core), so that no domain is given a second thread's worth of
         workers while another still has a core's worth free;
       - each worker goes to the die with the fewest workers so far among the dies that still have room, then to
         that die's domain with the fewest workers so far; ties go to the lower number. The dies are Windows' own
         die records when they are credible (two or more, each holding whole domains); otherwise each domain is
         treated as its own die and ties are broken in the "far-apart" order (the domain numbers with their binary
         digits reversed, which separates neighbours), and the split by die is then said to be UNVERIFIED unless
         every domain has the same count.
     Each worker's allowed processors (its affinity mask) are all those of its domain that this program may use:
     Windows still decides which of them it runs on. The cap is the project's: the processors this program may
     use, never more than 30.

     The `core` mode (v0.4). Run A and B showed that Windows, left free inside a cache group (and across the chip
     with spread off), often runs two workers on the two logical processors (hyperthreads) of one core while other
     cores of the group are idle, and that each such worker then runs more slowly. `core` places nothing wherever
     `auto` places nothing (so never on a PC with one level-3 cache, such as the i5), and deals the workers to
     the cache groups exactly as `auto` does (the same physical-then-logical capacities, dies, far-apart ties).
     Each worker dealt to a group is then given ONE PHYSICAL CORE of that group: the eligible core (a core record's
     processors that this program may use) with the fewest workers so far and, among those, the lowest mask; the
     worker's mask is that core's eligible processors (both hyperthreads where both are allowed, one where only one
     is). Because the dealing fills every group to its count of eligible cores before any group is given more, no
     core gets a second worker while any eligible core is free; above that (more workers than eligible cores) a
     core takes further workers up to its own count of eligible processors, and the plan line says which cores are
     shared and by how many. A core mask keeps a worker off the other workers' cores, not off the system's or the
     parent's: Windows still runs anything else wherever it likes.
     The 3900X (P's real layout, no die records): 8 workers get cores 0, 6, 3, 9, 1, 7, 4, 10 (masks 0x03, 0x3000,
     0xC0, 0xC0000, 0x0C, 0xC000, 0x300, 0x300000): two in each cache group, one core of each group free, four on
     each CCD whatever the pairing. 10 workers add cores 2 and 8 (0x30, 0x30000; three in groups 0 and 2): 5 and 5
     by CCD if groups 0 and 1 share a die, as AMD builds it, else 6 and 4 (said UNVERIFIED). 12: one per core.
     13 and more: cores shared, said so.

     Worked example, the Ryzen 9 3900X as AMD builds it. The logical processor numbers below are ILLUSTRATIVE: the
     real numbering is whatever topology prints on the PC. 12 cores, 24 logical processors; two CCDs, each with two
     core complexes (CCX) of three cores sharing one 16 MB level-3 cache, so four domains:
         domain 0 = logical processors 0-5    mask 0x00003F   (CCD 0)
         domain 1 = logical processors 6-11   mask 0x000FC0   (CCD 0)
         domain 2 = logical processors 12-17  mask 0x03F000   (CCD 1)
         domain 3 = logical processors 18-23  mask 0xFC0000   (CCD 1)
     Workers per domain (and per CCD, if the dies are reported, or if domains 0 and 1 share a CCD as AMD builds it):
         workers  2: 1 0 1 0  -> 1 and 1        workers  9: 3 2 2 2 -> 5 and 4
         workers  4: 1 1 1 1  -> 2 and 2        workers 12: 3 3 3 3 -> 6 and 6 (nominally one worker a core)
         workers  6: 2 1 2 1  -> 3 and 3        workers 13: 4 3 3 3 -> 7 and 6 (nominal SMT capacity begins)
         workers  8: 2 2 2 2  -> 4 and 4        workers 24: 6 6 6 6 -> 12 and 12 (the cap)
     At 8, 9, 12 and 13 the totals by CCD are the same whichever two domains share a CCD; at 2, 6 and 10 they are
     not, which is why those say UNVERIFIED without die records. With 8 workers each domain has two workers and
     three cores: whether the two run on separate cores is Windows' choice, which the samples (5. below) observe
     without proving. The owner's Core i5-4670: four cores, one level-3 cache, one domain: nothing is placed.

  3. Placing a worker (run). In this order:
       a. each worker is registered with the parent BEFORE it is started; once started, it ignores Ctrl+C (the
          parent alone acts on it), notes the four thread variables (OMP_NUM_THREADS, OPENBLAS_NUM_THREADS,
          MKL_NUM_THREADS, NUMEXPR_NUM_THREADS) as it found them, sets them to 1 as the project does, and reports
          its own process ID, its own allowed processors, the variables as found and as now effective, whether
          NumPy was already loaded, and the numerical libraries threadpoolctl sees (none yet, normally); it
          imports nothing numerical yet;
       b. the parent requires that the process ID of the handle it owns (GetProcessId on the worker's
          multiprocessing sentinel: on Windows the process handle CreateProcess returned, which Microsoft's
          "Process Security and Access Rights" page says has PROCESS_ALL_ACCESS), the ID multiprocessing recorded,
          and the ID the worker reported are one and the same. If not, the run is FAILED: nothing is placed by any
          other means, and that worker is never ended by force (its identity is not proved);
       c. immediately before setting, the parent reads its own allowed processors and the worker's (through the
          handle), requires the worker's to equal what the worker reported, and requires the planned mask to lie
          within both; it then sets the plan on the handle (SetProcessAffinityMask) and reads it back. With spread
          off, or a plan that places nothing, the parent makes no set call: it reads the worker's mask through the
          handle and requires it to equal what the worker reported;
       d. the worker, told to go on, reads its own allowed processors, imports NumPy, reads them again, and
          reports them with threadpoolctl's description of the loaded numerical libraries (read only; UNKNOWN if
          threadpoolctl is not installed; "no recognised pool" is not proof of no threading);
       e. a worker is VERIFIED (placed) or NOT PLACED (as planned) only if every reading agrees; otherwise it is
          UNVERIFIED, with its reason, and the run is FAILED before any task is given out. NumPy already loaded at a
          worker's start, or a recognised pool of more than one thread, is printed as ATTENTION (for review before
          any loaded run), not hidden.
     The APPLIED section, with the observed masks, is printed and flushed before the first task is given out.

  4. The work. Task t is fixed by t alone: a pure-Python loop, an exact integer matrix product and a chain of
     floating-point products (NumPy), with two known answers checked in the worker against separate pure-Python
     formulas (a sum of squares; the product's total by column and row totals: a partial check). Its result
     bytes (fixed type, shape and byte order) give the task's SHA-256; the run's aggregate SHA-256 is over the task
     digests in task order, so it does not depend on which worker did which task, on the timing, or on any
     process ID. A failed known answer stops the giving out of tasks at once.

  5. Observation and the final proof. Each worker samples the logical processor it is running on
     (GetCurrentProcessorNumberEx: group and number) at the start and end of each task, with the time. These are
     point samples of one thread: they show a placement being kept, not that a core was or was not shared. At the
     end each worker reports its allowed processors again and exits. A run is COMPLETE only if every task was done
     and checked, and every worker sent exactly one final report, its final mask equals the expected one (the plan
     if placed, else what it inherited), it exited with code 0, and none of its samples lies outside its expected
     mask. The CPU time each worker used is recorded as information only: a CPU-to-elapsed ratio near 1 does not
     prove one thread.

  6. Time. --ceiling is a hard bound on the whole run from its start, startup included: every wait uses what is
     left of it. No task is given out once less than --task-limit is left, so the tasks in hand finish by the
     ceiling; a worker holding a task longer than --task-limit has failed. When tasks remain at that point the run
     is INCOMPLETE. The owner's Ctrl+C and the ceiling are checked before every message sent to a worker. Ending
     the workers afterwards has its own bound (a grace, then one collective END_LIMIT), reported as the time beyond
     the ceiling if any. The waits poll every POLL seconds, so a limit can be overrun by up to that much. Messages
     are small and the protocol is bounded, but a Windows pipe send or receive is not itself interruptible: a
     worker that stopped mid-message is the residual risk, met by the bounded waits around every message.

  7. Ending (always, in a finally: a failure to print or report never leaves a worker unattended). The parent
     asks each started worker to stop (a worker whose start raised after its process was launched counts as
     started) and collects every message still waiting, even from a worker that has already exited. It waits a
     grace: STOP_LIMIT (30 s) normally, OWNER_STOP_GRACE (5 s) once the owner has pressed Ctrl+C, before or during
     the ending. Then every worker still alive whose identity was proved is ended by force (Process.terminate, on
     the program's own handle) at once, if there are grounds (RAT-141): the owner stopped the run, a worker failed,
     or the worker itself did not stop within the grace (it has failed). A fault of the program itself (not of a
     worker) gives no grounds: its workers are asked only, unless the owner then stops it. One collective wait of
     END_LIMIT (15 s) follows for all the workers so ended. Each forced worker's record says why. A worker whose
     identity did not match is never forced and is never counted as proved gone: its recorded process may have
     ended, but that it was the worker is not proved. A worker not proved gone makes the run UNPROVED END: the
     record is written, the line said, and the program leaves at once (os._exit) rather than wait forever for that
     worker at Python's exit. Nothing is retried, and nothing runs after a STOP until the owner has reviewed it.

What it must not be assumed to do
    It does not prove that spreading lowers any temperature: the owner reads the temperatures. It does not prove
    anything about the project's own calculations, only about this invented work. A mask allows processors; it does
    not reserve a core. It does not control any temperature and reads none. Its tests of the parser use buffers it
    builds itself: only the PCs' real buffers (topology) can confirm the parser.

What it uses
    The standard library (ctypes for the Windows calls), NumPy in the workers only, threadpoolctl if installed
    (read only). Nothing of the project.

What uses it
    The owner and the local runner, by commands the reviewer has reviewed and the owner has authorised, one at a
    time; worker_spreading_probe_tests.py (offline only).
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import multiprocessing
import multiprocessing.connection
import os
import platform
import signal
import struct
import sys
import time
import traceback
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

PROGRAM_VERSION = 'worker_spreading_probe v0.4 (6 December 2026)'

# The four variables the project sets to 1 before any numerical import (research/__init__.py).
THREAD_VARIABLES = ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS')

# The project's worker cap (infrastructure/shared/settings.py check_workers): the usable processors, never above 30.
CAP_LIMIT = 30

# Exit codes (see the header). The worst outcome is the one reported.
COMPLETE, DIFFERENT, REFUSED, FAILED, STOPPED, INCOMPLETE, UNPROVED_END = 0, 1, 2, 3, 4, 5, 6
OUTCOME_WORDS = {COMPLETE: 'COMPLETE', DIFFERENT: 'DIFFERENT', REFUSED: 'REFUSED', FAILED: 'FAILED',
                 STOPPED: 'STOPPED', INCOMPLETE: 'INCOMPLETE', UNPROVED_END: 'UNPROVED END'}
SEVERITY = {COMPLETE: 0, INCOMPLETE: 1, FAILED: 2, STOPPED: 2, UNPROVED_END: 3}

# Windows' LOGICAL_PROCESSOR_RELATIONSHIP values (Microsoft's enumeration, in its order).
RELATION_CORE, RELATION_NUMA, RELATION_CACHE, RELATION_PACKAGE, RELATION_GROUP = 0, 1, 2, 3, 4
RELATION_DIE, RELATION_NUMA_EX, RELATION_MODULE, RELATION_SHARED_COMPUTE_UNIT = 5, 6, 7, 8
RELATION_ALL = 0xFFFF
RELATION_NAMES = {0: 'core', 1: 'NUMA node', 2: 'cache', 3: 'package', 4: 'group', 5: 'die', 6: 'NUMA node (ex)',
                  7: 'module', 8: 'shared compute unit'}
PROCESSOR_KINDS = (RELATION_CORE, RELATION_PACKAGE, RELATION_DIE, RELATION_MODULE)

# Byte offsets for 64-bit Windows (see the header, "How it works", 1).
RECORD_HEADER = 8                     # Relationship (4) + Size (4)
GROUP_AFFINITY_SIZE = 16              # Mask (8), Group (2), Reserved (6)
PROCESSOR_GROUP_COUNT, PROCESSOR_MASKS = 22, 24
CACHE_GROUP_COUNT, CACHE_MASKS = 30, 32
GROUP_ACTIVE_COUNT, GROUP_INFOS, GROUP_INFO_SIZE = 2, 24, 48
GROUP_INFO_ACTIVE, GROUP_INFO_MASK = 1, 40
ERROR_INSUFFICIENT_BUFFER = 122
MAX_LAYOUT_BUFFER = 1 << 20           # a megabyte: far beyond any single-group PC's layout

# Bounds of a run (seconds unless said). Every wait of the run has one.
CEILING_MAX = 720.0                   # the agreed hard ceiling of a loaded run (12 minutes)
TASK_LIMIT_MAX = 60.0                 # the longest a task may be allowed
TASKS_MAX = 50_000                    # the most tasks a run may be given
START_LIMIT = 60.0                    # a worker's first report after it is started (within the ceiling)
IMPORT_LIMIT = 120.0                  # a worker's report after its numerical import (within the ceiling)
STOP_LIMIT = 30.0                     # the grace for the workers' last reports and ends after they are asked to stop
OWNER_STOP_GRACE = 5.0                # the grace once the owner has pressed Ctrl+C (tasks take about a second)
END_LIMIT = 15.0                      # one collective wait for every worker ended through its handle
POLL = 0.25                           # how long the parent waits at a time, so that it sees Ctrl+C promptly

# The invented work (fixed: changing any of these changes every digest).
PY_STEPS = 1_200_000                  # the pure-Python loop's length
MATRIX = 160                          # the matrices' size
FLOAT_ROUNDS = 24                     # the floating-point chain's length
LCG_MODULUS = (1 << 61) - 1           # a Mersenne prime
LCG_MULTIPLIER = 437799614237992725 % LCG_MODULUS
LCG_INCREMENT = 1442695040888963407 % LCG_MODULUS
WORK = {'py_steps': PY_STEPS, 'matrix': MATRIX, 'float_rounds': FLOAT_ROUNDS}


def say(text: str = '') -> None:
    """Print one line and flush it at once (the owner and the runner see each line as it happens). A failure to
    print (a closed or broken output) is passed over: the record keeps everything, and no failure of reporting may
    cut short the ending of the workers."""
    try:
        print(text, flush=True)
    except (OSError, ValueError):
        pass


def bits_of(mask: int) -> list:
    """The logical processor numbers in a mask: [0, 1, 2] for 0b111."""
    return [index for index in range(mask.bit_length()) if mask >> index & 1]


def mask_words(mask) -> str:
    """A mask in hexadecimal with its processors as ranges: '0x00003F (0-5)'; anything else as it is."""
    if not isinstance(mask, int):
        return str(mask)
    numbers, parts, start = bits_of(mask), [], None
    for position, number in enumerate(numbers):
        if start is None:
            start = number
        if position + 1 == len(numbers) or numbers[position + 1] != number + 1:
            parts.append(f'{start}' if start == number else f'{start}-{number}')
            start = None
    return f'0x{mask:06X} ({", ".join(parts) or "none"})'


def lowest(mask: int) -> int:
    """The lowest logical processor number of a mask (for ordering)."""
    return (mask & -mask).bit_length()


# ----------------------------------------------------------------------------------------------------------------
# 1. The layout
# ----------------------------------------------------------------------------------------------------------------

@dataclass
class Layout:
    """What the parser found, and whether it can be trusted.

    cores, caches_l3, dies, modules, packages: lists of masks in processor group 0 (one mask each).
    efficiency: each core's efficiency class, in the order of cores. groups: [(active count, mask)] of the active
    processor groups. records: a count of records by kind. notes: things worth saying that are not faults (for
    example a cache record read in its older form). problems: faults; any problem means the layout is untrusted."""
    cores: list = field(default_factory=list)
    efficiency: list = field(default_factory=list)
    caches_l3: list = field(default_factory=list)
    dies: list = field(default_factory=list)
    modules: list = field(default_factory=list)
    packages: list = field(default_factory=list)
    groups: list = field(default_factory=list)
    records: dict = field(default_factory=dict)
    notes: list = field(default_factory=list)
    problems: list = field(default_factory=list)

    def whole(self) -> int:
        """The mask of the one active group (0 if there is not exactly one)."""
        return self.groups[0][1] if len(self.groups) == 1 else 0


def read_group_masks(buffer: bytes, start: int, count: int, end: int, where: str, layout: Layout) -> list:
    """The GROUP_AFFINITY array at buffer[start:], count entries, which must end by end. Returns [(group, mask)];
    a fault is added to layout.problems and [] returned."""
    if count < 1 or start + count * GROUP_AFFINITY_SIZE > end:
        layout.problems.append(f'{where}: {count} group masks do not fit in the record')
        return []
    found = []
    for index in range(count):
        mask, group = struct.unpack_from('<QH', buffer, start + index * GROUP_AFFINITY_SIZE)
        found.append((group, mask))
    return found


def parse_layout(buffer: bytes) -> Layout:
    """Walk the records of a GetLogicalProcessorInformationEx(RelationAll) buffer (64-bit Windows layout) and
    check what they say. Pure: no system call, so the self-test and the review can run it on built buffers."""
    layout = Layout()
    offset, number = 0, 0
    if not buffer:
        layout.problems.append('the buffer is empty')
    while offset < len(buffer):
        where = f'record {number} at byte {offset}'
        if offset + RECORD_HEADER > len(buffer):
            layout.problems.append(f'{where}: {len(buffer) - offset} bytes left, too few for a record header')
            break
        relation, size = struct.unpack_from('<II', buffer, offset)
        if size < RECORD_HEADER or offset + size > len(buffer):
            layout.problems.append(f'{where}: its Size {size} is impossible ({len(buffer) - offset} bytes left)')
            break
        body, end = offset + RECORD_HEADER, offset + size
        name = RELATION_NAMES.get(relation, f'unknown ({relation})')
        layout.records[name] = layout.records.get(name, 0) + 1
        if relation in PROCESSOR_KINDS:
            read_processor_record(buffer, body, end, relation, name, where, layout)
        elif relation == RELATION_CACHE:
            read_cache_record(buffer, body, end, where, layout)
        elif relation == RELATION_GROUP:
            if body + GROUP_INFOS > end:
                layout.problems.append(f'{where}: a group record too short ({size} bytes)')
            else:
                (active,) = struct.unpack_from('<H', buffer, body + GROUP_ACTIVE_COUNT)
                if body + GROUP_INFOS + active * GROUP_INFO_SIZE > end:
                    layout.problems.append(f'{where}: {active} group entries do not fit in the record')
                else:
                    for index in range(active):
                        start = body + GROUP_INFOS + index * GROUP_INFO_SIZE
                        count = buffer[start + GROUP_INFO_ACTIVE]
                        (mask,) = struct.unpack_from('<Q', buffer, start + GROUP_INFO_MASK)
                        layout.groups.append((count, mask))
        offset, number = end, number + 1
    check_layout(layout)
    return layout


def read_processor_record(buffer: bytes, body: int, end: int, relation: int, name: str, where: str,
                          layout: Layout) -> None:
    """A core, package, die or module record (PROCESSOR_RELATIONSHIP)."""
    if body + PROCESSOR_MASKS > end:
        layout.problems.append(f'{where}: a {name} record too short ({end - body + RECORD_HEADER} bytes)')
        return
    flags, efficiency = struct.unpack_from('<BB', buffer, body)
    (count,) = struct.unpack_from('<H', buffer, body + PROCESSOR_GROUP_COUNT)
    masks = read_group_masks(buffer, body + PROCESSOR_MASKS, count, end, where, layout)
    if len(masks) > 1 or any(group != 0 for group, _ in masks):
        layout.problems.append(f'{where}: a {name} outside processor group 0 or in several groups')
        return
    if not masks:
        return
    mask = masks[0][1]
    if relation == RELATION_CORE:
        layout.cores.append(mask)
        layout.efficiency.append(efficiency)
        if bool(flags & 1) != (len(bits_of(mask)) > 1):
            layout.notes.append(f'{where}: core flags {flags} do not match its {len(bits_of(mask))} logical '
                                f'processors')
    elif relation == RELATION_PACKAGE:
        layout.packages.append(mask)
    elif relation == RELATION_DIE:
        layout.dies.append(mask)
    else:
        layout.modules.append(mask)


def read_cache_record(buffer: bytes, body: int, end: int, where: str, layout: Layout) -> None:
    """A cache record (CACHE_RELATIONSHIP); only level 3 is kept."""
    if body + CACHE_MASKS + GROUP_AFFINITY_SIZE > end:
        layout.problems.append(f'{where}: a cache record too short ({end - body + RECORD_HEADER} bytes)')
        return
    level = buffer[body]
    (count,) = struct.unpack_from('<H', buffer, body + CACHE_GROUP_COUNT)
    if count == 0:
        count = 1
        if level == 3:
            layout.notes.append(f'{where}: a level-3 cache record with GroupCount 0 (read as one mask)')
    masks = read_group_masks(buffer, body + CACHE_MASKS, count, end, where, layout)
    if level == 3 and masks:
        if len(masks) != 1 or masks[0][0] != 0:
            layout.problems.append(f'{where}: a level-3 cache outside processor group 0 or in several groups')
        else:
            layout.caches_l3.append(masks[0][1])


def check_covering(kind: str, masks: list, whole: int, layout: Layout) -> None:
    """Add a problem unless masks are non-empty, do not overlap, lie in the group and cover it."""
    seen = 0
    for mask in masks:
        if mask == 0 or mask & seen or mask & ~whole:
            layout.problems.append(f'a {kind} mask {mask_words(mask)} is empty, overlaps another or lies outside '
                                   f'the group')
        seen |= mask
    if seen != whole:
        layout.problems.append(f'the {kind} records cover {mask_words(seen)}, not the group\'s {mask_words(whole)}')


def check_layout(layout: Layout) -> None:
    """Add a problem for every way the records do not make one consistent layout of processor group 0."""
    if len(layout.groups) != 1:
        layout.problems.append(f'{len(layout.groups)} active processor groups (exactly one is needed)')
        return
    count, whole = layout.groups[0]
    if whole == 0 or count != len(bits_of(whole)):
        layout.problems.append(f'the group\'s mask {mask_words(whole)} is empty or does not hold the {count} '
                               f'processors the group says it has')
        return
    check_covering('core', layout.cores, whole, layout)
    check_covering('level-3 cache', layout.caches_l3, whole, layout)
    check_covering('package', layout.packages, whole, layout)
    if layout.dies:
        check_covering('die', layout.dies, whole, layout)
    for core in layout.cores:
        holding = [cache for cache in layout.caches_l3 if core & cache]
        if len(holding) != 1 or core & ~holding[0]:
            layout.problems.append(f'core {mask_words(core)} is not within exactly one level-3 cache')
    for cache in layout.caches_l3:
        if layout.dies and not any(cache & ~die == 0 for die in layout.dies):
            layout.problems.append(f'level-3 cache {mask_words(cache)} is not within one die')


def mask_problems(layout: Layout, process_mask: int, system_mask: int) -> list:
    """The problems with this program's and the system's allowed processors against the layout."""
    problems = []
    if system_mask != layout.whole():
        problems.append(f'the system\'s allowed processors {mask_words(system_mask)} are not the group\'s '
                        f'{mask_words(layout.whole())}')
    if process_mask == 0 or process_mask & ~system_mask:
        problems.append(f'this program\'s allowed processors {mask_words(process_mask)} are empty or not within the '
                        f'system\'s')
    return problems


def describe_layout(layout: Layout) -> list:
    """The layout in lines of text."""
    lines = ['records: ' + ', '.join(f'{name} {count}' for name, count in sorted(layout.records.items()))]
    lines.append(f'processor groups: {len(layout.groups)}' + ''.join(
        f'; group {index}: {count} processors, {mask_words(mask)}'
        for index, (count, mask) in enumerate(layout.groups)))
    smt = sum(1 for core in layout.cores if len(bits_of(core)) > 1)
    lines.append(f'cores: {len(layout.cores)} ({smt} with two or more logical processors); efficiency classes: '
                 f'{sorted(set(layout.efficiency))}')
    for index, core in enumerate(layout.cores):
        lines.append(f'  core {index}: {mask_words(core)}')
    lines.append(f'level-3 caches: {len(layout.caches_l3)}')
    for index, cache in enumerate(sorted(layout.caches_l3, key=lowest)):
        cores = sum(1 for core in layout.cores if core & cache)
        lines.append(f'  cache {index}: {mask_words(cache)}; {cores} cores')
    lines.append(f'dies: {len(layout.dies)}' + ('' if layout.dies else ' (Windows reported no die records)'))
    for index, die in enumerate(sorted(layout.dies, key=lowest)):
        lines.append(f'  die {index}: {mask_words(die)}')
    lines.append(f'modules: {len(layout.modules)}; packages: {len(layout.packages)}')
    lines += [f'note: {note}' for note in layout.notes]
    lines += [f'PROBLEM: {problem}' for problem in layout.problems]
    return lines


# ----------------------------------------------------------------------------------------------------------------
# 2. The plan
# ----------------------------------------------------------------------------------------------------------------

@dataclass
class Plan:
    """A plan for a worker count. placed: whether any worker is given a mask. masks: each worker's mask (None for
    every worker when nothing is placed). domains: the domains' masks; counts: workers per domain; die_counts:
    workers per credible die (or None); words: one line saying it."""
    workers: int
    placed: bool
    masks: list
    domains: list
    counts: list
    die_counts: list | None
    words: str


def assign_cores(layout: Layout, usable: int, domains: list, dealt: list) -> tuple | None:
    """The `core` mode's step after the dealing (see the header, "How it works", 2): for each worker, in the order
    dealt, the eligible core of its domain with the fewest workers so far (ties: the lowest mask) that still has an
    eligible logical processor to spare. Returns (masks, core numbers, workers per core mask), or None if a domain
    ran out (which the dealing's capacities rule out for a trusted layout)."""
    eligible = [[core & usable for core in layout.cores if core & usable and core & usable & ~domain == 0]
                for domain in domains]
    number_of = {core & usable: position for position, core in enumerate(layout.cores) if core & usable}
    taken, masks, numbers = {}, [], []
    for index in dealt:
        free = [core for core in eligible[index] if taken.get(core, 0) < len(bits_of(core))]
        if not free:
            return None
        choice = min(free, key=lambda core: (taken.get(core, 0), core))
        taken[choice] = taken.get(choice, 0) + 1
        masks.append(choice)
        numbers.append(number_of[choice])
    return masks, numbers, taken


def far_apart_order(count: int) -> list:
    """The domain numbers 0..count-1 in the far-apart order: each number's binary digits reversed, in rising
    order of that reversal. 2 -> [0, 1]; 3 -> [0, 2, 1]; 4 -> [0, 2, 1, 3]; 8 -> [0, 4, 2, 6, 1, 5, 3, 7].
    Neighbouring numbers (the likeliest to share a die when Windows does not say) are separated."""
    width = max(1, (count - 1).bit_length())
    reversed_numbers = sorted(range(2 ** width), key=lambda number: int(format(number, f'0{width}b')[::-1], 2))
    return [number for number in reversed_numbers if number < count]


def worker_cap(usable: int) -> int:
    """The project's cap: the processors this program may use, never above 30."""
    return min(len(bits_of(usable)), CAP_LIMIT)


def not_placed(workers: int, why: str) -> Plan:
    """A plan that places nothing."""
    return Plan(workers, False, [None] * workers, [], [], None, f'workers {workers}: not placed: {why}')


def make_plan(layout: Layout | None, usable: int, workers: int, spread: str, windows64: bool) -> Plan:
    """The plan for this many workers (see the header, "How it works", 2). The count must already be valid."""
    if spread == 'off':
        return not_placed(workers, 'spread is off')
    if workers < 2:
        return not_placed(workers, 'one worker (the project runs it without worker processes)')
    if not windows64:
        return not_placed(workers, 'not 64-bit Windows')
    if layout is None or layout.problems:
        return not_placed(workers, 'the layout could not be read or is not consistent')
    if len(set(layout.efficiency)) > 1:
        return not_placed(workers, 'cores of more than one efficiency class (decision D1: left unplaced)')
    domains = sorted((cache & usable for cache in layout.caches_l3 if cache & usable), key=lowest)
    if len(domains) < 2:
        return not_placed(workers, f'{len(domains)} cache group with processors this program may use')
    physical = [sum(1 for core in layout.cores if core & domain) for domain in domains]
    logical = [len(bits_of(domain)) for domain in domains]
    dies = sorted((die for die in layout.dies if die & usable), key=lowest)
    die_of = [next((index for index, die in enumerate(dies) if domain & ~die == 0), None) for domain in domains]
    credible = len(dies) >= 2 and None not in die_of
    rank = {domain: position for position, domain in enumerate(far_apart_order(len(domains)))}
    if not credible:
        die_of = list(range(len(domains)))
    counts, dealt = [0] * len(domains), []
    for capacity in (physical, logical):
        while len(dealt) < workers:
            open_domains = [index for index in range(len(domains)) if counts[index] < capacity[index]]
            if not open_domains:
                break
            die_load = {}
            for index in range(len(domains)):
                die_load[die_of[index]] = die_load.get(die_of[index], 0) + counts[index]
            open_dies = sorted({die_of[index] for index in open_domains},
                               key=lambda die: (die_load[die], min(rank[index] for index in open_domains
                                                                  if die_of[index] == die)))
            choice = min((index for index in open_domains if die_of[index] == open_dies[0]),
                         key=lambda index: (counts[index], rank[index]))
            counts[choice] += 1
            dealt.append(choice)
    if len(dealt) != workers:
        return not_placed(workers, 'the cache groups cannot hold this many workers')
    masks = [domains[index] for index in dealt]
    if credible:
        die_counts = [sum(counts[index] for index in range(len(domains)) if die_of[index] == number)
                      for number in range(len(dies))]
        split = 'by die (Windows\' die records): ' + ' and '.join(str(count) for count in die_counts)
    else:
        die_counts = None
        split = ('by die: no credible die records; every cache group has the same count' if len(set(counts)) == 1
                 else 'by die: no credible die records; the split by die is UNVERIFIED')
    words = f'workers {workers}: per cache group {" ".join(str(count) for count in counts)}; {split}'
    if spread == 'core':
        assigned = assign_cores(layout, usable, domains, dealt)
        if assigned is None:
            return not_placed(workers, 'the cores cannot hold this many workers')
        masks, numbers, taken = assigned
        shared = sorted((number, taken[mask]) for mask, number in zip(masks, numbers) if taken[mask] > 1)
        shared = sorted(set(shared))
        sharing = ('; above physical capacity, shared: ' + ', '.join(f'core {number} by {count}'
                                                                     for number, count in shared)) if shared else ''
        words = (f'workers {workers}: one per physical core; cores {" ".join(str(number) for number in numbers)}'
                 f'{sharing}; per cache group {" ".join(str(count) for count in counts)}; {split}')
    return Plan(workers, True, masks, domains, counts, die_counts, words)


# ----------------------------------------------------------------------------------------------------------------
# The Windows calls (ctypes; nothing here runs on another system)
# ----------------------------------------------------------------------------------------------------------------

class Windows:
    """The few Windows calls the program makes, with their argument and result types declared."""

    def __init__(self) -> None:
        import ctypes
        from ctypes import wintypes
        self.ctypes, self.wintypes = ctypes, wintypes
        kernel = ctypes.WinDLL('kernel32', use_last_error=True)
        self.kernel = kernel
        kernel.GetLogicalProcessorInformationEx.argtypes = [wintypes.DWORD, ctypes.c_void_p,
                                                            ctypes.POINTER(wintypes.DWORD)]
        kernel.GetLogicalProcessorInformationEx.restype = wintypes.BOOL
        kernel.GetCurrentProcess.argtypes = []
        kernel.GetCurrentProcess.restype = wintypes.HANDLE
        kernel.GetProcessAffinityMask.argtypes = [wintypes.HANDLE, ctypes.POINTER(ctypes.c_size_t),
                                                  ctypes.POINTER(ctypes.c_size_t)]
        kernel.GetProcessAffinityMask.restype = wintypes.BOOL
        kernel.SetProcessAffinityMask.argtypes = [wintypes.HANDLE, ctypes.c_size_t]
        kernel.SetProcessAffinityMask.restype = wintypes.BOOL
        kernel.GetProcessId.argtypes = [wintypes.HANDLE]
        kernel.GetProcessId.restype = wintypes.DWORD

        class ProcessorNumber(ctypes.Structure):
            """PROCESSOR_NUMBER: Group (2), Number (1), Reserved (1)."""
            _fields_ = [('Group', wintypes.WORD), ('Number', ctypes.c_ubyte), ('Reserved', ctypes.c_ubyte)]
        self.ProcessorNumber = ProcessorNumber
        kernel.GetCurrentProcessorNumberEx.argtypes = [ctypes.POINTER(ProcessorNumber)]
        kernel.GetCurrentProcessorNumberEx.restype = None

    def layout_buffer(self) -> bytes:
        """The raw RelationAll buffer. Raises OSError with Windows' error number if it cannot be read, or if the
        length Windows returns is not within the space given."""
        length = self.wintypes.DWORD(0)
        for _ in range(3):                                    # the size can grow between calls; a few tries only
            given = length.value
            if given > MAX_LAYOUT_BUFFER:
                raise OSError(0, f'GetLogicalProcessorInformationEx asks for {given} bytes (more than '
                                 f'{MAX_LAYOUT_BUFFER})')
            buffer = self.ctypes.create_string_buffer(max(given, 1))
            if self.kernel.GetLogicalProcessorInformationEx(RELATION_ALL, buffer, self.ctypes.byref(length)):
                if not 0 < length.value <= max(given, 1):
                    raise OSError(0, f'GetLogicalProcessorInformationEx returned {length.value} bytes in a buffer '
                                     f'of {max(given, 1)}')
                return buffer.raw[:length.value]
            error = self.ctypes.get_last_error()
            if error != ERROR_INSUFFICIENT_BUFFER:
                raise OSError(error, f'GetLogicalProcessorInformationEx failed (error {error})')
        raise OSError(ERROR_INSUFFICIENT_BUFFER, 'GetLogicalProcessorInformationEx: the buffer size kept changing')

    def masks(self, handle) -> tuple:
        """(process mask, system mask) of a process handle; raises OSError with the error number."""
        process, system = self.ctypes.c_size_t(0), self.ctypes.c_size_t(0)
        if not self.kernel.GetProcessAffinityMask(handle, self.ctypes.byref(process), self.ctypes.byref(system)):
            error = self.ctypes.get_last_error()
            raise OSError(error, f'GetProcessAffinityMask failed (error {error})')
        return process.value, system.value

    def own_masks(self) -> tuple:
        """(process mask, system mask) of this process."""
        return self.masks(self.kernel.GetCurrentProcess())

    def set_mask(self, handle, mask: int) -> int:
        """Set a process's mask through a handle. Returns 0 if Windows accepted it, else its error number.
        SetProcessAffinityMask needs PROCESS_SET_INFORMATION on the handle, and a mask within the system's. The
        handle used is the one CreateProcess returned to multiprocessing (the worker's sentinel), which Microsoft's
        "Process Security and Access Rights" page says has PROCESS_ALL_ACCESS; the mask is checked first against
        the parent's and the worker's current masks (place)."""
        if self.kernel.SetProcessAffinityMask(handle, mask):
            return 0
        return self.ctypes.get_last_error() or -1

    def process_id(self, handle) -> int:
        """The process ID of a handle (0 if Windows refuses)."""
        return self.kernel.GetProcessId(handle)

    def where(self) -> tuple:
        """(group, logical processor) the calling thread is running on now."""
        number = self.ProcessorNumber()
        self.kernel.GetCurrentProcessorNumberEx(self.ctypes.byref(number))
        return number.Group, number.Number


def windows_or_none():
    """The Windows calls, or None on another system or a 32-bit Python (whose layout this program does not read)."""
    if sys.platform != 'win32' or struct.calcsize('P') != 8:
        return None
    return Windows()


def own_mask_anywhere(windows) -> int | None:
    """This process's allowed logical processors as a mask: Windows' if available, else the Linux call (used by the
    offline tests only), else None."""
    if windows is not None:
        return windows.own_masks()[0]
    if hasattr(os, 'sched_getaffinity'):
        return sum(1 << number for number in os.sched_getaffinity(0))
    return None


# ----------------------------------------------------------------------------------------------------------------
# 4. The work
# ----------------------------------------------------------------------------------------------------------------

def known_square_sum(count: int) -> int:
    """1*1 + 2*2 + ... + count*count, by the closed formula."""
    return count * (count + 1) * (2 * count + 1) // 6


def pattern_a(task: int, row: int, column: int) -> int:
    """The integer in row, column of task's first matrix (0 to 9)."""
    return (row * 31 + column * 17 + task) % 10


def pattern_b(task: int, row: int, column: int) -> int:
    """The integer in row, column of task's second matrix (0 to 9)."""
    return (row * 7 + column * 13 + 3 * task) % 10


def known_product_total(task: int) -> int:
    """The sum of every entry of A @ B for task, by a separate pure-Python route: the sum over k of (column k's
    total of A) times (row k's total of B). Exact."""
    return sum(sum(pattern_a(task, row, k) for row in range(MATRIX))
               * sum(pattern_b(task, k, column) for column in range(MATRIX)) for k in range(MATRIX))


def do_task(task: int, numpy) -> dict:
    """Task t of the invented work. Returns its digest and whether its two known-answer checks held."""
    value, total = task + 1, 0
    for step in range(PY_STEPS):
        value = (LCG_MULTIPLIER * value + LCG_INCREMENT) % LCG_MODULUS
        total = (total + value * (step + 1)) % LCG_MODULUS
    squares = sum(number * number for number in range(1, 2001))
    rows, columns = numpy.indices((MATRIX, MATRIX))
    first = ((rows * 31 + columns * 17 + task) % 10).astype('<f8')
    second = ((rows * 7 + columns * 13 + 3 * task) % 10).astype('<f8')
    product = first @ second                                  # exact: every entry is an integer below 2**53
    chain = (first + 0.1) / 7.0
    for _ in range(FLOAT_ROUNDS):
        chain = numpy.tanh(chain @ first / MATRIX)            # rounding depends on the order of the sums
    digest = hashlib.sha256()
    digest.update(struct.pack('<QQ', task, total))
    digest.update(numpy.ascontiguousarray(product, dtype='<f8').tobytes())
    digest.update(numpy.ascontiguousarray(chain, dtype='<f8').tobytes())
    known = (squares == known_square_sum(2000)
             and float(product.sum()).is_integer()
             and int(float(product.sum())) == known_product_total(task))
    return {'digest': digest.hexdigest(), 'known': known}


def aggregate(digests: dict) -> str:
    """The run's SHA-256 over every task's digest in task order (independent of workers, timing and IDs)."""
    whole = hashlib.sha256()
    for task in sorted(digests):
        whole.update(struct.pack('<Q', task))
        whole.update(bytes.fromhex(digests[task]))
    return whole.hexdigest()


# ----------------------------------------------------------------------------------------------------------------
# The worker
# ----------------------------------------------------------------------------------------------------------------

def thread_libraries() -> object:
    """threadpoolctl's description of the loaded numerical libraries (read only), or 'UNKNOWN (...)'."""
    try:
        import threadpoolctl
    except ImportError:
        return 'UNKNOWN (threadpoolctl is not installed)'
    try:
        return [{key: (Path(value).name if key == 'filepath' else value) for key, value in entry.items()
                 if key in ('user_api', 'internal_api', 'num_threads', 'version', 'prefix', 'filepath')}
                for entry in threadpoolctl.threadpool_info()]
    except Exception as fault:                                # noqa: BLE001  (reported, never hidden)
        return f'UNKNOWN (threadpool_info failed: {type(fault).__name__})'


def worker_main(pipe, index: int) -> None:
    """One worker: report, wait to be placed, import NumPy, report, then do tasks until told to stop."""
    signal.signal(signal.SIGINT, signal.SIG_IGN)              # only the parent acts on the owner's Ctrl+C
    numpy_at_entry = 'numpy' in sys.modules
    found = {name: os.environ.get(name) for name in THREAD_VARIABLES}
    for name in THREAD_VARIABLES:
        os.environ[name] = '1'
    effective = {name: os.environ.get(name) for name in THREAD_VARIABLES}
    windows = windows_or_none()
    pipe.send(('ready', {'pid': os.getpid(), 'mask': own_mask_anywhere(windows), 'variables_found': found,
                         'variables_effective': effective, 'numpy_at_entry': numpy_at_entry,
                         'libraries_before_import': thread_libraries()}))
    if pipe.recv()[0] != 'go':
        return
    before_import = own_mask_anywhere(windows)
    import numpy
    after_import = own_mask_anywhere(windows)
    pipe.send(('applied', {'mask_before_import': before_import, 'mask_after_import': after_import,
                           'numpy': numpy.__version__, 'libraries': thread_libraries()}))
    cpu_start = time.process_time()
    while True:
        message = pipe.recv()
        if message[0] != 'task':
            pipe.send(('final', {'mask_after_work': own_mask_anywhere(windows), 'libraries': thread_libraries(),
                                 'cpu_seconds': time.process_time() - cpu_start}))
            return
        task = message[1]['task']
        started, cpu = time.monotonic(), time.process_time()
        where_start = windows.where() if windows else None
        result = do_task(task, numpy)
        where_end = windows.where() if windows else None
        result.update({'task': task, 'wall': time.monotonic() - started, 'cpu': time.process_time() - cpu,
                       'samples': [[started, where_start], [time.monotonic(), where_end]]})
        pipe.send(('result', result))


# ----------------------------------------------------------------------------------------------------------------
# The run: its faults, its workers, and its ending
# ----------------------------------------------------------------------------------------------------------------

class OwnerStopped(Exception):
    """The owner pressed Ctrl+C."""


class CeilingReached(Exception):
    """The run's ceiling came while the run was still starting or waiting."""


class WorkerFault(Exception):
    """A worker failed (ended, sent something unexpected, or held a task or a message too long). Workers whose
    identity was proved may be ended by force after the stop wait."""


class IdentityFault(Exception):
    """A worker's three process IDs differ: that worker is never ended by force (its identity is not proved)."""

    def __init__(self, index: int, words: str) -> None:
        super().__init__(words)
        self.index = index


class RunFault(Exception):
    """The run cannot go on, though no worker failed (a placement not verified, a known answer wrong)."""


class OwnerStop:
    """Notes the owner's Ctrl+C. The handler only sets a flag: the parent says it and acts on it in its own time."""

    def __init__(self) -> None:
        self.asked = False
        self.said = False
        self.previous = signal.signal(signal.SIGINT, self.note)

    def note(self, *_) -> None:
        """The signal handler: a flag, nothing else."""
        self.asked = True

    def check(self, deadline: float | None = None) -> None:
        """Raise OwnerStopped if the owner has asked, or CeilingReached if the deadline has passed."""
        if self.asked:
            if not self.said:
                self.said = True
                say('Ctrl+C: the owner has asked the run to stop; no more tasks will be given out.')
            raise OwnerStopped('the owner stopped the run')
        if deadline is not None and time.monotonic() >= deadline:
            raise CeilingReached('the ceiling came before the run had started its work')

    def restore(self) -> None:
        """Put the previous handler back."""
        signal.signal(signal.SIGINT, self.previous)


@dataclass
class Worker:
    """A worker as the parent sees it."""
    index: int
    process: object
    pipe: object
    started: bool = False
    identity_proved: bool = False
    report: dict = field(default_factory=dict)
    finals: list = field(default_factory=list)
    task: int | None = None
    task_since: float = 0.0
    done: int = 0
    status: str = ''
    forced: bool = False
    forced_because: str = ''
    identity_fault: bool = False


def message_of(worker: Worker):
    """The worker's next message, or WorkerFault if its pipe has closed or the message is malformed."""
    try:
        message = worker.pipe.recv()
    except (EOFError, OSError) as fault:
        worker.process.join(1.0)                              # a moment for the system to report how it ended
        raise WorkerFault(f'worker {worker.index} ended (exit code {worker.process.exitcode}): its pipe closed '
                          f'({type(fault).__name__})') from None
    if not (isinstance(message, tuple) and len(message) == 2 and isinstance(message[0], str)
            and isinstance(message[1], dict)):
        raise WorkerFault(f'worker {worker.index} sent a malformed message')
    return message


def send(worker: Worker, kind: str, body: dict) -> None:
    """Send a worker a message; a pipe that cannot take it means the worker has failed (WorkerFault)."""
    try:
        worker.pipe.send((kind, body))
    except (OSError, ValueError) as fault:
        worker.process.join(1.0)
        raise WorkerFault(f'worker {worker.index} could not be sent {kind!r} (exit code {worker.process.exitcode}; '
                          f'{type(fault).__name__})') from None


def receive(worker: Worker, expected: str, limit: float, owner: OwnerStop, deadline: float) -> dict:
    """The worker's next message, which must be of the kind expected, within limit seconds and before the
    deadline. Raises OwnerStopped, CeilingReached or WorkerFault otherwise."""
    end = min(time.monotonic() + limit, deadline)
    while True:
        owner.check()
        now = time.monotonic()
        if now >= end:
            if now >= deadline:
                raise CeilingReached(f'the ceiling came while waiting for worker {worker.index}\'s {expected!r}')
            raise WorkerFault(f'worker {worker.index} sent no {expected!r} within {limit:.0f} s')
        ready = multiprocessing.connection.wait([worker.pipe, worker.process.sentinel], timeout=min(POLL, end - now))
        if worker.pipe in ready:
            kind, body = message_of(worker)
            if kind != expected:
                raise WorkerFault(f'worker {worker.index} sent {kind!r}, not {expected!r}')
            return body
        if worker.process.sentinel in ready:
            worker.process.join(1.0)
            raise WorkerFault(f'worker {worker.index} ended (exit code {worker.process.exitcode}) before its '
                              f'{expected!r}')


def drain(worker: Worker) -> None:
    """Collect every message waiting from a worker, even one that has already exited: final reports kept, late
    results noted. Never raises."""
    while True:
        try:
            if not worker.pipe.poll(0):
                return
            kind, body = worker.pipe.recv()
        except Exception:                                     # noqa: BLE001  (a closed or broken pipe: nothing more)
            return
        if kind == 'final':
            worker.finals.append(body)
        elif kind == 'result':
            worker.report.setdefault('late_results', []).append(body.get('task') if isinstance(body, dict) else None)


def end_workers(workers: list, owner: OwnerStop, basis: str) -> list:
    """End every started worker (see the header, "How it works", 7). basis says why the run is ending: 'owner stop',
    'worker failure', 'program fault' or 'ordinary' (finished, the ceiling, a placement or known answer not as
    expected, an identity that did not match). Every step is guarded, so that a fault with one worker never leaves
    another unattended. Returns the indices not proved gone."""
    started = [worker for worker in workers if worker.started]
    for worker in started:
        try:
            if worker.process.is_alive():
                worker.pipe.send(('stop', {}))
        except Exception:                                     # noqa: BLE001  (its pipe may be closed: it is ending)
            pass
    begun = time.monotonic()
    while True:
        grace = OWNER_STOP_GRACE if owner.asked else STOP_LIMIT
        left = begun + grace - time.monotonic()
        living = []
        for worker in started:
            drain(worker)
            try:
                if worker.process.is_alive():
                    living.append(worker)
            except Exception:                                 # noqa: BLE001
                living.append(worker)
        if not living or left <= 0:
            break
        try:
            multiprocessing.connection.wait([worker.pipe for worker in living]
                                            + [worker.process.sentinel for worker in living],
                                            timeout=min(POLL, left))
        except Exception:                                     # noqa: BLE001
            time.sleep(min(POLL, left))
    if owner.asked:
        basis = 'owner stop'
    grounds = {'owner stop': 'the owner stopped the run', 'worker failure': 'a worker failed',
               'ordinary': f'it did not stop within {grace:.0f} s (a failed worker)'}.get(basis)
    forced = []
    for worker in started:
        drain(worker)
        try:
            if not worker.process.is_alive():
                continue
            if grounds and worker.identity_proved:
                say(f'worker {worker.index}: still running after {grace:.0f} s; ended through its own handle '
                    f'({grounds})')
                worker.forced, worker.forced_because = True, grounds
                forced.append(worker)
                worker.process.terminate()
            else:
                why = 'its identity is not proved' if not worker.identity_proved else 'a fault of this program'
                say(f'worker {worker.index}: still running after {grace:.0f} s; not ended by force ({why})')
        except Exception as fault:                            # noqa: BLE001  (said; the others are still dealt with)
            say(f'worker {worker.index}: ending it failed ({type(fault).__name__}: {fault})')
    end = time.monotonic() + END_LIMIT
    for worker in forced:                                     # one collective wait, not END_LIMIT for each
        try:
            worker.process.join(max(0.0, end - time.monotonic()))
        except Exception:                                     # noqa: BLE001
            pass
    unproved = []
    for worker in started:
        drain(worker)
        try:
            gone = worker.process.exitcode is not None and not worker.process.is_alive()
        except Exception:                                     # noqa: BLE001
            gone = False
        if gone:
            worker.report['exit_code'] = worker.process.exitcode
        if worker.identity_fault:
            unproved.append(worker.index)
            say(f'worker {worker.index}: its recorded process (ID {worker.process.pid}) '
                + ('exited' if gone else 'is still running') + ', but that it was the worker is NOT PROVED')
        elif not gone:
            unproved.append(worker.index)
            say(f'worker {worker.index}: NOT PROVED GONE (process ID {worker.process.pid})')
    return unproved


def end_safely(workers: list, owner: OwnerStop, basis: str) -> list:
    """end_workers, which must not raise; if it ever did, every started worker is counted not proved gone."""
    try:
        return end_workers(workers, owner, basis)
    except Exception as fault:                                # noqa: BLE001
        say(f'ENDING FAILED ({type(fault).__name__}: {fault}): no worker is proved gone')
        return [worker.index for worker in workers if worker.started]


def current_mask(windows) -> int | None:
    """This process's allowed processors now."""
    return own_mask_anywhere(windows)


def prove_identity(windows, worker: Worker) -> None:
    """Step 3b of the header. Raises IdentityFault if the three process IDs are not one."""
    ready = worker.report['ready']
    record = {'pid_recorded': worker.process.pid, 'pid_reported': ready.get('pid')}
    if windows is not None:
        record['pid_of_handle'] = windows.process_id(worker.process.sentinel)
        same = record['pid_of_handle'] == worker.process.pid == ready.get('pid')
    else:
        same = worker.process.pid == ready.get('pid')
    worker.report['identity'] = record
    if not same:
        worker.identity_fault = True
        raise IdentityFault(worker.index, f'worker {worker.index}: IDENTITY FAULT: {record}')
    worker.identity_proved = True


def place(windows, worker: Worker, plan_mask) -> None:
    """Step 3c of the header for one worker; records what it found and did in worker.report['placement']."""
    ready = worker.report['ready']
    record = {'mask_reported': ready.get('mask'), 'set': 'not called'}
    worker.report['placement'] = record
    record['mask_parent_now'] = current_mask(windows)
    if windows is None:
        record['mask_handle_before'] = 'not available (not Windows)'
        return
    try:
        record['mask_handle_before'] = windows.masks(worker.process.sentinel)[0]
    except OSError as fault:
        record['mask_handle_before'] = f'unreadable (error {fault.errno})'
        return
    if plan_mask is None:
        return
    handle_mask, parent_mask = record['mask_handle_before'], record['mask_parent_now']
    if handle_mask != ready.get('mask') or not handle_mask or not parent_mask \
            or plan_mask & ~handle_mask or plan_mask & ~parent_mask:
        record['set'] = 'not called: the plan is not within the parent\'s and the worker\'s current processors, or ' \
                        'the worker\'s readings disagree'
        return
    error = windows.set_mask(worker.process.sentinel, plan_mask)
    record['set'] = 'accepted' if error == 0 else f'refused (error {error})'
    try:
        record['mask_handle_after'] = windows.masks(worker.process.sentinel)[0]
    except OSError as fault:
        record['mask_handle_after'] = f'unreadable (error {fault.errno})'


def judge_placement(worker: Worker, plan_mask) -> str:
    """Step 3e of the header: VERIFIED, NOT PLACED (as planned) or UNVERIFIED (with the reason) for one worker."""
    record, applied = worker.report['placement'], worker.report['applied']
    reported = record.get('mask_reported')
    readings = [applied.get('mask_before_import'), applied.get('mask_after_import')]
    if not isinstance(reported, int) or not reported:
        return 'UNVERIFIED: the worker\'s allowed processors could not be read'
    if plan_mask is None:
        if record.get('set') != 'not called':
            return 'UNVERIFIED: a set call was made though nothing was to be placed'
        handle = record.get('mask_handle_before')
        if isinstance(handle, str) and not handle.startswith('not available'):
            return f'UNVERIFIED: the handle could not be read ({handle})'
        if isinstance(handle, int) and handle != reported:
            return 'UNVERIFIED: the handle and the worker disagree about its allowed processors'
        if any(reading != reported for reading in readings):
            return 'UNVERIFIED: its allowed processors changed though nothing was placed'
        return 'NOT PLACED (as planned)'
    if record.get('set') != 'accepted':
        return f'UNVERIFIED: set {record.get("set")}'
    readings.insert(0, record.get('mask_handle_after'))
    if any(reading != plan_mask for reading in readings):
        return 'UNVERIFIED: a reading differs from the plan (' + ', '.join(mask_words(reading)
                                                                          for reading in readings) + ')'
    return 'VERIFIED'


def attention(worker: Worker) -> list:
    """What a loaded run's reviewer must see about a worker's numerical libraries."""
    notes = []
    if worker.report['ready'].get('numpy_at_entry'):
        notes.append('NumPy was already loaded when the worker started')
    libraries = worker.report['applied'].get('libraries')
    if isinstance(libraries, list):
        if not libraries:
            notes.append('no recognised thread pool reported (not proof of no threading)')
        many = [entry for entry in libraries if isinstance(entry.get('num_threads'), int) and entry['num_threads'] > 1]
        if many:
            notes.append('a recognised pool has more than one thread: ' + short_libraries(many))
    else:
        notes.append(str(libraries))
    return notes


def expected_mask(worker: Worker, plan: Plan):
    """The mask a worker should have throughout its work: the plan if placed, else what it inherited."""
    return plan.masks[worker.index] if plan.placed else worker.report['ready'].get('mask')


def final_problems(workers: list, plan: Plan) -> list:
    """Step 5 of the header: what stops a run whose tasks were all done from being COMPLETE."""
    problems = []
    for worker in workers:
        expected = expected_mask(worker, plan)
        if len(worker.finals) != 1:
            problems.append(f'worker {worker.index} sent {len(worker.finals)} final reports, not 1')
        elif not isinstance(worker.finals[0], dict) or worker.finals[0].get('mask_after_work') != expected:
            got = worker.finals[0].get('mask_after_work') if isinstance(worker.finals[0], dict) else None
            problems.append(f'worker {worker.index}: its allowed processors after the work were {mask_words(got)}, '
                            f'not {mask_words(expected)}')
        elif not (isinstance(worker.finals[0].get('cpu_seconds'), (int, float))
                  and worker.finals[0]['cpu_seconds'] >= 0
                  and isinstance(worker.finals[0].get('libraries'), (list, str))):
            problems.append(f'worker {worker.index}: its final report lacks its CPU time or its libraries')
        if worker.report.get('exit_code') != 0:
            problems.append(f'worker {worker.index} exited with code {worker.report.get("exit_code")}, not 0')
        if worker.forced:
            problems.append(f'worker {worker.index} had to be ended by force')
    return problems


def run(arguments) -> int:
    """The run command (S, A or B). Returns the exit code (or leaves at once with 6, see the header)."""
    previous = {name: os.environ.get(name) for name in THREAD_VARIABLES}
    for name in THREAD_VARIABLES:                              # as the project's package does, before any spawn
        os.environ[name] = '1'
    numpy_loaded = 'numpy' in sys.modules
    windows = windows_or_none()
    record = {'program': PROGRAM_VERSION, 'program_sha256': program_digest(), 'command': 'run',
              'arguments': vars(arguments), 'started': datetime.now().isoformat(timespec='seconds'),
              'environment': environment_record(), 'parent_variables_found': previous,
              'parent_numpy_at_entry': numpy_loaded, 'work': WORK}
    if Path(arguments.out).exists():
        say(f'REFUSED: {arguments.out} exists already (a record is never written over)')
        return REFUSED
    layout, usable = None, None
    if windows is not None:
        try:
            layout = parse_layout(windows.layout_buffer())
            usable, system = windows.own_masks()
        except OSError as fault:
            say(f'REFUSED: the layout or the allowed processors could not be read: {fault}')
            return REFUSED
        problems = layout.problems + mask_problems(layout, usable, system)
        if problems:
            say('REFUSED: the layout is not trusted: ' + '; '.join(problems))
            return REFUSED
    else:
        usable = own_mask_anywhere(None)
        if not usable:
            say('REFUSED: this program\'s allowed processors could not be read')
            return REFUSED
    cap = worker_cap(usable)
    if not 2 <= arguments.workers <= cap:
        say(f'REFUSED: --workers {arguments.workers}: a run needs 2 to {cap} workers on this PC')
        return REFUSED
    plan = make_plan(layout, usable, arguments.workers, arguments.spread, windows is not None)
    record['plan'] = {'words': plan.words, 'masks': plan.masks, 'counts': plan.counts, 'die_counts': plan.die_counts}
    say(f'{PROGRAM_VERSION}; run {arguments.label}'.rstrip())
    say(f'AVAILABLE: this program may use {mask_words(usable)}; cap {cap}; layout '
        + ('read and trusted' if layout else 'not read (not 64-bit Windows)'))
    say(f'REQUESTED: workers {arguments.workers}, spread {arguments.spread}, tasks {arguments.tasks}, ceiling '
        f'{arguments.ceiling:.0f} s, task limit {arguments.task_limit:.0f} s')
    say(f'PLAN: {plan.words}')
    owner = OwnerStop()
    started_at = time.monotonic()
    deadline = started_at + arguments.ceiling
    workers, outcome, reasons, basis, unproved = [], COMPLETE, [], 'ordinary', []
    digests, task_records, next_task = {}, [], 0
    try:
        try:
            context = multiprocessing.get_context('spawn')
            for index in range(arguments.workers):
                owner.check(deadline)
                near, far = context.Pipe()
                worker = Worker(index, context.Process(target=worker_main, args=(far, index),
                                                       name=f'probe-worker-{index}'), near)
                workers.append(worker)                         # registered before it is started
                try:
                    worker.process.start()
                finally:
                    worker.started = worker.process.pid is not None   # launched, even if start raised afterwards
                    far.close()
            for worker in workers:
                worker.report['ready'] = receive(worker, 'ready', START_LIMIT, owner, deadline)
            for worker in workers:
                prove_identity(windows, worker)
            for worker in workers:
                owner.check(deadline)
                place(windows, worker, plan.masks[worker.index])
            for worker in workers:
                owner.check(deadline)
                send(worker, 'go', {})
            for worker in workers:
                worker.report['applied'] = receive(worker, 'applied', IMPORT_LIMIT, owner, deadline)
                worker.status = judge_placement(worker, plan.masks[worker.index])
            say('APPLIED:')
            for worker in workers:
                applied, ready = worker.report['applied'], worker.report['ready']
                say(f'  worker {worker.index} (process {ready.get("pid")}): {worker.status}; planned '
                    f'{mask_words(plan.masks[worker.index])}; observed '
                    f'{mask_words(applied.get("mask_before_import"))} before and '
                    f'{mask_words(applied.get("mask_after_import"))} after importing NumPy {applied.get("numpy")}; '
                    f'libraries {short_libraries(applied.get("libraries"))}')
                for note in attention(worker):
                    say(f'    ATTENTION: {note}')
            unverified = [worker.index for worker in workers
                          if not worker.status.startswith(('VERIFIED', 'NOT PLACED'))]
            if unverified:
                raise RunFault(f'workers {unverified} are not as planned: no task is given out')
            say('TASKS: given out now.')
            while True:
                for worker in workers:                         # the owner and the time checked before every send
                    owner.check()
                    if worker.task is None and next_task < arguments.tasks \
                            and time.monotonic() < deadline - arguments.task_limit:
                        send(worker, 'task', {'task': next_task})
                        worker.task, worker.task_since, next_task = next_task, time.monotonic(), next_task + 1
                busy = [worker for worker in workers if worker.task is not None]
                if not busy:
                    break
                for worker in busy:
                    if time.monotonic() - worker.task_since > arguments.task_limit:
                        raise WorkerFault(f'worker {worker.index} held task {worker.task} longer than '
                                          f'{arguments.task_limit:.0f} s')
                ready = multiprocessing.connection.wait([worker.pipe for worker in busy]
                                                        + [worker.process.sentinel for worker in busy], timeout=POLL)
                for worker in busy:
                    if worker.pipe in ready:
                        kind, body = message_of(worker)
                        if kind != 'result' or body.get('task') != worker.task \
                                or not isinstance(body.get('digest'), str):
                            raise WorkerFault(f'worker {worker.index} sent {kind!r} for task {body.get("task")}, '
                                              f'expecting the result of task {worker.task}')
                        body['worker'] = worker.index
                        task_records.append(body)
                        digests[body['task']] = body['digest']
                        worker.task, worker.done = None, worker.done + 1
                        if body.get('known') is not True:
                            raise RunFault(f'the known-answer check failed in task {body["task"]}: no more tasks')
                    elif worker.process.sentinel in ready:
                        worker.process.join(1.0)
                        raise WorkerFault(f'worker {worker.index} ended (exit code {worker.process.exitcode}) '
                                          f'during task {worker.task}')
            if next_task < arguments.tasks:
                outcome = INCOMPLETE
                reasons.append(f'the ceiling of {arguments.ceiling:.0f} s left too little time for another task')
                say(f'CEILING: no task was given out after {time.monotonic() - started_at:.0f} s '
                    f'({arguments.tasks - next_task} not given out); the tasks in hand finished.')
        except OwnerStopped as fault:
            outcome, basis = STOPPED, 'owner stop'
            reasons.append(str(fault))
        except CeilingReached as fault:
            outcome = INCOMPLETE
            reasons.append(str(fault))
            say(f'INCOMPLETE: {fault}')
        except WorkerFault as fault:
            outcome, basis = FAILED, 'worker failure'
            reasons.append(str(fault))
            say(f'FAILED: {fault}')
        except (RunFault, IdentityFault) as fault:
            outcome = FAILED
            reasons.append(str(fault))
            say(f'FAILED: {fault}')
        except Exception as fault:                             # noqa: BLE001  (a fault of this program, not a worker)
            outcome, basis = FAILED, 'program fault'
            where = traceback.extract_tb(fault.__traceback__)[-1]
            reasons.append(f'a fault of this program: {type(fault).__name__}: {fault} (line {where.lineno}, '
                           f'{where.name})')
            record['program_fault'] = traceback.format_exception(fault)
            say(f'FAILED: {reasons[-1]}; its workers are asked to stop, not ended by force')
        finally:
            unproved = end_safely(workers, owner, basis)       # always, whatever failed above
            owner.restore()
        ended_at = time.monotonic()
        if outcome in (COMPLETE, INCOMPLETE) and owner.asked:
            outcome = STOPPED
            reasons.append('the owner stopped the run while it was ending')
        forced = [worker.index for worker in workers if worker.forced]
        if forced and outcome in (COMPLETE, INCOMPLETE):
            outcome = FAILED
            reasons.append(f'workers {forced} did not stop when asked and were ended by force')
        complete_set = sorted(digests) == list(range(arguments.tasks))
        observation = observe(task_records, workers, plan, layout, windows is not None)
        if outcome == COMPLETE:
            problems = final_problems(workers, plan)
            if observation['summary']['outside_mask']:
                problems.append(f'{observation["summary"]["outside_mask"]} samples lie outside their worker\'s '
                                f'expected processors')
            if observation['summary']['tasks_without_two_samples']:
                problems.append(f'{observation["summary"]["tasks_without_two_samples"]} tasks lack their two '
                                f'samples')
            if not complete_set:
                problems.append('the task set is not complete')
            if problems:
                outcome = FAILED
                reasons += problems
        if unproved:
            outcome = UNPROVED_END
            reasons.append(f'workers {unproved} not proved gone')
        whole = aggregate(digests) if digests else None
        record.update({'outcome': OUTCOME_WORDS[outcome], 'reasons': reasons, 'final_proof': outcome == COMPLETE,
                       'ending_basis': basis, 'elapsed': ended_at - started_at,
                       'beyond_ceiling': max(0.0, ended_at - deadline), 'tasks_complete': complete_set,
                       'tasks_given': next_task, 'aggregate': whole,
                       'digests': {str(task): digest for task, digest in sorted(digests.items())},
                       'workers': [{'index': w.index, 'started': w.started, 'identity_proved': w.identity_proved,
                                    'identity_fault': w.identity_fault, 'status': w.status, 'done': w.done,
                                    'forced': w.forced, 'forced_because': w.forced_because, 'finals': w.finals,
                                    **w.report} for w in workers],
                       'tasks': task_records, 'observation': observation['summary']})
        written = write_record(arguments.out, record)
        if not written and outcome == COMPLETE:
            outcome = FAILED
            reasons.append('the record could not be written')
        say(f'RESULT: {OUTCOME_WORDS[outcome]}' + (f' ({"; ".join(reasons)})' if reasons else ''))
        endings = ', '.join(f'worker {w.index} exit {w.report.get("exit_code")}' for w in workers if w.started)
        say(f'ended: {endings or "no worker was started"}')
        say(f'tasks given out {next_task}, done {len(digests)} of {arguments.tasks}; aggregate SHA-256 '
            + (f'{whole}' if outcome == COMPLETE else f'{whole} (not for comparison: the run is not COMPLETE)'))
        say(f'elapsed {ended_at - started_at:.1f} s (beyond the ceiling {max(0.0, ended_at - deadline):.1f} s)'
            + timing_words(task_records, arguments.workers))
        for line in observation['lines']:
            say(line)
        return outcome
    except Exception as fault:                                 # noqa: BLE001  (in reporting, after the ending)
        say(f'RESULT: FAILED (reporting failed after the workers were dealt with: {type(fault).__name__}: {fault})')
        return FAILED
    finally:
        if unproved:
            try:
                sys.stdout.flush()
                sys.stderr.flush()
            except (OSError, ValueError):
                pass
            os._exit(UNPROVED_END)                             # never wait at exit for a worker not proved gone


def short_libraries(libraries) -> str:
    """threadpoolctl's description in a few words."""
    if isinstance(libraries, str):
        return libraries
    if not libraries:
        return 'no recognised pool'
    return '; '.join(f'{entry.get("internal_api")} {entry.get("version")} threads {entry.get("num_threads")}'
                     for entry in libraries)


def timing_words(tasks: list, workers: int) -> str:
    """The tasks' times, and what they suggest for a run of about 3 minutes (the owner's target for A and B, entry
    719; a suggestion only: the owner fixes the count)."""
    if not tasks:
        return ''
    walls = sorted(task['wall'] for task in tasks)
    median = walls[len(walls) // 2]
    cpu = sum(task['cpu'] for task in tasks) / max(sum(task['wall'] for task in tasks), 1e-9)
    suggestion = int(180 * workers / median) if median > 0 else 0
    return (f'; task time median {median:.2f} s (shortest {walls[0]:.2f}, longest {walls[-1]:.2f}); CPU to wall '
            f'{cpu:.2f} (information only); about {suggestion} tasks would keep {workers} workers busy for 3 '
            f'minutes at this median (a suggestion: the owner fixes the count)')


def observe(tasks: list, workers: list, plan: Plan, layout: Layout | None, expect_samples: bool = False) -> dict:
    """What the samples show (see the header, "How it works", 5): samples outside each worker's expected mask
    (group-aware), the logical processors each worker was seen on, and pairs of samples of two workers on one
    core within 50 ms (an indication only). expect_samples (on Windows): every task must carry its two samples, each
    a time and a (group, logical processor) pair; a task without them is counted."""
    core_of = {}
    for index, core in enumerate(layout.cores if layout else []):
        for number in bits_of(core):
            core_of[number] = index
    expected = {worker.index: expected_mask(worker, plan) for worker in workers if 'ready' in worker.report}
    samples, outside, per_worker, short = [], 0, {}, 0
    for task in tasks:
        mask = expected.get(task['worker'])
        valid = [(moment, where) for moment, where in task.get('samples') or []
                 if isinstance(moment, (int, float)) and isinstance(where, (list, tuple)) and len(where) == 2
                 and all(isinstance(part, int) for part in where)]
        if expect_samples and len(valid) != 2:
            short += 1
        for moment, where in valid:
            group, number = where
            per_worker.setdefault(task['worker'], set()).add((group, number))
            if group != 0 or not isinstance(mask, int) or not mask >> number & 1:
                outside += 1
            samples.append((moment, task['worker'], core_of.get(number) if group == 0 else None))
    samples.sort()
    near = 0
    for position in range(len(samples)):
        moment, worker, core = samples[position]
        later = position + 1
        while later < len(samples) and samples[later][0] - moment <= 0.05:
            if samples[later][1] != worker and core is not None and core == samples[later][2]:
                near += 1
            later += 1
    lines = []
    if samples:
        lines.append(f'SAMPLES: {len(samples)}; outside the worker\'s expected processors {outside}; pairs of samples '
                     f'from two workers on one core within 50 ms {near} (an indication only, not proof of sharing or '
                     f'of an idle core)')
        for worker, places in sorted(per_worker.items()):
            cores = sorted({core_of.get(number) for group, number in places if group == 0} - {None})
            lines.append(f'  worker {worker}: logical processors {sorted(number for _, number in places)}; cores '
                         f'{cores}')
    else:
        lines.append('SAMPLES: none' + ('' if expect_samples else ' (not Windows)'))
    if short:
        lines.append(f'SAMPLES: {short} tasks lack their two samples')
    return {'lines': lines, 'summary': {'samples': len(samples), 'outside_mask': outside, 'near_same_core': near,
                                        'tasks_without_two_samples': short,
                                        'per_worker': {str(k): sorted(v) for k, v in per_worker.items()}}}


# ----------------------------------------------------------------------------------------------------------------
# The other commands, the record and the self-test
# ----------------------------------------------------------------------------------------------------------------

def topology(arguments) -> int:
    """The topology command (P). Returns the exit code: COMPLETE only for a trusted layout and a written record."""
    windows = windows_or_none()
    if windows is None:
        say('REFUSED: this is not 64-bit Windows: there is no layout to read')
        return REFUSED
    if Path(arguments.out).exists():
        say(f'REFUSED: {arguments.out} exists already (a record is never written over)')
        return REFUSED
    record = {'program': PROGRAM_VERSION, 'program_sha256': program_digest(), 'command': 'topology',
              'started': datetime.now().isoformat(timespec='seconds'), 'environment': environment_record()}
    say(f'{PROGRAM_VERSION}; topology (read only: no worker is started, nothing numerical is imported)')
    for key, value in record['environment'].items():
        say(f'{key}: {value}')
    try:
        buffer = windows.layout_buffer()
        process_mask, system_mask = windows.own_masks()
    except OSError as fault:
        say(f'REFUSED: {fault}')
        return REFUSED
    layout = parse_layout(buffer)
    problems = layout.problems + mask_problems(layout, process_mask, system_mask)
    say(f'this program may use {mask_words(process_mask)}; the system: {mask_words(system_mask)}')
    for line in describe_layout(layout):
        say(line)
    for problem in problems[len(layout.problems):]:
        say(f'PROBLEM: {problem}')
    cap = worker_cap(process_mask)
    say(f'PLANS (spread auto; the cap here is {cap}' + ('' if not problems else '; the layout is NOT trusted, so a '
                                                       'run would refuse') + '):')
    plans = []
    for count in range(1, cap + 1):
        plan = (not_placed(count, 'the layout or the masks are not trusted (a run would refuse)') if problems
                else make_plan(layout, process_mask, count, 'auto', True))
        plans.append({'words': plan.words, 'masks': plan.masks, 'counts': plan.counts, 'die_counts': plan.die_counts})
        say(f'  {plan.words}')
    say(f'  workers {cap + 1}: REFUSED (more than the cap of {cap})')
    say(f'raw buffer ({len(buffer)} bytes, hexadecimal, 64 bytes a line):')
    for start in range(0, len(buffer), 64):
        say('  ' + buffer[start:start + 64].hex())
    outcome = FAILED if problems else COMPLETE
    record.update({'process_mask': process_mask, 'system_mask': system_mask, 'raw_buffer_hex': buffer.hex(),
                   'layout': describe_layout(layout), 'problems': problems, 'cap': cap, 'plans': plans,
                   'outcome': OUTCOME_WORDS[outcome]})
    if not write_record(arguments.out, record):
        outcome = FAILED
    say(f'RESULT: {OUTCOME_WORDS[outcome]}' + (' (the layout is not trusted)' if problems else ''))
    return outcome


def load_run(name: str) -> tuple:
    """A run record for compare: (record, None) if it is a complete, passed run whose digests are whole and whose
    aggregate recomputes, else (None, the reason)."""
    try:
        data = json.loads(Path(name).read_text(encoding='ascii'))
    except (OSError, ValueError) as fault:
        return None, f'{name} cannot be read ({type(fault).__name__})'
    if not isinstance(data, dict) or data.get('command') != 'run':
        return None, f'{name} is not a run record'
    if data.get('outcome') != 'COMPLETE' or data.get('final_proof') is not True \
            or data.get('tasks_complete') is not True:
        return None, f'{name} is not a complete, passed run (outcome {data.get("outcome")})'
    arguments, digests = data.get('arguments'), data.get('digests')
    tasks = arguments.get('tasks') if isinstance(arguments, dict) else None
    if not isinstance(tasks, int) or isinstance(tasks, bool) or tasks < 1 or not isinstance(digests, dict) \
            or set(digests) != {str(task) for task in range(tasks)}:
        return None, f'{name}: its digests are not exactly tasks 0 to {tasks}-1'
    if not all(isinstance(digest, str) and len(digest) == 64 and set(digest) <= set('0123456789abcdef')
               for digest in digests.values()):
        return None, f'{name}: a digest is not 32 bytes in hexadecimal'
    for key in ('workers', 'spread'):
        if key not in arguments:
            return None, f'{name}: its arguments lack {key!r}'
    recomputed = aggregate({int(task): digest for task, digest in digests.items()})
    if recomputed != data.get('aggregate'):
        return None, f'{name}: its stored aggregate does not match its digests'
    return data, None


def compare(arguments) -> int:
    """The compare command. COMPLETE (SAME), DIFFERENT, or REFUSED (not comparable)."""
    loaded = []
    for name in (arguments.first, arguments.second):
        data, reason = load_run(name)
        if reason:
            say(f'NOT COMPARABLE: {reason}')
            return REFUSED
        loaded.append(data)
    first, second = loaded
    if first.get('program_sha256') != second.get('program_sha256'):
        say('NOT COMPARABLE: the two runs were made by different programs (SHA-256 differs)')
        return REFUSED
    if first.get('work') != second.get('work') or first['arguments']['tasks'] != second['arguments']['tasks']:
        say('NOT COMPARABLE: the two runs did not do the same task set')
        return REFUSED
    if first['program_sha256'] != program_digest():
        say('note: the runs were made by another version of this file than the one comparing them')
    different = [task for task in sorted(first['digests'], key=int)
                 if first['digests'][task] != second['digests'][task]]
    say(f'runs: {first["arguments"].get("label")!r} (workers {first["arguments"]["workers"]}, spread '
        f'{first["arguments"]["spread"]}) and {second["arguments"].get("label")!r} (workers '
        f'{second["arguments"]["workers"]}, spread {second["arguments"]["spread"]})')
    say(f'tasks compared {len(first["digests"])}; different {len(different)}'
        + (f' (first: {different[:10]})' if different else ''))
    say(f'aggregate: {first["aggregate"]} and {second["aggregate"]}')
    same = not different and first['aggregate'] == second['aggregate']
    say('SAME' if same else 'DIFFERENT')
    return COMPLETE if same else DIFFERENT


def program_digest() -> str:
    """This file's SHA-256, so that every record names the program that made it."""
    return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def environment_record() -> dict:
    """Versions, read without importing any numerical library."""
    def version(name: str) -> str:
        try:
            return importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            return 'not installed'
    return {'python': sys.version.split()[0], 'python_bits': struct.calcsize('P') * 8, 'executable': sys.executable,
            'os': platform.platform(), 'cpu': cpu_name(), 'numpy': version('numpy'),
            'threadpoolctl': version('threadpoolctl'), 'os_cpu_count': os.cpu_count()}


def cpu_name() -> str:
    """The processor's name as Windows records it, else what platform says."""
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r'HARDWARE\DESCRIPTION\System\CentralProcessor\0') as key:
            return str(winreg.QueryValueEx(key, 'ProcessorNameString')[0]).strip()
    except (ImportError, OSError):
        return platform.processor() or 'unknown'


def plain_name(name: str) -> bool:
    """Whether --out is a plain file name for the working folder: letters, digits, '_', '-', '.', ending .json,
    not beginning with '.', with no folder, drive or stream."""
    allowed = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-.')
    return (5 < len(name) <= 100 and name.endswith('.json') and not name.startswith('.') and set(name) <= allowed
            and '..' not in name)


def write_record(name: str, record: dict) -> bool:
    """Write the record as JSON (ASCII, CRLF) to a new file in the working folder; never over an existing one.
    Returns whether it was written. A failure is said, never hidden."""
    try:
        text = json.dumps(record, indent=1, default=str, ensure_ascii=True)
        with open(name, 'xb') as file:                          # exclusive: refuses a file that exists
            file.write(text.replace('\n', '\r\n').encode('ascii') + b'\r\n')
        say(f'record: {Path(name).resolve()}')
        return True
    except (OSError, ValueError, TypeError) as fault:
        say(f'RECORD NOT WRITTEN ({type(fault).__name__}: {fault})')
        return False


def build_record(relation: int, body: bytes) -> bytes:
    """One record of a layout buffer, for the self-test."""
    return struct.pack('<II', relation, RECORD_HEADER + len(body)) + body


def processor_body(mask: int, flags: int = 0, efficiency: int = 0, group: int = 0) -> bytes:
    """A core, package, die or module record's body with one group mask."""
    return (struct.pack('<BBHH16sH', flags, efficiency, 0, 0, bytes(16), 1)
            + struct.pack('<QH6s', mask, group, bytes(6)))


def cache_body(level: int, mask: int, legacy: bool = False) -> bytes:
    """A cache record's body with one group mask (legacy: GroupCount 0, as older Windows wrote it)."""
    return (struct.pack('<BBHII18sH', level, 16, 64, 1 << 20, 0, bytes(18), 0 if legacy else 1)
            + struct.pack('<QH6s', mask, 0, bytes(6)))


def group_body(mask: int, count: int | None = None) -> bytes:
    """A group record's body with one active group (count: the processors it says it has, normally the mask's)."""
    count = len(bits_of(mask)) if count is None else count
    return struct.pack('<HH20s', 1, 1, bytes(20)) + struct.pack('<BB38sQ', count, count, bytes(38), mask)


def built_buffer(cores: list, caches: list, dies: list = (), efficiency=None, legacy: bool = False,
                 packages=None, group=None, group_count=None, core_group: int = 0) -> bytes:
    """A whole layout buffer from core masks, level-3 cache masks and die masks (and, to damage it on purpose, the
    package masks, the group's mask and count, and the cores' group number)."""
    whole = 0
    for core in cores:
        whole |= core
    group = whole if group is None else group
    parts = [build_record(RELATION_GROUP, group_body(group, group_count))]
    parts += [build_record(RELATION_PACKAGE, processor_body(mask)) for mask in ([whole] if packages is None
                                                                                else packages)]
    for index, core in enumerate(cores):
        parts.append(build_record(RELATION_CORE, processor_body(core, 1 if len(bits_of(core)) > 1 else 0,
                                                                 efficiency[index] if efficiency else 0, core_group)))
        parts.append(build_record(RELATION_CACHE, cache_body(1, core)))
        parts.append(build_record(RELATION_CACHE, cache_body(2, core)))
    parts += [build_record(RELATION_CACHE, cache_body(3, cache, legacy)) for cache in caches]
    parts += [build_record(RELATION_DIE, processor_body(die)) for die in dies]
    return b''.join(parts)


def smt_cores(count: int) -> list:
    """count cores of two logical processors each, numbered as Windows numbers them (0-1, 2-3, ...)."""
    return [0b11 << (2 * index) for index in range(count)]


def buffer_refused(sizes: tuple) -> bool:
    """Whether Windows.layout_buffer refuses a Windows that first asks for sizes[0] bytes and then, given them,
    returns sizes[1] as the length written (a stand-in for kernel32 and ctypes; pure)."""
    import ctypes
    from ctypes import wintypes
    calls = []

    def stand_in(relation, buffer, length) -> int:
        calls.append(len(buffer))
        if len(calls) == 1:
            length.value = sizes[0]
            return 0
        length.value = sizes[1]
        return 1
    fake = Windows.__new__(Windows)
    fake.ctypes = type('StandIn', (), {'create_string_buffer': staticmethod(ctypes.create_string_buffer),
                                       'byref': staticmethod(lambda value: value),
                                       'get_last_error': staticmethod(lambda: ERROR_INSUFFICIENT_BUFFER)})
    fake.wintypes = wintypes
    fake.kernel = type('Kernel', (), {'GetLogicalProcessorInformationEx': staticmethod(stand_in)})
    try:
        fake.layout_buffer()
    except OSError:
        return True
    return False


def core_plan_problems(layout: Layout, usable: int, workers: int) -> list:
    """What is wrong with the `core` plan for this count, judged against `auto`'s plan and the core records: the
    same placed or not and the same domain counts as `auto`; masks exactly eligible core masks within their domains;
    no core with more workers than its eligible processors; no core shared while an eligible core is free."""
    core, auto = make_plan(layout, usable, workers, 'core', True), make_plan(layout, usable, workers, 'auto', True)
    if core.placed != auto.placed:
        return [f'{workers}: placed {core.placed} but auto {auto.placed}']
    if not core.placed:
        return []
    problems = []
    if core.counts != auto.counts or core.die_counts != auto.die_counts:
        problems.append(f'{workers}: counts {core.counts} differ from auto {auto.counts}')
    eligible = [entry & usable for entry in layout.cores if entry & usable]
    if any(mask not in eligible for mask in core.masks):
        problems.append(f'{workers}: a mask is not an eligible core mask')
    for mask, domain in zip(core.masks, auto.masks):
        if mask & ~domain:
            problems.append(f'{workers}: core {mask_words(mask)} outside its cache group')
    uses = {mask: core.masks.count(mask) for mask in core.masks}
    if any(count > len(bits_of(mask)) for mask, count in uses.items()):
        problems.append(f'{workers}: a core has more workers than processors')
    if any(count > 1 for count in uses.values()) and len(uses) < len(eligible):
        problems.append(f'{workers}: a core is shared while an eligible core is free')
    if workers <= len(eligible) and len(uses) != workers:
        problems.append(f'{workers}: within physical capacity but not one worker per core')
    if core.masks != make_plan(layout, usable, workers, 'core', True).masks:
        problems.append(f'{workers}: not deterministic')
    return problems


def core_checks(check) -> None:
    """The self-test's checks of the `core` mode (v0.4) on built layouts."""
    all24, half24 = 0xFFFFFF, 0x555555
    caches = [0x3F, 0xFC0, 0x3F000, 0xFC0000]
    ryzen = parse_layout(built_buffer(smt_cores(12), caches))
    ryzen_dies = parse_layout(built_buffer(smt_cores(12), caches, [0xFFF, 0xFFF000]))
    cases = (('3900X without dies', ryzen, all24), ('3900X with dies', ryzen_dies, all24),
             ('3900X one thread per core', ryzen, half24), ('3900X two groups', ryzen, 0x3F | 0x3F000),
             ('9900X-like', parse_layout(built_buffer(smt_cores(12), [0xFFF, 0xFFF000], [0xFFF, 0xFFF000])), all24),
             ('unequal 2 and 6 cores', parse_layout(built_buffer(smt_cores(8), [0xF, 0xFFF0])), 0xFFFF),
             ('partial SMT', parse_layout(built_buffer([0b1, 0b10, 0b1100, 0b110000], [0b11, 0b111100])), 0b111111),
             ('single and double cores in one group',
              parse_layout(built_buffer([0b1, 0b110, 0b1000, 0b110000], [0b111, 0b111000])), 0b111111),
             ('i5', parse_layout(built_buffer([1, 2, 4, 8], [0xF])), 0xF),
             ('two efficiency classes', parse_layout(built_buffer(smt_cores(4), [0x0F, 0xF0],
                                                                  efficiency=[1, 1, 0, 0])), 0xFF),
             ('untrusted', parse_layout(built_buffer(smt_cores(4), [0x0F, 0x3C])), 0xFF))
    for words, layout, usable in cases:
        problems = []
        for count in range(1, worker_cap(usable) + 1):
            problems += core_plan_problems(layout, usable, count)
        check(not problems, f'core: {words}: every count 1 to {worker_cap(usable)} ({problems[:3]})')
    eight = [0x3, 0x3000, 0xC0, 0xC0000, 0xC, 0xC000, 0x300, 0x300000]
    check(make_plan(ryzen, all24, 8, 'core', True).masks == eight, 'core: 3900X 8 -> cores 0 6 3 9 1 7 4 10')
    check(make_plan(ryzen, all24, 10, 'core', True).masks == eight + [0x30, 0x30000], 'core: 3900X 10 adds cores 2 8')
    check(make_plan(ryzen, all24, 12, 'core', True).masks == eight + [0x30, 0x30000, 0xC00, 0xC00000],
          'core: 3900X 12 -> one per core')
    thirteen = make_plan(ryzen, all24, 13, 'core', True)
    check(thirteen.masks[12] == 0x3 and 'core 0 by 2' in thirteen.words, 'core: 3900X 13 shares core 0, said so')
    check('one per physical core; cores 0 6 3 9 1 7 4 10; per cache group 2 2 2 2' in
          make_plan(ryzen, all24, 8, 'core', True).words, 'core: the 8-worker plan line')
    halves = make_plan(ryzen, half24, 8, 'core', True).masks
    check(all(len(bits_of(mask)) == 1 for mask in halves) and len(set(halves)) == 8,
          'core: one thread per core allowed: eight single-processor masks')
    partial = parse_layout(built_buffer([0b1, 0b10, 0b1100, 0b110000], [0b11, 0b111100]))
    check(make_plan(partial, 0b111111, 5, 'core', True).masks.count(0b1) == 1, 'core: partial SMT never shares a '
                                                                              'single-processor core')
    check(not make_plan(ryzen, all24, 8, 'core', False).placed, 'core: not Windows: nothing placed')
    check(make_plan(ryzen, all24, 8, 'off', True).placed is False, 'core: off still places nothing')


def selftest(arguments) -> int:
    """The pure logic, offline. COMPLETE (PASS) only if every check ran and passed; DIFFERENT for a failure or for
    a partial self-test (NumPy missing, so the task checks could not run)."""
    failures = []

    def check(condition: bool, words: str) -> None:
        if not condition:
            failures.append(words)
            say(f'FAIL: {words}')

    all24 = 0xFFFFFF
    ryzen_caches = [0x3F, 0xFC0, 0x3F000, 0xFC0000]
    ryzen = built_buffer(smt_cores(12), ryzen_caches)
    ryzen_dies = built_buffer(smt_cores(12), ryzen_caches, [0xFFF, 0xFFF000])
    layout = parse_layout(ryzen)
    check(not layout.problems and len(layout.cores) == 12 and len(layout.caches_l3) == 4, '3900X layout parsed')
    check(not mask_problems(layout, all24, all24), '3900X: the masks agree with the layout')
    expected = {2: [1, 0, 1, 0], 3: [1, 1, 1, 0], 4: [1, 1, 1, 1], 6: [2, 1, 2, 1], 8: [2, 2, 2, 2],
                9: [3, 2, 2, 2], 10: [3, 2, 3, 2], 12: [3, 3, 3, 3], 13: [4, 3, 3, 3], 24: [6, 6, 6, 6]}
    for buffer, words in ((ryzen, 'without dies'), (ryzen_dies, 'with dies')):
        layout = parse_layout(buffer)
        check(not layout.problems, f'3900X {words}: no problems')
        for count in range(1, worker_cap(all24) + 1):
            plan = make_plan(layout, all24, count, 'auto', True)
            if count == 1:
                check(not plan.placed, f'3900X {words}: one worker not placed')
                continue
            check(plan.placed and sum(plan.counts) == count, f'3900X {words}: {count} workers all placed')
            check(max(plan.counts) - min(plan.counts) <= 1, f'3900X {words}: {count} workers within one of even')
            check(all(mask in ryzen_caches for mask in plan.masks), f'3900X {words}: {count}: masks are domains')
            if count in expected:
                check(plan.counts == expected[count], f'3900X {words}: {count} -> {plan.counts}, expected '
                                                      f'{expected[count]}')
            if buffer is ryzen_dies:
                check(max(plan.die_counts) - min(plan.die_counts) <= 1, f'3900X with dies: {count} die split '
                                                                        f'{plan.die_counts}')
        check(worker_cap(all24) == 24, f'3900X {words}: the cap is 24')
    check(make_plan(parse_layout(ryzen_dies), all24, 9, 'auto', True).die_counts == [5, 4], '3900X with dies: 9 -> '
                                                                                         '5 and 4 by die')
    check(make_plan(parse_layout(ryzen), all24, 8, 'off', True).placed is False, '3900X: off places nothing')
    check(make_plan(parse_layout(ryzen), all24, 8, 'auto', False).placed is False, 'not Windows: nothing placed')
    check('UNVERIFIED' in make_plan(parse_layout(ryzen), all24, 6, 'auto', True).words, '3900X without dies: '
          '6 workers say the die split is unverified')
    check('UNVERIFIED' not in make_plan(parse_layout(ryzen), all24, 8, 'auto', True).words, '3900X without '
          'dies: 8 workers need no die map')
    i5 = parse_layout(built_buffer([1, 2, 4, 8], [0xF]))
    check(not i5.problems, 'i5 layout parsed')
    for count in range(1, 5):
        check(not make_plan(i5, 0xF, count, 'auto', True).placed, f'i5: {count} workers not placed (one cache)')
    check(worker_cap(0xF) == 4 and worker_cap((1 << 40) - 1) == 30, 'the cap: 4 on the i5, never above 30')
    zen5 = parse_layout(built_buffer(smt_cores(12), [0xFFF, 0xFFF000], [0xFFF, 0xFFF000]))
    check(make_plan(zen5, all24, 8, 'auto', True).counts == [4, 4], '9900X-like: 8 workers 4 and 4')
    unequal = parse_layout(built_buffer(smt_cores(8), [0xF, 0xFFF0]))
    check(make_plan(unequal, 0xFFFF, 8, 'auto', True).counts == [2, 6], 'unequal groups of 2 and 6 cores: 8 -> 2, 6')
    check(make_plan(unequal, 0xFFFF, 10, 'auto', True).counts == [4, 6], 'unequal: 10 -> 4 and 6 (each second-thread '
                                                                         'worker to the least-loaded group)')
    one_die = parse_layout(built_buffer(smt_cores(12), ryzen_caches, [all24]))
    one_die_plan = make_plan(one_die, all24, 6, 'auto', True)
    check(one_die_plan.die_counts is None and 'UNVERIFIED' in one_die_plan.words, 'one die over all: not credible')
    check(make_plan(parse_layout(ryzen), 0x3F | 0x3F000, 4, 'auto', True).counts == [2, 2], 'restricted to two '
                                                                                         'groups: 2 and 2')
    check(not make_plan(parse_layout(ryzen), 0x3F, 4, 'auto', True).placed, 'restricted to one group: nothing placed')
    half = 0x555555                                            # one logical processor of every core
    half_plan = make_plan(parse_layout(ryzen), half, 8, 'auto', True)
    check(half_plan.counts == [2, 2, 2, 2] and all(mask & ~half == 0 for mask in half_plan.masks),
          'restricted to one thread of each core: 2 2 2 2, masks within the allowed processors')
    check(worker_cap(half) == 12, 'restricted to one thread of each core: the cap is 12')
    mixed = parse_layout(built_buffer([0b1, 0b10, 0b1100, 0b110000], [0b11, 0b111100]))
    check(not mixed.problems and make_plan(mixed, 0b111111, 4, 'auto', True).counts == [2, 2],
          'incomplete SMT (single and double cores): 2 and 2')
    hybrid = parse_layout(built_buffer(smt_cores(4), [0x0F, 0xF0], efficiency=[1, 1, 0, 0]))
    check(not make_plan(hybrid, 0xFF, 4, 'auto', True).placed, 'two efficiency classes: nothing placed (D1)')
    legacy = parse_layout(built_buffer(smt_cores(12), ryzen_caches, legacy=True))
    check(not legacy.problems and len(legacy.caches_l3) == 4 and legacy.notes, 'older cache form read, and noted')
    untrusted = (('a Size past the end', ryzen[:-5]),
                 ('a zero Size', struct.pack('<II', RELATION_GROUP, 0) + ryzen[8:]),
                 ('a short header', ryzen + b'\x00\x00\x00'),
                 ('an empty buffer', b''),
                 ('overlapping caches', built_buffer(smt_cores(4), [0x0F, 0x3C])),
                 ('a core outside the group', built_buffer(smt_cores(4), [0xFF], group=0x7F, group_count=7)),
                 ('a group mask of zero', built_buffer(smt_cores(4), [0xFF], group=0, group_count=0)),
                 ('a group count unlike its mask', built_buffer(smt_cores(4), [0xFF], group_count=6)),
                 ('no package', built_buffer(smt_cores(4), [0x0F, 0xF0], packages=[])),
                 ('overlapping packages', built_buffer(smt_cores(4), [0x0F, 0xF0], packages=[0x3F, 0xF0])),
                 ('a cache not covering the group', built_buffer(smt_cores(4), [0x0F, 0x30])),
                 ('a core across two caches', built_buffer(smt_cores(4), [0x07, 0xF8])),
                 ('a core in another group', built_buffer(smt_cores(4), [0xFF], core_group=1)),
                 ('a cache across two dies', built_buffer(smt_cores(4), [0x0F, 0xF0], [0x3F, 0xC0])))
    for words, damaged in untrusted:
        check(bool(parse_layout(damaged).problems), f'untrusted: {words}')
        check(not make_plan(parse_layout(damaged), 0xFF, 2, 'auto', True).placed, f'untrusted: {words}: nothing '
                                                                                   f'placed')
    for words, sizes in (('a returned length beyond the buffer given', (100, 200)),
                         ('a size beyond the limit asked for', (MAX_LAYOUT_BUFFER + 1,)),
                         ('a returned length of zero', (100, 0))):
        check(buffer_refused(sizes), f'the layout buffer: {words} is refused')
    check(not buffer_refused((100, 100)), 'the layout buffer: a sound length is accepted')
    good = parse_layout(built_buffer(smt_cores(4), [0x0F, 0xF0]))
    check(bool(mask_problems(good, 0x0F, 0x7F)), 'a system mask unlike the group\'s is a problem')
    check(bool(mask_problems(good, 0x1FF, 0xFF)), 'a program mask outside the system\'s is a problem')
    check(bool(mask_problems(good, 0, 0xFF)), 'a program mask of zero is a problem')
    check(not mask_problems(good, 0x0F, 0xFF), 'a program restricted within the system is not a problem')
    check(far_apart_order(2) == [0, 1] and far_apart_order(3) == [0, 2, 1] and far_apart_order(4) == [0, 2, 1, 3]
          and far_apart_order(8) == [0, 4, 2, 6, 1, 5, 3, 7], 'far-apart orders')
    check(aggregate({1: '00' * 32, 0: '11' * 32}) == aggregate({0: '11' * 32, 1: '00' * 32}), 'aggregate is '
                                                                                             'order-free')
    plan_mask, other, inherited = 0x3F, 0xFC0, all24

    def worker_with(set_words, before, after, handle_before=inherited, handle_after=None, reported=inherited):
        """A worker whose readings are these."""
        return Worker(0, None, None, report={
            'ready': {'mask': reported},
            'placement': {'set': set_words, 'mask_reported': reported, 'mask_handle_before': handle_before,
                          'mask_handle_after': handle_after},
            'applied': {'mask_before_import': before, 'mask_after_import': after}})
    check(judge_placement(worker_with('accepted', plan_mask, plan_mask, handle_after=plan_mask), plan_mask)
          == 'VERIFIED', 'placement: every reading equals the plan')
    check(judge_placement(worker_with('refused (error 5)', inherited, inherited, handle_after=inherited), plan_mask)
          .startswith('UNVERIFIED'), 'placement: refused')
    check(judge_placement(worker_with('accepted', other, plan_mask, handle_after=plan_mask), plan_mask)
          .startswith('UNVERIFIED'), 'placement: a worker reading differs')
    check(judge_placement(worker_with('accepted', plan_mask, plan_mask, handle_after='unreadable (error 5)'),
                          plan_mask).startswith('UNVERIFIED'), 'placement: the handle cannot be read back')
    check(judge_placement(worker_with('not called: the plan is not within ...', inherited, inherited), plan_mask)
          .startswith('UNVERIFIED'), 'placement: the plan was not within the current processors')
    check(judge_placement(worker_with('not called', inherited, inherited), None) == 'NOT PLACED (as planned)',
          'off: as planned')
    check(judge_placement(worker_with('accepted', inherited, inherited), None).startswith('UNVERIFIED'),
          'off: a set call made')
    check(judge_placement(worker_with('not called', plan_mask, inherited), None).startswith('UNVERIFIED'),
          'off: the mask changed')
    check(judge_placement(worker_with('not called', inherited, inherited, handle_before=other), None)
          .startswith('UNVERIFIED'), 'off: the handle and the worker disagree')
    check(judge_placement(worker_with('not called', inherited, inherited, handle_before='unreadable (error 5)'),
                          None).startswith('UNVERIFIED'), 'off: the handle cannot be read')
    check(judge_placement(worker_with('not called', 0, 0, reported=0), None).startswith('UNVERIFIED'),
          'a worker mask of zero')
    placed = Plan(2, True, [plan_mask, other], [plan_mask, other], [1, 1], None, '')

    def finished(final_mask, exit_code=0, finals=1, forced=False, index=0):
        """A worker that has ended in this way."""
        worker = Worker(index, None, None, report={'ready': {'mask': inherited}, 'exit_code': exit_code},
                        forced=forced)
        worker.finals = [{'mask_after_work': final_mask, 'cpu_seconds': 1.5, 'libraries': []}] * finals
        return worker
    check(not final_problems([finished(plan_mask), finished(other, index=1)], placed), 'final: as planned')
    check(bool(final_problems([finished(plan_mask, finals=0)], placed)), 'final: no final report')
    check(bool(final_problems([finished(plan_mask, finals=2)], placed)), 'final: two final reports')
    check(bool(final_problems([finished(inherited)], placed)), 'final: the mask after the work changed')
    check(bool(final_problems([finished(plan_mask, exit_code=1)], placed)), 'final: a non-zero exit code')
    check(bool(final_problems([finished(plan_mask, exit_code=None)], placed)), 'final: no exit code')
    check(bool(final_problems([finished(plan_mask, forced=True)], placed)), 'final: ended by force')
    lacking = finished(plan_mask)
    lacking.finals = [{'mask_after_work': plan_mask}]
    check(bool(final_problems([lacking], placed)), 'final: a final report without CPU time and libraries')
    check(not final_problems([finished(inherited)], not_placed(2, 'off')), 'final: not placed, inherited kept')
    samples = [{'worker': 0, 'samples': [[1.0, (0, 1)], [1.5, (0, 5)]]},
               {'worker': 1, 'samples': [[1.01, (0, 0)], [1.6, (0, 7)]]}]
    workers = [finished(plan_mask), finished(other, index=1)]
    seen = observe(samples, workers, placed, parse_layout(ryzen))['summary']
    check(seen['outside_mask'] == 1 and seen['near_same_core'] == 1, f'observe: one sample outside, one near pair '
                                                                     f'({seen["outside_mask"]}, '
                                                                     f'{seen["near_same_core"]})')
    check(observe([{'worker': 0, 'samples': [[1.0, (1, 1)]]}], workers, placed, parse_layout(ryzen))['summary']
          ['outside_mask'] == 1, 'observe: a sample in another processor group is outside')
    check(observe(samples, workers, placed, parse_layout(ryzen), True)['summary']['tasks_without_two_samples'] == 0,
          'observe: two samples a task, as expected on Windows')
    check(observe([{'worker': 0, 'samples': [[1.0, (0, 1)], [1.1, None]]}], workers, placed, parse_layout(ryzen),
                  True)['summary']['tasks_without_two_samples'] == 1, 'observe: a task missing a sample is counted')
    core_checks(check)
    for name, good_name in (('A.json', True), ('run_A-8.json', True), ('..\\x.json', False), ('C:x.json', False),
                            ('sub/x.json', False), ('x.txt', False), ('.json', False), ('x.json:s', False)):
        check(plain_name(name) == good_name, f'--out {name!r}: {"accepted" if good_name else "refused"}')
    partial = False
    try:
        import numpy
    except ImportError:
        partial = True
        say('NumPy is not installed here: the task checks could not run (a PARTIAL self-test)')
    else:
        first, second = do_task(3, numpy), do_task(3, numpy)
        check(first['known'] and first['digest'] == second['digest'], 'task 3: known answers and repeatable')
        check(do_task(4, numpy)['digest'] != first['digest'], 'tasks 3 and 4 differ')
    word = f'FAIL ({len(failures)})' if failures else ('PARTIAL' if partial else 'PASS')
    say(f'SELFTEST: {word}')
    return COMPLETE if word == 'PASS' else DIFFERENT


def main(argv) -> int:
    """The command line. Returns the exit code."""
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='backslashreplace', newline='\r\n')
    parser = argparse.ArgumentParser(prog='worker_spreading_probe.py', description=__doc__.split('\n')[0])
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('topology').add_argument('--out', required=True)
    running = commands.add_parser('run')
    running.add_argument('--workers', type=int, required=True)
    running.add_argument('--spread', choices=('off', 'auto', 'core'), required=True)
    running.add_argument('--tasks', type=int, required=True)
    running.add_argument('--ceiling', type=float, default=CEILING_MAX)
    running.add_argument('--task-limit', type=float, default=20.0)
    running.add_argument('--label', default='')
    running.add_argument('--out', required=True)
    comparing = commands.add_parser('compare')
    comparing.add_argument('first')
    comparing.add_argument('second')
    commands.add_parser('selftest')
    try:
        chosen = parser.parse_args(argv)
    except SystemExit as leaving:                              # argparse has said what was wrong
        return REFUSED if leaving.code else COMPLETE
    if getattr(chosen, 'out', None) is not None and not plain_name(chosen.out):
        say(f'REFUSED: --out {chosen.out!r} must be a plain file name ending .json (no folder, drive or stream)')
        return REFUSED
    if chosen.command == 'run':
        if not (0 < chosen.ceiling <= CEILING_MAX and 0 < chosen.task_limit <= TASK_LIMIT_MAX
                and chosen.task_limit < chosen.ceiling and 1 <= chosen.tasks <= TASKS_MAX):
            say(f'REFUSED: --ceiling must be above 0 and at most {CEILING_MAX:.0f} s, --task-limit above 0, at most '
                f'{TASK_LIMIT_MAX:.0f} s and below the ceiling, --tasks 1 to {TASKS_MAX}')
            return REFUSED
    try:
        return {'topology': topology, 'run': run, 'compare': compare, 'selftest': selftest}[chosen.command](chosen)
    except KeyboardInterrupt:                                  # only before a run's workers start, or after they end
        say('STOPPED: Ctrl+C (no worker of this program was running)')
        return STOPPED


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
