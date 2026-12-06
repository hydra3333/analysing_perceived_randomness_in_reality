"""Where a job's worker processes run: the processor's layout, the plan of one physical core per worker, and the
placing of one worker (worker spreading, RAT-154).

What this file is for
    On the owner's Ryzen 9 3900X, Windows left to itself put most of a job's worker processes on one of the two
    chiplets, and the probe's records are consistent with two of them often sharing one core's two threads
    (hyperthreads) while other cores idled (consistent with, not proof of, that cause). For the same invented work
    at 8 workers it took 275.8 s unplaced, 235.2 s with each worker held to one level-3 cache group, and 183.2 s with
    each worker held to one physical core, the hotter chiplet peaking at 86.0, 81.8 and 81.0 C (the standalone
    probe's runs A, B and C8). This file
    reads the processor's layout from Windows, plans one physical core for each worker, and places one worker
    through its own process handle. It decides where a calculation runs, never what it computes or the order in
    which the job uses the answers: no result can change because of it.

Which part of the design it carries out
    doc/Predictive_Randomness_Worker_Spreading_Specification_v0_4.md (RAT-154) sections 2 and 4.1. Its pure
    functions are the standalone probe's reviewed ones (exchange/CLAUDE_WEB_TOOLS/worker_spreading/
    worker_spreading_probe.py v0.4, kept also in a_p_r_i_r_DEV/cpu_topology_tester/), carried across with only the
    `core` path of its planner, a check of the usable count, and corrected words; the suite compares every plan with
    the frozen probe's.

How it works
    1. The layout (read_layout, parse_layout). Windows' GetLogicalProcessorInformationEx(RelationAll) gives a
       buffer of variable-length records, each [Relationship (4 bytes), Size (4 bytes), body]. They are walked by
       their own Size, every length checked against the buffer. The byte offsets, for 64-bit Windows (Microsoft's
       pages for PROCESSOR_RELATIONSHIP, CACHE_RELATIONSHIP, GROUP_RELATIONSHIP, PROCESSOR_GROUP_INFO and
       GROUP_AFFINITY):
           record:   Relationship +0 (4), Size +4 (4), body +8
           core, package, die, module body: Flags +0 (1), EfficiencyClass +1 (1), GroupCount +22 (2),
                     GroupMask[GroupCount] from +24, each GROUP_AFFINITY 16 bytes: Mask +0 (8), Group +8 (2)
           cache body: Level +0 (1), GroupCount +30 (2), GroupMask[...] from +32 (a GroupCount of 0, as older
                     Windows writes it, is read as one mask and noted: the i5-4670 gives that)
           group body: ActiveGroupCount +2 (2), GroupInfo[] from +24, each 48 bytes: ActiveProcessorCount +1 (1),
                     ActiveProcessorMask +40 (8)
       Kept: each core's logical processors and efficiency class; each level-3 cache's logical processors (a
       "cache group"); the active processor groups; packages, dies and modules (modules are shown, never used:
       nothing guesses a chiplet from a module or from CPUID). The layout is TRUSTED only if: one active processor
       group, its mask holding its stated count; the cores, the level-3 caches and the packages each cover the
       group without gap or overlap; dies too, if reported; every core inside exactly one level-3 cache; every
       level-3 cache inside one die where dies are reported; the system's allowed processors equal to the group's;
       and the job's own allowed processors non-empty and inside the system's. Any failure makes it untrusted, and
       nothing is placed. Each check guards against a misread buffer or a layout this design does not cover.

    2. When nothing is placed (plan): spread = off; one worker (the job starts no worker process); not 64-bit
       Windows; the layout not trusted; cores of more than one efficiency class (Intel's performance and efficiency
       cores, decision D1); fewer than two level-3 cache groups holding processors the job may use (a one-cache
       processor such as the owner's Core i5-4670); or the job's allowed processors not numbering what Python
       counts as usable (os.process_cpu_count), so that the two views disagree: the count is never widened.

    3. The plan, exactly as the probe v0.4's `core` mode (plan, assign_cores). Domains are the level-3 cache groups
       restricted to the job's allowed processors, numbered by their lowest processor; their far-apart ranks are
       the numbers with their binary digits reversed (2 groups: 0 1; 4: 0 2 1 3; 8: 0 4 2 6 1 5 3 7), which
       separates neighbours. Eligible cores are the cores restricted to the allowed processors; a worker's mask is
       always one whole eligible core (both threads where both are allowed; one where the job was started
       restricted to one), never a part of one. The workers are dealt in two global phases: every worker first
       against each domain's physical capacity (its eligible cores), and only when no domain has any left against
       its logical capacity (its eligible processors). Each worker goes to the credible die with the fewest workers
       among the dies with an open domain (ties: the lowest far-apart rank among that die's open domains), then to
       that die's open domain with the fewest workers (ties: the lowest far-apart rank); without credible die
       records (two or more, each holding whole domains) each domain counts as its own die. Then, in the order
       dealt, each worker takes its domain's eligible core with the fewest workers so far that still has an
       eligible processor to spare, ties by the lowest mask: no core takes a second worker while any core is free.
       Above physical capacity a core takes as many workers as it has eligible processors, and the plan says which.
       The job's own process is not placed (decision D2). Balance is what this dealing makes; with unequal dies or
       groups the counts may legitimately differ by more than one, and the plan says the counts it made.

       Worked example, the owner's Ryzen 9 3900X (its real layout: 12 cores of 2 logical processors; 4 level-3
       cache groups of 3 cores, masks 0x00003F, 0x000FC0, 0x03F000, 0xFC0000; Windows reports no die records, so
       the split by chiplet (CCD) is UNVERIFIED). Core k's mask is 0x3 << 2k.
           workers  cores, in the order dealt          per cache group   by CCD
              2     0 6                                 1 0 1 0           1/1 if groups 0+1 form one CCD
              4     0 6 3 9                             1 1 1 1           2/2 whatever the pairing
              8     0 6 3 9 1 7 4 10                    2 2 2 2           4/4 whatever the pairing
             10     0 6 3 9 1 7 4 10 2 8                3 2 3 2           5/5 if groups 0+1 (or 0+3) pair;
                                                                          6/4 if groups 0+2 pair
             12     every core once                     3 3 3 3           6/6 whatever the pairing
             13     core 0 shared by two                4 3 3 3           above physical capacity
             24     every core shared by two            6 6 6 6           the cap
       At 10 the masks are 0x3, 0x3000, 0xC0, 0xC0000, 0xC, 0xC000, 0x300, 0x300000, 0x30, 0x30000; two cores have
       no worker of the project (unassigned, not reserved). The per-core power the owner measured (cores 0 to 5
       about 6.1 to 6.6 W, cores 6 to 11 about 5.1 W) is consistent with groups 0 and 1 forming one CCD, as AMD
       builds the part; that is evidence, not proof, and nothing here relies on it. "Whatever the pairing" holds
       for this processor's four equal groups, not for processors in general. The owner's Core i5-4670 (4 cores,
       one level-3 cache): nothing is placed at any count.

    4. Placing one worker (identity, place; called by research/work_pool.py after every worker has greeted and
       before anything is sent to any). The handle is the worker's multiprocessing sentinel: on Windows the process
       handle CreateProcess returned, which has PROCESS_ALL_ACCESS. First its process ID (GetProcessId) is compared
       with the one multiprocessing recorded at the start (which the worker's greeting has already matched): a
       failed call is "not placed" and nothing more; a different number is a contradiction, handled by the pool
       without any further use of that handle (work_pool.py). Then the handle's allowed processors are read; the
       planned mask must lie within them and within the job's own, or nothing is set (no mask is ever widened, and
       no refusal by Windows is relied on). Then SetProcessAffinityMask, and the handle's mask is read again.
       VERIFIED: accepted, and read back equal to the plan. UNVERIFIED: accepted, but the read-back differs or could
       not be made (never called "not placed", since the set was accepted). NOT PLACED: not called, or refused,
       with the reason. The mask is a property of the whole worker process, obeyed by every thread it has or
       starts; it is read once, at the start (no monitoring during the run).

What a reading of this file must not assume
    Placement shares the work over the cores and chiplets; it guarantees no temperature. It covers 64-bit Windows,
    one processor group (at most 64 logical processors) and processors whose cores are of one efficiency class; any
    other PC is left unplaced. It never reads a temperature, never changes a setting of the PC, never ends or waits
    for a process, and is never given a handle it did not get from the pool's own worker.

Which of the project's own modules it uses
    None.

What uses it
    research/work_pool.py (identity, place), research/research_job.py and reporting/report_job.py (read_layout,
    plan, and the words of the start lines), and the tests.
"""
from __future__ import annotations

