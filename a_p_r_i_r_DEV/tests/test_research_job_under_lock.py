"""Tests of waiting for a tree's own research job without ever ending it, and of a job that works under the lock
another command holds (deploy/tree_parts.py; research/tree_lock.py).

The tests of today's Create_Tree and Install, and of the plan of an install through them, went with those
commands, removed with the settings form of the integrated design (S6 v0.3 section 1; decision log entry 1011).
The plan itself (deploy/install_tools.py) is kept for the release and its receiver, whose tests bring it back
under test (S7, build stage B2). These two mechanisms are kept for the receiver too.
"""
import _thread
import subprocess
import sys
import threading
from pathlib import Path
from unittest import mock

import research_fixtures as fx

sys.path[:0] = [str(Path(__file__).resolve().parents[1] / 'deploy')]
import tree_parts                                           # noqa: E402  (after the path line above)
from research import tree_lock                              # noqa: E402

GAME = fx.GAME


class WaitingForTheDestinationsJob(fx.JobCase):
    """No program of this project ends another process: Ctrl+C while a tree's job runs ends nothing."""

    def test_ctrl_c_while_the_job_runs_ends_no_process_and_the_wait_goes_on_until_the_job_has_ended(self):
        finished, said = self.root / 'the_job_finished.txt', []
        job = (f'import pathlib, time; time.sleep(1.2); '
               f'pathlib.Path({str(finished)!r}).write_text("by itself", encoding="ascii"); raise SystemExit(3)')
        child = subprocess.Popen([sys.executable, '-c', job])
        ended = []
        with mock.patch.object(child, 'kill', lambda: ended.append('kill')), \
                mock.patch.object(child, 'terminate', lambda: ended.append('terminate')), \
                mock.patch.object(child, 'send_signal', lambda signal: ended.append('signal')):
            threading.Timer(0.2, _thread.interrupt_main).start()       # Ctrl+C while the job is working
            code = tree_parts.wait_without_ending(child, 'QA', said.append)
        self.assertEqual((code, ended), (3, []), 'the job ended by itself, with its own exit code')
        self.assertEqual(finished.read_text(encoding='ascii'), 'by itself')
        self.assertEqual(len(said), 1, said)
        self.assertIn(f'This command ends no process: the QA tree\'s job (process {child.pid}) is still working and '
                      f'its lock is kept', said[0])

    def test_each_ctrl_c_is_answered_and_the_wait_ends_only_with_the_job(self):
        steps, said = iter([KeyboardInterrupt, subprocess.TimeoutExpired('job', 1), KeyboardInterrupt,
                            KeyboardInterrupt, subprocess.TimeoutExpired('job', 1), 0]), []

        def one_step(timeout):
            """One step of waiting: Ctrl+C pressed, the job still working, or the job ended with exit code 0."""
            self.assertEqual(timeout, tree_parts.WAIT_STEP_SECONDS)
            step = next(steps)
            if step == 0:
                return 0
            raise step() if step is KeyboardInterrupt else step

        child = mock.Mock(pid=4242, wait=one_step, kill=mock.Mock(), terminate=mock.Mock(), send_signal=mock.Mock())
        self.assertEqual(tree_parts.wait_without_ending(child, 'PROD', said.append), 0)
        self.assertEqual(len(said), 3, 'one answer for each Ctrl+C')
        self.assertTrue(all('the PROD tree\'s job (process 4242) is still working' in line for line in said))
        self.assertEqual((child.kill.called, child.terminate.called, child.send_signal.called), (False, False, False))
        self.assertIsNone(next(steps, None), 'every step was waited through')

    def test_the_job_is_started_and_waited_for_by_that_wait_and_never_by_pythons_own_run(self):
        seen = []
        read = mock.Mock(role='QA', python=Path('p'), tree_root=Path('t'))
        with mock.patch.object(tree_parts.subprocess, 'Popen', lambda command, cwd: seen.append(command) or 'child'), \
                mock.patch.object(tree_parts.subprocess, 'run', side_effect=AssertionError('it ends the child')), \
                mock.patch.object(tree_parts, 'wait_without_ending', lambda child, role, say: (child, role)):
            self.assertEqual(tree_parts.run_job_of(read, 'thekey', lambda line: None), ('child', 'QA'))
        self.assertEqual(seen[0][-4:], ['research', '--no-update', '--under-lock', 'thekey'])


class AJobUnderAnotherCommandsLock(fx.JobCase):
    """Scheme section 6, last paragraph: the destination's job works under the lock the command already holds."""

    def test_a_job_given_the_locks_key_works_under_it_and_leaves_it_in_place(self):
        tree = self.tree()
        lock_file = tree / tree_lock.RECORDS_FOLDER / tree_lock.LOCK_NAME
        with tree_lock.tree_lock(tree, 'install', 'now') as lock:
            held = lock_file.read_bytes()
            self.assertRegex(held.decode('ascii'), r'^install; started now; process \d+; key [0-9a-f]{16}\r\n$')
            code, said = fx.run_job(tree, under_lock=lock.key)
            self.assertEqual(code, 0, said)
            self.assertEqual(lock_file.read_bytes(), held, 'neither removed nor rewritten by the job')
        self.assertFalse(lock_file.exists())
        self.assertEqual(len(fx.list_lines(tree, 'E_901', 'TOY_A_V1')), fx.LAST_AT_START + 1 - fx.FIRST_TOY_TARGET + 1)

    def test_a_job_given_a_key_that_is_not_the_locks_or_no_lock_at_all_does_nothing(self):
        tree = self.tree()
        lock_file = tree / tree_lock.RECORDS_FOLDER / tree_lock.LOCK_NAME
        with tree_lock.tree_lock(tree, 'research job', 'now') as lock:
            for key in ('0' * 16, lock.key[:-1], '', 'key'):
                code, said = fx.run_job(tree, under_lock=key)
                self.assertEqual(code, 2, key)
                self.assertTrue(any('is not there or is not that command\'s lock' in line for line in said), said)
            code, said = fx.run_job(tree)
            self.assertEqual(code, 2, 'and an ordinary job is refused as ever')
            self.assertTrue(lock_file.exists())
        code, said = fx.run_job(tree, under_lock='0' * 16)
        self.assertEqual(code, 2)
        self.assertFalse(lock_file.exists(), 'a job told to work under a lock never makes one')
        self.assertFalse((tree / 'results').exists())


if __name__ == '__main__':
    import unittest
    unittest.main()
