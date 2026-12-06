"""Plant each fault the worker-spreading build guards against, one at a time, and show that the suite's new tests
catch it (RAT-154 section 8.2). Run in the cloud from a_p_r_i_r_DEV with the project's Python 3.15:
    python -I -B ../exchange/CLAUDE_WEB_TOOLS/worker_spreading_build/planted_faults.py
Each fault is an exact replacement that must match once; the file is restored after each, and its bytes are
checked afterwards. Prints one line per fault: CAUGHT or MISSED, and the count.
"""
import hashlib
import os
import subprocess
import sys
from pathlib import Path

TESTS = ['tests.test_research_processor_layout', 'tests.test_research_worker_placement']
FAULTS = [
    # the parser
    ('parser: a record past the end read', 'src/research/processor_layout.py',
     "        if size < RECORD_HEADER or offset + size > len(buffer):", "        if size < RECORD_HEADER:"),
    ('parser: overlapping masks allowed', 'src/research/processor_layout.py',
     "        if mask == 0 or mask & seen or mask & ~whole:", "        if mask == 0 or mask & ~whole:"),
    ('parser: a core across caches allowed', 'src/research/processor_layout.py',
     "        if len(holding) != 1 or core & ~holding[0]:", "        if not holding:"),
    ('parser: several groups allowed', 'src/research/processor_layout.py',
     "    if len(layout.groups) != 1:", "    if not layout.groups:"),
    # the planner
    ('planner: logical capacity first', 'src/research/processor_layout.py',
     "    for capacity in (physical, logical):", "    for capacity in (logical, physical):"),
    ('planner: core ties by the highest mask', 'src/research/processor_layout.py',
     "        choice = min(free, key=lambda core: (taken.get(core, 0), core))",
     "        choice = min(free, key=lambda core: (taken.get(core, 0), -core))"),
    ('planner: far-apart ties dropped', 'src/research/processor_layout.py',
     "                         key=lambda index: (counts[index], rank[index]))",
     "                         key=lambda index: (counts[index], index))"),
    ('planner: one-cache processors placed', 'src/research/processor_layout.py',
     "    if len(domains) < 2:", "    if len(domains) < 1:"),
    ('planner: hybrids placed', 'src/research/processor_layout.py',
     "    if len(set(layout.efficiency)) > 1:\r\n        return not_placed",
     "    if len(set(layout.efficiency)) > 9:\r\n        return not_placed"),
    ('planner: usable counts not compared', 'src/research/processor_layout.py',
     "    if usable_count is not None and usable_count != len(bits_of(usable)):", "    if False:"),
    ('planner: old words above capacity', 'src/research/processor_layout.py',
     "    words = (f'{workers} workers on {used} physical cores:", "    words = (f'{workers} workers: one per physical core:"),
    # placing one worker
    ('place: a mask outside the worker\'s allowed', 'src/research/processor_layout.py',
     "    if not entry.mask_before or entry.planned & ~entry.mask_before or entry.planned & ~own:",
     "    if not entry.mask_before or entry.planned & ~own:"),
    ('place: a bent read-back called VERIFIED', 'src/research/processor_layout.py',
     "    if entry.mask_after != entry.planned:", "    if entry.mask_after is None:"),
    ('identity: a failed read taken as a contradiction', 'src/research/processor_layout.py',
     "        entry.verdict, entry.why = NOT_PLACED, f'its handle\\'s process ID could not be read ({error})'\r\n"
     "        return False",
     "        entry.handle_pid = -1\r\n        return False"),
    # the step in the pool
    ('step: placed before the greetings', 'src/research/work_pool.py',
     "            self._settle_all('starting the workers')\r\n            self._place_all()",
     "            self._place_all()\r\n            self._settle_all('starting the workers')"),
    ('step: Ctrl+C not kept off after a contradiction', 'src/research/work_pool.py',
     "                        guard.leave_quiet = True\r\n", ""),
    ('step: the latch not called', 'src/research/work_pool.py',
     "                self.on_unproved(words)", "                pass"),
    # the suspect ending
    ('ending: terminate through a suspect', 'src/research/work_pool.py',
     "                if worker.started and worker.state != 'gone' and not worker.suspect:",
     "                if worker.started and worker.state != 'gone':"),
    ('ending: join through a suspect', 'src/research/work_pool.py',
     "            if worker.suspect:                          # its handle is not proved to be the worker's: unproved",
     "            if False:"),
    # the latch in the lock and the jobs
    ('lock: keep_now does not keep', 'src/research/tree_lock.py',
     "        self.kept = True\r\n        return append_kept_mark(self.path)", "        return append_kept_mark(self.path)"),
    ('lock: held lock not marked at once', 'src/research/tree_lock.py',
     "        return append_kept_mark(self.path)\r\n\r\n    def __exit__(self, kind=None, *exc):\r\n"
     "        \"\"\"Leave the lock where it is",
     "        return ''\r\n\r\n    def __exit__(self, kind=None, *exc):\r\n        \"\"\"Leave the lock where it is"),
    ('research job: a Ctrl+C after a contradiction is an ordinary stop', 'src/research/research_job.py',
     "        if unproved.words:                      # a Ctrl+C after a contradiction never makes an ordinary stop",
     "        if False:"),
    ('research job: the log written after a contradiction', 'src/research/research_job.py',
     "    if job.unproved is not None and job.unproved.words:\r\n        return\r\n",
     ""),
    ('research job: the backup made after a contradiction', 'src/research/research_job.py',
     "    if job.unproved is not None and job.unproved.words:\r\n        return False\r\n", ""),
    ('research job: APPLIED not said after a failed start', 'src/research/research_job.py',
     "            say_applied(job, False)             # the start failed part way", "            pass"),
    ('reports: a Ctrl+C after a contradiction is an ordinary stop', 'src/reporting/report_job.py',
     "        if unproved.words:                      # a Ctrl+C after a contradiction never makes an ordinary stop",
     "        if False:"),
    ('settings: any spread word accepted', 'src/research/settings.py',
     "        if spread not in SPREAD_VALUES:", "        if False:"),
]


def main() -> int:
    caught = 0
    for name, relative, old, new in FAULTS:
        path = Path(relative)
        original = path.read_bytes()
        text = original.decode('utf-8')
        if text.count(old) != 1:
            print(f'NOT APPLIED ({text.count(old)} matches): {name}')
            return 2
        path.write_bytes(text.replace(old, new).encode('utf-8'))
        try:
            run = subprocess.run([sys.executable, '-B', '-m', 'unittest', *TESTS], capture_output=True, text=True,
                                 env=dict(os.environ, PYTHONPATH=os.pathsep.join(['src', 'src/methods', 'tests'])),
                                 timeout=600)
        finally:
            path.write_bytes(original)
        assert hashlib.sha256(path.read_bytes()).digest() == hashlib.sha256(original).digest()
        missed = run.returncode == 0
        caught += not missed
        print(f'{"MISSED" if missed else "CAUGHT"}: {name}', flush=True)
    print(f'{caught} of {len(FAULTS)} planted faults caught')
    return 0 if caught == len(FAULTS) else 1


if __name__ == '__main__':
    sys.exit(main())
