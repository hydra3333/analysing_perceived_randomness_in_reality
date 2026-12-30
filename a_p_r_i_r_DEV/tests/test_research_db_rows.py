"""Tests of the reading of a game's stored science into the rows of its results database (R-052).

Each test makes an invented tree with the engine's own fixtures (invented draws, toy methods, both games), runs
the real research job in it without the updater, and reads it with db_rows. The rows are then put into a database
made from the game's own definition, with references enforced, and every check query is run on it: rows made by
the real code on invented records, never typed by hand (doc/Predictive_Randomness_R052_Model_And_Loader_Design_
v0_8.md, RAT-193, sections 7.1, 7.2 and 12). A file at fault is shown by planting the fault it must find. No real
tree or result is read.

Which of the project's own modules it uses
    db_rows, db_acceptance, db_checks, db_reference (DB/system/)
                                                     the reading under test; the acceptance it starts from; the
                                                     checks; the game's own rows
    research_fixtures (tests/)                       invented trees and the job run in them
    research.reader, research.variant_lists, research.method_flags, research.ov1_ledger
                                                     the files as the job writes them, to read and to alter
    file_form (deploy/)                              the checker of a file's form

What uses it
    The project's test suite.
"""
import json
import sqlite3
import sys
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
for _folder in ('src', 'src/methods', '.', 'DB/system', 'infrastructure/deploy', 'tests'):
    if str(REPOSITORY_ROOT / _folder) not in sys.path:
        sys.path.insert(0, str(REPOSITORY_ROOT / _folder))

import db_acceptance                                        # noqa: E402  (after the path lines above)
import db_checks                                            # noqa: E402
import db_reference                                         # noqa: E402
import db_rows                                              # noqa: E402
import file_form                                            # noqa: E402
import research_fixtures as fx                              # noqa: E402
from research import method_flags, ov1_ledger, reader      # noqa: E402
from research import variant_lists as lists                 # noqa: E402
from test_research_db_definitions import definition_text, text_of     # noqa: E402

GAME, OTHER = 'POWERBALL', 'OZLOTTO'
LAST = {GAME: fx.LAST_AT_START, OTHER: 1482}
A, B, C = 'E_901/TOY_A_V1', 'E_901/TOY_B_V1', 'E_901/TOY_C_V1'
DIGEST = 'a' * 64
# The order in which a database takes the rows: parents before children.
TABLES = ('results_version', 'draw', 'drawn_number', 'variant', 'variant_game', 'forecast', 'forecast_number',
          'ticket_number', 'scoring', 'ticket_result', 'method_draw_figure', 'ov1_series', 'ov1_lambda', 'ov1_line',
          'ov1_log', 'ov1_weight', 'ov1_member', 'ov1_computed_in', 'source_file')


def insert(database, table: str, rows: list) -> None:
    """Add rows to a table, naming their fields."""
    for row in rows:
        database.execute(f'INSERT INTO {table} ({", ".join(row)}) VALUES ({", ".join("?" * len(row))})',
                         list(row.values()))


def database_with(test, game: str, rows: dict):
    """A database of the game's definition, references enforced, holding the game's own rows (db_reference),
    the rows given, and an invented build row (the writer's, which is not built yet)."""
    database = sqlite3.connect(':memory:')
    test.addCleanup(database.close)
    database.executescript(definition_text(game))
    for table, found in db_reference.reference_rows(game).items():
        insert(database, table, found)
    for table in TABLES:
        insert(database, table, rows[table])
    insert(database, 'build', [{
        'bld_id': 1, 'bld_gam_id': game, 'bld_tree_role': 'DEV', 'bld_tree_root': 'invented', 'bld_pc': 'PC',
        'bld_last_drw_number': LAST[game], 'bld_rsv_version': 2, 'bld_results_sha256': DIGEST,
        'bld_science_identity_sha256': DIGEST, 'bld_report_inventory_state': 'ABSENT', 'bld_engine_fingerprint': 'e',
        'bld_reporting_fingerprint': 'r', 'bld_definition_version': 4, 'bld_loader_version': '1',
        'bld_stamp': '20261224_010203004', 'bld_sqlite_version': sqlite3.sqlite_version,
        'bld_database_fingerprint': DIGEST, 'bld_job_ending': 'invented'}])
    database.commit()
    return database


