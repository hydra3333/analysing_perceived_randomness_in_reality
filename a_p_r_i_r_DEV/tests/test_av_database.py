"""Tests of the study AV's databases, of its command and report, and of the DB commands that open one of its databases.

On invented draws of a short game, in a scratch tree. Every check of av_checks.sql is shown to find a fault planted for
it. What the report's page does in a browser is checked apart, by the cloud's
exchange/CLAUDE_WEB_TOOLS/av_step_1/check_av_page.js.
"""
import contextlib
import dataclasses
import random
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import av_fixtures as af
import av_chance
import av_database
import av_games
import av_report
import av_run
import db_checks
import db_find
import db_lists
import db_query
import db_save
import db_session
import db_writer
import file_form
import research_fixtures as fx
from db_fixtures import DatabaseCase, printed, small_database
from test_research_db_build import build as db_build_in, copy_db

AV = af.REPOSITORY_ROOT / 'DB' / 'AV'
NEW_FILES = tuple(f'DB/AV/{name}' for name in (
    'AV_README.md', 'AV_RUN.bat', 'av_chance.py', 'av_checks.sql', 'av_database.py', 'av_definition.sql', 'av_games.py',
    'av_invented.py', 'av_page.txt', 'av_report.py', 'av_rules.py', 'av_run.py', 'av_walk.py', 'chance_OZLOTTO.csv',
    'chance_OZLOTTO_by_length.csv', 'chance_POWERBALL.csv', 'chance_POWERBALL_by_length.csv')) + tuple(
        f'tests/{name}' for name in ('av_fixtures.py', 'test_av_rules.py', 'test_av_walk.py', 'test_av_database.py'))
# A fault for each check: what it must find once this SQL has been run on a sound database.
FAULTS = {
    'the_run_is_the_study': "UPDATE run SET run_kind = 'REAL'",             # the tests' game ends before the study's
    'draws_run_unbroken': 'DELETE FROM draw WHERE drw_number = 1160',
    'targets_begin_where_the_run_says': 'UPDATE draw SET drw_is_target = 0 WHERE drw_number = 1150',
    'every_draw_has_seven_mains_in_places_1_to_7': 'UPDATE drawn SET dwn_order = 6 WHERE dwn_drw_number = 1160 AND dwn_order = 7',
    'supplementaries_are_whole_and_apart': 'INSERT INTO scoring_only VALUES (1160, 1)',
    'every_box_is_in_its_place': "UPDATE box SET box_col = box_col + 1 WHERE box_lay_id = '7x5' AND box_number = 8",
    'every_draw_has_seven_arrows_for_each_matrix_and_pairing':
        "DELETE FROM link WHERE lnk_lay_id = '7x5' AND lnk_pairing = 'FAR' AND lnk_drw_number = 1145 AND lnk_number = "
        "(SELECT min(dwn_number) FROM drawn WHERE dwn_drw_number = 1145)",
    'every_arrow_joins_two_draws_and_repeats_stand_still':
        "UPDATE link SET lnk_companion = (SELECT min(b.box_number) FROM box b WHERE b.box_lay_id = '7x5' AND b.box_number NOT IN "
        "(SELECT dwn_number FROM drawn WHERE dwn_drw_number = 1149)) WHERE lnk_lay_id = '7x5' AND lnk_pairing = 'DIST' AND "
        "lnk_drw_number = 1150 AND lnk_number = (SELECT min(dwn_number) FROM drawn WHERE dwn_drw_number = 1150)",
    'every_draw_has_its_centre_in_every_matrix': "DELETE FROM centre WHERE cen_lay_id = '1x35' AND cen_drw_number = 1144",
    'every_forecast_is_there_and_is_its_seven_boxes': 'DELETE FROM forecast WHERE fct_cmb_id = 7 AND fct_target = 1170',
    'nothing_is_forecast_outside_the_range': 'UPDATE forecast SET fct_target = 1149 WHERE fct_cmb_id = 7 AND fct_target = 1150',
    'positions_start_from_the_draw_before':
        'UPDATE landing SET lnd_number = (SELECT min(box_number) FROM box WHERE box_number NOT IN (SELECT dwn_number FROM drawn '
        'WHERE dwn_drw_number = 1159)) WHERE lnd_cmb_id = 3 AND lnd_target = 1160 AND lnd_number = (SELECT min(dwn_number) FROM '
        'drawn WHERE dwn_drw_number = 1159)',
    'every_path_is_whole': 'UPDATE landing SET lnd_trail_start = lnd_trail_start % 35 + 1 WHERE lnd_cmb_id = 4 AND lnd_target = 1155',
    'every_position_that_moves_apart_has_a_path': 'DELETE FROM landing WHERE lnd_cmb_id = 4 AND lnd_target = 1155',
    'arrows_add_up': 'UPDATE landing SET lnd_across_sum = lnd_across_sum + 1 WHERE lnd_cmb_id = 41 AND lnd_target = 1155',
    'a_goal_is_in_the_box_it_wants': 'UPDATE landing SET lnd_wanted = lnd_wanted % 35 + 1 WHERE lnd_cmb_id = 0 AND lnd_target = 1155',
    'scores_are_those_of_the_draw': 'UPDATE forecast SET fct_hits = fct_hits + 1 WHERE fct_cmb_id = 9 AND fct_target = 1160',
    'divisions_and_points_follow_from_the_scores':
        'UPDATE forecast SET fct_points = fct_points + 1 WHERE fct_cmb_id = 9 AND fct_target = 1160',
    'totals_so_far_add_up': 'UPDATE forecast SET fct_hits_so_far = fct_hits_so_far + 1 WHERE fct_cmb_id = 9 AND fct_target = 1160',
    'followers_chose_by_the_scores_before_the_draw':
        "UPDATE follower_choice SET fol_cmb_id = (fol_cmb_id + 1) % 500 WHERE fol_rule = 'FOLLOW_POINTS' AND fol_target = 1202",
    'followers_followed_every_draw_they_should': "DELETE FROM follower_choice WHERE fol_rule = 'FOLLOW_HITS' AND fol_target = 1200",
    'places_count_the_boxes_given': "UPDATE place SET plc_times = plc_times + 1 WHERE plc_cmb_id = 9 AND plc_stage = 'GIVEN' AND "
                                    "plc_place = '5'",
    'totals_beside_luck_are_this_history_s': "UPDATE beside_luck SET bes_value = bes_value + 1 WHERE bes_total = 'follow_points_hits'",
    'chances_are_counted_from_the_invented_histories': "UPDATE beside_luck SET bes_as_extreme = bes_as_extreme + 1 WHERE bes_total = "
                                                       "'best_hits'",
    'every_column_is_in_the_dictionary': "DELETE FROM dictionary WHERE dic_object = 'v_trail' AND dic_column = 'step_back'",
    'every_setting_has_two_worst_sevens_for_every_draw': "DELETE FROM worst WHERE wst_cmb_id = 1 AND wst_target = 1160 AND wst_rule = "
                                                         "'COST'",
    'worst_shares_nothing_with_the_forecast_and_is_scored_like_it':
        'UPDATE worst SET wst_seven = (SELECT fct_seven FROM forecast WHERE fct_cmb_id = wst_cmb_id AND fct_target = wst_target) '
        'WHERE wst_cmb_id = 1 AND wst_target = 1160',
    'every_setting_has_its_sevens_for_the_next_draw': "DELETE FROM next_forecast WHERE nxt_cmb_id = 1 AND nxt_selection = 'COST'"}


