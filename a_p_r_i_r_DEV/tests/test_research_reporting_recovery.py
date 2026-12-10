"""Tests of the reports' two changes in the integrated design: a moved tree, and a lost record of what was asked for.

What this file is for
    Each test makes an invented tree, runs the research job (which makes the reports, LAST), and proves one rule of
    the integrated design's section S4 v0.4 (RAT-163), on invented draws only: the tree's folder path no longer
    makes reports stale, so a moved tree makes nothing again; a lost or unreadable record of what was asked for,
    with earlier reports on disk (a ranking report, or a workbook alone), makes every ranking report (ALL) and a
    workbook again for each draw that had one; with no evidence at all, what was asked for is made and the run
    names the commands that bring back the rest, without claiming that anything was lost.

Which part of the design it tests
    exchange/Claude_Integrated_Design_S4_The_Reports_v0_4_20261211.md section 2, items 1 and 2; REQ-11, REQ-12;
    and the limit the owner accepted with RAT-163.

Which of the project's own modules it uses
    reporting.report_job       what is tested: the plan of a run
    reporting.inventory        the record of what was asked for
    reporting.ranking_reports  the names of the ranking files and workbooks
    research_fixtures          invented trees, results, toy methods and the research job
    test_research_reporting_job  its helpers: run_reports, command, reports_folder, held, ranked_draws

What uses it
    The test suite.
"""
import shutil
import unittest

import research_fixtures as fx
from reporting import inventory, ranking_reports, report_job
from test_research_reporting_job import command, held, ranked_draws, reports_folder, run_reports


class AMovedTree(fx.JobCase):
    """Item 1: the folder path is noted but not compared."""

    def test_a_moved_tree_makes_no_ranking_report_again(self):
        """After a move (the folder renamed, the settings written for the new place) the ranking reports are
        current and none is made again. (The next-draw and OV-1 print-outs and the README are written at every
        run, as today, and so name the place they were last made at.)"""
        tree = self.tree()
        fx.run_job(tree)
        before = {path.relative_to(reports_folder(tree)).as_posix(): path.read_bytes()
                  for path in (reports_folder(tree) / ranking_reports.RANKINGS_FOLDER).rglob('*') if path.is_file()}
        moved = tree.with_name(tree.name.replace('tree', 'moved'))
        shutil.move(str(tree), str(moved))
        settings = fx.settings_text('DEV', fx.places_around(moved, 'DEV'))
        (moved / 'ENVIRONMENT.ini').write_text(settings, encoding='utf-8')
        code, said = run_reports(moved, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertFalse(any('stale' in line for line in said), said)
        after = {path.relative_to(reports_folder(moved)).as_posix(): path.read_bytes()
                 for path in (reports_folder(moved) / ranking_reports.RANKINGS_FOLDER).rglob('*') if path.is_file()}
        differ = sorted(name for name in before if after.get(name) != before[name])
        self.assertEqual(differ, [], 'every ranking report keeps the origin it was made at; none is made again')

    def test_another_role_still_makes_every_report_again(self):
        """The role is still compared: reports made in another role are made again (planted in the record)."""
        tree = self.tree()
        fx.run_job(tree)
        path = inventory.inventory_path(reports_folder(tree))
        path.write_bytes(path.read_bytes().replace(b'"DEV"', b'"PROD"', 1))
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertTrue(any("the tree's role changed" in line for line in said), said)


class ALostRecord(fx.JobCase):
    """Item 2: the record of what was asked for is missing or cannot be read."""

    def history(self):
        """A tree reported through several draws, with draw 1152's workbook asked for. Returns the tree."""
        tree = self.tree()
        fx.run_job(tree)
        fx.write_results(tree, fx.GAME, fx.LAST_AFTER_NEW)
        fx.run_job(tree)
        code, said = command(tree, 'DRAW', '1152', '--game', fx.GAME)
        self.assertEqual(code, report_job.EXIT_DONE, said)
        return tree

    def workbook_draws(self, tree) -> set:
        """The draws whose workbook is on disk."""
        return {int(path.parent.name[1:]) for path in
                (reports_folder(tree) / ranking_reports.RANKINGS_FOLDER).rglob('*.xlsx')}

    def test_a_missing_record_with_reports_on_disk_makes_all_and_the_workbooks_found(self):
        """Reports on disk are evidence: ALL is made, and the workbooks of the draws that had one."""
        tree = self.history()
        self.assertEqual(self.workbook_draws(tree), {1152, fx.LAST_AFTER_NEW})
        inventory.inventory_path(reports_folder(tree)).unlink()
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertTrue(any('earlier reports are on disk: every ranking report is made (ALL)' in line
                            for line in said), said)
        noted = held(tree)
        self.assertTrue(noted.complete)
        self.assertEqual(noted.workbooks_asked, {1152})
        self.assertEqual(ranked_draws(tree)[-1], fx.LAST_AFTER_NEW)
        self.assertGreater(len(ranked_draws(tree)), 3, 'every scored draw is reported')
        self.assertEqual(self.workbook_draws(tree), {1152, fx.LAST_AFTER_NEW})

    def test_an_unreadable_record_is_treated_the_same_and_named(self):
        """A record that cannot be read: the same, and the fault is named (planted)."""
        tree = self.history()
        inventory.inventory_path(reports_folder(tree)).write_bytes(b'not an inventory\r\n')
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertTrue(any('the inventory cannot be read' in line and 'is unreadable' in line for line in said),
                        said)
        self.assertTrue(held(tree).complete)

    def test_a_workbook_alone_is_evidence(self):
        """Only one workbook survives (every other report and the status file deleted): it is still evidence."""
        tree = self.history()
        folder = reports_folder(tree)
        keep = folder / ranking_reports.workbook_name(fx.GAME, 1152)
        for path in sorted(folder.rglob('*'), reverse=True):
            if path.is_file() and path != keep:
                path.unlink()
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertTrue(held(tree).complete)
        self.assertIn(1152, held(tree).workbooks_asked)

    def test_a_whole_folder_deleted_makes_what_was_asked_and_names_the_remedies(self):
        """No evidence at all: LAST is made, and the run names ALL, ALL --workbooks and DRAW n for the game,
        without claiming that anything was lost (the limit the owner accepted, RAT-163)."""
        tree = self.history()
        shutil.rmtree(reports_folder(tree))
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertEqual(ranked_draws(tree), [fx.LAST_AFTER_NEW])
        note = next(line for line in said if 'No earlier report record' in line)
        for words in ('the ordinary LAST reports is being made', f'Run_Reports.bat ALL --game {fx.GAME}',
                      f'Run_Reports.bat ALL --workbooks --game {fx.GAME}', f'Run_Reports.bat DRAW n --game {fx.GAME}'):
            self.assertIn(words, note)
        self.assertNotIn('lost', note.lower())

    def test_all_with_workbooks_brings_back_every_workbook(self):
        """The remedy the warning names works: ALL --workbooks makes a workbook for every scored draw."""
        tree = self.history()
        shutil.rmtree(reports_folder(tree))
        code, said = command(tree, 'ALL', '--workbooks', '--game', fx.GAME)
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertTrue(any('every ranking report (ALL) with a workbook for every scored draw are being made' in line
                            for line in said), said)
        self.assertEqual(self.workbook_draws(tree), set(ranked_draws(tree)))
        self.assertIn(1152, self.workbook_draws(tree))


if __name__ == '__main__':
    unittest.main()