class ATreeOfBothGames(fx.JobCase):
    """One invented tree, worked by the real job for both games: three toy methods, one of which declines a draw."""

    def setUp(self):
        super().setUp()
        self.made = fx.make_tree(self.root / 'tree')
        for game in (GAME, OTHER):
            fx.write_results(self.made, game, LAST[game], version=2)
        fx.add_toy_variant(self.made, 'E_901', 'TOY_A_V1', minimum=3, behaviour={})
        fx.add_toy_variant(self.made, 'E_901', 'TOY_B_V1', minimum=4, behaviour={'reverse': True})
        fx.add_toy_variant(self.made, 'E_901', 'TOY_C_V1', minimum=3, behaviour={'rotate': 5, 'short_below': 5})
        fx.set_in_place(self.made, 'E_901', 'TOY_A_V1', LAST[GAME] - 4, GAME)
        code, said = fx.run_job(self.made, games=(GAME, OTHER))
        self.assertEqual(code, 0, said[-4:])

    def accepted(self, game: str):
        found = db_acceptance.accept(self.made, game, 'DEV')
        self.assertEqual(found.refusals, [])
        return found

    def list_of(self, game: str, name: str, which: int):
        """A variant's forecast list (0) or score list (1), as read."""
        path = lists.variant_list_paths(self.made, game, 'E_901', name)[which]
        return path, lists.read_list(path, (lists.FORECASTS_KIND, lists.SCORES_KIND)[which])

    def variant(self, game: str, identity: str):
        """A variant of the roster (the roster reads no list, so a list a test has altered does not matter)."""
        return next(v for v in db_acceptance.roster_of(self.made, game, 'DEV').included if v.identity == identity)


