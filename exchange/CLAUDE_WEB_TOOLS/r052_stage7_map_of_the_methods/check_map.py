"""A second, separate working of some of the map's figures. usage: python3 -B check_map.py <database> <the map's print-out>
Spearman's correlation by scipy.stats.spearmanr for six pairs, and plain counting for three methods by numpy's least
squares on facts counted again from the drawn numbers in SQL. Ends with 1 if any differs by more than 0.01."""
import re
import sqlite3
import statistics
import sys

import numpy
from scipy.stats import rankdata, spearmanr

database, printed = sqlite3.connect(f'file:{sys.argv[1]}?mode=ro', uri=True), open(sys.argv[2], encoding='utf-8').read()
targets = [row[0] for row in database.execute('SELECT DISTINCT fnm_drw_number FROM forecast_number ORDER BY 1')]
targets = targets[len(targets) // 2:]
shown = {name: (float(plain), float(near), other) for name, plain, near, other in
         re.findall(r'(E_\d+/\w+) +counting ([+-][\d.]+) +nearest ([+-][\d.]+)[ =]+(E_\d+/\w+)', printed)}


def scores(name: str, target: int) -> list:
    return [row[0] for row in database.execute("SELECT fnm_forecast_score FROM forecast_number WHERE fnm_bar_id = 'MAIN' "
                                               'AND fnm_var_identity = ? AND fnm_drw_number = ? ORDER BY fnm_number',
                                               (name, target))]


def counting(name: str, target: int) -> float | None:
    order = rankdata([-score for score in scores(name, target)] or [0])
    if len(set(order)) < 2:
        return None
    facts = database.execute(
        "SELECT count(CASE WHEN dnm_drw_number < :t THEN 1 END), count(CASE WHEN dnm_drw_number BETWEEN :t - 26 AND :t - 1 "
        "THEN 1 END), :t - 1 - coalesce(max(CASE WHEN dnm_drw_number < :t THEN dnm_drw_number END), (SELECT "
        "gam_first_drw_number - 1 FROM game)) FROM drawn_number WHERE dnm_bar_id = 'MAIN' AND dnm_is_supplementary = 0 "
        'GROUP BY dnm_number ORDER BY dnm_number', {'t': target}).fetchall()
    base = numpy.column_stack([numpy.ones(len(order))] + [rankdata(column) for column in zip(*facts)])
    left = order - base @ numpy.linalg.lstsq(base, order, rcond=None)[0]
    share = 1 - (left @ left) / ((order - order.mean()) ** 2).sum()
    return 1 - (1 - share) * (len(order) - 1) / (len(order) - 4)


faults, wanted = 0, [name for name in ('E_009/EXP_DECAY_37_38_V1', 'E_056/FORTUNES_FULL_MEMORY_V1', 'E_061/DBB_LABEL_RING_K1_V1',
                                       'E_028/SUMMARY_EDGE_B3_V1', 'E_048/XMAP_E2_C52_V1', 'E_017/HAZARD_LOGAGE_SIGN_V1',
                                       'E_001/FULL_HISTORY_RAW_COUNTS_V1') if name in shown][:6]
for number, name in enumerate(wanted):
    plain, near, other = shown[name]
    pairs = [(scores(name, target), scores(other, target)) for target in targets]
    again = statistics.fmean(spearmanr(a, b).statistic for a, b in pairs if len(set(a)) > 1 and len(set(b)) > 1)
    words, wrong = f'{name} and {other}: {again:+.2f}, printed {near:+.2f}', abs(again - near) > 0.01
    if number < 3:
        share = statistics.fmean(value for value in (counting(name, target) for target in targets) if value is not None)
        words, wrong = f'{words}; counting {share:+.2f}, printed {plain:+.2f}', wrong or abs(share - plain) > 0.01
    faults += wrong
    print(f'{"DIFFERENT" if wrong else "the same "}  {words}')
sys.exit(1 if faults or not wanted else 0)
