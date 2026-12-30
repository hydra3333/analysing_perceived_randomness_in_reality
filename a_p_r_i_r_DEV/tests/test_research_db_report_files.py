"""Tests of a ranking CSV read whole and checked before a row of it is loaded into a results database (R-052).

An invented tree is worked by the real research job and the real reports job (ALL), so the files under test are the
reporting part's own. Each of the seven checks of doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md
(RAT-193) section 7.2A is then shown a file altered in the one way it must catch; the loader's own count of the
stored science is held against the reviewed track table's; and the owner's rule is shown to keep exactly the rows
of included variants, with the file's own counts stored as reported.

Which of the project's own modules it uses
    db_report_files, db_report_state, db_acceptance, db_rows, db_report_fields (DB/system/)   the code under test
    reporting.track_table, reporting.report_job, reporting.printouts, reporting.hit_rates   the reviewed table; the
                                          reports job; where the files lie
    file_form (deploy/)                   the project's checker of a file's form
    research_fixtures (tests/)            invented trees and the real job run in them

What uses it
    The project's test suite.
"""
import contextlib
import csv
import io
import sqlite3
import sys
import unittest
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
for _folder in ('src', 'src/methods', '.', 'DB/system', 'infrastructure/deploy', 'tests'):
    if str(REPOSITORY_ROOT / _folder) not in sys.path:
        sys.path.insert(0, str(REPOSITORY_ROOT / _folder))

import db_acceptance                                        # noqa: E402  (after the path lines above)
import db_report_fields as fields                          # noqa: E402
import db_report_files as files                             # noqa: E402
import db_report_state                                      # noqa: E402
import db_rows                                              # noqa: E402
import file_form                                            # noqa: E402
import research_fixtures as fx                              # noqa: E402
from db_report_fields import HIT_RATES, KINDS, METHODS, TRACKS         # noqa: E402
from reporting import fair_laws, hit_rates, printouts, report_job      # noqa: E402
from reporting.track_table import TrackTable                # noqa: E402
from test_research_db_definitions import definition_text    # noqa: E402

GAME = fx.GAME
LAST = fx.LAST_AT_START
A, B, C = 'E_901/TOY_A_V1', 'E_901/TOY_B_V1', 'E_901/TOY_C_V1'
FIRST_SCORED = 1147                     # TOY_A's and TOY_C's first target; TOY_C has no forecast there
DIVISIONS = 9


