"""Tests of the look at the memory (DB/PCF/pcf_memory.py): what it says, that a growing worker shows, and a system that does not tell."""
import os
import subprocess
import sys
import unittest
from unittest import mock

import pcf_fixtures                                                     # noqa: F401  (it sets the import path)
import pcf_memory
from research.work_pool import Workers


def grow(more: int) -> int:
    """Work that keeps a million bytes more each time, as a leak would. Returns what it was given."""
    KEPT.append(bytearray(b'x') * (1_000_000 * more))
    return more


KEPT = []


class TheLook(unittest.TestCase):

    def test_what_a_process_takes_for_itself_is_seen(self):
        # in a program of its own: what the tests before this one gave back could be used again here, and nothing would grow
        said = subprocess.run([sys.executable, '-c', 'import pcf_memory; before = pcf_memory.own_memory(); kept = bytearray(b"x") * '
                               '60_000_000; print(pcf_memory.own_memory() - before)'], capture_output=True, text=True, check=True,
                              env=os.environ | {'PYTHONPATH': os.pathsep.join(sys.path)})
        self.assertTrue(58e6 < int(said.stdout) < 70e6, said.stdout)

    def test_a_worker_that_keeps_more_after_each_task_shows_by_its_last_figure(self):
        memory = pcf_memory.Memory(True)
        sys.path.insert(0, os.path.dirname(__file__))
        self.addCleanup(sys.path.remove, os.path.dirname(__file__))
        with Workers(2) as workers:
            tasks = [memory.task('test_pcf_memory', 'grow', (20,), str(one)) for one in range(12)]
            self.assertEqual([memory.taken(reply.value) for _, reply in workers.run(iter(tasks), 'growing', 12)], [20] * 12)
        of_workers = {process: sizes for process, sizes in memory.seen.items() if process != os.getpid()}
        self.assertEqual((len(of_workers), sum(map(len, of_workers.values()))), (2, 12))
        for sizes in of_workers.values():
            self.assertGreater(sizes[-1] - sizes[0], 19e6 * (len(sizes) - 1))
            self.assertEqual(max(sizes), sizes[-1])

    def test_it_says_first_last_and_most_of_each_process_by_the_same_measure(self):
        with mock.patch.object(pcf_memory, 'own_memory', side_effect=[50e6, 410e6, 61e6]):
            memory = pcf_memory.Memory(True)
            memory.look()
            memory.look()
        self.assertEqual(memory.taken(('its work', 7, 1234.4e6)), 'its work')
        self.assertEqual(memory.lines()[1:3], [
            f'  this program, process {os.getpid()}: 50 at first, 61 at the last, 410 at the most; 3 looks.',
            '  a worker, process 7: 1,234 at first, 1,234 at the last, 1,234 at the most; 1 looks.'])

    def test_a_system_that_does_not_tell_stops_nothing(self):
        for fault in (OSError('no such file'), ValueError('not a number')):
            with mock.patch.object(pcf_memory, 'PAGES') as pages, mock.patch.object(pcf_memory.sys, 'platform', 'linux'):
                pages.read_text.side_effect = fault
                memory = pcf_memory.Memory(True)
                self.assertEqual(memory.lines()[1], f'  this program, process {os.getpid()}: the system does not tell it.')

    def test_switched_off_it_looks_at_nothing_and_hands_the_work_on_as_it_is(self):
        with mock.patch.object(pcf_memory, 'own_memory', side_effect=AssertionError):
            memory = pcf_memory.Memory(False)
            memory.look()
            task = memory.task('pcf_draw', 'work', (1, 2), 'a draw')
        self.assertEqual((task.module, task.function, task.args, task.label), ('pcf_draw', 'work', (1, 2), 'a draw'))
        self.assertEqual((memory.taken('its work'), memory.lines()), ('its work', []))


if __name__ == '__main__':
    unittest.main()
