"""Tests of the roster and of the acceptance of a game's stored science for a results database (R-052).

Each test makes an invented tree with the engine's own fixtures (invented draws, toy methods), runs the real
research job in it without the updater, and then looks at what db_acceptance says; a refusal is shown by planting
the fault it must find (doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md, RAT-193, section 7.1 steps
2 and 3; the coverage paper v0.5, sections 2.0 and 6). No real tree, result or job log is read.

Which of the project's own modules it uses
    db_acceptance (DB/system/)        the roster and the acceptance under test
    research_fixtures (tests/)        invented trees and the job run in them
    research.method_flags, research.variant_lists, research.science_identity, research.research_job
                                      to plant a retirement, a job log line and an identity as the job writes them
    file_form (deploy/)               the project's checker of a file's form

What uses it
    The project's test suite.
"""
import json
import shutil
import sys
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
for _folder in ('src', 'src/methods', '.', 'DB/system', 'infrastructure/deploy', 'tests'):
    if str(REPOSITORY_ROOT / _folder) not in sys.path:
        sys.path.insert(0, str(REPOSITORY_ROOT / _folder))

import db_acceptance                                        # noqa: E402  (after the path lines above)
import file_form                                            # noqa: E402
import research_fixtures as fx                              # noqa: E402
from research import method_flags, research_job, science_identity     # noqa: E402
from research import variant_lists as lists                 # noqa: E402

GAME, OTHER = 'POWERBALL', 'OZLOTTO'
LAST = fx.LAST_AT_START
A, B = 'E_901/TOY_A_V1', 'E_901/TOY_B_V1'


def log_path(tree: Path) -> Path:
    return tree / research_job.JOB_LOG


def log_records(tree: Path) -> list:
    return [json.loads(line) for line in log_path(tree).read_bytes().decode('utf-8').split('\r\n') if line]


def write_log(tree: Path, records: list) -> None:
    """Write a job log whole, each record as the job writes a line."""
    log_path(tree).write_bytes(b''.join(lists.record_bytes(record) for record in records))


def change_last_entry(tree: Path, change) -> None:
    """Alter the job log's last line in place; change is called with its record."""
    records = log_records(tree)
    change(records[-1])
    write_log(tree, records)


