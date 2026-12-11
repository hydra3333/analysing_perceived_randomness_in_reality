"""Tests of the research job's look before change (the integrated design, S3 sections 2 and 3; WD-B07).

With a record of the last job: a list changed outside a job is made again whole (W2); a start or a retirement that
differs from the record is a plain notice (W3) that puts nothing back and leaves the run clean. A file that cannot
be reached is a true stop for its game, nothing of it changed; when the whole tree's work is to be deleted, it
refuses the whole job first and the engine's marker is left as it is. An engine change is compared first and is
never reported as a change made outside a job.
"""
import json
import os
import shutil
import unittest
from pathlib import Path
from unittest import mock

import research_fixtures as fx
from research import code_identity, look_first, method_flags, science_identity, variant_lists

GAME = fx.GAME
OTHER = 'OZLOTTO' if GAME == 'POWERBALL' else 'POWERBALL'


def list_path(tree: Path, variant: str, which: str = 'forecasts') -> Path:
    """One of a toy method's lists."""
    forecasts, scores = variant_lists.variant_list_paths(tree, GAME, 'E_901', variant)
    return forecasts if which == 'forecasts' else scores


def unreachable(path: Path):
    """A stand-in for os.lstat under which one path cannot be reached (a permission fault)."""
    real = os.lstat

    def lstat(target, *arguments, **keywords):
        """The real lstat, except for the one path."""
        if Path(target) == path:
            raise PermissionError(13, 'Permission denied', str(target))
        return real(target, *arguments, **keywords)
    return mock.patch.object(look_first.os, 'lstat', lstat)


