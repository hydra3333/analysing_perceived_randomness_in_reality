"""Tests of infrastructure/deploy/compare_science_with_backup.py: the read-only proof that a rebuild moved no science.

Each test is named for the rule it proves and plants the fault that rule must catch. Every allowed difference is
tested both ways: the change it forgives, and the change it must not. All on invented draws and toy methods; no
test lets the real updater run. (Decision log entries 451 and 452; RAT-74 A12 and the code plan v0.2 section 8;
the reviewer's PROOF-C01 to PROOF-C03.)
"""
import contextlib
import io
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path

import sys

import research_fixtures as fx

sys.path[:0] = [str(Path(__file__).resolve().parents[1] / 'infrastructure' / 'deploy')]
import compare_science_with_backup as proof                 # noqa: E402  (after the path line above)
from infrastructure.backup import backup  # noqa: E402
from infrastructure.shared.settings import read_settings  # noqa: E402
from research import method_flags, research_job, science_identity  # noqa: E402

# The time a backup is made at in these tests.
MOMENT = datetime(2026, 12, 1, 20, 10, 12)
# A time after the fixed time of fx.run_job, for a job that makes everything again later.
LATER = fx.FIXED_TIME + timedelta(days=1)
# The two toy methods of every tree here.
METHODS = ('TOY_A_V1', 'TOY_B_V1')


def job_at(tree: Path, when: datetime, **options) -> int:
    """Run the research job in an invented tree at a given time, without the updater and without a backup."""
    with fx.ImportPath(tree):
        return research_job.run(tree, (fx.GAME,), no_update=True, now=lambda: when, say=lambda line: None,
                                update=fx.never_the_real_updater, backup=fx.backup_left_out, **options)


def list_path(tree: Path, which: str, variant: str = 'TOY_A_V1') -> Path:
    """A toy method's forecast or score list, or an OV-1 series ('prevailing', 'exploratory')."""
    if which in ('forecasts', 'scores'):
        return tree / 'results/research' / fx.GAME / 'variants/E_901' / variant / f'{which}.jsonl'
    return tree / 'results/research' / fx.GAME / 'ov1' / f'{which}.jsonl'


def method_file(tree: Path, name: str, variant: str = 'TOY_A_V1') -> Path:
    """One of the small files beside a toy method: 'IN_PLACE_SINCE' or 'I_AM_RETIRED'."""
    return fx.method_folder(tree, 'E_901', variant) / name


def all_bytes(folder: Path) -> dict:
    """{path: bytes} of every file under a folder."""
    return {path: path.read_bytes() for path in sorted(folder.rglob('*')) if path.is_file()}


class ProofCase(fx.JobCase):
    """A DEV tree with two toy methods whose job has run, and a way to back it up and compare."""

    def setUp(self):
        super().setUp()
        self.dev = self.tree()
        self.assertEqual(fx.run_job(self.dev)[0], 0)

    def back_up(self) -> Path:
        """Make a backup of the tree as Backup.bat does. Returns its path."""
        return backup.make_backup(read_settings(self.dev), 'on demand', MOMENT)

    def compare(self, backup_path) -> tuple:
        """Run the comparison. Returns (exit code, the lines it said)."""
        said = []
        code = proof.compare(self.dev, str(backup_path), say=said.append)
        return code, said

    def assert_same(self, backup_path) -> list:
        """The comparison must say SAME; returns what it said."""
        code, said = self.compare(backup_path)
        self.assertEqual(code, proof.EXIT_SAME, '\n'.join(said))
        self.assertTrue(said[-1].startswith('RESULT: SAME'), said[-1])
        return said

    def assert_different(self, backup_path, *expected) -> list:
        """The comparison must say DIFFERENT and name each expected text in a finding line; returns what it said."""
        code, said = self.compare(backup_path)
        self.assertEqual(code, proof.EXIT_DIFFERENT, '\n'.join(said))
        findings = [line for line in said if line.startswith('  ')]
        for text in expected:
            self.assertTrue(any(text in line for line in findings), f'{text!r} not named in:\n' + '\n'.join(said))
        return said

    def assert_refused(self, backup_path, words: str) -> list:
        """The comparison must refuse, saying words; returns what it said."""
        code, said = self.compare(backup_path)
        self.assertEqual(code, proof.EXIT_REFUSED, '\n'.join(said))
        self.assertIn(words, '\n'.join(said))
        self.assertEqual(said[-1], 'RESULT: NOT COMPARED.')
        return said


def counts_line(said: list, kind: str) -> str:
    """The comparison's line of counts for one kind of list of the test game."""
    return next(line for line in said if line.startswith(f'{fx.GAME}: {kind}: '))


