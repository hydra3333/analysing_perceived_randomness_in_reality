"""Tests of the processor's layout and the plan of one physical core per worker (research/processor_layout.py), the
spread setting (research/settings.py) and the lock's latch (research/tree_lock.py): worker spreading, RAT-154
(doc/Predictive_Randomness_Worker_Spreading_Specification_v0_4.md sections 2, 3, 4.1, 4.2 and 7).

Everything here is pure: the layouts are the two real buffers Windows gave on the owner's PCs (hardware
descriptions, no project data) and built ones, the Windows calls are planted stand-ins, and no process is started.
The plans are compared, fixture by fixture and count by count, with the frozen probe v0.4's own plans
(tests/processor_layout_frozen_plans.json, made by exchange/CLAUDE_WEB_TOOLS/worker_spreading_build/
make_frozen_core_plans.py from the frozen probe).
"""
from __future__ import annotations

import json
import struct
import tempfile
import unittest
from pathlib import Path

from research import processor_layout as pl
from research import settings, tree_lock

FROZEN = json.loads((Path(__file__).resolve().parent / 'processor_layout_frozen_plans.json')
                    .read_text(encoding='utf-8'))
FIXTURES = {entry['name']: entry for entry in FROZEN['fixtures']}
ALL24 = 0xFFFFFF


def layout_of(name: str) -> pl.Layout:
    return pl.parse_layout(bytes.fromhex(FIXTURES[name]['buffer']))


def plan_of(name: str, workers: int, usable: int | None = None, spread: str = 'auto') -> pl.Plan:
    usable = FIXTURES[name]['usable'] if usable is None else usable
    return pl.plan(layout_of(name), usable, workers, spread, True, len(pl.bits_of(usable)))


# Built buffers for the damaged cases (the probe's own builders, carried across).
def build_record(relation: int, body: bytes) -> bytes:
    return struct.pack('<II', relation, pl.RECORD_HEADER + len(body)) + body


def processor_body(mask: int, flags: int = 0, efficiency: int = 0, group: int = 0, count: int = 1) -> bytes:
    return (struct.pack('<BBHH16sH', flags, efficiency, 0, 0, bytes(16), count)
            + struct.pack('<QH6s', mask, group, bytes(6)))


def cache_body(level: int, mask: int) -> bytes:
    return struct.pack('<BBHII18sH', level, 16, 64, 1 << 20, 0, bytes(18), 1) + struct.pack('<QH6s', mask, 0, bytes(6))


def group_body(mask: int, count: int | None = None, active: int = 1) -> bytes:
    count = len(pl.bits_of(mask)) if count is None else count
    return (struct.pack('<HH20s', active, active, bytes(20))
            + struct.pack('<BB38sQ', count, count, bytes(38), mask) * active)


def built(cores: list, caches: list, dies: list = (), group=None, group_count=None, active: int = 1,
          core_group: int = 0) -> bytes:
    whole = 0
    for core in cores:
        whole |= core
    group = whole if group is None else group
    parts = [build_record(pl.RELATION_GROUP, group_body(group, group_count, active)),
             build_record(pl.RELATION_PACKAGE, processor_body(whole))]
    parts += [build_record(pl.RELATION_CORE, processor_body(core, 1 if len(pl.bits_of(core)) > 1 else 0, 0,
                                                            core_group)) for core in cores]
    parts += [build_record(pl.RELATION_CACHE, cache_body(3, cache)) for cache in caches]
    parts += [build_record(pl.RELATION_DIE, processor_body(die)) for die in dies]
    return b''.join(parts)


def smt(count: int) -> list:
    return [0b11 << (2 * index) for index in range(count)]