class TheFiles(fx.JobCase):
    """A tree of three toy methods with every ranking report made: TOY_C makes no forecast at its first target."""

    def setUp(self):
        super().setUp()
        self.made = self.tree(variants=())
        fx.add_toy_variant(self.made, 'E_901', 'TOY_A_V1', games=(GAME,), minimum=3, behaviour={})
        fx.add_toy_variant(self.made, 'E_901', 'TOY_B_V1', games=(GAME,), minimum=5, behaviour={'reverse': True})
        fx.add_toy_variant(self.made, 'E_901', 'TOY_C_V1', games=(GAME,), minimum=3,
                           behaviour={'fail_at': [FIRST_SCORED], 'rotate': 3})
        code, said = fx.run_job(self.made)
        self.assertEqual(code, 0, said[-3:])
        with fx.ImportPath(self.made), contextlib.redirect_stdout(io.StringIO()):
            report_job.run_reports(self.made, (GAME,), report_job.Request(mode=report_job.ALL),
                                   now=lambda: fx.FIXED_TIME, say=lambda line: None)
        self.folder = printouts.reports_root(self.made, GAME)
        self.accepted = db_acceptance.accept(self.made, GAME, 'DEV')
        self.assertEqual(self.accepted.refusals, [])
        self.included = {variant.identity for variant in self.accepted.roster.included}
        self.tally = files.Tally(DIVISIONS)
        for part in db_rows.science_parts(self.made, self.accepted):
            self.tally.add_part(part)

    def path(self, kind: str, draw: int = LAST) -> Path:
        return self.folder / db_report_state.NAME_OF[kind](GAME, draw)

    def population(self, draw: int) -> list:
        return [state.variant.identity for state in self.accepted.records.workable if state.first_target <= draw]

    def examine(self, kind: str, draw: int = LAST, included=None, omitted=frozenset()):
        tally = files.Tally(DIVISIONS)
        tally.first_target, tally.on_file, tally.results = (self.tally.first_target, self.tally.on_file,
                                                            self.tally.results)
        return files.examine(self.path(kind, draw), kind, GAME, draw, self.population(draw), tally.through(draw),
                             self.included if included is None else included, set(omitted))

    def change(self, kind: str, alter, draw: int = LAST) -> None:
        """Rewrite a CSV with its table altered: alter is called with the list of rows, the headings first."""
        path = self.path(kind, draw)
        table = list(csv.reader(io.StringIO(path.read_bytes().decode('utf-8'), newline='')))
        alter(table)
        out = io.StringIO()
        csv.writer(out, lineterminator='\r\n').writerows(table)
        path.write_bytes(out.getvalue().encode('utf-8'))

    def set_cell(self, kind: str, heading: str, value: str, line: int = 1, draw: int = LAST) -> None:
        self.change(kind, lambda table: table[line].__setitem__(table[0].index(heading), value), draw)

    def refused(self, words: str, kind: str, draw: int = LAST, **options) -> None:
        with self.assertRaises(files.FileFault) as fault:
            self.examine(kind, draw, **options)
        self.assertIn(words, str(fault.exception))

    def test_the_reporting_parts_own_files_pass_and_give_their_rows_field_by_field(self):
        for draw in (FIRST_SCORED, LAST - 3, LAST):
            population = len(self.population(draw))
            for kind, counts in ((TRACKS, {'track_ranking': 1, 'track_result': population * 2}),
                                 (METHODS, {'method_ranking': 1, 'method_result': population}),
                                 (HIT_RATES, {'hit_rate': population * 2 * 14})):
                rows, role = self.examine(kind, draw)
                with self.subTest(draw=draw, kind=kind):
                    self.assertEqual({table: len(found) for table, found in rows.items()}, counts)
                    self.assertEqual(role, 'DEV')
        rows, _ = self.examine(TRACKS)
        facts = rows['track_ranking'][0]
        self.assertEqual((facts['trr_drw_number'], facts['trr_tracks'], facts['trr_tree_root'],
                          facts['trr_results_not_current_from']), (LAST, 6, str(self.made), None))
        self.assertIsInstance(facts['trr_yardstick_list_one_end'], float)
        table = list(csv.reader(io.StringIO(self.path(TRACKS).read_bytes().decode('utf-8'), newline='')))
        cells = dict(zip(table[0], table[1]))
        first = rows['track_result'][0]
        self.assertEqual((first['trk_drw_number'], first['trk_var_identity'], first['trk_type']), (LAST, A, 'TOP'))
        self.assertEqual((first['trk_scored'], first['trk_low_n'], first['trk_grid_tag']),
                         (int(cells['scored']), 1, 'grid as declared'))
        self.assertEqual(first['trk_main_luck'], float(cells['main_luck']), 'the report\'s own number, to the bit')
        self.assertEqual(first['trk_MR7_MAIN_observed'], float(cells['MR7.MAIN.observed']))
        self.assertIsInstance(first['trk_RANKING_MR7_MAIN_Z'], int)
        self.assertIsNone(first['trk_missing_reasons'], 'a "-" is an empty field')
        self.assertNotIn('trk_retired_from', first)
        self.assertNotIn('trk_foreign_lists_ignored', first)
        method = self.examine(METHODS)[0]
        self.assertEqual((method['method_ranking'][0]['mtr_methods'], method['method_result'][0]['mth_var_identity']),
                         (3, A))

    def test_the_hit_rate_files_two_kinds_of_empty_are_told_apart(self):
        early = self.examine(HIT_RATES, FIRST_SCORED)[0]['hit_rate']
        unscored = [row for row in early if row['hit_var_identity'] == C]
        self.assertEqual(len(unscored), 28)
        self.assertEqual({(row['hit_scored'], row['hit_successes'], row['hit_fair_rate'],
                           row['hit_k_3_is_attainable'], row['hit_k_3']) for row in unscored},
                         {(0, None, None, None, None)}, 'an unscored track: every figure empty')
        scored = [row for row in early if row['hit_var_identity'] == A]
        self.assertEqual({row['hit_scored'] for row in scored}, {1})
        beyond = [row for row in scored if row['hit_k_3_is_attainable'] == 0]
        self.assertGreater(len(beyond), 0, 'at one draw some event cannot reach 3 sigma')
        self.assertEqual({(row['hit_k_3'], row['hit_needed_rate'], row['hit_power_2x']) for row in beyond},
                         {(None, None, None)})
        self.assertTrue(all(row['hit_fair_rate'] is not None for row in scored))
        late = [row for row in self.examine(HIT_RATES)[0]['hit_rate'] if row['hit_k_3_is_attainable'] == 1]
        self.assertGreater(len(late), 0)
        self.assertTrue(all(type(row['hit_k_3']) is int and type(row['hit_power_2x']) is float for row in late))

    def test_the_loaders_own_count_is_the_reviewed_track_tables_at_every_draw(self):
        table = TrackTable(self.accepted.records)
        for draw in table.scored_draws():
            counted = self.tally.through(draw)
            rows = table.through(draw)
            self.assertEqual(sorted(counted), sorted({row.identity for row in rows}), draw)
            for row in rows:
                mine = counted[row.identity]
                with self.subTest(draw=draw, track=(row.identity, row.readout)):
                    self.assertEqual((mine.expected, mine.scored, mine.first, mine.last, mine.before, mine.after),
                                     (row.expected_count, row.scored_count, row.first_scored_draw,
                                      row.last_scored_draw, row.made_before_count, row.made_after_count))
                    self.assertEqual((mine.hits[row.readout], mine.wins[row.readout]),
                                     ([row.main_hits, row.powerball_hits], list(row.division_wins)))
        with self.assertRaises(ValueError):
            self.tally.through(FIRST_SCORED)
        self.assertEqual(self.tally.through(LAST)[C].expected, LAST - FIRST_SCORED + 1)
        self.assertEqual(self.tally.through(LAST)[C].scored, LAST - FIRST_SCORED, 'its first target has no forecast')

    def test_check_1_the_headings_are_exactly_the_set_expected_and_every_row_as_wide(self):
        for words, alter in (
                ('missing (1: scored)', lambda table: [row.pop(at) for at in [table[0].index('scored')]
                                                       for row in table]),
                ('not known (1: a_new_column)', lambda table: [row.append('a_new_column' if row is table[0] else '1')
                                                               for row in table]),
                ('its headings are not the set expected for this game and kind: a heading is there twice',
                 lambda table: [row.append('scored' if row is table[0] else '1') for row in table]),
                ('line 3 has', lambda table: table[2].append('1')),
                ('holds no row beneath its headings', lambda table: table.__delitem__(slice(1, None)))):
            kept = self.path(TRACKS).read_bytes()
            self.change(TRACKS, alter)
            with self.subTest(words=words):
                self.refused(words, TRACKS)
            self.path(TRACKS).write_bytes(kept)
        self.path(METHODS).write_bytes(b'\xff\xfe\x00')
        self.refused('cannot be read as a CSV', METHODS)
        self.path(METHODS).unlink()
        self.refused('cannot be read as a CSV', METHODS)
        self.assertEqual(self.examine(TRACKS)[1], 'DEV', 'the order of the columns is not part of the check')
        self.change(TRACKS, lambda table: [row.reverse() for row in table])
        self.assertEqual(len(self.examine(TRACKS)[0]['track_result']), 6)

    def test_check_2_every_row_is_of_this_game_and_draw_and_no_key_is_there_twice(self):
        for heading, value, words in (('game', 'OZLOTTO', 'is of another game or draw'),
                                      ('draw', str(LAST - 1), 'is of another game or draw'),
                                      ('readout', 'WORST', 'a key is there twice')):
            kept = self.path(TRACKS).read_bytes()
            self.set_cell(TRACKS, heading, value)
            with self.subTest(heading=heading):
                self.refused(words, TRACKS)
            self.path(TRACKS).write_bytes(kept)

    def test_check_3_the_keys_are_exactly_those_the_reporting_part_makes_for_the_draw(self):
        kept = self.path(METHODS).read_bytes()
        self.change(METHODS, lambda table: table.pop())
        self.refused(f'missing (1: {C})', METHODS)
        self.path(METHODS).write_bytes(kept)
        self.change(METHODS, lambda table: table.append(['E_901/TOY_X_V1' if heading == 'line' else cell
                                                         for heading, cell in zip(table[0], table[1])]))
        self.refused('its rows are not those the reporting part makes for this draw: not expected (1: E_901/TOY_X_V1)',
                     METHODS)
        self.change(HIT_RATES, lambda table: table.pop())
        self.refused('its rows are not those the reporting part makes for this draw: missing (1: ', HIT_RATES)
        early = FIRST_SCORED
        self.assertNotIn(B, self.population(early), 'a method not yet due has no row')
        self.assertEqual(len(self.examine(TRACKS, early)[0]['track_result']), 4)

    def test_check_4_a_fact_of_the_file_is_the_same_on_every_row_and_its_count_is_its_rows(self):
        for kind, heading, value, line, words in (
                (TRACKS, 'tracks_with_scores', '99', 2, '"tracks_with_scores" is a fact of the file'),
                (TRACKS, 'tree_role', 'QA', 3, '"tree_role" is a fact of the file'),
                (TRACKS, 'foreign_lists_ignored', 'another', 1, '"foreign_lists_ignored" is a fact of the file'),
                (METHODS, 'yardstick_list_one_end', '2.5', 1, '"yardstick_list_one_end" is a fact of the file'),
                (HIT_RATES, 'event_title', 'another title', 5, 'the title or the measure of'),
                (HIT_RATES, 'same_test_as', 'MR7.PB', 1, 'the title or the measure of')):
            kept = self.path(kind).read_bytes()
            self.set_cell(kind, heading, value, line)
            with self.subTest(heading=heading):
                self.refused(words, kind)
            self.path(kind).write_bytes(kept)
        self.change(TRACKS, lambda table: [row.__setitem__(table[0].index('tracks'), '7') for row in table[1:]])
        self.refused('its "tracks" says 7 and it has 6 rows', TRACKS)
        self.change(METHODS, lambda table: [row.__setitem__(table[0].index('methods'), '2') for row in table[1:]])
        self.refused('its "methods" says 2 and it has 3 rows', METHODS)

    def test_checks_5_and_6_every_value_has_its_columns_form_and_every_rank_its_population(self):
        for kind, heading, value, words in (
                (TRACKS, 'MR7.MAIN.Z.rank', '0', 'is not between 1 and its population of 6'),
                (TRACKS, 'MR7.MAIN.Z.rank', '7', 'is not between 1 and its population of 6'),
                (METHODS, 'MR5.MAIN.Z.rank', '4', 'is not between 1 and its population of 3'),
                (HIT_RATES, 'interval_low.rank', '7', 'is not between 1 and its population of 6'),
                (TRACKS, 'scored', 'twelve', 'which is not of its column\'s form'),
                (TRACKS, 'scored', '12.0', 'which is not of its column\'s form'),
                (TRACKS, 'low_n', 'maybe', 'which is not of its column\'s form'),
                (TRACKS, 'main_luck', '1,5', 'which is not of its column\'s form'),
                (TRACKS, 'main_luck', 'nan', 'which is not of its column\'s form'),
                (TRACKS, 'grid_tag', '', 'which is not of its column\'s form'),
                (TRACKS, 'scored', '-', 'is "-", which the reporting part never writes there'),
                (METHODS, 'grid_tag', '-', 'is "-", which the reporting part never writes there'),
                (HIT_RATES, 'needed_rate', hit_rates.NOT_ATTAINABLE, 'in some of the five cells'),
                (HIT_RATES, 'fair_rate', '-', 'a scored track has "-" where a figure is due')):
            kept = self.path(kind).read_bytes()
            self.set_cell(kind, heading, value, line=1)
            with self.subTest(heading=heading, value=value):
                self.refused(words, kind)
            self.path(kind).write_bytes(kept)
        self.set_cell(TRACKS, 'MR7.MAIN.Z_high', 'inf')
        self.set_cell(TRACKS, 'MR7.MAIN.Z_low', '-inf')
        self.set_cell(TRACKS, 'MR7.MAIN.P_up_low', '1e-300')
        row = self.examine(TRACKS)[0]['track_result'][0]
        self.assertEqual((row['trk_MR7_MAIN_Z_high'], row['trk_MR7_MAIN_Z_low'], row['trk_MR7_MAIN_P_up_low']),
                         (float('inf'), float('-inf'), 1e-300))
        unscored_line = 1 + 2 * 14 * 1 + 1          # TOY_C's first row at its first target: after TOY_A's 28
        self.set_cell(HIT_RATES, 'rate', '0.5', line=unscored_line, draw=FIRST_SCORED)
        self.refused('an unscored track has a figure where "-" is due', HIT_RATES, FIRST_SCORED)

    def test_check_7_the_files_counts_are_those_of_the_forecasts_and_scores_loaded(self):
        for kind, heading, words in ((TRACKS, 'scored', '"scored" says'), (TRACKS, 'first_scored', '"first_scored"'),
                                     (TRACKS, 'last_scored', '"last_scored"'),
                                     (TRACKS, 'expected_targets', '"expected_targets"'),
                                     (TRACKS, 'main_hits', '"main_hits"'), (TRACKS, 'pb_hits', '"pb_hits"'),
                                     (TRACKS, 'MR0.W9', '"MR0.W9"'), (TRACKS, 'made_before', '"made_before"'),
                                     (TRACKS, 'made_after', '"made_after"'), (METHODS, 'scored', '"scored"'),
                                     (METHODS, 'expected_targets', '"expected_targets"'),
                                     (METHODS, 'top_main_hits', '"top_main_hits"'),
                                     (METHODS, 'worst_main_hits', '"worst_main_hits"'),
                                     (HIT_RATES, 'scored', '"scored"')):
            kept = self.path(kind).read_bytes()
            table = list(csv.reader(io.StringIO(kept.decode('utf-8'), newline='')))
            was = table[1][table[0].index(heading)]
            self.set_cell(kind, heading, str(int(was) + 1))
            with self.subTest(kind=kind, heading=heading):
                self.refused(f'line 2 ({A}): {words}', kind)
                self.refused(f'and the forecasts and scores loaded give {was}', kind)
            self.path(kind).write_bytes(kept)

    def test_every_figure_of_luck_is_the_very_number_the_fair_reference_gives_or_the_file_is_left_out(self):
        for kind, heading, line in ((TRACKS, 'main_luck', 1), (TRACKS, 'prize_luck', 3), (HIT_RATES, 'fair_rate', 2),
                                    (HIT_RATES, 'expected', 20)):
            kept = self.path(kind).read_bytes()
            table = list(csv.reader(io.StringIO(kept.decode('utf-8'), newline='')))
            was = float(table[line][table[0].index(heading)])
            for wrong in (repr(was * (1 + 1e-12)), 'inf', '-inf'):
                self.set_cell(kind, heading, wrong, line)
                with self.subTest(kind=kind, heading=heading, wrong=wrong):
                    self.refused(f'line {line + 1}: "{heading}" says {wrong}, where {was!r} is due', kind)
            self.path(kind).write_bytes(kept)

    def test_a_scored_track_cannot_pass_for_an_unscored_one_nor_the_reverse(self):
        five = ('k_3', 'needed_rate', 'needed_ratio', 'power_1.5x', 'power_2x')
        kept = self.path(HIT_RATES).read_bytes()

        def emptied(table):
            for heading in ('successes', 'rate', 'fair_rate', 'expected') + five:
                table[1][table[0].index(heading)] = '-'
        self.change(HIT_RATES, emptied)
        self.refused('line 2: a scored track has "-" where a figure is due', HIT_RATES)
        self.path(HIT_RATES).write_bytes(kept)
        early = self.path(HIT_RATES, FIRST_SCORED).read_bytes()
        table = list(csv.reader(io.StringIO(early.decode('utf-8'), newline='')))
        unscored = next(line for line, row in enumerate(table) if row[table[0].index('scored')] == '0')

        def filled(table):
            for heading in ('successes', 'rate', 'fair_rate', 'expected') + five:
                table[unscored][table[0].index(heading)] = '0'
        self.change(HIT_RATES, filled, FIRST_SCORED)
        self.refused('an unscored track has a figure where "-" is due', HIT_RATES, FIRST_SCORED)

    def test_a_fact_that_must_be_there_and_a_number_no_field_can_hold_are_found_before_a_row_exists(self):
        for kind, heading in ((TRACKS, 'tree_root'), (TRACKS, 'tests_in_scope'), (METHODS, 'approximate_tests'),
                              (HIT_RATES, 'tree_role')):
            kept = self.path(kind).read_bytes()
            self.change(kind, lambda table: [row.__setitem__(table[0].index(heading), '-') for row in table[1:]])
            with self.subTest(kind=kind, heading=heading):
                self.refused(f'"{heading}" is "-", which the reporting part never writes there', kind)
            self.path(kind).write_bytes(kept)
        for kind, heading, value in ((TRACKS, 'prizes', str(2 ** 63)), (TRACKS, 'prizes', '9' * 5000),
                                     (TRACKS, 'prizes', '-' + str(2 ** 63 + 1)), (TRACKS, 'prizes', '007'),
                                     (TRACKS, 'prizes', 'inf'), (METHODS, 'missing', '1e999'),
                                     (TRACKS, 'MR7.MAIN.observed', '1e999'), (TRACKS, 'MR7.MAIN.Z_high', '1e999')):
            kept = self.path(kind).read_bytes()
            self.set_cell(kind, heading, value)
            with self.subTest(heading=heading, value=value[:12]):
                self.refused('which is not of its column\'s form', kind)
            self.path(kind).write_bytes(kept)
        self.assertTrue(files.is_whole(str(2 ** 63 - 1)) and files.is_whole(str(-2 ** 63)))
        definition = sqlite3.connect(':memory:')
        self.addCleanup(definition.close)
        definition.executescript(definition_text(GAME))
        laws = fair_laws.laws_of_game(GAME)
        for kind, table in files.RANKING_TABLE.items():
            needed = {row[1] for row in definition.execute(f'PRAGMA table_info({table})') if row[3] and not row[5]}
            held = {item.field for item in fields.headings_of(kind, fields.report_columns(laws, kind))
                    if item.disposition == fields.ONCE and item.field.startswith(('trr_', 'mtr_'))
                    and fields.is_never_empty(kind, item.heading)}
            self.assertEqual(held, needed, 'the facts that must be there are those the definition will not have empty')

    def test_what_is_kept_of_a_fault_names_no_method_and_what_was_found_does(self):
        kept = self.path(METHODS).read_bytes()
        self.change(METHODS, lambda table: table.pop())
        with self.assertRaises(files.FileFault) as fault:
            self.examine(METHODS)
        self.assertEqual(fault.exception.check, files.KEYS)
        self.assertIn(C, str(fault.exception))
        self.path(METHODS).write_bytes(kept)
        with self.assertRaises(files.FileFault) as fault:
            self.examine(METHODS, included=self.included - {B})
        self.assertEqual(fault.exception.check, files.OWNERS)
        for check in (files.UNREADABLE, files.HEADINGS, files.KEYS, files.FACTS, files.FORMS, files.COUNTS, files.LUCK,
                      files.OWNERS):
            self.assertNotIn('E_', check)

    def test_lucks_powerball_hits_are_the_scored_draws_times_the_fair_chance_to_the_bit(self):
        table = list(csv.reader(io.StringIO(self.path(TRACKS).read_bytes().decode('utf-8'), newline='')))
        cells = dict(zip(table[0], table[1]))
        self.assertEqual(float(cells['pb_luck']), int(cells['scored']) / 20)
        self.set_cell(TRACKS, 'pb_luck', repr(float(cells['pb_luck']) + 0.05))
        self.refused('line 2: "pb_luck" says', TRACKS)
        unscored = 1 + 2 + 1                        # TOY_C's TOP row at its first target, after TOY_A's two
        self.assertEqual(self.examine(TRACKS, FIRST_SCORED)[0]['track_result'][2]['trk_pb_luck'], None)
        self.set_cell(TRACKS, 'pb_luck', '0.0', line=unscored - 1, draw=FIRST_SCORED)
        self.refused('"pb_luck" says 0.0, where - is due for 0 scored draws', TRACKS, FIRST_SCORED)

    def test_the_owners_rule_keeps_the_included_variants_rows_and_the_files_own_counts_as_reported(self):
        included = self.included - {B}
        rows, _ = self.examine(TRACKS, included=included, omitted={B})
        self.assertEqual(sorted({row['trk_var_identity'] for row in rows['track_result']}), [A, C])
        self.assertEqual(rows['track_ranking'][0]['trr_tracks'], 6, 'the report\'s own population, as reported')
        self.assertEqual(len(self.examine(HIT_RATES, included=included, omitted={B})[0]['hit_rate']), 4 * 14)
        self.assertEqual(len(self.examine(METHODS, included=included, omitted={B})[0]['method_result']), 2)
        self.refused(f'neither included nor left out by name (1: {B})', TRACKS, included=included)
        self.set_cell(TRACKS, 'retired_from', str(LAST - 2))
        self.refused(f'a variant kept is said by the file to be retired (1: {A})', TRACKS)
        self.assertEqual(len(self.examine(TRACKS, included=self.included - {A}, omitted={A})[0]['track_result']), 4,
                         'a row left out may say what it likes of its own retirement')

    def test_a_file_that_fails_changes_nothing_and_names_which_check(self):
        before = fx.files_under(self.made, folder='.', leave_out=())
        for kind in KINDS:
            self.examine(kind)
        self.assertEqual(fx.files_under(self.made, folder='.', leave_out=()), before, 'examining changed a file')


class TheForm(unittest.TestCase):

    def test_the_module_and_these_tests_are_in_their_form_and_the_module_writes_nothing(self):
        paths = ['DB/system/db_report_files.py', 'tests/test_research_db_report_files.py']
        faults = file_form.faults_of_files(REPOSITORY_ROOT, paths)
        self.assertEqual(faults, [], '\n' + file_form.describe(faults))
        source = (REPOSITORY_ROOT / paths[0]).read_bytes().decode('utf-8')
        self.assertFalse(any(word in source for word in ('write_bytes', 'write_text', 'unlink', '.write(', 'open(')))
        for path in paths:
            limit = 140 if path.startswith('tests/') else 120
            lines = (REPOSITORY_ROOT / path).read_bytes().decode('utf-8').split('\r\n')
            self.assertEqual([number for number, line in enumerate(lines, 1) if len(line) > limit], [], path)


if __name__ == '__main__':
    unittest.main()
