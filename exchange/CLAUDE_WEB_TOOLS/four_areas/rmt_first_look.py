"""A first look, on INVENTED draws only: what could a random-matrix study of the numbers' co-movement see?

usage: python3 -B rmt_first_look.py        (about a minute; numpy only; it reads no real draw)

The study it sizes (not yet specified; see the note beside this file): take the table of which numbers were drawn at
each draw (a row a draw, a column a number, 1 where drawn), and ask of it two things that fair draws settle exactly:
  SAME DRAW: the largest eigenvalue of the numbers' covariance matrix: do some numbers come up TOGETHER?
  NEXT DRAW: the largest singular value of the covariance between one draw and the next: does what came up bear on
             what comes up next, in any combination of numbers?
Luck's yardstick is made by scoring invented fair draws the same way (the 1-in-20 mark of each figure).

The planted world, to see what the study would catch: two hidden states of the machine (two ball sets, say). In one,
half the numbers are each (1 + s) / (1 - s) times as likely at each pick as the other half; in the other state it is
the other way about. The state stays as it is from one draw to the next with probability "stay".
"""
import numpy

SETS, SEED = 400, 20261226
chance = numpy.random.default_rng(SEED)


def draws(count: int, span: int, drawn: int, size: float, stay: float) -> numpy.ndarray:
    """SETS histories of count draws: [set, draw, number] is 1 where drawn. size 0 is a fair machine."""
    lean = numpy.where(numpy.arange(span) < span // 2, 1.0, -1.0) * size
    state = numpy.ones((SETS, count))
    flips = chance.random((SETS, count)) > stay
    for draw in range(1, count):
        state[:, draw] = numpy.where(flips[:, draw], -state[:, draw - 1], state[:, draw - 1])
    weights = numpy.log1p(state[:, :, None] * lean[None, None, :])
    keys = weights + chance.gumbel(size=(SETS, count, span))            # the top keys are a weighted draw without return
    picked = numpy.argpartition(-keys, drawn - 1, axis=2)[:, :, :drawn]
    table = numpy.zeros((SETS, count, span))
    numpy.put_along_axis(table, picked, 1.0, axis=2)
    return table


def figures(table: numpy.ndarray) -> tuple:
    """(SAME DRAW, NEXT DRAW) for each history."""
    centred = table - table.mean(axis=1, keepdims=True)
    same = numpy.einsum('sdi,sdj->sij', centred, centred) / table.shape[1]
    following = numpy.einsum('sdi,sdj->sij', centred[:, :-1], centred[:, 1:]) / (table.shape[1] - 1)
    return numpy.linalg.eigvalsh(same)[:, -1], numpy.linalg.svd(following, compute_uv=False)[:, 0]


for game, count, span, drawn in (('POWERBALL-like', 452, 35, 7), ('OZLOTTO-like', 240, 47, 7)):
    fair_same, fair_next = figures(draws(count, span, drawn, 0.0, 0.5))
    marks = numpy.percentile(fair_same, 95), numpy.percentile(fair_next, 95)
    print(f'{game}: {count} draws, {drawn} of {span}; {SETS} invented histories for each line')
    print('   times as likely   stay   caught by SAME DRAW   caught by NEXT DRAW   (a fair machine is "caught" 5 times in 100)')
    for size in (0.05, 0.10, 0.15, 0.20, 0.30):
        for stay in (0.5, 0.9):
            same, following = figures(draws(count, span, drawn, size, stay))
            print(f'   {(1 + size) / (1 - size):>10.2f}      {stay:>5.1f}   {100 * (same > marks[0]).mean():>12.0f} in 100'
                  f'   {100 * (following > marks[1]).mean():>12.0f} in 100')
