"""Tests of the E_68 study (the collective two-wave law on the ring of the numbers; evidence in bits).

Each test is named for the rule it proves; each rule has a planted fault that a test catches: section 9.1's
faults are planted in a copy of the study's own source (one named replacement each) and the checks below must
fail on it while they pass on the real file. All on invented draws; no test reads real results or lets the real
updater run. (doc/Predictive_Randomness_E68_Study_Specification_v0_2.md, RAT-127, sections 2 to 9 and 15.)

The law is exact (Python's whole numbers and fractions). The known answers are the specification's section 7,
worked by hand. The law is also checked against listing every set on small rings, the totals made here from the
label sets themselves (the independent oracle of section 6). The invented worlds are checks of the code on fixed
seeds, not statistical proofs.

Which of the project's own modules it uses
    src/reporting/studies/E_068/collective_law_v1   the pure law, both routes, the wealths and bits
    src/reporting/studies/E_068/study_e68           the walk-forward program (any tree, RAT-188; RAT-190)
    infrastructure.shared.installed_record         record_of, write_record, methods_now (a QA tree's record, made here)
    research.reader                   sound_last_line (a ledger's last line, to continue it as the updater does)
    updater.results_updater           ledger_line (the NO_CHANGE line written in the updater's own form)
    installer.layout                  part_files, ROOT_FILES (what a release carries)
    _shared/wave_fit_v1               the table and lowest_step the study's copies must equal
    E_061/core_v1                     place, which ring_place must equal on both real barrels
    research_fixtures (tests/)        invented trees and invented results
    file_form (deploy/)               the project's file-form check
What uses it
    The project's test suite.
"""
import hashlib
import os
import random
import shutil
import subprocess
import sys
import tempfile
import types
from contextlib import redirect_stdout
from io import StringIO
import unittest
from fractions import Fraction
from itertools import combinations
from math import comb, log2
from pathlib import Path
from unittest import mock

DEV_ROOT = Path(__file__).resolve().parents[1]
STUDY = DEV_ROOT / 'src' / 'reporting' / 'studies' / 'E_068'
for _folder in (DEV_ROOT, DEV_ROOT / 'infrastructure', DEV_ROOT / 'infrastructure' / 'deploy', DEV_ROOT / 'tests',
                DEV_ROOT / 'src' / 'methods', DEV_ROOT / 'src', STUDY):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

import collective_law_v1 as law                             # noqa: E402  (after the path lines above)
import file_form                                            # noqa: E402
import research_fixtures as fixtures                        # noqa: E402
import study_e68                                            # noqa: E402
from _shared import wave_fit_v1                             # noqa: E402
from E_061 import core_v1 as e61                            # noqa: E402
from infrastructure.shared import installed_record  # noqa: E402
from installer import layout                                # noqa: E402
from research.reader import sound_last_line                 # noqa: E402
from updater.results_updater import ledger_line             # noqa: E402

# The pinned SHA-256 of the frozen table (section 2.3).
TABLE_SHA256 = '8f4425a979028a1030991445770e04b1d342f714e7ccbc3f2ba3f161c58ba3f0'
# The files of the study's identity as they stand. A changed byte in one, even in a remark, stops the study in every tree
# until the owner moves its earlier reports aside (its README, CONTINUITY UNCERTAIN). If a change is meant: tell him so, put
# that step in his step sheet, and only then write the new SHA-256 here.
IDENTITY_NOW = {'collective_law_v1.py': 'dc2bc0398528bd6ddd31fdfe66a22668d4a622c5a8b39508dd0307a0b8a978f5',
                'study_e68.py': 'abaee5b19edf71bb4a89a0da8c711316a99047feb8d38fa0985b0447e245d2ab'}     # RAT-202
# The real barrels (low, high, drawn).
REAL_BARRELS = {'POWERBALL': (1, 35, 7), 'OZLOTTO': (1, 47, 7)}
# The fixture trees' game and draws: invented Powerball draws from 1144; the first target is 1248.
GAME = 'POWERBALL'
FIRST_TARGET = 1248
LAST = 1255
FORWARD_AT = 1252
E12 = 10 ** 12


# ---------------------------------------------------------------------------------------------------------------
# Known-answer histories (section 7), on a ring of four numbers labelled 1 to 4 (ring position = number - 1).
# ---------------------------------------------------------------------------------------------------------------

def history_q():
    """Q: the ball at position (1 - lag) mod 4, so position 0 at lag 1 (the newest) and one place on each draw."""
    return [[((1 - lag) % 4) + 1] for lag in range(104, 0, -1)]


def history_r():
    """R: the ball always at position 0."""
    return [[1] for _ in range(104)]


def history_u():
    """U: the eight draws 0, 0, 0, 1, 2, 0, 2, 1 thirteen times over (positions)."""
    return [[position + 1] for position in [0, 0, 0, 1, 2, 0, 2, 1] * 13]


def pair_with_total(total):
    """A pair of ring-of-four numbers (labels 1 to 4) whose total place is `total`."""
    for first, second in combinations(range(4), 2):
        if (first + second) % 4 == total:
            return [first + 1, second + 1]
    raise AssertionError(total)


def history_p():
    """P: pairs, the total place one on each draw and 0 in the newest."""
    return [pair_with_total((1 - lag) % 4) for lag in range(104, 0, -1)]


def known_answer_faults(module) -> list:
    """Every known answer of section 7 (and the counts of 2.1) checked against a law module; the list of those
    that fail (empty for a correct module). Used on the real module and on every planted fault."""
    faults = []

    def check(name, got, expected):
        if got != expected:
            faults.append(f'{name}: {got!r} != {expected!r}')

    def safely(name, work):
        try:
            work()
        except Exception as error:                          # a planted fault may make the code refuse or fail
            faults.append(f'{name}: {type(error).__name__}: {error}')

    def routes(history, low, high, crest):
        first = module.law_route_1(history, low, high, crest)
        second = module.law_route_2(history, low, high, crest)
        size, drawn = high - low + 1, len(history[0])
        agree = module.laws_agree(first, second, module.counts_route_1(size, drawn), module.counts_route_2(size, drawn))
        check(f'routes agree crest {crest}', agree, True)
        return first

    def chances(frozen):
        return [frozen.chance_of_total(total) for total in range(frozen.ring_size)]

    def chances_2(history, crest):
        frozen = module.law_route_2(history, 1, 4, crest)
        return [module.chance_route_2(frozen, total) for total in range(4)]

    def q():
        laws = [routes(history_q(), 1, 4, crest) for crest in (1, 2, 3)]
        check('Q crest 1', laws[0].description(), (128, 0, 104_000_000, 2080 * E12, True))
        check('Q crest 1 weights', laws[0].weights, (2080 * E12, 3952 * E12, 2080 * E12, 208 * E12))
        check('Q crest 1 law', chances(laws[0]), [Fraction(1, 4), Fraction(19, 40), Fraction(1, 4), Fraction(1, 40)])
        check('Q crest 1 law, route 2', chances_2(history_q(), 1),
              [Fraction(1, 4), Fraction(19, 40), Fraction(1, 4), Fraction(1, 40)])
        check('Q crest 2', laws[1].description()[:3], (256, -104_000_000, 0))
        check('Q crest 3', laws[2].description()[:3], (-128, 0, -104_000_000))
        check('Q to position 1', [module.factor_route_1(frozen, [2], 1, 4) for frozen in laws], [Fraction(19, 10)] * 3)
        laws_2 = [module.law_route_2(history_q(), 1, 4, crest) for crest in (1, 2, 3)]
        check('Q to position 1, route 2', [module.factor_route_2(frozen, [2], 1, 4) for frozen in laws_2],
              [Fraction(19, 10)] * 3)
        to_three = [module.factor_route_2(frozen, [4], 1, 4) for frozen in laws_2]
        check('Q to position 3', to_three, [Fraction(1, 10), Fraction(19, 10), Fraction(1, 10)])
        wealths = module.Wealths()
        wealths.multiply(to_three)
        check('Q mixture', wealths.mixture(), Fraction(7, 10))
        check('Q bits', module.bits_text(Fraction(19, 10)), '0.926')

    def r():
        laws = [routes(history_r(), 1, 4, crest) for crest in (1, 2, 3)]
        for frozen in laws:
            check(f'R crest {frozen.crest}', frozen.description()[:3], (0, 104_000_000, 0))
        check('R crest 1 law', chances(laws[0]), [Fraction(19, 40), Fraction(1, 4), Fraction(1, 40), Fraction(1, 4)])
        check('R crest 2 law', chances(laws[1]), [Fraction(19, 40), Fraction(1, 40), Fraction(19, 40),
                                                  Fraction(1, 40)])
        check('R crest 2 law, route 2', chances_2(history_r(), 2), [Fraction(19, 40), Fraction(1, 40),
                                                                    Fraction(19, 40), Fraction(1, 40)])

    def u():
        frozen = routes(history_u(), 1, 4, 1)
        check('U crest 1', frozen.description(), (0, 26_000_000, 26_000_000, 936 * E12, False))
        check('U weights', frozen.weights, (1404 * E12, 1404 * E12, 468 * E12, 468 * E12))
        check('U law', chances(frozen), [Fraction(3, 8), Fraction(3, 8), Fraction(1, 8), Fraction(1, 8)])
        check('U factors', [module.factor_route_1(frozen, [position + 1], 1, 4) for position in range(4)],
              [Fraction(3, 2), Fraction(3, 2), Fraction(1, 2), Fraction(1, 2)])
        second = module.law_route_2(history_u(), 1, 4, 1)
        check('U route 2', (second.description(), second.weights), (frozen.description(), frozen.weights))
        check('U factors, route 2', [module.factor_route_2(second, [position + 1], 1, 4) for position in range(4)],
              [Fraction(3, 2), Fraction(3, 2), Fraction(1, 2), Fraction(1, 2)])

    def p():
        frozen = routes(history_p(), 1, 4, 1)
        counts = module.counts_route_2(4, 2)
        check('P step', frozen.step, 128)
        check('P law by total place', [counts[total] * frozen.chance_of_total(total) for total in range(4)],
              [Fraction(1, 6), Fraction(19, 30), Fraction(1, 6), Fraction(1, 30)])
        check('P factors', [module.factor_route_1(frozen, pair_with_total(total), 1, 4) for total in range(4)],
              [Fraction(1), Fraction(19, 10), Fraction(1), Fraction(1, 10)])

    def m():
        wealths = module.Wealths()
        wealths.multiply([Fraction(1, 10), Fraction(19, 10), Fraction(1, 10)])
        check('M first', wealths.mixture(), Fraction(7, 10))
        wealths.multiply([Fraction(19, 10), Fraction(1, 10), Fraction(19, 10)])
        check('M second wealths', wealths.by_crest, [Fraction(19, 100)] * 3)
        check('M second', wealths.mixture(), Fraction(19, 100))
        restarted = module.Wealths()
        restarted.multiply([Fraction(19, 10), Fraction(1, 10), Fraction(19, 10)])
        check('M restart', restarted.mixture(), Fraction(13, 10))

    def counts():
        for route in (module.counts_route_1, module.counts_route_2):
            check(f'{route.__name__} pairs of four', route(4, 2), [1, 2, 1, 2])
            n35 = route(35, 7)
            check(f'{route.__name__} 7 of 35', [n35[total] for total in (0, 7, 14, 21, 28, 1, 34)],
                  [192_130] * 5 + [192_129] * 2)
            check(f'{route.__name__} 7 of 47', set(route(47, 7)), {1_338_117})

    def slow():
        # One ball drifting one place a draw on a ring of 85 (about 6 of the table's steps a draw): slower than
        # two turns in 104 draws allows, so no step under 10 may be chosen, by either route.
        history = [[(-lag) % 85 + 1] for lag in range(104, 0, -1)]
        frozen = routes(history, 1, 85, 1)
        check('slow drift: no step under the slowest', 0 < abs(frozen.step) < 10, False)

    for name, work in (('Q', q), ('R', r), ('U', u), ('P', p), ('M', m), ('counts', counts), ('slow', slow)):
        safely(name, work)
    return faults


