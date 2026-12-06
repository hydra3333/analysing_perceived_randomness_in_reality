"""Offline checks of TASK_T038_gate.py r1's check-install (the reviewer's C59-01): the cloud dry run's QA tree and
install outputs made into a positive fixture of 10 VERIFIED workers (invented PIDs; the 3900X's start lines as
TASK_T042's check-applied requires them), then one fault planted at a time on a fresh copy. Invented text only."""
import contextlib, copy, importlib.util, io, json, re, shutil, sys, zipfile
from pathlib import Path
INBOX = Path('/home/claude/analysing_perceived_randomness_in_reality/CLAUDE_CODE_WORKING_FOLDER_TREE/inbox')
sys.path.insert(0, str(INBOX))
import REHEARSAL_HELPER as helper
SRC = Path('/tmp/t038dry/DELETE_ME')
WORK = Path('/tmp/t038fix/DELETE_ME')
helper.SCRATCH_ROOT = WORK
spec = importlib.util.spec_from_file_location('gate', INBOX / 'TASK_T038_gate.py')
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
T = WORK / 'a_p_r_i_r' / 'T038'
MASKS = [0x3, 0x3000, 0xC0, 0xC0000, 0xC, 0xC000, 0x300, 0x300000, 0x30, 0x30000]
def fixture():
    shutil.rmtree(WORK.parent, ignore_errors=True)
    shutil.copytree(SRC, WORK, symlinks=True)
    qa = g.tree(T, 'QA')
    for path in list((T / 'out').glob('*.txt')) + [qa / 'records' / 'JOB_LOG.jsonl']:
        path.write_bytes(path.read_bytes().replace(str(SRC).encode(), str(WORK).encode()))
    log = [json.loads(l) for l in (qa / 'records' / 'JOB_LOG.jsonl').read_text().strip().split('\n')]
    for case, record, job in (('q1', log[0], 5000), ('i3', log[1], 6000)):
        pids = [job + 2 + 4 * i for i in range(10)]
        lines = {'WORKERS': f'WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process {job}',
                 'AVAILABLE': g.gate42.AVAILABLE_24, 'REQUESTED': g.gate42.PLAN_10,
                 'APPLIED': 'APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes ' + ' '.join(map(str, pids)) + ')'}
        path = T / 'out' / f'{case}_stdout.txt'
        text = path.read_bytes().decode()
        for head, line in lines.items():
            text = re.sub(rf'(?m)^{head}: .*$', lambda m: line, text)
        path.write_bytes(text.encode())
        record['workers'] = 10
        record['workers_placement'] = {'workers_line': lines['WORKERS'], 'available': lines['AVAILABLE'],
            'requested': lines['REQUESTED'], 'placed': True, 'complete': True, 'applied': [lines['APPLIED'][len('APPLIED: '):]],
            'entries': [{'worker': i + 1, 'pid': pid, 'planned': f'0x{m:X}', 'handle_pid': pid, 'set': 'accepted',
                         'mask_before': '0xFFFFFF', 'mask_after': f'0x{m:X}', 'verdict': 'VERIFIED', 'why': ''}
                        for i, (pid, m) in enumerate(zip(pids, MASKS))]}
    (qa / 'records' / 'JOB_LOG.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in log))
    (qa / 'ENVIRONMENT.ini').write_bytes(('\r\n'.join(g.settings_lines(T, 'QA', 10)) + '\r\n').encode())
    (T / 'qa_venv_before.json').write_text(json.dumps(g.venv_state(qa)))
    return qa, log
results = []
def run(name, plant, want):
    qa, log = fixture()
    plant(qa, log)
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = g.main(['check-install', str(T)])
    why = [l[11:] for l in out.getvalue().splitlines() if l.startswith('NOT SHOWN')]
    results.append(code == want)
    print(f'{"PASS" if code == want else "WRONG"}: {name}: exit {code}; {why[:2]}')
def relog(qa, log): (qa / 'records' / 'JOB_LOG.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in log))
def edit_out(case, old, new):
    p = T / 'out' / f'{case}_stdout.txt'; b = p.read_bytes().decode(); assert old in b, old; p.write_bytes(b.replace(old, new, 1).encode())
run('positive fixture: 10 VERIFIED, both records as printed', lambda qa, log: None, 0)
run('only one record (stale log)', lambda qa, log: relog(qa, log[1:]), 1)
run('a third record', lambda qa, log: relog(qa, log + [log[1]]), 1)
run('records swapped', lambda qa, log: relog(qa, [log[1], log[0]]), 1)
def verdict(qa, log): log[1]['workers_placement']['entries'][4]['verdict'] = 'UNVERIFIED'; relog(qa, log)
run('one entry UNVERIFIED', verdict, 1)
def pid(qa, log): log[1]['workers_placement']['entries'][2]['pid'] += 1; relog(qa, log)
run('one entry\'s PID not the printed one', pid, 1)
def handle(qa, log): log[1]['workers_placement']['entries'][7]['handle_pid'] = 1; relog(qa, log)
run('one handle\'s PID another', handle, 1)
def mask(qa, log): log[1]['workers_placement']['entries'][0]['mask_after'] = '0xFFFFFF'; relog(qa, log)
run('one mask after not the planned one', mask, 1)
def nine(qa, log): log[1]['workers_placement']['entries'].pop(); relog(qa, log)
run('nine entries', nine, 1)
def applied(qa, log): log[1]['workers_placement']['applied'] = log[0]['workers_placement']['applied']; relog(qa, log)
run('the record\'s APPLIED line the first job\'s', applied, 1)
def how(qa, log): log[1]['how'] = 'finished, but not cleanly: the updater or a method did not finish'; relog(qa, log)
run('the child job not finished cleanly', how, 1)
def upd(qa, log): log[1]['no_update'] = False; relog(qa, log)
run('the child job without --no-update', upd, 1)
def rebuilt(qa, log): log[1]['rebuilt'] = log[1]['rebuilt'][:1]; relog(qa, log)
run('one game not rebuilt', rebuilt, 1)
def warned(qa, log): log[1]['warnings'] = ['x']; relog(qa, log)
run('a warning in the child job', warned, 1)
run('the child job\'s END line missing', lambda qa, log: edit_out('i3', 'RESEARCH JOB - END - ', 'RESEARCH JOB - ENDED - '), 1)
run('the child started in another tree', lambda qa, log: edit_out('i3', '- the QA tree at ', '- the QA tree at X'), 1)
run('the install not finished', lambda qa, log: edit_out('i3', 'Install finished: ', 'Install stopped: '), 1)
def settings(qa, log): (qa / 'ENVIRONMENT.ini').write_bytes((qa / 'ENVIRONMENT.ini').read_bytes().replace(b'workers = 10', b'workers = 2'))
run('the QA settings changed', settings, 1)
def venv(qa, log): (qa / '.venv' / 'pyvenv.cfg').write_bytes((qa / '.venv' / 'pyvenv.cfg').read_bytes() + b'x = y\n')
run('the QA environment changed', venv, 1)
def same(qa, log):
    z = next((T / g.FOLDER / 'backups' / 'QA').glob('*_before_install.zip'))
    data = (qa.joinpath(*g.EDITED)).read_bytes()
    names = zipfile.ZipFile(z).namelist(); members = {n: zipfile.ZipFile(z).read(n) for n in names}
    members['/'.join(g.EDITED)] = data
    with zipfile.ZipFile(z, 'w') as a:
        for n, d in members.items(): a.writestr(n, d)
run('the backup holds the new method already', same, 1)
def lock(qa, log): (qa / 'records' / 'TREE.lock').write_text('x')
run('a lock left', lock, 1)
print('ALL AS EXPECTED' if all(results) else f'NOT ALL AS EXPECTED: {results.count(False)} wrong')
shutil.rmtree(WORK.parent, ignore_errors=True)
