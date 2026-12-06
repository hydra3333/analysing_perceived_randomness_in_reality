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
case('install: the child job did not finish', 'i3_stdout.txt', lambda b: b.replace(b'The job finished.', b'The job finished, but not cleanly.'), ['check-install', str(T)])
print('ALL AS EXPECTED' if all(results) else 'NOT ALL AS EXPECTED')
