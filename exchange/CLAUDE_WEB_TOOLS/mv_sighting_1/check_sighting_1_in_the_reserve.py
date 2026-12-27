"""Study MV, sighting 1: the ONE check in the reserve, made just before the owner opened it (his word of 27 December
2026, 13:57). The rule is count_sighting_1.py's, committed (0e38a61d) before any real draw was counted, and unchanged: a
draw is CLUMPED when its two largest blobs hold 5 or more of its 7 numbers (7x5). The movement figure is counted too.
The copy of the draws in Git's history ends at 1591, so this is draws 1447 to 1591, not to 1597.
Run, at the repository's top: git show before_tidy_20261201:source_data/POWERBALL_results_master.csv |
    python3 -I -B exchange/CLAUDE_WEB_TOOLS/mv_sighting_1/check_sighting_1_in_the_reserve.py"""
import sys
from pathlib import Path

text = Path(__file__).with_name('count_sighting_1.py').read_text(encoding='ascii')
for old, new in (('FIRST, LAST, ROWS', 'FIRST, LAST, ROWS'), ('= 1144, 1446, 7, 5', '= 1447, 1591, 7, 5'),
                 ('    if words == [\'REAL\']:\n        clumping(draws[:1180', '    if False:\n        clumping(draws[:1180')):
    assert text.count(old) == 1, old
    text = text.replace(old, new)
sys.argv = [sys.argv[0], 'REAL']
exec(compile(text, 'count_sighting_1.py, for draws 1447 to 1591', 'exec'))