class TheSameScience(ProofCase):
    """SAME when nothing moved; when everything was made again; and when a new engine made it again."""

    def test_a_tree_compared_with_its_own_backup_is_the_same_and_uses_no_allowed_difference(self):
        said = self.assert_same(self.back_up())
        self.assertIn('NOTE: the same engine fingerprint made both', '\n'.join(said))
        for kind in (proof.FORECASTS, proof.SCORES, proof.PREVAILING, proof.EXPLORATORY):
            self.assertIn('allowed differences used: none; missing 0, unexpected 0, changed 0',
                          counts_line(said, kind))
        self.assertIn('METHODS: 2 in the backup and 2 in the tree; the establishment (IN_PLACE_SINCE) and retirement '
                      '(I_AM_RETIRED) files of the 2 in both compared byte for byte; missing 0, unexpected 0, '
                      'changed 0', said)

    def test_a_new_engine_that_makes_everything_again_later_gives_the_same_science(self):
        made = self.back_up()
        (self.dev / 'src' / fx.ENGINE_FILE).write_text('# the invented engine, changed\n', encoding='ascii')
        self.assertEqual(job_at(self.dev, LATER), 0)
        said = self.assert_same(made)
        self.assertNotIn('NOTE: the same engine', '\n'.join(said), 'the engine changed, so the note is not said')
        lines = len(fx.list_lines(self.dev, 'E_901', 'TOY_A_V1')) + len(fx.list_lines(self.dev, 'E_901', 'TOY_B_V1'))
        self.assertIn(f'allowed differences used: TIME {lines}', counts_line(said, proof.FORECASTS))
        self.assertIn('IN_PLACE_SINCE', '\n'.join(said))
        self.assertTrue(any(line.startswith('METHODS: ') and line.endswith('missing 0, unexpected 0, changed 0')
                            for line in said), 'a rebuild after an engine change writes neither small file')

    def test_every_allowed_difference_is_printed_with_its_rule_and_its_reason(self):
        said = '\n'.join(self.assert_same(self.back_up()))
        for name, kinds, field, rule, why in proof.ALLOWED_DIFFERENCES:
            self.assertIn(f'  {name}: {field} of {" and ".join(kinds)}: {rule}. Why: {why}', said)
        self.assertEqual([entry[0] for entry in proof.ALLOWED_DIFFERENCES],
                         ['TIME', 'COMPUTED_IN', 'RESULTS_FILE', 'MADE_LATER', 'AUDIT_SPLIT'],
                         'no rule without its test')


class MadeLater(ProofCase):
    """MADE_LATER and AUDIT_SPLIT: a forecast made before its result was on file, made again after it."""

    def setUp(self):
        super().setUp()
        ledger = self.dev / 'source_data' / f'{fx.GAME}_results_master_ledger.csv'
        first = ledger.read_bytes().split(b'\r\n')[1].split(b',')[3]
        fx.write_results(self.dev, fx.GAME, fx.LAST_AT_START + 1, version=2)   # its forecast was made before it
        lines = ledger.read_bytes().split(b'\r\n')                  # version 1's line names the earlier file
        lines[1] = b','.join(cell if place != 3 else first for place, cell in enumerate(lines[1].split(b',')))
        ledger.write_bytes(b'\r\n'.join(lines))
        self.assertEqual(fx.run_job(self.dev)[0], 0)
        self.made = self.back_up()
        self.assertFalse(fx.list_lines(self.dev, 'E_901', 'TOY_A_V1')[-2]['envelope']['target_result_on_file'])

    def test_a_forecast_made_again_after_its_result_arrived_is_allowed_and_counted(self):
        self.assertEqual(job_at(self.dev, LATER, rebuild_all=True), 0)
        self.assertTrue(fx.list_lines(self.dev, 'E_901', 'TOY_A_V1')[-2]['envelope']['target_result_on_file'])
        said = self.assert_same(self.made)
        self.assertIn('MADE_LATER 2', counts_line(said, proof.FORECASTS), 'one forecast of each method')
        self.assertIn('RESULTS_FILE', counts_line(said, proof.FORECASTS), 'made from version 1, made again from 2')
        self.assertIn('RESULTS_FILE', counts_line(said, proof.SCORES))
        self.assertIn('AUDIT_SPLIT', counts_line(said, proof.EXPLORATORY))

    def test_a_forecast_whose_result_was_on_file_cannot_become_one_made_before_it(self):
        fx.alter_list_line(list_path(self.dev, 'forecasts'), 0,
                           lambda line: line['envelope'].update(target_result_on_file=False))
        self.assert_different(self.made, f'CHANGED    {fx.GAME} forecasts E_901/TOY_A_V1 draw {fx.FIRST_TOY_TARGET}: '
                                         f'envelope.target_result_on_file')

    def test_a_forecast_for_a_draw_not_yet_on_file_cannot_be_said_to_be_made_after_its_result(self):
        target = fx.LAST_AT_START + 2                           # the next draw: its result is not on file
        self.assertEqual(fx.list_lines(self.dev, 'E_901', 'TOY_A_V1')[-1]['content']['target'], target)
        fx.alter_list_line(list_path(self.dev, 'forecasts'), target - fx.FIRST_TOY_TARGET,
                           lambda line: line['envelope'].update(target_result_on_file=True))
        self.assert_different(self.made, f'forecasts E_901/TOY_A_V1 draw {target}: envelope.target_result_on_file')

    def test_an_audit_cannot_move_from_after_the_result_to_before_it(self):
        lines = fx.ledger_lines(self.dev, which='exploratory')
        position = next(index for index, line in enumerate(lines) if line['audit']['counted_after_result'])

        def back(line):
            line['audit']['counted_after_result'] -= 1
            line['audit']['counted_before_result'] += 1
        fx.alter_list_line(list_path(self.dev, 'exploratory'), position, back)
        self.assert_different(self.made, f'CHANGED    {fx.GAME} {proof.EXPLORATORY} draw '
                                         f'{lines[position]["content"]["draw"]}: audit')

    def test_a_second_series_lines_content_is_compared(self):
        fx.alter_list_line(list_path(self.dev, 'prevailing'), 0, lambda line: line['content'].update(x=99))
        self.assert_different(self.made, f'{proof.PREVAILING} draw {fx.LAST_AT_START + 1}: content.x')

    def test_an_audit_cannot_count_a_different_number_of_forecasts(self):
        def one_more(line):
            line['audit']['counted_after_result'] += 1
            line['audit']['computed_in']['DEV'] += 1
        fx.alter_list_line(list_path(self.dev, 'exploratory'), 0, one_more)
        self.assert_different(self.made, f'{proof.EXPLORATORY} draw')