class TheLayout(unittest.TestCase):
    """2.1: the buffer is read as the probe read it, and trusted only when every check passes."""

    def test_the_real_buffers(self):
        ryzen = layout_of('3900X real (T040)')
        self.assertEqual(ryzen.problems, [])
        self.assertEqual(len(ryzen.cores), 12)
        self.assertEqual(sorted(ryzen.caches_l3), [0x3F, 0xFC0, 0x3F000, 0xFC0000])
        self.assertEqual(ryzen.dies, [])
        self.assertEqual(ryzen.whole(), ALL24)
        i5 = layout_of('i5-4670 real (P)')
        self.assertEqual(i5.problems, [])
        self.assertEqual(i5.caches_l3, [0xF])
        self.assertTrue(any('GroupCount 0' in note for note in i5.notes), 'the older cache record is noted')

    def test_every_fixture_is_read_as_the_frozen_probe_read_it(self):
        for name, entry in FIXTURES.items():
            with self.subTest(name):
                layout, reading = layout_of(name), entry['reading']
                self.assertEqual(layout.cores, reading['cores'])
                self.assertEqual(layout.caches_l3, reading['caches_l3'])
                self.assertEqual(layout.dies, reading['dies'])
                self.assertEqual(layout.efficiency, reading['efficiency'])
                self.assertEqual(len(layout.problems), reading['problems'])
                self.assertEqual(len(layout.notes), reading['notes'])

    def test_damaged_and_inconsistent_buffers_are_untrusted(self):
        good = built(smt(4), [0x0F, 0xF0])
        self.assertEqual(pl.parse_layout(good).problems, [])
        cases = {
            'empty': b'',
            'a header cut short': good + b'\x00' * 4,
            'a Size below the header': good + struct.pack('<II', 0, 4),
            'a Size past the end': good + struct.pack('<II', 0, 400) + bytes(16),
            'a core record too short': good + build_record(pl.RELATION_CORE, bytes(10)),
            'masks that do not fit': good + build_record(pl.RELATION_CORE, processor_body(1, count=3)),
            'two processor groups': built(smt(4), [0x0F, 0xF0], active=2),
            'a group count that disagrees': built(smt(4), [0x0F, 0xF0], group_count=7),
            'overlapping cores': built([0b11, 0b110, 0xF0], [0x0F, 0xF0]),
            'a core across two caches': built(smt(4), [0x07, 0xF8]),
            'a cache across two dies': built(smt(4), [0x0F, 0xF0], dies=[0x3F, 0xC0]),
            'a core in group 1': built(smt(4), [0x0F, 0xF0], core_group=1),
            'caches that leave a gap': built(smt(4), [0x0F, 0x30]),
        }
        for name, buffer in cases.items():
            with self.subTest(name):
                self.assertNotEqual(pl.parse_layout(buffer).problems, [], name)

    def test_the_masks_must_agree_with_the_layout(self):
        layout = layout_of('3900X real (T040)')
        self.assertEqual(pl.mask_problems(layout, ALL24, ALL24), [])
        self.assertTrue(pl.mask_problems(layout, ALL24, 0xFFFF))                # the system's is not the group's
        self.assertTrue(pl.mask_problems(layout, 0, ALL24))                     # the job's is empty
        self.assertTrue(pl.mask_problems(layout, 0x1FFFFFF, ALL24))             # the job's is outside the system's

    def test_read_layout_with_planted_calls(self):
        calls = PlantedCalls(buffer=bytes.fromhex(FIXTURES['3900X real (T040)']['buffer']), own=(ALL24, ALL24))
        layout, why = pl.read_layout(calls)
        self.assertEqual((layout.problems, why, layout.process_mask), ([], '', ALL24))
        calls.own = (ALL24, 0xFFFF)
        layout, _ = pl.read_layout(calls)
        self.assertTrue(layout.problems, 'a system mask that is not the group\'s makes it untrusted')
        calls.fail = {'layout_buffer'}
        self.assertEqual(pl.read_layout(calls)[0], None)
        self.assertIn('could not be read', pl.read_layout(calls)[1])
        self.assertEqual(pl.read_layout(None), (None, 'not 64-bit Windows'))


