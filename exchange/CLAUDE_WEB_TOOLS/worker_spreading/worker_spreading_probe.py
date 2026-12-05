"""The worker-spreading investigation program: one standalone probe, outside the project.

What this file is for
    The project's jobs run their calculations in worker processes. On the owner's Ryzen 9 3900X, Windows places
    all of them on one of the processor's two compute dies (CCDs), which then runs much hotter than the other
    (TASK_T039: 88.3 C against about 52 C at 8 workers). Before any change to the project, the owner and both AIs
    agreed to investigate with this one small program (exchange/Worker_Spreading_Joint_Discussion_v0_1_20261205.md,
    Claude's turn 6 C6-01 with the reviewer's clarifications C7-01 to C7-06; decision log entries 707 to 716). It:
      - reads how the processor is laid out, as Windows reports it, and prints it with the raw bytes;
      - plans, for every worker count, which part of the processor each worker would be given;
      - starts worker processes of its own (never the project's), places them as planned (or not, as asked),
        proves where they were placed and that each is the process it was meant to be, gives them a fixed,
        invented calculation, and records the results, the times and where they ran;
      - compares two runs' results.
    It imports nothing of the project, reads none of its data or settings, installs nothing, changes no setting of
    the PC and writes only its own JSON file in the working folder. It is NOT the eventual project code: whatever is
    learnt here is designed into the project separately, reviewed and qualified again.

    WRITTEN ON OPUS (the Fable allowance had run out): by the owner's direction the reviewer reads it with extra care.

How it is run (always with the PC's approved interpreter, -I -B, from a scratch folder; never chained)
    worker_spreading_probe.py topology [--out FILE]
        P: read only. No worker is started and no numerical library is imported. Prints the layout, the raw buffer
        (the parser's fixture), the program's own allowed processors, the versions, and a plan for every worker
        count from 1 to the cap, then refuses the cap plus one as the project would.
    worker_spreading_probe.py run --workers N --spread auto|off --tasks T [--ceiling SECONDS] [--task-limit SECONDS]
                                  [--label TEXT] [--out FILE]
        S, A and B: N worker processes; with "auto" they are placed when the processor allows it, with "off" never.
        T tasks, numbered 0 to T-1, the same calculation whatever N, the placement or the PC. A short run (a few
        tasks) is the smoke run S; A (off) and B (auto) are the same command with the same agreed T.
    worker_spreading_probe.py compare FILE1 FILE2
        Whether two runs computed the same: their task sets, every task's digest and the aggregate digest.
    worker_spreading_probe.py selftest
        The pure logic (the parser on built buffers, the planner on every count of several layouts, the task's
        known answers), offline, on any system.
    Exit codes: 0 COMPLETE (every check passed); 1 a comparison found a difference or the self-test failed;
    2 REFUSED (the arguments or the PC; nothing was started); 3 FAILED (a check failed or a worker failed; its
    workers were ended and proved gone); 4 STOPPED by the owner (Ctrl+C; workers proved gone); 5 INCOMPLETE (the
    ceiling was reached; no comparison may be made from it); 6 UNPROVED END (a worker could not be proved gone:
    look in Task Manager before anything else runs). The worst outcome is the one reported.

How it works

  1. The layout. Windows' GetLogicalProcessorInformationEx(RelationAll) returns a buffer of variable-length
     records, each [Relationship (4 bytes), Size (4 bytes), body]. The program walks them by their own Size,
     checking every length against the buffer, and keeps:
       - each core (Relationship 0): its logical processors (two on a core with simultaneous multithreading, SMT)
         and its efficiency class;
       - each level-3 cache (Relationship 2, Level 3): the logical processors that share it, a "cache group";
       - the processor groups (Relationship 4): more than one active group means more than 64 logical
         processors, which this program (and the eventual design) leaves unplaced;
       - each die (Relationship 5) and module (Relationship 7) if Windows reports them;
       - the package (Relationship 3) and NUMA nodes (Relationship 1) for the record.
     Microsoft's enumeration: Core 0, NumaNode 1, Cache 2, Package 3, Group 4, Die 5, NumaNodeEx 6 (a request
     only), Module 7, SharedComputeUnit 8, RelationAll 0xFFFF. The byte offsets used, for 64-bit Windows:
       record:   Relationship +0 (4), Size +4 (4), body +8
       core, package, die, module body: Flags +0 (1), EfficiencyClass +1 (1), GroupCount +22 (2),
                 GroupMask[GroupCount] from +24, each GROUP_AFFINITY 16 bytes: Mask +0 (8), Group +8 (2)
       cache body: Level +0 (1), Type +8 (4), GroupCount +30 (2), GroupMask[...] from +32. Older Windows had
                 Reserved bytes where GroupCount is: a GroupCount of 0 is read as one mask, and reported so.
       group body: ActiveGroupCount +2 (2), GroupInfo[] from +24, each 48 bytes, ActiveProcessorMask at +40 (8)
     A record of a kind not listed is passed over if its Size is sound. Anything else unsound means the layout is
     not trusted, and nothing is placed.

  2. The plan. Only the logical processors the program itself may use count (its own affinity mask, normally all
     of them). Each cache group (restricted to those) is a "domain". Nothing is placed (every worker may run
     anywhere it could before) when: spread is off; there is one worker; the system is not 64-bit Windows; there
     is more than one processor group; the layout is unsound; there are fewer than two domains; or the cores
     differ in efficiency class (Intel processors with performance and efficiency cores: D1, left unplaced).
     Otherwise the workers are dealt over the domains one at a time:
       - first up to each domain's count of physical cores, then up to its count of logical processors (so no
         domain gets a second thread's worth of workers while another still has a free core);
       - in an order that alternates the dies: if Windows reports dies, the first domain of each die in turn,
         then the second of each, and so on; if it does not, the "far-apart" order (the domain numbers with
         their binary digits reversed, which separates neighbours), and the split by die is then said to be
         unverified wherever the domains do not all get the same count.
     Each worker's allowed processors (its affinity mask) are all the logical processors of its domain: Windows
     still decides which of them it runs on. The cap is the project's: the processors the program may use, never
     more than 30.

     Worked example, the owner's Ryzen 9 3900X as AMD builds it (the real numbering is whatever the topology
     command prints; these masks are the expected ones, to be confirmed): 12 cores, 24 logical processors; two
     CCDs, each with two core complexes (CCX) of three cores sharing one 16 MB level-3 cache, so four domains:
         domain 0 = logical processors 0-5    mask 0x00003F   (CCD 0)
         domain 1 = logical processors 6-11   mask 0x000FC0   (CCD 0)
         domain 2 = logical processors 12-17  mask 0x03F000   (CCD 1)
         domain 3 = logical processors 18-23  mask 0xFC0000   (CCD 1)
     Dealing order (dies reported, or far-apart): 0, 2, 1, 3. Workers per domain and per CCD:
         workers  2: 1 0 1 0  -> 1 and 1        workers  9: 3 2 2 2 -> 5 and 4
         workers  4: 1 1 1 1  -> 2 and 2        workers 12: 3 3 3 3 -> 6 and 6 (one worker a physical core)
         workers  6: 2 1 2 1  -> 3 and 3        workers 13: 4 3 3 3 -> 7 and 6 (second threads begin)
         workers  8: 2 2 2 2  -> 4 and 4        workers 24: 6 6 6 6 -> 12 and 12 (the cap)
     With 8 workers each domain has two workers and three cores. Its mask does not reserve a core for a worker:
     whether the two run on separate cores is Windows' choice, which the samples (5. below) observe.
     The owner's Core i5-4670: four cores, one level-3 cache, one domain: nothing is placed, at any count.

  3. Placing a worker (run, spread auto, a placed plan). In this order, for each worker:
       a. the worker starts, ignores Ctrl+C (the parent alone acts on it), sets the four thread variables
          (OMP_NUM_THREADS, OPENBLAS_NUM_THREADS, MKL_NUM_THREADS, NUMEXPR_NUM_THREADS) to 1 if they are not
          already, as the project does, and reports its own process ID, its own allowed processors, the
          variables as it found them, and whether NumPy was already loaded; it imports nothing numerical yet;
       b. the parent requires that the process ID of the handle it owns (GetProcessId on the worker's
          multiprocessing sentinel, which on Windows is the process handle CreateProcess returned), the ID
          multiprocessing recorded, and the ID the worker reported are one and the same. If not, the run is
          FAILED at once: no placement is tried by any other means;
       c. the parent requires the planned mask to lie within its own allowed processors and the worker's, sets
          it on that handle (SetProcessAffinityMask), and reads it back from the same handle;
       d. the worker, told to go on, reads its own allowed processors, imports NumPy, reads them again, and
          reports them with threadpoolctl's description of the loaded numerical libraries (read only; UNKNOWN if
          threadpoolctl is not installed);
       e. a worker is VERIFIED only if the set call succeeded and all three readings equal the plan. Any other
          outcome is UNVERIFIED, with its reason, and the run is FAILED before any task is given out.
     With spread off, or a plan that places nothing, no set call is made at all, and the worker's allowed
     processors must equal what it inherited at every reading. The APPLIED section is printed, flushed, before
     the first task is given out.

  4. The work. Task t is fixed by t alone: a pure-Python loop, an exact integer matrix product and a short chain
     of floating-point products (NumPy, one thread), with two known answers checked in the worker against
     separate pure-Python formulas. Its result bytes (fixed type, shape and byte order) give the task's SHA-256;
     the run's aggregate SHA-256 is over the task digests in task order, so it does not depend on which worker did
     which task, on the timing, or on any process ID. Two runs are comparable only for the same task set.

  5. Observation. Each worker samples the logical processor it is running on (GetCurrentProcessorNumberEx) at the
     start and end of each task, with the time. These are point samples of one thread: they show a placement
     being kept (a sample outside the worker's mask would be a fault), not that a core was or was not shared.
     The CPU time each worker used is recorded as information only: a CPU-to-elapsed ratio near 1 does not prove
     one thread.

  6. Ending. Normally the parent asks each worker to stop, the worker reports its last readings and returns, and
     the parent waits for each process to end. A worker that fails (dies, sends something unexpected, or holds a
     task longer than --task-limit) makes the run FAILED; the owner's Ctrl+C makes it STOPPED; in both, no more
     tasks are given out, every worker is asked to stop, and a worker still alive after a bounded wait is ended
     through its own handle (Process.terminate), then waited for. Only this program's own workers are ever
     ended, only in those two cases, and only through the handles it holds. When the --ceiling is reached, no more
     tasks are given out, the tasks being done are allowed to finish (each within --task-limit), and the run is
     INCOMPLETE. A worker that cannot be proved gone makes the run UNPROVED END. Nothing is retried, and nothing
     runs after a STOP until the owner has reviewed it.

What it must not be assumed to do
    It does not prove that spreading lowers any temperature: the owner reads the temperatures. It does not prove
    anything about the project's own calculations, only about this invented work. A mask allows processors; it does
    not reserve a core. It does not control any temperature and reads none.

What it uses
    The standard library (ctypes for the Windows calls), NumPy in the workers only, threadpoolctl if installed
    (read only). Nothing of the project.

What uses it
    The owner and the local runner, by commands the reviewer has reviewed and the owner has authorised, one at a
    time.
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
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

PROGRAM_VERSION = 'worker_spreading_probe v0.1 (5-6 December 2026)'

# The four variables the project sets to 1 before any numerical import (research/__init__.py).
THREAD_VARIABLES = ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS')

# The project's worker cap (research/settings.py check_workers): the usable processors, never above 30.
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
GROUP_ACTIVE_COUNT, GROUP_INFOS, GROUP_INFO_SIZE, GROUP_INFO_MASK = 2, 24, 48, 40

# Bounded waits (seconds): every wait of the run has one.
START_LIMIT = 60.0                    # a worker's first report after it is started
IMPORT_LIMIT = 120.0                  # a worker's report after its numerical import
STOP_LIMIT = 30.0                     # a worker's last report and end after it is asked to stop
END_LIMIT = 15.0                      # a process's end after it was ended through its handle
POLL = 0.25                           # how long the parent waits at a time, so that it sees Ctrl+C promptly

# The invented work (fixed: changing any of these changes every digest).
PY_STEPS = 1_200_000                   # the pure-Python loop's length
MATRIX = 160                          # the matrices' size
FLOAT_ROUNDS = 24                     # the floating-point chain's length
LCG_MODULUS = (1 << 61) - 1           # a Mersenne prime
LCG_MULTIPLIER = 437799614237992725 % LCG_MODULUS
LCG_INCREMENT = 1442695040888963407 % LCG_MODULUS

# A test-only hook, read by a worker: "exit:N" makes it end itself at task N, "hang:N" makes it hang there and
# ignore the request to stop (to prove the failure and force-end paths). Never set on the owner's PCs: the reviewed
# commands do not set it.
TEST_FAIL_VARIABLE = 'WORKER_SPREADING_TEST_FAIL_TASK'


def say(text: str = '') -> None:
    """Print one line and flush it at once (the owner and the runner see each line as it happens)."""
    print(text, flush=True)


def bits_of(mask: int) -> list:
    """The logical processor numbers in a mask: [0, 1, 2] for 0b111."""
    return [index for index in range(mask.bit_length()) if mask >> index & 1]


def mask_words(mask: int) -> str:
    """A mask in hexadecimal with its processors as ranges: '0x00003F (0-5)'."""
    numbers, parts, start = bits_of(mask), [], None
    for position, number in enumerate(numbers):
        if start is None:
            start = number
        if position + 1 == len(numbers) or numbers[position + 1] != number + 1:
            parts.append(f'{start}' if start == number else f'{start}-{number}')
            start = None
    return f'0x{mask:06X} ({", ".join(parts) or "none"})'


# ----------------------------------------------------------------------------------------------------------------
# 1. The layout
# ----------------------------------------------------------------------------------------------------------------

@dataclass
class Layout:
    """What the parser found, and whether it can be trusted for placement.

    cores, caches_l3, dies, modules, packages: lists of masks in processor group 0 (one mask each).
    efficiency: each core's efficiency class, in the order of cores. groups: the active processor groups' masks.
    records: a count of records by kind. notes: things worth saying that are not faults (for example a cache record
    read in its older form). problems: faults; any problem means nothing is placed."""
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
            if body + PROCESSOR_MASKS > end:
                layout.problems.append(f'{where}: a {name} record too short ({size} bytes)')
            else:
                flags, efficiency = struct.unpack_from('<BB', buffer, body)
                (count,) = struct.unpack_from('<H', buffer, body + PROCESSOR_GROUP_COUNT)
                masks = read_group_masks(buffer, body + PROCESSOR_MASKS, count, end, where, layout)
                if len(masks) > 1 or any(group != 0 for group, _ in masks):
                    layout.problems.append(f'{where}: a {name} outside processor group 0 or in several groups')
                elif masks:
                    mask = masks[0][1]
                    if relation == RELATION_CORE:
                        layout.cores.append(mask)
                        layout.efficiency.append(efficiency)
                        if bool(flags & 1) != (len(bits_of(mask)) > 1):
                            layout.notes.append(f'{where}: core flags {flags} do not match its '
                                                f'{len(bits_of(mask))} logical processors')
                    elif relation == RELATION_PACKAGE:
                        layout.packages.append(mask)
                    elif relation == RELATION_DIE:
                        layout.dies.append(mask)
                    else:
                        layout.modules.append(mask)
        elif relation == RELATION_CACHE:
            if body + CACHE_MASKS + GROUP_AFFINITY_SIZE > end:
                layout.problems.append(f'{where}: a cache record too short ({size} bytes)')
            else:
                level = buffer[body]
                (count,) = struct.unpack_from('<H', buffer, body + CACHE_GROUP_COUNT)
                if count == 0:
                    count = 1
                    if level == 3:
                        layout.notes.append(f'{where}: a level-3 cache record in the older form (GroupCount 0, '
                                            f'read as one mask)')
                masks = read_group_masks(buffer, body + CACHE_MASKS, count, end, where, layout)
                if level == 3:
                    if len(masks) != 1 or masks[0][0] != 0:
                        layout.problems.append(f'{where}: a level-3 cache outside processor group 0 or in several '
                                               f'groups')
                    elif masks:
                        layout.caches_l3.append(masks[0][1])
        elif relation == RELATION_GROUP:
            if body + GROUP_INFOS > end:
                layout.problems.append(f'{where}: a group record too short ({size} bytes)')
            else:
                (active,) = struct.unpack_from('<H', buffer, body + GROUP_ACTIVE_COUNT)
                if body + GROUP_INFOS + active * GROUP_INFO_SIZE > end:
                    layout.problems.append(f'{where}: {active} group entries do not fit in the record')
                else:
                    for index in range(active):
                        (mask,) = struct.unpack_from('<Q', buffer, body + GROUP_INFOS + index * GROUP_INFO_SIZE
                                                     + GROUP_INFO_MASK)
                        layout.groups.append(mask)
        offset, number = end, number + 1
    check_layout(layout)
    return layout


def check_layout(layout: Layout) -> None:
    """Add a problem for every way the records do not make one consistent layout of processor group 0."""
    if len(layout.groups) != 1:
        layout.problems.append(f'{len(layout.groups)} active processor groups (exactly one is needed)')
        return
    whole = layout.groups[0]
    for kind, masks, must_cover in (('core', layout.cores, True), ('level-3 cache', layout.caches_l3, True),
                                    ('die', layout.dies, bool(layout.dies))):
        seen = 0
        for mask in masks:
            if mask == 0 or mask & seen or mask & ~whole:
                layout.problems.append(f'a {kind} mask {mask_words(mask)} is empty, overlaps another or lies '
                                       f'outside the group')
            seen |= mask
        if must_cover and seen != whole:
            layout.problems.append(f'the {kind} records cover {mask_words(seen)}, not the group\'s '
                                   f'{mask_words(whole)}')
    for core in layout.cores:
        holding = [cache for cache in layout.caches_l3 if core & cache]
        if len(holding) != 1 or core & ~holding[0]:
            layout.problems.append(f'core {mask_words(core)} is not within exactly one level-3 cache')
    for cache in layout.caches_l3:
        if layout.dies and not any(cache & ~die == 0 for die in layout.dies):
            layout.problems.append(f'level-3 cache {mask_words(cache)} is not within one die')


def describe_layout(layout: Layout) -> list:
    """The layout in lines of text."""
    lines = ['records: ' + ', '.join(f'{name} {count}' for name, count in sorted(layout.records.items()))]
    lines.append(f'processor groups: {len(layout.groups)}' + (f'; group 0: {mask_words(layout.groups[0])}'
                                                                 if layout.groups else ''))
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


def lowest(mask: int) -> int:
    """The lowest logical processor number of a mask (for ordering)."""
    return (mask & -mask).bit_length()


# ----------------------------------------------------------------------------------------------------------------
# 2. The plan
# ----------------------------------------------------------------------------------------------------------------

@dataclass
class Plan:
    """A plan for a worker count. placed: whether any worker is given a mask. masks: each worker's mask (or None
    for every worker when nothing is placed). domains: the domains' masks; counts: workers per domain; die_counts:
    workers per die (or None); words: one line saying it."""
    workers: int
    placed: bool
    masks: list
    domains: list
    counts: list
    die_counts: list | None
    words: str


def far_apart_order(count: int) -> list:
    """The domain numbers 0..count-1 in the far-apart order: each number's binary digits reversed, in rising
    order of that reversal. 2 -> [0, 1]; 3 -> [0, 2, 1]; 4 -> [0, 2, 1, 3]; 8 -> [0, 4, 2, 6, 1, 5, 3, 7].
    Neighbouring numbers (the likeliest to share a die when Windows does not say) are separated."""
    width = max(1, (count - 1).bit_length())
    reversed_numbers = sorted(range(2 ** width), key=lambda number: int(format(number, f'0{width}b')[::-1], 2))
    return [number for number in reversed_numbers if number < count]


def worker_cap(layout: Layout | None, usable: int) -> int:
    """The project's cap: the processors this program may use, never above 30."""
    return min(len(bits_of(usable)) if usable else (os.cpu_count() or 1), CAP_LIMIT)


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
    if dies and None not in die_of:
        by_die = [[index for index, die in enumerate(die_of) if die == number] for number in range(len(dies))]
        order = [members[position] for position in range(max(len(members) for members in by_die))
                 for members in by_die if position < len(members)]
    else:
        dies, order = [], far_apart_order(len(domains))
    counts, dealt = [0] * len(domains), []
    for capacity in (physical, logical):
        progressed = True
        while len(dealt) < workers and progressed:
            progressed = False
            for domain in order:
                if len(dealt) < workers and counts[domain] < capacity[domain]:
                    counts[domain] += 1
                    dealt.append(domain)
                    progressed = True
    if len(dealt) != workers:
        return not_placed(workers, 'the cache groups cannot hold this many workers')
    masks = [domains[domain] for domain in dealt]
    if dies:
        die_counts = [sum(counts[index] for index in range(len(domains)) if die_of[index] == number)
                      for number in range(len(dies))]
        split = 'by die (reported by Windows): ' + ' and '.join(str(count) for count in die_counts)
    else:
        die_counts = None
        split = ('by die: not reported by Windows; every cache group has the same count' if len(set(counts)) == 1
                 else 'by die: not reported by Windows; the split by die is UNVERIFIED')
    words = (f'workers {workers}: per cache group {" ".join(str(count) for count in counts)}; {split}')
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
        """The raw RelationAll buffer. Raises OSError with Windows' error number if it cannot be read."""
        length = self.wintypes.DWORD(0)
        for _ in range(3):                                    # the size can grow between calls; a few tries only
            buffer = self.ctypes.create_string_buffer(max(length.value, 1))
            if self.kernel.GetLogicalProcessorInformationEx(RELATION_ALL, buffer, self.ctypes.byref(length)):
                return buffer.raw[:length.value]
            error = self.ctypes.get_last_error()
            if error != 122:                                  # ERROR_INSUFFICIENT_BUFFER
                raise OSError(error, f'GetLogicalProcessorInformationEx failed (error {error})')
        raise OSError(122, 'GetLogicalProcessorInformationEx: the buffer size kept changing')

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
        """Set a process's mask through a handle. Returns 0 if Windows accepted it, else its error number."""
        if self.kernel.SetProcessAffinityMask(handle, mask):
            return 0
        return self.ctypes.get_last_error() or -1

    def process_id(self, handle) -> int:
        """The process ID of a handle (0 if Windows refuses; the error is then in the caller's reading)."""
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
    """This process's allowed logical processors as a mask: Windows' if available, else the Linux call (used in
    the cloud's tests only), else None."""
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
    """Task t of the invented work. Returns its digest and its two known-answer checks. One thread of NumPy is
    used (the four variables are 1 by then)."""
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
             and int(round(float(product.sum()))) == known_product_total(task)
             and float(product.sum()).is_integer())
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
        if os.environ.get(name) != '1':
            os.environ[name] = '1'
    windows = windows_or_none()
    fail_at = os.environ.get(TEST_FAIL_VARIABLE)
    pipe.send(('ready', {'pid': os.getpid(), 'mask': own_mask_anywhere(windows), 'variables_found': found,
                         'numpy_at_entry': numpy_at_entry, 'libraries_before_import': thread_libraries()}))
    message = pipe.recv()
    if message[0] != 'go':
        return
    before_import = own_mask_anywhere(windows)
    import numpy
    after_import = own_mask_anywhere(windows)
    pipe.send(('applied', {'mask_before_import': before_import, 'mask_after_import': after_import,
                           'numpy': numpy.__version__, 'libraries': thread_libraries()}))
    cpu_start = time.process_time()
    while True:
        message = pipe.recv()
        if message[0] == 'stop':
            pipe.send(('final', {'mask_after_work': own_mask_anywhere(windows), 'libraries': thread_libraries(),
                                 'cpu_seconds': time.process_time() - cpu_start}))
            return
        task = message[1]
        if fail_at is not None and fail_at.split(':')[1] == str(task):
            if fail_at.startswith('exit:'):
                os._exit(7)                                    # the test-only planted failure
            time.sleep(3600)                                   # the test-only planted hang
        started, cpu = time.monotonic(), time.process_time()
        where_start = windows.where() if windows else None
        result = do_task(task, numpy)
        where_end = windows.where() if windows else None
        result.update({'task': task, 'wall': time.monotonic() - started, 'cpu': time.process_time() - cpu,
                       'samples': [[started, where_start], [time.monotonic(), where_end]]})
        pipe.send(('result', result))


