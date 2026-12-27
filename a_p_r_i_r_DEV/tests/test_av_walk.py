"""Tests of the study AV's experiment on a history, of its invented histories, and of what is laid beside luck.

On invented draws and invented counts, but for TheChanceFiles, which reads the two real chance files (no real draw is
in them) and makes one of their histories again.
"""
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from unittest import mock

import numpy as np

import av_fixtures as af
import av_chance
import av_games
import av_invented
import av_report
import av_rules
import av_walk

POWERBALL, OZLOTTO = av_games.GAMES['POWERBALL'], av_games.GAMES['OZLOTTO']


def scores_of(hits, points) -> av_walk.Scores:
    """Scores with these hits and points: a row for a setting, a column for a draw forecast."""
    hits, points = np.array(hits), np.array(points)
    return av_walk.Scores(hits, hits * 0, hits * 0, points)


class TheGames(unittest.TestCase):

    def test_the_ranges_are_the_ones_decided_and_the_points_are_the_owners(self):
        self.assertEqual([(g.first, g.last, g.targets, g.first_target, g.first_followed) for g in av_games.GAMES.values()],
                         [(1144, 1597, 448, 1150, 1200), (1474, 1714, 235, 1480, 1530)])
        points = [[int(g.points_table()[g.division_table()[h, s]]) for h in range(8)]
                  for g, s in ((POWERBALL, 0), (OZLOTTO, 0), (OZLOTTO, 1))]
        self.assertEqual(points, [[0, 0, 1, 2, 4, 5, 7, 18], [0, 0, 0, 0, 2, 3, 5, 14], [0, 0, 0, 1, 2, 4, 6, 0]])


class TheFollowers(unittest.TestCase):

    def follow(self, hits, points, follower, wait=1) -> tuple:
        """What a follower chose, and how many were level, after so many forecasts scored."""
        with mock.patch.object(av_games, 'SCORED_BEFORE_FOLLOWING', wait):
            chosen, level = av_walk.follow(scores_of(hits, points), follower)
        return chosen.tolist(), level.tolist()

    def test_each_goes_by_its_own_score_then_the_other_then_the_published_order(self):
        # before the 2nd draw: hits 3 3 1, points 1 2 9; before the 3rd: hits 3 3 3, points 1 2 9; before the 4th all level
        hits, points = [[3, 0, 0, 5], [3, 0, 0, 5], [1, 2, 0, 5]], [[1, 0, 8, 5], [2, 0, 7, 5], [9, 0, 0, 5]]
        self.assertEqual(self.follow(hits, points, av_walk.FOLLOW_HITS), ([1, 2, 0], [[2, 1], [3, 1], [3, 3]]))
        self.assertEqual(self.follow(hits, points, av_walk.FOLLOW_POINTS), ([2, 2, 0], [[1, 1], [1, 1], [3, 3]]))

    def test_a_choice_uses_no_score_of_its_own_draw_or_a_later_one(self):
        dice = np.random.default_rng(3)
        hits, points = dice.integers(0, 5, (2, 40, 30))
        first = self.follow(hits, points, av_walk.FOLLOW_HITS, 5)
        hits[:, 12:] += dice.integers(0, 9, (40, 18))
        second = self.follow(hits, points, av_walk.FOLLOW_HITS, 5)
        self.assertEqual(first[0][:8], second[0][:8])           # the choices for the places 5 to 12
        self.assertNotEqual(first[0], second[0])