class ThePlan(unittest.TestCase):
    """2.2 to 2.4 and section 7: the frozen probe's plans, the invariants, the worked example, the unplaced cases."""

    def test_every_plan_equals_the_frozen_probe_v0_4(self):
        compared = 0
        for name, entry in FIXTURES.items():
            layout = layout_of(name)
            usable = entry['usable']
            for frozen in entry['plans']:
                with self.subTest(name, workers=frozen['workers']):
                    made = pl.plan(layout, usable, frozen['workers'], 'auto', True, len(pl.bits_of(usable)))
                    self.assertEqual(made.placed, frozen['placed'])
                    if made.placed:
                        self.assertEqual(made.masks, frozen['masks'])
                        self.assertEqual(made.counts, frozen['counts'])
                        self.assertEqual(made.die_counts, frozen['die_counts'])
                    else:
                        self.assertEqual((frozen['masks'], frozen['counts'], frozen['die_counts']), (None, None, None))
                        self.assertEqual((made.masks, made.counts, made.die_counts, made.domains, made.cores),
                                         ([None] * frozen['workers'], [], None, [], []))
                        self.assertTrue(made.why and made.words == f'not placed: {made.why}')
                    compared += 1
        self.assertEqual(compared, 226)

    def test_the_invariants_for_every_count_on_every_trusted_fixture(self):
        for name, entry in FIXTURES.items():
            layout, usable = layout_of(name), entry['usable']
            eligible = [core & usable for core in layout.cores if core & usable]
            for workers in range(1, min(len(pl.bits_of(usable)), 30) + 1):
                made = pl.plan(layout, usable, workers, 'auto', True, len(pl.bits_of(usable)))
                if not made.placed:
                    self.assertEqual(made.masks, [None] * workers)
                    self.assertTrue(made.why)
                    continue
                with self.subTest(name, workers=workers):
                    self.assertEqual(len(made.masks), workers)
                    self.assertTrue(all(mask in eligible for mask in made.masks), 'exact eligible core masks')
                    self.assertEqual(made.counts, [sum(1 for mask in made.masks if mask & ~domain == 0)
                                                   for domain in made.domains])
                    dies = pl.credible_dies(layout, usable)
                    if dies:                                                    # recomputed from the masks
                        self.assertEqual(made.die_counts, [sum(1 for mask in made.masks if mask & ~die == 0)
                                                           for die in dies])
                        self.assertEqual(sum(made.die_counts), workers)
                    else:
                        self.assertIsNone(made.die_counts)
                    for prefix in range(1, workers + 1):                         # no early reuse, on every prefix
                        used = made.masks[:prefix]
                        if len(set(used)) < len(used):
                            self.assertEqual(len(set(used)), len(eligible), f'a core reused before every core had '
                                                                            f'one, at {prefix}')
                    for mask in set(made.masks):
                        self.assertLessEqual(made.masks.count(mask), len(pl.bits_of(mask)))
                    self.assertEqual(made.masks, pl.plan(layout, usable, workers, 'auto', True,
                                                         len(pl.bits_of(usable))).masks, 'deterministic')
                    self.assertNotIn('one per physical core', made.words)

    def test_the_3900x_worked_example(self):
        eight = [0x3, 0x3000, 0xC0, 0xC0000, 0xC, 0xC000, 0x300, 0x300000]
        rows = {2: [0x3, 0x3000], 4: [0x3, 0x3000, 0xC0, 0xC0000], 8: eight, 10: eight + [0x30, 0x30000],
                12: eight + [0x30, 0x30000, 0xC00, 0xC00000]}
        for workers, masks in rows.items():
            self.assertEqual(plan_of('3900X real (T040)', workers).masks, masks, workers)
        ten = plan_of('3900X real (T040)', 10)
        self.assertEqual(ten.counts, [3, 2, 3, 2])
        self.assertEqual(ten.words, '10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group '
                                    '3 2 3 2; no die records; the split by die is UNVERIFIED')
        self.assertIn('per cache group 2 2 2 2; no die records; every cache group has the same count',
                      plan_of('3900X real (T040)', 8).words)
        thirteen = plan_of('3900X real (T040)', 13)
        self.assertEqual(thirteen.masks[12], 0x3)
        self.assertTrue(thirteen.words.startswith('13 workers on 12 physical cores'))
        self.assertIn('above physical capacity, shared: core 0 by 2', thirteen.words)
        whole = plan_of('3900X real (T040)', 24)
        self.assertEqual(sorted(set(whole.masks)), sorted(0x3 << (2 * core) for core in range(12)))
        self.assertTrue(all(whole.masks.count(mask) == 2 for mask in set(whole.masks)))

    def test_restricted_and_unequal_cases(self):
        halves = plan_of('3900X one thread per core', 8).masks
        self.assertTrue(all(len(pl.bits_of(mask)) == 1 for mask in halves) and len(set(halves)) == 8)
        self.assertEqual(plan_of('partial SMT', 5).masks.count(0b1), 1, 'a one-processor core takes one worker')
        three = plan_of('three-processor cores (new)', 12)
        self.assertTrue(all(three.masks.count(mask) == 3 for mask in set(three.masks)))
        self.assertEqual(plan_of('unequal dies', 3).die_counts, [2, 1])

    def test_nothing_is_placed_when_it_should_not_be(self):
        ryzen = layout_of('3900X real (T040)')
        cases = {
            'spread = off': pl.plan(ryzen, ALL24, 8, 'off', True, 24),
            'one worker': pl.plan(ryzen, ALL24, 1, 'auto', True, 24),
            'not 64-bit Windows': pl.plan(ryzen, ALL24, 8, 'auto', False, 24),
            'could not be read': pl.plan(None, ALL24, 8, 'auto', True, 24),
            'not consistent': pl.plan(layout_of('untrusted'), 0xFF, 4, 'auto', True, 8),
            'efficiency class': pl.plan(layout_of('two efficiency classes'), 0xFF, 4, 'auto', True, 8),
            '1 level-3 cache group': pl.plan(layout_of('i5-4670 real (P)'), 0xF, 4, 'auto', True, 4),
            'Python\'s count; the two must agree': pl.plan(ryzen, ALL24, 8, 'auto', True, 16),
        }
        for words, made in cases.items():
            with self.subTest(words):
                self.assertFalse(made.placed)
                self.assertIn(words, made.why)
                self.assertEqual(made.words, f'not placed: {made.why}')
                self.assertEqual(made.masks, [None] * made.workers)

    def test_far_apart_order(self):
        self.assertEqual(pl.far_apart_order(2), [0, 1])
        self.assertEqual(pl.far_apart_order(3), [0, 2, 1])
        self.assertEqual(pl.far_apart_order(4), [0, 2, 1, 3])
        self.assertEqual(pl.far_apart_order(8), [0, 4, 2, 6, 1, 5, 3, 7])