# ----------------------------------------------------------------------------------------------------------------
# The run
# ----------------------------------------------------------------------------------------------------------------

class OwnerStop:
    """Notes the owner's Ctrl+C instead of raising, so that the parent can end the run in good order."""

    def __init__(self) -> None:
        self.asked = False
        self.previous = signal.signal(signal.SIGINT, self.note)

    def note(self, *_) -> None:
        """The signal handler."""
        if not self.asked:
            say('Ctrl+C: the owner has asked the run to stop; no more tasks will be given out.')
        self.asked = True

    def restore(self) -> None:
        """Put the previous handler back."""
        signal.signal(signal.SIGINT, self.previous)


@dataclass
class Worker:
    """A worker as the parent sees it."""
    index: int
    process: object
    pipe: object
    report: dict = field(default_factory=dict)
    task: int | None = None
    task_since: float = 0.0
    done: int = 0
    status: str = ''
    alive_reason: str = ''


def receive(worker: Worker, expected: str, limit: float, owner: OwnerStop) -> dict:
    """The next message of a worker, which must be of the kind expected, within limit seconds. Raises RuntimeError
    with the reason otherwise (or if the owner stops)."""
    deadline = time.monotonic() + limit
    while time.monotonic() < deadline:
        if owner.asked:
            raise RuntimeError('the owner stopped the run')
        ready = multiprocessing.connection.wait([worker.pipe, worker.process.sentinel], timeout=POLL)
        if worker.pipe in ready:
            try:
                message = worker.pipe.recv()
            except (EOFError, OSError):
                worker.process.join(1.0)
                raise RuntimeError(f'worker {worker.index} ended (exit code {worker.process.exitcode}) before '
                                   f'its {expected!r}') from None
            if message[0] != expected:
                raise RuntimeError(f'worker {worker.index} sent {message[0]!r}, not {expected!r}')
            return message[1]
        if worker.process.sentinel in ready:
            worker.process.join(1.0)                  # a moment for the system to report how it ended
            raise RuntimeError(f'worker {worker.index} ended (exit code {worker.process.exitcode}) before its '
                               f'{expected!r}')
    raise RuntimeError(f'worker {worker.index} sent no {expected!r} within {limit:.0f} s')


