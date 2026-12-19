"""E_68 build check (Claude web chat, 18 December 2026; path updated for RAT-188, 20 December 2026): the study's program run end to end on an invented DEV tree
(invented draws from the test fixtures; never real results), timed, with the invented worlds' peaks of the tests.

Run from the repository root:  python -B exchange/CLAUDE_WEB_TOOLS/e68_build/fixture_run_and_timing.py
It makes a temporary folder and removes it. It prints the exit codes, the timings, the files written, the first
TXT report and the three invented worlds' mixture peaks in bits.
"""
import sys
import tempfile
import time
from pathlib import Path

DEV = Path(__file__).resolve().parents[3] / 'a_p_r_i_r_DEV'
for folder in (DEV / 'src' / 'reporting' / 'studies' / 'E_068', DEV / 'tests', DEV / 'deploy', DEV / 'src' / 'methods', DEV / 'src'):
    sys.path.insert(0, str(folder))

import collective_law_v1 as law                     # noqa: E402
import research_fixtures as fixtures                # noqa: E402
import study_e68                                    # noqa: E402
import test_research_study_E_068 as tests           # noqa: E402

with tempfile.TemporaryDirectory() as temporary:
    tree = fixtures.make_tree(Path(temporary).resolve() / 'tree', 'DEV')
    fixtures.write_results(tree, 'POWERBALL', 1596)       # the real files' draw counts (1144 to 1596, 1474 to 1713)
    fixtures.write_results(tree, 'OZLOTTO', 1713)
    started = time.time()
    code = study_e68.main(['BOTH'], tree)
    print(f'first run: exit {code}, {time.time() - started:.1f} s')
    started = time.time()
    code = study_e68.main(['BOTH'], tree)
    print(f'second run (left as is): exit {code}, {time.time() - started:.1f} s')
    out = tree / 'results' / 'studies' / 'E_068'
    for path in sorted(out.iterdir()):
        print(f'  {path.name}: {path.stat().st_size} bytes')
    print((out / 'E68_STUDY_POWERBALL_to_1596.txt').read_bytes().decode('ascii').replace('\r\n', '\n'))
    print((out / study_e68.LOG_NAME).read_bytes().decode('ascii').replace('\r\n', '\n'))

for kind in ('wave', 'scrambled', 'fair'):
    print(f'invented world {kind} (seed 3, ring of 12, 3 drawn, 60 targets): mixture peak '
          f'{law.bits_text(tests.mixture_peak(tests.world(kind, 3), 1, 12))} bits')
