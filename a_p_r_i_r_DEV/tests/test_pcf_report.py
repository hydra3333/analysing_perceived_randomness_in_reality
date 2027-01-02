"""Tests of the report of PCF's A (DB/PCF/pcf_report.py): every figure it is given against plain SQL on the same database, what luck gives,
the leaders' favourites, what is left out or came later, the text, the ZIP; and the database's document and examples. On invented draws."""
import contextlib
import json
import re
import sqlite3
import tempfile
import unittest
import zipfile
from itertools import product
from math import comb
from pathlib import Path
from unittest import mock

import numpy as np

import pcf_fixtures
import pcf_database
import pcf_documents
import pcf_report
import pcf_rules as rules
import pcf_source
from pcf_fixtures import needs_flight
from test_pcf_database import do, through

PB, OZ = rules.POWERBALL, rules.OZLOTTO
MARKED = {PB: (1588, 1597), OZ: (1705, 1714)}
# The lists of the first run, and of the second: one share more, and a value of the starts that was never asked for.
FIRST = {rules.START: ['LAST_DRAW', 'MOST_DRAWN'], rules.LENGTH: ['RECENT', 'ALL'], rules.VECTOR: list(rules.INITIAL_VECTOR_TYPES),
         rules.CIRCLE: list(rules.CIRCLES), rules.SHARE: [20], rules.SEED: [1, 2]}
SECOND = FIRST | {rules.SHARE: [20, 60]}
LIMITS = {'SECOND_CHOICES': 5, 'DEEPER_CHOICES': 2, 'BEST_ENTRIES': 100, 'FAVOURITES_OF_THE_BEST': 100}
TEST = "part = 'TEST' AND kind = 'COMBINATION'"


def made(folder: Path, game: str, fresh: bool = False, runs=((FIRST, 1), (SECOND, 0))) -> Path:
    """A finished database of a game. runs: for each its lists, and how many of the last draws it does not have yet."""
    source = pcf_source.invented(game, 6330)
    path = folder / f'R062A_SINGLE_INVENTED_6330_{game}_20270102_000000000.sqlite'
    seeds = {rules.FRESH_SEED: ('now', 'AB' * 64)} if fresh else rules.SEEDS
    pcf_database.begin(path, source, seeds, fresh)
    book = pcf_database.Book(path, game, 'INVENTED', fresh)
    for lists, short in runs:
        assert do(book, lists, through(source, source.last - short)) == []
    book.close()
    return path


@contextlib.contextmanager
def copied(base: sqlite3.Connection):
    """A copy of a database in memory, to change."""
    with contextlib.closing(sqlite3.connect(':memory:')) as copy:
        base.backup(copy)
        yield copy


class ReportCase(unittest.TestCase):
    """A test with a finished database of each game: ten test draws, two later ones and the next."""

    @classmethod
    def setUpClass(cls) -> None:
        folder = tempfile.TemporaryDirectory()
        cls.addClassCleanup(folder.cleanup)
        marked = mock.patch.dict(pcf_source.MARKED, MARKED)
        marked.start()
        cls.addClassCleanup(marked.stop)
        cls.folder, cls.bases, cls.facts = Path(folder.name), {}, {}
        cls.paths = {game: made(cls.folder, game) for game in (PB, OZ)}
        with mock.patch.multiple(pcf_report, WAIT=4, LEADERS=20):
            for game, path in cls.paths.items():
                cls.bases[game] = sqlite3.connect(path)
                cls.addClassCleanup(cls.bases[game].close)
                cls.facts[game] = pcf_report.facts_of(cls.bases[game], path.stat().st_size)

    def each(self) -> list:
        """[(a game's facts, what asks its database), ...] of both games."""
        return [(self.facts[game], self.bases[game].execute) for game in (PB, OZ)]