class ComputedIn(ProofCase):
    """COMPUTED_IN: a line from another tree may become this tree's, and nothing else."""

    def test_lines_the_backup_has_from_another_tree_may_become_this_trees_when_made_again(self):
        elsewhere = {'role': 'PROD', 'tree_root': 'G:\\a_p_r_i_r_PROD'}
        for which in ('forecasts', 'scores'):
            for position in range(len(fx.list_lines(self.dev, 'E_901', 'TOY_A_V1', which))):
                fx.alter_list_line(list_path(self.dev, which), position,
                                   lambda line: line['envelope'].update(computed_in=dict(elsewhere)))
        made = self.back_up()
        self.assertEqual(job_at(self.dev, LATER, rebuild_all=True), 0)
        said = self.assert_same(made)
        self.assertIn('COMPUTED_IN', counts_line(said, proof.FORECASTS))
        self.assertIn('COMPUTED_IN', counts_line(said, proof.SCORES))

    def test_a_line_of_this_tree_cannot_become_another_trees(self):
        made = self.back_up()
        fx.alter_list_line(list_path(self.dev, 'scores'), 3, lambda line: line['envelope'].update(
            computed_in={'role': 'QA', 'tree_root': 'T:\\a_p_r_i_r_QA'}))
        self.assert_different(made, f'scores E_901/TOY_A_V1 draw {fx.FIRST_TOY_TARGET + 3}: envelope.computed_in')

    def test_a_line_of_another_folder_with_this_trees_role_is_not_this_tree(self):
        made = self.back_up()
        fx.alter_list_line(list_path(self.dev, 'forecasts'), 2, lambda line: line['envelope'].update(
            computed_in={'role': 'DEV', 'tree_root': 'X:\\elsewhere_DEV'}))
        self.assert_different(made, 'envelope.computed_in')


class ThePC(unittest.TestCase):
    """The PC on each line (the integrated design, S3 v0.5 section 5; the reviewer's reading of X-01): a line made
    again may gain this PC beside this tree's role and folder; nothing else about it may differ."""

    HERE = proof.ThisTree({'role': 'DEV', 'tree_root': 'E:\\DEV', 'pc': '3900X'}, (1, 'a' * 64),
                          frozenset({(1, 'a' * 64)}), last_draw=1600)

    @staticmethod
    def score(computed_in: dict) -> dict:
        """An invented score line whose envelope names where it was computed."""
        return {'line': 'SCORE', 'content': {'target': 1600}, 'content_digest': 'd' * 64,
                'envelope': {'results_version': 1, 'results_sha256': 'a' * 64, 'computed_in': computed_in,
                             'time': '2026-11-28T01:00:00Z'}}

    def test_an_old_line_made_again_gains_this_pc(self):
        old = self.score({'role': 'DEV', 'tree_root': 'E:\\DEV'})
        new = self.score({'role': 'DEV', 'tree_root': 'E:\\DEV', 'pc': '3900X'})
        self.assertEqual(proof.differences(proof.SCORES, old, new, self.HERE), ([], ['COMPUTED_IN']))

    def test_another_pc_is_a_difference(self):
        old = self.score({'role': 'DEV', 'tree_root': 'E:\\DEV'})
        new = self.score({'role': 'DEV', 'tree_root': 'E:\\DEV', 'pc': 'I5-4670'})
        self.assertEqual(proof.differences(proof.SCORES, old, new, self.HERE)[0], ['envelope.computed_in.pc'])

    def test_a_line_computed_in_a_job_records_the_pc_and_old_lines_are_still_read(self):
        from infrastructure.shared.settings import pc_name
        from research.variant_lists import variant_list_paths
        with tempfile.TemporaryDirectory() as folder:
            case = fx.JobCase()
            case.root = Path(folder).resolve()
            tree = case.tree()
            self.assertEqual(fx.run_job(tree)[0], 0)
            line = fx.list_lines(tree, 'E_901', 'TOY_A_V1', 'scores')[-1]
            self.assertEqual(line['envelope']['computed_in']['pc'], pc_name())
            for position in range(len(fx.list_lines(tree, 'E_901', 'TOY_A_V1', 'scores'))):
                fx.alter_list_line(variant_list_paths(tree, fx.GAME, 'E_901', 'TOY_A_V1')[1], position,
                                   lambda each: each['envelope']['computed_in'].pop('pc'))
            science_identity.remove_identity(tree, fx.GAME)     # lines from an older job, before any record of them
            code, said = fx.run_job(tree)
            self.assertEqual(code, 0, said)
            self.assertFalse(any('REBUILD' in text and 'TOY_A_V1' in text for text in said),
                             'nothing is made again because of a PC')


