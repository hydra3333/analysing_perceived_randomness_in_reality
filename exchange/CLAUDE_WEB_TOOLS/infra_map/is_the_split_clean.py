"""Whether the science reaches the files proposed for src/infrastructure, and what would change: read from the code, never run.
Usage: python3 -B is_the_split_clean.py <the a_p_r_i_r_DEV folder>     (joint turn 2, 30 December 2026)"""
import subprocess
import sys
import who_uses_what as w

R = 'src/research/'
RUNNING = {f'{R}{name}.py' for name in ('backup', 'backup_exclude', 'db_record', 'settings', 'tree_lock', 'package_list',
                                        'installed_record', 'method_status', 'code_identity')}
SCIENCE = ('forecast_engine', 'scoring', 'readout', 'reader', 'ov1_ledger', 'ov1_numeric', 'game_state', 'variant_lists',
           'variant_folders', 'science_identity', 'look_first', 'work_pool', 'processor_layout', 'method_flags')
for name in SCIENCE:
    print(f'{name}: reaches of the nine: {sorted(w.reach(f"{R}{name}.py") & RUNNING) or "none"}')
users = {user for name in RUNNING for user in w.used_by[name]}
print('files that import one of the nine:', sum(not user.startswith('tests/') for user in users), 'programs,',
      sum(user.startswith('tests/') for user in users), 'tests')
found = subprocess.run(['git', 'grep', '-lE', r'infrastructure_(files|fingerprint)\b', '--', 'src', 'installer', 'deploy',
                        'DB/system/*.py', 'tests'], cwd=w.ROOT, capture_output=True, text=True).stdout.split()
found = [name for name in found if name.endswith('.py') and not name.endswith('/code_identity.py')]
print('files that name infrastructure_files or infrastructure_fingerprint:', sum(not name.startswith('tests/') for name in found),
      'programs,', sum(name.startswith('tests/') for name in found), 'tests')
