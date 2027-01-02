"""PCF (R-062), step 6: the reviewer's turn 31 looked at, on FAIR INVENTED DRAWS ONLY. Which of its examples does design v0.3 really let
through?

  M4: each example is planted by itself in a sound trial database; do the twelve checks of v0.3 (and the keys) notice it?
  M2: a run is stopped after its last draw and before its checks, with a fault in that draw; does the next start notice it?
  M5: a history in which one Powerball is drawn every time; are the boxes that are not there, marked 9, taken for real circles?
  Keys: a list that begins with seed 5 alone.
It belongs to design v0.3 and runs with its files, at commit c5e3ca68; v0.4's pcf_design_trial.py plants the same examples itself.
Run from a_p_r_i_r_DEV as pcf_design_trial.py, with :../exchange/PCF/DESIGN:../exchange/CLAUDE_WEB_TOOLS/pcf_r062 added to PYTHONPATH:
    python3 -B ../exchange/PCF/DESIGN/pcf_turn31_looked_at.py"""
import sqlite3
import tempfile
from pathlib import Path

import numpy as np

import b_whole_speed as speed
import one_routine
import pcf_design_trial as trial

old = trial.old
NEXT = '(SELECT MAX(prd_id) FROM prediction WHERE prd_lcs_id IS NOT NULL)'
GROUP = '(SELECT bin_tgt_number FROM chance_bin ORDER BY 1 DESC LIMIT 1)'
IN_A = {
    'the WORST ticket of a prediction not scored yet is missing': f"DELETE FROM ticket WHERE tkt_end = 'WORST' AND tkt_prd_id = {NEXT}",
    'a whole prediction not scored yet is missing': (
        f'DELETE FROM flight WHERE flt_prd_id = {NEXT}', f'DELETE FROM ticket WHERE tkt_prd_id = {NEXT}',
        f'DELETE FROM prediction WHERE prd_id = {NEXT}'),
    'the start of one particle is missing': 'DELETE FROM start WHERE (stt_lcs_id, stt_brl_id, stt_particle) = '
                                            '(SELECT MAX(stt_lcs_id), 1, 3 FROM start)',
    "a prediction is tied to another draw's work":
        f'UPDATE prediction SET prd_mad_id = (SELECT MIN(mad_id) FROM made WHERE mad_run_id = 1) WHERE prd_id = {NEXT}',
    'all bins of one board and end are missing':
        f"DELETE FROM chance_bin WHERE bin_tgt_number = {GROUP} AND bin_brl_id = 1 AND bin_end = 'TOP'",
    'a catch is moved from one circle to another': (
        f"UPDATE chance_bin SET bin_caught = bin_caught + 1 WHERE bin_tgt_number = {GROUP} AND bin_brl_id = 1 AND bin_end = 'TOP' "
        'AND bin_way_id = 1 AND bin_fld_id = 1 AND bin_tenth = 5',
        f"UPDATE chance_bin SET bin_caught = bin_caught - 1 WHERE bin_tgt_number = {GROUP} AND bin_brl_id = 1 AND bin_end = 'TOP' "
        'AND bin_way_id = 2 AND bin_fld_id = 2 AND bin_tenth = 5'),
    'a number of WORST is not whole': f"UPDATE ticket SET tkt_numbers = '1.5 ' || SUBSTR(tkt_numbers, INSTR(tkt_numbers, ' ') + 1) "
                                      f"WHERE tkt_end = 'WORST' AND tkt_prd_id = {NEXT}",
    'how many of the last draw came again is wrong': "UPDATE score SET scr_hits_from_last = scr_hits_from_last + 1 WHERE "
                                                     "(scr_prd_id, scr_end) = (SELECT MAX(scr_prd_id), 'TOP' FROM score)",
    'a score stands at a draw that is not known': f"INSERT INTO score SELECT tkt_prd_id, tkt_end, 1, 0, 0, 0, 0 FROM ticket WHERE "
                                                  f"tkt_prd_id = {NEXT} AND tkt_end = 'TOP'",
}
COUNT = '(SELECT MAX(cnt_prd_id) FROM capture_count)'
IN_B = {
    'a count of the first half is negative':
        f'UPDATE capture_count SET cnt_times_first_half = -5 WHERE cnt_prd_id = {COUNT} AND cnt_brl_id = 1 AND cnt_number = 5',
    'the first and last example tickets are missing': f'DELETE FROM example_ticket WHERE ext_prd_id = {COUNT}',
    'the tally of the flights is missing': f'DELETE FROM flight_tally WHERE tly_prd_id = {COUNT}',
}


def planted(book: trial.Book, key: int, faults: dict) -> None:
    base = book.base
    base.commit()
    for what, words in faults.items():
        base.execute('PRAGMA foreign_keys = OFF')
        changed = [base.execute(one).rowcount for one in ((words,) if isinstance(words, str) else words)]
        assert min(changed) >= 1, (what, changed)
        found = book.faults(key)
        base.rollback()
        print(f'  {what}: {"noticed by " + ", ".join(found) if found else "NOT NOTICED"}')


