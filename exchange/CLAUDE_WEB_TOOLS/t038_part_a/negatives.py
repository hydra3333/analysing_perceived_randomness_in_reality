"""Negative cases for check-out on the dry run's kept outputs (copies changed, then put back)."""
import sys, importlib.util, shutil
from pathlib import Path
INBOX = Path('/home/claude/analysing_perceived_randomness_in_reality/CLAUDE_CODE_WORKING_FOLDER_TREE/inbox')
sys.path.insert(0, str(INBOX))
import REHEARSAL_HELPER as helper
helper.SCRATCH_ROOT = Path('/tmp/t038dry/DELETE_ME')
spec = importlib.util.spec_from_file_location('gate', INBOX / 'TASK_T038_gate.py')
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
g.gate42.check_applied = lambda p, n: None
T = Path('/tmp/t038dry/DELETE_ME/a_p_r_i_r/T038'); O = T / 'out'
results = []
g.keep_tree_files(T)   # the tree as it is now stands for 'before the refusal' in these offline cases
def case(name, file, change, args, want=1):
    path = O / file; keep = path.read_bytes(); path.write_bytes(change(keep))
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = g.main(args)
    path.write_bytes(keep)
    why = [l for l in buf.getvalue().splitlines() if l.startswith('NOT SHOWN')]
    results.append(code == want); print(f'{"PASS" if code == want else "WRONG"}: {name}: exit {code}; {why}')
base = ['check-out', str(T)]
case('good refusal (r1)', 'r1_exit.txt', lambda b: b, base + ['r1', '--refused', 'Run_Research.bat'], 0)
case('good run (r3)', 'r3_exit.txt', lambda b: b, base + ['r3', '--ran'], 0)
case('refusal with exit 1', 'r1_exit.txt', lambda b: b'1\r\n', base + ['r1', '--refused', 'Run_Research.bat'])
case('refusal: the other launcher\'s reason', 'r1_stderr.txt', lambda b: (g.REFUSED_VENV + '\r\n').encode(), base + ['r1', '--refused', 'Run_Research.bat'])
case('refusal: something on standard output', 'r1_stdout.txt', lambda b: b'x\r\n', base + ['r1', '--refused', 'Run_Research.bat'])
case('refusal: two lines', 'r1_stderr.txt', lambda b: b + b'more\r\n', base + ['r1', '--refused', 'Run_Research.bat'])
case('run: exit 1', 'r3_exit.txt', lambda b: b'1\r\n', base + ['r3', '--ran'])
case('run: standard error not empty', 'r3_stderr.txt', lambda b: b'Traceback\r\n', base + ['r3', '--ran'])
case('run: LF line endings', 'r3_stdout.txt', lambda b: b.replace(b'\r\n', b'\n'), base + ['r3', '--ran'])
case('run: CR CR LF', 'r3_stdout.txt', lambda b: b.replace(b'\r\n', b'\r\r\n', 1), base + ['r3', '--ran'])
case('run: a signature', 'r3_stdout.txt', lambda b: b'\xef\xbb\xbf' + b, base + ['r3', '--ran'])
case('run: a NUL', 'r3_stdout.txt', lambda b: b + b'\x00\r\n', base + ['r3', '--ran'])
case('run: not UTF-8 (cp1252 u-umlaut)', 'r3_stdout.txt', lambda b: b.replace('ü'.encode(), b'\xfc'), base + ['r3', '--ran'])
case('run: the folder escaped', 'r3_stdout.txt', lambda b: b.replace('ü'.encode(), b'\\xfc'), base + ['r3', '--ran'])
case('refusal: the case named for another launcher', 'r1_exit.txt', lambda b: b, base + ['r1', '--refused', 'Install.bat'], 2)
case('refusal: a ran case checked as a refusal', 'r3_exit.txt', lambda b: b, base + ['r3', '--refused', 'Run_Research.bat'], 2)
case('run: a refusal case checked as a run', 'r1_exit.txt', lambda b: b, base + ['r1', '--ran'], 2)
case('run: the END line missing', 'r3_stdout.txt', lambda b: b.replace(b'RESEARCH JOB - END - ', b'RESEARCH JOB - ENDS - '), base + ['r3', '--ran'])
case('run: the START line names another tree', 'r3_stdout.txt', lambda b: b.replace(b'- the DEV tree at ', b'- the DEV tree at X', 1), base + ['r3', '--ran'])
case('run: a WARNING line', 'r3_stdout.txt', lambda b: b + b'WARNING: x\r\n', base + ['r3', '--ran'])
case('run: the last line not The job finished.', 'r3_stdout.txt', lambda b: b.replace(b'The job finished.', b'The job finished, but not cleanly.'), base + ['r3', '--ran'])
case('reports: not current at the end', 'p3_stdout.txt', lambda b: b.replace(b'every report asked for is made and current.', b'1 of 2 games refused and 0 incomplete; see above.'), base + ['p3', '--ran'])
case('create: another settings note', 'c1_stdout.txt', lambda b: b.replace(b'(75 files)', b'(74 files)'), base + ['c1', '--ran'])
lockf = g.tree(T, 'DEV') / 'records' / 'TREE.lock'
case('run: a lock left', 'r3_exit.txt', lambda b: (lockf.write_text('x'), b)[1], base + ['r3', '--ran'])
lockf.unlink()
treef = g.tree(T, 'DEV') / 'README.md'
case('refusal: a file of the tree changed', 'r2_exit.txt', lambda b: (treef.write_bytes(treef.read_bytes() + b'x'), b)[1], base + ['r2', '--refused', 'Run_Research.bat'])
print('ALL AS EXPECTED' if all(results) else 'NOT ALL AS EXPECTED')