# Faults the reviewer planted that every check let by (27 December 2026), and more of their kind: (the check that must find
# it now, the SQL). In either game.
LET_BY = (
    ('divisions_and_points_follow_from_the_scores', "UPDATE worst SET wst_points = 99 WHERE wst_cmb_id = 0 AND wst_rule = 'COST'"),
    ('divisions_and_points_follow_from_the_scores', 'UPDATE worst SET wst_division = 1 WHERE wst_cmb_id = 0 AND wst_hits = 1'),
    ('totals_beside_luck_are_this_history_s', "UPDATE beside_luck SET bes_value = 99999 WHERE bes_total = 'worst_density_hits_high'"),
    ('totals_beside_luck_are_this_history_s', "UPDATE beside_luck SET bes_value = bes_value + 1 WHERE bes_total = 'last_followed_points'"),
    ('totals_beside_luck_are_this_history_s', "DELETE FROM beside_luck WHERE bes_total = 'worst_cost_points_low'"),
    ('chances_are_counted_from_the_invented_histories', "UPDATE beside_luck SET bes_cutoff = 1 WHERE bes_total = 'best_hits'"),
    ('chances_are_counted_from_the_invented_histories', "UPDATE beside_luck SET bes_cutoff = bes_cutoff + 1 WHERE bes_total = 'best_hits'"),
    ('chances_are_counted_from_the_invented_histories', "UPDATE beside_luck SET bes_cutoff = NULL WHERE bes_total = 'lowest_hits'"),
    ('chances_are_counted_from_the_invented_histories',
     "UPDATE beside_luck SET bes_as_extreme = bes_as_extreme + 1, bes_chance = (2.0 + bes_as_extreme) / 1000 WHERE bes_total = "
     "'worst_cost_hits_low'"),
    ('a_goal_is_in_the_box_it_wants', 'UPDATE landing SET lnd_wanted = NULL WHERE lnd_cmb_id = 0 AND lnd_wanted IS NOT NULL'),
    ('a_goal_is_in_the_box_it_wants', "UPDATE landing SET lnd_wanted = NULL WHERE lnd_wanted = 1 AND lnd_cmb_id = (SELECT min(cmb_id) FROM "
                                      "combination JOIN layout ON lay_id = cmb_lay_id WHERE lay_empty > 0)"),
    ('a_goal_is_in_the_box_it_wants', 'UPDATE landing SET lnd_given = 99 WHERE lnd_cmb_id = 0 AND lnd_given = 1'),
    ('chances_are_counted_from_the_invented_histories', "UPDATE luck SET luk_times = luk_times - 1 WHERE luk_total = 'best_points' AND "
                                                        "luk_value = 60"),
    ('chances_are_counted_from_the_invented_histories', "DELETE FROM luck WHERE luk_total = 'last_hits'"),
    ('the_run_is_the_study', 'DELETE FROM combination WHERE cmb_id = 499'),
    ('every_setting_has_its_sevens_for_the_next_draw', "UPDATE next_forecast SET nxt_seven = '01 02 03 04 05 06 06' WHERE nxt_cmb_id = 1"),
    ('every_setting_has_its_sevens_for_the_next_draw', "UPDATE next_forecast SET nxt_seven = '01 02 03 04 05 06 60' WHERE nxt_cmb_id = 1"),
    ('every_setting_has_its_sevens_for_the_next_draw',
     "UPDATE next_forecast SET nxt_seven = (SELECT nxt_seven FROM next_forecast WHERE nxt_cmb_id = 1 AND nxt_selection = 'TOP') WHERE "
     "nxt_cmb_id = 1 AND nxt_selection = 'DENSITY'"),
    *(('every_setting_has_its_sevens_for_the_next_draw', f"UPDATE next_forecast SET nxt_seven = '{seven}' WHERE nxt_cmb_id = 1 AND "
       "nxt_selection = 'TOP'") for seven in ('01,02,03,04,05,06,07', '02 01 03 04 05 06 07', '01 02 03 04 05  06 07',
                                              '1 02 03 04 05 06 07', '01 02 03 04 05 06 07 ')))


def made(folder: Path, game_id: str = 'POWERBALL', worst: str = 'COST') -> Path:
    """One small database of a game's short history, in a folder."""
    game = af.SHORT[game_id]
    with mock.patch.object(av_chance, 'read', af.stand_in_chance):
        return av_database.make(af.source(game), folder, worst, say=lambda line: None)


class OneDatabase(unittest.TestCase):
    """A sound database of each kind, made once for the tests that only read, or that change a copy."""

    @classmethod
    def setUpClass(cls):
        cls.folder = Path(tempfile.mkdtemp())
        cls.addClassCleanup(shutil.rmtree, cls.folder)
        cls.powerball, cls.ozlotto = made(cls.folder), made(cls.folder, 'OZLOTTO')

    def copy(self, path: Path):
        """The whole of a database in memory, to be spoilt."""
        spoilt = sqlite3.connect(':memory:')
        self.addCleanup(spoilt.close)
        with contextlib.closing(sqlite3.connect(path)) as database:
            database.backup(spoilt)
        return spoilt