import os
import struct
import sys
from dataclasses import dataclass, field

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

# The verdicts of one worker's placement (the start line APPLIED, and the job log).
VERIFIED, UNVERIFIED, NOT_PLACED, NOT_REACHED = 'VERIFIED', 'UNVERIFIED', 'NOT PLACED', 'NOT REACHED'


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


# ---------------------------------------------------------------------------------------------- 1. the layout

@dataclass
class Layout:
    """What the parser found, and whether it can be trusted.

    cores, caches_l3, dies, modules, packages: lists of masks in processor group 0 (one mask each).
    efficiency: each core's efficiency class, in the order of cores. groups: [(active count, mask)] of the active
    processor groups. records: a count of records by kind. notes: things worth saying that are not faults.
    problems: faults; any problem means the layout is untrusted. process_mask, system_mask: the job's and the
    system's allowed processors (read_layout fills them; None for a buffer parsed alone)."""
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
    process_mask: int | None = None
    system_mask: int | None = None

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
    check what they say. Pure: no system call, so the tests run it on real recorded buffers and built ones."""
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
    """The problems with the job's and the system's allowed processors against the layout."""
    problems = []
    if system_mask != layout.whole():
        problems.append(f'the system\'s allowed processors {mask_words(system_mask)} are not the group\'s '
                        f'{mask_words(layout.whole())}')
    if process_mask == 0 or process_mask & ~system_mask:
        problems.append(f'this job\'s allowed processors {mask_words(process_mask)} are empty or not within the '
                        f'system\'s')
    return problems


# ---------------------------------------------------------------------------------------------- 2. the plan

@dataclass
class Plan:
    """A plan for a worker count. placed: whether any worker is given a mask. masks: each worker's mask (None for
    every worker when nothing is placed). domains: the domains' masks; counts: workers per domain (recomputed from
    the masks); die_counts: workers per credible die (or None); cores: each worker's core number (by Windows' order
    of core records); words: the plan in words (the REQUESTED line); why: the reason nothing is placed ('' if
    placed)."""
    workers: int
    placed: bool
    masks: list
    domains: list
    counts: list
    die_counts: list | None
    cores: list
    words: str
    why: str = ''


def assign_cores(layout: Layout, usable: int, domains: list, dealt: list) -> tuple | None:
    """For each worker, in the order dealt, the eligible core of its domain with the fewest workers so far (ties:
    the lowest mask) that still has an eligible logical processor to spare. Returns (masks, core numbers, workers
    per core mask), or None if a domain ran out (which the dealing's capacities rule out for a trusted layout)."""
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


def not_placed(workers: int, why: str) -> Plan:
    """A plan that places nothing."""
    return Plan(workers, False, [None] * workers, [], [], None, [], f'not placed: {why}', why)


def plan(layout: Layout | None, usable: int, workers: int, spread: str, windows64: bool,
         usable_count: int | None = None) -> Plan:
    """The plan for this many workers (see the header, "How it works", 2 and 3). The count must already be valid.
    usable: the job's allowed processors as a mask; usable_count: the number the pool counts as usable
    (os.process_cpu_count), which must agree with the mask, or nothing is placed."""
    if spread == 'off':
        return not_placed(workers, 'spread = off')
    if workers < 2:
        return not_placed(workers, 'one worker (the job starts no worker process)')
    if not windows64:
        return not_placed(workers, 'not 64-bit Windows')
    if layout is None or layout.problems:
        return not_placed(workers, 'the processor\'s layout could not be read or is not consistent')
    if len(set(layout.efficiency)) > 1:
        return not_placed(workers, 'cores of more than one efficiency class (left unplaced, decision D1)')
    if usable_count is not None and usable_count != len(bits_of(usable)):
        return not_placed(workers, f'this job may use {len(bits_of(usable))} logical processors by its mask but '
                                   f'{usable_count} by Python\'s count; the two must agree')
    domains = sorted((cache & usable for cache in layout.caches_l3 if cache & usable), key=lowest)
    if len(domains) < 2:
        return not_placed(workers, f'{len(domains)} level-3 cache group with processors this job may use')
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
    assigned = assign_cores(layout, usable, domains, dealt)
    if assigned is None:
        return not_placed(workers, 'the cores cannot hold this many workers')
    masks, numbers, taken = assigned
    counts = [sum(1 for mask in masks if mask & ~domain == 0) for domain in domains]
    if credible:
        die_counts = [sum(1 for mask in masks if mask & ~die == 0) for die in dies]
        split = 'split by die (Windows\' die records) ' + ' and '.join(str(count) for count in die_counts)
    else:
        die_counts = None
        none = 'no die records' if not layout.dies else 'no credible die records'
        split = (f'{none}; every cache group has the same count' if len(set(counts)) == 1
                 else f'{none}; the split by die is UNVERIFIED')
    shared = sorted({(number, taken[mask]) for mask, number in zip(masks, numbers) if taken[mask] > 1})
    used = len(set(masks))
    sharing = ('; above physical capacity, shared: ' + ', '.join(f'core {number} by {count}'
                                                                 for number, count in shared)) if shared else ''
    words = (f'{workers} workers on {used} physical cores: cores {" ".join(str(number) for number in numbers)}'
             f'{sharing}; per cache group {" ".join(str(count) for count in counts)}; {split}')
    return Plan(workers, True, masks, domains, counts, die_counts, numbers, words)


# ---------------------------------------------------------------------------------------------- 3. Windows

class WindowsCalls:
    """The five Windows calls this file makes, with their argument and result types declared, reading the last
    error through ctypes (use_last_error). Each raises OSError with Windows' error number on a failure."""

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
        self.errors = (OSError, ctypes.ArgumentError)

    def layout_buffer(self) -> bytes:
        """The raw RelationAll buffer; OSError if it cannot be read, or if the length Windows returns is not within
        the space given."""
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
        """(process mask, system mask) of a process handle."""
        process, system = self.ctypes.c_size_t(0), self.ctypes.c_size_t(0)
        if not self.kernel.GetProcessAffinityMask(handle, self.ctypes.byref(process), self.ctypes.byref(system)):
            error = self.ctypes.get_last_error()
            raise OSError(error, f'GetProcessAffinityMask failed (error {error})')
        return process.value, system.value

    def own_masks(self) -> tuple:
        """(process mask, system mask) of this process."""
        return self.masks(self.kernel.GetCurrentProcess())

    def set_mask(self, handle, mask: int) -> None:
        """Set a process's allowed processors through its handle (it needs PROCESS_SET_INFORMATION, which the
        worker's own handle has, and a mask within the system's: place checks more than that first)."""
        if not self.kernel.SetProcessAffinityMask(handle, mask):
            error = self.ctypes.get_last_error()
            raise OSError(error, f'SetProcessAffinityMask failed (error {error})')

    def process_id(self, handle) -> int:
        """The process ID of a handle."""
        number = self.kernel.GetProcessId(handle)
        if not number:
            error = self.ctypes.get_last_error()
            raise OSError(error, f'GetProcessId failed (error {error})')
        return number


def windows64() -> bool:
    """True on 64-bit Windows, the only system this file reads or places on."""
    return sys.platform == 'win32' and struct.calcsize('P') == 8


def windows_calls():
    """The Windows calls, or None on any other system (kept apart so that the tests can plant their own)."""
    return WindowsCalls() if windows64() else None


def read_layout(calls) -> tuple:
    """(layout or None, the reason it is None). On 64-bit Windows: the layout with the job's and the system's
    allowed processors, any disagreement added to its problems. Never raises for an ordinary failure of a call."""
    if calls is None:
        return None, 'not 64-bit Windows'
    try:
        buffer = calls.layout_buffer()
        process_mask, system_mask = calls.own_masks()
    except calls.errors as error:
        return None, f'the layout could not be read ({error})'
    layout = parse_layout(buffer)
    layout.process_mask, layout.system_mask = process_mask, system_mask
    if not layout.problems:
        layout.problems += mask_problems(layout, process_mask, system_mask)
    return layout, ''


def plan_for(calls, workers: int, spread: str, usable_count: int) -> tuple:
    """(layout or None, the reason it was not read, plan) for a job: the layout is read on 64-bit Windows unless
    spread is off or there is one worker, and the plan made from it."""
    if spread == 'off' or workers < 2:
        layout, reason = None, ('spread = off' if spread == 'off' else 'one worker')
    else:
        layout, reason = read_layout(calls)
    usable = layout.process_mask if layout is not None and layout.process_mask else 0
    return layout, reason, plan(layout, usable, workers, spread, calls is not None, usable_count)


def start_lines(count: int, origins: tuple, spread: str, layout: Layout | None, reason: str, made_plan: Plan,
                usable: int, most: int) -> list:
    """The first three start lines of a job (RAT-154 section 4.3): WORKERS, AVAILABLE and REQUESTED."""
    return [f'WORKERS: {count} ({origins[0]}); spread = {spread} ({origins[1]}); job process {os.getpid()}',
            f'AVAILABLE: {available_words(layout, usable, most, reason)}',
            f'REQUESTED: {made_plan.words}']


def placement_record(lines: list, made_plan: Plan, record: list, applied: list, complete: bool) -> dict:
    """What the research job's log keeps under workers_placement: the start lines' facts and every worker's entry."""
    return {'workers_line': lines[0], 'available': lines[1], 'requested': lines[2], 'placed': made_plan.placed,
            'applied': applied, 'complete': complete, 'entries': [entry.as_record() for entry in record]}


def credible_dies(layout: Layout, usable: int) -> list:
    """The die records the plan relies on: those with processors this job may use, when there are two or more and
    each level-3 group (restricted to the job's processors) lies within one of them; otherwise []."""
    dies = sorted((die for die in layout.dies if die & usable), key=lowest)
    groups = [cache & usable for cache in layout.caches_l3 if cache & usable]
    if len(dies) >= 2 and all(any(group & ~die == 0 for die in dies) for group in groups):
        return dies
    return []


def die_words(layout: Layout, usable: int) -> str:
    """'no die records', 'n credible die records' (with 'of m' when other records hold none of this job's
    processors), or 'n die record(s), not credible (...)'."""
    if not layout.dies:
        return 'no die records'
    credible = credible_dies(layout, usable)
    if credible:
        rest = f' (of {len(layout.dies)}: the others hold none of this job\'s processors)' \
            if len(credible) < len(layout.dies) else ''
        return f'{len(credible)} credible die records{rest}'
    return (f'{len(layout.dies)} die record(s), not credible (fewer than two with this job\'s processors, or not '
            f'holding whole cache groups)')


def available_words(layout: Layout | None, usable_count: int, most: int, reason: str = '') -> str:
    """The AVAILABLE line: what this Python may use, of what, and what the processor is (only a layout that passed
    every check is described as the processor; an inconsistent one is said to be so and not relied on)."""
    if layout is None:
        return (f'this Python may use {usable_count} logical processors (the most workers: {most}); the processor\'s '
                f'layout was not read ({reason or "no reason given"})')
    if layout.problems:
        return (f'this Python may use {usable_count} logical processors (the most workers: {most}); the layout '
                f'Windows reported is NOT CONSISTENT and is not relied on: ' + '; '.join(layout.problems))
    whole = layout.whole()
    usable = layout.process_mask if layout.process_mask else whole
    if len(bits_of(usable)) != usable_count:          # the two views of "usable" disagree: say both
        return (f'this Python counts {usable_count} usable logical processors but its processor mask allows '
                f'{len(bits_of(usable))} of {len(bits_of(whole))} (they disagree, so nothing is placed; the most '
                f'workers: {most}); {len(layout.cores)} physical cores in {len(layout.caches_l3)} level-3 cache '
                f'group(s); {die_words(layout, usable)}')
    groups = sorted(layout.caches_l3, key=lowest)
    multi = sum(1 for core in layout.cores if len(bits_of(core)) > 1)
    per_group = ' '.join(str(sum(1 for core in layout.cores if core & group)) for group in groups)
    words = (f'this Python may use {usable_count} of {len(bits_of(whole))} logical processors (the most workers: '
             f'{most}); {len(layout.cores)} physical cores ({multi} with two or more threads) in {len(groups)} '
             f'level-3 cache group(s) ({per_group} cores)')
    if usable != whole:
        eligible = [core & usable for core in layout.cores if core & usable]
        words += (f'; this job may use {len(eligible)} of those cores, in part or whole ('
                  + ' '.join(str(sum(1 for core in eligible if core & group)) for group in groups) + ' per group)')
    words += '; ' + die_words(layout, usable)
    if len(set(layout.efficiency)) > 1:
        words += f'; efficiency classes {sorted(set(layout.efficiency))}'
    return words


# ---------------------------------------------------------------------------------------------- 4. placing

@dataclass
class Placed:
    """What happened to one worker's placement (one entry of the job's placement record).

    worker: its number; pid: its process ID as recorded at its start; planned: its planned mask (None when nothing
    was to be placed); handle_pid: the process ID read from its handle (None if not read); set_outcome: 'not
    called', 'refused' or 'accepted'; mask_before, mask_after: the handle's masks (None if not read); verdict:
    VERIFIED, UNVERIFIED, NOT PLACED or NOT REACHED; why: the reason, in words."""
    worker: int
    pid: int | None
    planned: int | None
    handle_pid: int | None = None
    set_outcome: str = 'not called'
    mask_before: int | None = None
    mask_after: int | None = None
    verdict: str = NOT_REACHED
    why: str = ''

    def as_record(self) -> dict:
        """The entry as the job log keeps it (masks in hexadecimal; None as null)."""
        def hexed(mask):
            return None if mask is None else f'0x{mask:X}'
        return {'worker': self.worker, 'pid': self.pid, 'planned': hexed(self.planned),
                'handle_pid': self.handle_pid, 'set': self.set_outcome, 'mask_before': hexed(self.mask_before),
                'mask_after': hexed(self.mask_after), 'verdict': self.verdict, 'why': self.why}

    def words(self) -> str:
        """The entry in words, for a worker that is not VERIFIED."""
        where = f'process {self.pid}' if self.pid is not None else 'not started'
        return f'worker {self.worker} ({where}): {self.verdict}' + (f': {self.why}' if self.why else '')


def identity(calls, handle, entry: Placed) -> bool:
    """Read the process ID of a worker's handle into entry.handle_pid. Returns True if it is the recorded one; False
    if it could not be read (entry then says NOT PLACED, and nothing more is done); raises nothing. A different
    number is for the caller to see (entry.handle_pid != entry.pid): this function never acts on it."""
    try:
        entry.handle_pid = calls.process_id(handle)
    except calls.errors as error:
        entry.verdict, entry.why = NOT_PLACED, f'its handle\'s process ID could not be read ({error})'
        return False
    return entry.handle_pid == entry.pid


def place(calls, handle, entry: Placed) -> None:
    """Place one worker whose identity is proved (identity returned True): read its handle's mask, check that the
    plan lies within it and within this job's own, set it, read it back; fills entry and raises nothing for an
    ordinary failure of a call (only OSError and ctypes' argument errors are caught, at the call)."""
    try:
        entry.mask_before = calls.masks(handle)[0]
        own = calls.own_masks()[0]
    except calls.errors as error:
        entry.verdict, entry.why = NOT_PLACED, f'the allowed processors could not be read ({error})'
        return
    if not entry.mask_before or entry.planned & ~entry.mask_before or entry.planned & ~own:
        entry.verdict = NOT_PLACED
        entry.why = (f'the plan {mask_words(entry.planned)} is not within the worker\'s '
                     f'{mask_words(entry.mask_before)} and this job\'s {mask_words(own)} allowed processors')
        return
    try:
        calls.set_mask(handle, entry.planned)
    except calls.errors as error:
        entry.set_outcome, entry.verdict, entry.why = 'refused', NOT_PLACED, f'Windows refused it ({error})'
        return
    entry.set_outcome = 'accepted'
    try:
        entry.mask_after = calls.masks(handle)[0]
    except calls.errors as error:
        entry.verdict, entry.why = UNVERIFIED, f'set, but it could not be read back ({error})'
        return
    if entry.mask_after != entry.planned:
        entry.verdict = UNVERIFIED
        entry.why = f'set, but read back {mask_words(entry.mask_after)}, not {mask_words(entry.planned)}'
        return
    entry.verdict = VERIFIED


def applied_words(plan_made: Plan, record: list, workers_started: bool, complete: bool) -> list:
    """The APPLIED line(s) from the placement record. complete: False if the start failed or stopped part way. The
    process ID of every worker that started is listed (none that did not start: the record holds an ID only once
    its process has started), so that the owner can tell this run's workers from any other python.exe."""
    if not workers_started:
        return ['inline: no worker processes']
    started = [entry for entry in record if entry.pid is not None]
    pids = f'processes {" ".join(str(entry.pid) for entry in started)}' if started else 'no process started'
    if not plan_made.placed:
        line = f'not placed ({plan_made.why}); {len(started)} of {plan_made.workers} workers started ({pids})'
        return [line if complete else line + '; the start did not complete']
    verified = sum(1 for entry in record if entry.verdict == VERIFIED)
    if complete and verified == len(record) == plan_made.workers:
        return [f'{verified} of {plan_made.workers} workers VERIFIED on their planned cores ({pids})']
    tallies = {}
    for entry in record:
        tallies[entry.verdict] = tallies.get(entry.verdict, 0) + 1
    summary = ', '.join(f'{count} {verdict}' for verdict, count in sorted(tallies.items()))
    lines = [f'{verified} of {plan_made.workers} workers VERIFIED ({summary}; {len(started)} started: {pids}): a '
             f'partial placement is not a verified balanced run'
             + ('' if complete else '; the start did not complete, the rest not reached')]
    lines += [entry.words() for entry in record if entry.verdict != VERIFIED]
    return lines


def announce(settings, count: int, say, most_workers: int) -> tuple:
    """For a job about to start its workers: read the processor's layout, make the plan for the tree's spread
    setting, and say the start lines WORKERS, AVAILABLE and REQUESTED, flushed (RAT-154 section 4.3). settings:
    the tree's TreeSettings (its spread_value and origins()); count: the worker count, read once by the job;
    most_workers: the pool's cap. Returns (plan, the three lines)."""
    usable = usable_count()
    calls = windows_calls() if count > 1 and settings.spread_value != 'off' else None
    layout, reason, made_plan = plan_for(calls, count, settings.spread_value, usable)
    lines = start_lines(count, settings.origins(), settings.spread_value, layout, reason, made_plan, usable,
                        min(usable, most_workers))
    for line in lines:
        say(line)
    flush_output()
    return made_plan, lines


def say_applied(say, made_plan: Plan, record: list, count: int, complete: bool) -> list:
    """Say the APPLIED line(s), flushed: before the first task or shared value (complete), or after a start that
    failed part way (not complete). Returns them."""
    applied = applied_words(made_plan, record, count > 1, complete)
    for line in applied:
        say(f'APPLIED: {line}')
    flush_output()
    return applied


def flush_output() -> None:
    """Flush the standard output and error at once, so that the start lines are seen (and kept, when the output is
    redirected to a file) before the workers are given anything. A failure to flush is let go."""
    for stream in (sys.stdout, sys.stderr):
        try:
            if stream is not None:
                stream.flush()
        except (OSError, ValueError):
            pass


def usable_count() -> int:
    """The number of logical processors this Python may use, as the pool counts them."""
    count = os.process_cpu_count() if hasattr(os, 'process_cpu_count') else os.cpu_count()
    return max(1, count or 1)