class TheWalk(unittest.TestCase):

    def test_supplementaries_change_scores_alone_and_a_follower_only_from_the_next_draw_on(self):
        game = af.SHORT['OZLOTTO']
        mains, more = af.invented_draws(game)
        one = av_walk.walk(game, mains, more, with_worst=False)
        changed = [list(numbers) for numbers in more]
        place = 57                                              # the draw at this place gets other supplementaries
        changed[place] = [n for n in range(1, 48) if n not in mains[place]][-3:]
        two = av_walk.walk(game, mains, changed, with_worst=False)
        self.assertTrue((one.sevens == two.sevens).all() and (one.top.hits == two.top.hits).all())
        self.assertEqual(sorted({int(t) for t in np.nonzero(one.top.points != two.top.points)[1]}), [place - 6])
        for follower in av_walk.FOLLOWERS:
            until = place - 6 - 50 + 1                          # its own draw's choice was made before it came
            self.assertEqual(one.chosen[follower][:until].tolist(), two.chosen[follower][:until].tolist())

    def test_the_scores_are_counted_from_the_sevens_and_worst_leaves_all_else_as_it_is(self):
        game = af.SHORT['OZLOTTO']
        mains, more = af.invented_draws(game, 2)
        whole = av_walk.walk(game, mains, more)
        plain = av_walk.walk(game, mains, more, with_worst=False)
        self.assertEqual({n: v for n, v in av_walk.summary(whole).items() if n in av_walk.TOTALS}, av_walk.summary(plain))
        for place in range(0, 600, 41):
            for t in range(game.targets):
                seven = {n + 1 for n in range(47) if int(whole.sevens[place, t]) >> n & 1}
                self.assertEqual((len(seven), len(seven & set(mains[t + 6])), len(seven & set(more[t + 6]))),
                                 (7, whole.top.hits[place, t], whole.top.supplementaries[place, t]))
        found = av_walk.summary(whole)
        self.assertEqual((found['best_hits'], found['lowest_hits']), (whole.top.hits.sum(axis=1).max(), whole.top.hits.sum(axis=1).min()))
        self.assertEqual(found['last_hits'], sum(len(set(a) & set(b)) for a, b in zip(mains[5:], mains[6:])))
        self.assertEqual(set(found), set(av_walk.TOTALS + av_walk.WORST_TOTALS))

    def test_kinds_of_box_add_up_and_a_line_has_ends_and_no_edges(self):
        for numbers in (35, 47):
            for layout in av_rules.layouts(numbers):
                kinds = av_walk.box_kinds(layout)
                self.assertTrue((kinds[:3].sum(axis=0) == 1).all(), layout.name)
                self.assertEqual(kinds[3].any(), layout.rows * layout.cols > numbers, layout.name)
        self.assertEqual(av_walk.box_kinds(av_rules.Layout(1, 35, 35)).sum(axis=1).tolist(), [33, 2, 0, 0])
        self.assertEqual(av_walk.box_kinds(av_rules.Layout(7, 5, 35)).sum(axis=1).tolist(), [15, 16, 4, 0])


class TheInventedHistories(unittest.TestCase):

    def test_a_history_is_its_games_and_its_numbers_alone_and_every_draw_is_whole(self):
        for game in av_games.GAMES.values():
            mains, more = av_invented.history(game, 4711)
            self.assertEqual((mains, more), av_invented.history(game, 4711))
            self.assertNotEqual(mains, av_invented.history(game, 4712)[0])
            self.assertEqual(len(mains), game.draws)
            for seven, others in zip(mains, more):
                self.assertEqual((len(set(seven + others)), len(others)), (7 + game.supplementaries, game.supplementaries))
                self.assertTrue(all(1 <= n <= game.numbers for n in seven + others))

    def test_a_longer_history_begins_with_the_shorter_one_and_its_later_draws_are_whole(self):
        for game in av_games.GAMES.values():
            shorter, longer = av_invented.history(game, 7), av_invented.history(game.through(game.last + 104), 7)
            self.assertEqual((longer[0][:game.draws], longer[1][:game.draws]), shorter)
            self.assertEqual(av_invented.history(game.through(game.last + 3), 7)[0], longer[0][:game.draws + 3])
            for seven, others in zip(longer[0][game.draws:], longer[1][game.draws:], strict=True):
                self.assertEqual((len(set(seven + others)), len(others)), (7 + game.supplementaries, game.supplementaries))

    def test_every_number_and_every_place_is_about_as_likely_as_another(self):
        times = Counter((place, n) for number in range(1, 41) for seven in av_invented.history(POWERBALL, number)[0]
                        for place, n in enumerate(seven))
        expected = 40 * 454 / 35
        self.assertEqual(len(times), 7 * 35)
        self.assertLess(sum((t - expected) ** 2 / expected for t in times.values()), 7 * 34 + 5 * (2 * 7 * 34) ** .5)


