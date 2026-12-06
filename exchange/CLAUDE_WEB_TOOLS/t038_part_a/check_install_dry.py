import sys, importlib.util
from pathlib import Path
INBOX = Path('/home/claude/analysing_perceived_randomness_in_reality/CLAUDE_CODE_WORKING_FOLDER_TREE/inbox')
sys.path.insert(0, str(INBOX))
import REHEARSAL_HELPER as helper
helper.SCRATCH_ROOT = Path('/tmp/t038dry/DELETE_ME')
spec = importlib.util.spec_from_file_location('gate', INBOX / 'TASK_T038_gate.py')
gate = importlib.util.module_from_spec(spec); spec.loader.exec_module(gate)
gate.gate42.check_applied = lambda p, n: print('    (check-applied skipped in the cloud)'); gate.WORKERS = 2
print(gate.main(['check-install', '/tmp/t038dry/DELETE_ME/a_p_r_i_r/T038']))