def listing_faults(module, seed=7) -> list:
    """The law against listing every set (section 9.1) on rings of 9, 11 and 12 numbers with 3 to 5 drawn, each
    crest, the totals made here from the label sets; the routes' laws and factors equal. The list of failures."""
    faults = []
    generator = random.Random(seed)
    for ring_size, drawn in ((9, 3), (9, 4), (11, 5), (12, 3), (12, 4)):
        low = 3
        high = low + ring_size - 1
        history = [sorted(generator.sample(range(low, high + 1), drawn)) for _ in range(104)]
        counts = module.counts_route_1(ring_size, drawn)
        counts_2 = module.counts_route_2(ring_size, drawn)
        fair = Fraction(1, comb(ring_size, drawn))
        for crest in (1, 2, 3):
            try:
                first = module.law_route_1(history, low, high, crest)
                second = module.law_route_2(history, low, high, crest)
            except Exception as error:
                faults.append(f'ring {ring_size} drawn {drawn} crest {crest}: {type(error).__name__}: {error}')
                continue
            if not module.laws_agree(first, second, counts, counts_2):
                faults.append(f'ring {ring_size} drawn {drawn} crest {crest}: the routes differ')
            total_chance = Fraction(0)
            mean_factor = Fraction(0)
            for chosen in combinations(range(low, high + 1), drawn):
                total = sum(number - low for number in chosen) % ring_size
                chance = first.chance_of_total(total)
                factor = module.factor_route_1(first, list(chosen), low, high)
                if module.factor_route_2(second, list(chosen), low, high) != factor or \
                        module.chance_route_2(second, total) != chance:
                    faults.append(f'ring {ring_size} crest {crest}: factors differ for {chosen}')
                if not chance > 0 or not Fraction(1, 19) <= factor <= 19 or factor != chance / fair:
                    faults.append(f'ring {ring_size} crest {crest}: chance {chance}, factor {factor} for {chosen}')
                total_chance += chance
                mean_factor += factor * fair
            if total_chance != 1 or mean_factor != 1:
                faults.append(f'ring {ring_size} drawn {drawn} crest {crest}: sum {total_chance}, mean {mean_factor}')
            if max(first.weights) > 19 * min(first.weights) or min(first.weights) <= 0:
                faults.append(f'ring {ring_size} crest {crest}: weights {first.weights}')
    return faults


def planted(module_path: Path, old: str, new: str, name: str):
    """A copy of a study module with one planted fault: `old` (found exactly once) replaced by `new`."""
    source = module_path.read_text(encoding='utf-8')
    if source.count(old) != 1:
        raise AssertionError(f'the planted fault {name!r} does not match the source exactly once')
    module = types.ModuleType(f'planted_{name}')
    module.__file__ = str(module_path)
    sys.modules[module.__name__] = module                   # a dataclass looks its module up while it is made
    try:
        exec(compile(source.replace(old, new), str(module_path), 'exec'), module.__dict__)
    finally:
        del sys.modules[module.__name__]
    return module


class KnownAnswers(unittest.TestCase):
    """Section 7, by hand, and the counts of section 2.1."""

    def test_every_known_answer_q_r_u_p_m_and_the_counts_in_both_routes(self):
        self.assertEqual(known_answer_faults(law), [])

    def test_the_counts_of_both_routes_equal_listing_every_set_on_every_ring_of_2_to_13(self):
        for ring_size in range(2, 14):
            for drawn in range(1, ring_size):
                listed = [0] * ring_size
                for chosen in combinations(range(ring_size), drawn):
                    listed[sum(chosen) % ring_size] += 1
                self.assertEqual(law.counts_route_1(ring_size, drawn), listed, (ring_size, drawn))
                self.assertEqual(law.counts_route_2(ring_size, drawn), listed, (ring_size, drawn))

    def test_the_law_against_listing_every_set_on_small_rings_each_crest(self):
        self.assertEqual(listing_faults(law), [])


class TheFrozenConstants(unittest.TestCase):
    """Section 2.3: the table, lowest_step and the ring's place are the project's, frozen."""

    def test_the_tables_full_sha256_is_pinned_and_equals_wave_fit_v1s(self):
        self.assertEqual(law.COSINE_SHA256, TABLE_SHA256)
        self.assertEqual(law.cosine_digest(), TABLE_SHA256)
        self.assertEqual(tuple(law.COSINE), tuple(wave_fit_v1.COSINE))
        self.assertEqual(len(law.COSINE), 512)

    def test_lowest_step_equals_wave_fit_v1s(self):
        for count in range(104, 2000):
            self.assertEqual(law.lowest_step(count), wave_fit_v1.lowest_step(count), count)
        self.assertEqual((law.lowest_step(104), law.lowest_step(450)), (10, 3))

    def test_ring_place_equals_e61s_place_on_both_real_barrels(self):
        for low, high, _ in REAL_BARRELS.values():
            for number in range(low, high + 1):
                self.assertEqual(law.ring_place(number - low, high - low + 1), e61.place(number, low, high))
                self.assertEqual(law.ring_place_route_2(number - low, high - low + 1), e61.place(number, low, high))

    def test_route_2s_own_rounding_and_candidates_equal_route_1s(self):
        for ring_size in range(2, 60):
            for position in range(ring_size):
                self.assertEqual(law.ring_place_route_2(position, ring_size), law.ring_place(position, ring_size))
        for count in range(104, 1100):
            self.assertEqual(sorted(law.candidates_route_2(count)), sorted(law.candidate_steps(count)), count)


class TheChoice(unittest.TestCase):
    """Section 3, steps 2 to 5: the candidates, the tie rule, the floor and the cap."""

    def test_the_candidates_count_256_once_include_0_and_both_signs(self):
        steps = law.candidate_steps(104)
        self.assertEqual(steps[:3], [0, 10, 11])
        self.assertEqual(steps.count(256) + steps.count(-256), 1)
        self.assertEqual(len(steps), len(set(steps)))
        self.assertEqual(sorted(steps), [-step for step in range(255, 9, -1)] + [0] + list(range(10, 257)))

    def test_the_tie_rule_greater_power_then_smaller_size_then_the_positive_step(self):
        self.assertTrue(law.better_candidate((5, 40), None))
        self.assertTrue(law.better_candidate((6, 200), (5, 3)))
        self.assertTrue(law.better_candidate((5, 3), (5, 4)))
        self.assertTrue(law.better_candidate((5, 3), (5, -3)))
        self.assertFalse(law.better_candidate((5, -3), (5, 3)))
        self.assertFalse(law.better_candidate((5, 4), (5, -3)))
        self.assertFalse(law.better_candidate((4, 0), (5, 100)))

    def test_route_2s_choice_over_the_list_breaks_ties_as_route_1s_does(self):
        listed_places = [0, 256] * 52                       # aligned only by step 256, counted once
        totals = [0, 2] * 52                                # the same history as total places on a ring of four
        self.assertEqual(law.search_route_1(listed_places)[0], 256)
        self.assertEqual(law.search_route_2(totals, 4, 1)[0], 256)
        with mock.patch.object(law, 'COSINE', (0,) * 512):  # every power equal: the choice is step 0
            self.assertEqual(law.search_route_1([5] * 104)[0], 0)
            self.assertEqual(law.search_route_2([1] * 104, 4, 1)[0], 0)
        with mock.patch.object(law, 'candidate_steps', lambda count: [-7, 7, -3]), \
                mock.patch.object(law, 'candidates_route_2', lambda count: [-7, 7, -3]), \
                mock.patch.object(law, 'COSINE', (0,) * 512):
            self.assertEqual(law.search_route_1([5] * 104)[0], -3)
            self.assertEqual(law.search_route_2([1] * 104, 4, 1)[0], -3)
        with mock.patch.object(law, 'candidate_steps', lambda count: [-7, 7]), \
                mock.patch.object(law, 'candidates_route_2', lambda count: [-7, 7]), \
                mock.patch.object(law, 'COSINE', (0,) * 512):
            self.assertEqual(law.search_route_1([5] * 104)[0], 7)
            self.assertEqual(law.search_route_2([1] * 104, 4, 1)[0], 7)

    def test_a_zero_arrow_sum_gives_the_fair_law_uncapped(self):
        weights, floor, capped = law.weights_and_floor(104, 4, 0, 0)
        self.assertEqual((weights, floor, capped), ((936 * E12,) * 4, 936 * E12, False))

    def test_a_negative_step_capped_and_uncapped_laws(self):
        q3 = law.law_route_1(history_q(), 1, 4, 3)
        self.assertEqual((q3.step, q3.capped), (-128, True))
        self.assertFalse(law.law_route_1(history_u(), 1, 4, 1).capped)