def stopped(folder: Path) -> None:
    """A run stopped after its last draw was written and before it was scored and checked; then started again."""
    book = trial.Book(folder / 'stopped.sqlite', 'POWERBALL', 'R062A', 1)
    last = len(book.numbers)
    book.learn(last)
    key = book.begin_run(trial.WHOLE)
    for target in (last - 1, last):
        book.one_draw(key, target, book.recipes, True)
    book.base.execute("UPDATE ticket SET tkt_numbers = '1 2 3 4 5 6 7' WHERE tkt_end = 'TOP' AND "
                      'tkt_prd_id = (SELECT MAX(flt_prd_id) FROM flight)')
    book.base.commit()
    did = book.run(trial.WHOLE, last, last - 1)
    print(f"  the next start: {did['draws']} draws to make, {did['scored']:,} tickets scored, its checks: {did['faults'] or 'all sound'}; "
          f"the checks of the stopped run, had they been asked: {book.faults(key) or 'all sound'}")


def one_powerball(folder: Path) -> None:
    """A history in which Powerball 1 came every time: lawful, and as far from ordinary as can be."""
    its = {}
    for form in ('9', 'infinity', 'the reference, one run at a time'):
        book = trial.Book(folder / 'one.sqlite', 'POWERBALL', 'R062B', 400)
        book.balls = [0] * len(book.balls)
        book.boards = [old.Board('POWERBALL', facts, book.mains if facts[0] == 1 else np.array(book.balls)[:, None])
                       for facts in old.BOARDS['POWERBALL']]
        target = len(book.numbers) - 1
        board = book.boards[1]
        known = board.before(target, book.numbers[0] + target)
        weight = np.maximum(known['times'], 1) * board.numbers / (board.places * target)
        radius, rank = .5 ** .5 * weight, known['rank'].tolist()
        name = 'POWERBALL', board.name, book.numbers[0] + target, 'seed', book.pulses[0][1]
        catch, headings = trial.Rows(('CATCH', *name), 400), trial.Rows(('ANY', *name), 400)
        turn, tables = np.floor(360 * headings.values[:, :1]).astype(int), {}
        if form.startswith('the'):
            caught = []
            for repeat in range(400):
                down, across = trial.heading(int(turn[repeat, 0]))
                path = old.Path_(1, board, 0, old.atan2(down, across), (down, across), [radius.tolist()], float(radius.max()), rank)
                dice = iter(catch.values[repeat].tolist())
                bins = [[[0, 0, 0., 0] for _ in range(11)] for _ in range(2)]
                caught.append(old.fly([path], 0, 20, 19, dice, bins)[0][2])
            its[form] = np.array(caught)
            continue

        def piece(at, used, one=0):
            near, number = speed.shifted(tables, board, one, at, used, rank, float(radius.max()))
            return (np.where(near == 9., np.inf, near), number) if form == 'infinity' else (near, number)
        its[form] = one_routine.ForB().many([piece], turn, radius, catch)[0][:, 0]
    print(f'  the largest circle: {radius.max():.1f} boxes; the numbers caught that differ from the reference in 400 runs: '
          + '; '.join(f'missing boxes marked {form}: {int((its[form] != its["the reference, one run at a time"]).sum())}'
                      for form in ('9', 'infinity')))


def main() -> None:
    folder = Path(tempfile.mkdtemp())
    for experiment, faults, repeats in (('R062A', IN_A, 1), ('R062B', IN_B, 200)):
        book = trial.Book(folder / f'{experiment}.sqlite', 'POWERBALL', experiment, repeats)
        last = len(book.numbers)
        did = book.run(trial.WHOLE, last, last - 2 if experiment == 'R062A' else last - 1)
        print(f"M4, {experiment}, Powerball, {did['draws']} draws; before any fault: {did['faults'] or 'all sound'}")
        planted(book, 1, faults)
    print('M2, a run stopped between its last draw and its checks, one ticket wrong:')
    stopped(folder)
    print('M5, Powerball 1 drawn every time, large circle at 100%, weighted:')
    one_powerball(folder)
    book = trial.Book(folder / 'seed.sqlite', 'POWERBALL', 'R062A', 1)
    book.learn(len(book.numbers))
    try:
        book.begin_run({**trial.WHOLE, 'SEED': (5,)})
        said = 'taken'
    except sqlite3.IntegrityError as fault:
        said = f"the trial called it seed {book.base.execute('SELECT sed_id FROM seed').fetchone()[0]} and stopped ({fault})"
    print(f'Keys, a list that begins with seed 5 alone: {said}')


if __name__ == '__main__':
    main()