class BesideLuck(unittest.TestCase):

    def test_a_tail_counts_the_real_history_among_the_invented_ones_and_equals_with_it(self):
        invented = np.array([5] * 10 + [6] * 5 + [7] * 4)
        self.assertEqual(av_chance.tail(invented, 7)[:2], (4, 5 / 20))
        self.assertEqual(av_chance.tail(invented, 8)[:2], (0, 1 / 20))
        self.assertEqual(av_chance.tail(invented, 5, low=True)[:2], (10, 11 / 20))

    def test_where_luck_puts_forecasts_grows_with_the_draws_and_its_spread_as_their_root(self):
        places = {('0', 'GIVEN', '5'): (9999 * 90, 9999 * (90 * 90 + 81))}
        for further, usual, spread in ((0, 90, 9), (104, 90 * 552 / 448, 9 * (552 / 448) ** .5)):
            chance = av_chance.Chance(POWERBALL.through(1597 + further), {}, {}, {}, places)
            for found, wanted in zip(chance.usual_place('0', 'GIVEN', '5'), (usual, spread), strict=True):
                self.assertAlmostEqual(found, wanted)

    def test_there_is_no_mark_where_no_value_is_rare_enough(self):
        nearly_always_nought = np.array([0] * 98 + [1] * 1)
        self.assertIsNone(av_chance.cutoff(nearly_always_nought, .05, low=True))
        self.assertEqual(av_chance.cutoff(nearly_always_nought, .05), 1)
        self.assertEqual(av_chance.cutoff(np.arange(999), .05), 950)        # 49 as good, and the real one: 50 in 1,000
        self.assertEqual(av_chance.cutoff(np.arange(999), .05, low=True), 48)
        row = {'bes_side': 'LOW', 'bes_value': 0, 'bes_usual': 0, 'bes_cutoff': None, 'bes_as_extreme': 98, 'bes_histories': 99,
               'bes_chance': .99, 'bes_uncertainty': .01, 'bes_is_main': 0}
        self.assertIn('there is no value so low that luck reaches it only 1 time in 20', av_report.beside_words(row, 'x'))

    def test_the_exact_law_is_the_reviewers(self):
        found = [av_chance.law_cutoff(av_chance.fair_law(game, score, game.last - game.first_followed + 1), .05)
                 for game in av_games.GAMES.values() for score in ('hits', 'points')]
        self.assertEqual([value for value, _ in found], [590, 265, 214, 11])
        self.assertEqual([round(chance, 6) for _, chance in found], [.046482, .047604, .043335, .028707])

    def test_the_answer_follows_the_rule_fixed_beforehand_and_its_table_shows_how_at_each_side_of_the_limits(self):
        def shown(first, second):
            """The report's table for two games, by how many invented histories got as many or more: {game: [chance, limit, outcome]}."""
            games = [{'shown': name, 'beside': {'best_hits': {'bes_value': 700, 'bes_as_extreme': n, 'bes_histories': 9999,
                                                              'bes_chance': (1 + n) / 10000}}} for name, n in (('A', first), ('B', second))]
            words, rows = av_report.decision(games)
            self.assertEqual([row[2:4] for row in rows], [[str(n), '9,999'] for n in sorted((first, second))], 'the smaller is tried first')
            return words, {row[0]: row[4:] for row in rows}
        first_limit, second_limit = 'at most 0.0250', 'at most 0.0500'
        words, rows = shown(249, 499)
        self.assertEqual(rows, {'A': ['0.0250', first_limit, 'STANDS OUT'], 'B': ['0.0500', second_limit, 'STANDS OUT']})
        words, rows = shown(500, 249)
        self.assertEqual(rows, {'B': ['0.0250', first_limit, 'STANDS OUT'], 'A': ['0.0501', second_limit, 'MISSES']})
        self.assertIn('B STANDS OUT; A does not. A result as good as B\'s comes by luck in at most 1 history in 40', words)
        words, rows = shown(250, 250)
        self.assertEqual(rows, {'A': ['0.0251', first_limit, 'MISSES'], 'B': ['0.0251', '-', 'NOT TESTED under this rule']})
        self.assertIn('NOT BEYOND LUCK, in either game', words)
        words, rows = av_report.verdict({'A': .0001})
        self.assertEqual((rows, words[:8]), ([('A', None, av_report.PENDING)], 'PENDING.'))
        for first, second in ((249, 499), (500, 249), (250, 250)):
            self.assertTrue(shown(first, second)[0].startswith("Against the first run's limits: "), 'whichever way it comes out')

    def test_a_chance_is_said_in_one_unit_and_never_as_certain(self):
        def said(extreme, main=0):
            """The sentence for a total that so many of 9,999 invented histories reached."""
            chance = (1 + extreme) / 10000
            return av_report.beside_words({
                'bes_side': 'HIGH', 'bes_value': 700, 'bes_usual': 683., 'bes_cutoff': 702, 'bes_as_extreme': extreme,
                'bes_histories': 9999, 'bes_chance': chance,
                'bes_uncertainty': (chance * (1 - chance) / 9999) ** .5, 'bes_is_main': main}, 'x')
        for extreme, words in ((5, '0.06 in 100; give or take 0.02. UNUSUAL, by itself.'), (249, '2.50 in 100; give or take 0.16. UNUSUAL'),
                               (250, '2.51 in 100; give or take 0.16. UNUSUAL'), (499, '5.00 in 100; give or take 0.22. UNUSUAL'),
                               (500, '5.01 in 100; give or take 0.22. Ordinary.'),
                               (0, "0.01 in 100; luck's own chance is below 0.03 in 100, said with 95 in 100 confidence. UNUSUAL"),
                               (9999, "100.00 in 100; luck's own chance is above 99.97 in 100, said with 95 in 100 confidence. Ordinary.")):
            self.assertIn(words, said(extreme))
        self.assertTrue(said(249, main=1).endswith('give or take 0.16.'), 'the main question is decided for the two games together')