class PlantedCalls:
    """A stand-in for the Windows calls: masks and process IDs from dictionaries; any call named in fail raises
    OSError; set_mask records what was set and, if bend is given, makes the read-back that mask."""

    def __init__(self, buffer=b'', own=(ALL24, ALL24), handle_masks=None, pids=None, fail=(), bend=None):
        self.errors = (OSError,)
        self.buffer, self.own = buffer, own
        self.handle_masks = dict(handle_masks or {})
        self.pids = dict(pids or {})
        self.fail = set(fail)
        self.bend = bend
        self.set_calls = []

    def _maybe_fail(self, name):
        if name in self.fail:
            raise OSError(5, f'{name} failed (planted)')

    def layout_buffer(self):
        self._maybe_fail('layout_buffer')
        return self.buffer

    def own_masks(self):
        self._maybe_fail('own_masks')
        return self.own

    def masks(self, handle):
        self._maybe_fail('masks')
        if self.set_calls and 'masks after' in self.fail:
            raise OSError(5, 'masks failed after the set (planted)')
        return self.handle_masks[handle], self.own[1]

    def set_mask(self, handle, mask):
        self._maybe_fail('set_mask')
        self.set_calls.append((handle, mask))
        self.handle_masks[handle] = self.bend if self.bend is not None else mask

    def process_id(self, handle):
        self._maybe_fail('process_id')
        return self.pids[handle]