class TheRowsOfAFinishedTree(ATreeOfBothGames):

    def test_the_rows_go_into_the_games_own_database_and_trip_no_check_in_either_game(self):
        before = fx.files_under(self.made, folder='.', leave_out=())
        for game in (GAME, OTHER):
            rows = db_rows.science_rows(self.made, self.accepted(game))
            self.assertEqual(sorted(rows), sorted(TABLES), 'the tables this part of the loader makes')
            database = database_with(self, game, rows)
            checks = db_checks.read_checks(text_of(f'check_{game}.sql'))
            with self.subTest(game=game):
                self.assertEqual(database.execute('PRAGMA foreign_key_check').fetchall(), [])
                self.assertEqual([check.name for check in checks if db_checks.run_check(database, check).rows],
                                 ['every_draw_is_a_report_endpoint_with_its_three_kinds'],
                                 'the science\'s rows trip no check; the report endpoints are another module\'s rows')
                states = dict(database.execute('SELECT vtc_state, count(*) FROM v_target_coverage GROUP BY vtc_state'))
                self.assertEqual(sorted(states), ['FORECAST, pending: the draw has no result yet', 'FORECAST, scored',
                                                  'NO_FORECAST: INSUFFICIENT_HISTORY', 'not yet due'])
                self.assertGreater(database.execute('SELECT count(*) FROM ov1_line').fetchone()[0], 0)
        self.assertEqual(fx.files_under(self.made, folder='.', leave_out=()), before, 'reading changed a file')

    def test_a_missing_list_is_taken_for_not_due_only_beyond_the_pending_draw_and_where_the_job_recorded_none(self):
        variant, last = self.variant(GAME, A), LAST[GAME]
        paths = (self.made / 'forecasts.jsonl', self.made / 'scores.jsonl')
        none_yet = {'forecasts': None, 'scores': None, 'first_target': last + 2}
        listed = db_rows.not_due_yet(paths, variant, GAME, none_yet, last)
        self.assertEqual((listed.header['first_target'], listed.header['variant_fingerprint'], listed.lines),
                         (last + 2, variant.fingerprint, []))
        for entry in (None, {**none_yet, 'first_target': last + 1}, {**none_yet, 'forecasts': [10, DIGEST]},
                      {**none_yet, 'scores': [0, DIGEST]}):
            self.assertIsNone(db_rows.not_due_yet(paths, variant, GAME, entry, last), entry)
        for path in paths:                  # a file that is there, even an empty one, is evidence and not "no list"
            path.write_bytes(b'')
            self.assertIsNone(db_rows.not_due_yet(paths, variant, GAME, none_yet, last), path.name)
            path.unlink()
        self.assertIsNotNone(db_rows.not_due_yet(paths, variant, GAME, none_yet, last))
        accepted = self.accepted(GAME)
        for which in (0, 1):
            self.list_of(GAME, 'TOY_A_V1', which)[0].unlink()
        with self.assertRaises(db_rows.LoadRefused) as refused:
            db_rows.science_rows(self.made, accepted)
        self.assertIn(f'{A}: it is in the tree and supports this game', str(refused.exception))

    def test_the_draws_keep_their_published_order_within_each_kind_and_n_plus_1_is_pending(self):
        for game in (GAME, OTHER):
            results = reader.results_on_file(self.made, game)
            rows = db_rows.draw_rows(results)
            first = results.raw.decode('ascii').split('\n')[1].split(',')
            of_first = [row for row in rows['drawn_number'] if row['dnm_drw_number'] == results.first_draw]
            mains = [row['dnm_number'] for row in of_first if row['dnm_role'] == 'MAIN']
            rest = [(row['dnm_role'], row['dnm_drawn_order'], row['dnm_bar_id'], row['dnm_number'])
                    for row in of_first if row['dnm_role'] != 'MAIN']
            with self.subTest(game=game):
                self.assertEqual(mains, [int(text) for text in first[2:9]], 'as published, not sorted')
                if game == GAME:
                    self.assertEqual(rest, [('POWERBALL', 1, 'POWERBALL', int(first[9]))])
                else:
                    self.assertEqual(rest, [('SUPPLEMENTARY', order, 'MAIN', int(text))
                                            for order, text in enumerate(first[9:12], 1)])
                self.assertEqual(rows['draw'][-1], {'drw_number': LAST[game] + 1, 'drw_has_drawn_results': 0})
                self.assertEqual(len(rows['draw']), LAST[game] - results.first_draw + 2)
                self.assertFalse(any(row['dnm_drw_number'] > LAST[game] for row in rows['drawn_number']))

    def test_every_ledger_line_is_kept_as_found_and_only_the_last_is_the_latest(self):
        rows = db_rows.ledger_rows(self.made, GAME)['results_version']
        self.assertEqual([(row['rsv_version'], row['rsv_is_latest']) for row in rows], [(1, 0), (2, 1)])
        self.assertEqual(rows[-1]['rsv_last_drw_number'], LAST[GAME])
        self.assertEqual(rows[-1]['rsv_master_sha256'], reader.results_on_file(self.made, GAME).sha256)
        self.assertEqual(set(rows[0]), {'rsv_version', 'rsv_action', 'rsv_master_sha256', 'rsv_first_drw_number',
                                        'rsv_last_drw_number', 'rsv_draw_count', 'rsv_added_count',
                                        'rsv_added_first_drw_number', 'rsv_added_last_drw_number', 'rsv_is_latest'},
                         'the time, the file names, the tool and the note are not stored')

    def test_a_forecast_line_becomes_its_rows_and_a_declined_draw_has_its_reason_and_nothing_beneath(self):
        path, listed = self.list_of(GAME, 'TOY_C_V1', 0)
        rows = db_rows.forecast_rows(self.variant(GAME, C), GAME, listed, 'here')
        declined = [row for row in rows['forecast'] if row['fct_status'] == 'NO_FORECAST']
        self.assertEqual([(row['fct_drw_number'], row['fct_reason']) for row in declined],
                         [(1147, 'INSUFFICIENT_HISTORY'), (1148, 'INSUFFICIENT_HISTORY')])
        self.assertFalse(any(row['fnm_drw_number'] in (1147, 1148) for row in rows['forecast_number']))
        line = next(line for line in listed.lines if line['content']['target'] == LAST[GAME])
        record = line['content']['barrels']['MAIN']
        of_line = [row for row in rows['forecast_number']
                   if row['fnm_drw_number'] == LAST[GAME] and row['fnm_bar_id'] == 'MAIN']
        self.assertEqual([row['fnm_number'] for row in of_line], record['ranking'], 'in the order of the ranking')
        self.assertEqual([row['fnm_frozen_place'] for row in of_line], list(range(1, 36)))
        self.assertEqual({row['fnm_number']: row['fnm_forecast_score'] for row in of_line},
                         dict(zip(range(1, 36), record['scores'])), 'a score belongs to its number, in label order')
        worst = [row['tkn_number'] for row in rows['ticket_number'] if row['tkn_drw_number'] == LAST[GAME]
                 and row['tkn_bar_id'] == 'MAIN' and row['tkn_type'] == 'WORST']
        self.assertEqual(worst, record['worst'], 'WORST in its recorded order')
        forecast = next(row for row in rows['forecast'] if row['fct_drw_number'] == LAST[GAME])
        self.assertEqual((forecast['fct_content_digest'], forecast['fct_computed_pc'], forecast['fct_result_was_on_file'],
                          forecast['fct_seed'], forecast['fct_rerun_name']),
                         (line['content_digest'], line['envelope']['computed_in']['pc'], 1, None, None))
        pending = next(row for row in rows['forecast'] if row['fct_drw_number'] == LAST[GAME] + 1)
        self.assertEqual(pending['fct_result_was_on_file'], 0)

    def test_an_older_line_with_no_pc_is_kept_distinct_and_a_rerun_and_a_failure_detail_are_stored(self):
        path, _ = self.list_of(GAME, 'TOY_A_V1', 0)

        def older(line):
            del line['envelope']['computed_in']['pc']
            line['envelope']['rerun'] = 'invented rerun'
            line['envelope']['detail'] = 'invented detail'
        fx.alter_list_line(path, 0, older)
        rows = db_rows.forecast_rows(self.variant(GAME, A), GAME, lists.read_list(path, lists.FORECASTS_KIND), 'here')
        self.assertEqual((rows['forecast'][0]['fct_computed_pc'], rows['forecast'][0]['fct_rerun_name'],
                          rows['forecast'][0]['fct_failure_detail']), (None, 'invented rerun', 'invented detail'))
        self.assertIsNotNone(rows['forecast'][1]['fct_computed_pc'])

    def test_the_established_draw_is_read_where_it_is_known_and_is_empty_where_it_is_not(self):
        rows = db_rows.science_rows(self.made, self.accepted(GAME))
        of = {row['var_identity']: row for row in rows['variant']}
        self.assertEqual((of[A]['var_established_drw_number'], of[A]['var_counted_from_drw_number']),
                         (LAST[GAME] - 4, LAST[GAME] - 3))
        self.assertEqual(of[A]['var_in_place_fingerprint'], of[A]['var_fingerprint'])
        folder = fx.method_folder(self.made, 'E_901', 'TOY_B_V1')
        (folder / method_flags.IN_PLACE_NAME).write_bytes(b'not a flag file\r\n')
        self.assertEqual(db_rows.in_place(folder, GAME), (None, None), 'unreadable is "not known", not a fault')
        (folder / method_flags.IN_PLACE_NAME).unlink()
        self.assertEqual(db_rows.in_place(folder, GAME), (None, None))
        games = sorted((row['vgm_game'], row['vgm_minimum_earlier_draws']) for row in rows['variant_game']
                       if row['vgm_var_identity'] == B)
        self.assertEqual(games, [(OTHER, 4), (GAME, 4)], 'each game the declaration supports, whichever database')

    def test_the_method_figures_are_the_reviewed_codes_and_their_means_are_totals_over_the_count_drawn(self):
        rows = db_rows.science_rows(self.made, self.accepted(GAME))
        figures = rows['method_draw_figure']
        self.assertEqual(len(figures), 2 * len(rows['scoring']), 'one row for each scoring and barrel')
        for row in figures:
            picked = 7 if row['mdf_bar_id'] == 'MAIN' else 1
            self.assertEqual(row['mdf_mean_mid_rank'], row['mdf_mid_rank_total'] / picked)
            self.assertEqual(row['mdf_mean_frozen_place'], row['mdf_frozen_place_total'] / picked)
            self.assertEqual(float(db_rows.Fraction(row['mdf_mid_rank_fair_variance_FRACTION'])),
                             row['mdf_mid_rank_fair_variance'])
        self.assertTrue(any(row['mdf_mid_rank_total'] % 1 for row in figures), 'a tie gives a half: mid-ranks, not places')

    def test_both_series_are_kept_whole_and_exact_and_a_header_alone_is_a_series_with_no_line(self):
        rows = db_rows.series_rows(self.made, OTHER)
        self.assertEqual([row['ovs_id'] for row in rows['ov1_series']], ['EXPLORATORY', 'PREVAILING'])
        self.assertEqual(len(rows['ov1_lambda']), 12)
        stored = fx.ledger_lines(self.made, OTHER, 'exploratory')
        self.assertEqual(len([row for row in rows['ov1_line'] if row['ovl_ovs_id'] == 'EXPLORATORY']), len(stored))
        self.assertFalse(any(row['ovl_ovs_id'] == 'PREVAILING' for row in rows['ov1_line']), 'a header alone')
        last = stored[-1]['content']
        logs = [row['ovg_running_log_text'] for row in rows['ov1_log'] if row['ovg_drw_number'] == last['draw']]
        self.assertEqual(logs, last['running_logs'], 'the large whole numbers stay text, as supplied')
        line = next(row for row in rows['ov1_line'] if row['ovl_drw_number'] == last['draw'])
        self.assertEqual((line['ovl_z_text'], line['ovl_score_lower_bound_text'], line['ovl_variance_FRACTION']),
                         (last['z'], last['score_lower_bound'], f'{last["variance"][0]}/{last["variance"][1]}'))
        weights = [row['ovw_weight'] for row in rows['ov1_weight'] if row['ovw_drw_number'] == last['draw']]
        self.assertEqual(weights, last['weights'])
        members = [row['ovm_variant_identity'] for row in rows['ov1_member'] if row['ovm_drw_number'] == last['draw']]
        self.assertEqual(members, [member['variant'] for member in last['cohort']])

    def test_each_file_read_is_recorded_with_the_identity_the_science_identity_gives_it(self):
        found = self.accepted(GAME)
        rows = db_rows.science_rows(self.made, found)['source_file']
        kinds = [row['sfl_kind'] for row in rows]
        self.assertEqual(kinds, ['RESULTS', 'LEDGER'] + ['FORECASTS', 'SCORES'] * 3 + ['OV1', 'OV1'])
        entry = next(entry for entry in found.identity['methods'] if entry['identity'] == A)
        row = next(row for row in rows if row['sfl_kind'] == 'FORECASTS' and row['sfl_var_identity'] == A)
        self.assertEqual([row['sfl_size'], row['sfl_sha256']], entry['forecasts'])
        self.assertEqual(row['sfl_path'], 'results/research/POWERBALL/variants/E_901/TOY_A_V1/forecasts.jsonl')
        self.assertIsNone(next(row for row in rows if row['sfl_kind'] == 'LEDGER')['sfl_sha256'])


