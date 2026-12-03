"""Time the six fair-law walks of one reports run (Claude, multiprocessing investigation, D2; 4 December 2026).

NOT part of the living system and not a result of the project. Invented draws only: it runs the reporting part on
the scratch tree made by measure_job_time.py (default /tmp/mjt_full/measure_DEV), after the newest draw's ranking
report folders have been removed there by hand so that they are made again. Each answer_* function of
reporting/fair_laws.py is wrapped by a timer; nothing in them is changed.

    PYTHONPATH=src:src/methods:tests python -B measure_fair_law_walks.py      (from a_p_r_i_r_DEV)
"""
import sys, time, json
sys.path[:0] = ['src', 'src/methods', 'tests']
from pathlib import Path
import research_fixtures as fx
from reporting import fair_laws, report_job
names = ['answer_binomials', 'answer_totals', 'answer_rarity', 'answer_information', 'answer_longest_runs',
         'answer_places']
spent = {n: 0.0 for n in names}
for n in names:
    original = getattr(fair_laws, n)
    def wrapper(*a, _o=original, _n=n, **k):
        t = time.perf_counter()
        try: return _o(*a, **k)
        finally: spent[_n] += time.perf_counter() - t
    setattr(fair_laws, n, wrapper)
tree = Path('/tmp/mjt_full/measure_DEV')
said = []
t = time.perf_counter()
with fx.ImportPath(tree):
    code = report_job.run_reports(tree, ('POWERBALL', 'OZLOTTO'), report_job.Request(mode=report_job.LAST),
                                  now=lambda: fx.FIXED_TIME, say=said.append)
print(json.dumps({'exit': code, 'total': round(time.perf_counter() - t, 1),
                  'walks': {k: round(v, 1) for k, v in spent.items()},
                  'said': [s for s in said if 'seconds' in s]}, indent=1))

# Output of 4 December 2026 (cloud; Python 3.15.0b4), after removing d01595 and d01713:
#   total 76.0 s; walks: binomials 0.2, totals 0.0, rarity 39.2, information 9.9, longest_runs 0.0, places 1.3
#   POWERBALL: seconds: reading 1.8, laws 51.4, tables 0.1, text 0.2, CSV 0.1, workbooks 7.1, print-outs 0.1
#   OZLOTTO: seconds: reading 0.5, laws 11.5, tables 0.0, text 0.1, CSV 0.1, workbooks 2.6, print-outs 0.1