@needs_flight
class TheFigures(ReportCase):

    def test_every_entry_adds_up_to_what_sql_says(self):
        for one, ask in self.each():
            prize = {(hits, extra): (division, points) for hits, extra, division, points in one['prizes']}
            for where, draws in (('TEST', slice(0, 10)), ('LATER', slice(10, 12))):
                its = {(recipe, end): tuple(more) for recipe, end, *more in ask(
                    'SELECT recipe, "end", SUM(hits), SUM(extra), SUM(points), SUM(points_as_if), SUM(division > 0) FROM v_ticket '
                    'WHERE part = ? GROUP BY 1, 2', (where,))}
                found = {}
                for recipe, codes in zip(one['ids'], one['codes']):
                    for end, code in zip(('TOP', 'WORST'), codes):
                        got = [divmod(pcf_report.CODE.index(each), 4) for each in code[draws] if each != '.']
                        if got:
                            asif = [prize[hits, 1 if one['game'] == PB else extra][1] for hits, extra in got]
                            found[recipe, end] = (sum(each[0] for each in got), sum(each[1] for each in got), sum(
                                prize[each][1] for each in got), sum(asif), sum(prize[each][0] > 0 for each in got))
                self.assertEqual(found, its)
            self.assertEqual(len(its), 2 * 242 - 1)                                         # LAST has no WORST

    def test_the_recipes_stand_in_the_order_of_their_ids_which_is_that_of_the_loops_values(self):
        for one, ask in self.each():
            names = {recipe: list(its) for recipe, *its in ask(
                'SELECT recipe, starting_numbers, history, vector, circle, share, seed FROM v_recipe')}
            whole = [[start, history, vector, circle, share, seed] for (start, history, vector), circle, share, seed in product(
                sorted(rules.ways(FIRST[rules.START], FIRST[rules.LENGTH], FIRST[rules.VECTOR]), key=lambda way: (
                    way.start != 'LAST_DRAW', ('NOT_USED', 'RECENT', 'ALL').index(way.length), list(rules.INITIAL_VECTOR_TYPES).index(
                        way.vector))), rules.CIRCLES, (20, 60), (1, 2))]
            self.assertEqual(one['recipes'][:-2], whole)
            self.assertEqual([names[number] for number in one['ids'][:-2]], whole)
            self.assertEqual(one['ids'], sorted(one['ids']))                                # the share of 60 came later all the same
            self.assertEqual(one['ids'][-2:], [90000001, 90000002])
            self.assertEqual(dict(zip(one['ids'], one['words'])), dict(ask('SELECT recipe, words FROM v_recipe')))
            self.assertEqual([its[0] for its in one['recipes'][-2:]], ['CONTROL LAST', 'CONTROL FREQUENCY'])

    def test_the_tickets_for_the_next_draw_are_the_databases(self):
        for one, ask in self.each():
            its = {(recipe, end): seven + (f' + {ball}' if ball else '') for recipe, end, seven, ball in ask(
                "SELECT recipe, \"end\", numbers, powerball FROM v_ticket WHERE part = 'NEXT'")}
            self.assertEqual({(recipe, end): ticket for recipe, tickets in zip(one['ids'], one['next'])
                              for end, ticket in zip(('TOP', 'WORST'), tickets) if ticket}, its)

    def test_how_the_tickets_behave_is_what_sql_counts(self):
        for one, ask in self.each():
            counted = ask(
                "WITH its AS (SELECT prediction, starting_numbers, \"end\", target, recipe, hits FROM v_ticket WHERE " + TEST + "), "
                "number AS (SELECT its.*, value FROM its JOIN v_ticket_number AS n ON n.prediction = its.prediction AND n.\"end\" = "
                "its.\"end\" JOIN json_each('[' || n.number || ']')), "
                "again AS (SELECT now.dwn_drw_number AS draw, COUNT(*) AS r FROM drawn AS now JOIN drawn AS old ON old.dwn_drw_number = "
                "now.dwn_drw_number - 1 AND old.dwn_number = now.dwn_number GROUP BY 1), "
                "a AS (SELECT starting_numbers, its.\"end\" AS e, AVG(scr_from_last) AS kept, AVG(scr_hits_from_last) AS hit, "
                "AVG(scr_from_last * COALESCE(r, 0) / 7.0) AS luck, AVG(hits - scr_hits_from_last) AS other, "
                "AVG((7.0 - scr_from_last) * (7 - COALESCE(r, 0)) / (brl_numbers - 7)) AS other_luck FROM its "
                "JOIN score ON scr_prd_id = prediction AND scr_end = its.\"end\" JOIN barrel ON brl_id = 1 "
                "LEFT JOIN again ON draw = target GROUP BY 1, 2), "
                "b AS (SELECT starting_numbers, \"end\" AS e, COUNT(*) / 1.0 / COUNT(DISTINCT prediction) AS began FROM number "
                "WHERE EXISTS (SELECT 1 FROM v_start WHERE v_start.prediction = number.prediction AND barrel = 'MAIN' "
                "AND start_number = value) GROUP BY 1, 2) "
                "SELECT a.starting_numbers, a.e, kept, hit, luck, other, other_luck FROM a").fetchall()
            self.assertEqual([row[:2] + row[3:8] for row in map(list, one['behaviour'])],
                             [[*row[:2], *(round(value, 2) for value in row[2:])] for row in sorted(counted)])
            sevens = {(recipe, end, target): set(seven.split()) for recipe, end, target, seven in ask(
                f'SELECT recipe, "end", target, numbers FROM v_ticket WHERE {TEST}')}
            starts = {}
            for recipe, target, number in ask("SELECT prd_rcp_id, prd_tgt_number, start_number FROM prediction JOIN v_start ON "
                                              "prediction = prd_id AND barrel = 'MAIN' WHERE prd_tgt_number <= ?", (one['last'],)):
                starts.setdefault((recipe, target), set()).add(str(number))
            names = dict(zip(one['ids'], map(tuple, one['recipes'])))
            for start, end, from_the_start, *_, changed, alike in one['behaviour']:
                its = [key for key in sevens if key[1] == end and names[key[0]][0] == start]
                self.assertAlmostEqual(from_the_start, np.mean([len(sevens[key] & starts[key[0], key[2]]) for key in its]), 2)
                self.assertAlmostEqual(changed, np.mean([7 - len(sevens[key] & sevens[key[0], end, key[2] - 1]) for key in its
                                                         if key[2] > one['first']]), 2)
                numbers = {its: number for number, its in names.items()}
                self.assertAlmostEqual(alike, np.mean([len(sevens[key] & sevens[numbers[(*names[key[0]][:5], 2)], end, key[2]])
                                                       for key in its if names[key[0]][5] == 1]), 2)

    def test_pairs_are_alike_in_all_else_and_the_figure_named_beforehand_is_the_average_it_says(self):
        for one, ask in self.each():
            rows = {(tuple(its), end): hits for *its, end, hits in ask(
                'SELECT starting_numbers, history, vector, circle, share, seed, "end", hits FROM v_total WHERE kind = ?', ('COMBINATION',))}
            sevens = {}
            for *its, end, target, seven in ask(f'SELECT starting_numbers, history, vector, circle, share, seed, "end", target, numbers '
                                                f'FROM v_ticket WHERE {TEST}'):
                sevens.setdefault((tuple(its), end), {})[target] = set(seven.split())

            def against(level, this, other):
                for (its, end), hits in rows.items():
                    if its[level] == this:
                        two = [*its[:level], other, *its[level + 1:]]
                        if other == 'ANY' and its[0] == 'LAST_DRAW':
                            two[1] = 'NOT_USED'
                        if (tuple(two), end) in rows:
                            yield end, (its, end), (tuple(two), end)
            wanted = {}
            for name, *its in (
                    ('weighted circles (small)', 3, 'small_radius_weighted', 'small_radius_unweighted'),
                    ('weighted circles (large)', 3, 'large_radius_weighted', 'large_radius_unweighted'),
                    ('EXIT_PLACE_AVERAGE|', 2, 'EXIT_PLACE_AVERAGE', 'EXIT_PLACE_AVERAGE_REVERSED'),
                    ('EXIT_PLACE_AVERAGE', 2, 'EXIT_PLACE_AVERAGE', 'ANY'), ('SAME_NUMBER_AVERAGE', 2, 'SAME_NUMBER_AVERAGE', 'ANY'),
                    ('EXIT_PLACE_AVERAGE_REVERSED', 2, 'EXIT_PLACE_AVERAGE_REVERSED', 'ANY'), ('RECENT history', 1, 'RECENT', 'ALL'),
                    ('starting from LAST_DRAW', 0, 'LAST_DRAW', 'MOST_DRAWN')):
                for end, left, right in against(*its):
                    wanted.setdefault((name, end), []).append((rows[left], rows[right], np.mean([
                        len(sevens[left][draw] & sevens[right][draw]) for draw in sevens[left]])))
            found = {(this + '|' * other.endswith('_REVERSED'), end): more for this, other, end, *more in one['pairs']}
            self.assertEqual(found.keys() - wanted.keys(), {('large circles', 'TOP'), ('large circles', 'WORST')})
            for key, its in wanted.items():
                many, left, right, _, alike = found[key]
                self.assertEqual(many, len(its), key)
                np.testing.assert_allclose((left, right, alike), np.mean(its, axis=0), atol=0.0051)
            named = [hits for (its, end), hits in rows.items()
                     if end == 'TOP' and 'unweighted' not in its[3] and its[2] != 'ANY']
            any_ = [hits for (its, end), hits in rows.items() for _ in range(2 if its[0] == 'LAST_DRAW' else 1)
                    if end == 'TOP' and 'unweighted' not in its[3] and its[2] == 'ANY']
            many, whole, hits, ahead, threes, due, *match = one['named']
            self.assertEqual((many, whole, threes, due, match), (len(named), 540, len(named) // 3, 180, [None, None]))
            self.assertAlmostEqual(hits, np.mean(named), 2)
            with mock.patch.object(pcf_report, 'THREES_FOR_EACH_SEED', 32):                 # as if these were all that there should be
                *same, other, gap = self.named(ask.__self__)
            self.assertEqual(same, [96, 96, hits, ahead, 32, 32])
            self.assertAlmostEqual(other, np.mean(any_), 2)                                 # LAST_DRAW's one ANY for both histories
            self.assertIsNotNone(gap)

    def named(self, base) -> list:
        """The figure named beforehand of a database, as if one seed were asked for."""
        held = pcf_report.Held(base)
        total = np.where(held.hits < 0, 0, held.hits)[:, :, :held.marked].sum(axis=2)
        return pcf_report.named_figure(held, total, held.drawn[:held.marked], 1)

    def test_the_match_of_the_figure_named_beforehand_needs_every_three_whole(self):
        weighted = "FROM v_recipe WHERE circle LIKE '%radius_weighted' AND share = 20 AND seed = 1 AND "
        for lost, threes in (
                ("vector = 'SAME_NUMBER_AVERAGE' AND starting_numbers = 'MOST_DRAWN' AND history = 'ALL'", 30),     # one in each circle
                ("vector = 'ANY' AND starting_numbers = 'LAST_DRAW'", 28),                  # the match of both histories, in two circles
                ("vector = 'ANY' AND starting_numbers = 'MOST_DRAWN' AND history = 'RECENT'", 30),
                ("vector <> 'ANY' AND starting_numbers = 'LAST_DRAW' AND history = 'ALL'", 30)):
            with copied(self.bases[PB]) as base, mock.patch.object(pcf_report, 'THREES_FOR_EACH_SEED', 32):
                gone = base.execute(f'SELECT COUNT(*) {weighted} {lost}').fetchone()[0]
                for table, key in (('score', 'scr_prd_id'), ('ticket', 'tkt_prd_id')):
                    base.execute(f'DELETE FROM {table} WHERE {key} IN (SELECT 159000000000 + recipe {weighted} {lost})')
                many, whole, _, _, found, due, *match = self.named(base)
                self.assertEqual((found, due, whole, match), (threes, 32, 96, [None, None]), lost)
                self.assertEqual(many, 96 - ('ANY' not in lost or '<>' in lost) * gone)     # the figure itself needs no ANY
                one = self.facts[PB] | {'named': [many, whole, 280.0, None, found, due, None, None]}
            said = ' '.join(pcf_report.named_words(one))
            self.assertIn(f'it needs 32 threes of recipes, and {threes} are there.', said)
            self.assertIn('Against blind luck: no difference to measure.', said)
            self.assertNotIn('The difference:', said)

    def test_two_sets_of_the_same_tickets_have_no_difference_to_measure(self):
        with copied(self.bases[OZ]) as base:
            base.execute(
                "UPDATE ticket SET tkt_numbers = (SELECT other.tkt_numbers FROM ticket AS other WHERE other.tkt_end = ticket.tkt_end AND "
                'other.tkt_prd_id = (SELECT MIN(prd_id) FROM prediction WHERE prd_tgt_number = ticket.tkt_prd_id / 100000000))')
            one = pcf_report.facts_of(base, 1)
        self.assertEqual({its[6] for its in one['pairs']}, {None})
        self.assertIsNotNone(one['levels']['vector|ANY'][0])

    def test_weighted_circles_and_the_numbers_drawn_most_bins_flights_and_starts_are_what_sql_counts(self):
        for one, ask in self.each():
            most = {target: set(seven.split()) for target, seven in ask(
                "SELECT target, numbers FROM v_ticket WHERE kind = 'FREQUENCY' AND \"end\" = 'TOP'")}
            held = {}
            for circle, end, target, seven in ask(f'SELECT circle, "end", target, numbers FROM v_ticket WHERE {TEST}'):
                held.setdefault((circle, end), []).append(len(set(seven.split()) & most[target]))
            self.assertEqual([tuple(row[:2]) for row in one['pull']], list(product(('small', 'large'), ('TOP', 'WORST'))))
            for size, end, weighted, unweighted in one['pull']:
                self.assertAlmostEqual(weighted, np.mean(held[f'{size}_radius_weighted', end]), 2)
                self.assertAlmostEqual(unweighted, np.mean(held[f'{size}_radius_unweighted', end]), 2)
            its = ask('SELECT barrel, "end", asked, caught, expected, taken FROM v_bins').fetchall()
            self.assertEqual(sorted((*row[:2], *row[3:5], row[5], row[6]) for row in one['bins']), sorted(its))
            self.assertEqual([tuple(row) for row in one['flights']], ask(
                "SELECT barrel, \"end\" = 'TOP', COUNT(*), SUM(launches > 1), MAX(launches) FROM v_flight JOIN prediction ON prd_id = "
                'prediction WHERE prd_tgt_number <= ? GROUP BY 1, 2 ORDER BY 1, 2 DESC', (one['last'],)).fetchall())
            starts = ask('SELECT COUNT(*), SUM(stt_borrowed), SUM(stt_no_direction) FROM start WHERE stt_lcs_id / 100000 <= ?',
                         (one['last'],)).fetchone()
            self.assertEqual(tuple(one['starts'].values())[:3], starts)

    def test_a_lead_is_nought_for_a_blind_ticket_on_average_and_one_spread_wide(self):
        luck = np.random.default_rng(1)
        drawn = np.zeros((2000, 50, 35))
        shares = luck.random((50, 35))                                                      # whatever a forecast may look like
        for one in drawn.reshape(-1, 35):
            one[luck.permutation(35)[:7]] = 1
        leads = [pcf_report.lead(shares, one) for one in drawn]
        self.assertLess(abs(np.mean(leads)), 0.08)
        self.assertLess(abs(np.std(leads) - 1), 0.06)
        self.assertIsNone(pcf_report.lead(np.full((5, 35), 0.2), drawn[0, :5]))             # alike for every number: nothing to measure
        self.assertEqual(pcf_report.a_lot(None), 'no difference to measure')

    def test_what_luck_gives_is_what_counting_every_draw_gives(self):
        # a small barrel on which every main seven can be counted; and the figures of the baseline for 200 draws
        prizes = {(hits, extra): (0, hits * 2 + extra) for hits in range(8) for extra in range(2)}
        law = pcf_report.one_draw(PB, 12, prizes)
        counted = np.zeros(8)
        for seven in product((0, 1), repeat=12):
            if sum(seven) == 7:
                counted[sum(seven[:7])] += 1
        np.testing.assert_allclose(law['hits'], counted / comb(12, 7))
        for game, hits, points, asif in ((PB, (280.0, 13.6), (6.7, 3.5), (118.9, 11.7)), (OZ, (208.5, 12.4), (5.2, 2.8), (5.2, 2.8))):
            luck = self.facts[game]['luck']
            for name, wanted in (('hits', hits), ('points', points), ('asif', asif)):
                found = pcf_report.mean_and_spread(np.array(luck[name]), 200)
                self.assertEqual(tuple(round(one, 1) for one in found), wanted, (game, name))
                self.assertAlmostEqual(sum(luck[name]), 1)
        tail = pcf_report.at_least(np.array([0.5, 0.25, 0.25]), 2)
        np.testing.assert_allclose(tail, [1, 0.75, 0.5, 0.1875, 0.0625])


@needs_flight
class TheFavourites(ReportCase):

    def plainly(self, one: dict, ask, by: str, then: str) -> dict:
        """The look back once more, from the tickets by plain Python."""
        rows, place = {}, {number: at for at, number in enumerate(one['ids'])}
        for recipe, end, target, seven, ball, *score in ask(
                f'SELECT recipe, "end", target, numbers, powerball, hits, points FROM v_ticket WHERE {TEST}'):
            rows.setdefault((end, place[recipe]), {})[target] = ([int(one) for one in seven.split()], ball, *score)
        prize = {(hits, extra): (division, points) for hits, extra, division, points in one['prizes']}
        at, total = {'hits': 2, 'points': 3}, {'hits': 0, 'extra': 0, 'points': 0, 'won': [0] * (1 + max(d for d, _ in prize.values()))}
        for draw in range(one['first'] + 4, one['last'] + 1):
            sums = {key: tuple(-sum(its[old][at[name]] for old in range(one['first'], draw)) for name in (by, then))
                    for key, its in rows.items()}
            leaders = sorted(rows, key=lambda key: (*sums[key], key))[:20]                  # TOP before WORST, then the loops' order
            counts, balls = {}, {}
            for key in leaders:
                for number in rows[key][draw][0]:
                    counts[number] = counts.get(number, 0) + 1
                balls[rows[key][draw][1]] = balls.get(rows[key][draw][1], 0) + 1
            seven = sorted(counts, key=lambda number: (-counts[number], number))[:7]
            came = {number for number, in ask('SELECT dwn_number FROM drawn WHERE dwn_drw_number = ?', (draw,))}
            extra = {number for number, in ask('SELECT sco_number FROM scoring_only WHERE sco_drw_number = ?', (draw,))}
            right, more = len(came & set(seven)), len(extra & set(seven))
            if one['game'] == PB:
                more = int(min(balls, key=lambda ball: (-balls[ball], ball)) == ask(
                    'SELECT drw_powerball FROM draw WHERE drw_number = ?', (draw,)).fetchone()[0])
            total['hits'] += right
            total['extra'] += more
            total['points'] += prize[right, more][1]
            total['won'][prize[right, more][0]] += 1
        return total

    def test_the_look_back_is_what_plain_python_finds(self):
        for one, ask in self.each():
            for by, then in (('hits', 'points'), ('points', 'hits')):
                self.assertEqual(one['favourites'][by], self.plainly(one, ask, by, then), by)
            self.assertEqual([one['favourites'][name] for name in ('draws', 'wait', 'leaders')], [6, 4, 20])

    def test_with_one_recipe_two_entries_lead_and_the_words_say_two(self):
        one_of_each = {loop: values[:1] for loop, values in FIRST.items()}
        with tempfile.TemporaryDirectory() as name, mock.patch.multiple(pcf_report, WAIT=4):
            path = made(Path(name), OZ, False, ((one_of_each, 0),))
            with contextlib.closing(sqlite3.connect(path)) as base:
                one = pcf_report.facts_of(base, 1)
        self.assertEqual(one['favourites']['leaders'], 2)
        said = ' '.join(pcf_report.text_of_report([one], '', LIMITS).split())
        self.assertIn('(of the 2 best, how many pick each)', said)
        self.assertIn('Blind tickets would give a number about 0 picks.', said)
        self.assertIn('each made from the 2 leaders of that moment', said)

    def test_leaders_without_a_ticket_for_the_next_draw_make_room_for_the_ones_after_them(self):
        for game in (PB, OZ):
            best = [(recipe, end) for recipe, end in self.bases[game].execute(
                "SELECT recipe, \"end\" FROM v_total WHERE kind = 'COMBINATION' "
                'ORDER BY hits DESC, points DESC LIMIT 3')]
            with copied(self.bases[game]) as base, mock.patch.multiple(pcf_report, WAIT=4, LEADERS=20):
                gone = {recipe for recipe, _ in best}
                base.executemany('DELETE FROM ticket WHERE tkt_prd_id = (SELECT MAX(tgt_number) FROM target) * 100000000 + ?',
                                 [(one,) for one in gone])
                one = pcf_report.facts_of(base, 1)
            place, its = {number: at for at, number in enumerate(one['ids'])}, {}
            for recipe, end, hits, points in self.bases[game].execute(
                    "SELECT recipe, \"end\", hits, points FROM v_total WHERE kind = 'COMBINATION'"):
                its[recipe, end] = hits, points
            seven = {(recipe, end): numbers.split() for recipe, end, numbers in self.bases[game].execute(
                "SELECT recipe, \"end\", numbers FROM v_ticket WHERE part = 'NEXT'")}
            able = sorted((key for key in its if key[0] not in gone), key=lambda key: (
                -its[key][0], -its[key][1], key[1] == 'WORST', place[key[0]]))[:7]
            counts = {}
            for key in able:
                for number in map(int, seven[key]):
                    counts[number] = counts.get(number, 0) + 1
            wanted = sorted(sorted(counts, key=lambda number: (-counts[number], number))[:7])
            lines = pcf_report.text_of_game(one, LIMITS | {'FAVOURITES_OF_THE_BEST': 7})
            said = next(line for line in lines if line.startswith('  the best on hits    '))
            self.assertEqual([tuple(map(int, its)) for its in re.findall(r'(\d+) \((\d+)\)', said.split('Powerball')[0])],
                             [(number, counts[number]) for number in wanted])
            self.assertIn('(of the 7 best, how many pick each)', ' '.join(lines))
            self.assertIn(f'{2 * len(gone)} entries have no ticket for it: a value of theirs was not on the lists then.', ' '.join(lines))
            with copied(self.bases[game]) as base, mock.patch.multiple(pcf_report, WAIT=4, LEADERS=20):
                base.execute('DELETE FROM ticket WHERE tkt_prd_id > (SELECT MAX(tgt_number) FROM target) * 100000000')
                lines = ' '.join(pcf_report.text_of_game(pcf_report.facts_of(base, 1), LIMITS))
            self.assertNotIn('the best on hits  ', lines)
            self.assertIn('480 entries have no ticket for it', lines)
            self.assertIn('each made from the 20 leaders of that moment', ' '.join(lines.split()))      # the look back stands all the same

    def test_what_comes_later_changes_nothing_of_the_leaders_pick_for_a_draw(self):
        for game in (PB, OZ):
            with contextlib.closing(sqlite3.connect(':memory:')) as base:
                self.bases[game].backup(base)
                picks = []
                for _ in range(2):
                    with mock.patch.multiple(pcf_report, WAIT=7, LEADERS=20), \
                            mock.patch.object(pcf_report, 'leaders_pick', side_effect=pcf_report.leaders_pick) as picked:
                        held = pcf_report.Held(base)
                        pcf_report.look_back(held)
                        picks.append([pcf_report.leaders_pick.side_effect(*call.args) for call in picked.call_args_list[::3]])
                    # the draw itself and all after it get other scores: 7 right, or none, in the other half of the entries
                    base.execute('UPDATE score SET scr_hits = 7 * (scr_prd_id % 2), scr_hits_from_last = 0 WHERE '
                                 'scr_prd_id / 100000000 >= ?', (held.first + 7,))
                for (seven, ball), (again, ball_again) in zip(*picks):                      # the first draw looked at, by both orders
                    self.assertEqual((seven.tolist(), ball), (again.tolist(), ball_again))

    def test_equal_ones_go_by_their_place_and_the_lower_number_first(self):
        its = np.zeros((4, 9), dtype=bool)
        for entry, numbers in enumerate(((0, 1, 2, 3, 4, 5, 6), (2, 3, 4, 5, 6, 7, 8), (0, 1, 2, 3, 4, 7, 8), (0, 1, 2, 3, 4, 5, 8))):
            its[entry, list(numbers)] = True
        balls = np.array([3, 2, 2, 3])
        with mock.patch.object(pcf_report, 'LEADERS', 2):
            for by, then, seven, ball in (
                    ([5, 5, 5, 5], [0, 0, 0, 0], [0, 1, 2, 3, 4, 5, 6], 2),                 # 0 and 1: both balls once, the lower one
                    ([5, 5, 5, 5], [0, 0, 1, 1], [0, 1, 2, 3, 4, 8, 5], 2),                 # the second score settles it: 2 and 3
                    ([1, 2, 3, 4], [9, 9, 0, 0], [0, 1, 2, 3, 4, 8, 5], 2)):
                found, its_ball = pcf_report.leaders_pick(np.array(by), np.array(then), its, balls)
                self.assertEqual((sorted(found.tolist()), its_ball), (sorted(seven), ball))
        self.assertIsNone(pcf_report.leaders_pick(np.ones(4), np.ones(4), its, np.zeros(4, dtype=int))[1])


@needs_flight
class WhatIsThere(ReportCase):

    def test_what_the_lists_left_out_what_came_later_and_which_results_were_there_is_told(self):
        for one, _ in self.each():
            self.assertEqual(one['left'], [[rules.START, ['LEAST_DRAWN']], [rules.SHARE, ['100']], [rules.SEED, ['3', '4', '5']]])
            self.assertEqual(one['added'], [[rules.SHARE, ['60']]])
            later = one['last'] + 1
            self.assertEqual(one['later'], [(later, 0, 242), (later + 1, 122, 242)])        # half of them made before, by the first run
            said = ' '.join(pcf_report.cover(one))
            for words in (f'Draw {later}: its 242 predictions were made when its result was in the database already.',
                          f'Draw {later + 1}: its 242 predictions were made before its result was in the database, but for 120 that were '
                          'made later.', 'Left out: STARTING_NUMBERS_TYPE LEAST_DRAWN; RADIUS_SHARE 100; SEED 3, 4, 5.',
                          'so chosen after looking (a star marks them on the page): RADIUS_SHARE 60.'):
                self.assertIn(words, said)
            self.assertNotIn('no ticket for some of the test draws', said)
            self.assertIn('INCOMPLETE: 96 of the 540 recipes that it takes are there.', pcf_report.named_words(one))

    def test_a_recipe_without_a_ticket_for_every_test_draw_is_in_no_comparison_and_is_counted(self):
        with contextlib.closing(sqlite3.connect(':memory:')) as base:
            self.bases[PB].backup(base)
            lost, = base.execute("SELECT MIN(recipe) FROM v_recipe WHERE vector = 'ANY' AND circle = 'small_radius_weighted'").fetchone()
            for table, key in (('score', 'scr_prd_id'), ('ticket', 'tkt_prd_id')):
                base.execute(f'DELETE FROM {table} WHERE {key} = 159000000000 + ?', (lost,))
            one = pcf_report.facts_of(base, 1)
        place = one['ids'].index(lost)
        self.assertEqual((one['apart'], [code[2] for code in one['codes'][place]]), (1, ['.', '.']))
        self.assertIn('1 recipes have no ticket for some of the test draws', ' '.join(pcf_report.cover(one)))
        self.assertEqual(len(pcf_report.entries_of(one)), 2 * 241 - 1)
        self.assertEqual({its[3] for its in one['pairs'] if its[0] == 'weighted circles (small)'}, {59})       # of 60 pairs
        whole = self.facts[PB]
        self.assertNotEqual(one['levels']['vector|ANY'], whole['levels']['vector|ANY'])
        self.assertEqual(one['levels']['vector|EXIT_PLACE_AVERAGE'], whole['levels']['vector|EXIT_PLACE_AVERAGE'])

    def test_a_share_that_was_not_in_the_agreed_grid_is_not_in_the_figure_named_beforehand(self):
        with contextlib.closing(sqlite3.connect(':memory:')) as base:
            self.bases[PB].backup(base)
            base.execute('UPDATE field SET fld_share = 0.8 WHERE ROUND(fld_share, 2) = 0.6')
            one = pcf_report.facts_of(base, 1)
        self.assertEqual((one['named'][0], one['added']), (48, [[rules.SHARE, ['80']]]))
        self.assertEqual({its[3] for its in one['pairs'] if its[0] == 'weighted circles (small)'}, {60})       # elsewhere it counts

    def test_one_fresh_seed_and_one_value_of_each_loop_still_make_a_report(self):
        one_of_each = {loop: values[:1] for loop, values in FIRST.items()} | {rules.SEED: [rules.FRESH_SEED]}
        with tempfile.TemporaryDirectory() as name:
            path = made(Path(name), OZ, True, ((one_of_each, 0),))
            with contextlib.closing(sqlite3.connect(path)) as base:
                one = pcf_report.facts_of(base, 1)
        self.assertEqual((one['fresh'], one['pairs'], one['pull'], one['named'], one['behaviour'][0][-1]),
                         (True, [], [], [0, 108, None, None, 0, 36, None, None], None))
        said = ' '.join(pcf_report.named_words(one | {'named': [108, 108, 280.0, 0.5, 36, 36, 279.0, 0.4]}))
        self.assertTrue(said.startswith('For the five agreed seeds we named a figure beforehand. Here it is for one fresh seed: for '
                                        'looking, and not that figure. The 108 recipes like those we named beforehand'), said)
        self.assertNotIn(rules.SEED, [loop for loop, _ in one['left']])
        self.assertEqual(pcf_report.banner_of([one | {'kind': 'REAL'}]), 'ONE FRESH SEED: FOR LOOKING, APART FROM THE FIVE.')
        self.assertEqual(pcf_report.banner_of([one | {'kind': 'REAL', 'fresh': False}]), '')
        text = pcf_report.text_of_report([one], '', LIMITS)
        self.assertIn('The recipes we named beforehand (weighted circles, direction from earlier draws) are not there.', text)
        self.assertNotIn('INVENTED', text)


@needs_flight
class TheFiles(ReportCase):

    def made(self, games=(PB, OZ)) -> tuple:
        """(the ZIP's path, {the ending of a file in it: its text})."""
        path = pcf_report.make([(self.paths[game], self.bases[game]) for game in games], self.folder, LIMITS, lambda: ['one', 'two'])
        with zipfile.ZipFile(path) as its:
            files = {name.removeprefix(path.stem + '_'): its.read(name).decode('ascii') for name in its.namelist()}
        return path, files

    def test_a_run_has_one_zip_with_the_page_the_text_and_the_screens_words(self):
        path, files = self.made()
        self.assertRegex(path.name, r'^\d{8}-R062A_SINGLE_INVENTED_6330_d1599_d1716_\d{8}_\d{9}\.zip$')
        self.assertEqual((path.parent, set(files), files['screen.txt']), (self.folder / 'REPORTS', {
            'report.html', 'report.txt', 'screen.txt'}, f'one\r\ntwo\r\n{pcf_report.SCREEN_ENDS}\r\n'))
        for text in files.values():
            self.assertEqual(text.count('\n'), text.count('\r\n'))
        page = files['report.html']
        self.assertNotIn(pcf_report.PLACE, page)
        self.assertNotIn('http', page.replace('http-equiv', ''))                            # it asks nothing of the network
        facts = json.loads(re.search(r'(?s)const ALL = (\{.*?\}),\s+GAMES = ', page)[1])
        self.assertEqual([one['game'] for one in facts['games']], [PB, OZ])
        self.assertEqual((facts['banner'], facts['limits']), ('INVENTED DRAWS: EVERY LEAD HERE IS LUCK.', LIMITS))
        self.assertEqual(facts['games'][1]['codes'], self.facts[OZ]['codes'])

    def test_any_letter_of_a_path_can_stand_in_the_screens_words_and_the_zips_name_goes_by_what_is_recorded(self):
        folder = self.folder / 'Ren\u00e9e \u0141 reports'
        folder.mkdir()
        file = folder / 'my copy of it.sqlite'
        with contextlib.closing(sqlite3.connect(file)) as base:
            self.bases[OZ].backup(base)
            path = pcf_report.make([(file, base)], folder, LIMITS, lambda: [f'OZLOTTO: {file}'])
            self.assertRegex(path.name, r'^\d{8}-R062A_SINGLE_INVENTED_6330_d1716_\d{8}_\d{9}\.zip$')
            base.execute("UPDATE run SET run_source = 'a history of another kind'")
            other = pcf_report.make([(file, base)], folder, LIMITS, lambda: [])
            self.assertIn('-R062A_SINGLE_INVENTED_d1716_', other.name)
            base.execute("UPDATE experiment SET exp_kind = 'REAL'")
            self.assertIn('-R062A_SINGLE_REAL_d1716_', pcf_report.make([(file, base)], folder, LIMITS, lambda: []).name)
        with zipfile.ZipFile(path) as its:
            self.assertIn(f'OZLOTTO: {file}\r\n', its.read(f'{path.stem}_screen.txt').decode('utf-8'))

    def test_half_a_zip_is_never_left_and_a_page_without_its_place_is_refused(self):
        before = sorted((self.folder / 'REPORTS').iterdir()) if (self.folder / 'REPORTS').is_dir() else []
        with mock.patch.object(zipfile.ZipFile, 'writestr', side_effect=OSError('the disk is full')), self.assertRaises(OSError):
            self.made()
        self.assertEqual(sorted((self.folder / 'REPORTS').iterdir()), before)
        template = self.folder / 'page.txt'
        template.write_text('no place here')
        with mock.patch.object(pcf_report, 'TEMPLATE', template), self.assertRaisesRegex(rules.Stopped, 'the one place the facts go in'):
            self.made()

    def test_what_luck_alone_did_is_told_only_where_as_many_results_stand_side_by_side(self):
        there, average, most, largest = pcf_report.BY_LUCK['levels']
        one = self.facts[OZ]
        self.assertLess(2 * len(one['levels']), there)                                          # the lists of these tests are short
        told = f'{average} of these {there} were more than ordinary on average, and {most} in one of them; none went beyond {largest}.'
        whole = one | {'levels': one['levels'] | {f'more|{at}': [0, 0] for at in range(there // 2 - len(one['levels']))}}
        for facts, is_told in ((one, False), (whole, True)):
            self.assertEqual(told in ' '.join(pcf_report.text_of_report([facts], '', LIMITS).split()), is_told)

    def test_the_figure_named_beforehand_says_that_it_can_hide_one_kinds_gain(self):
        for due in (self.facts[OZ]['named'][5], 0):                                             # with its match, and without
            named = [*self.facts[OZ]['named'][:5], due, *self.facts[OZ]['named'][6:]]
            self.assertIn('a pattern that only one kind can use may hardly show in it',
                          pcf_report.named_words(self.facts[OZ] | {'named': named})[-1])

    def test_the_text_says_what_sql_says(self):
        text = pcf_report.text_of_report([self.facts[OZ]], 'SOME WORDS.', LIMITS)
        self.assertLessEqual(max(map(len, text.split('\n'))), 120)
        asked = "SELECT hits, points FROM v_total WHERE kind = 'COMBINATION' ORDER BY {} DESC, {} DESC LIMIT 20"
        best = self.bases[OZ].execute(asked.format('hits', 'points'))
        by_hits = text.split('BY HITS?')[1].split('BY POINTS?')[0]
        self.assertEqual([tuple(map(int, one)) for one in re.findall(r'(\d+) hits +(\d+) points', by_hits)], best.fetchall())
        best = self.bases[OZ].execute(asked.format('points', 'hits'))
        by_points = text.split('BY POINTS?')[1].split('\n7. ')[0]
        self.assertEqual([tuple(map(int, one)) for one in re.findall(r'(\d+) hits +(\d+) points', by_points)], best.fetchall())
        for order, lines in (('hits DESC, points DESC', by_hits), ('points DESC, hits DESC', by_points)):       # equal ones share a place
            ranks = self.bases[OZ].execute(
                f'SELECT place, COUNT(*) OVER (PARTITION BY place) FROM (SELECT RANK() OVER (ORDER BY {order}) AS place FROM v_total '
                "WHERE kind = 'COMBINATION') ORDER BY place").fetchall()
            self.assertEqual(re.findall(r'(?m)^ +(=?\d+) (?:TOP|WORST)', lines), ['=' * (many > 1) + str(one) for one, many in ranks[:20]])
            more = sum(one == ranks[19] for one in ranks[20:])
            self.assertEqual(re.findall(r'(\d+) more level with the last one shown', lines), [str(more)] if more else [])
        for loop, value, end, hits in self.bases[OZ].execute(
                "SELECT 'vector', vector, \"end\", AVG(hits) FROM v_total WHERE kind = 'COMBINATION' GROUP BY vector, \"end\""):
            self.assertRegex(text, rf'(?m)^    {value} +{end} +{hits:.2f} ')
        self.assertIn('SOME WORDS.', text)
        last, = self.bases[OZ].execute("SELECT hits FROM v_total WHERE kind = 'LAST'").fetchone()
        self.assertRegex(text, rf'the last draw again +{last} hits')


class TheDocuments(unittest.TestCase):

    def test_the_databases_document_in_git_is_what_the_definition_says(self):
        self.assertEqual(pcf_documents.DOCUMENT.read_bytes().decode('ascii').replace('\r\n', '\n'), pcf_documents.document())

    def test_a_column_without_words_and_a_table_in_no_diagram_are_refused_by_name(self):
        text = pcf_database.text
        for old, new, words in (('--   run_id: ', '--   run_number: ', 'run_id'),
                                ('CREATE TABLE run (', '-- more: one more\n--   more_a: a\nCREATE TABLE more (more_a INTEGER);\n'
                                                       'CREATE TABLE run (', 'more')):
            with mock.patch.object(pcf_database, 'text', lambda path: text(path).replace(old, new)), \
                    self.assertRaisesRegex(ValueError, f"'{words}'"):
                pcf_documents.document()

    def test_the_readme_names_only_files_that_are_there(self):
        folder = pcf_documents.DOCUMENT.parent
        readme = (folder / 'PCF_README.md').read_text('ascii')
        for name in re.findall(r'`(\w+\.(?:sql|ini|md|bat))', readme):
            self.assertTrue((folder / name).is_file() or (folder / 'SQL' / name).is_file() or name in ('ENVIRONMENT.ini', 'DB_BUILD.bat')
                            or name in ('PCF_BASELINE.md', 'PCF_DESIGN.md'), name)


@needs_flight
class TheExamples(ReportCase):

    def test_every_question_in_the_folder_sql_gives_rows(self):
        files = sorted((pcf_documents.DOCUMENT.parent / 'SQL').glob('*.sql'))
        self.assertEqual(len(files), 3)
        for game, number in ((PB, '1597'), (OZ, '1714')):
            for file in files:
                text = re.sub(r'(?m)^--.*$', '', pcf_database.text(file)).replace('159711110201', f'{number}11110201')
                for question in filter(str.strip, text.split(';')):
                    self.assertTrue(self.bases[game].execute(question).fetchall(), (file.name, question))

    def test_the_rankings_leave_out_an_entry_without_every_test_draw_and_keep_equal_ones_at_the_cut(self):
        text = pcf_database.text(pcf_documents.DOCUMENT.parent / 'SQL' / '02_rankings.sql')
        ranking, groups, _ = filter(str.strip, re.sub(r'(?m)^--.*$', '', text).split(';'))
        with copied(self.bases[PB]) as base:
            lost, = base.execute("SELECT recipe FROM v_total WHERE kind = 'COMBINATION' ORDER BY hits DESC, points DESC LIMIT 1").fetchone()
            base.execute('UPDATE score SET scr_hits = 6 WHERE scr_prd_id % 100000000 = ? AND scr_prd_id / 100000000 < 1594', (lost,))
            base.execute('DELETE FROM score WHERE scr_prd_id % 100000000 = ? AND scr_prd_id / 100000000 >= 1594', (lost,))
            whole = [tuple(one) for one in base.execute(
                "SELECT hits, points FROM v_total WHERE kind = 'COMBINATION' AND draws = 10 ORDER BY hits DESC, points DESC")]
            self.assertEqual(len(whole), 2 * 239)
            shown = [tuple(one[3:5]) for one in base.execute(ranking)]
            self.assertEqual(shown, [one for one in whole if one >= whole[99]])
            self.assertGreater(len(shown), 100)
            its = base.execute(groups).fetchall()
            self.assertEqual(sum(one[2] for one in its), 2 * 239)
            means = base.execute("SELECT vector, \"end\", AVG(hits) AS a, AVG(points) AS b FROM v_total WHERE kind = 'COMBINATION' AND "
                                 'draws = 10 GROUP BY 1, 2 ORDER BY a DESC, b DESC').fetchall()
            self.assertEqual([one[:2] for one in its], [one[:2] for one in means])


if __name__ == '__main__':
    unittest.main()
