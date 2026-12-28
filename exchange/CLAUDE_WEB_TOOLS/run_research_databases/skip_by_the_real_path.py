# The skip through its real path: databases made by DB_BUILD's own program on INVENTED results, then AV_RUN REAL
# --if-needed twice. Run from a_p_r_i_r_DEV: PYTHONPATH=src:src/methods:tests:DB/system:DB/AV python3 -B <this> <empty folder>
"""AV, step 1: the whole command, both games at their full length, in a scratch tree. NO REAL DRAW IS READ.

INVENTED is run as the owner will run it. REAL is run in a tree made here whole on INVENTED results, 40 draws longer than
there were when the study was approved: its results files, a job of a toy method, and its results databases, made by
DB_BUILD.bat's own program. So every step of a later real run is taken, the comparison of the databases with the accepted
results too. Then the tree's results go one draw further, and REAL must refuse. What it prints says REAL because the
command cannot know better; the draws are made up.
Run from a_p_r_i_r_DEV: PYTHONPATH=src:src/methods:tests:DB/system:DB/AV python3 -B <this file> <an empty folder>"""
import sys
from pathlib import Path

sys.path[:0] = ['src', 'src/methods', 'tests', 'DB/system', 'DB/AV']
import research_fixtures as fx                              # noqa: E402
import av_games                                             # noqa: E402
import av_run                                               # noqa: E402
from test_research_db_build import build, copy_db           # noqa: E402

FURTHER = 40
tree, ends = fx.make_tree(Path(sys.argv[1]) / 'tree'), {game.id: game.last + FURTHER for game in av_games.GAMES.values()}
for name, last in ends.items():
    fx.write_results(tree, name, last, version=2)
# a method with a few forecasts, because a database is built only of a tree whose job is done
fx.add_toy_variant(tree, 'E_901', 'TOY_A_V1', minimum=ends['POWERBALL'] - av_games.GAMES['POWERBALL'].first - 2, behaviour={})
fx.add_toy_variant(tree, 'E_901', 'TOY_B_V1', minimum=ends['OZLOTTO'] - av_games.GAMES['OZLOTTO'].first - 2, behaviour={})
bad = fx.run_job(tree, games=tuple(ends))[0] != 0
copy_db(tree)
print('>>> DB_BUILD.bat BOTH', flush=True)
code, said = build(tree, 'BOTH')
print('\n'.join(line for line in said.split('\n') if ': built: ' in line or line.startswith(('Started', 'DB_BUILD - END'))))
bad += code != 0


def run(*words) -> int:
    """AV_RUN.bat with these words: what it prints, and its exit code."""
    print('\n>>> AV_RUN.bat ' + ' '.join(words), flush=True)
    return av_run.main(list(words), tree)



import hashlib, sqlite3
def look():
    db=tree/'DB'
    for p in sorted(db.glob('AV_*')): print('   ',p.name,p.stat().st_size)
    for p in sorted(db.glob('AV_REPORT_REAL*.txt')): print('   ',[l for l in p.read_text(encoding='ascii').split('\n') if 'Mark' in l])
import av_report
true=av_report.mark_of
def told(kind,worst,draws):
    r=true(kind,worst,draws); print('   mark_of',repr((av_report.REPORT_FORM,kind,av_report.av_rules.RULES,worst,[tuple(o) for o in draws])),r[-12:]); return r
av_report.mark_of=told
run('REAL','--if-needed'); look()
run('REAL','--if-needed'); look()
