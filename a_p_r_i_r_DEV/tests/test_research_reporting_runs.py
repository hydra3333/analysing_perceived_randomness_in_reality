"""Tests of phase 3's slice P3-S2: MR8, the longest run of draws with three or more main hits.

Each test is named for the rule it proves. Both tails and the mean are checked against full listing of every
sequence of successes and failures, which shares nothing with the code's tables; the track table's stretches and
runs against invented records whose gaps and hits are chosen by hand. No file is read and no draw is used.
(doc/Predictive_Randomness_Reporting_Phase_3_Amendment_v0_2.md, RAT-105, sections 4 and 5, with the reviewer's
qualifications 5 and 6; R3 v0.5 section 17.6, MR8.)
"""
import itertools
import math
import unittest
from fractions import Fraction as F
from types import SimpleNamespace

from reporting import fair_laws as fl
from reporting import measures as ms
from reporting import ranking_reports as rr
from reporting import shading
from reporting import track_table as tt
from research.forecast_engine import FORECAST
from test_research_reporting_measures import a_row, measured_table, wins_of

POWERBALL, OZLOTTO = fl.laws_of_game('POWERBALL'), fl.laws_of_game('OZLOTTO')
# Stretch structures listed in full: one stretch, several, with stretches of one draw among them.
STRUCTURES = ((1,), (5,), (10,), (3, 4), (2, 1, 5), (6, 6), (1, 1, 1, 1))
# The first draw of the invented records.
FIRST = 1001


def listed_law(chance: F, stretches) -> dict:
    """{longest run: exact chance} over stretches of these lengths, by listing every sequence of successes (chance
    `chance` each) and failures: the oracle."""
    law = {}
    for sequence in itertools.product((0, 1), repeat=sum(stretches)):
        chance_of = math.prod(chance if success else 1 - chance for success in sequence)
        longest, start = 0, 0
        for length in stretches:
            run = 0
            for success in sequence[start:start + length]:
                run = run + 1 if success else 0
                longest = max(longest, run)
            start += length
        law[longest] = law.get(longest, F(0)) + chance_of
    return law


def score(top: int, worst: int) -> dict:
    """A Powerball score line with these main hits for TOP and WORST, no Powerball hit and no prize."""
    return {'matches': {'MAIN': {'top': top, 'worst': worst}, 'POWERBALL': {'top': 0, 'worst': 0}},
            'divisions': {'top': 0, 'worst': 0}}


def records_of(hits: dict, last: int):
    """Invented Powerball records of one method: hits is {draw: (TOP main hits, WORST main hits)} for its scored
    draws; every other draw from FIRST to `last` has no line (a gap)."""
    status = SimpleNamespace(withdrawn_from=None, withdrawn_reason=None, eligible_from=None)
    facts = SimpleNamespace(status=FORECAST, reason=None, result_on_file=True)
    state = SimpleNamespace(variant=SimpleNamespace(identity='E_901/RUNS_V1'), first_target=FIRST, status=status,
                            targets={draw: facts for draw in hits},
                            score_contents={draw: score(*pair) for draw, pair in hits.items()})
    return SimpleNamespace(game_id='POWERBALL', workable=[state], results=SimpleNamespace(last_draw=last))


def rows_at(hits: dict, last: int) -> dict:
    """{readout: TrackRow} of the invented method at its last draw."""
    return {row.readout: row for row in tt.TrackTable(records_of(hits, last)).through(last)}