class TheChecks(OneDatabase):

    def checks(self) -> list:
        """Every check of the file."""
        return db_checks.read_checks((AV / 'av_checks.sql').read_bytes().decode('ascii'))

    def test_every_check_passes_a_sound_database_of_each_game_and_every_view_answers(self):
        for path in (self.powerball, self.ozlotto):
            database = self.copy(path)
            self.assertEqual(db_writer.check_findings(database, self.checks()), [], path.name)
            for name, in database.execute("SELECT name FROM sqlite_schema WHERE type = 'view'").fetchall():
                self.assertIsNotNone(database.execute(f'SELECT * FROM {name} LIMIT 1').fetchone(), name)

    def test_every_check_finds_the_fault_planted_for_it(self):
        checks = {check.name: check for check in self.checks()}
        self.assertEqual(set(checks), set(FAULTS))
        for name, sql in FAULTS.items():
            with self.subTest(name):
                database = self.copy(self.powerball)
                database.execute(sql)
                self.assertGreater(database.execute('SELECT total_changes()').fetchone()[0], 0)
                self.assertTrue(db_checks.run_check(database, checks[name]).rows, name)

    def test_faults_that_were_once_let_by_are_found_in_either_game(self):
        checks = {check.name: check for check in self.checks()}
        for path in (self.powerball, self.ozlotto):
            database = self.copy(path)
            for name, sql in LET_BY:
                with self.subTest(path.name[:9], sql=sql):
                    self.assertGreater(database.execute(sql).rowcount, 0)
                    self.assertTrue(db_checks.run_check(database, checks[name]).rows)
                    database.rollback()
            self.assertEqual(db_writer.check_findings(database, self.checks()), [], 'sound again')

    def test_every_moment_is_timed_once_and_worst_by_each_rule_apart(self):
        with contextlib.closing(sqlite3.connect(self.powerball)) as database:
            seconds = dict(database.execute('SELECT * FROM run_part'))
        self.assertEqual(set(seconds), set(av_database.PARTS))
        laps = av_database.Laps()
        with mock.patch.object(av_database.time, 'perf_counter', side_effect=[laps.ended + 2, laps.ended + 5, laps.ended + 6]):
            for part in (av_database.READING, av_database.WRITING, av_database.READING):
                laps.lap(part)
        self.assertAlmostEqual(laps.seconds[av_database.READING], 3)
        self.assertAlmostEqual(laps.seconds[av_database.WRITING], 3)

    def test_the_arrows_are_measured_as_told_on_paths_laid_by_hand(self):
        database = self.copy(self.powerball)
        # in 7x5: 1 to 8 is 2 across and 1 down; 8 to 13 straight down; 13 stands still; 13 to 11 is 2 to the left
        for draw, came_from, number in ((1145, 1, 8), (1146, 8, 13), (1147, 13, 13), (1148, 13, 11)):
            database.execute("DELETE FROM link WHERE lnk_lay_id = '7x5' AND lnk_pairing = 'DIST' AND lnk_drw_number = ?", (draw,))
            database.execute("INSERT INTO link VALUES ('7x5', 'DIST', ?, ?, ?, 0)", (draw, number, came_from))
        found = database.execute("SELECT across, down, round(distance, 4), round(length_3d, 4), round(direction, 3), round(turned, 3) FROM "
                                 "v_arrow WHERE lnk_lay_id = '7x5' AND lnk_pairing = 'DIST' AND lnk_drw_number BETWEEN 1145 AND 1148 "
                                 "ORDER BY lnk_drw_number").fetchall()
        self.assertEqual(found, [(2, 1, 2.2361, 2.4495, 26.565, None), (0, 1, 1.0, 1.4142, 90.0, 63.435), (0, 0, 0.0, 1.0, None, None),
                                 (-2, 0, 2.0, 2.2361, 180.0, None)])
        plain = database.execute('SELECT count(*) FROM v_average_arrow a JOIN v_landing l USING (cmb_key, lnd_target, lnd_number) WHERE '
                                 'abs(a.distance * a.distance - l.average_across * l.average_across - l.average_down * '
                                 'l.average_down) > 1e-9').fetchone()[0]
        self.assertEqual(plain, 0)

    def test_a_missing_link_shows_as_a_gap_and_never_as_a_missing_row(self):
        database = self.copy(self.powerball)
        steps = database.execute('SELECT count(*) FROM v_trail').fetchone()[0]
        database.execute("DELETE FROM link WHERE lnk_lay_id = '7x5' AND lnk_pairing = 'DIST' AND lnk_drw_number = 1155")
        self.assertEqual(database.execute('SELECT count(*) FROM v_trail').fetchone()[0], steps)
        self.assertGreater(database.execute('SELECT count(*) FROM v_trail WHERE from_number IS NULL').fetchone()[0], 0)

    def test_a_database_that_fails_a_check_is_not_left_behind(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(db_writer, 'check_findings', return_value=['a planted fault']):
            with self.assertRaisesRegex(av_database.NotMade, 'a planted fault'):
                made(Path(folder))
            self.assertEqual(list(Path(folder).iterdir()), [])

    def test_leaving_worst_out_leaves_everything_else_the_same(self):
        with tempfile.TemporaryDirectory() as folder:
            without = self.copy(made(Path(folder), worst=av_database.OFF))
            whole = self.copy(self.powerball)
            for table in ('link', 'centre', 'landing', 'forecast', 'follower_choice', 'place', 'centre_look'):
                query = f'SELECT * FROM {table}'
                self.assertEqual(without.execute(query).fetchall(), whole.execute(query).fetchall(), table)
            self.assertEqual(without.execute('SELECT count(*) FROM worst').fetchone()[0], 0)
            self.assertIn('Not made in this run', av_report.text_of_report([av_report.facts_of(next(Path(folder).glob('*.sqlite')))]))


class TheNextDraw(OneDatabase):

    def test_what_is_given_for_the_next_draw_is_what_a_run_with_that_draw_in_it_forecasts(self):
        """So it comes from the draws up to the last one and nothing later, by the same calculation, TOP and both WORSTs."""
        for name, path in (('POWERBALL', self.powerball), ('OZLOTTO', self.ozlotto)):
            game = af.SHORT[name]
            longer = game.through(game.last + 1)
            with tempfile.TemporaryDirectory() as folder, mock.patch.object(av_chance, 'read', af.stand_in_chance):
                later = av_database.make(af.source(longer), Path(folder), 'COST', say=lambda line: None)
                with contextlib.closing(sqlite3.connect(path)) as short, contextlib.closing(sqlite3.connect(later)) as whole:
                    draws = 'SELECT * FROM drawn WHERE dwn_drw_number <= ? ORDER BY 1, 2'
                    self.assertEqual(short.execute(draws, (game.last,)).fetchall(), whole.execute(draws, (game.last,)).fetchall())
                    given = short.execute('SELECT * FROM next_forecast ORDER BY 1, 2').fetchall()
                    came = whole.execute("SELECT fct_cmb_id, 'TOP', fct_seven FROM forecast WHERE fct_target = ?1 UNION ALL SELECT "
                                         'wst_cmb_id, wst_rule, wst_seven FROM worst WHERE wst_target = ?1 ORDER BY 1, 2',
                                         (longer.last,)).fetchall()
            self.assertEqual((len(given), given), (3 * (500 if name == 'POWERBALL' else 600), came))

    def test_the_text_ranks_the_first_100_as_the_view_does_and_gives_their_sevens(self):
        facts = av_report.facts_of(self.powerball)
        words = av_report.text_of_report([facts])
        ninth, tenth = words.index('9. THE FINAL RANKINGS'), words.index('10. WHAT THEY GIVE')
        with contextlib.closing(sqlite3.connect(self.powerball)) as database:
            for score, other in (('points', 'hits'), ('hits', 'points')):
                rows = database.execute(f'SELECT place_by_{score}, selection, cmb_key, points, hits, next_seven, next_draw, '
                                        f"by_division FROM v_ranking ORDER BY {score} DESC, {other} DESC, cmb_id, "
                                        "instr('TOP COST DENSITY', selection)").fetchall()
                self.assertEqual((len(rows), rows[0][0], rows[0][6]), (1500, 1, facts['run']['run_last_draw'] + 1))
                title = f'POWERBALL, BY {score.upper()}'
                for part, last in ((words[ninth:tenth], 7), (words[tenth:], 5)):
                    lines = part[part.index(title):].split('\n')[3:103]
                    due = [[f'{row[0]:,}', *av_report.SELECTIONS[row[1]].split(), *map(str, row[2:5]), *row[last].split()]
                           for row in rows[:100]]
                    self.assertEqual([line.split() for line in lines], due, title)
                level = sum(row[3 if score == 'points' else 4] == rows[99][3 if score == 'points' else 4] for row in rows[100:])
                said = av_report.ranking_words(facts, score)
                self.assertEqual(f'{level:,} more with' in said, level > 0)
                top = [row[3 if score == 'points' else 4] for row in rows if row[1] == 'TOP']
                self.assertIn(f'TOP {sum(top) / len(top):.1f}', said)
        self.assertIn('This history is invented, so that draw will never come', ' '.join(words.split()))

    def test_the_divisions_make_up_the_points_and_stand_for_every_entry(self):
        for path in (self.powerball, self.ozlotto):
            run = av_report.facts_of(path)['run']
            worth = av_games.GAMES[run['run_game']].points_table()
            with contextlib.closing(sqlite3.connect(path)) as database:
                rows = database.execute('SELECT r.points, r.by_division, prizes, selection, f.by_division FROM v_ranking r JOIN (SELECT '
                                        'cmb_key, prizes, by_division FROM v_final) f USING (cmb_key)').fetchall()
            self.assertEqual(len(rows), 1500 if run['run_game'] == 'POWERBALL' else 1800)
            for points, words, prizes, selection, top in rows:
                won = [tuple(map(int, one.split('x'))) for one in words.split() if one != '-']
                self.assertEqual((sum(worth[division] * times for division, times in won), sorted(won)), (points, won))
                if selection == 'TOP':
                    self.assertEqual((sum(times for _, times in won), words), (prizes, top or '-'))
        note = av_report.divisions_note({'run_game': 'POWERBALL', 'run_powerball_assumed': 1})
        self.assertIn('Division 9 is worth 1, 8 is 2, 6 is 4, 5 is 5, 3 is 7, 1 is 18.', note)
        self.assertIn('Divisions 2, 4 and 7 cannot come', note)
        self.assertIn('Division 7 is worth 1, 6 is 2, 5 is 3, 4 is 4, 3 is 5, 2 is 6, 1 is 14.',
                      av_report.divisions_note({'run_game': 'OZLOTTO', 'run_powerball_assumed': 0}))

    def test_the_examples_of_sql_give_the_rankings_in_the_very_order_shown(self):
        texts = [av_report.text_of_report([av_report.facts_of(self.powerball)]), (AV / 'av_page.txt').read_bytes().decode('ascii')]
        rows = av_report.facts_of(self.powerball)['final']
        with contextlib.closing(sqlite3.connect(self.powerball)) as database:
            for text in texts:
                examples = re.findall(r'SELECT \* FROM v_ranking ORDER BY .*?;', text)
                self.assertEqual(len(examples), 2)
                for example, score in zip(examples, ('points', 'hits'), strict=True):
                    found = [row[:5] for row in database.execute(example)]
                    self.assertEqual(found, [(row['cmb_id'], row['cmb_key'], row['selection'], row['points'], row['hits'])
                                             for row in rows[score]['rows']], score)

    def test_without_worst_the_tops_alone_are_ranked_and_forecast(self):
        with tempfile.TemporaryDirectory() as folder:
            path = made(Path(folder), worst=av_database.OFF)
            facts = av_report.facts_of(path)
            page, _ = av_report.make([path], Path(folder), 'INVENTED')
            self.assertGreater(page.stat().st_size, 0)
        self.assertEqual((facts['final']['entries'], {row['selection'] for row in facts['final']['points']['rows']}), (500, {'TOP'}))


class TheReport(OneDatabase):

    def test_the_page_and_the_text_are_whole_say_what_they_are_of_and_the_text_holds_no_drawn_seven(self):
        page, text = av_report.make([self.powerball, self.ozlotto], self.folder, 'INVENTED')
        self.assertEqual([page.name, text.name], ['AV_REPORT_INVENTED.html', 'AV_REPORT_INVENTED.txt'])
        words, held = text.read_bytes().decode('ascii'), page.read_bytes().decode('ascii')
        self.assertIn('INVENTED DRAWS: PURE CHANCE', words)
        self.assertNotIn(av_report.PLACE, held)
        self.assertEqual(held.count('</script>'), 1)
        self.assertEqual([len(line) for line in words.split('\r\n') if len(line) > av_report.WIDTH and 'DB_QUERY' not in line], [])
        with contextlib.closing(sqlite3.connect(self.powerball)) as database:
            sevens = {row[0] for row in database.execute('SELECT fct_seven FROM forecast UNION SELECT wst_seven FROM worst')}
        before = words[:words.index('10. WHAT THEY GIVE FOR THE NEXT DRAW')]
        self.assertFalse(sevens & set(re.findall(r'(?=((?:\d\d ){6}\d\d))', before)))
        for rule in av_report.FOLLOWER_NAMES:
            self.assertEqual(' '.join(words.split()).count(av_report.follower_rule(rule)), 2, 'beside each result')
        self.assertEqual([path.name for path in self.folder.glob('*.writing')], [])
        for facts in (av_report.facts_of(self.powerball), av_report.facts_of(self.ozlotto)):
            rows = av_report.second_rows(facts)
            self.assertEqual(len(rows), 19, 'every total but the main one is listed')
            self.assertIn(f'{len(rows)} results of this kind are laid beside luck, all listed here', ' '.join(words.split()))
            for row in rows:
                self.assertIn('  '.join(row[:1]), words)
        self.assertNotIn('assumed won', words + held)

    def test_the_rule_of_worst_asked_for_comes_first(self):
        with tempfile.TemporaryDirectory() as folder:
            facts = av_report.facts_of(made(Path(folder), worst='DENSITY'))
        names = [row[0] for row in av_report.second_rows(facts) if row[0].startswith('WORST')]
        self.assertEqual([name[:16] for name in names], ['WORST by density'] * 4 + ['WORST by cost: t'] * 4)
        words = av_report.text_of_report([facts])
        self.assertLess(words.index('WORST by density, the fewest hits'), words.index('WORST by cost, the fewest hits'))
        self.assertIn('cost settles its ties by density', ' '.join(words.split()))

    def test_one_game_alone_leaves_the_answer_pending(self):
        self.assertIn('PENDING. The rule was fixed for the two games together',
                      av_report.text_of_report([av_report.facts_of(self.ozlotto)]))


class TheCommand(DatabaseCase):

    def setUp(self):
        super().setUp()
        for patch in (mock.patch.object(av_chance, 'read', af.stand_in_chance), mock.patch.dict(av_games.GAMES, af.SHORT),
                      mock.patch.object(av_run, 'held_to_the_chance_file', return_value='held')):
            patch.start()
            self.addCleanup(patch.stop)

    def fill(self, last: int, change: dict | None = None) -> None:
        """Give the tree's small results database its main numbers, invented, through a draw. change: {draw: its seven}."""
        dice = random.Random(5)
        with contextlib.closing(sqlite3.connect(self.path)) as database:
            database.execute('DELETE FROM drawn_number')
            for draw in range(1144, last + 1):
                database.execute('INSERT OR IGNORE INTO draw (drw_number, drw_has_drawn_results) VALUES (?, 1)', (draw,))
                seven = (change or {}).get(draw) or dice.sample(range(1, 36), 7)
                database.executemany("INSERT INTO drawn_number (dnm_drw_number, dnm_role, dnm_drawn_order, dnm_is_supplementary, "
                                     "dnm_is_powerball, dnm_bar_id, dnm_number) VALUES (?, 'MAIN', ?, 0, 0, 'MAIN', ?)",
                                     [(draw, order, number) for order, number in enumerate(seven, 1)])
            database.commit()

    def read(self, last: int, digest: str = 'a' * 64, **patch) -> tuple:
        """What real_source gives and prints when the tree's accepted results (invented) end at a draw with a SHA-256.
        patch: side_effect, a fault their reader gives instead."""
        accepted = mock.Mock(last_draw=last, sha256=digest, version=2)
        with mock.patch.object(av_run, 'results_on_file', return_value=accepted, **patch):
            return printed(av_run.real_source, av_games.GAMES['POWERBALL'], self.made)

    def ends_at(self, last: int) -> None:
        """Make the tree's only results database one that ends at a draw, in its name, its build row and its numbers."""
        self.path.unlink()
        self.path = small_database(self.db, 'POWERBALL', last)
        self.fill(last)

    def refused(self, words: str, last: int, digest: str = 'a' * 64, **patch) -> None:
        """Hold that these accepted results are refused with these words, and that nothing is made."""
        with self.assertRaisesRegex(av_run.NotRun, words):
            self.read(last, digest, **patch)
        self.assertEqual(list(self.db.glob('AV_*')), [])

    def test_every_draw_there_is_is_read_and_the_database_is_not_changed(self):
        game = av_games.GAMES['POWERBALL']
        for further in (0, 5, 104):
            self.ends_at(game.last + further)
            before = self.path.read_bytes()
            source, said = self.read(game.last + further)
            self.assertEqual((source.game.last, len(source.mains), source.kind, source.name, source.words),
                             (game.last + further, 61 + further, 'REAL', f'd{game.last + further}',
                              f'{self.path.name} (accepted results, version 2)'))
            self.assertEqual((said, self.path.read_bytes()), ('', before))
        self.ends_at(game.last + 5)
        first = self.read(game.last + 5)[0]
        self.fill(game.last + 5, {game.last + 5: [1, 2, 3, 4, 5, 6, 7]})
        self.assertNotEqual(self.read(game.last + 5)[0].sha256, first.sha256, 'the newest draw is among them')
        for last in (game.last - 1, game.last + 105):
            self.ends_at(last)
            self.refused(f'its last draw is {last}. What luck gives has been worked out for runs that end at any draw from '
                         f'{game.last} to {game.last + 104}', last)
        self.ends_at(game.last + 5)
        with contextlib.closing(sqlite3.connect(self.path)) as database:
            database.execute('DELETE FROM drawn_number WHERE dnm_drw_number = ? AND dnm_drawn_order = 3', (game.last + 2,))
            database.commit()
        self.refused(f'draw {game.last + 2} has 6 numbers of the role MAIN', game.last + 5)

    def test_only_a_database_built_from_the_results_the_tree_accepts_now_is_used(self):
        """Whatever its stamp, the database that goes furthest is taken; and it must be of exactly the accepted results."""
        last = av_games.GAMES['POWERBALL'].last + 2
        self.ends_at(last)
        further = self.db / f'DB_POWERBALL_d{last}_20250101_000000000.sqlite'
        self.path.rename(further)
        self.path = small_database(self.db, 'POWERBALL', last - 2, '20991231_000000000')
        self.fill(last - 2)
        self.assertIn(further.name, self.read(last)[0].words, 'not the later stamp, of an older build')
        self.path.unlink()
        self.path = further
        self.refused(f"this tree's results go to draw {last + 1}, but its results database that goes furthest, {further.name}, only "
                     f'to {last}. Run DB_BUILD.bat POWERBALL in the DB folder first', last + 1)
        self.refused(f"{further.name} goes to draw {last}, but this tree's accepted results only to {last - 1}. One of the two is not "
                     f'what it should be', last - 1)
        self.refused(f'was built from other results than this tree accepts now, though both end at draw {last}', last, 'b' * 64)
        self.fill(last - 1)
        self.refused(f'its name says that it ends at draw {last}, its build record {last}, and its drawn numbers {last - 1}', last)
        self.path = further.rename(self.db / f'DB_POWERBALL_d{last + 1}_20250101_000000000.sqlite')
        self.fill(last + 1)
        self.refused(f'ends at draw {last + 1}, its build record {last}, and its drawn numbers {last + 1}', last + 1)

    def test_results_that_cannot_be_read_stop_it(self):
        """No answer about the accepted results is never taken for a good one: the reader's refusal, and the tree's own."""
        last = av_games.GAMES['POWERBALL'].last
        self.ends_at(last)
        for fault in (av_run.ResultsRefused('the ledger does not name this file'), PermissionError('in use')):
            self.refused(f'accepted results cannot be read, so nothing says which draws there are. Put that right first: {fault}',
                         last, side_effect=fault)
        code, said = printed(av_run.main, ['REAL', '--game', 'POWERBALL'], self.made)     # this tree has no results at all
        self.assertEqual((code, 'accepted results cannot be read' in ' '.join(said.split())), (2, True), said)

    def test_the_databases_db_build_makes_are_the_ones_it_takes_until_the_results_change(self):
        """A whole invented tree: its own results, job and DB_BUILD, with nothing stood in for but the length of the games. And
        a second game refused leaves nothing of the first."""
        ends = {name: game.last for name, game in av_games.GAMES.items()}
        tree = fx.make_tree(self.root / 'whole')
        for name, last in ends.items():
            fx.write_results(tree, name, last, version=2)
        fx.add_toy_variant(tree, 'E_901', 'TOY_A_V1', minimum=ends['POWERBALL'] - 1146, behaviour={})
        self.assertEqual(fx.run_job(tree, games=tuple(ends))[0], 0)
        copy_db(tree)
        code, said = db_build_in(tree, 'BOTH')
        self.assertEqual(code, 0, said)

        def hold_whole(name: str, version: int) -> None:
            """The draws read are those of the tree's results file, to the last of them, in the order they were drawn."""
            source = printed(av_run.real_source, av_games.GAMES[name], tree)[0]
            rows = (tree / 'source_data' / f'{name}_results_master.csv').read_text(encoding='ascii').split()[1:]
            mains = [[int(number) for number in row.split(',')[2:9]] for row in rows]
            self.assertEqual((source.mains, source.game.last), (mains, ends[name]))
            self.assertTrue(source.words.endswith(f' (accepted results, version {version})'), source.words)
        hold_whole('POWERBALL', 2)
        hold_whole('OZLOTTO', 2)
        fx.write_results(tree, 'OZLOTTO', ends['OZLOTTO'], version=3, reseed_from=ends['OZLOTTO'])
        code, said = printed(av_run.main, ['REAL'], tree)
        said = ' '.join(said.split())
        self.assertEqual((code, 'DB_OZLOTTO_d' in said and 'was built from other results than this tree accepts now' in said),
                         (2, True), said)
        self.assertEqual(list((tree / 'DB').glob('AV_*')), [], 'nor a database of the first game')
        hold_whole('POWERBALL', 2)
        self.assertEqual(fx.run_job(tree, games=('OZLOTTO',))[0], 0)
        code, said = db_build_in(tree, 'OZLOTTO')
        self.assertEqual(code, 0, said)
        hold_whole('OZLOTTO', 3)

    def test_if_needed_only_a_finished_report_of_all_that_is_asked_lets_it_pass(self):
        """As Run_Research.bat gives it. Whole runs, on short invented histories called real; the reviewer's cases of 28 December."""
        histories = {name: 1 for name in av_games.GAMES}
        ends = {name: game.last for name, game in av_games.GAMES.items()}

        def real(game, tree=None):
            """What real_source would give: this history of the game to where it now ends."""
            game = game.through(ends[game.id])
            of = af.source(game, histories[game.id])
            return dataclasses.replace(of, kind='REAL', name=f'd{game.last}',
                                       sha256=av_run.fingerprint(game, of.mains, of.supplementaries))
        truly, held = av_database.make, {}

        def make(source, folder, worst):
            """A database as the program makes it; for the same draws again, the one it made then under a new name."""
            key = source.game.id, source.sha256, worst
            if key not in held:
                held[key] = truly(source, folder, worst, say=lambda line: None).read_bytes()
                next(folder.glob(f'AV_{source.game.id}_{source.name}_{av_database.db_build.stamp_now()[:8]}*.sqlite')).unlink()
            stamp = f'2026{len(numbers) + 1:04d}_000000000'
            numbers.append(stamp)
            path = folder / f'AV_{source.game.id}_{source.name}_{stamp}.sqlite'
            path.write_bytes(held[key])
            with contextlib.closing(sqlite3.connect(path)) as database:
                database.execute('UPDATE run SET run_stamp = ?', (stamp,))
                database.commit()
            return path
        numbers = []

        def databases() -> int:
            """How many study databases there are."""
            return len(list(self.db.glob('AV_*.sqlite')))

        needed = '--if-needed'

        def runs(*words) -> int:
            """How many databases the command makes, and that it ends well."""
            before = databases()
            code, said = printed(av_run.main, ['REAL', *words], self.made)
            self.assertEqual((code, 'Nothing was run: AV_REPORT_REAL_' in said), (0, databases() == before), said)
            self.assertEqual('The study runs: ' in said, needed in words and databases() > before, said)
            return databases() - before
        kept = av_database.db_writer.check_findings
        with mock.patch.object(av_run, 'real_source', side_effect=real), mock.patch.object(av_database, 'make', make), mock.patch.object(
                av_database.db_writer, 'check_findings', side_effect=lambda database, checks: [
                    line for line in kept(database, checks) if 'the_run_is_the_study' not in line]):    # these games are short
            with mock.patch.object(av_report, 'make', side_effect=OSError('the disk is full')):
                self.assertEqual(printed(av_run.main, ['REAL', needed], self.made)[0], 2)
            self.assertEqual(databases(), 2, 'both databases were made, and no report')
            self.assertEqual(runs(needed), 2, 'so the next job makes them again, with their report')
            self.assertEqual(runs(needed), 0, 'and the one after it has nothing to do')
            self.assertEqual(runs(), 2, 'by hand it runs again whenever asked')
            for path in self.db.glob('AV_*.sqlite'):
                path.unlink()
            self.assertEqual(runs(needed), 0, 'a deleted database is not made again while its report stands')
            for path in self.db.glob('AV_REPORT_*'):
                path.unlink()
            self.assertEqual((runs('--game', 'POWERBALL'), runs('--game', 'OZLOTTO'), runs('--worst', 'off')), (1, 1, 2))
            self.assertEqual(runs(needed), 2, 'each game by itself, and both without WORST, are not both with it')
            self.assertEqual(runs(needed), 0)
            histories['OZLOTTO'] = 2
            self.assertEqual((runs(needed), runs(needed)), (2, 0), 'a correction, and the same last draw')
            ends['POWERBALL'] += 1
            self.assertEqual((runs(needed), runs(needed)), (2, 0), 'a new draw of one game')
            with mock.patch.object(av_report, 'REPORT_FORM', av_report.REPORT_FORM + 1):
                self.assertEqual((runs(needed), runs(needed)), (2, 0), 'a report that now holds more')
            newest = max(self.db.glob('AV_REPORT_*.html'), key=lambda path: path.name[-23:])
            newest.write_bytes(b'')
            with mock.patch.object(av_report, 'REPORT_FORM', av_report.REPORT_FORM + 1):
                self.assertEqual(runs(needed), 2, 'a page that is empty')
        self.assertIn('--if-needed goes with REAL', printed(av_run.main, ['INVENTED', needed], self.made)[1])

    def test_the_first_real_report_which_has_no_mark_does_not_let_the_job_pass(self):
        """The owner's own case: his report of 28 December, of the same draws, from before the sevens for the next draw."""
        path = made(self.db)
        with contextlib.closing(sqlite3.connect(path)) as database:
            database.execute("UPDATE run SET run_kind = 'REAL'")
            database.commit()
        page, text = av_report.make([path], self.db, 'REAL')
        run = av_report.facts_of(path)['run']
        mark = av_report.mark_of('REAL', 'COST', [(run['run_game'], run['run_last_draw'], run['run_draws_sha256'])])
        self.assertEqual(av_report.finished_report(mark, self.db), text.name)
        for path in (page, text):       # as the owner names those he keeps
            path.rename(path.with_name(f'20261228-{path.name}'))
        self.assertEqual(av_report.finished_report(mark, self.db), f'20261228-{text.name}')
        page.with_name(f'20261228-{page.name}').rename(page)
        self.assertIsNone(av_report.finished_report(mark, self.db), 'the page does not stand beside it')
        text.with_name(f'20261228-{text.name}').rename(text)
        words = text.read_bytes().decode('ascii')
        self.assertEqual(words.count(mark), 1)
        for later, content in (('30000101', b'\xff\xfe not a report'), ('30000102', None)):     # newer, and not to be read
            unread = self.db / f'AV_REPORT_REAL_Z_{later}.txt'
            unread.mkdir() if content is None else unread.write_bytes(content)
            unread.with_suffix('.html').write_bytes(b'a page')
        (self.db / 'AV_REPORT_REAL_Z_30000103.txt').write_bytes(text.read_bytes())       # and one without its page
        self.assertEqual(av_report.finished_report(mark, self.db), text.name)
        (self.db / 'AV_REPORT_REAL_Z_30000103.txt').unlink()
        text.write_bytes(words.replace(mark + '\r\n', '').encode('ascii'))
        self.assertIsNone(av_report.finished_report(mark, self.db))
        self.assertGreater(page.stat().st_size, 0)

    def test_no_real_report_takes_the_place_of_another(self):
        game, kept = av_games.GAMES['POWERBALL'], {}
        for time in (1, 2):
            path = av_database.make(af.source(game), self.db, 'OFF', say=lambda line: None)
            page, text = av_report.make([path], self.db, 'REAL')
            stem = f'AV_REPORT_REAL_POWERBALL_d{game.last}_{path.stem[-18:]}'
            self.assertEqual((page.name, text.name), (f'{stem}.html', f'{stem}.txt'), 'the same draws, and its own database\'s stamp')
            kept[page], kept[text] = page.read_bytes(), text.read_bytes()
            self.assertEqual((len(kept), {path: path.read_bytes() for path in kept}), (2 * time, kept))

    def test_a_run_past_the_first_last_draws_is_whole_and_says_what_it_is(self):
        """A database and report of a longer game: every check passes, and the report says first run or update."""
        game = av_games.GAMES['OZLOTTO'].through(av_games.GAMES['OZLOTTO'].last + 9)
        path = av_database.make(af.source(game), self.db, 'COST', say=lambda line: None)
        facts = av_report.facts_of(path)
        self.assertEqual((facts['targets'], facts['followed'], facts['run']['run_last_draw']), (64, 14, game.last))
        law = av_chance.fair_law(game, 'hits', 64)
        self.assertEqual(facts['one']['hits']['cutoff'], av_chance.law_cutoff(law, .05)[0], 'luck over just as many draws')
        words = ' '.join(av_report.text_of_report([facts]).split())
        self.assertIn('Only the FIRST run of both games on real draws answers the question. In a later run these limits are no test', words)
        self.assertIn(f'counted to draw {av_games.GAMES["OZLOTTO"].last} and carried on to draw {game.last}: the average by the '
                      f'number of draws forecast, as it must be for fair draws; the spread by its square root, which is close', words)
        self.assertIn(f'forecasts for draws 1480 to {game.last}.', words)

    def test_it_makes_a_new_database_and_the_report_each_time_and_says_what_can_go(self):
        code, said = printed(av_run.main, ['invented', '3', '--game', 'powerball', '--worst', 'density'], self.made)
        self.assertEqual(code, 0, said)
        self.assertRegex(said, r'made: AV_POWERBALL_INVENTED_3_\d{8}_\d{9}\.sqlite .*every check passed')
        self.assertIn('INVENTED: pure chance', said)
        self.assertIn('When you have read it, these can go: AV_POWERBALL_INVENTED_3_', said)
        printed(av_run.main, ['INVENTED', '3', '--game', 'POWERBALL', '--worst', 'off'], self.made)
        self.assertEqual(len(list(self.db.glob('AV_*.sqlite'))), 2, 'no database is ever written over')
        self.assertEqual(sorted(path.name for path in self.db.glob('AV_REPORT*')), ['AV_REPORT_INVENTED.html', 'AV_REPORT_INVENTED.txt'])
        self.assertEqual(sorted(path.name for path in (self.made / 'DB/AV').iterdir() if path.name != '__pycache__'),
                         sorted(Path(name).name for name in NEW_FILES if name.startswith('DB/AV')), 'nothing is written there')

    def test_words_it_does_not_know_make_nothing(self):
        for words in ([], ['BOTH'], ['REAL', '5'], ['INVENTED', '0'], ['INVENTED', '10000'], ['INVENTED', '--worst', 'top'],
                      ['REAL', '--game', 'KENO']):
            code, said = printed(av_run.main, words, self.made)
            self.assertEqual((code, 'NOT DONE: ' in said), (2, True), words)
        self.assertEqual(list(self.db.glob('AV_*')), [])

    def test_an_invented_history_that_differs_from_its_line_is_said_and_stops(self):
        mock.patch.stopall()
        with mock.patch.dict(av_games.GAMES, af.SHORT), mock.patch.object(av_chance, 'read', af.stand_in_chance):
            code, said = printed(av_run.main, ['INVENTED', '--game', 'POWERBALL'], self.made)
        self.assertEqual((code, 'does not give here what it gave in the cloud' in ' '.join(said.split())), (2, True), said)

    def test_it_starts_as_its_launcher_starts_it(self):
        done = subprocess.run([sys.executable, '-I', '-B', '-u', str(AV / 'av_run.py'), 'NEITHER'], capture_output=True,
                              encoding='utf-8', timeout=120)
        self.assertEqual((done.returncode, done.stderr), (2, ''))
        self.assertIn('Usage: AV_RUN.bat INVENTED', ' '.join(done.stdout.split()))


class TheDbCommands(DatabaseCase):
    """The usual commands on a database of the study: opened by its file's name, never as a results database, never copied."""

    def setUp(self):
        super().setUp()
        self.study = made(self.db)
        self.sql = self.root / 'ask.sql'

    def query(self, text: str, *words) -> tuple:
        """Run DB_QUERY on the study's database. Returns (exit code, what it printed)."""
        self.sql.write_text(text, encoding='utf-8')
        return printed(db_query.main, [self.study.name, str(self.sql), *words], self.made)

    def test_a_query_answers_and_says_what_it_is_of_and_his_own_tables_are_kept(self):
        code, said = self.query('SELECT count(*) AS settings FROM combination;')
        self.assertEqual((code, '500' in said), (0, True), said)
        self.assertIn('a database of the study AV, average vectors; not a results database. INVENTED DRAWS, PURE CHANCE',
                      ' '.join(said.split()))
        self.assertNotIn('against this tree now', said)
        answer = self.root / 'answer.csv'
        self.assertEqual(self.query('SELECT cmb_key FROM combination ORDER BY cmb_id;', '--csv', str(answer))[0], 0)
        self.assertEqual(answer.read_text().split('\n')[1], '"1x35_DIST_X1_COMES_BACK"')
        self.assertEqual(self.query("CREATE TABLE my_notes (note TEXT); INSERT INTO my_notes VALUES ('kept');")[0], 0)
        self.assertIn('kept', self.query('SELECT * FROM my_notes;', '--readonly')[1])

    def test_memory_and_every_save_are_refused_before_anything_is_run(self):
        before = self.files()
        for words in (['--memory'], ['--memory', '--save'], ['--memory', '--save-as', str(self.root / 'new.sqlite')]):
            code, said = self.query('CREATE TABLE my_notes (note TEXT);', *words)
            self.assertEqual((code, 'To keep a copy, copy the file' in ' '.join(said.split())), (2, True), said)
        for kind in (['SCHEMA'], ['TABLE', 'run'], ['ALL'], ['MINE']):
            code, said = printed(db_save.main, [self.study.name, *kind], self.made)
            self.assertEqual((code, 'DB_SAVE saves results databases' in ' '.join(said.split())), (2, True), said)
        with contextlib.closing(db_session.connect(str(self.study), say=lambda line: None, tree_folder=self.made)) as database:
            with self.assertRaisesRegex(db_find.DatabaseRefused, 'copy the file'):
                db_session.save_as(database, self.root / 'new.sqlite')
            with self.assertRaises(db_find.DatabaseRefused):
                db_session.save(database)
        self.assertEqual(self.files(), before)
        self.assertFalse((self.root / 'new.sqlite').exists())

    def test_a_games_name_never_means_one_even_if_it_is_renamed_like_a_results_database(self):
        with contextlib.closing(db_session.connect('POWERBALL', say=lambda line: None, tree_folder=self.made)) as database:
            self.assertEqual((database.found.path, database.study), (self.path, False))
        self.study.rename(self.db / 'DB_POWERBALL_d1204_20991231_000000000.sqlite')
        with self.assertRaisesRegex(db_find.DatabaseRefused, 'is not a results database'):
            db_session.connect('POWERBALL', say=lambda line: None, tree_folder=self.made)

    def test_a_marked_file_without_its_run_row_is_refused(self):
        with contextlib.closing(sqlite3.connect(self.study)) as database:
            database.execute('DELETE FROM run')
            database.commit()
        with self.assertRaisesRegex(db_find.DatabaseRefused, 'its run table holds 0 rows'):
            db_session.connect(str(self.study), say=lambda line: None, tree_folder=self.made)


class TheForm(unittest.TestCase):

    def test_the_files_are_in_their_form_and_within_their_widths_and_the_page_asks_nothing_of_the_network(self):
        faults = file_form.faults_of_files(af.REPOSITORY_ROOT, list(NEW_FILES))
        self.assertEqual(faults, [], '\n' + file_form.describe(faults))
        for path in NEW_FILES:
            data = (af.REPOSITORY_ROOT / path).read_bytes()
            self.assertTrue(data.isascii(), path)
            limit = 140 if path.startswith('tests/') else 120
            if not path.endswith(('.md', '.csv')):
                lines = data.decode('ascii').split('\r\n')
                self.assertEqual([number for number, line in enumerate(lines, 1) if len(line) > limit], [], path)
        self.assertNotRegex((AV / 'av_page.txt').read_text(encoding='ascii'), r'https?://|src=|fetch\(|import ')

    def test_the_projects_list_carries_the_whole_folder_and_git_keeps_no_report(self):
        listed = db_lists.read_list(af.REPOSITORY_ROOT / 'DB', db_lists.PROJECT_LIST)
        self.assertTrue(listed.sound)
        self.assertEqual({name for name in listed.files if name.startswith('AV/')},
                         {name[3:] for name in NEW_FILES if name.startswith('DB/AV/')})
        ignored = (af.REPOSITORY_ROOT / '.gitignore').read_text(encoding='utf-8')
        self.assertIn('/DB/AV_REPORT_*.html\n/DB/AV_REPORT_*.txt\n', ignored)
        self.assertIn('*.sqlite\n', ignored)

    def test_the_launcher_is_the_other_launchers_but_for_its_place(self):
        body = '\n'.join(line for line in (AV / 'AV_RUN.bat').read_text(encoding='ascii').split('\n') if not line.startswith('rem '))
        other = '\n'.join(line for line in (af.REPOSITORY_ROOT / 'DB/DB_MOVIE.bat').read_text(encoding='ascii').split('\n')
                          if not line.startswith('rem '))
        for a, b in (('system\\db_movie.py', 'av_run.py'), ('in the folder above this launcher', 'two folders above this launcher'),
                     ('"%HERE%.."', '"%HERE%..\\.."'), ('DB_MOVIE.bat lies in the DB folder', 'AV_RUN.bat lies in DB\\AV'),
                     ('.exe two folders', '.exe two folders')):
            other = other.replace(a, b)
        self.assertEqual(body, other)


if __name__ == '__main__':
    unittest.main()