class AFinishedTree(fx.JobCase):
    """Trees whose last job finished: what is accepted, who is included, and that nothing is changed."""

    def finished(self, **options) -> Path:
        tree = self.tree(**options)
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, said[-3:])
        return tree

    def test_a_tree_whose_job_finished_is_accepted_with_its_roster_and_nothing_in_it_is_changed(self):
        tree = self.finished()
        before = fx.files_under(tree, folder='.', leave_out=())
        found = db_acceptance.accept(tree, GAME, 'DEV')
        self.assertEqual(found.refusals, [])
        self.assertTrue(found.accepted)
        self.assertEqual([variant.identity for variant in found.roster.included], [A, B])
        self.assertEqual((found.roster.omitted, found.roster.faults, found.shown), ((), (), []))
        self.assertEqual(found.records.results.last_draw, LAST)
        self.assertEqual(found.identity['results']['last_draw'], LAST)
        self.assertEqual(found.job_entry['games'], [GAME])
        self.assertIsNotNone(found.exploratory)
        self.assertEqual(fx.files_under(tree, folder='.', leave_out=()), before, 'looking changed a file')

    def test_a_retired_variant_one_of_the_other_game_and_results_with_no_software_are_left_out_and_named(self):
        tree = self.tree(variants=('TOY_A_V1', 'TOY_B_V1', 'TOY_C_V1'))
        self.add_variant(tree, 'TOY_D_V1', games=(OTHER,))
        method_flags.write_retired(fx.method_folder(tree, 'E_901', 'TOY_B_V1'), {GAME: LAST - 2}, 'invented')
        self.assertEqual(fx.run_job(tree)[0], 0)
        shutil.rmtree(fx.method_folder(tree, 'E_901', 'TOY_C_V1'))          # its results stay; its software is gone
        roster = db_acceptance.roster_of(tree, GAME, 'DEV')
        self.assertEqual([variant.identity for variant in roster.included], [A])
        self.assertEqual(roster.omitted, ((B, db_acceptance.RETIRED), ('E_901/TOY_C_V1', db_acceptance.NO_SOFTWARE),
                                          ('E_901/TOY_D_V1', db_acceptance.OTHER_GAME)))
        self.assertEqual(roster.faults, ())
        other = db_acceptance.roster_of(tree, OTHER, 'DEV')
        self.assertEqual([variant.identity for variant in other.included], ['E_901/TOY_D_V1'])
        self.assertIn((B, db_acceptance.RETIRED), other.omitted, 'retired means retired in both games')

    def test_a_retirement_file_with_no_draw_for_the_game_still_retires_and_an_empty_one_too(self):
        tree = self.finished()
        (fx.method_folder(tree, 'E_901', 'TOY_A_V1') / method_flags.RETIRED_NAME).write_bytes(b'')
        method_flags.write_retired(fx.method_folder(tree, 'E_901', 'TOY_B_V1'), {OTHER: 1500}, 'invented')
        roster = db_acceptance.roster_of(tree, GAME, 'DEV')
        self.assertEqual((roster.included, roster.faults), ((), ()))
        self.assertEqual(roster.omitted, ((A, db_acceptance.RETIRED), (B, db_acceptance.RETIRED)))

    def test_a_retirement_file_that_cannot_be_read_is_a_fault_never_an_omission(self):
        tree = self.finished()
        (fx.method_folder(tree, 'E_901', 'TOY_B_V1') / method_flags.RETIRED_NAME).write_bytes(
            b'retired_from_POWERBALL = soon\r\n')
        found = db_acceptance.accept(tree, GAME, 'DEV')
        self.assertEqual([variant.identity for variant in found.roster.included], [A])
        self.assertEqual(found.roster.omitted, ())
        self.assertEqual(len(found.roster.faults), 1)
        self.assertIn(f'{B}: its retirement file cannot be read', found.refusals[0])
        self.assertIn('Retire_Method.bat or Reinstate_Method.bat', found.refusals[0])
        self.assertIsNone(found.records, 'with a fault in the roster nothing else is read')
        self.assertFalse(db_acceptance.accept(tree, OTHER, 'DEV').accepted, 'the fault stops the other game too')

    def test_a_method_folder_that_fails_its_checks_is_a_fault_in_both_games(self):
        tree = self.finished()
        (fx.method_folder(tree, 'E_901', 'TOY_B_V1') / 'VARIANT.json').write_bytes(b'{"not": "a declaration"}')
        for game in (GAME, OTHER):
            found = db_acceptance.accept(tree, game, 'DEV')
            self.assertEqual(len(found.refusals), 1, game)
            self.assertIn(f'{game}: the method folder {B} fails its checks', found.refusals[0])
            self.assertNotIn((B, db_acceptance.NO_SOFTWARE), found.roster.omitted, 'it is a fault, not an omission')

    def test_a_qa_tree_answers_to_its_installed_record_and_dev_to_none(self):
        tree = self.finished(role='QA')
        found = db_acceptance.accept(tree, GAME, 'QA')
        self.assertEqual(len(found.refusals), 1)
        self.assertIn('the software in this tree is not what its installed record says', found.refusals[0])
        self.assertEqual(db_acceptance.roster_of(tree, GAME, 'DEV').faults, (), 'DEV has no record to answer to')