def end_workers(workers: list, force: bool) -> list:
    """Ask every worker to stop, wait (bounded) for its last report and its end; with force (a failure or the
    owner's stop), end a worker still alive through its own handle and wait again. Returns the indices of
    workers not proved gone."""
    for worker in workers:
        if worker.process.is_alive():
            try:
                worker.pipe.send(('stop',))
            except (OSError, ValueError):
                pass
    deadline = time.monotonic() + STOP_LIMIT
    for worker in workers:
        while worker.process.is_alive() and time.monotonic() < deadline:
            try:
                if worker.pipe.poll(POLL):
                    kind, body = worker.pipe.recv()
                    if kind == 'final':
                        worker.report['final'] = body
                    elif kind == 'result':
                        worker.report.setdefault('late_results', []).append(body.get('task'))
            except (EOFError, OSError):
                worker.process.join(POLL)
    unproved = []
    for worker in workers:
        worker.process.join(max(0.0, deadline - time.monotonic()))
        if worker.process.is_alive() and force:
            say(f'worker {worker.index}: still running after {STOP_LIMIT:.0f} s; ended through its own handle')
            worker.process.terminate()
            worker.process.join(END_LIMIT)
        if worker.process.is_alive():
            unproved.append(worker.index)
            say(f'worker {worker.index}: NOT PROVED GONE (process ID {worker.process.pid})')
        else:
            worker.report['exit_code'] = worker.process.exitcode
    return unproved