class TheEvidence(unittest.TestCase):
    """Section 4: bits from exact fractions, thresholds on the fraction, the bands' ends."""

    def test_bits_never_show_minus_zero_and_come_from_whole_numbers_of_any_size(self):
        self.assertEqual(law.bits_text(Fraction(1)), '0.000')
        self.assertEqual(law.bits_text(Fraction(10 ** 9 - 1, 10 ** 9)), '0.000')
        self.assertEqual(law.bits_text(Fraction(2 ** 2000 * 3, 2 ** 1000)), f'{1000 + log2(3):.3f}')
        self.assertEqual(law.bits_text(Fraction(1, 10)), '-3.322')

    def test_a_threshold_reached_exactly_counts_and_one_below_does_not(self):
        self.assertTrue(law.reached(Fraction(1024), 10))
        self.assertFalse(law.reached(Fraction(1024 * 10 ** 30 - 1, 10 ** 30), 10))

    def test_the_bands_ends_for_both_readings(self):
        for name in (study_e68.PAST, study_e68.FORWARD):
            texts = study_e68.BANDS[name]
            for peak, expected in ((Fraction(1023), 0), (Fraction(1024), 1), (Fraction(2 ** 20 - 1), 1),
                                   (Fraction(2 ** 20), 2)):
                reading = study_e68.Reading(name)
                reading.peak = peak
                self.assertEqual(reading.band(), texts[expected], (name, peak))
        self.assertIn('Exploratory', study_e68.BANDS[study_e68.PAST][1])
        self.assertIn('warrants attention only', study_e68.BANDS[study_e68.PAST][1])

    def test_the_reading_keeps_the_peak_and_lowest_first_reached(self):
        reading = study_e68.Reading(study_e68.FORWARD)
        reading.score(10, [Fraction(1, 10)] * 3)
        reading.score(11, [Fraction(100)] * 3)
        reading.score(12, [Fraction(1, 10)] * 3)
        reading.score(13, [Fraction(10)] * 3)
        self.assertEqual((reading.peak, reading.peak_draw), (Fraction(10), 11))
        self.assertEqual((reading.lowest, reading.lowest_draw), (Fraction(1, 10), 10))
        self.assertEqual(study_e68.Reading(study_e68.PAST).peak_draw, None)


class Refusals(unittest.TestCase):
    """Section 8: the pure module refuses (ValueError)."""

    def test_the_module_refuses_what_it_cannot_take(self):
        good = history_r()
        cases = {
            'a ring of one': (good, 1, 1, 1),
            'another size': (good[:-1] + [[1, 2]], 1, 4, 1),
            'a number twice': (good[:-1] + [[1, 1]], 1, 4, 1),
            'outside the barrel': (good[:-1] + [[5]], 1, 4, 1),
            'fewer than 104': (good[:-1], 1, 4, 1),
            'crest 4': (good, 1, 4, 4),
            'crest 0': (good, 1, 4, 0),
        }
        for name, (history, low, high, crest) in cases.items():
            for route in (law.law_route_1, law.law_route_2):
                with self.subTest(name, route=route.__name__), self.assertRaises(ValueError):
                    route(history, low, high, crest)
        frozen = law.law_route_1(good, 1, 4, 1)
        for observed in ([5], [1, 2], [], [0], ['1']):
            for factor in (law.factor_route_1, law.factor_route_2):
                with self.subTest(observed=observed), self.assertRaises(ValueError):
                    factor(frozen, observed, 1, 4)


class PlantedFaultsInTheLaw(unittest.TestCase):
    """Section 9.1's planted faults in the law, each one replacement in a copy of collective_law_v1.py; the checks
    above (known answers, listing every set, the routes' agreement) must catch every one."""

    FAULTS = {
        'a lag off by one': ('lags = range(earlier_count, 0, -1)', 'lags = range(earlier_count - 1, -1, -1)'),
        "the step's sign turned": ('index = (place + step * lag) % STEPS\n            zc += cosine[index]',
                                   'index = (place - step * lag) % STEPS\n            zc += cosine[index]'),
        'the cap left out': ('floor = max(plain_floor, CAP_DENOMINATOR * peak)', 'floor = plain_floor'),
        'Z without the counts': ('normaliser = sum(counts[total] * weights[crest * total % ring_size]',
                                 'normaliser = sum(1 * weights[crest * total % ring_size]'),
        'a factor not multiplied by C(n, k)': (
            'Fraction(self.weight_of_total(total_place) * comb(self.ring_size, self.drawn_count), self.normaliser)',
            'Fraction(self.weight_of_total(total_place), self.normaliser)'),
        'the total made from rounded places': (
            "places = [ring_place(crest * total_place_route_1(draw, low, ring_size) % ring_size, ring_size)",
            "places = [crest * sum(ring_place(j - low, ring_size) for j in draw) % STEPS"),
        'step 0 dropped': ('return [0] + list(range(first, NYQUIST + 1))', 'return list(range(first, NYQUIST + 1))'),
        'crest h not applied to the total (the fit)': (
            'places = [ring_place(crest * total_place_route_1(', 'places = [ring_place(1 * total_place_route_1('),
        'crest h not applied to the total (the law)': (
            'return self.weights[self.crest * total_place % self.ring_size]',
            'return self.weights[total_place % self.ring_size]'),
        'the mixture as the mean of the factors at each draw': (
            'self.by_crest = [wealth * factor for wealth, factor in zip(self.by_crest, factors)]',
            'self.by_crest = [wealth * sum(factors) / len(factors) for wealth in self.by_crest]'),
        'the mixture as the best crest': ('return sum(self.by_crest) / len(CRESTS)', 'return max(self.by_crest)'),
        'route 2 alone: its rounding': ('int(Fraction(STEPS * position, ring_size) + Fraction(1, 2))',
                                        'int(Fraction(STEPS * position, ring_size))'),
        'route 2 alone: step 0 dropped': ('if step == 0 or abs(step) >= slowest]', 'if abs(step) >= slowest]'),
        'route 2 alone: its slowest step': ('while slowest * earlier_count < 2 * STEPS:',
                                            'while slowest * earlier_count < STEPS:'),
        'route 2 alone: the cap left out': ('capped = CAP_DENOMINATOR * greatest_size > plain', 'capped = False'),
        "route 2 alone: the sine's sign": ('2 * zs * COSINE[(place + 3 * QUARTER) % STEPS])',
                                           '2 * zs * COSINE[(place + QUARTER) % STEPS])'),
        'route 2 alone: its factor without C(n, k)': (
            'return chance_route_2(law, total_place_route_2(observed, low, law.ring_size)) * comb(law.ring_size,',
            'return chance_route_2(law, total_place_route_2(observed, low, law.ring_size)) * max(1,'),
        'route 2 alone: its counts': ('counts.append(value // ring_size)', 'counts.append(value // ring_size + 1)'),
    }

    def test_every_planted_fault_in_the_law_is_caught(self):
        for name, (old, new) in self.FAULTS.items():
            with self.subTest(name):
                faulty = planted(STUDY / 'collective_law_v1.py', old, new, name.replace(' ', '_'))
                caught = known_answer_faults(faulty) or listing_faults(faulty)
                self.assertTrue(caught, f'the planted fault "{name}" was not caught')


# ---------------------------------------------------------------------------------------------------------------
# Invented worlds (section 9.1, last item): fixed seeds; checks of the code, not statistical proofs.
# ---------------------------------------------------------------------------------------------------------------

def world(kind: str, seed: int, ring_size: int = 12, drawn: int = 3, count: int = 104 + 60) -> list:
    """Invented draws on a ring of `ring_size` numbers labelled 1 up: 'wave' (the total place steps one place a
    draw nine times in ten), 'scrambled' (the same draws in a shuffled order) or 'fair'."""
    generator = random.Random(seed)
    by_total = {}
    for chosen in combinations(range(1, ring_size + 1), drawn):
        by_total.setdefault(sum(number - 1 for number in chosen) % ring_size, []).append(list(chosen))
    draws = []
    for index in range(count):
        if kind == 'fair' or generator.random() >= 0.9:
            draws.append(sorted(generator.sample(range(1, ring_size + 1), drawn)))
        else:
            draws.append(list(generator.choice(by_total[index % ring_size])))
    if kind == 'scrambled':
        generator.shuffle(draws)
    return draws


def mixture_peak(draws: list, low: int, high: int) -> Fraction:
    """Walk an invented world forward with the study's arithmetic (both routes, the mixture); its peak."""
    ring_size, drawn = high - low + 1, len(draws[0])
    counts = law.counts_route_1(ring_size, drawn)
    reading = study_e68.Reading(study_e68.FORWARD)
    for target in range(104, len(draws)):
        laws = study_e68.laws_for_target(draws[:target], low, high, counts, counts, target)
        reading.score(target, study_e68.factors_for_target(laws, draws[target], low, high, target))
    return reading.peak


class InventedWorlds(unittest.TestCase):

    def test_a_planted_wave_passes_20_bits_scrambled_it_does_not_and_a_fair_world_stays_under_10(self):
        self.assertTrue(law.reached(mixture_peak(world('wave', 3), 1, 12), 20))
        self.assertFalse(law.reached(mixture_peak(world('scrambled', 3), 1, 12), 20))
        self.assertFalse(law.reached(mixture_peak(world('fair', 3), 1, 12), 10))


# ---------------------------------------------------------------------------------------------------------------
# The program on invented trees (sections 5, 8 and 15).
# ---------------------------------------------------------------------------------------------------------------

class TreeCase(unittest.TestCase):
    """An invented DEV tree with invented Powerball results to LAST, and the forward test's first draw moved into
    their range (the real constants are never given on a command line; here the test alone moves them)."""

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name).resolve()
        self.tree = fixtures.make_tree(self.root / 'tree', 'DEV')
        fixtures.write_results(self.tree, GAME, LAST)
        patcher = mock.patch.dict(study_e68.FORWARD_FIRST_DRAWS, {GAME: FORWARD_AT})
        patcher.start()
        self.addCleanup(patcher.stop)
        self.out = self.tree / 'results' / 'studies' / 'E_068'

    def run_study(self, *words, tree=None, module=study_e68):
        return module.main(list(words) or [GAME], tree or self.tree)

    def csv_path(self, last=LAST):
        return self.out / f'E68_STUDY_{GAME}_to_{last}.csv'

    def txt_path(self, last=LAST):
        return self.out / f'E68_STUDY_{GAME}_to_{last}.txt'

    def csv_lines(self, last=LAST):
        return self.csv_path(last).read_bytes().decode('ascii').split('\r\n')[1:-1]

    def line_for(self, draw, last=LAST):
        return next(line.split(',') for line in self.csv_lines(last) if line.startswith(f'{draw},'))

    def log_lines(self):
        return (self.out / study_e68.LOG_NAME).read_bytes().decode('ascii').split('\r\n')[:-1]

    def files_of_tree(self):
        found = {}
        for path in self.tree.rglob('*'):
            if path.is_file() and self.out not in path.parents:
                found[path.relative_to(self.tree).as_posix()] = path.read_bytes()
        return found