class EverythingElseIsCompared(ProofCase):
    """Every other field is compared exactly: each planted change is named, with its field."""

    def setUp(self):
        super().setUp()
        self.made = self.back_up()

    def test_a_forecast_whose_top_numbers_differ_is_changed(self):
        def other_top(line):
            line['content']['barrels']['MAIN']['top'] = list(reversed(line['content']['barrels']['MAIN']['top']))
        fx.alter_list_line(list_path(self.dev, 'forecasts'), 4, other_top)
        self.assert_different(self.made, f'forecasts E_901/TOY_A_V1 draw {fx.FIRST_TOY_TARGET + 4}: '
                                         f'content.barrels.MAIN.top')

    def test_a_forecasts_digest_is_compared(self):
        fx.alter_list_line(list_path(self.dev, 'forecasts', 'TOY_B_V1'), 1,
                           lambda line: line.update(content_digest='0' * 64))
        self.assert_different(self.made, 'E_901/TOY_B_V1 draw 1148: content_digest')

    def test_a_score_whose_matches_differ_is_changed(self):
        fx.alter_list_line(list_path(self.dev, 'scores'), 0,
                           lambda line: line['content']['matches']['MAIN'].update(top=7))
        self.assert_different(self.made, 'content.matches.MAIN.top')

    def test_the_accepted_results_a_line_was_made_from_are_compared(self):
        fx.alter_list_line(list_path(self.dev, 'scores'), 2,
                           lambda line: line['envelope'].update(results_sha256='f' * 64, results_version=9))
        self.assert_different(self.made, 'envelope.results_sha256, envelope.results_version')

    def test_an_envelope_field_added_is_changed(self):
        fx.alter_list_line(list_path(self.dev, 'forecasts'), 0, lambda line: line['envelope'].update(detail='x'))
        self.assert_different(self.made, 'envelope.detail')

    def test_an_envelope_time_taken_away_is_changed(self):
        fx.alter_list_line(list_path(self.dev, 'scores'), 0, lambda line: line['envelope'].pop('time'))
        self.assert_different(self.made, 'envelope.time')

    def test_a_list_header_that_differs_is_changed(self):
        fx.alter_list_line(list_path(self.dev, 'forecasts'), -1,          # position -1 is the header
                           lambda header: header.update(variant_fingerprint='1' * 64))
        self.assert_different(self.made, 'E_901/TOY_A_V1 header: variant_fingerprint')

    def test_an_ov1_lines_content_is_compared(self):
        fx.alter_list_line(list_path(self.dev, 'exploratory'), 0,
                           lambda line: line['content'].update(score_lower_bound='9.999999999999'))
        self.assert_different(self.made, f'{proof.EXPLORATORY} draw {fx.FIRST_TOY_TARGET}: content.score_lower_bound')

    def test_true_is_not_one_and_one_is_not_one_point_nought(self):
        self.assertEqual(fx.list_lines(self.dev, 'E_901', 'TOY_A_V1', 'scores')[0]['content']['matches']['MAIN']['top'], 1)
        fx.alter_list_line(list_path(self.dev, 'scores'), 0,
                           lambda line: line['content']['matches']['MAIN'].update(top=True))
        fx.alter_list_line(list_path(self.dev, 'forecasts'), -1,
                           lambda header: header.update(first_target=float(header['first_target'])))
        said = self.assert_different(self.made, f'scores E_901/TOY_A_V1 draw {fx.FIRST_TOY_TARGET}: '
                                                f'content.matches.MAIN.top')
        self.assertIn(f'  CHANGED    {fx.GAME} forecasts E_901/TOY_A_V1 header: first_target', said)

    def test_a_score_line_taken_away_is_missing(self):
        path = list_path(self.dev, 'scores')
        lines = path.read_bytes().split(b'\r\n')
        path.write_bytes(b'\r\n'.join(lines[:3] + lines[4:]))
        self.assert_different(self.made, f'MISSING    {fx.GAME} scores E_901/TOY_A_V1 draw {fx.FIRST_TOY_TARGET + 2}')

    def test_a_line_for_a_draw_the_backup_lacks_is_unexpected(self):
        def later(line):
            line['content']['target'] += 100
        path = list_path(self.dev, 'scores')
        original = path.read_bytes()
        fx.alter_list_line(path, 0, later)
        first = path.read_bytes().split(b'\r\n')[1]
        path.write_bytes(original + first + b'\r\n')
        self.assert_different(self.made, f'UNEXPECTED {fx.GAME} scores E_901/TOY_A_V1 draw '
                                         f'{fx.FIRST_TOY_TARGET + 100}')

    def test_a_methods_lists_taken_away_are_missing_whole(self):
        for which in ('forecasts', 'scores'):
            list_path(self.dev, which, 'TOY_B_V1').unlink()
        said = self.assert_different(self.made, 'MISSING    POWERBALL forecasts E_901/TOY_B_V1 the list')
        self.assertIn('MISSING    POWERBALL scores E_901/TOY_B_V1 the list', '\n'.join(said))

    def test_a_list_the_backup_lacks_is_unexpected_whole(self):
        extra = list_path(self.dev, 'forecasts', 'TOY_C_V1')
        extra.parent.mkdir(parents=True)
        extra.write_bytes(list_path(self.dev, 'forecasts').read_bytes())
        self.assert_different(self.made, 'UNEXPECTED POWERBALL forecasts E_901/TOY_C_V1 the list')


