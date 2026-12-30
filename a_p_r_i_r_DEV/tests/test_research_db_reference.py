"""Tests of a game's own rows in its results database (R-052): its definition, the fair reference, the registry.

The rows are made for both games and put into a database of the game's own definition, with references enforced.
Each chance is held to be the reviewed laws' exact fraction, kept twice; the registry's rows are held against the
definition's wide tables, so that a measure the reports have is a measure the database can hold
(doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md, RAT-193, section 7.1 step 6; the coverage paper
v0.5, section 2.1). No tree and no stored result is read.

Which of the project's own modules it uses
    db_reference, db_report_fields (DB/system/)   the rows under test; the rule for the wide tables' fields
    reporting.fair_laws, reporting.measures       the laws and the registry the rows must agree with
    file_form (deploy/)                           the project's checker of a file's form
    test_research_db_definitions (tests/)         the definition's text

What uses it
    The project's test suite.
"""
import re
import sqlite3
import sys
import unittest
from fractions import Fraction
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
for _folder in ('src', 'src/methods', '.', 'DB/system', 'infrastructure/deploy', 'tests'):
    if str(REPOSITORY_ROOT / _folder) not in sys.path:
        sys.path.insert(0, str(REPOSITORY_ROOT / _folder))

import db_reference                                         # noqa: E402  (after the path lines above)
import db_report_fields as fields                           # noqa: E402
import file_form                                            # noqa: E402
from reporting import fair_laws, measures                   # noqa: E402
from test_research_db_definitions import GAMES, definition_text       # noqa: E402

# What each game's rows must say that can be known without the code under test (the games' own rules).
KNOWN = {'POWERBALL': {'first': 1144, 'supplementaries': 0, 'barrels': {'MAIN': (1, 35, 7, '7/5', 18.0),
                                                                        'POWERBALL': (1, 20, 1, '1/20', 10.5)},
                       'divisions': 9, 'events': 14},
         'OZLOTTO': {'first': 1474, 'supplementaries': 3, 'barrels': {'MAIN': (1, 47, 7, '49/47', 24.0)},
                     'divisions': 7, 'events': 11}}
EXACT_FORM = re.compile(r'[1-9][0-9]*/[1-9][0-9]*')


def database_of(test, game: str, rows: dict):
    """A database of the game's definition, references enforced, holding the rows given."""
    database = sqlite3.connect(':memory:')
    test.addCleanup(database.close)
    database.executescript(definition_text(game))
    for table, found in rows.items():
        for row in found:
            database.execute(f'INSERT INTO {table} ({", ".join(row)}) VALUES ({", ".join("?" * len(row))})',
                             list(row.values()))
    return database