class AFileAtFaultStopsBeforeItsFirstRow(ATreeOfBothGames):

    def refused(self, words: str, call, *arguments) -> None:
        with self.assertRaises(db_rows.LoadRefused) as caught:
            call(*arguments)
        self.assertIn(words, str(caught.exception))

    def test_a_key_the_loader_does_not_know_stops_the_build_naming_the_line_and_the_key(self):
        variant = self.variant(GAME, A)
        cases = ((0, lambda line: line['content'].update(probability=[0.5]), 'line 2, content: it holds a key this '
                  'build does not know: probability'),
                 (0, lambda line: line['envelope'].update(weather='fine'), 'line 2, envelope: it holds a key this '
                  'build does not know: weather'),
                 (0, lambda line: line['content']['barrels']['MAIN'].update(note='x'), 'line 2, barrel MAIN: it holds'),
                 (0, lambda line: line['envelope']['computed_in'].update(user='x'), 'computed_in: it holds a key'),
                 (0, lambda line: line['envelope'].pop('results_version'), 'envelope: it lacks the key '
                  'results_version'),
                 (0, lambda line: line.update(extra=1), 'line 2: it holds a key this build does not know: extra'))
        for which, change, words in cases:
            path, _ = self.list_of(GAME, 'TOY_A_V1', which)
            kept = path.read_bytes()

            def altered(line, change=change):           # the digest is made to fit, so that the key is what is found
                change(line)
                line['content_digest'] = db_rows.forecast_engine.content_digest(line['content'])
            fx.alter_list_line(path, 0, altered)
            with self.subTest(words=words):
                self.refused(words, db_rows.forecast_rows, variant, GAME, lists.read_list(path, lists.FORECASTS_KIND),
                             'forecasts.jsonl')
            path.write_bytes(kept)
        path, _ = self.list_of(GAME, 'TOY_A_V1', 1)
        outcomes = {1147: {'MAIN': [1, 2, 3, 4, 5, 6, 7], 'POWERBALL': [1]}}
        fx.alter_list_line(path, 0, lambda line: line['content'].update(bonus=1))
        self.refused('scores.jsonl line 2, content: it holds a key this build does not know: bonus',
                     db_rows.score_rows, variant, GAME, lists.read_list(path, lists.SCORES_KIND), outcomes,
                     'scores.jsonl')

    def test_a_line_whose_content_is_not_what_its_digest_says_is_refused(self):
        path, _ = self.list_of(GAME, 'TOY_A_V1', 0)
        fx.alter_list_line(path, 3, lambda line: line['content']['barrels']['MAIN']['scores'].__setitem__(0, 99.0))
        self.refused('line 5: the digest stored beside the line\'s content is not the digest of that content',
                     db_rows.forecast_rows, self.variant(GAME, A), GAME, lists.read_list(path, lists.FORECASTS_KIND),
                     'forecasts.jsonl')
        found = db_acceptance.accept(self.made, GAME, 'DEV')
        self.assertFalse(found.accepted, 'the acceptance sees the changed file first')
        self.refused('its science was not accepted, so nothing of it is read', db_rows.science_rows, self.made, found)

    def test_a_barrel_that_is_not_the_games_or_a_ranking_that_is_not_every_number_once_is_refused(self):
        variant = self.variant(GAME, A)
        for change, words in ((lambda line: line['content']['barrels']['MAIN'].update(label_high=36),
                               'its range or its count selected is not that of the game\'s barrel'),
                              (lambda line: line['content']['barrels']['MAIN']['ranking'].__setitem__(0, 99),
                               'it does not hold one score and one place for every number'),
                              (lambda line: line['content'].update(permitted_view_digest='F' * 64),
                               'permitted_view_digest: "FFFF'),
                              (lambda line: line['envelope'].update(results_sha256='x' * 64), 'is not a SHA-256'),
                              (lambda line: line['content'].update(game=OTHER), 'of another game or method')):
            path, _ = self.list_of(GAME, 'TOY_A_V1', 0)
            kept = path.read_bytes()

            def altered(line, change=change):
                change(line)
                line['content_digest'] = db_rows.forecast_engine.content_digest(line['content'])
            fx.alter_list_line(path, 0, altered)
            with self.subTest(words=words):
                self.refused(words, db_rows.forecast_rows, variant, GAME, lists.read_list(path, lists.FORECASTS_KIND),
                             'forecasts.jsonl')
            path.write_bytes(kept)

    def test_a_score_whose_copy_of_the_draw_is_not_the_accepted_results_is_refused(self):
        found = self.accepted(GAME)
        path, _ = self.list_of(GAME, 'TOY_A_V1', 1)
        outcomes = {}
        for row in db_rows.draw_rows(found.records.results)['drawn_number']:
            outcomes.setdefault(row['dnm_drw_number'], {}).setdefault(row['dnm_role'], []).append(row['dnm_number'])
        for outcome in outcomes.values():
            outcome['MAIN'].sort()
        variant = self.variant(GAME, A)
        sound = db_rows.score_rows(variant, GAME, lists.read_list(path, lists.SCORES_KIND), outcomes, 'scores.jsonl')
        self.assertEqual(len(sound['ticket_result']), 2 * len(sound['scoring']))
        self.assertTrue(all(row['tkr_supplementary_matches'] is None for row in sound['ticket_result']))
        fx.alter_list_line(path, 1, lambda line: line['content']['drawn']['POWERBALL'].__setitem__(0, 99))
        self.refused('line 3: the numbers drawn that the score records for draw 1148 are not those of the accepted '
                     'results', db_rows.score_rows, variant, GAME, lists.read_list(path, lists.SCORES_KIND), outcomes,
                     'scores.jsonl')
        self.assertEqual(db_rows.score_rows(variant, GAME, None, outcomes, 'x'), {'scoring': [], 'ticket_result': []})

    def test_results_and_a_ledger_that_cannot_be_stored_as_they_are_are_refused(self):
        results = reader.results_on_file(self.made, GAME)
        lines = results.raw.split(b'\n')
        swapped = b'\n'.join(lines[:2] + [lines[3], lines[2]] + lines[4:])
        for raw, words in ((swapped, 'line 3: draw 1146 stands where draw 1145 is due'),
                           (results.raw.replace(b'Draw_Number', b'Draw'), 'its first line is not the heading'),
                           (b'\n'.join(lines[:3]) + b'\n', 'its last draw is not draw')):
            planted = reader.ResultsOnFile(GAME, raw, results.sha256, results.first_draw, results.last_draw, 2)
            with self.subTest(words=words):
                self.refused(words, db_rows.draw_rows, planted)
        path = reader.results_paths(self.made, GAME)[1]
        whole = path.read_bytes()
        last = whole.rstrip(b'\r\n').split(b'\r\n')[-1]
        path.write_bytes(whole + last + b'\r\n')
        self.refused('line 4: version 2 is given twice', db_rows.ledger_rows, self.made, GAME)
        fields = last.split(b',')
        for planted in (b'A' * 64, b'g' * 64, b'a' * 63, b''):
            line = list(fields)
            line[0], line[reader.LEDGER_COLUMNS.index('master_sha256')] = b'3', planted
            path.write_bytes(whole + b','.join(line) + b'\r\n')
            self.refused('line 4, master_sha256: "', db_rows.ledger_rows, self.made, GAME)
        path.write_bytes(whole + b'3,only,three\r\n')
        self.refused('line 4: it has 3 fields where 17 are due', db_rows.ledger_rows, self.made, GAME)

    def test_a_series_that_is_missing_or_whose_line_is_not_whole_is_refused(self):
        path = ov1_ledger.ledger_path(self.made, OTHER, ov1_ledger.EXPLORATORY_LEDGER)
        kept = path.read_bytes()
        for change, words in ((lambda line: line['content']['log_factors'].pop(), 'it does not hold six log entries'),
                              (lambda line: line['content']['weights'].pop(), 'one weight for each number'),
                              (lambda line: line['content'].update(mood='x'), 'content: it holds a key this build'),
                              (lambda line: line['content']['cohort'][0].update(rank=1), 'cohort: it holds a key'),
                              (lambda line: line['audit'].pop('computed_in'), 'audit: it lacks the key computed_in')):
            fx.alter_list_line(path, 0, change)
            with self.subTest(words=words):
                self.refused(words, db_rows.series_rows, self.made, OTHER)
            path.write_bytes(kept)
        header = json.loads(kept.split(b'\r\n')[0])
        path.write_bytes(lists.record_bytes(dict(header, game=GAME)))
        self.refused('the header is of another game', db_rows.series_rows, self.made, OTHER)
        path.unlink()
        self.refused('the series file is missing or holds no complete line', db_rows.series_rows, self.made, OTHER)


class TheFilesOwnForm(fx.JobCase):

    def test_the_module_and_these_tests_are_in_their_form_and_the_module_writes_nothing(self):
        paths = ['DB/system/db_rows.py', 'tests/test_research_db_rows.py']
        faults = file_form.faults_of_files(REPOSITORY_ROOT, paths)
        self.assertEqual(faults, [], '\n' + file_form.describe(faults))
        source = (REPOSITORY_ROOT / paths[0]).read_bytes().decode('utf-8')
        self.assertEqual(file_form.text_without_a_named_encoding(source), [])
        self.assertFalse('open(' in source or '.write' in source or 'unlink' in source or 'mkdir' in source,
                         'it changes nothing in the tree')
        for path in paths:
            limit = 140 if path.startswith('tests/') else 120
            lines = (REPOSITORY_ROOT / path).read_bytes().decode('utf-8').split('\r\n')
            self.assertEqual([number for number, line in enumerate(lines, 1) if len(line) > limit], [], path)