class WhatTheJobLogMustShow(fx.JobCase):
    """Conditions 3 and 4: the latest job that covered the game finished it cleanly at the accepted last draw."""

    def setUp(self):
        super().setUp()
        self.tree_made = self.tree()
        self.assertEqual(fx.run_job(self.tree_made)[0], 0)

    def refused(self, words: str, game: str = GAME) -> list:
        """Assert that the game is refused with these words; return the refusals."""
        found = db_acceptance.accept(self.tree_made, game, 'DEV')
        self.assertFalse(found.accepted)
        self.assertTrue(any(words in refusal for refusal in found.refusals), found.refusals)
        self.assertTrue(all(db_acceptance.PUT_RIGHT in refusal for refusal in found.refusals), 'what to do is said')
        return found.refusals

    def test_no_job_log_or_no_entry_for_the_game_refuses(self):
        log_path(self.tree_made).unlink()
        self.refused('the job log holds no research job that covered this game')
        write_log(self.tree_made, [{'started': 's', 'note': 'the backup after the job was not made: invented'}])
        self.refused('the job log holds no research job that covered this game')

    def test_an_ending_at_another_draw_or_a_game_that_stopped_or_no_ending_refuses(self):
        for ending, words in ((f'{GAME}: finished. Results on file through draw {LAST - 1}; written: nothing.',
                               f'did not finish it cleanly at draw {LAST}'),
                              (f'{GAME}: STOPPED: invented', 'The job log says: POWERBALL: STOPPED: invented'),
                              (f'{GAME}: finished with 1 methods failed. Results on file through draw {LAST}; x',
                               'finished with 1 methods failed'),
                              (None, 'it gives this game no ending')):
            with self.subTest(ending=ending):
                change_last_entry(self.tree_made, lambda entry: entry.update(endings=[ending] if ending else []))
                self.refused(words)

    def test_a_failure_that_bears_on_the_game_refuses_with_the_entrys_own_words(self):
        for text in (f'{GAME}: {A}: its forecast for draw 1150 failed: invented',
                     f'{GAME}: {A}: passed over: invented',
                     f'{GAME}: the second OV-1 series stops early: invented',
                     f'{GAME}: the results updater did not finish normally: invented'):
            with self.subTest(text=text):
                change_last_entry(self.tree_made, lambda entry: entry.update(failed=[text]))
                self.assertEqual(len(self.refused(f'The job log says: {text}')), 1)

    def test_a_failure_that_names_no_game_refuses_both_and_another_games_alone_refuses_nothing(self):
        change_last_entry(self.tree_made, lambda entry: entry.update(failed=['E_901/BROKEN_V1: passed over: invented']))
        self.refused('names no game, so it may bear on this one')
        change_last_entry(self.tree_made, lambda entry: entry.update(failed=[f'{OTHER}: {A}: passed over: invented']))
        self.assertTrue(db_acceptance.accept(self.tree_made, GAME, 'DEV').accepted)
        change_last_entry(self.tree_made, lambda entry: entry['endings'].append('THE JOB STOPPED: its worker '
                                                                                'processes failed: invented'))
        self.refused('THE JOB STOPPED: its worker processes failed')

    def test_reports_that_were_not_made_are_set_aside_and_shown_and_a_failed_backup_is_only_shown(self):
        text = f'{GAME}: the reports were not made: ReportFault: invented'
        change_last_entry(self.tree_made, lambda entry: entry.update(failed=[text]))
        records = log_records(self.tree_made)
        write_log(self.tree_made, records + [{'started': records[-1]['started'],
                                              'note': 'the backup after the job was not made: invented'}])
        found = db_acceptance.accept(self.tree_made, GAME, 'DEV')
        self.assertEqual(found.refusals, [])
        self.assertEqual(found.shown, [f'Set aside, and not a fault of the science: {text}',
                                       'Shown only, and not a fault of a game: the backup after the job was not '
                                       'made: invented'])

    def test_an_earlier_success_never_excuses_a_later_attempt_and_a_job_for_the_other_game_changes_nothing(self):
        records = log_records(self.tree_made)
        later = dict(records[-1], endings=[f'{GAME}: STOPPED by a fault; invented'])
        write_log(self.tree_made, records + [later])
        self.refused('STOPPED by a fault')
        other = dict(records[-1], games=[OTHER], endings=[f'{OTHER}: STOPPED: invented'], failed=[])
        write_log(self.tree_made, records + [other])
        self.assertTrue(db_acceptance.accept(self.tree_made, GAME, 'DEV').accepted)

    def test_a_job_log_cut_short_or_an_entry_without_its_endings_is_not_clear_evidence(self):
        whole = log_path(self.tree_made).read_bytes()
        log_path(self.tree_made).write_bytes(whole + b'{"started": "2026')
        self.refused('the job log cannot be read as clear evidence')
        log_path(self.tree_made).write_bytes(whole)
        change_last_entry(self.tree_made, lambda entry: entry.pop('endings'))
        self.refused('does not say how its games ended')


