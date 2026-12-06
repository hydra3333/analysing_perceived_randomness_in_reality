import sys, importlib.util
from pathlib import Path
INBOX = Path('/home/claude/analysing_perceived_randomness_in_reality/CLAUDE_CODE_WORKING_FOLDER_TREE/inbox')
sys.path.insert(0, str(INBOX))
import REHEARSAL_HELPER as helper
helper.SCRATCH_ROOT = Path('/tmp/t038dry/DELETE_ME')
spec = importlib.util.spec_from_file_location('gate', INBOX / 'TASK_T038_gate.py')
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
T = Path('/tmp/t038dry/DELETE_ME/a_p_r_i_r/T038')
import subprocess
out = subprocess.run(['git', '-C', '/home/claude/analysing_perceived_randomness_in_reality', 'rev-parse'] + ['HEAD:' + p for p, _ in g.EXPECTED_BLOBS], capture_output=True, text=True).stdout
(T / 'repository.txt').write_text(out + g.DEV_COMMIT + '\n')
print('working copy vs HEAD (the gate is not committed yet, so its line is expected to differ):'); print(g.main(['repository', str(T)]))
lines = out.split('\n'); lines[-2] = g.gate42.git_blob((INBOX / 'TASK_T038_gate.py').read_bytes())
(T / 'repository.txt').write_text('\n'.join(lines) + g.DEV_COMMIT + '\n'); print(g.main(['repository', str(T)]))
lines[0] = '0' * 40; (T / 'repository.txt').write_text('\n'.join(lines) + g.DEV_COMMIT + '\n'); print(g.main(['repository', str(T)]))
