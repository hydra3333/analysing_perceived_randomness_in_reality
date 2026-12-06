"""Plant each fault the worker-spreading build guards against, one at a time, and show that the suite's new tests
catch it (RAT-154 section 8.2). Run in the cloud from a_p_r_i_r_DEV with the project's Python 3.15:
    python -I -B ../exchange/CLAUDE_WEB_TOOLS/worker_spreading_build/planted_faults.py
Each fault is an exact replacement that must match once; the file is restored after each, and its bytes are
checked afterwards. Prints one line per fault: CAUGHT or MISSED, and the count. A run that does not end within
LIMIT seconds (a fault can leave the test's own worker processes waiting, so that Python's exit waits on them) is
ended with its whole process group, which holds only that run and its own workers, and counted as CAUGHT, saying
so. `--from N` starts at the Nth fault (1-based), to continue a run that was cut short; `--only N` runs that one.
A fault caught with no test named (for example by a module that no longer imports) is reported as such: it is not
evidence and the fault must be put right.
"""
import hashlib
import os
import signal
import subprocess
import sys
from pathlib import Path

TESTS = ['tests.test_research_processor_layout', 'tests.test_research_worker_placement']
# Turn 44 (R44-B01..C04): each fault's line now also names the tests that failed, from unittest's own FAIL: and
# ERROR: lines, so that a catch by an unrelated failure would show.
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
     "            say_applied(job, False) ", "            None "),
    ('reports: a Ctrl+C after a contradiction is an ordinary stop', 'src/reporting/report_job.py',
     "        if unproved.words:                      # a Ctrl+C after a contradiction never makes an ordinary stop",
     "        if False:"),
    ('settings: any spread word accepted', 'src/research/settings.py',
     "        if spread not in SPREAD_VALUES:", "        if False:"),
    # turn 44's corrections
    ('record: no NOT REACHED entries before the start', 'src/research/work_pool.py',
     "        if placement is not None and not self.inline:         # one entry for every planned worker, not yet reached",
     "        if False:"),
    ('record: started process IDs not kept', 'src/research/work_pool.py',
     "                        self.record[index - 1].pid = process.pid", "                        pass"),
    ('research job: the count read twice', 'src/research/research_job.py',
     "            'workers': job.placement['count'] if 'count' in job.placement else job.settings.worker_count,",
     "            'workers': job.placement.get('count', job.settings.worker_count),"),
    ('research job: a broken output after a failed start loses the ending', 'src/research/research_job.py',
     "    except Exception:\r\n        if complete:\r\n            raise",
     "    except ZeroDivisionError:\r\n        if complete:\r\n            raise"),
    ('available: an untrusted layout described as the processor', 'src/research/processor_layout.py',
     "    if layout.problems:\r\n        return (f'this Python may use", "    if False:\r\n        return (f'this Python may use"),
    ('applied: only the non-verified workers\' PIDs', 'src/research/processor_layout.py',
     "    started = [entry for entry in record if entry.pid is not None]",
     "    started = [entry for entry in record if entry.pid is not None and entry.verdict != VERIFIED]"),
    ('plan: a non-credible die record called none', 'src/research/processor_layout.py',
     "        none = 'no die records' if not layout.dies else 'no credible die records'",
     "        none = 'no die records'"),
    # turn 46's corrections (R46-B01, R46-C02)
    ('research job: no APPLIED on an unproved start (exit 5)', 'src/research/research_job.py',
     "        say_startup_applied(job)                # a start that did not complete: what was recorded (RAT-154 4.3)",
     "        pass"),
    ('reports: no APPLIED on an unproved start (exit 5)', 'src/reporting/report_job.py',
     "                say_startup_applied()           # a start that did not complete: what was recorded",
     "                pass"),
    ('research job: a failed diagnostic diverts exit 5', 'src/research/research_job.py',
     "        say_applied(job, False)\r\n    except BaseException:\r\n        pass",
     "        say_applied(job, False)\r\n    except ZeroDivisionError:\r\n        pass"),
    ('available: every die record counted as credible', 'src/research/processor_layout.py',
     "        return f'{len(credible)} credible die records{rest}'",
     "        return f'{len(layout.dies)} credible die records'"),
    ('available: a usable-count disagreement not shown', 'src/research/processor_layout.py',
     "    if len(bits_of(usable)) != usable_count:          # the two views of \"usable\" disagree: say both",
     "    if False:"),
]


LIMIT = 300


def main() -> int:
    caught = 0
    start = int(sys.argv[sys.argv.index('--from') + 1]) if '--from' in sys.argv else 1
    chosen = FAULTS[start - 1:]
    if '--only' in sys.argv:
        start = int(sys.argv[sys.argv.index('--only') + 1])
        chosen = [FAULTS[start - 1]]
    for name, relative, old, new in chosen:
        path = Path(relative)
        original = path.read_bytes()
        text = original.decode('utf-8')
        if text.count(old) != 1:
            print(f'NOT APPLIED ({text.count(old)} matches): {name}')
            return 2
        path.write_bytes(text.replace(old, new).encode('utf-8'))
        hung = False
        try:
            child = subprocess.Popen([sys.executable, '-B', '-m', 'unittest', *TESTS], stdout=subprocess.PIPE,
                                     stderr=subprocess.PIPE, text=True, start_new_session=True,
                                     env=dict(os.environ, PYTHONPATH=os.pathsep.join(['src', 'src/methods', 'tests'])))
            try:
                _, stderr = child.communicate(timeout=LIMIT)
            except subprocess.TimeoutExpired:
                hung = True
                os.killpg(child.pid, signal.SIGKILL)            # this run's own group: the run and its workers
                _, stderr = child.communicate()
        finally:
            path.write_bytes(original)
        assert hashlib.sha256(path.read_bytes()).digest() == hashlib.sha256(original).digest()
        run = subprocess.CompletedProcess(child.args, -1 if hung else child.returncode, '', stderr)
        missed = run.returncode == 0
        caught += not missed
        failing = sorted({line.split(' ', 1)[1].split(' (')[0] for line in run.stderr.splitlines()
                          if line.startswith(('FAIL: ', 'ERROR: '))})
        if hung:
            failing.insert(0, f'the test run did not end within {LIMIT} s and was ended')
        elif not missed and not failing:
            missed = True
            caught -= 1
            failing = ['NO TEST NAMED: not evidence; ' + (stderr.strip().splitlines() or ['(no output)'])[-1]]
        print(f'{"MISSED" if missed else "CAUGHT"}: {name}' + (f' [{", ".join(failing)}]' if failing else ''),
              flush=True)
    print(f'{caught} of {len(chosen)} planted faults caught (of {len(FAULTS)} in all; this run from fault {start})')
    return 0 if caught == len(chosen) else 1


if __name__ == '__main__':
    sys.exit(main())