def check_identity_and_place(windows, worker: Worker, plan_mask, parent_mask) -> tuple:
    """Steps 3b and 3c of the header for one worker. Returns (outcome, words, record): outcome 'ok' to go on,
    'identity' for an identity fault (the run must fail at once)."""
    ready = worker.report['ready']
    record = {'pid_recorded': worker.process.pid, 'pid_reported': ready['pid'], 'mask_inherited': ready['mask']}
    if windows is not None:
        record['pid_of_handle'] = windows.process_id(worker.process.sentinel)
        if not record['pid_of_handle'] == worker.process.pid == ready['pid']:
            return 'identity', (f'worker {worker.index}: IDENTITY FAULT: handle {record["pid_of_handle"]}, recorded '
                                f'{worker.process.pid}, reported {ready["pid"]}'), record
    elif worker.process.pid != ready['pid']:
        return 'identity', f'worker {worker.index}: IDENTITY FAULT: recorded {worker.process.pid}, reported ' \
                           f'{ready["pid"]}', record
    if plan_mask is None:
        record['set'] = 'not called'
        return 'ok', '', record
    inherited = ready['mask'] or 0
    if plan_mask & ~parent_mask or plan_mask & ~inherited:
        record['set'] = 'not called: the plan is not within the parent\'s and the worker\'s allowed processors'
        return 'ok', '', record
    error = windows.set_mask(worker.process.sentinel, plan_mask)
    record['set'] = 'accepted' if error == 0 else f'refused (error {error})'
    try:
        record['mask_parent_readback'] = windows.masks(worker.process.sentinel)[0]
    except OSError as fault:
        record['mask_parent_readback'] = f'unreadable (error {fault.errno})'
    return 'ok', '', record