class TheLookFirst(fx.JobCase):

    def test_a_list_changed_outside_a_job_is_made_again_whole_with_a_warning(self):
        tree = self.tree()
        fx.run_job(tree)
        whole = fx.files_under(tree)
        fx.alter_list_line(list_path(tree, 'TOY_A_V1', 'scores'), 5,
                           lambda record: record['content']['matches']['MAIN'].update(top=9))
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        self.assertIn(f'WARNING W2: {GAME}: E_901/TOY_A_V1: its scores list was changed outside a job (it differs '
                      f'from the last record): its work for this game is made again whole.', said)
        self.assertFalse(any('TOY_B_V1' in line and 'W2' in line for line in said), said)
        self.assertEqual(sum(line.startswith('WARNING W2: ') and 'TOY_A_V1' in line for line in said), 1,
                         'said once (W2-N01), and once more among the warnings said again')
        self.assertEqual(fx.files_under(tree), whole)

    def test_a_start_that_differs_from_the_record_is_a_plain_notice_and_is_not_put_back(self):
        tree = self.tree()
        fx.run_job(tree)
        recorded = method_flags.status_of(fx.method_folder(tree, 'E_901', 'TOY_A_V1'), GAME).eligible_from
        fx.set_in_place(tree, 'E_901', 'TOY_A_V1', 1150)
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, 'a notice leaves the run clean')
        notice = next(line for line in said if line.startswith(f'WARNING W3: {GAME}: E_901/TOY_A_V1: its start'))
        self.assertIn(f'the record: counted from draw {recorded}, a start draw of {recorded - 1}; the file now: a '
                      f'start draw of 1150', notice)
        self.assertIn('It is not put back', notice)
        self.assertEqual(method_flags.status_of(fx.method_folder(tree, 'E_901', 'TOY_A_V1'), GAME).eligible_from,
                         1151, 'the file as it now stands governs')
        code, said = fx.run_job(tree)
        self.assertFalse(any('W3' in line for line in said), 'the new record shows the state as it now is')

    def test_a_retirement_removed_by_hand_is_a_plain_notice(self):
        tree = self.tree()
        retired = fx.method_folder(tree, 'E_901', 'TOY_A_V1') / method_flags.RETIRED_NAME
        method_flags.write_flag(retired, {f'retired_from_{GAME}': '1155'}, 'retired')
        fx.run_job(tree)
        retired.unlink()
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        self.assertTrue(any(line.startswith(f'WARNING W3: {GAME}: E_901/TOY_A_V1: its retirement differs') and
                            'the record: retired from draw 1155; the file now: no retirement' in line
                            for line in said), said)

    def test_a_file_that_cannot_be_reached_stops_its_game_and_nothing_of_it_is_changed(self):
        tree = self.tree()
        fx.run_job(tree)
        whole = fx.files_under(tree)
        path = list_path(tree, 'TOY_A_V1')
        with unreachable(path):
            code, said = fx.run_job(tree)
        self.assertEqual(code, 1, said)
        self.assertTrue(any(line.startswith(f'{GAME}: STOPPED: {GAME}: stored work cannot be reached') and
                            str(path) in line for line in said), said)
        self.assertEqual(fx.files_under(tree), whole, 'nothing of the game was deleted or changed')

    def test_when_the_whole_tree_is_to_be_deleted_a_file_that_cannot_be_reached_refuses_the_job_first(self):
        tree = self.tree()
        fx.run_job(tree)
        code_identity.store_fingerprint(tree, '0' * 64)                 # as if the engine had changed
        whole = fx.files_under(tree)
        marker = (tree / variant_lists.RESEARCH_FOLDER / code_identity.STORED_NAME).read_bytes()
        with unreachable(list_path(tree, 'TOY_B_V1', 'scores')):
            code, said = fx.run_job(tree)
        self.assertEqual(code, 2, said)
        refusal = "REFUSED: the whole tree's stored work is to be deleted"
        self.assertTrue(any(line.startswith(refusal) for line in said), said)
        self.assertEqual(fx.files_under(tree), whole, 'nothing was deleted')
        self.assertEqual((tree / variant_lists.RESEARCH_FOLDER / code_identity.STORED_NAME).read_bytes(), marker)

    def test_a_foreign_methods_list_or_the_engines_marker_that_cannot_be_reached_refuses_a_whole_deletion(self):
        tree = self.tree()
        fx.run_job(tree)
        code_identity.store_fingerprint(tree, '0' * 64)                 # as if the engine had changed
        foreign = variant_lists.variant_list_paths(tree, GAME, 'E_999', 'GONE_V1')[0]
        foreign.parent.mkdir(parents=True)
        foreign.write_bytes(b'a method not in this tree\r\n')
        whole = fx.files_under(tree)
        marker_path = tree / variant_lists.RESEARCH_FOLDER / code_identity.STORED_NAME
        for path in (foreign, marker_path):
            with self.subTest(path.name), unreachable(path):
                code, said = fx.run_job(tree)
                self.assertEqual(code, 2, said)
                self.assertTrue(any(line.startswith('REFUSED: ') and str(path) in line for line in said), said)
                self.assertEqual(fx.files_under(tree), whole, 'nothing was deleted, the marker left as it is')

    def test_an_ordinary_one_game_job_never_looks_at_the_other_game_and_ov1_alone_is_stored_work(self):
        """The reviewer's B2-B04-R1: with the engine's marker as it should be and no --rebuild-all, an unreadable
        folder of the game not worked does not stop the job; with no marker, OV-1 files alone are stored work."""
        tree = self.tree()
        fx.run_job(tree, games=(GAME, OTHER))
        other_folder = tree / variant_lists.RESEARCH_FOLDER / OTHER / variant_lists.VARIANTS_FOLDER
        real = os.scandir

        def scandir(target='.'):
            """The real scandir, except for the other game's folder of method results."""
            if Path(target) == other_folder:
                raise PermissionError(13, 'Permission denied', str(target))
            return real(target)
        with mock.patch.object(os, 'scandir', scandir):
            code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        research = tree / variant_lists.RESEARCH_FOLDER
        for game_id in (GAME, OTHER):
            for folder in (research / game_id / variant_lists.VARIANTS_FOLDER).glob('*'):
                shutil.rmtree(folder)
        (research / code_identity.STORED_NAME).unlink()
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        self.assertTrue(any(line.startswith('REBUILD: everything, in both games') and 'nothing says which engine'
                            in line for line in said), said)

    def test_a_record_of_another_form_is_not_used_and_a_list_that_appeared_since_is_a_change(self):
        tree = self.tree()
        fx.run_job(tree)
        path = science_identity.identity_path(tree, GAME)
        record = json.loads(path.read_bytes())
        method = next(one for one in record['methods'] if one['identity'] == 'E_901/TOY_A_V1')
        method['counted_from'] = 'x'
        path.write_bytes(json.dumps(record).encode('ascii'))
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        self.assertIn(f'{GAME}: its last record cannot be used: the files as they stand are read as usual.', said)
        record = json.loads(path.read_bytes())
        next(one for one in record['methods'] if one['identity'] == 'E_901/TOY_A_V1')['forecasts'] = None
        path.write_bytes(json.dumps(record).encode('ascii'))
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        self.assertTrue(any(line.startswith(f'WARNING W2: {GAME}: E_901/TOY_A_V1: its forecasts list was changed '
                                            f'outside a job') for line in said), said)

    def test_a_start_or_retirement_file_that_cannot_be_read_is_a_w3_and_a_reason_is_never_added(self):
        tree = self.tree()
        folder = fx.method_folder(tree, 'E_901', 'TOY_A_V1')
        method_flags.write_flag(folder / method_flags.IN_PLACE_NAME, {'fingerprint': 'not one',
                                                                      f'in_place_since_{GAME}': '1150'}, 'start')
        retired = fx.method_folder(tree, 'E_901', 'TOY_B_V1') / method_flags.RETIRED_NAME
        method_flags.write_flag(retired, {f'retired_from_{OTHER}': 'soon'}, 'retired')
        before = retired.read_bytes()
        code, said = fx.run_job(tree)
        self.assertEqual(code, 1, 'a method passed over leaves the run not clean')
        self.assertTrue(any(line.startswith(f'WARNING W3: {GAME}: E_901/TOY_A_V1: its IN_PLACE_SINCE') and
                            'could not be read and was written afresh' in line for line in said), said)
        self.assertTrue(any(line.startswith(f'WARNING W3: {GAME}: E_901/TOY_B_V1 is passed over, its work kept') and
                            'Retire_Method.bat or Reinstate_Method.bat' in line for line in said), said)
        self.assertEqual(retired.read_bytes(), before, 'nothing written until it is settled')
        method_flags.write_flag(retired, {f'retired_from_{OTHER}': '1200'}, 'retired')
        fx.run_job(tree)
        pairs = method_flags.read_flag(retired)
        self.assertEqual(list(pairs), [f'retired_from_{OTHER}', f'retired_from_{GAME}'], 'no reason added')
        self.assertTrue(pairs[f'retired_from_{GAME}'].isdigit())

    def test_an_engine_change_is_compared_first_and_not_reported_as_a_change_outside_a_job(self):
        tree = self.tree()
        fx.run_job(tree)
        code_identity.store_fingerprint(tree, '0' * 64)
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said)
        self.assertTrue(any(line.startswith('REBUILD: everything, in both games') for line in said), said)
        self.assertFalse(any('W2' in line or 'W3' in line for line in said), said)


if __name__ == '__main__':
    unittest.main()