class PlacingOneWorker(unittest.TestCase):
    """4.2: identity, then place, with planted calls; every verdict and its words."""

    def entry(self, planned=0x3):
        return pl.Placed(1, 100, planned)

    def test_identity(self):
        entry = self.entry()
        self.assertTrue(pl.identity(PlantedCalls(pids={'h': 100}), 'h', entry))
        entry = self.entry()
        self.assertFalse(pl.identity(PlantedCalls(pids={'h': 200}), 'h', entry))
        self.assertEqual(entry.handle_pid, 200, 'a contradiction is left for the pool to see')
        self.assertEqual(entry.verdict, pl.NOT_REACHED)
        entry = self.entry()
        self.assertFalse(pl.identity(PlantedCalls(fail={'process_id'}), 'h', entry))
        self.assertEqual((entry.handle_pid, entry.verdict), (None, pl.NOT_PLACED))
        self.assertIn('could not be read', entry.why)

    def test_verified(self):
        calls, entry = PlantedCalls(handle_masks={'h': ALL24}), self.entry()
        pl.place(calls, 'h', entry)
        self.assertEqual((entry.verdict, entry.set_outcome, entry.mask_before, entry.mask_after),
                         (pl.VERIFIED, 'accepted', ALL24, 0x3))
        self.assertEqual(calls.set_calls, [('h', 0x3)])

    def test_never_widened(self):
        for handle_mask, own in ((0xFF0, (ALL24, ALL24)), (ALL24, (0xFF0, ALL24))):
            calls, entry = PlantedCalls(handle_masks={'h': handle_mask}, own=own), self.entry()
            pl.place(calls, 'h', entry)
            self.assertEqual((entry.verdict, entry.set_outcome, calls.set_calls), (pl.NOT_PLACED, 'not called', []))
            self.assertIn('is not within', entry.why)

    def test_failures(self):
        calls, entry = PlantedCalls(handle_masks={'h': ALL24}, fail={'masks'}), self.entry()
        pl.place(calls, 'h', entry)
        self.assertEqual((entry.verdict, entry.set_outcome), (pl.NOT_PLACED, 'not called'))
        calls, entry = PlantedCalls(handle_masks={'h': ALL24}, fail={'set_mask'}), self.entry()
        pl.place(calls, 'h', entry)
        self.assertEqual((entry.verdict, entry.set_outcome), (pl.NOT_PLACED, 'refused'))
        calls, entry = PlantedCalls(handle_masks={'h': ALL24}, bend=0xF), self.entry()
        pl.place(calls, 'h', entry)
        self.assertEqual((entry.verdict, entry.set_outcome, entry.mask_after), (pl.UNVERIFIED, 'accepted', 0xF))
        calls, entry = PlantedCalls(handle_masks={'h': ALL24}, fail={'masks after'}), self.entry()
        pl.place(calls, 'h', entry)
        self.assertEqual((entry.verdict, entry.set_outcome, entry.mask_after), (pl.UNVERIFIED, 'accepted', None))
        self.assertIn('could not be read back', entry.why)

    def test_a_fault_of_the_program_is_not_caught(self):
        class Broken(PlantedCalls):
            def masks(self, handle):
                raise ValueError('planted program fault')
        with self.assertRaises(ValueError):
            pl.place(Broken(), 'h', self.entry())


