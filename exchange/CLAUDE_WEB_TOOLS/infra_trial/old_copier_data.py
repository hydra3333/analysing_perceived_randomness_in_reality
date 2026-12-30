"""The trial's step 7: DATA alone, by today's own copier, between the two layouts. After transitions.py, on the trees it made.
Usage: python3 -B old_copier_data.py <the folder transitions.py made>"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
OLD = next(path for path in (ROOT / 'transfer_0').iterdir() if path.is_dir())
NEW = max(ROOT.glob('transfer_*/RELEASE_*/RELEASE.json'), key=lambda path: path.stat().st_mtime_ns).parent
backups = sorted((path for path in (ROOT / 'backups/old_PROD').glob('*on_demand.zip')), key=lambda path: path.stat().st_mtime_ns)
for title, tool, backup, source in (('today\'s copier, a new PROD\'s backup, into today\'s QA', OLD, backups[-1], 'h_QA'),
                                    ('today\'s copier, an old PROD\'s backup, into a QA of the new layout', OLD, backups[0], 'd_QA'),
                                    ('the new copier, a new PROD\'s backup, into today\'s QA', NEW, backups[-1], 'h_QA'),
                                    ('the new copier, an old PROD\'s backup, into a QA of the new layout', NEW, backups[0], 'd_QA')):
    tree = ROOT / 'data_QA'
    shutil.rmtree(tree, ignore_errors=True)
    shutil.copytree(ROOT / source, tree, symlinks=True)
    settings = tree / 'ENVIRONMENT.ini'
    settings.write_bytes(settings.read_bytes().replace(source.encode(), b'data_QA'))
    done = subprocess.run([sys.executable, '-I', '-B', '-u', str(tool / 'Copy_From_Backup.py'), str(backup), str(tree), 'data'],
                          capture_output=True, text=True, cwd=str(tool), input='',
                          env={key: value for key, value in os.environ.items() if not key.startswith('PYTHON')})
    said = [line for line in (done.stdout + done.stderr).split('\n') if any(word in line for word in ('REFUSED', 'COMPLETED', 'FAILED', 'Error'))]
    print(f'{title}: exit {done.returncode}: ' + ' | '.join(said)[:300].replace(str(ROOT), ''))