def judge_placement(worker: Worker, plan_mask) -> str:
    """Step 3e of the header: VERIFIED, NOT PLACED or UNVERIFIED (with the reason) for one worker."""
    record, applied = worker.report['placement'], worker.report['applied']
    readings = [applied['mask_before_import'], applied['mask_after_import']]
    if plan_mask is None:
        inherited = record['mask_inherited']
        if record['set'] != 'not called':
            return 'UNVERIFIED: a set call was made though nothing was to be placed'
        if any(reading != inherited for reading in readings):
            return 'UNVERIFIED: its allowed processors changed though nothing was placed'
        return 'NOT PLACED (as planned)'
    if record['set'] != 'accepted':
        return f'UNVERIFIED: set {record["set"]}'
    readings.insert(0, record.get('mask_parent_readback'))
    if any(reading != plan_mask for reading in readings):
        return 'UNVERIFIED: a reading differs from the plan (' + ', '.join(
            mask_words(reading) if isinstance(reading, int) else str(reading) for reading in readings) + ')'
    return 'VERIFIED'


def run(arguments) -> int:
    """The run command (S, A or B). Returns the exit code."""
    previous = {name: os.environ.get(name) for name in THREAD_VARIABLES}
    for name in THREAD_VARIABLES:                              # as the project's package does, before any spawn
        os.environ[name] = '1'
    numpy_loaded = 'numpy' in sys.modules
    windows = windows_or_none()
    started_at = datetime.now()
    clock = time.monotonic()
    record = {'program': PROGRAM_VERSION, 'program_sha256': program_digest(), 'command': 'run',
              'arguments': vars(arguments), 'started': started_at.isoformat(timespec='seconds'),
              'environment': environment_record(), 'parent_variables_found': previous,
              'parent_numpy_at_entry': numpy_loaded}
    layout, usable = None, own_mask_anywhere(windows) or 0
    if windows is not None:
        try:
            layout = parse_layout(windows.layout_buffer())
        except OSError as fault:
            say(f'the layout could not be read: {fault}')
    cap = worker_cap(layout, usable)
    if not 2 <= arguments.workers <= cap:
        say(f'REFUSED: --workers {arguments.workers}: a run needs 2 to {cap} workers on this PC')
        return REFUSED
    if arguments.tasks < 1:
        say('REFUSED: --tasks must be 1 or more')
        return REFUSED
    plan = make_plan(layout, usable, arguments.workers, arguments.spread, windows is not None)
    record['plan'] = {'words': plan.words, 'masks': plan.masks, 'counts': plan.counts}
    say(f'{PROGRAM_VERSION}; run {arguments.label or ""}'.rstrip())
    say(f'AVAILABLE: this program may use {mask_words(usable) if usable else "unknown"}; cap {cap}; layout '
        + ('read and consistent' if layout and not layout.problems else 'not available or not consistent'))
    say(f'REQUESTED: workers {arguments.workers}, spread {arguments.spread}, tasks {arguments.tasks}, ceiling '
        f'{arguments.ceiling:.0f} s, task limit {arguments.task_limit:.0f} s')
    say(f'PLAN: {plan.words}')
    owner = OwnerStop()
    context = multiprocessing.get_context('spawn')
    workers, outcome, reasons = [], COMPLETE, []
    digests, task_records, known_failures = {}, [], []
    try:
        for index in range(arguments.workers):
            near, far = context.Pipe()
            process = context.Process(target=worker_main, args=(far, index), name=f'probe-worker-{index}')
            process.start()
            far.close()
            workers.append(Worker(index, process, near))
        for worker in workers:
            worker.report['ready'] = receive(worker, 'ready', START_LIMIT, owner)
        for worker in workers:
            verdict, words, placement = check_identity_and_place(windows, worker, plan.masks[worker.index], usable)
            worker.report['placement'] = placement
            if verdict == 'identity':
                raise RuntimeError(words)
        for worker in workers:
            worker.pipe.send(('go',))
        for worker in workers:
            worker.report['applied'] = receive(worker, 'applied', IMPORT_LIMIT, owner)
            worker.status = judge_placement(worker, plan.masks[worker.index])
        say('APPLIED:')
        for worker in workers:
            applied, ready = worker.report['applied'], worker.report['ready']
            planned = plan.masks[worker.index]
            say(f'  worker {worker.index} (process {ready["pid"]}): {worker.status}; planned '
                f'{mask_words(planned) if planned else "none"}; numpy {applied["numpy"]}; libraries '
                f'{short_libraries(applied["libraries"])}; NumPy loaded at entry: {ready["numpy_at_entry"]}')
        unverified = [worker.index for worker in workers if worker.status.startswith('UNVERIFIED')]
        if unverified:
            raise RuntimeError(f'workers {unverified} are not as planned: no task is given out')
        say('TASKS: given out now.')
        pending, dispatch_open = list(range(arguments.tasks)), True
        while True:
            now = time.monotonic()
            if dispatch_open and (owner.asked or now - clock >= arguments.ceiling):
                dispatch_open = False
                if not owner.asked:
                    outcome = INCOMPLETE
                    reasons.append(f'the ceiling of {arguments.ceiling:.0f} s was reached')
                    say(f'CEILING: {arguments.ceiling:.0f} s reached; the tasks being done may finish.')
            for worker in workers:
                if worker.task is None and dispatch_open and pending:
                    worker.task, worker.task_since = pending.pop(0), time.monotonic()
                    worker.pipe.send(('task', worker.task))
            busy = [worker for worker in workers if worker.task is not None]
            if owner.asked:
                raise RuntimeError('the owner stopped the run')
            if not busy:
                break
            for worker in busy:
                if time.monotonic() - worker.task_since > arguments.task_limit:
                    raise RuntimeError(f'worker {worker.index} held task {worker.task} longer than '
                                       f'{arguments.task_limit:.0f} s')
            ready = multiprocessing.connection.wait([worker.pipe for worker in busy]
                                                    + [worker.process.sentinel for worker in busy], timeout=POLL)
            for worker in busy:
                if worker.pipe in ready:
                    try:
                        kind, body = worker.pipe.recv()
                    except (EOFError, OSError):
                        worker.process.join(1.0)
                        raise RuntimeError(f'worker {worker.index} ended (exit code {worker.process.exitcode}) '
                                           f'during task {worker.task}') from None
                    if kind != 'result' or body.get('task') != worker.task:
                        raise RuntimeError(f'worker {worker.index} sent {kind!r} for task {body.get("task")}')
                    digests[body['task']] = body['digest']
                    if not body['known']:
                        known_failures.append(body['task'])
                    body['worker'] = worker.index
                    task_records.append(body)
                    worker.task, worker.done = None, worker.done + 1
                elif worker.process.sentinel in ready:
                    worker.process.join(1.0)                  # a moment for the system to report how it ended
                    raise RuntimeError(f'worker {worker.index} ended (exit code {worker.process.exitcode}) during '
                                       f'task {worker.task}')
        if known_failures:
            outcome = FAILED
            reasons.append(f'known-answer check failed in tasks {known_failures[:10]}')
        unproved = end_workers(workers, force=False)
    except RuntimeError as fault:
        stopped = owner.asked
        outcome = STOPPED if stopped else FAILED
        reasons.append(str(fault))
        say(('STOPPED: ' if stopped else 'FAILED: ') + str(fault))
        unproved = end_workers(workers, force=True)
    finally:
        owner.restore()
    if unproved:
        outcome = UNPROVED_END
        reasons.append(f'workers {unproved} not proved gone')
    elapsed = time.monotonic() - clock
    say(f'RESULT: {OUTCOME_WORDS[outcome]}' + (f' ({"; ".join(reasons)})' if reasons else ''))
    endings = ', '.join(f'worker {worker.index} exit {worker.report.get("exit_code")}' for worker in workers)
    say(f'ended: {endings or "no worker was started"}')
    complete = sorted(digests) == list(range(arguments.tasks))
    whole = aggregate(digests) if digests else None
    say(f'tasks done {len(digests)} of {arguments.tasks}; aggregate SHA-256 '
        + (whole if complete else f'{whole} (INCOMPLETE task set: not for comparison)'))
    say(f'elapsed {elapsed:.1f} s' + timing_words(task_records, arguments.workers))
    observation = observe(task_records, workers, plan, layout)
    for line in observation['lines']:
        say(line)
    record.update({'outcome': OUTCOME_WORDS[outcome], 'reasons': reasons, 'elapsed': elapsed,
                   'tasks_complete': complete, 'aggregate': whole, 'digests': {str(t): d for t, d in digests.items()},
                   'workers': [{'index': w.index, 'status': w.status, 'done': w.done, **w.report} for w in workers],
                   'tasks': task_records, 'observation': observation['summary'],
                   'work': {'py_steps': PY_STEPS, 'matrix': MATRIX, 'float_rounds': FLOAT_ROUNDS}})
    write_record(arguments.out, 'run', record)
    return outcome


