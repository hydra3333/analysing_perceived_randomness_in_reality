"""A second, separate working of four rankings' figures, to compare with what rank_the_rankings.py printed.

usage: python3 -B check_rank_the_rankings.py <a results database> <the text rank_the_rankings.py printed for it>

For two rankings of tracks and two of whole methods it works out TOP 3, its Z, "lead", LIST, its Z and PRIZES again, by
plain SQL joins and Python's statistics module (no numpy, none of the other program's code), and sets each beside the
printed line. It ends with 1 if any differs by more than the last figure printed.
"""
import sqlite3
import statistics
import sys

CHOSEN = ('MR7.MAIN.Z', 'MR0', 'MR5.MAIN.Z', 'MR11.MAIN.RAW')
TRACKS = """SELECT vtk_drw_number, vtk_rank, tkr_main_matches, tkr_division FROM v_track_rank
            JOIN ticket_result ON tkr_drw_number = vtk_drw_number + 1 AND tkr_var_identity = vtk_var_identity
                              AND tkr_type = vtk_type
            WHERE vtk_srt_id = ? AND vtk_rank IS NOT NULL ORDER BY 1"""
METHODS = """SELECT vmk_drw_number, vmk_rank, tkr_main_matches, tkr_division FROM v_method_rank
             JOIN ticket_result ON tkr_drw_number = vmk_drw_number + 1 AND tkr_var_identity = vmk_var_identity
                               AND tkr_type = 'TOP'
             WHERE vmk_srt_id = ? AND vmk_rank IS NOT NULL ORDER BY 1"""


def z_of(values: list) -> float:
    return statistics.fmean(values) / (statistics.stdev(values) / len(values) ** 0.5)


def slope(rows: list) -> float | None:
    """The straight line's slope of hits against standing (1 at the top, 0 at the bottom; ties share places)."""
    ranks = sorted(rank for rank, _, _ in rows)
    share = {rank: ranks.index(rank) + 1 + (ranks.count(rank) - 1) / 2 for rank in set(ranks)}
    standing = [1 - (share[rank] - 1) / (len(rows) - 1) for rank, _, _ in rows] if len(rows) > 1 else [0.0]
    if len(set(standing)) < 2:
        return None
    return statistics.linear_regression(standing, [hits for _, hits, _ in rows]).slope


def main(database_name: str, printed_name: str) -> int:
    database = sqlite3.connect(f'file:{database_name}?mode=ro', uri=True)
    fair_main = database.execute("SELECT bar_fair_hits_a_draw FROM barrel WHERE bar_id = 'MAIN'").fetchone()[0]
    level = dict(database.execute('SELECT srt_id, mea_level FROM sort JOIN measure ON mea_id = srt_mea_id'))
    printed = {}
    for line in open(printed_name, encoding='utf-8'):
        words = line.split()
        if len(words) > 9 and words[0].isdigit() and words[1] in CHOSEN:
            printed[words[1]] = words[2:10]
    faults = 0
    for identity in CHOSEN:
        by_draw = {}
        for draw, rank, hits, division in database.execute(TRACKS if level[identity] == 'TRACK' else METHODS,
                                                           (identity,)):
            by_draw.setdefault(draw, []).append((rank, hits, division))
        top, lead, prize, whole = [], [], [], []
        for rows in by_draw.values():
            first = [row for row in rows if row[0] <= 3]
            if first:
                top.append(statistics.fmean(row[1] for row in first) - fair_main)
                prize.append(statistics.fmean(1.0 if row[2] else 0.0 for row in first))
                lead.append(len(first))
            if (found := slope(rows)) is not None:
                whole.append(found)
        again = [f'{len(top)}', f'{statistics.fmean(lead):.1f}', f'{statistics.fmean(top):+.3f}', f'{z_of(top):+.2f}',
                 f'{statistics.fmean(whole):+.3f}', f'{z_of(whole):+.2f}', f'{100 * statistics.fmean(prize):.2f}']
        was = printed.get(identity, [])[:7]
        same = len(was) == 7 and all(abs(float(a) - float(b)) <= 10 ** -len(a.split('.')[-1]) * 1.5 if '.' in a
                                     else a == b for a, b in zip(again, was))
        faults += not same
        print(f'{identity:<16} worked again: {"  ".join(again)}')
        print(f'{"":<16} as printed:   {"  ".join(was)}   {"the same" if same else "DIFFERENT"}')
    print('ALL FOUR THE SAME' if not faults else f'{faults} DIFFERENT')
    return 1 if faults else 0


sys.exit(main(sys.argv[1], sys.argv[2]))
