"""Cloud dry run of TASK_T038 part A: the launchers emulated by their Python commands (Linux), workers 2."""
import os, subprocess, sys, shutil, venv, importlib.util
from pathlib import Path
REPO = Path('/home/claude/analysing_perceived_randomness_in_reality')
INBOX = REPO / 'CLAUDE_CODE_WORKING_FOLDER_TREE' / 'inbox'
sys.path.insert(0, str(INBOX))
import REHEARSAL_HELPER as helper
base = Path('/tmp/t038dry')
shutil.rmtree(base, ignore_errors=True)
helper.SCRATCH_ROOT = base / 'DELETE_ME'
helper.BACKUPS_FOLDER = 'backups'
spec = importlib.util.spec_from_file_location('gate', INBOX / 'TASK_T038_gate.py')
gate = importlib.util.module_from_spec(spec); spec.loader.exec_module(gate)
def lenient(path, n):
    lines = Path(path).read_bytes().decode().splitlines()
    for head in ('WORKERS: ', 'AVAILABLE: ', 'REQUESTED: ', 'APPLIED: '):
        print('   ', [l for l in lines if l.startswith(head)])
gate.gate42.check_applied = lenient
TASK = helper.SCRATCH_ROOT / 'a_p_r_i_r' / 'T038'
TASK.mkdir(parents=True); (TASK / 'tmp').mkdir()
W = 2
def g(*a):
    print('$ gate', *a); code = gate.main([str(x) for x in a]); print('  ->', code); assert code == 0, code
HERE = TASK / gate.FOLDER
def py_of(t): return t / '.venv' / 'Scripts' / 'python.exe'
def make_venv(t):
    venv.EnvBuilder(system_site_packages=True, with_pip=False, symlinks=True).create(t / '.venv')
    (t / '.venv' / 'Scripts').mkdir(); os.symlink(t / '.venv' / 'bin' / 'python', py_of(t))
    sp = next((t / '.venv' / 'lib').glob('python3*')) / 'site-packages'
    (sp / 'cloud.pth').write_text('/home/claude/py315/lib/python3.15/site-packages\n')
def case(name, t, tool, args, refuse_check=True):
    out = TASK / 'out' / name
    if not (t / 'ENVIRONMENT.ini').exists():
        so, se, code = b'', (gate.REFUSED_SETTINGS + '\r\n').encode(), 2
    elif not py_of(t).exists():
        so, se, code = b'', (gate.REFUSED_VENV + '\r\n').encode(), 2
    else:
        cmd = ([str(py_of(t)), '-I', '-B', '-c', "import sys, importlib.metadata as m; print('prefix', ascii(sys.prefix)); print('version', sys.version.split()[0]); print('packages', len(list(m.distributions())))"] if tool is None
               else [str(py_of(t)), '-I', '-B', '-u', str(t / tool)] + args)
        p = subprocess.run(cmd, capture_output=True, cwd=t)
        so, se, code = p.stdout, p.stderr, p.returncode
    Path(f'{out}_stdout.txt').write_bytes(so); Path(f'{out}_stderr.txt').write_bytes(se)
    Path(f'{out}_exit.txt').write_bytes(f'{code}\r\n'.encode())
    print(f'== {name}: exit {code}')
    print(so.decode('utf-8', 'replace')[-2500:]); print(se.decode('utf-8', 'replace')[-1500:])
g('prepare', TASK)
subprocess.run(f'cd {REPO} && git ls-files a_p_r_i_r_DEV > {TASK}/files.txt', shell=True, check=True)
g('copy', REPO, TASK / 'files.txt', TASK)
DEV, QA = HERE / 's38_DEV', HERE / 's38_QA'
RC, DC = 'src/research_command.py', 'deploy/dev_command.py'
for n, tool, a, l in (('r1', RC, ['research', '--no-update'], 'Run_Research.bat'), ('p1', RC, ['reports', 'LAST'], 'Run_Reports.bat'), ('i1', DC, ['install', 'QA', '--show'], 'Install.bat')):
    case(n, DEV, tool, a); g('check-out', TASK, n, '--refused', l)
g('settings', TASK, '--role', 'DEV', '--workers', W)
for n, tool, a, l in (('r2', RC, ['research', '--no-update'], 'Run_Research.bat'), ('p2', RC, ['reports', 'LAST'], 'Run_Reports.bat'), ('i2', DC, ['install', 'QA', '--show'], 'Install.bat')):
    case(n, DEV, tool, a); g('check-out', TASK, n, '--refused', l)
make_venv(DEV)
case('info_dev', DEV, None, None)
helper.write_invented(DEV, 115)
case('r3', DEV, RC, ['research', '--no-update']); g('check-out', TASK, 'r3', '--ran', '--applied', W)
case('p3', DEV, RC, ['reports', 'LAST']); g('check-out', TASK, 'p3', '--ran', '--applied', W)
case('m1', DEV, DC, ['make_installable', 'ALL', 'INFRA'])
case('c1', DEV, DC, ['create_tree', 'QA']); g('check-out', TASK, 'c1', '--ran')
g('settings', TASK, '--role', 'QA', '--workers', W)
make_venv(QA)
case('info_qa', QA, None, None)
case('q1', QA, RC, ['research', '--no-update']); g('check-out', TASK, 'q1', '--ran', '--applied', W)
g('qa-snapshot', TASK)
g('plant-edit', TASK)
case('m2', DEV, DC, ['make_installable', 'E_002/RECUR_MEDIAN_ALL_V1'])
case('i3s', DEV, DC, ['install', 'QA', '--show']); g('check-out', TASK, 'i3s', '--ran')
case('i3', DEV, DC, ['install', 'QA'])
print('$ gate check-out i3'); print('  ->', gate.main(['check-out', str(TASK), 'i3', '--ran', '--applied', str(W)]))
gate.WORKERS = W
print('$ gate check-install'); print('  ->', gate.main(['check-install', str(TASK)]))
print('DRY RUN END')