class TheProgram(TreeCase):

    def test_the_reports_are_written_ascii_crlf_and_name_what_they_read(self):
        self.assertEqual(self.run_study(), 0)
        for path in (self.csv_path(), self.txt_path(), self.out / study_e68.LOG_NAME):
            data = path.read_bytes()
            self.assertTrue(data.isascii() and data.endswith(b'\r\n'), path.name)
            self.assertEqual(data.count(b'\r\n'), data.count(b'\n'), path.name)
        text = self.txt_path().read_bytes().decode('ascii')
        self.assertTrue(all(len(line) <= 120 for line in text.split('\r\n')))
        self.assertIn(f'Last draw read: {LAST}', text)
        self.assertIn(f'CSV SHA-256: {hashlib.sha256(self.csv_path().read_bytes()).hexdigest()}', text)
        self.assertIn(f'Study ID: {law.STUDY_ID}', text)
        self.assertIn(f'Frozen cosine table SHA-256: {TABLE_SHA256}', text)
        self.assertIn('Specification commit: f8132462308ca01deea755a1fb3119fbcd4f9d03 (the ratification', text)
        self.assertIn('Specification SHA-256: 4257a95f0b08e0ab9854684acaf914e44c88a58d9990f6cd4fecf4a4d59269b3', text)
        self.assertIn('Operational amendment: RAT-188 (decision log entry 1304) and RAT-190 (decision log entry 1319)',
                      text)
        for name in study_e68.IDENTITY_FILES:
            self.assertIn(f'Study file {name} SHA-256: '
                          f'{hashlib.sha256((STUDY / name).read_bytes()).hexdigest()}', text)
        header = self.csv_path().read_bytes().split(b'\r\n')[0].decode('ascii')
        self.assertEqual(header.split(','), study_e68.CSV_COLUMNS)
        self.assertEqual([int(line.split(',')[0]) for line in self.csv_lines()], list(range(FIRST_TARGET, LAST + 2)))
        self.assertEqual(len(self.log_lines()), 1)
        self.assertIn(f'{GAME} to {LAST}: DONE', self.log_lines()[0])

    def test_the_same_results_give_the_same_reports_byte_for_byte_and_a_second_run_leaves_them(self):
        self.assertEqual(self.run_study(), 0)
        first = (self.csv_path().read_bytes(), self.txt_path().read_bytes())
        aside = self.root / 'aside'
        aside.mkdir()
        for path in (self.csv_path(), self.txt_path()):
            path.rename(aside / path.name)
        self.assertEqual(self.run_study(), 0)
        self.assertEqual((self.csv_path().read_bytes(), self.txt_path().read_bytes()), first)
        self.assertEqual(self.run_study(), 0)
        self.assertIn('LEFT AS IS', self.log_lines()[-1])
        self.assertEqual((self.csv_path().read_bytes(), self.txt_path().read_bytes()), first)

    def test_nothing_is_written_outside_its_own_folder_and_the_lock_is_released(self):
        before = self.files_of_tree()
        self.assertEqual(self.run_study(), 0)
        self.assertEqual(self.files_of_tree(), before)
        self.assertFalse((self.tree / 'records' / 'TREE.lock').exists())

    def test_the_readings_split_at_the_declared_draw_and_restart_every_wealth_and_the_peak(self):
        self.assertEqual(self.run_study(), 0)
        kinds = {int(line.split(',')[0]): line.split(',')[1] for line in self.csv_lines()}
        self.assertEqual({draw for draw, kind in kinds.items() if kind == 'PAST'}, set(range(FIRST_TARGET, FORWARD_AT)))
        self.assertEqual({draw for draw, kind in kinds.items() if kind == 'FORWARD'}, set(range(FORWARD_AT, LAST + 1)))
        self.assertEqual(kinds[LAST + 1], 'NEXT')
        first = self.line_for(FORWARD_AT)
        columns = study_e68.CSV_COLUMNS
        factors = [Fraction(first[columns.index(f'crest{crest}_factor')]) for crest in (1, 2, 3)]
        self.assertEqual([first[columns.index(f'crest{crest}_bits')] for crest in (1, 2, 3)],
                         [law.bits_text(factor) for factor in factors], 'every crest restarted at 1')
        mixture = sum(factors) / 3
        self.assertEqual(first[columns.index('mixture_bits')], law.bits_text(mixture))
        self.assertEqual(first[columns.index('mixture_peak_bits')], law.bits_text(max(mixture, Fraction(1))))

    def test_the_forward_reading_is_empty_before_its_first_draw(self):
        with mock.patch.dict(study_e68.FORWARD_FIRST_DRAWS, {GAME: LAST + 5}):
            self.assertEqual(self.run_study(), 0)
        text = self.txt_path().read_bytes().decode('ascii')
        self.assertIn('EMPTY (no draw of this reading is on file)', text)
        self.assertNotIn(',FORWARD,', self.csv_path().read_bytes().decode('ascii'))

    def test_the_next_line_reads_no_outcome_and_has_no_factor(self):
        read = []
        original = study_e68.read_outcome

        def recording(results, draw):
            read.append(draw)
            return original(results, draw)

        with mock.patch.object(study_e68, 'read_outcome', recording):
            self.assertEqual(self.run_study(), 0)
        self.assertEqual(read, list(range(FIRST_TARGET, LAST + 1)))
        next_line = self.line_for(LAST + 1)
        columns = study_e68.CSV_COLUMNS
        self.assertEqual([next_line[columns.index(f'crest{crest}_factor')] for crest in (1, 2, 3)], ['', '', ''])
        self.assertIn(f'The laws fixed for draw {LAST + 1}', self.txt_path().read_bytes().decode('ascii'))

    def test_earlier_draws_only_the_targets_own_draw_moves_its_factor_not_its_laws(self):
        self.assertEqual(self.run_study(), 0)
        before = {line.split(',')[0]: line.split(',') for line in self.csv_lines()}
        fixtures.write_results(self.tree, GAME, LAST, version=2, reseed_from=FORWARD_AT)
        shutil.move(str(self.out), str(self.root / 'first_run'))
        self.assertEqual(self.run_study(), 0)
        after = {line.split(',')[0]: line.split(',') for line in self.csv_lines()}
        for draw in range(FIRST_TARGET, FORWARD_AT):
            self.assertEqual(after[str(draw)], before[str(draw)], f'a later draw changed draw {draw}')
        changed = [before[str(FORWARD_AT)], after[str(FORWARD_AT)]]
        self.assertEqual([row[i] for i in study_e68.LAW_COLUMNS for row in changed[:1]],
                         [row[i] for i in study_e68.LAW_COLUMNS for row in changed[1:]], 'its laws are unchanged')
        factor_columns = [study_e68.CSV_COLUMNS.index(f'crest{crest}_factor') for crest in (1, 2, 3)]
        self.assertNotEqual([changed[0][i] for i in factor_columns], [changed[1][i] for i in factor_columns])

    def test_the_laws_printed_for_the_next_draw_are_those_a_later_run_uses(self):
        self.assertEqual(self.run_study(), 0)
        next_line = self.line_for(LAST + 1)
        fixtures.write_results(self.tree, GAME, LAST + 1, version=2)
        self.assertEqual(self.run_study(), 0)
        later = self.line_for(LAST + 1, last=LAST + 1)
        self.assertEqual([next_line[i] for i in study_e68.LAW_COLUMNS], [later[i] for i in study_e68.LAW_COLUMNS])
        self.assertTrue(self.csv_path(LAST).exists(), 'the earlier report is kept beside the new one')