class TheGamesOwnRows(unittest.TestCase):

    def test_the_rows_go_into_each_games_database_and_say_what_the_games_rules_say(self):
        for game in GAMES:
            rows, known = db_reference.reference_rows(game), KNOWN[game]
            database = database_of(self, game, rows)
            with self.subTest(game=game):
                self.assertEqual(database.execute('PRAGMA foreign_key_check').fetchall(), [])
                self.assertEqual(list(rows), ['game', 'barrel', 'main_hit_chance', 'division', 'measure', 'sort', 'event'])
                game_row = rows['game'][0]
                self.assertEqual((game_row['gam_id'], game_row['gam_first_drw_number'],
                                  game_row['gam_supplementary_count']), (game, known['first'], known['supplementaries']))
                found = {row['bar_id']: (row['bar_low'], row['bar_high'], row['bar_drawn_count'],
                                         row['bar_fair_hits_a_draw_FRACTION'], row['bar_fair_mean_rank'])
                         for row in rows['barrel']}
                self.assertEqual(found, known['barrels'])
                self.assertEqual((len(rows['division']), len(rows['event']), len(rows['main_hit_chance'])),
                                 (known['divisions'], known['events'], 8))
                self.assertFalse([name for found in rows.values() for row in found for name in row
                                  if re.search(r'date|time|holdout|page|filter', name)], 'a barred thing is stored')

    def test_every_chance_is_kept_twice_the_number_and_the_exact_fraction_and_the_fractions_add_up(self):
        for game in GAMES:
            rows = db_reference.reference_rows(game)
            pairs = [(row[name[:-len('_FRACTION')]], row[name], name) for found in rows.values() for row in found
                     for name in row if name.endswith('_FRACTION')]
            with self.subTest(game=game):
                self.assertGreater(len(pairs), 30)
                for number, text, name in pairs:
                    self.assertRegex(text, EXACT_FORM, name)
                    self.assertIsNotNone(EXACT_FORM.fullmatch(text), name)
                    self.assertEqual(float(Fraction(text)), number, name)
                main = [Fraction(row['mhc_fair_chance_FRACTION']) for row in rows['main_hit_chance']]
                self.assertEqual(sum(main), 1, 'the chances of 0 to 7 main hits are all there is')
                self.assertEqual(sum(hits * chance for hits, chance in enumerate(main)),
                                 Fraction(rows['barrel'][0]['bar_fair_hits_a_draw_FRACTION']))
                divisions = sum(Fraction(row['dvn_fair_chance_FRACTION']) for row in rows['division'])
                self.assertEqual(divisions, Fraction(rows['game'][0]['gam_fair_any_prize_FRACTION']))
                for row in rows['barrel']:
                    whole = sum(Fraction(row[f'bar_fair_{name}_FRACTION']) for name in ('top_wins', 'worst_wins', 'tie'))
                    self.assertEqual(whole, 1, f'{row["bar_id"]}: TOP wins, WORST wins or a tie')
                    self.assertEqual(row['bar_fair_top_wins_FRACTION'], row['bar_fair_worst_wins_FRACTION'])
                any_prize = next(row for row in rows['event'] if row['evt_id'] == 'MR16.ANYDIV')
                self.assertEqual(any_prize['evt_fair_rate_FRACTION'], rows['game'][0]['gam_fair_any_prize_FRACTION'])
                rate = {row['evt_id']: Fraction(row['evt_fair_rate_FRACTION']) for row in rows['event']}
                for row in rows['division']:                   # an event's fair rate is its own kind of success's
                    letter = 'P' if game == 'POWERBALL' else 'O'
                    self.assertEqual(rate[f'MR16.{letter}D{row["dvn_number"]}'],
                                     Fraction(row['dvn_fair_chance_FRACTION']))
                for least in (2, 3, 4):
                    self.assertEqual(rate[f'MR16.M{least}'], sum(main[least:]), f'at least {least} main hits')
                if game == 'POWERBALL':
                    self.assertEqual(rate['MR16.PB'], Fraction(rows['barrel'][1]['bar_fair_hits_a_draw_FRACTION']))
                self.assertEqual(len(rate), 1 + len(rows['division']) + 3 + (game == 'POWERBALL'))
                bits = [row['dvn_fair_bits'] for row in rows['division']]
                self.assertEqual(bits, sorted(bits, reverse=True), 'a rarer division is more bits of surprise')

    def test_the_registry_is_the_reports_own_and_fits_the_wide_tables_of_the_definition(self):
        for game in GAMES:
            rows, laws = db_reference.reference_rows(game), fair_laws.laws_of_game(game)
            database = database_of(self, game, rows)
            wide = {table: {row[1] for row in database.execute(f'PRAGMA table_info({table})')}
                    for table in ('track_result', 'method_result')}
            of_level = {level: [row for row in rows['measure'] if row['mea_level'] == level]
                        for level in ('TRACK', 'METHOD')}
            with self.subTest(game=game):
                self.assertEqual([row['mea_id'] for row in of_level['TRACK']],
                                 [measure.identity for measure in measures.measures_of(laws)])
                self.assertEqual([row['mea_id'] for row in of_level['TRACK'] if row['mea_is_tested']],
                                 fields.track_measures(laws))
                self.assertEqual([row['mea_id'] for row in of_level['METHOD']], fields.method_measures(laws))
                for row in of_level['TRACK']:
                    if row['mea_is_tested']:
                        self.assertIn(f'trk_{row["mea_field_stem"]}_observed', wide['track_result'], row['mea_id'])
                    self.assertEqual(row['mea_is_approximate'], 0, 'a track has no approximate measure')
                for row in of_level['METHOD']:
                    self.assertIn(f'mth_{row["mea_field_stem"]}_observed_a_draw', wide['method_result'], row['mea_id'])
                self.assertEqual(sorted(row['mea_id'] for row in of_level['METHOD'] if row['mea_is_approximate']),
                                 sorted(identity for identity in fields.method_measures(laws)
                                        if identity.rsplit('.', 1)[0] in ('MR5', 'MR10', 'MR10.BOTTOM')))
                self.assertEqual([row['srt_id'] for row in rows['sort']],
                                 fields.track_sorts(laws) + fields.method_sorts(laws))
                levels = {row['mea_id']: row['mea_level'] for row in rows['measure']}
                for row in rows['sort']:
                    acronym = 'trk' if levels[row['srt_mea_id']] == 'TRACK' else 'mth'
                    table = 'track_result' if acronym == 'trk' else 'method_result'
                    self.assertIn(f'{acronym}_RANKING_{row["srt_field_stem"]}', wide[table], row['srt_id'])
                own = [row['evt_id'] for row in rows['event'] if row['evt_same_test_as_mea_id'] == row['evt_id']]
                self.assertEqual(own, ['MR16.M2', 'MR16.M3', 'MR16.M4'], 'the events that are tests of their own')

    def test_the_view_of_one_in_odds_reads_every_fair_chance(self):
        for game in GAMES:
            database = database_of(self, game, db_reference.reference_rows(game))
            names = [row[1] for row in database.execute('PRAGMA table_info(v_fair_one_in)')]
            found = database.execute(f'SELECT {", ".join(names)} FROM v_fair_one_in').fetchall()
            self.assertEqual(len(found), 1 + KNOWN[game]['divisions'] + 8 + KNOWN[game]['events'], game)
            for row in found:
                self.assertAlmostEqual(row[-1] * row[2], 1.0, places=12)

    def test_a_planted_fraction_that_is_not_exact_would_be_seen(self):
        self.assertIsNone(EXACT_FORM.fullmatch('0.05'))
        self.assertIsNone(EXACT_FORM.fullmatch('1/020'))
        self.assertEqual(db_reference.exact(Fraction(2, 40)), '1/20')


class TheFilesOwnForm(unittest.TestCase):

    def test_the_module_and_these_tests_are_in_their_form_and_the_module_reads_no_file(self):
        paths = ['DB/system/db_reference.py', 'tests/test_research_db_reference.py']
        faults = file_form.faults_of_files(REPOSITORY_ROOT, paths)
        self.assertEqual(faults, [], '\n' + file_form.describe(faults))
        source = (REPOSITORY_ROOT / paths[0]).read_bytes().decode('utf-8')
        self.assertFalse('open(' in source or 'read_bytes' in source or '.write' in source,
                         'it reads the reviewed code and the game\'s definition through them, and no file itself')
        for path in paths:
            limit = 140 if path.startswith('tests/') else 120
            lines = (REPOSITORY_ROOT / path).read_bytes().decode('utf-8').split('\r\n')
            self.assertEqual([number for number, line in enumerate(lines, 1) if len(line) > limit], [], path)


if __name__ == '__main__':
    unittest.main()
