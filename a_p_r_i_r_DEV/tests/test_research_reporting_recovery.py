"""Tests of the reports' two changes in the integrated design: a moved tree, and a lost record of what was asked for.

What this file is for
    Each test makes an invented tree, runs the research job (which makes the reports, LAST), and proves one rule of
    the integrated design's section S4 v0.4 (RAT-163), on invented draws only: the tree's folder path no longer
    makes reports stale, so a moved tree makes nothing again; a lost or unreadable record of what was asked for,
    with earlier reports on disk (a ranking report, or a workbook alone), makes every ranking report (ALL) and a
    workbook again for each draw that had one; with no evidence at all, what was asked for is made and the run
    names the commands that bring back the rest, without claiming that anything was lost. Each is said as the
    warning W4. Only a workbook of a scored draw, by its exact name, is evidence of a draw; an inventory whose
    fields are not of their plain kinds is read as lost; one that cannot be reached is a fault, never rewritten.
    Item 3: a lost or unreadable status file (made_times.csv) is written afresh, the report files kept from
    earlier runs listed with the making time "unknown", with the warning W4.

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
import json
import shutil
import unittest
from unittest import mock

import research_fixtures as fx
from reporting import inventory, printouts, ranking_reports, report_job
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
        shutil.move(str(tree), str(moved))                  # its settings name no folder: nothing to rewrite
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
        self.assertTrue(any(line.startswith('WARNING W4: ') and 'earlier ranking reports are on disk: every '
                            'ranking report is made (ALL), with a workbook again for the 1 earlier draw' in line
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
        note = next(line for line in said if 'no earlier reports were found' in line)
        self.assertTrue(note.startswith('WARNING W4: '), note)
        for words in ('the ordinary LAST reports are being made', f'Run_Reports.bat ALL --game {fx.GAME}',
                      f'Run_Reports.bat ALL --workbooks --game {fx.GAME}', f'Run_Reports.bat DRAW n --game {fx.GAME}'):
            self.assertIn(words, note)
        self.assertNotIn('lost', note.lower())

    def test_status_file_alone_does_not_claim_ranking_reports_on_disk(self):
        """The status file alone is evidence, and the warning says that, not that ranking reports are on disk."""
        tree = self.history()
        shutil.rmtree(reports_folder(tree) / ranking_reports.RANKINGS_FOLDER)
        inventory.inventory_path(reports_folder(tree)).unlink()
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        note = next(line for line in said if 'REPORT_INVENTORY.json) is missing' in line)
        self.assertIn('status file (made_times.csv) shows the game was reported before', note)
        self.assertNotIn('ranking reports are on disk', note)
        self.assertTrue(held(tree).complete)

    def test_only_a_scored_draws_workbook_by_its_name_is_evidence_of_a_draw(self):
        """Files under the rankings folder that are not a workbook of a scored draw by its exact name (an owner's
        notes.xlsx, a file in a folder of his own, Excel's lock file) never break the run and never count."""
        tree = self.history()
        rankings = reports_folder(tree) / ranking_reports.RANKINGS_FOLDER
        (rankings / 'misc').mkdir()
        for name in ('notes.xlsx', 'misc/foo.xlsx', 'd01151/~$rank_POWERBALL_d01151.xlsx'):
            (rankings / name).parent.mkdir(parents=True, exist_ok=True)
            (rankings / name).write_bytes(b'not a workbook')
        inventory.inventory_path(reports_folder(tree)).unlink()
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertEqual(held(tree).workbooks_asked, {1152})

    def test_an_inventory_with_fields_of_the_wrong_kind_is_read_as_lost(self):
        """An inventory that is JSON of the right form but with a field of the wrong kind (made_from null) is read
        as lost, with the warning, not a crash later in the run (planted)."""
        tree = self.history()
        path = inventory.inventory_path(reports_folder(tree))
        good = path.read_bytes()
        path.write_bytes(good.replace(b'"made_from": {', b'"made_from": null, "x": {', 1))
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertTrue(any('"made_from" is not a dict' in line and 'is unreadable' in line for line in said), said)
        self.assertTrue(held(tree).complete)
        # A list's descriptor of the wrong kind (a number where [size, sha256] or null belongs): the same
        # (the reviewer's B1-B03-R1).
        document = json.loads(good)
        identity = sorted(document['lists'])[0]
        document['lists'][identity]['forecasts'] = 7
        path.write_bytes(json.dumps(document).encode('ascii'))
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertTrue(any('"lists" is not a map' in line and 'is unreadable' in line for line in said), said)
        self.assertTrue(held(tree).complete)

    def test_an_inventory_that_cannot_be_reached_is_never_rewritten(self):
        """An inventory that cannot be read for a fault of the disk or permissions (mocked) is not taken as lost:
        the game's reports are not made and the inventory is left as it is. A folder where it should be: the same."""
        tree = self.history()
        path = inventory.inventory_path(reports_folder(tree))
        before = path.read_bytes()
        real_read = type(path).read_bytes

        def read_bytes(self_path):
            """The real read, except for the inventory, which cannot be reached."""
            if self_path == path:
                raise PermissionError(13, 'Permission denied', str(self_path))
            return real_read(self_path)

        with mock.patch.object(type(path), 'read_bytes', read_bytes):
            code, said = run_reports(tree, (fx.GAME,))
        self.assertNotEqual(code, report_job.EXIT_DONE, said)
        self.assertTrue(any('THE REPORTS WERE NOT MADE (PermissionError' in line for line in said), said)
        self.assertEqual(path.read_bytes(), before)
        path.unlink()
        path.mkdir()
        code, said = run_reports(tree, (fx.GAME,))
        self.assertNotEqual(code, report_job.EXIT_DONE, said)
        self.assertTrue(any('is there but is not an ordinary file' in line for line in said), said)
        self.assertTrue(path.is_dir())

    def test_all_with_workbooks_brings_back_every_workbook(self):
        """The remedy the warning names works: ALL --workbooks makes a workbook for every scored draw."""
        tree = self.history()
        shutil.rmtree(reports_folder(tree))
        code, said = command(tree, 'ALL', '--workbooks', '--game', fx.GAME)
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertTrue(any('every ranking report (ALL) with a workbook for every scored draw is being made' in line
                            for line in said), said)
        self.assertEqual(self.workbook_draws(tree), set(ranked_draws(tree)))
        self.assertIn(1152, self.workbook_draws(tree))


class ALostStatusFile(fx.JobCase):
    """Item 3: the status file of making times (made_times.csv) is missing or cannot be read."""

    def times(self, tree) -> dict:
        """made_times.csv as {file: (made, status)}."""
        path = reports_folder(tree) / printouts.MADE_TIMES_NAME
        rows = path.read_bytes().decode('utf-8').splitlines()
        self.assertEqual(rows[0], printouts.TIMES_HEADER)
        return {row.split(',')[0]: tuple(row.split(',', 2)[1:]) for row in rows[1:]}

    def test_an_unreadable_status_file_is_written_afresh(self):
        """A status file that is not project text (a NUL in it) is written afresh in the standard form: files
        written now carry their time, files kept from earlier runs "unknown", every one current; with W4."""
        tree = self.tree()
        fx.run_job(tree)
        path = reports_folder(tree) / printouts.MADE_TIMES_NAME
        path.write_bytes(b'file,made,status\r\nREADME.txt,2026\x00\r\n')
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        note = next(line for line in said if 'made_times.csv could not be read' in line)
        self.assertTrue(note.startswith(f'WARNING W4: {fx.GAME}: '), note)
        times = self.times(tree)
        self.assertNotIn(b'\x00', path.read_bytes())
        self.assertTrue(path.read_bytes().endswith(b'\r\n'))
        self.assertIn(('unknown', 'current'), times.values(), 'kept files: time unknown, current')
        self.assertEqual({status for _, status in times.values()}, {'current'})
        on_disk = {p.relative_to(reports_folder(tree)).as_posix() for p in reports_folder(tree).rglob('*')
                   if p.is_file() and p.name not in printouts.NOT_REPORTS}
        self.assertEqual(set(times), on_disk, 'one row for each report file')

    def test_a_missing_status_file_with_reports_on_disk_lists_them_unknown(self):
        """A status file deleted while the reports stay: written afresh, kept files "unknown", with W4; the next
        run, whose record is whole again, says nothing of it."""
        tree = self.tree()
        fx.run_job(tree)
        (reports_folder(tree) / printouts.MADE_TIMES_NAME).unlink()
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertTrue(any(line.startswith('WARNING W4: ') and 'made_times.csv was missing' in line
                            for line in said), said)
        self.assertIn(('unknown', 'current'), self.times(tree).values())
        code, said = run_reports(tree, (fx.GAME,))
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertFalse(any('made_times.csv' in line and 'W4' in line for line in said), said)

    def test_a_missing_status_file_is_warned_of_even_when_every_file_is_dated_again(self):
        """The reviewer's batch 2 reading: with earlier reporting known (the inventory was there), a status file
        deleted while ALL makes every report again is still a loss, said (W4), with no file dated unknown."""
        tree = self.tree()
        fx.run_job(tree)
        (reports_folder(tree) / printouts.MADE_TIMES_NAME).unlink()
        code, said = command(tree, 'ALL', '--workbooks', '--game', fx.GAME)
        self.assertEqual(code, report_job.EXIT_DONE, said)
        self.assertTrue(any(line.startswith('WARNING W4: ') and 'made_times.csv was missing' in line
                            for line in said), said)

    def test_a_job_says_the_reports_warnings_and_both_commands_say_them_again_at_the_end(self):
        """The reviewer's B2-B06: a research job says the reports' W4 as its own warning, at once and again at its
        end, as Run_Reports.bat does; with the inventory and the status file both lost and the ranking reports
        kept, the ranking reports on disk are the evidence of earlier reporting."""
        tree = self.tree()
        fx.run_job(tree)
        inventory.inventory_path(reports_folder(tree)).unlink()
        (reports_folder(tree) / printouts.MADE_TIMES_NAME).unlink()
        code, said = fx.run_job(tree)
        self.assertEqual(code, 0, 'W4 alone leaves the run clean')
        found = [line for line in said if line.startswith('WARNING W4: ')]
        self.assertTrue(any('made_times.csv was missing' in line for line in found), said)
        for line in found:
            self.assertIn(f'WARNING (said again): W4: {line[len("WARNING W4: "):]}', said)
        inventory.inventory_path(reports_folder(tree)).unlink()
        code, said = command(tree, 'LAST', '--game', fx.GAME)
        self.assertEqual(code, report_job.EXIT_DONE, said)
        found = [line for line in said if line.startswith('WARNING W4: ')]
        self.assertTrue(found, said)
        self.assertEqual(said[-1 - len(found):-1], [f'WARNING (said again): {line[len("WARNING "):]}'
                                                    for line in found])

    def test_a_first_run_is_no_loss(self):
        """A game's first reports: no status file before, nothing kept, no warning."""
        tree = self.tree()
        code, said = fx.run_job(tree)
        self.assertFalse(any('W4' in line for line in said), said)
        self.assertNotIn('unknown', {made for made, _ in self.times(tree).values()})


if __name__ == '__main__':
    unittest.main()