class TheMethodsAreCompared(ProofCase):
    """PROOF-C01: the roster, and each method's establishment and retirement, also where no stored line shows it."""

    def setUp(self):
        super().setUp()
        self.made = self.back_up()

    def test_a_retirement_from_a_draw_no_line_has_reached_is_unexpected(self):
        method_flags.write_retired(fx.method_folder(self.dev, 'E_901', 'TOY_A_V1'),
                                   {fx.GAME: fx.LAST_AT_START + 2}, 'retired after the backup')
        said = self.assert_different(self.made, 'UNEXPECTED method E_901/TOY_A_V1 I_AM_RETIRED')
        for kind in (proof.FORECASTS, proof.SCORES, proof.PREVAILING, proof.EXPLORATORY):
            self.assertIn('missing 0, unexpected 0, changed 0', counts_line(said, kind), 'no stored line shows it')

    def test_a_retirement_taken_away_is_missing_and_one_moved_is_changed(self):
        for variant, draw in (('TOY_A_V1', fx.LAST_AT_START + 2), ('TOY_B_V1', fx.LAST_AT_START + 3)):
            method_flags.write_retired(fx.method_folder(self.dev, 'E_901', variant), {fx.GAME: draw}, 'a reason')
        made = self.back_up()
        method_file(self.dev, 'I_AM_RETIRED').unlink()
        method_flags.write_retired(fx.method_folder(self.dev, 'E_901', 'TOY_B_V1'),
                                   {fx.GAME: fx.LAST_AT_START + 4}, 'a reason')
        said = self.assert_different(made, 'MISSING    method E_901/TOY_A_V1 I_AM_RETIRED')
        self.assertIn(f'  CHANGED    method E_901/TOY_B_V1 I_AM_RETIRED: retired_from_{fx.GAME}', said)

    def test_an_establishment_draw_that_differs_is_changed(self):
        path = method_file(self.dev, 'IN_PLACE_SINCE', 'TOY_B_V1')
        was = f'in_place_since_{fx.GAME} = {fx.LAST_AT_START}'.encode('ascii')
        self.assertEqual(path.read_bytes().count(was), 1)
        path.write_bytes(path.read_bytes().replace(was, was[:-1] + b'9'))
        self.assert_different(self.made, f'CHANGED    method E_901/TOY_B_V1 IN_PLACE_SINCE: in_place_since_{fx.GAME}')

    def test_a_method_fingerprint_that_differs_is_changed(self):
        path = method_file(self.dev, 'IN_PLACE_SINCE')
        pairs = method_flags.read_flag(path)
        path.write_bytes(path.read_bytes().replace(pairs['fingerprint'].encode('ascii'), b'2' * 64))
        self.assert_different(self.made, 'CHANGED    method E_901/TOY_A_V1 IN_PLACE_SINCE: fingerprint')

    def test_a_small_file_that_differs_only_in_a_comment_or_a_line_ending_is_still_changed(self):
        path = method_file(self.dev, 'IN_PLACE_SINCE')
        path.write_bytes(path.read_bytes().replace(b'\r\n', b'\n'))
        self.assert_different(self.made, 'CHANGED    method E_901/TOY_A_V1 IN_PLACE_SINCE: its bytes')

    def test_an_establishment_file_taken_away_is_missing(self):
        method_file(self.dev, 'IN_PLACE_SINCE').unlink()
        self.assert_different(self.made, 'MISSING    method E_901/TOY_A_V1 IN_PLACE_SINCE')

    def test_a_method_the_backup_lacks_is_unexpected_and_one_the_tree_lacks_is_missing(self):
        self.add_variant(self.dev, 'TOY_C_V1')
        for path in sorted(fx.method_folder(self.dev, 'E_901', 'TOY_B_V1').iterdir()):
            path.unlink()
        said = self.assert_different(self.made, "UNEXPECTED method E_901/TOY_C_V1 (the method's software)")
        self.assertIn("  MISSING    method E_901/TOY_B_V1 (the method's software)", said)
        self.assertTrue(any(line.startswith('METHODS: 2 in the backup and 2 in the tree; ') and ' of the 1 in both '
                            in line for line in said))