class TheWords(unittest.TestCase):
    """4.3: the start lines and the APPLIED lines, in every case."""

    def test_start_lines(self):
        ryzen = layout_of('3900X real (T040)')
        made = pl.plan(ryzen, ALL24, 10, 'auto', True, 24)
        lines = pl.start_lines(10, ('from ENVIRONMENT.ini', 'the default: ENVIRONMENT.ini names none'), 'auto',
                               ryzen, '', made, 24, 24)
        self.assertTrue(lines[0].startswith('WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (the default: '
                                            'ENVIRONMENT.ini names none); job process '))
        self.assertEqual(lines[1], 'AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: '
                                   '24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) '
                                   '(3 3 3 3 cores); no die records')
        self.assertEqual(lines[2], 'REQUESTED: ' + made.words)
        off = pl.start_lines(4, ('from ENVIRONMENT.ini', 'from ENVIRONMENT.ini'), 'off', None, 'spread = off',
                             pl.plan(None, 0, 4, 'off', True, 4), 4, 4)
        self.assertIn('the processor\'s layout was not read (spread = off)', off[1])
        self.assertEqual(off[2], 'REQUESTED: not placed: spread = off')

    def test_available_tells_allowed_of_total_and_never_presents_an_untrusted_layout(self):
        halves = layout_of('3900X one thread per core')
        halves.process_mask = 0x555555
        words = pl.available_words(halves, 12, 12)
        self.assertIn('may use 12 of 24 logical processors', words)
        self.assertIn('this job may use 12 of those cores, in part or whole (3 3 3 3 per group)', words)
        untrusted = pl.available_words(layout_of('untrusted'), 8, 8)
        self.assertIn('NOT CONSISTENT and is not relied on', untrusted)
        self.assertNotIn('physical cores', untrusted)
        self.assertIn("2 credible die records",
                      pl.available_words(layout_of('3900X with dies'), 24, 24))
        lone = pl.parse_layout(built(smt(4), [0x0F, 0xF0], dies=[0xFF]))
        self.assertEqual(lone.problems, [])
        self.assertIn('1 die record(s), not credible', pl.available_words(lone, 8, 8))
        self.assertIn('no credible die records', pl.plan(lone, 0xFF, 2, 'auto', True, 8).words)
        self.assertIn('4 physical cores (4 with two or more threads)',
                      pl.available_words(layout_of('three-processor cores (new)'), 12, 12))
        self.assertIn('was not read (one worker)', pl.available_words(None, 4, 4, 'one worker'))

    def test_available_counts_only_the_dies_relied_on_and_shows_a_count_disagreement(self):
        three = pl.parse_layout(built(smt(12), [0x3F, 0xFC0, 0x3F000, 0xFC0000], dies=[0x3F, 0xFC0, 0xFFF000]))
        self.assertEqual(three.problems, [])
        three.process_mask = 0xFFF                                      # two cache groups, two of the three dies
        words = pl.available_words(three, 12, 12)
        self.assertIn('2 credible die records (of 3: the others hold none of this job\'s processors)', words)
        self.assertEqual(pl.plan(three, 0xFFF, 2, 'auto', True, 12).die_counts, [1, 1])
        ryzen = layout_of('3900X real (T040)')
        ryzen.process_mask = ALL24
        mismatch = pl.available_words(ryzen, 16, 16)
        self.assertIn('this Python counts 16 usable logical processors but its processor mask allows 24 of 24 (they '
                      'disagree, so nothing is placed', mismatch)
        self.assertFalse(pl.plan(ryzen, ALL24, 8, 'auto', True, 16).placed)

    def test_applied(self):
        made = plan_of('3900X real (T040)', 2)
        good = [pl.Placed(1, 11, 0x3, verdict=pl.VERIFIED), pl.Placed(2, 12, 0x3000, verdict=pl.VERIFIED)]
        self.assertEqual(pl.applied_words(made, good, True, True),
                         ['2 of 2 workers VERIFIED on their planned cores (processes 11 12)'])
        partial = [good[0], pl.Placed(2, 12, 0x3000, verdict=pl.UNVERIFIED, why='read back 0x0')]
        lines = pl.applied_words(made, partial, True, True)
        self.assertIn('1 of 2 workers VERIFIED', lines[0])
        self.assertIn('2 started: processes 11 12', lines[0], 'every started worker\'s process, VERIFIED or not')
        self.assertIn('a partial placement is not a verified balanced run', lines[0])
        self.assertEqual(lines[1], 'worker 2 (process 12): UNVERIFIED: read back 0x0')
        broken = [good[0], pl.Placed(2, 12, 0x3000)]
        self.assertIn('the start did not complete, the rest not reached', pl.applied_words(made, broken, True,
                                                                                            False)[0])
        unstarted = [pl.Placed(1, 11, 0x3), pl.Placed(2, None, 0x3000)]           # greeting failed; one never started
        lines = pl.applied_words(made, unstarted, True, False)
        self.assertIn('0 of 2 workers VERIFIED (2 NOT REACHED; 1 started: processes 11)', lines[0])
        self.assertEqual(lines[1:], ['worker 1 (process 11): NOT REACHED', 'worker 2 (not started): NOT REACHED'])
        self.assertEqual(pl.applied_words(made, [], False, True), ['inline: no worker processes'])
        unplaced = pl.plan(None, 0, 2, 'off', True, 2)
        self.assertEqual(pl.applied_words(unplaced, [pl.Placed(1, 11, None), pl.Placed(2, 12, None)], True, True),
                         ['not placed (spread = off); 2 of 2 workers started (processes 11 12)'])
        record = good[0].as_record()
        self.assertEqual(record, {'worker': 1, 'pid': 11, 'planned': '0x3', 'handle_pid': None,
                                  'set': 'not called', 'mask_before': None, 'mask_after': None,
                                  'verdict': 'VERIFIED', 'why': ''})


SETTINGS = '''[environment]
role = DEV
{extra}
[DEV]
tree_root = {root}/t_DEV
backup_root = {root}/b/DEV
[QA]
tree_root = {root}/t_QA
backup_root = {root}/b/QA
[PROD]
tree_root = {root}/t_PROD
backup_root = {root}/b/PROD
'''