class TheChanceFiles(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.files = {game.id: av_chance.read(game) for game in av_games.GAMES.values()}

    def test_a_history_made_here_gives_its_line_and_its_places_add_up(self):
        for game, number in ((POWERBALL, 999), (OZLOTTO, 5000)):
            chance = self.files[game.id]
            found = av_walk.summary(av_walk.walk(game, *av_invented.history(game, number), with_worst=number <= 999))
            self.assertEqual(found, {name: int(chance.histories[name][number - 1]) for name in found})
            positions = av_chance.HISTORIES * 7 * game.targets
            for setting in ('0', '273'):
                for stage in (av_walk.WANTED, av_walk.GIVEN):
                    kinds = [chance.places[setting, stage, kind][0] for kind in ('K0', 'K1', 'K2')]
                    empty = chance.places[setting, stage, '0'][0] if stage == av_walk.WANTED else 0
                    self.assertEqual(sum(kinds) + empty, positions)

    def test_what_the_followers_earned_agrees_with_the_exact_law(self):
        for game in av_games.GAMES.values():
            for score in ('hits', 'points'):
                law = av_chance.fair_law(game, score, game.last - game.first_followed + 1)
                values = np.arange(len(law))
                mean, spread = (law * values).sum(), ((law * values ** 2).sum() - (law * values).sum() ** 2) ** .5
                mark, chance = av_chance.law_cutoff(law, .05)
                for follower in ('follow_hits', 'follow_points'):
                    found = self.files[game.id].totals[f'{follower}_{score}']
                    self.assertLess(abs(found.mean() - mean), 4 * spread / 9999 ** .5, (game.id, follower, score))
                    self.assertLess(abs((found >= mark).mean() - chance), 4 * (chance * (1 - chance) / 9999) ** .5,
                                    (game.id, follower, score))

    def test_the_file_by_length_begins_with_the_other_ones_totals_and_has_every_length(self):
        for game in av_games.GAMES.values():
            first = self.files[game.id]
            for name, invented in first.histories.items():
                self.assertEqual(np.sort(invented).tolist(), first.totals[name].tolist(), name)
            middle = {}
            for further in (0, 1, 52, 104):
                chance = av_chance.read(game.through(game.last + further))
                self.assertEqual({name: len(found) for name, found in chance.totals.items()},
                                 {name: 999 if name in av_walk.WORST_TOTALS else 9999 for name in av_walk.TOTALS + av_walk.WORST_TOTALS})
                middle[further] = np.median(chance.totals['best_hits'])
            self.assertEqual(sorted(middle.values()), list(middle.values()), 'more draws, more hits')
            for last in (game.last - 1, game.last + 105):
                with self.assertRaisesRegex(av_chance.ChanceRefused, f'worked out for the last draws {game.last} to {game.last + 104}'):
                    av_chance.read(game.through(last))

    def test_only_the_agreed_files_are_taken_and_only_by_the_rules_they_were_made_for(self):
        folder_of = af.REPOSITORY_ROOT / 'DB/AV'
        for game in av_games.GAMES.values():
            by_history, by_length = av_chance.file_name(game.id), av_chance.file_name(game.id, by_length=True)
            first, second = (folder_of / by_history).read_bytes(), (folder_of / by_length).read_bytes()
            line = next(line for line in first.split(b'\r\n') if line.startswith(b'2000,'))
            number, best, rest = line.split(b',', 2)
            one_hit_more = first.replace(line, b','.join((number, str(int(best) + 1).encode(), rest)))
            line = next(line for line in second.split(b'\r\n') if line.startswith(f'best_hits,{game.last + 9},'.encode()))
            value, times = line.split(b' ')[-1].split(b':')
            one_hit_less = second.replace(line, line[:line.rindex(b' ')] + b' %d:%s' % (int(value) - 1, times))
            for spoilt, files in ((by_history, (None, second)), (by_length, (first, None)), (by_history, (one_hit_more, second)),
                                  (by_length, (first, one_hit_less))):
                with tempfile.TemporaryDirectory() as folder, self.subTest(spoilt):
                    for name, data in zip((by_history, by_length), files):
                        if data is not None:
                            (Path(folder) / name).write_bytes(data)
                    with self.assertRaisesRegex(av_chance.ChanceRefused, f'{spoilt}: it is not (there|the agreed file: its SHA-256 is)'):
                        av_chance.read(game, Path(folder))
            with mock.patch.object(av_rules, 'RULES', 'AV-2'), self.assertRaisesRegex(av_chance.ChanceRefused, 'its rules is AV-1, and'):
                av_chance.read(game)


if __name__ == '__main__':
    unittest.main()