class TheEnvironmentIsRecorded(ProofCase):
    """A12: the Python and package versions the last job recorded are said, and are no part of the result."""

    def test_the_same_environment_is_said_once(self):
        said = self.assert_same(self.back_up())
        self.assertTrue(any('the last research job recorded' in line
                            and ': the same in the backup and the tree: Python ' in line for line in said), said)

    def test_a_different_python_is_said_and_does_not_change_the_result(self):
        made = self.back_up()
        fx.alter_list_line(self.dev / 'records' / 'JOB_LOG.jsonl', -1, lambda line: line.update(python='9.9.9'))
        said = self.assert_same(made)
        self.assertTrue(any(line.startswith('  THEY DIFFER in: Python ') and ' -> 9.9.9' in line for line in said))

    def test_a_tree_with_no_job_log_says_none_recorded(self):
        made = self.back_up()
        (self.dev / 'records' / 'JOB_LOG.jsonl').unlink()
        self.assertIn('  in the tree: none recorded.', self.assert_same(made))


class ItRefusesWhatItCannotCompare(ProofCase):
    """Exit 2, NOT COMPARED: nothing it says is a result."""

    def test_accepted_results_that_differ_from_the_backups_are_refused(self):
        made = self.back_up()
        fx.write_results(self.dev, fx.GAME, fx.LAST_AT_START + 1)
        self.assert_refused(made, 'the accepted results')

    def test_a_tree_whose_lock_exists_is_refused(self):
        made = self.back_up()
        lock = self.dev / 'records' / 'TREE.lock'
        lock.parent.mkdir(exist_ok=True)
        lock.write_text('a research job', encoding='ascii')
        self.assert_refused(made, 'a command is running')

    def test_a_backup_of_a_tree_of_another_role_is_refused(self):
        # The role is read from the settings file inside the backup, in either form (S8 v0.5 section 3); there is
        # no tree identity to compare (REQ-29).
        other = self.tree(name='other', role='QA')
        made = backup.make_backup(read_settings(other), 'on demand', MOMENT)
        self.assert_refused(made, 'is not the backup of a DEV tree (its settings file names the role QA)')

    def test_a_backup_that_is_not_there_is_refused(self):
        self.assert_refused('DEV_20261201_201012_nothing.zip', 'was not found')

    def test_a_torn_last_line_in_the_tree_is_refused(self):
        made = self.back_up()
        path = list_path(self.dev, 'scores')
        path.write_bytes(path.read_bytes()[:-5])
        self.assert_refused(made, 'does not end with a whole line')

    def test_a_list_whose_lines_do_not_ascend_by_draw_is_refused(self):
        made = self.back_up()
        path = list_path(self.dev, 'scores')
        lines = path.read_bytes().split(b'\r\n')
        path.write_bytes(b'\r\n'.join(lines[:2] + [lines[3], lines[2]] + lines[4:]))
        self.assert_refused(made, f'the line for draw {fx.FIRST_TOY_TARGET + 1} follows the line for draw '
                                  f'{fx.FIRST_TOY_TARGET + 2}')

    def test_a_list_with_two_lines_for_one_draw_is_refused(self):
        made = self.back_up()
        path = list_path(self.dev, 'exploratory')
        lines = path.read_bytes().split(b'\r\n')
        path.write_bytes(b'\r\n'.join(lines[:2] + lines[1:]))
        self.assert_refused(made, f'the line for draw {fx.FIRST_TOY_TARGET} follows the line for draw '
                                  f'{fx.FIRST_TOY_TARGET}')

    def test_stored_records_of_a_game_with_no_accepted_results_on_either_side_are_refused(self):
        for name in ('results_master.csv', 'results_master_ledger.csv'):
            (self.dev / 'source_data' / f'{fx.GAME}_{name}').unlink()
        self.assert_refused(self.back_up(), 'neither the backup nor the tree holds accepted results')

    def test_a_line_that_is_not_a_record_is_refused(self):
        made = self.back_up()
        path = list_path(self.dev, 'forecasts')
        path.write_bytes(path.read_bytes() + b'not a record\r\n')
        self.assert_refused(made, 'is not a record')

    def test_a_tree_that_is_not_dev_is_refused(self):
        qa = self.tree(role='QA', name='qa')
        said = []
        self.assertEqual(proof.compare(qa, 'x.zip', say=said.append), proof.EXIT_REFUSED)
        self.assertEqual(said[-1], 'RESULT: NOT COMPARED.')

    def test_the_command_line_takes_one_backup(self):
        for arguments in ([], ['a.zip', 'b.zip']):
            with contextlib.redirect_stdout(io.StringIO()) as printed:
                self.assertEqual(proof.main(arguments), proof.EXIT_REFUSED)
            self.assertIn('Usage', printed.getvalue())


class ItIsReadOnly(ProofCase):
    """It writes nothing: the tree and the backup hold the same bytes afterwards, whatever it found."""

    def test_neither_the_tree_nor_the_backup_changes_whether_same_or_different(self):
        made = self.back_up()
        before = all_bytes(self.dev), made.read_bytes()
        self.assert_same(made)
        self.assertEqual((all_bytes(self.dev), made.read_bytes()), before)
        fx.alter_list_line(list_path(self.dev, 'scores'), 0, lambda line: line['content'].update(target=1))
        before = all_bytes(self.dev), made.read_bytes()
        self.compare(made)
        self.assertEqual((all_bytes(self.dev), made.read_bytes()), before)


