"""R-062 (PCF), on FAIR INVENTED DRAWS ONLY: would relaunches stop if a flight could go on for 5,000 boxes and not 1,000? The owner's
question of 2 January 2027, 12:33.

The preview program (exchange/PCF/PREVIEW/pcf_preview.py) makes the last draws of each game again with longer limits, everything else alike.
Counted: flights, those launched again, the most launches, and the tickets that come out different from those of 1,000 boxes. Then, for the
flights that the longest limit still launches again: is their path a closed loop? A direction of a boxes down for every b across, a and b
whole numbers, comes back to its start after k turns of the board, when k x a and k x b are whole boards, and from then on passes the same
places for ever: what has not caught it in one round never will.
Run from a_p_r_i_r_DEV with PYTHONPATH=src:DB/AV:../exchange/PCF/PREVIEW:
    python3 -B ../exchange/CLAUDE_WEB_TOOLS/pcf_r062/longer_flights.py <folder for the samples> <draws> <limit> [<limit> ...]"""
import io
import sqlite3
import sys
from contextlib import redirect_stdout
from fractions import Fraction
from math import ceil, hypot, lcm
from pathlib import Path
from time import perf_counter

import pcf_preview as preview


def loop(down: float, across: float, rows: int, cols: int):
    """The boxes of one round of a path that closes, or None if no whole numbers up to 2,000 give its direction."""
    small, large = sorted((abs(down), abs(across)))
    slope = Fraction(small / large).limit_denominator(2000)
    if abs(float(slope) - small / large) > 1e-12:
        return None
    a, b = (slope.numerator, slope.denominator) if abs(down) < abs(across) else (slope.denominator, slope.numerator)
    turns = next(k for k in range(1, lcm(rows, cols) + 1) if k * a % rows == 0 and k * b % cols == 0)
    return turns * hypot(a, b)


def main(folder: Path, draws: int, limits: list) -> None:
    for game in preview.BOARDS:
        first = None
        print(f'{game}, {draws} draws, every recipe')
        for limit in limits:
            preview.LIMIT, preview.PARTS = limit, ceil(limit / preview.PIECE)
            begun = perf_counter()
            with redirect_stdout(io.StringIO()):
                preview.main(folder, game, draws)
            took = perf_counter() - begun
            base = sqlite3.connect(folder / f'R062A_SINGLE_{game}_INVENTED_PREVIEW.sqlite')
            tickets = dict((one[:2], one[2:]) for one in base.execute('SELECT tkt_prd_id, tkt_end, tkt_numbers, tkt_powerball FROM ticket'))
            first = first or tickets
            changed = sum(tickets[key] != one for key, one in first.items())
            size = (folder / f'R062A_SINGLE_{game}_INVENTED_PREVIEW.sqlite').stat().st_size / 1e6
            print(f'  limit {limit:,} boxes: {took:.0f} s, {size:.0f} MB; tickets that differ from those of {limits[0]:,}: {changed:,} of '
                  f'{len(first):,}')
            for name, top, flights, again, most in base.execute(
                    'SELECT brl_name, flt_order <= brl_particles, COUNT(*), SUM(flt_launch > 1), MAX(flt_launch) FROM flight '
                    'JOIN barrel ON brl_id = flt_brl_id GROUP BY 1, 2 ORDER BY 1, 2 DESC'):
                print(f'    {name:<10} {"for TOP" if top else "going on":<9} {flights:>9,} flights, launched again {again:>7,} '
                      f'({100 * again / flights:.3f}%), most launches {most}')
        for name, rows, cols in base.execute('SELECT brl_name, brl_rows, brl_cols FROM barrel').fetchall():
            closed = beyond = 0
            rounds, ways = [], {}
            for down, across, length, vector, share, flights in base.execute('''
                    SELECT pth_down, pth_across, way_prior_history_length_considered, way_initial_vector_type, fld_share, COUNT(*)
                    FROM flight JOIN barrel ON brl_id = flt_brl_id JOIN prediction ON prd_id = flt_prd_id
                         JOIN recipe ON rcp_id = prd_rcp_id JOIN field ON fld_id = rcp_fld_id JOIN way ON way_id = rcp_way_id
                         JOIN start ON stt_lcs_id = prd_lcs_id AND stt_brl_id = flt_brl_id
                              AND stt_particle = (flt_order - 1) % brl_particles + 1
                         JOIN path ON pth_id = stt_pth_id
                    WHERE flt_launch > 1 AND brl_name = ? GROUP BY 1, 2, 3, 4, 5''', (name,)):
                one = loop(down, across, rows, cols)
                if one is not None and one <= limits[-1]:
                    closed += flights
                    rounds.append(one)
                else:
                    beyond += flights
                key = f'{length}, {"ANY" if vector == "ANY" else "an average"}, {100 * share:.0f}%'
                ways[key] = ways.get(key, 0) + flights
            print(f'  {name}, still launched again at {limits[-1]:,}: {closed + beyond:,}. On a closed loop: {closed:,}'
                  + (f', the longest round {max(rounds):,.0f} boxes' if rounds else '') + f'; others: {beyond:,}')
            print('    ' + '; '.join(f'{key}: {many:,}' for key, many in sorted(ways.items(), key=lambda each: -each[1])))
        base.close()


if __name__ == '__main__':
    main(Path(sys.argv[1]), int(sys.argv[2]), [int(one) for one in sys.argv[3:]])