class TheProgramRefuses(TreeCase):
    """Section 8 and section 15, clarification 2: what is refused, and where the refusal is told."""

    def assert_console_only(self, code):
        self.assertEqual(code, study_e68.EXIT_REFUSED)
        self.assertFalse((self.out / study_e68.LOG_NAME).exists(), 'no log line for a refusal before the lock')
        self.assertFalse(self.csv_path().exists())

    def test_a_wrong_word_and_a_held_lock_are_refused_on_the_console_only(self):
        self.assert_console_only(self.run_study('BOTH', 'EXTRA'))
        self.assert_console_only(self.run_study('ALL'))
        lock = self.tree / 'records' / 'TREE.lock'
        lock.parent.mkdir(parents=True, exist_ok=True)
        lock.write_bytes(b'another command\r\n')
        self.assert_console_only(self.run_study())
        self.assertEqual(lock.read_bytes(), b'another command\r\n', 'the lock it did not take is left alone')

    def qa_tree(self, recorded: bool) -> Path:
        """An invented QA tree with invented results; with its installed record, if recorded, made for exactly its
        software as the receiver would write it."""
        qa = fixtures.make_tree(self.root / 'other', 'QA')
        fixtures.write_results(qa, GAME, LAST)
        if recorded:
            installed_record.write_record(qa, installed_record.record_of(
                qa, 'RELEASE_3900X_20261220_010000', 'ab' * 32, installed_record.methods_now(qa)))
        return qa

    def test_a_qa_tree_without_its_installed_record_is_refused_on_the_console_only_before_any_work(self):
        qa = self.qa_tree(recorded=False)
        printed = StringIO()
        with redirect_stdout(printed), mock.patch.object(sys, 'stderr', printed):
            self.assertEqual(self.run_study(tree=qa), study_e68.EXIT_REFUSED)
        self.assertIn('STOP', printed.getvalue())
        self.assertIn('no log line', printed.getvalue())
        self.assertFalse((qa / 'results' / 'studies').exists(), 'nothing computed or written')
        self.assertFalse((qa / 'records' / 'TREE.lock').exists(), 'the lock released')

    def test_a_qa_tree_whose_software_is_as_recorded_runs_the_study_rat_188(self):
        qa = self.qa_tree(recorded=True)
        self.assertEqual(self.run_study(tree=qa), 0)
        self.assertTrue((qa / 'results' / 'studies' / 'E_068' / f'E68_STUDY_{GAME}_to_{LAST}.csv').is_file())

    def test_an_unexpected_check_failure_in_a_prod_tree_is_refused_on_the_console_only(self):
        prod = fixtures.make_tree(self.root / 'prod', 'PROD')
        fixtures.write_results(prod, GAME, LAST)
        printed = StringIO()

        def broken(tree_root):
            raise RuntimeError('the declarations could not be read')

        with redirect_stdout(printed), mock.patch.object(sys, 'stderr', printed), \
                mock.patch.object(study_e68, 'check_installed', broken):
            self.assertEqual(self.run_study(tree=prod), study_e68.EXIT_REFUSED)
        self.assertIn('REFUSED: the installed software could not be checked: RuntimeError', printed.getvalue())
        self.assertFalse((prod / 'results' / 'studies').exists())
        self.assertFalse((prod / 'records' / 'TREE.lock').exists())

    def test_a_linked_output_folder_or_log_is_refused_on_the_console_only(self):
        elsewhere = self.root / 'elsewhere'
        elsewhere.mkdir()
        (self.tree / 'results').mkdir(exist_ok=True)
        kind = fixtures.make_folder_link(self.tree / 'results' / 'studies', elsewhere)
        if kind is None:
            self.skipTest('this machine can make neither a symbolic link nor a junction')
        self.assertEqual(self.run_study(), study_e68.EXIT_REFUSED)
        self.assertEqual(list(elsewhere.iterdir()), [], 'nothing written through the link')
        if kind == 'symbolic link':
            os.unlink(self.tree / 'results' / 'studies')
        else:
            os.rmdir(self.tree / 'results' / 'studies')
        self.out.mkdir(parents=True)
        try:
            os.symlink(elsewhere / 'log.txt', self.out / study_e68.LOG_NAME)
        except (OSError, NotImplementedError):
            self.skipTest('this machine cannot make a symbolic link to a file')
        self.assertEqual(self.run_study(), study_e68.EXIT_REFUSED)
        self.assertFalse((elsewhere / 'log.txt').exists())
        self.assertFalse(self.csv_path().exists())

    def assert_game_refused(self, code, words):
        self.assertEqual(code, study_e68.EXIT_GAME_NOT_DONE)
        self.assertIn(f'{GAME}', self.log_lines()[-1])
        self.assertIn(words, self.log_lines()[-1])

    def test_a_report_with_other_bytes_is_refused_and_kept(self):
        self.out.mkdir(parents=True)
        self.csv_path().write_bytes(b'other\r\n')
        self.assert_game_refused(self.run_study(), 'REFUSED')
        self.assertEqual(self.csv_path().read_bytes(), b'other\r\n')
        self.assertFalse(self.txt_path().exists())

    def test_a_leftover_writing_file_is_refused(self):
        self.out.mkdir(parents=True)
        leftover = self.out / (self.csv_path().name + study_e68.WRITING_SUFFIX)
        leftover.write_bytes(b'cut short')
        self.assert_game_refused(self.run_study(), 'is left from an earlier fault')
        self.assertFalse(self.csv_path().exists())

    def test_fewer_than_105_draws_is_refused(self):
        fixtures.write_results(self.tree, GAME, FIRST_TARGET - 1, version=2)
        self.assert_game_refused(self.run_study(), '104 draws are on file')

    def test_results_the_reader_refuses_are_refused(self):
        (self.tree / 'source_data' / f'{GAME}_results_master_ledger.csv').unlink()
        self.assert_game_refused(self.run_study(), 'could not be read')

    def test_routes_that_differ_stop_the_game_before_anything_is_written(self):
        original = law.law_route_2

        def shifted(*arguments, **keywords):
            frozen = original(*arguments, **keywords)
            return law.FrozenLaw(**{**frozen.__dict__, 'zc': frozen.zc + 1})

        with mock.patch.object(law, 'law_route_2', shifted):
            self.assert_game_refused(self.run_study(), "the two routes' laws differ")
        self.assertFalse(self.csv_path().exists())

    def test_a_route_2_fault_stops_the_game_at_its_first_target_before_any_outcome_is_read(self):
        read = []
        with mock.patch.object(law, 'ring_place_route_2', lambda position, size: (position * 512 // size) % 512), \
                mock.patch.object(study_e68, 'read_outcome', lambda *arguments: read.append(arguments) or {}):
            self.assert_game_refused(self.run_study(), f"{GAME} to {LAST}: REFUSED: STOP: the two routes' laws "
                                                       f"differ at draw {FIRST_TARGET}")
        self.assertEqual(read, [], 'no outcome read')
        self.assertFalse(self.csv_path().exists())

    def test_each_routes_factor_comes_from_its_own_law(self):
        made, used = {1: [], 2: []}, {1: [], 2: []}
        originals = {1: (law.law_route_1, law.factor_route_1), 2: (law.law_route_2, law.factor_route_2)}

        def recorder(route):
            make, factor = originals[route]

            def making(*arguments, **keywords):
                frozen = make(*arguments, **keywords)
                made[route].append(frozen)              # kept alive, so identities stay unique
                return frozen

            def factoring(frozen, *arguments):
                used[route].append(frozen)
                return factor(frozen, *arguments)
            return making, factoring

        (make_1, factor_1), (make_2, factor_2) = recorder(1), recorder(2)
        with mock.patch.object(law, 'law_route_1', make_1), mock.patch.object(law, 'factor_route_1', factor_1), \
                mock.patch.object(law, 'law_route_2', make_2), mock.patch.object(law, 'factor_route_2', factor_2):
            self.assertEqual(self.run_study(), 0)
        scored = 3 * (LAST - FIRST_TARGET + 1)
        self.assertEqual((len(used[1]), len(used[2])), (scored, scored))
        def among(frozen, objects):
            return any(frozen is other for other in objects)

        self.assertTrue(all(among(frozen, made[1]) for frozen in used[1]), 'route 1 scores with its own laws')
        self.assertTrue(all(among(frozen, made[2]) for frozen in used[2]), 'route 2 scores with its own laws')
        self.assertFalse(any(among(frozen, made[1]) for frozen in used[2]), 'never with route 1\'s law')

    def test_counts_that_differ_stop_the_game(self):
        with mock.patch.object(law, 'counts_route_2', lambda size, drawn: [0] * size):
            self.assert_game_refused(self.run_study(), f"{GAME} to {LAST}: REFUSED: STOP: the two routes' counts")

    def test_the_last_draw_is_logged_once_read_and_a_dash_before(self):
        fixtures.write_results(self.tree, GAME, FIRST_TARGET - 1, version=2)
        self.assert_game_refused(self.run_study(), f'{GAME} to {FIRST_TARGET - 1}: REFUSED')
        (self.tree / 'source_data' / f'{GAME}_results_master_ledger.csv').unlink()
        self.assert_game_refused(self.run_study(), f'{GAME} to -: REFUSED')

    def test_a_missing_study_file_is_refused(self):
        with mock.patch.object(study_e68, 'STUDY_FILES', study_e68.STUDY_FILES + ('NOT_THERE.md',)):
            self.assert_game_refused(self.run_study(), 'NOT_THERE.md is missing')
        self.assertFalse(self.csv_path().exists())

    def test_a_linked_report_name_planned_or_earlier_is_refused_for_the_game_and_not_followed(self):
        outside = self.root / 'outside.txt'
        outside.write_bytes(b'not the study\'s\r\n')
        self.out.mkdir(parents=True)
        try:
            os.symlink(outside, self.txt_path())
        except (OSError, NotImplementedError):
            self.skipTest('this machine cannot make a symbolic link to a file')
        self.assert_game_refused(self.run_study(), 'is a link or a junction')
        self.assertEqual(outside.read_bytes(), b'not the study\'s\r\n')
        self.assertFalse(self.csv_path().exists())
        os.unlink(self.txt_path())
        os.symlink(outside, self.out / f'E68_STUDY_{GAME}_to_{LAST - 1}.txt')
        self.assert_game_refused(self.run_study(), 'is a link or a junction')
        self.assertEqual(outside.read_bytes(), b'not the study\'s\r\n')
        self.assertFalse(self.csv_path().exists())

    def test_factors_that_differ_stop_the_game(self):
        with mock.patch.object(law, 'factor_route_2', lambda *arguments: Fraction(2)):
            self.assert_game_refused(self.run_study(), "the two routes' factors differ")
        self.assertFalse(self.csv_path().exists())

    def test_a_damaged_table_is_refused(self):
        with mock.patch.object(law, 'COSINE_SHA256', '0' * 64):
            self.assert_game_refused(self.run_study(), 'damaged')


class TheContinuityGuard(TreeCase):
    """Section 5 (S68-C04) and section 15, clarification 3."""

    def first_run_then_longer(self):
        self.assertEqual(self.run_study(), 0)
        fixtures.write_results(self.tree, GAME, LAST + 1, version=2)

    def test_a_longer_record_that_agrees_is_done(self):
        self.first_run_then_longer()
        self.assertEqual(self.run_study(), 0)
        self.assertIn('DONE', self.log_lines()[-1])

    def test_an_earlier_report_changed_with_its_digest_is_continuity_uncertain(self):
        self.first_run_then_longer()
        data = self.csv_path().read_bytes()
        changed = data.replace(b',PAST,', b',PAST ,', 1)
        self.csv_path().write_bytes(changed)
        text = self.txt_path().read_bytes().replace(hashlib.sha256(data).hexdigest().encode(),
                                                    hashlib.sha256(changed).hexdigest().encode())
        self.txt_path().write_bytes(text)
        self.assertEqual(self.run_study(), study_e68.EXIT_GAME_NOT_DONE)
        self.assertIn('CONTINUITY UNCERTAIN', self.log_lines()[-1])
        self.assertFalse(self.csv_path(LAST + 1).exists())

    def rewrite_earlier(self, change):
        """Change the earlier CSV by `change` (bytes to bytes) and record its new digest in its TXT, as a run that
        wrote it would have."""
        data = self.csv_path().read_bytes()
        changed = change(data)
        self.csv_path().write_bytes(changed)
        text = self.txt_path().read_bytes().replace(hashlib.sha256(data).hexdigest().encode(),
                                                    hashlib.sha256(changed).hexdigest().encode())
        self.txt_path().write_bytes(text)

    def assert_uncertain(self, words):
        self.assertEqual(self.run_study(), study_e68.EXIT_GAME_NOT_DONE)
        self.assertIn('CONTINUITY UNCERTAIN', self.log_lines()[-1])
        self.assertIn(words, self.log_lines()[-1])
        self.assertFalse(self.csv_path(LAST + 1).exists())

    def test_a_digest_valid_earlier_csv_of_any_other_form_is_continuity_uncertain(self):
        header = (','.join(study_e68.CSV_COLUMNS) + '\r\n').encode('ascii')
        changes = {
            'header only': (lambda data: header, 'lines; draws'),
            'a scored line dropped': (lambda data: data.replace(data.split(b'\r\n')[3] + b'\r\n', b'', 1),
                                      'lines; draws'),
            'a line cut short': (lambda data: data.replace(b',PAST,', b'', 1), 'missing or not whole'),
            'line feeds only': (lambda data: data.replace(b'\r\n', b'\n'), 'final line end'),
            'one line feed only': (lambda data: data.replace(b'\r\n', b'\n', 2).replace(b'\n', b'\r\n', 1),
                                   'does not end CRLF'),
            'the NEXT line dropped': (lambda data: data[:data.rindex(b'\r\n', 0, len(data) - 2) + 2],
                                      'lines; draws'),
            'the NEXT law altered': (lambda data: data[:data.rindex(b'\r\n', 0, len(data) - 2) + 2]
                                     + data[data.rindex(b'\r\n', 0, len(data) - 2) + 2:].replace(b',NEXT,', b',NEXT,1',
                                                                                                    1),
                                     'not the law this run used'),
        }
        for name, (change, words) in changes.items():
            with self.subTest(name):
                self.first_run_then_longer()
                self.rewrite_earlier(change)
                self.assert_uncertain(words)
                shutil.rmtree(self.out)
                fixtures.write_results(self.tree, GAME, LAST, version=1)

    def test_a_txt_whose_last_draw_is_not_its_names_is_continuity_uncertain(self):
        self.first_run_then_longer()
        self.txt_path().write_bytes(self.txt_path().read_bytes().replace(f'Last draw read: {LAST}'.encode(),
                                                                         f'Last draw read: {LAST - 1}'.encode()))
        self.assert_uncertain('not the draw its name gives')

    def test_an_earlier_report_whose_csv_does_not_match_its_digest_is_not_a_record(self):
        self.first_run_then_longer()
        self.csv_path().write_bytes(self.csv_path().read_bytes() + b'extra\r\n')
        self.assertEqual(self.run_study(), 0)
        self.assertIn('not counted as an earlier record', self.log_lines()[-1])

    def test_a_changed_scientific_file_is_continuity_uncertain(self):
        self.first_run_then_longer()
        text = self.txt_path().read_bytes()
        digest = hashlib.sha256((STUDY / 'collective_law_v1.py').read_bytes()).hexdigest().encode()
        self.txt_path().write_bytes(text.replace(digest, b'1' * 64))
        self.assertEqual(self.run_study(), study_e68.EXIT_GAME_NOT_DONE)
        self.assertIn('a changed study is not certified silently', self.log_lines()[-1])

    def test_results_that_now_end_before_the_latest_report_are_continuity_uncertain(self):
        fixtures.write_results(self.tree, GAME, LAST + 1, version=2)
        self.assertEqual(self.run_study(), 0)
        fixtures.write_results(self.tree, GAME, LAST, version=3)
        self.assertEqual(self.run_study(), study_e68.EXIT_GAME_NOT_DONE)
        self.assertIn('CONTINUITY UNCERTAIN', self.log_lines()[-1])
        self.assertIn('now end at draw', self.log_lines()[-1])


class TheSameDrawRangeFromAnotherVersion(TreeCase):
    """RAT-190: a TXT report that differs from this run's only in the results file's SHA-256 and ledger version,
    each at its place and in its form, beside a CSV that is this run's byte for byte, is left as it is (LEFT AS IS,
    the log saying what was found); anything else is refused as before, and the continuity guard still comes first."""

    def results_raw(self, game=GAME):
        return (self.tree / 'source_data' / f'{game}_results_master.csv').read_bytes()

    def write_raw(self, raw, version, game=GAME):
        """Put results bytes and a ledger naming them (the updater's form, its last line `version`) in the tree."""
        last = int(raw.rstrip(b'\n').split(b'\n')[-1].split(b',', 1)[0])
        (self.tree / 'source_data' / f'{game}_results_master.csv').write_bytes(raw)
        (self.tree / 'source_data' / f'{game}_results_master_ledger.csv').write_bytes(
            fixtures.ledger_bytes(game, raw, last, version))

    def append_no_change(self, game=GAME):
        """Add the line the updater's no-new-draw branch adds: the version one up, the results file named as before."""
        ledger = self.tree / 'source_data' / f'{game}_results_master_ledger.csv'
        last = sound_last_line(ledger.read_bytes())
        row = {'version': int(last['version']) + 1, 'utc': '2026-12-20T04:29:26+00:00', 'action': 'NO_CHANGE',
               'master_sha256': last['master_sha256'], 'first_draw': last['first_draw'],
               'last_draw': last['last_draw'], 'draw_count': last['draw_count'], 'added_count': 0,
               'grab_file': last['grab_file'], 'grab_sha256': last['grab_sha256'],
               'tool_version': last['tool_version'], 'tool_sha256': last['tool_sha256'],
               'note': '25 overlapping draws matched'}
        ledger.write_bytes(ledger.read_bytes() + ledger_line(row))

    def equal_total_raw(self, raw, draw, same=True):
        """The results bytes with one draw's main numbers replaced by another legal set: with the same total (so
        the same total place, same=True) or with a total one higher (same=False). Its date and extra unchanged."""
        rows = raw.split(b'\n')
        at = next(i for i, row in enumerate(rows) if row.startswith(f'{draw},'.encode()))
        fields = rows[at].decode('ascii').split(',')
        main = [int(n) for n in fields[2:9]]
        high = REAL_BARRELS[GAME][1]
        for a, c in combinations(main, 2):
            for b in range(1, high + 1):
                d = a + c - b + (0 if same else 1)
                if (b not in main and 1 <= d <= high and d not in main and d != b
                        and sorted(main) != sorted(set(main) - {a, c} | {b, d})):
                    new = [b if n == a else d if n == c else n for n in main]
                    rows[at] = ','.join(fields[:2] + [str(n) for n in new] + fields[9:]).encode('ascii')
                    return b'\n'.join(rows)
        raise AssertionError('no replacement found')

    def first_pair(self):
        self.assertEqual(self.run_study(), 0)
        return self.csv_path().read_bytes(), self.txt_path().read_bytes()

    def assert_left(self, pair, words):
        self.assertEqual(self.run_study(), 0)
        self.assertEqual((self.csv_path().read_bytes(), self.txt_path().read_bytes()), pair)
        self.assertIn(f'{GAME} to {LAST}: LEFT AS IS: {words}', self.log_lines()[-1])

    def assert_refused(self, pair):
        self.assertEqual(self.run_study(), study_e68.EXIT_GAME_NOT_DONE)
        self.assertIn(f'{GAME} to {LAST}: REFUSED', self.log_lines()[-1])
        self.assertIn('exists with other bytes', self.log_lines()[-1])
        self.assertEqual((self.csv_path().read_bytes(), self.txt_path().read_bytes()), pair)

    def test_after_a_no_change_update_both_reports_are_left_and_the_readings_printed(self):
        pair = self.first_pair()
        self.append_no_change()
        printed = StringIO()
        with redirect_stdout(printed):
            self.assert_left(pair, 'stored ledger version 1, read version 2, results SHA-256 the same, same draw range '
                                   'and identical E_68 CSV, original TXT retained')
        said = printed.getvalue()
        self.assertIn(f'{GAME}: LEFT AS IS (to draw {LAST}): stored ledger version 1, read version 2', said)
        self.assertIn(f'E_68 {GAME} through {LAST}. Forward test', said)
        self.assertIn('E_68 study finished: every game done or left as it was.', said)

    def test_two_no_change_updates_in_turn_are_each_compared_with_the_original_txt(self):
        pair = self.first_pair()
        self.append_no_change()
        self.assert_left(pair, 'stored ledger version 1, read version 2, results SHA-256 the same')
        self.append_no_change()
        self.assert_left(pair, 'stored ledger version 1, read version 3, results SHA-256 the same')

    def test_a_lower_version_from_a_copy_is_left(self):
        fixtures.write_results(self.tree, GAME, LAST, version=3)
        pair = self.first_pair()
        fixtures.write_results(self.tree, GAME, LAST, version=2)
        self.assert_left(pair, 'stored ledger version 3, read version 2, results SHA-256 the same')

    def test_a_changed_sha256_with_the_same_e68_output_is_left_and_named(self):
        pair = self.first_pair()
        raw = self.equal_total_raw(self.results_raw(), 1200)
        self.assertNotEqual(raw, self.results_raw())
        self.write_raw(raw, 1)
        self.assert_left(pair, 'stored ledger version 1, read version 1, results SHA-256 changed, same draw range '
                               'and identical E_68 CSV')
        self.write_raw(raw, 4)
        self.assert_left(pair, 'stored ledger version 1, read version 4, results SHA-256 changed')

    def test_a_replacement_that_changes_the_csv_is_refused(self):
        pair = self.first_pair()
        self.write_raw(self.equal_total_raw(self.results_raw(), 1250, same=False), 2)
        self.assert_refused(pair)

    def test_a_txt_with_anything_else_different_is_refused_and_nothing_changes(self):
        csv, txt = self.first_pair()
        self.append_no_change()
        sha = hashlib.sha256(self.results_raw()).hexdigest().encode()
        version_line = f'Results file ledger version and draws: 1; 1144 to {LAST}'.encode()
        sha_line = b'Results file SHA-256: ' + sha
        self.assertIn(version_line, txt)
        self.assertIn(sha_line, txt)
        faults = {
            'a SHA-256 one digit short': txt.replace(sha, sha[:-1]),
            'a SHA-256 one digit long': txt.replace(sha, sha + b'0'),
            'a SHA-256 in upper case': txt.replace(sha, sha.upper()),
            'a SHA-256 with a letter that is not hexadecimal': txt.replace(sha, b'g' + sha[1:]),
            'an empty version': txt.replace(version_line, version_line.replace(b': 1;', b': ;')),
            'a version with a leading zero': txt.replace(version_line, version_line.replace(b': 1;', b': 01;')),
            'a version with a sign': txt.replace(version_line, version_line.replace(b': 1;', b': +1;')),
            'a version with a letter': txt.replace(version_line, version_line.replace(b': 1;', b': 1a;')),
            'a version of nought': txt.replace(version_line, version_line.replace(b': 1;', b': 0;')),
            'a changed draw range': txt.replace(version_line, version_line.replace(b'1144 to', b'1145 to')),
            'the two lines swapped': txt.replace(sha_line, b'@').replace(version_line, sha_line).replace(b'@',
                                                                                                          version_line),
            'the SHA-256 line twice': txt.replace(sha_line, sha_line + b'\r\n' + sha_line),
            'a changed identity line': txt.replace(b'Study ID: ', b'Study ID:  '),
            'a changed summary': txt.replace(b'Mixture: final', b'Mixture:  final', 1),
            'a bare line feed': txt.replace(b'\r\n', b'\n', 1),
            'no final line end': txt[:-2],
            'a line added': txt + b'one more line\r\n',
            'a line removed': txt.replace(sha_line + b'\r\n', b''),
        }
        for name, changed in faults.items():
            with self.subTest(name):
                self.assertNotEqual(changed, txt)
                self.txt_path().write_bytes(changed)
                self.assert_refused((csv, changed))

    def test_a_changed_csv_is_refused_as_before(self):
        csv, txt = self.first_pair()
        self.append_no_change()
        changed = csv.replace(b',PAST,', b',PAST ,', 1)
        self.csv_path().write_bytes(changed)
        self.assert_refused((changed, txt))

    def test_a_txt_with_other_bytes_beside_no_csv_is_refused(self):
        csv, txt = self.first_pair()
        self.csv_path().unlink()
        self.append_no_change()
        self.assertEqual(self.run_study(), study_e68.EXIT_GAME_NOT_DONE)
        self.assertIn('exists with other bytes', self.log_lines()[-1])
        self.assertEqual(self.txt_path().read_bytes(), txt)
        self.assertFalse(self.csv_path().exists())

    def test_results_rolled_back_to_an_eligible_earlier_pair_are_continuity_uncertain(self):
        pair = self.first_pair()
        fixtures.write_results(self.tree, GAME, LAST + 1, version=2)
        self.assertEqual(self.run_study(), 0)
        self.assertTrue(self.csv_path(LAST + 1).exists())
        fixtures.write_results(self.tree, GAME, LAST, version=3)
        self.assertEqual(self.run_study(), study_e68.EXIT_GAME_NOT_DONE)
        self.assertIn(f'{GAME} to {LAST}: CONTINUITY UNCERTAIN', self.log_lines()[-1])
        self.assertEqual((self.csv_path().read_bytes(), self.txt_path().read_bytes()), pair)

    def test_one_game_left_while_the_other_is_refused_ends_with_exit_3(self):
        other = 'OZLOTTO'
        other_last = fixtures.get_profile(other).first_draw + 110
        fixtures.write_results(self.tree, other, other_last)
        with mock.patch.dict(study_e68.FORWARD_FIRST_DRAWS, {other: other_last - 2}):
            self.assertEqual(self.run_study('BOTH'), 0)
            other_txt = self.out / f'E68_STUDY_{other}_to_{other_last}.txt'
            self.append_no_change()
            self.append_no_change(other)
            other_txt.write_bytes(other_txt.read_bytes().replace(b'Study ID: ', b'Study ID:  '))
            self.assertEqual(self.run_study('BOTH'), study_e68.EXIT_GAME_NOT_DONE)
        self.assertIn(f'{GAME} to {LAST}: LEFT AS IS: stored ledger version 1, read version 2', self.log_lines()[-1])
        self.assertIn(f'{other} to {other_last}: REFUSED', self.log_lines()[-1])

    def test_the_check_itself_on_bytes(self):
        this_run = (b'head\r\nResults file SHA-256: ' + b'a' * 64 + b'\r\nResults file ledger version and draws: 5; '
                    b'1 to 9\r\ntail\r\n')
        self.assertEqual(study_e68.same_output_as_on_disk(this_run.replace(b': 5;', b': 4;'), this_run), ('4', False))
        self.assertEqual(study_e68.same_output_as_on_disk(this_run.replace(b'a' * 64, b'b' * 64), this_run),
                         ('5', True))
        self.assertEqual(study_e68.same_output_as_on_disk(
            this_run.replace(b'a' * 64, b'0' * 64).replace(b': 5;', b': 12;'), this_run), ('12', True))
        self.assertIsNone(study_e68.same_output_as_on_disk(this_run.replace(b'tail', b'tall'), this_run))
        self.assertIsNone(study_e68.same_output_as_on_disk(this_run.replace(b'head', b'Head'), this_run))
        self.assertIsNone(study_e68.same_output_as_on_disk(this_run, this_run.replace(b'Results file SHA', b'X')))

    def rat190_rules_hold(self, module) -> bool:
        """RAT-190's rules on one program: a version-only change left; a SHA-256 in upper case, a version with a
        leading zero, a changed summary and a TXT beside no CSV refused, nothing changed; and results rolled back
        under a later report CONTINUITY UNCERTAIN."""
        if self.out.exists():
            shutil.move(str(self.out), str(self.root / f'run_{len(list(self.root.iterdir()))}'))
        fixtures.write_results(self.tree, GAME, LAST, version=1)
        if self.run_study(module=module) != 0:
            return False
        csv, txt = self.csv_path().read_bytes(), self.txt_path().read_bytes()
        self.append_no_change()
        if self.run_study(module=module) != 0 or self.txt_path().read_bytes() != txt:
            return False
        sha = hashlib.sha256(self.results_raw()).hexdigest().encode()
        for changed in (txt.replace(sha, sha.upper()), txt.replace(b'draws: 1;', b'draws: 01;'),
                        txt.replace(b'Mixture: final', b'Mixture:  final', 1)):
            self.txt_path().write_bytes(changed)
            if self.run_study(module=module) != study_e68.EXIT_GAME_NOT_DONE or self.txt_path().read_bytes() != changed:
                return False
        self.txt_path().write_bytes(txt)
        self.csv_path().unlink()
        if self.run_study(module=module) != study_e68.EXIT_GAME_NOT_DONE or self.csv_path().exists():
            return False
        self.csv_path().write_bytes(csv)
        fixtures.write_results(self.tree, GAME, LAST + 1, version=5)
        if self.run_study(module=module) != 0:
            return False
        fixtures.write_results(self.tree, GAME, LAST, version=6)
        return (self.run_study(module=module) == study_e68.EXIT_GAME_NOT_DONE
                and 'CONTINUITY UNCERTAIN' in self.log_lines()[-1])

    def test_the_real_program_keeps_rat190s_rules_and_every_planted_fault_is_caught(self):
        self.assertTrue(self.rat190_rules_hold(study_e68))
        faults = {
            "the SHA-256's form not checked": (
                'if len(old_sha) != 64 or any(byte not in SHA256_DIGITS for byte in old_sha):',
                'if len(old_sha) != 64:'),
            'a version with a leading zero taken': (
                "if not old_version or old_version.startswith(b'0'):", 'if not old_version:'),
            'the rest of the TXT not compared': (
                'if rebuilt != on_disk:', 'if rebuilt[:sha_at] != on_disk[:sha_at]:'),
            'the CSV beside it not required': (
                '(folder / csv_name).is_file() and (folder / csv_name).read_bytes() == new_csv', 'True'),
            'the continuity guard skipped when a TXT is left': (
                '    check_continuity(work, reports[-1] if reports else None)\n    if all(',
                '    if left_note is None:\n        check_continuity(work, reports[-1] if reports else None)\n'
                '    if all('),
        }
        for name, (old, new) in faults.items():
            with self.subTest(name):
                faulty = planted(STUDY / 'study_e68.py', old, new, name.replace(' ', '_').replace("'", ''))
                faulty.FORWARD_FIRST_DRAWS[GAME] = FORWARD_AT
                self.assertFalse(self.rat190_rules_hold(faulty), f'the planted fault "{name}" was not caught')


class PlantedFaultsInTheProgram(TreeCase):
    """Section 9.1's planted faults in the program, each one replacement in a copy of study_e68.py; the program's
    tests' checks must catch every one."""

    def forward_split_is_right(self, module) -> bool:
        if self.run_study(module=module) != 0:
            return False
        kinds = {int(line.split(',')[0]): line.split(',')[1] for line in self.csv_lines()}
        first = self.line_for(FORWARD_AT)
        columns = study_e68.CSV_COLUMNS
        factors = [Fraction(first[columns.index(f'crest{crest}_factor')]) for crest in (1, 2, 3)]
        return (kinds[FORWARD_AT - 1] == 'PAST' and kinds[FORWARD_AT] == 'FORWARD'
                and [first[columns.index(f'crest{crest}_bits')] for crest in (1, 2, 3)]
                == [law.bits_text(factor) for factor in factors]
                and first[columns.index('mixture_bits')] == law.bits_text(sum(factors) / 3))

    def earlier_only_is_right(self, module) -> bool:
        if self.run_study(module=module) != 0:
            return False
        before = {line.split(',')[0]: line.split(',') for line in self.csv_lines()}
        fixtures.write_results(self.tree, GAME, LAST, version=2, reseed_from=FORWARD_AT)
        shutil.move(str(self.out), str(self.root / f'run_{len(list(self.root.iterdir()))}'))
        if self.run_study(module=module) != 0:
            return False
        after = {line.split(',')[0]: line.split(',') for line in self.csv_lines()}
        return all(after[str(draw)] == before[str(draw)] for draw in range(FIRST_TARGET, FORWARD_AT)) and \
            [before[str(FORWARD_AT)][i] for i in study_e68.LAW_COLUMNS] == \
            [after[str(FORWARD_AT)][i] for i in study_e68.LAW_COLUMNS]

    def test_the_real_program_passes_both_checks(self):
        self.assertTrue(self.forward_split_is_right(study_e68))
        shutil.move(str(self.out), str(self.root / 'first'))
        self.assertTrue(self.earlier_only_is_right(study_e68))

    def test_every_planted_fault_in_the_program_is_caught(self):
        faults = {
            "the target's draw let into the fit": (
                'earlier = [[int(number) for number in row] for row in view.main]',
                'earlier = [[int(number) for number in row] for row in view.main][1:] + ([list(read_outcome('
                'results, target)["MAIN"])] if target <= results.last_draw else [[int(n) for n in view.main[-1]]])',
                self.earlier_only_is_right),
            'a restart of the mixture alone': (
                "reading = readings[FORWARD if target >= first_forward else PAST]",
                "reading = readings[FORWARD if target >= first_forward else PAST]\n"
                "            if target == first_forward:\n"
                "                reading.wealths.by_crest = list(readings[PAST].wealths.by_crest)",
                self.forward_split_is_right),
            'the forward start one draw late': (
                'target >= first_forward else PAST', 'target > first_forward else PAST', self.forward_split_is_right),
            'the forward start one draw early': (
                'target >= first_forward else PAST', 'target >= first_forward - 1 else PAST',
                self.forward_split_is_right),
        }
        for name, (old, new, check) in faults.items():
            with self.subTest(name):
                faulty = planted(STUDY / 'study_e68.py', old, new, name.replace(' ', '_').replace("'", ''))
                faulty.FORWARD_FIRST_DRAWS[GAME] = FORWARD_AT
                if self.out.exists():
                    shutil.move(str(self.out), str(self.root / f'run_{len(list(self.root.iterdir()))}'))
                fixtures.write_results(self.tree, GAME, LAST, version=1)
                self.assertFalse(check(faulty), f'the planted fault "{name}" was not caught')


class TheIdentityAndTheRelease(unittest.TestCase):
    """RAT-188 items 3, 4 and 9: the identity covers the two scientific files while all four must be present; a
    release carries the study in the reporting part and Run_Studies.bat in the root part."""

    def test_a_changed_file_of_the_identity_is_met_here_before_it_stops_the_study_in_every_tree(self):
        self.assertEqual({name: study_e68.file_sha256(STUDY / name) for name in study_e68.IDENTITY_FILES}, IDENTITY_NOW,
                         'read the remark at IDENTITY_NOW before changing it')

    def test_the_law_it_calculates_with_is_the_file_it_names_whatever_lies_elsewhere_in_the_tree(self):
        with tempfile.TemporaryDirectory() as folder:
            tree = Path(folder).resolve() / 'x_DEV'
            for part in ('src', 'infrastructure/shared'):
                shutil.copytree(DEV_ROOT / part, tree / part, ignore=shutil.ignore_patterns('__pycache__'))
            for place in (tree, tree / 'src', tree / 'src/methods'):
                (place / 'collective_law_v1.py').write_bytes(b"raise RuntimeError('another file of the same name')\r\n")
            program = tree / 'src/reporting/studies/E_068/study_e68.py'
            load = ('import importlib.util, sys; found = importlib.util.spec_from_file_location("study_e68", sys.argv[1]); '
                    'study = importlib.util.module_from_spec(found); found.loader.exec_module(study); print(study.law.__file__)')
            done = subprocess.run([sys.executable, '-I', '-B', '-c', load, str(program)], capture_output=True, text=True,
                                  cwd=tree)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual(Path(done.stdout.strip()), program.with_name('collective_law_v1.py'))

    def test_the_identity_names_the_two_scientific_files_and_not_the_readme_or_the_bat(self):
        self.assertEqual(study_e68.IDENTITY_FILES, ('collective_law_v1.py', 'study_e68.py'))
        text = '\n'.join(study_e68.identity_lines())
        for name in study_e68.IDENTITY_FILES:
            self.assertIn(f'Study file {name} SHA-256: {hashlib.sha256((STUDY / name).read_bytes()).hexdigest()}',
                          text)
        self.assertNotIn('README_E68_STUDY.md', text)
        self.assertNotIn('Run_Study_E68.bat', text)

    def test_a_readme_or_bat_change_leaves_the_identity_alone_and_a_python_change_moves_it(self):
        before = study_e68.identity_lines()
        real_sha = study_e68.file_sha256

        def altered(name):
            def sha(path):
                return '0' * 64 if Path(path).name == name else real_sha(path)
            return sha

        for name in ('README_E68_STUDY.md', 'Run_Study_E68.bat'):
            with mock.patch.object(study_e68, 'file_sha256', altered(name)):
                self.assertEqual(study_e68.identity_lines(), before, name)
        for name in study_e68.IDENTITY_FILES:
            with mock.patch.object(study_e68, 'file_sha256', altered(name)):
                self.assertNotEqual(study_e68.identity_lines(), before, name)

    def test_all_four_files_are_still_required(self):
        self.assertEqual(set(study_e68.STUDY_FILES) - set(study_e68.IDENTITY_FILES),
                         {'README_E68_STUDY.md', 'Run_Study_E68.bat'})
        self.assertEqual(study_e68.missing_study_files(), [])
        with mock.patch.object(study_e68, 'STUDY_FOLDER', STUDY.parent):
            self.assertEqual(study_e68.missing_study_files(), list(study_e68.STUDY_FILES))

    def test_a_release_carries_the_study_in_the_reporting_part_and_run_studies_in_the_root_part(self):
        parts = layout.part_files(DEV_ROOT)
        for name in study_e68.STUDY_FILES:
            self.assertIn(f'src/reporting/studies/E_068/{name}', parts['reporting'])
            self.assertNotIn(f'src/reporting/studies/E_068/{name}', parts['engine'])
        self.assertIn('Run_Studies.bat', layout.ROOT_FILES)
        self.assertIn('Run_Studies.bat', parts['root'])
        self.assertFalse((DEV_ROOT / 'studies').exists(), 'the old place is gone')

    def test_run_studies_lists_e68_on_one_line_with_its_warning_bound_to_it(self):
        text = (DEV_ROOT / 'Run_Studies.bat').read_bytes().decode('ascii')
        self.assertIn('\r\ncall :study "src\\reporting\\studies\\E_068\\Run_Study_E68.bat" E_68\r\n', text)
        self.assertIn(':study\r\n', text)
        self.assertIn('call "%ROOT%%~1"\r\nset "RC=%ERRORLEVEL%"\r\nif not "%RC%"=="0" goto :study_failed\r\n', text)
        self.assertNotIn('if errorlevel', text, 'a negative exit code must not pass as clean (R188-C03)')
        self.assertIn('set "ERRORLEVEL="\r\n', text)
        self.assertTrue(text.endswith('exit /b 0\r\n'))
        self.assertTrue((STUDY / 'Run_Study_E68.bat').read_bytes().decode('ascii').count('..\\..\\..\\..'), 1)

    def test_run_research_passes_over_an_explicit_empty_word_before_help_r188_c02(self):
        text = (DEV_ROOT / 'Run_Research.bat').read_bytes().decode('ascii')
        self.assertIn(':scan_words\r\nif not "%~1"=="" goto :look_at_word\r\nif "%1"=="" goto :run_studies\r\n'
                      'shift /1\r\ngoto :scan_words\r\n', text)
        self.assertLess(text.index('if not "%CODE%"=="0" goto :skipped_job'), text.index(':scan_words'))


class ThePlainLines(TreeCase):
    """RAT-188 item 8: after its run the study prints the forward test, then the exploratory past reading."""

    def printed_run(self, *words):
        printed = StringIO()
        with redirect_stdout(printed):
            code = self.run_study(*words)
        return code, printed.getvalue()

    def test_the_forward_test_then_the_past_reading_in_plain_words_on_done_and_left_as_is(self):
        for expected in ('DONE', 'LEFT AS IS'):
            code, printed = self.printed_run()
            self.assertEqual(code, 0)
            self.assertIn(f'{GAME}: {expected}', printed)
            forward = printed.index(f'E_68 {GAME} through {LAST}. Forward test, {LAST - FORWARD_AT + 1} draws: now ')
            past = printed.index(f'E_68 {GAME} through {LAST}. Past reading (exploratory), '
                                 f'{FORWARD_AT - FIRST_TARGET} draws: now ')
            self.assertLess(forward, past)
            self.assertIn('the 10-bit threshold has not been reached.', printed)

    def test_an_empty_forward_test_and_a_refused_game_are_said_plainly(self):
        with mock.patch.dict(study_e68.FORWARD_FIRST_DRAWS, {GAME: LAST + 5}):
            code, printed = self.printed_run()
        self.assertIn(f'E_68 {GAME} through {LAST}. Forward test: EMPTY (no draw of it is on file yet).', printed)
        self.out.joinpath(f'E68_STUDY_{GAME}_to_{LAST}.csv').write_bytes(b'other\r\n')
        code, printed = self.printed_run()
        self.assertEqual(code, study_e68.EXIT_GAME_NOT_DONE)
        self.assertIn(f'E_68 {GAME}: REFUSED; no reading this time', printed)

    def test_the_bands_plain_words_for_both_readings_decided_by_the_peak_r188_c01(self):
        expected = {
            study_e68.FORWARD: ('has not been reached', 'noting band has been reached (worth noting; not a finding)',
                                'strong evidence by this declared test'),
            study_e68.PAST: ('has not been reached', 'exploratory: the 10-bit band has been reached; this warrants '
                             'attention only', 'exploratory: the 20-bit band has been reached; this warrants '
                             'attention only, and the forward test decides')}
        for name, words in expected.items():
            for level, peak in enumerate((Fraction(1023), Fraction(1024), Fraction(2 ** 20))):
                reading = study_e68.Reading(name)
                reading.draws = [1, 2]
                reading.wealths.by_crest = [Fraction(1, 2)] * 3      # the final value below the peak
                reading.peak = peak
                line = study_e68.plain_line(GAME, 9, reading)
                self.assertIn(words[level], line, (name, level))
                self.assertIn(f'now -1.000 bits, peak {law.bits_text(peak)} bits', line)
                if name == study_e68.PAST:
                    self.assertNotIn('evidence', line, 'a past reading is never evidence')


class TheFilesForm(unittest.TestCase):
    """The study's own files, Run_Studies.bat and this test file are in the project's text form (UTF-8, no BOM, no
    NUL, CRLF)."""

    def test_the_study_files_pass_the_file_form_check(self):
        names = ([f'src/reporting/studies/E_068/{name}' for name in study_e68.STUDY_FILES]
                 + ['Run_Studies.bat', 'Run_Research.bat', 'tests/test_research_study_E_068.py'])
        self.assertEqual(file_form.faults_of_files(DEV_ROOT, names), [])
        for name in names:
            data = (DEV_ROOT / name).read_bytes()
            self.assertEqual(data.count(b'\r\n'), data.count(b'\n'), name)
            self.assertFalse(data.startswith(b'\xef\xbb\xbf') or b'\x00' in data, name)


if __name__ == '__main__':
    unittest.main()