class TheRulesThemselves(unittest.TestCase):
    """differences() on records made by hand: each rule forgives exactly its own change."""

    HERE = proof.ThisTree({'role': 'DEV', 'tree_root': 'E:\\DEV'}, (2, 'b' * 64),
                          frozenset({(1, 'a' * 64), (2, 'b' * 64)}), last_draw=1600)

    @staticmethod
    def forecast(**envelope) -> dict:
        """An invented forecast line, its envelope given by the test."""
        base = {'results_version': 1, 'results_sha256': 'a' * 64, 'computed_in': {'role': 'DEV', 'tree_root': 'E:\\DEV'},
                'target_result_on_file': True, 'time': '2026-11-28T01:00:00Z'}
        return {'line': 'TARGET', 'content': {'target': 1600, 'status': 'FORECAST'}, 'content_digest': 'd' * 64,
                'envelope': dict(base, **envelope)}

    def test_each_rule_forgives_its_own_change_and_names_itself(self):
        old = self.forecast(time='a', target_result_on_file=False, computed_in={'role': 'PROD', 'tree_root': 'G:\\'})
        new = self.forecast(results_version=2, results_sha256='b' * 64)
        self.assertEqual(proof.differences(proof.FORECASTS, old, new, self.HERE),
                         ([], ['TIME', 'COMPUTED_IN', 'RESULTS_FILE', 'MADE_LATER']))
        self.assertEqual(proof.differences(proof.FORECASTS, self.forecast(), self.forecast(), self.HERE), ([], []))

    def test_made_later_needs_the_draws_result_on_file_now(self):
        old, new = self.forecast(target_result_on_file=False), self.forecast()
        before = proof.ThisTree(self.HERE.computed_in, self.HERE.results_now, self.HERE.results_known, last_draw=1599)
        self.assertEqual(proof.differences(proof.FORECASTS, old, new, self.HERE), ([], ['MADE_LATER']))
        self.assertEqual(proof.differences(proof.FORECASTS, old, new, before), (['envelope.target_result_on_file'], []))

    def test_values_are_compared_by_type_as_well_as_value(self):
        self.assertEqual((proof.exact(True), proof.exact(1), proof.exact(1.0)), ('true', '1', '1.0'))
        for value, other in ((1, True), (0, False), (1, 1.0), ([1, 2], [True, 2]), ({'a': [0]}, {'a': [False]})):
            old, new = self.forecast(), self.forecast()
            old['content']['value'], new['content']['value'] = value, other
            self.assertTrue(proof.differences(proof.FORECASTS, old, new, self.HERE)[0], (value, other))
            self.assertTrue(proof.differences_of_fields({'x': value}, {'x': other}), (value, other))
        self.assertEqual(proof.differences_of_fields({'a.b': 1}, {'a': {'b': 1}}), [proof.WHOLE_RECORD])

    def test_a_results_version_that_is_true_is_not_version_one(self):
        old = self.forecast(results_version=True)
        new = self.forecast(results_version=2, results_sha256='b' * 64)
        self.assertEqual(proof.differences(proof.SCORES, old, new, self.HERE),
                         (['envelope.results_sha256', 'envelope.results_version'], []))
        truly_here = self.forecast(computed_in={'role': 'DEV', 'tree_root': 'E:\\DEV'})
        not_here = self.forecast(computed_in={'role': 'DEV', 'tree_root': 'E:\\DEV', 'more': 1})
        self.assertEqual(proof.differences(proof.SCORES, not_here, truly_here, self.HERE), ([], ['COMPUTED_IN']))
        self.assertTrue(proof.differences(proof.SCORES, truly_here, not_here, self.HERE)[0])

    def test_results_file_moves_only_from_a_recorded_version_to_the_one_now(self):
        now = {'results_version': 2, 'results_sha256': 'b' * 64}
        for old, new, wrong in ((self.forecast(results_version=1, results_sha256='c' * 64), self.forecast(**now),
                                 'an old version the ledger does not record'),
                                (self.forecast(**now), self.forecast(results_version=1, results_sha256='a' * 64),
                                 'back to a recorded version that is not the one now'),
                                (self.forecast(results_version=1), self.forecast(results_version=2),
                                 'the version now with another file\'s SHA-256')):
            self.assertEqual(proof.differences(proof.SCORES, old, new, self.HERE)[1], [], wrong)
            self.assertTrue(proof.differences(proof.SCORES, old, new, self.HERE)[0], wrong)

    def test_made_later_is_for_forecasts_only(self):
        old, new = self.forecast(), self.forecast()
        old['envelope']['target_result_on_file'], new['envelope']['target_result_on_file'] = False, True
        self.assertEqual(proof.differences(proof.SCORES, old, new, self.HERE)[0], ['envelope.target_result_on_file'])

    def test_a_forgiven_field_does_not_hide_one_that_is_not(self):
        new = self.forecast(time='later')
        new['content']['status'] = 'NO_FORECAST'
        self.assertEqual(proof.differences(proof.FORECASTS, self.forecast(), new, self.HERE),
                         (['content.status'], []))

    def test_an_allowed_audit_move_does_not_hide_a_change_of_the_lines_content(self):
        old = {'line': 'EXPLORATORY', 'content': {'draw': 1600, 'x': 1},
               'audit': {'counted_before_result': 1, 'counted_after_result': 0, 'computed_in': {'DEV': 1}}}
        moved = dict(old, audit={'counted_before_result': 0, 'counted_after_result': 1, 'computed_in': {'DEV': 1}})
        self.assertEqual(proof.differences(proof.EXPLORATORY, old, moved, self.HERE), ([], ['AUDIT_SPLIT']))
        self.assertEqual(proof.differences(proof.EXPLORATORY, old, dict(moved, content={'draw': 1600, 'x': 2}),
                                           self.HERE), (['content.x'], []))

    def test_a_line_whose_draw_is_true_names_no_draw(self):
        for kind, content in ((proof.SCORES, {'target': True}), (proof.PREVAILING, {'draw': 1600.0}),
                              (proof.FORECASTS, {})):
            with self.assertRaises(proof.Refused):
                proof.key_of(kind, {'content': content}, 'a list')
        self.assertEqual(proof.key_of(proof.EXPLORATORY, {'content': {'draw': 1600}}, 'a list'), 1600)

    def test_audit_split_keeps_the_total_and_moves_only_forward_and_home(self):
        old = {'counted_before_result': 2, 'counted_after_result': 1, 'computed_in': {'PROD': 3}}
        good = {'counted_before_result': 0, 'counted_after_result': 3, 'computed_in': {'DEV': 3}}
        self.assertTrue(proof.audit_moved_only_as_allowed(old, good, self.HERE))
        for bad in ({'counted_before_result': 0, 'counted_after_result': 4, 'computed_in': {'DEV': 4}},
                    {'counted_before_result': 2, 'counted_after_result': 2, 'computed_in': {'PROD': 3}},
                    {'counted_before_result': 3, 'counted_after_result': 0, 'computed_in': {'PROD': 3}},
                    {'counted_before_result': 0, 'counted_after_result': 3, 'computed_in': {'QA': 3}},
                    {'counted_before_result': 0, 'counted_after_result': 3, 'computed_in': {'DEV': 2}},
                    {'counted_before_result': 0, 'counted_after_result': 3, 'computed_in': {'DEV': 3}, 'x': 1},
                    {'counted_before_result': -1, 'counted_after_result': 4, 'computed_in': {'DEV': 3}},
                    {'counted_before_result': 0, 'counted_after_result': 3, 'computed_in': {'DEV': 4, 'PROD': -1}},
                    {'counted_before_result': False, 'counted_after_result': 3, 'computed_in': {'DEV': 3}},
                    {'counted_before_result': 0, 'counted_after_result': 3.0, 'computed_in': {'DEV': 3}},
                    {'counted_before_result': 0, 'counted_after_result': 3, 'computed_in': {'DEV': 2, 'QA': True}},
                    None):
            self.assertFalse(proof.audit_moved_only_as_allowed(old, bad, self.HERE), bad)
        self.assertFalse(proof.audit_moved_only_as_allowed(
            {'counted_before_result': True, 'counted_after_result': 2, 'computed_in': {'PROD': 3}}, good, self.HERE),
            'the backup\'s audit must be whole counts too')