class TheSetting(unittest.TestCase):
    """3: spread auto, off, absent or refused; both origins; settings_text unchanged."""

    def read(self, extra: str):
        with tempfile.TemporaryDirectory() as folder:
            return settings.settings_from_text(SETTINGS.format(extra=extra, root=Path(folder).resolve().as_posix()),
                                               Path('ENVIRONMENT.ini'))

    def test_the_values(self):
        absent = self.read('')
        self.assertEqual((absent.spread, absent.spread_value), (None, 'auto'))
        self.assertEqual(absent.origins(), ('the default: ENVIRONMENT.ini names none',
                                            'the default: ENVIRONMENT.ini names none'))
        given = self.read('workers = 3\nspread = off')
        self.assertEqual((given.spread, given.spread_value, given.workers), ('off', 'off', 3))
        self.assertEqual(given.origins(), ('from ENVIRONMENT.ini', 'from ENVIRONMENT.ini'))
        self.assertEqual(self.read('spread = auto').spread_value, 'auto')

    def test_a_bad_value_is_refused(self):
        for word in ('on', 'AUTO', 'core', ''):
            with self.subTest(word):
                with self.assertRaises(settings.SettingsRefused) as refusal:
                    self.read(f'spread = {word}')
                self.assertIn('ENVIRONMENT.ini [environment] spread: "' + word + '" is not one of auto or off',
                              str(refusal.exception))

    def test_settings_text_writes_neither_line(self):
        places = {role: settings.TreePlace(Path(f'/x/t_{role}'), Path(f'/x/b/{role}')) for role in settings.ROLES}
        text = settings.settings_text('QA', places)
        self.assertNotIn('spread', text)
        self.assertNotIn('workers', text)


class TheLatch(unittest.TestCase):
    """4.2, R40-B01: keep_now keeps and marks the lock, whatever exception then leaves its block."""

    def setUp(self):
        self._temporary = tempfile.TemporaryDirectory()
        self.path = Path(self._temporary.name) / 'records' / 'TREE.lock'

    def tearDown(self):
        self._temporary.cleanup()

    def test_the_own_lock_is_kept_and_marked_through_a_ctrl_c(self):
        lock = tree_lock.FileLock(self.path, 'research job', 'now')
        with self.assertRaises(KeyboardInterrupt):
            with lock:
                self.assertEqual(lock.keep_now(), '')
                raise KeyboardInterrupt
        self.assertTrue(self.path.is_file())
        self.assertTrue(tree_lock.marked_kept(self.path))
        self.assertTrue(self.path.read_bytes().endswith(b'\r\n'))

    def test_an_ordinary_lock_is_still_removed(self):
        with self.assertRaises(KeyboardInterrupt):
            with tree_lock.FileLock(self.path, 'research job', 'now'):
                raise KeyboardInterrupt
        self.assertFalse(self.path.exists())

    def test_a_held_lock_is_marked_at_once(self):
        self.path.parent.mkdir(parents=True)
        self.path.write_bytes(b'install; started now; process 1; key abc\r\n')
        lock = tree_lock.HeldLock(self.path, 'abc')
        with lock:
            self.assertEqual(lock.keep_now(), '')
            self.assertTrue(tree_lock.marked_kept(self.path))
        self.assertTrue(self.path.is_file())

    def test_a_mark_that_cannot_be_written_still_keeps_the_own_lock(self):
        lock = tree_lock.FileLock(self.path, 'research job', 'now')
        with lock:
            self.path.unlink()
            self.path.mkdir()                       # now a folder: the mark cannot be appended
            problem = lock.keep_now()
            self.assertIn('the mark could not be written', problem)
            self.assertTrue(lock.kept)
        self.assertTrue(self.path.is_dir(), 'left as it is')

    def test_unproved(self):
        latch = tree_lock.Unproved()
        latch.latch('worker 2\'s process handle names process 9')
        self.assertEqual(latch.words, 'worker 2\'s process handle names process 9')
        self.assertIn('THE TREE\'S LOCK IS KEPT', latch.ending())
        self.assertIn('ask Claude first', latch.ending())
        lock = tree_lock.FileLock(self.path, 'research job', 'now')
        with lock:
            latch.lock = lock
            latch.latch('again')
        self.assertEqual(latch.words, 'worker 2\'s process handle names process 9', 'the first words stay')
        self.assertTrue(self.path.is_file())


if __name__ == '__main__':
    unittest.main()