class TheLaw(unittest.TestCase):
    """RAT-105 4.2: both tails exact, worked directly; the mean from the actual stretches."""

    def test_both_tails_and_the_mean_equal_the_listed_law_in_both_games_with_and_without_gaps(self):
        for laws in (POWERBALL, OZLOTTO):
            chance = laws.main_at_least[fl.LONGEST_RUN_HITS]
            for stretches in STRUCTURES:
                law = listed_law(chance, stretches)
                asked = [fl.longest_run_request(stretches, run) for run in range(max(stretches) + 1)]
                answers = fl.answer(laws, asked + [fl.run_luck_request(stretches)])
                for run in range(max(stretches) + 1):
                    tails = answers[fl.longest_run_request(stretches, run)]
                    self.assertEqual(tails.kind, fl.EXACT)
                    up = float(sum(p for longest, p in law.items() if longest >= run))
                    low = float(sum(p for longest, p in law.items() if longest <= run))
                    self.assertAlmostEqual(math.exp(tails.log_up_low) / up, 1.0, places=11, msg=(stretches, run))
                    self.assertAlmostEqual(math.exp(tails.log_lo_low) / low, 1.0, places=11, msg=(stretches, run))
                mean = float(sum(longest * p for longest, p in law.items()))
                self.assertAlmostEqual(answers[fl.run_luck_request(stretches)], mean, places=12)

    def test_a_longest_run_of_nought_has_p_up_one_and_p_lo_no_success_at_all(self):
        request = fl.longest_run_request((40, 10), 0)
        tails = fl.answer(POWERBALL, [request])[request]
        self.assertEqual(tails.log_up_low, 0.0)
        self.assertAlmostEqual(tails.log_lo_low, 50 * math.log(1 - float(POWERBALL.main_at_least[3])), places=10)

    def test_the_figures_the_amendment_gives_for_450_draws_without_a_gap(self):
        chance_of = lambda laws, run, draws: math.exp(fl.answer(laws, [fl.longest_run_request((draws,), run)])[
            fl.longest_run_request((draws,), run)].log_up_low)
        for run, printed in ((3, 0.536), (4, 0.0907), (5, 0.0118), (6, 0.00147)):
            self.assertAlmostEqual(chance_of(POWERBALL, run, 450) / printed, 1.0, delta=0.005)
        for run, printed in ((2, 0.746), (3, 0.0739), (4, 0.00433)):
            self.assertAlmostEqual(chance_of(OZLOTTO, run, 450) / printed, 1.0, delta=0.005)
        luck = lambda laws, draws: fl.answer(laws, [fl.run_luck_request((draws,))])[fl.run_luck_request((draws,))]
        self.assertAlmostEqual(luck(POWERBALL, 450), 2.64, places=2)
        self.assertAlmostEqual(luck(OZLOTTO, 450), 1.82, places=2)

    def test_a_gap_changes_the_law_and_equal_stretches_give_equal_figures(self):
        one, split = fl.longest_run_request((40,), 3), fl.longest_run_request((20, 20), 3)
        answers = fl.answer(POWERBALL, [one, split])
        self.assertLess(answers[split].log_up_low, answers[one].log_up_low, 'a run cannot cross the gap')
        again = fl.answer(POWERBALL, [fl.longest_run_request((20, 20), 3)])
        self.assertEqual(again[split], answers[split])

    def test_a_request_gets_the_same_answer_alone_and_among_every_other_to_the_last_bit(self):
        every = {fl.longest_run_request((draws,), draws // 40) for draws in range(1, 451, 7)}
        every |= {fl.run_luck_request((draws,)) for draws in range(1, 451, 7)}
        every |= {fl.longest_run_request((100, 3, 200), 5), fl.run_luck_request((100, 3, 200))}
        together = fl.answer(POWERBALL, every)
        for request in sorted(every)[::9]:
            self.assertEqual(fl.answer(POWERBALL, [request])[request], together[request], request)

    def test_runs_that_cannot_be_are_refused(self):
        for request in (fl.longest_run_request((), 0), fl.longest_run_request((5,), 6), fl.longest_run_request((0, 4), 1),
                        fl.longest_run_request((5,), -1), fl.run_luck_request(())):
            with self.assertRaises(fl.LawFault):
                fl.answer(POWERBALL, [request])


class TheTrackTable(unittest.TestCase):
    """RAT-105 4.1: stretches of consecutive scored draw numbers; a draw without a score ends a run."""

    def test_a_draw_without_a_score_ends_a_stretch_and_a_run(self):
        hits = {1001: (1, 0), 1002: (3, 0), 1003: (4, 0), 1004: (3, 3), 1006: (5, 3), 1007: (3, 3), 1008: (0, 0)}
        rows = rows_at(hits, 1008)
        self.assertEqual(rows[tt.TOP].stretch_lengths, (4, 3))
        self.assertEqual((rows[tt.TOP].longest_run, rows[tt.TOP].longest_run_first_draw,
                          rows[tt.TOP].longest_run_last_draw), (3, 1002, 1004))
        # WORST: 1004 alone, then 1006 and 1007: the gap at 1005 ends the run, so its longest is 2, not 3.
        self.assertEqual((rows[tt.WORST].longest_run, rows[tt.WORST].longest_run_first_draw), (2, 1006))

    def test_a_draw_with_fewer_hits_ends_a_run_and_the_first_of_equal_runs_is_shown(self):
        hits = {draw: (3, 2) for draw in range(1001, 1009)}
        hits.update({1003: (2, 2), 1006: (1, 2)})
        rows = rows_at(hits, 1008)
        self.assertEqual(rows[tt.TOP].stretch_lengths, (8,))
        self.assertEqual((rows[tt.TOP].longest_run, rows[tt.TOP].longest_run_first_draw), (2, 1001))
        self.assertEqual((rows[tt.WORST].longest_run, rows[tt.WORST].longest_run_last_draw), (0, None))

    def test_a_run_that_fills_its_stretch_and_ends_at_the_edge_is_counted_whole(self):
        hits = {1001: (0, 0), 1002: (3, 0), 1003: (6, 0), 1005: (3, 0), 1006: (3, 0), 1007: (3, 0)}
        top = rows_at(hits, 1007)[tt.TOP]
        self.assertEqual(top.stretch_lengths, (3, 3))
        self.assertEqual((top.longest_run, top.longest_run_first_draw, top.longest_run_last_draw), (3, 1005, 1007))

    def test_a_row_whose_runs_do_not_agree_with_it_is_refused(self):
        row = a_row('E_901/A', tt.TOP, 40, 80, 2, wins_of(9))
        for wrong in (dict(stretch_lengths=(30,)), dict(stretch_lengths=(30, 9, 1, 0)), dict(longest_run=41),
                      dict(longest_run=2, longest_run_last_draw=None), dict(longest_run=0, longest_run_last_draw=1200)):
            with self.assertRaisesRegex(ValueError, 'stretches'):
                ms.requests_of_row(POWERBALL, tt.TrackRow(**dict(vars(row), **wrong)))


class TheMeasure(unittest.TestCase):
    """RAT-105 4.3 and 5: MR8 in the registry, a row's figure, the sort and the words."""

    def test_mr8_is_one_test_with_one_sort_by_z_on_by_default(self):
        for laws in (POWERBALL, OZLOTTO):
            sorts = [sort for sort in ms.sorts_of(laws) if sort.measure == 'MR8']
            self.assertEqual([(sort.identity, sort.kind, sort.default_on) for sort in sorts], [('MR8.Z', ms.BY_Z, True)])
            self.assertTrue(next(m for m in ms.measures_of(laws) if m.identity == 'MR8').tested)

    def test_a_tracks_figure_is_its_longest_run_against_luck_over_its_own_stretches(self):
        row = tt.TrackRow(**dict(vars(a_row('E_901/A', tt.TOP, 40, 120, 2, wins_of(9))), stretch_lengths=(25, 15),
                                 longest_run=4, longest_run_last_draw=1190))
        twin = tt.TrackRow(**dict(vars(row), identity='E_902/B'))
        found = measured_table(POWERBALL, [row, twin])
        figure = found[0].figures['MR8']
        self.assertEqual(figure.observed, 4)
        luck = fl.answer(POWERBALL, [fl.run_luck_request((25, 15))])[fl.run_luck_request((25, 15))]
        self.assertEqual(figure.expected, luck)
        self.assertEqual(figure.request, fl.longest_run_request((25, 15), 4))
        self.assertEqual(figure, found[1].figures['MR8'], 'the same stretches and run: the same figure')
        self.assertEqual((found[0].values['MR8.run_first_draw'], found[0].values['MR8.run_last_draw'],
                          found[0].values['MR8.stretches']), (1187, 1190, 2))

    def test_the_text_report_shows_the_run_its_draws_and_stretches_with_every_heading_in_the_legend(self):
        from test_research_reporting_reports import table_of
        rows = [tt.TrackRow(**dict(vars(a_row('E_901/A', tt.TOP, 40, 120, 2, wins_of(9))), stretch_lengths=(40,),
                                   longest_run=5, longest_run_last_draw=1195)),
                a_row('E_901/A', tt.WORST, 40, 40, 1, wins_of(9))]
        table = table_of(POWERBALL, rows)
        sort = next(sort for sort in ms.sorts_of(POWERBALL) if sort.identity == 'MR8.Z')
        text = rr.text_report(table, sort, [sort])
        flat = ' '.join(text.split())
        self.assertIn('MR8.Z: longest run of good draws against luck', flat)
        self.assertIn('not by itself inverse skill', flat)
        legend = ' '.join(text[text.index('\nLEGEND\n'):].split())
        for heading in rr.criterion_headings(sort):
            self.assertTrue(rr.CRITERION_WORDS.get(heading), f'{heading}: no words for the legend')
            self.assertIn(f'{heading}: {rr.CRITERION_WORDS[heading]}', legend, heading)
        self.assertIn('luck run: fair draws\' mean longest run over the same stretches', legend)
        line = next(line for line in text.split('\n') if 'E_901/A TOP' in line or ('E_901/A' in line and 'TOP' in line))
        for wanted in (' 5 ', '1191', '1195'):
            self.assertIn(wanted, line)

    def test_the_csv_row_carries_the_run_its_draws_its_stretches_and_its_luck(self):
        from test_research_reporting_reports import table_of
        row = tt.TrackRow(**dict(vars(a_row('E_901/A', tt.TOP, 40, 120, 2, wins_of(9))), stretch_lengths=(25, 15),
                                 longest_run=4, longest_run_last_draw=1190))
        header, values = rr.table_values(table_of(POWERBALL, [row]))
        cells = dict(zip(header, values[0]))
        luck = fl.answer(POWERBALL, [fl.run_luck_request((25, 15))])[fl.run_luck_request((25, 15))]
        self.assertEqual((cells['MR8.observed'], cells['MR8.expected'], cells['MR8.run_first_draw'],
                          cells['MR8.run_last_draw'], cells['MR8.stretches'], cells['MR8.kind']),
                         (4, luck, 1187, 1190, 2, fl.EXACT))

    def test_its_columns_have_kinds_and_words_and_its_direction_has_words(self):
        columns = {column.name: column for column in rr.column_definitions(POWERBALL)}
        for name in ('MR8.run_first_draw', 'MR8.run_last_draw', 'MR8.stretches', 'MR8.observed'):
            self.assertEqual((columns[name].group, columns[name].kind), ('MR8', rr.COUNT), name)
        self.assertIn('mean longest run', columns['MR8.expected'].words)
        self.assertIn('longer run', shading.direction_words('MR8', 2.1, 2.3))
        self.assertIn('not by itself inverse skill', shading.direction_words('MR8', -2.3, -2.1))


if __name__ == '__main__':
    unittest.main()