class WhatTheStoredScienceMustShow(fx.JobCase):
    """Conditions 1 and 2: the results, the identity, the files and the prevailing series."""

    def test_a_tree_with_no_finished_job_or_with_newer_results_or_a_changed_list_is_refused(self):
        tree = self.tree()
        found = db_acceptance.accept(tree, GAME, 'DEV')
        self.assertIn('the engine in this tree is not the one its stored results were made with', found.refusals[0])
        self.assertEqual(fx.run_job(tree)[0], 0)
        self.assertTrue(db_acceptance.accept(tree, GAME, 'DEV').accepted)
        kept = science_identity.identity_path(tree, GAME).read_bytes()
        science_identity.identity_path(tree, GAME).unlink()
        found = db_acceptance.accept(tree, GAME, 'DEV')
        self.assertIn('no usable record of what its stored science was made from', found.refusals[0])
        science_identity.identity_path(tree, GAME).write_bytes(kept)
        self.assertTrue(db_acceptance.accept(tree, GAME, 'DEV').accepted)
        fx.alter_list_line(lists.variant_list_paths(tree, GAME, 'E_901', 'TOY_A_V1')[1], 0,
                           lambda line: line['content']['matches']['MAIN'].update(top=7))
        found = db_acceptance.accept(tree, GAME, 'DEV')
        self.assertIn('the stored science has changed since the research job last finished', found.refusals[0])
        newer = self.tree(name='newer')
        self.assertEqual(fx.run_job(newer)[0], 0)
        fx.write_results(newer, GAME, LAST + 1, version=2)
        found = db_acceptance.accept(newer, GAME, 'DEV')
        self.assertEqual(len(found.refusals), 1)
        self.assertIn('the stored science has changed', found.refusals[0])

    def test_a_recorded_block_of_the_prevailing_series_refuses_though_the_identitys_comparison_leaves_it_out(self):
        tree = self.tree()
        self.assertEqual(fx.run_job(tree)[0], 0)
        path = science_identity.identity_path(tree, GAME)
        document = json.loads(path.read_bytes())
        document[science_identity.BLOCKED_KEY] = 'at draw 1158: invented'
        path.write_bytes(json.dumps(document).encode('ascii'))
        found = db_acceptance.accept(tree, GAME, 'DEV')
        self.assertEqual(len(found.refusals), 1)
        self.assertIn('the prevailing OV-1 series stopped early: at draw 1158: invented', found.refusals[0])

    def test_results_that_do_not_agree_with_their_ledger_are_refused(self):
        tree = self.tree()
        self.assertEqual(fx.run_job(tree)[0], 0)
        master = tree / 'source_data' / f'{GAME}_results_master.csv'
        master.write_bytes(master.read_bytes() + b'\n')
        found = db_acceptance.accept(tree, GAME, 'DEV')
        self.assertIn('the accepted results cannot be read', found.refusals[0])


class TheFilesOwnForm(fx.JobCase):

    def test_the_module_and_these_tests_are_in_their_form_and_the_module_writes_nothing(self):
        paths = ['DB/system/db_acceptance.py', 'tests/test_research_db_acceptance.py']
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