# Bytes that are not project text (the UTF-8 amendment, RAT-142), with what the refusal names.
NOT_TEXT = ((b'\xef\xbb\xbfretired_from_POWERBALL = 1160\r\n', 'signature'),
            (b'retired_from_POWERBALL = 1160\r\n\x00', 'NUL byte'),
            (b'reason = caf\xe9\r\n', 'not UTF-8 at byte'))


class TextThatIsNotProjectText(ProofCase):
    """The comparison reads the small files and the job log strictly (S6-C01): never replaced text as data."""

    def test_a_small_file_that_is_not_project_text_is_named_changed_with_its_refusal(self):
        method_flags.write_retired(fx.method_folder(self.dev, 'E_901', 'TOY_A_V1'), {fx.GAME: 1160}, 'a reason')
        made = self.back_up()
        for data, words in NOT_TEXT:
            with self.subTest(words=words):
                method_file(self.dev, method_flags.RETIRED_NAME).write_bytes(data)
                said = self.assert_different(made, 'TOY_A_V1 I_AM_RETIRED: its bytes (')
                self.assertTrue(any(words in line and 'in the tree' in line for line in said), '\n'.join(said))

    def test_a_job_log_that_is_not_project_text_refuses_the_comparison(self):
        made = self.back_up()
        log = self.dev / research_job.JOB_LOG
        original = log.read_bytes()
        for data, words in NOT_TEXT:
            with self.subTest(words=words):
                log.write_bytes(data + original if data.startswith(b'\xef') else original + data)
                said = self.assert_refused(made, words)
                self.assertIn(f'{research_job.JOB_LOG} in the tree', '\n'.join(said))

    def test_a_reason_in_another_language_is_compared_as_text(self):
        folder = fx.method_folder(self.dev, 'E_901', 'TOY_A_V1')
        method_flags.write_retired(folder, {fx.GAME: 1160}, 'caf' + chr(0xE9) + ' ' + chr(0x5B9F))
        made = self.back_up()
        self.assert_same(made)
        method_flags.write_retired(folder, {fx.GAME: 1160}, 'caf' + chr(0xE8))
        self.assert_different(made, 'TOY_A_V1 I_AM_RETIRED: reason')


if __name__ == '__main__':
    unittest.main()