def short_libraries(libraries) -> str:
    """threadpoolctl's description in a few words."""
    if isinstance(libraries, str):
        return libraries
    return '; '.join(f'{entry.get("internal_api")} {entry.get("version")} threads {entry.get("num_threads")}'
                     for entry in libraries) or 'none reported'


def timing_words(tasks: list, workers: int) -> str:
    """The tasks' times, and what they suggest for a run of about 8 minutes (a suggestion only: the owner fixes
    the count)."""
    if not tasks:
        return ''
    walls = sorted(task['wall'] for task in tasks)
    median = walls[len(walls) // 2]
    cpu = sum(task['cpu'] for task in tasks) / max(sum(task['wall'] for task in tasks), 1e-9)
    suggestion = int(480 * workers / median) if median > 0 else 0
    return (f'; task time median {median:.2f} s (shortest {walls[0]:.2f}, longest {walls[-1]:.2f}); CPU to wall '
            f'{cpu:.2f} (information only); about {suggestion} tasks would keep {workers} workers busy for 8 '
            f'minutes at this median (a suggestion: the owner fixes the count)')


def observe(tasks: list, workers: list, plan: Plan, layout: Layout | None) -> dict:
    """What the samples show (see the header, "How it works", 5)."""
    lines, outside, per_worker = [], 0, {}
    core_of = {}
    for index, core in enumerate(layout.cores if layout else []):
        for number in bits_of(core):
            core_of[number] = index
    samples = []
    for task in tasks:
        mask = plan.masks[task['worker']] if plan.placed else None
        for moment, where in task['samples']:
            if where is None:
                continue
            group, number = where
            per_worker.setdefault(task['worker'], set()).add(number)
            if mask is not None and (group != 0 or not mask >> number & 1):
                outside += 1
            samples.append((moment, task['worker'], core_of.get(number)))
    near = 0
    samples.sort()
    for position, (moment, worker, core) in enumerate(samples):
        for later, other, other_core in samples[position + 1:]:
            if later - moment > 0.05:
                break
            if other != worker and core is not None and core == other_core:
                near += 1
    if samples:
        lines.append(f'SAMPLES: {len(samples)}; outside the worker\'s planned mask {outside}; pairs of samples from '
                     f'two workers on one core within 50 ms {near} (an indication only, not proof of sharing)')
        for worker, numbers in sorted(per_worker.items()):
            lines.append(f'  worker {worker}: ran on logical processors {sorted(numbers)}')
    else:
        lines.append('SAMPLES: none (not Windows)')
    return {'lines': lines, 'summary': {'samples': len(samples), 'outside_mask': outside, 'near_same_core': near,
                                        'per_worker': {str(k): sorted(v) for k, v in per_worker.items()}}}


# ----------------------------------------------------------------------------------------------------------------
# Topology, compare, the record, and the self-test
# ----------------------------------------------------------------------------------------------------------------

def topology(arguments) -> int:
    """The topology command (P). Returns the exit code."""
    windows = windows_or_none()
    record = {'program': PROGRAM_VERSION, 'program_sha256': program_digest(), 'command': 'topology',
              'started': datetime.now().isoformat(timespec='seconds'), 'environment': environment_record()}
    say(f'{PROGRAM_VERSION}; topology (read only: no worker is started, nothing numerical is imported)')
    for key, value in record['environment'].items():
        say(f'{key}: {value}')
    if windows is None:
        say('REFUSED: this is not 64-bit Windows: there is no layout to read')
        write_record(arguments.out, 'topology', record)
        return REFUSED
    try:
        buffer = windows.layout_buffer()
        process_mask, system_mask = windows.own_masks()
    except OSError as fault:
        say(f'REFUSED: {fault}')
        write_record(arguments.out, 'topology', record)
        return REFUSED
    layout = parse_layout(buffer)
    say(f'this program may use {mask_words(process_mask)}; the system: {mask_words(system_mask)}')
    for line in describe_layout(layout):
        say(line)
    cap = worker_cap(layout, process_mask)
    say(f'PLANS (spread auto; the cap here is {cap}):')
    plans = []
    for count in range(1, cap + 1):
        plan = make_plan(layout, process_mask, count, 'auto', True)
        plans.append({'words': plan.words, 'masks': plan.masks})
        say(f'  {plan.words}')
    say(f'  workers {cap + 1}: REFUSED (more than the cap of {cap})')
    say(f'raw buffer ({len(buffer)} bytes, hexadecimal, 64 bytes a line):')
    for start in range(0, len(buffer), 64):
        say('  ' + buffer[start:start + 64].hex())
    record.update({'process_mask': process_mask, 'system_mask': system_mask, 'raw_buffer_hex': buffer.hex(),
                   'layout': describe_layout(layout), 'problems': layout.problems, 'cap': cap, 'plans': plans})
    write_record(arguments.out, 'topology', record)
    say('TOPOLOGY DONE' if not layout.problems else 'TOPOLOGY DONE, with problems (nothing would be placed)')
    return COMPLETE


def compare(arguments) -> int:
    """The compare command. Returns 0 SAME, 1 DIFFERENT, 2 not comparable."""
    first, second = (json.loads(Path(name).read_text(encoding='utf-8')) for name in (arguments.first,
                                                                                       arguments.second))
    for name, data in ((arguments.first, first), (arguments.second, second)):
        if data.get('command') != 'run' or not data.get('tasks_complete'):
            say(f'NOT COMPARABLE: {name} is not a complete run')
            return REFUSED
    if first['work'] != second['work'] or sorted(first['digests']) != sorted(second['digests']):
        say('NOT COMPARABLE: the two runs did not do the same task set')
        return REFUSED
    different = [task for task in sorted(first['digests'], key=int) if first['digests'][task]
                 != second['digests'][task]]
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


def write_record(out: str | None, command: str, record: dict) -> None:
    """Write the run's record as JSON (UTF-8, CRLF) in the working folder, or to --out. A failure is said, never
    hidden, and does not change the outcome already printed."""
    name = out or f'worker_spreading_{command}_{datetime.now():%Y%m%d_%H%M%S}.json'
    try:
        text = json.dumps(record, indent=1, default=str, ensure_ascii=True)
        Path(name).write_bytes(text.replace('\n', '\r\n').encode('ascii') + b'\r\n')
        say(f'record: {Path(name).resolve()}')
    except OSError as fault:
        say(f'RECORD NOT WRITTEN ({fault}); the lines above are the record')


def build_record(relation: int, body: bytes) -> bytes:
    """One record of a layout buffer, for the self-test."""
    return struct.pack('<II', relation, RECORD_HEADER + len(body)) + body


def processor_body(mask: int, flags: int = 0, efficiency: int = 0) -> bytes:
    """A core, package, die or module record's body with one group mask."""
    return (struct.pack('<BBHH16sH', flags, efficiency, 0, 0, bytes(16), 1)
            + struct.pack('<QH6s', mask, 0, bytes(6)))


def cache_body(level: int, mask: int, legacy: bool = False) -> bytes:
    """A cache record's body with one group mask (legacy: GroupCount 0, as older Windows wrote it)."""
    return (struct.pack('<BBHII18sH', level, 16, 64, 1 << 20, 0, bytes(18), 0 if legacy else 1)
            + struct.pack('<QH6s', mask, 0, bytes(6)))


def group_body(mask: int) -> bytes:
    """A group record's body with one active group."""
    count = len(bits_of(mask))
    return (struct.pack('<HH20s', 1, 1, bytes(20)) + struct.pack('<BB38sQ', count, count, bytes(38), mask))


def built_buffer(cores: list, caches: list, dies: list = (), efficiency=None, legacy: bool = False) -> bytes:
    """A whole layout buffer from core masks, level-3 cache masks and die masks."""
    whole = 0
    for core in cores:
        whole |= core
    parts = [build_record(RELATION_GROUP, group_body(whole)), build_record(RELATION_PACKAGE, processor_body(whole))]
    for index, core in enumerate(cores):
        parts.append(build_record(RELATION_CORE, processor_body(core, 1 if len(bits_of(core)) > 1 else 0,
                                                                 efficiency[index] if efficiency else 0)))
        parts.append(build_record(RELATION_CACHE, cache_body(1, core)))
        parts.append(build_record(RELATION_CACHE, cache_body(2, core)))
    parts += [build_record(RELATION_CACHE, cache_body(3, cache, legacy)) for cache in caches]
    parts += [build_record(RELATION_DIE, processor_body(die)) for die in dies]
    return b''.join(parts)


def smt_cores(count: int) -> list:
    """count cores of two logical processors each, numbered as Windows numbers them (0-1, 2-3, ...)."""
    return [0b11 << (2 * index) for index in range(count)]


def selftest(arguments) -> int:
    """The pure logic, offline. Returns 0 if every check passed, 1 otherwise."""
    failures = []

    def check(condition: bool, words: str) -> None:
        if not condition:
            failures.append(words)
            say(f'FAIL: {words}')

    ryzen_caches = [0x3F, 0xFC0, 0x3F000, 0xFC0000]
    ryzen = built_buffer(smt_cores(12), ryzen_caches)
    ryzen_dies = built_buffer(smt_cores(12), ryzen_caches, [0xFFF, 0xFFF000])
    layout = parse_layout(ryzen)
    check(not layout.problems and len(layout.cores) == 12 and len(layout.caches_l3) == 4, '3900X layout parsed')
    expected = {2: [1, 0, 1, 0], 3: [1, 1, 1, 0], 4: [1, 1, 1, 1], 6: [2, 1, 2, 1], 8: [2, 2, 2, 2],
                9: [3, 2, 2, 2], 12: [3, 3, 3, 3], 13: [4, 3, 3, 3], 24: [6, 6, 6, 6]}
    for buffer, words in ((ryzen, 'without dies'), (ryzen_dies, 'with dies')):
        layout = parse_layout(buffer)
        for count in range(1, worker_cap(layout, 0xFFFFFF) + 1):
            plan = make_plan(layout, 0xFFFFFF, count, 'auto', True)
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
        check(worker_cap(layout, 0xFFFFFF) == 24, f'3900X {words}: the cap is 24')
    check(make_plan(parse_layout(ryzen), 0xFFFFFF, 8, 'off', True).placed is False, '3900X: off places nothing')
    check(make_plan(parse_layout(ryzen), 0xFFFFFF, 8, 'auto', False).placed is False, 'not Windows: nothing placed')
    check('UNVERIFIED' in make_plan(parse_layout(ryzen), 0xFFFFFF, 6, 'auto', True).words, '3900X without dies: '
          '6 workers say the die split is unverified')
    check('UNVERIFIED' not in make_plan(parse_layout(ryzen), 0xFFFFFF, 8, 'auto', True).words, '3900X without '
          'dies: 8 workers need no die map')
    i5 = parse_layout(built_buffer([1, 2, 4, 8], [0xF]))
    check(not i5.problems, 'i5 layout parsed')
    for count in range(1, 5):
        check(not make_plan(i5, 0xF, count, 'auto', True).placed, f'i5: {count} workers not placed (one cache)')
    check(worker_cap(i5, 0xF) == 4, 'i5: the cap is 4')
    zen5 = parse_layout(built_buffer(smt_cores(12), [0xFFF, 0xFFF000], [0xFFF, 0xFFF000]))
    check(make_plan(zen5, 0xFFFFFF, 8, 'auto', True).counts == [4, 4], '9900X-like: 8 workers 4 and 4')
    unequal = parse_layout(built_buffer(smt_cores(8), [0xF, 0xFFF0]))
    check(make_plan(unequal, 0xFFFF, 8, 'auto', True).counts == [2, 6], 'unequal groups of 2 and 6 cores: 2 and 6')
    check(make_plan(unequal, 0xFFFF, 10, 'auto', True).counts == [3, 7], 'unequal: 10 -> 3 and 7 (second threads '
                                                                          'only after every core has a worker)')
    restricted = parse_layout(ryzen)
    check(make_plan(restricted, 0x3F | 0x3F000, 4, 'auto', True).counts == [2, 2], 'restricted to two groups: '
                                                                                  '2 and 2')
    check(not make_plan(restricted, 0x3F, 4, 'auto', True).placed, 'restricted to one group: nothing placed')
    mixed = parse_layout(built_buffer([0b1, 0b10, 0b1100, 0b110000], [0b11, 0b111100]))
    check(not mixed.problems and make_plan(mixed, 0b111111, 4, 'auto', True).counts == [2, 2],
          'incomplete SMT (single and double cores): 2 and 2')
    hybrid = parse_layout(built_buffer(smt_cores(4), [0x0F, 0xF0], efficiency=[1, 1, 0, 0]))
    check(not make_plan(hybrid, 0xFF, 4, 'auto', True).placed, 'two efficiency classes: nothing placed (D1)')
    legacy = parse_layout(built_buffer(smt_cores(12), ryzen_caches, legacy=True))
    check(not legacy.problems and len(legacy.caches_l3) == 4 and legacy.notes, 'older cache form read, and noted')
    for words, damaged in (('a Size past the end', ryzen[:-5]),
                           ('a zero Size', struct.pack('<II', RELATION_GROUP, 0) + ryzen[8:]),
                           ('a short header', ryzen + b'\x00\x00\x00')):
        check(bool(parse_layout(damaged).problems), f'damaged buffer refused: {words}')
    overlap = parse_layout(built_buffer(smt_cores(4), [0x0F, 0x3C]))
    check(bool(overlap.problems), 'overlapping caches refused')
    check(far_apart_order(2) == [0, 1] and far_apart_order(3) == [0, 2, 1] and far_apart_order(4) == [0, 2, 1, 3]
          and far_apart_order(8) == [0, 4, 2, 6, 1, 5, 3, 7], 'far-apart orders')
    check(aggregate({1: '00' * 32, 0: '11' * 32}) == aggregate({0: '11' * 32, 1: '00' * 32}), 'aggregate is '
                                                                                             'order-free')
    plan_mask, other = 0x3F, 0xFC0

    def judged(set_words: str, parent, before, after, mask=plan_mask, inherited=0xFFFFFF) -> str:
        """The verdict on a worker whose readings are these."""
        worker = Worker(0, None, None, report={
            'placement': {'set': set_words, 'mask_parent_readback': parent, 'mask_inherited': inherited},
            'applied': {'mask_before_import': before, 'mask_after_import': after}})
        return judge_placement(worker, mask)
    check(judged('accepted', plan_mask, plan_mask, plan_mask) == 'VERIFIED', 'placement: all readings equal')
    check(judged('refused (error 5)', 0xFFFFFF, 0xFFFFFF, 0xFFFFFF).startswith('UNVERIFIED'), 'placement: refused')
    check(judged('accepted', plan_mask, other, plan_mask).startswith('UNVERIFIED'), 'placement: a child reading '
                                                                                    'differs')
    check(judged('accepted', 'unreadable (error 5)', plan_mask, plan_mask).startswith('UNVERIFIED'),
          'placement: the parent cannot read it back')
    check(judged('not called', None, 0xFFFFFF, 0xFFFFFF, mask=None) == 'NOT PLACED (as planned)', 'off: as planned')
    check(judged('accepted', None, 0xFFFFFF, 0xFFFFFF, mask=None).startswith('UNVERIFIED'), 'off: a set call made')
    check(judged('not called', None, plan_mask, 0xFFFFFF, mask=None).startswith('UNVERIFIED'), 'off: the mask '
                                                                                               'changed')
    try:
        import numpy
    except ImportError:
        say('NumPy is not installed here: the task checks are not run')
    else:
        first, second = do_task(3, numpy), do_task(3, numpy)
        check(first['known'] and first['digest'] == second['digest'], 'task 3: known answers and repeatable')
        check(do_task(4, numpy)['digest'] != first['digest'], 'tasks 3 and 4 differ')
    say(f'SELFTEST: {"PASS" if not failures else f"FAIL ({len(failures)})"}')
    return COMPLETE if not failures else DIFFERENT


def main(argv) -> int:
    """The command line. Returns the exit code."""
    parser = argparse.ArgumentParser(prog='worker_spreading_probe.py', description=__doc__.split('\n')[0])
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('topology').add_argument('--out')
    running = commands.add_parser('run')
    running.add_argument('--workers', type=int, required=True)
    running.add_argument('--spread', choices=('auto', 'off'), required=True)
    running.add_argument('--tasks', type=int, required=True)
    running.add_argument('--ceiling', type=float, default=720.0)
    running.add_argument('--task-limit', type=float, default=120.0)
    running.add_argument('--label', default='')
    running.add_argument('--out')
    comparing = commands.add_parser('compare')
    comparing.add_argument('first')
    comparing.add_argument('second')
    commands.add_parser('selftest')
    chosen = parser.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='backslashreplace')
    if chosen.command == 'run' and not (0 < chosen.ceiling <= 3600 and 0 < chosen.task_limit <= 600):
        say('REFUSED: --ceiling must be above 0 and at most 3600 s, --task-limit above 0 and at most 600 s')
        return REFUSED
    return {'topology': topology, 'run': run, 'compare': compare, 'selftest': selftest}[chosen.command](chosen)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
