"""Tests of deploy/compare_science_with_backup.py: the read-only proof that a rebuild moved no science.

Each test is named for the rule it proves and plants the fault that rule must catch. Every allowed difference is
tested both ways: the change it forgives, and the change it must not. All on invented draws and toy methods; no
test lets the real updater run. (Decision log entries 451 and 452.)
"""
import contextlib
import io
import unittest
from datetime import datetime, timedelta
from pathlib import Path

import research_fixtures as fx
import tree_fixtures as tf                                  # puts deploy on the import path; MOMENT
import compare_science_with_backup as proof                 # noqa: E402
from research import backup, research_job                   # noqa: E402
from research.settings import read_settings                 # noqa: E402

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
        return backup.make_backup(read_settings(self.dev), 'on demand', tf.MOMENT)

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
            self.assertIn('missing 0, unexpected 0, changed 0; allowed differences used: none', counts_line(said, kind))

    def test_a_new_engine_that_makes_everything_again_later_gives_the_same_science(self):
        made = self.back_up()
        (self.dev / 'src' / fx.ENGINE_FILE).write_text('# the invented engine, changed\n', encoding='ascii')
        self.assertEqual(job_at(self.dev, LATER), 0)
        said = self.assert_same(made)
        self.assertNotIn('NOTE: the same engine', '\n'.join(said), 'the engine changed, so the note is not said')
        lines = len(fx.list_lines(self.dev, 'E_901', 'TOY_A_V1')) + len(fx.list_lines(self.dev, 'E_901', 'TOY_B_V1'))
        self.assertIn(f'allowed differences used: TIME {lines}', counts_line(said, proof.FORECASTS))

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
        first = ledger.read_text(encoding='ascii').splitlines()[1].split(',')[3]
        fx.write_results(self.dev, fx.GAME, fx.LAST_AT_START + 1, version=2)   # its forecast was made before it
        ledger.write_text(ledger.read_text(encoding='ascii').replace('0' * 64, first), encoding='ascii')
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

    def test_a_backup_of_another_tree_is_refused(self):
        other = self.tree(name='other')
        self.assertEqual(fx.run_job(other)[0], 0)
        made = backup.make_backup(read_settings(other), 'on demand', tf.MOMENT)
        self.assert_refused(made, 'not of the DEV tree')

    def test_a_backup_that_is_not_there_is_refused(self):
        self.assert_refused('DEV_20261201_201012_nothing.zip', 'was not found')

    def test_a_torn_last_line_in_the_tree_is_refused(self):
        made = self.back_up()
        path = list_path(self.dev, 'scores')
        path.write_bytes(path.read_bytes()[:-5])
        self.assert_refused(made, 'does not end with a whole line')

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
                          frozenset({(1, 'a' * 64), (2, 'b' * 64)}))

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
                         ([], ['RESULTS_FILE', 'COMPUTED_IN', 'MADE_LATER', 'TIME']))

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

    def test_audit_split_keeps_the_total_and_moves_only_forward_and_home(self):
        old = {'counted_before_result': 2, 'counted_after_result': 1, 'computed_in': {'PROD': 3}}
        good = {'counted_before_result': 0, 'counted_after_result': 3, 'computed_in': {'DEV': 3}}
        self.assertTrue(proof.audit_moved_only_as_allowed(old, good, self.HERE))
        for bad in ({'counted_before_result': 0, 'counted_after_result': 4, 'computed_in': {'DEV': 4}},
                    {'counted_before_result': 2, 'counted_after_result': 2, 'computed_in': {'PROD': 3}},
                    {'counted_before_result': 3, 'counted_after_result': 0, 'computed_in': {'PROD': 3}},
                    {'counted_before_result': 0, 'counted_after_result': 3, 'computed_in': {'QA': 3}},
                    {'counted_before_result': 0, 'counted_after_result': 3, 'computed_in': {'DEV': 2}},
                    {'counted_before_result': 0, 'counted_after_result': 3, 'computed_in': {'DEV': 3}, 'x': 1}):
            self.assertFalse(proof.audit_moved_only_as_allowed(old, bad, self.HERE), bad)


if __name__ == '__main__':
    unittest.main()
