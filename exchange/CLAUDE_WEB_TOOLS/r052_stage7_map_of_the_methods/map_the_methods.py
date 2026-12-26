"""THE MAP (R-052 stage 7, for roadmap stage 6): which methods say different things, and which repeat others?

Run it from the DB folder of a tree, one game at a time (a minute or so; read-only; it writes no file, it prints):
    DB_PYTHON.bat <this file> POWERBALL [MEMORY]
    DB_PYTHON.bat <this file> OZLOTTO [MEMORY]

It compares PREDICTIONS WITH PREDICTIONS. No forecast is held against the result of its draw, so nothing here can say
that a method is good or bad, and no lucky winner can come out of it. It reads the main barrel's numbers alone.

THE RULE (written before any real figure was seen; 26 December 2026, decision log entry 1478):
  The draws: the later half of the draws with forecasts, so that long and short memories have had time to differ.
  1. LIKENESS of two methods: at each draw, how alike their orders of ALL the numbers are (the correlation of the ranks,
     ties sharing theirs: +1 the same order, 0 unrelated, -1 upside down); the mean over the draws both forecast.
     A method that is another's upside down (its TOP the other's WORST) is as much its variation as a copy: so the
     size of the likeness counts, and a mirror is marked.
  2. GROUPS: methods are put together while the mean likeness between two groups is at least a chosen mark (average
     linkage). NEAR-COPY 0.90, CLOSE KIN 0.70, RELATED 0.50. The marks are a convenience, not a law of nature.
  3. HOW MANY VOICES: (the sum of the likeness table's eigenvalues) squared over the sum of their squares. 106 for
     methods with nothing in common, 1 for 106 copies.
  4. PLAIN COUNTING: how much of a method's order three plain facts give (a straight-line fit at each draw, less what
     any three facts would give by chance): how often the number has been drawn in all, how often in the last 26
     draws, and how long since it was last drawn. 1.00: it is counting in another dress. About 0: something else.
  THE CONTROL: the same table with every method's numbers shuffled at every draw. It should show no groups.
"""
import sys
import time
from collections import Counter

import numpy
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.spatial.distance import squareform
from scipy.stats import rankdata

import db_session           # the supplied helper: DB_PYTHON.bat makes it importable

MARKS = ((0.90, 'NEAR-COPY'), (0.70, 'CLOSE KIN'), (0.50, 'RELATED'))
RECENT = 26                 # the draws the second plain fact looks back over
SEED = 20261226


def say(words: str = '') -> None:
    """Print one line at once."""
    print(words, flush=True)


def ranks_of(scores: numpy.ndarray) -> numpy.ndarray:
    """Each method's order of the numbers, centred and of length 1, so that a product of two is their correlation.
    scores: a row for each method (the highest score is first). A method that scores every number alike is all nan."""
    ranks = rankdata(-scores, axis=1)
    ranks -= ranks.mean(axis=1, keepdims=True)
    size = numpy.sqrt((ranks ** 2).sum(axis=1, keepdims=True))
    with numpy.errstate(invalid='ignore', divide='ignore'):
        return numpy.where(size > 0, ranks / size, numpy.nan)


class Table:
    """The mean likeness of every two methods, built draw by draw."""

    def __init__(self, count: int) -> None:
        self.total, self.draws = numpy.zeros((count, count)), numpy.zeros((count, count))

    def add(self, here: numpy.ndarray, ranks: numpy.ndarray) -> None:
        """One draw. here: the methods' places in the table.  ranks: their rows, as ranks_of gives them."""
        good = ~numpy.isnan(ranks[:, 0])
        at = numpy.ix_(here[good], here[good])
        self.total[at] += ranks[good] @ ranks[good].T
        self.draws[at] += 1

    def mean(self) -> numpy.ndarray:
        """The table; 0 where two methods have no draw in common."""
        table = numpy.divide(self.total, self.draws, out=numpy.zeros_like(self.total), where=self.draws > 0)
        numpy.fill_diagonal(table, 1.0)
        return table


def groups(table: numpy.ndarray, mark: float) -> numpy.ndarray:
    """The number of the group each method is in, at a mark of likeness."""
    apart = numpy.clip(1.0 - numpy.abs(table), 0.0, 1.0)
    numpy.fill_diagonal(apart, 0.0)
    return fcluster(linkage(squareform(apart, checks=False), 'average'), 1.0 - mark, 'distance')


def voices(table: numpy.ndarray) -> float:
    """How many methods with nothing in common would spread as widely as these (3 at the top)."""
    values = numpy.linalg.eigvalsh(table)
    return float(values.sum() ** 2 / (values ** 2).sum())


def main(word: str, memory: bool) -> int:
    """Make the map of one game and print it. word: a game or a database's file name.  memory: True to work on a copy
    of the whole database in memory."""
    began = time.monotonic()
    database = db_session.connect(word, readonly=True, memory=memory)
    game = database.execute('SELECT gam_id FROM game').fetchone()[0]
    low, high = database.execute("SELECT bar_low, bar_high FROM barrel WHERE bar_id = 'MAIN'").fetchone()
    span = high - low + 1
    names = [row[0] for row in database.execute('SELECT var_identity FROM variant ORDER BY 1')]
    titles = dict(database.execute('SELECT var_identity, var_title FROM variant'))
    place = {name: index for index, name in enumerate(names)}
    drawn = {}
    for draw, number in database.execute("SELECT dnm_drw_number, dnm_number FROM drawn_number WHERE dnm_bar_id = "
                                         "'MAIN' AND dnm_is_supplementary = 0 ORDER BY 1"):
        drawn.setdefault(draw, []).append(number - low)
    targets = [row[0] for row in database.execute('SELECT DISTINCT fnm_drw_number FROM forecast_number ORDER BY 1')]
    targets = targets[len(targets) // 2:]
    say()
    say(f'THE MAP OF THE METHODS - {game} - predictions against predictions; no result of a draw is used')
    say(f'The database: {database.found.path.name}. {len(names)} methods; draws {targets[0]} to {targets[-1]} '
        f'({len(targets)}, the later half); the main barrel, {span} numbers.')

    chance = numpy.random.default_rng(SEED)
    real, control = Table(len(names)), Table(len(names))
    plain, fitted = numpy.zeros(len(names)), numpy.zeros(len(names))
    for position, target in enumerate(targets):
        rows = database.execute('SELECT fnm_var_identity, fnm_number, fnm_forecast_score FROM forecast_number WHERE '
                                "fnm_drw_number = ? AND fnm_bar_id = 'MAIN' ORDER BY 1, 2", (target,)).fetchall()
        here = numpy.array([place[name] for name, _, _ in rows[::span]])
        scores = numpy.array([score for _, _, score in rows], dtype=float).reshape(len(here), span)
        ranks = ranks_of(scores)
        real.add(here, ranks)
        control.add(here, chance.permuted(ranks, axis=1))

        earlier = [drawn[draw] for draw in sorted(drawn) if draw < target]       # only the draws before the target
        hits = numpy.zeros((len(earlier), span))
        for row, numbers in enumerate(earlier):
            hits[row, numbers] = 1.0
        since = numpy.array([numpy.flatnonzero(hits[::-1, number])[0] if hits[:, number].any() else len(earlier)
                             for number in range(span)], dtype=float)
        facts = numpy.column_stack([rankdata(fact) for fact in (hits.sum(axis=0), hits[-RECENT:].sum(axis=0), since)])
        base, _ = numpy.linalg.qr(facts - facts.mean(axis=0))
        good = ~numpy.isnan(ranks[:, 0])
        share = ((ranks[good] @ base) ** 2).sum(axis=1)
        plain[here[good]] += 1.0 - (1.0 - share) * (span - 1) / (span - 1 - facts.shape[1])
        fitted[here[good]] += 1
        if (position + 1) % 50 == 0:
            print(f'  ... {position + 1} of {len(targets)} draws, {time.monotonic() - began:.0f} s', file=sys.stderr,
                  flush=True)
    database.close()
    plain = numpy.divide(plain, fitted, out=numpy.full(len(names), numpy.nan), where=fitted > 0)
    silent = [name for name, count in zip(names, fitted) if count == 0]
    placed = numpy.flatnonzero(fitted > 0)                  # a method that never tells two numbers apart has no place
    names, plain = [names[one] for one in placed], plain[placed]
    table, shuffled = real.mean()[numpy.ix_(placed, placed)], control.mean()[numpy.ix_(placed, placed)]

    say()
    say('1. HOW MANY DIFFERENT THINGS ARE BEING SAID')
    say('   (voices: a crowd of near-copies counts for little more than one, so it falls well below the groups)')
    say(f'   voices: {voices(table):.1f} among {len(names)} methods (the shuffled control: {voices(shuffled):.1f})')
    for mark, words in MARKS:
        found, control_found = groups(table, mark), groups(shuffled, mark)
        alone = sum(1 for size in Counter(found).values() if size == 1)
        say(f'   {words:<9} (likeness {mark:.2f} or more): {len(set(found)):>3} groups, {alone} of them one method '
            f'alone (the control: {len(set(control_found))} groups)')
    if silent:
        say(f'   Every number scored alike at every one of these draws, so not placed: {", ".join(silent)}')

    kin = groups(table, 0.70)
    order = sorted(set(kin), key=lambda group: (-numpy.sum(kin == group), group))
    say()
    say('2. THE GROUPS AT CLOSE KIN. "counting": how much plain counting gives. "nearest": the likest other method.')
    say('   A minus sign: it is the upside down of the group\'s first. = marks a near-copy (0.90) of its nearest.')
    sizes = numpy.abs(table - numpy.eye(len(names)))
    for count, group in enumerate(order):
        members = sorted(numpy.flatnonzero(kin == group), key=lambda one: -numpy.abs(table[one, kin == group]).mean())
        if len(members) == 1:
            break
        within = numpy.abs(table[numpy.ix_(members, members)])[numpy.triu_indices(len(members), 1)].mean()
        say(f'   GROUP {count + 1}: {len(members)} methods of {len({names[one].split("/")[0] for one in members})} '
            f'families, mean likeness {within:.2f}')
        for one in members:
            near = int(numpy.argmax(sizes[one]))
            sign = '-' if table[members[0], one] < 0 else ' '
            say(f'     {sign}{names[one]:<40} counting {plain[one]:+.2f}  nearest {table[one, near]:+.2f}'
                f'{"=" if sizes[one, near] >= 0.90 else " "} {names[near]}')
    say()
    say('3. THE METHODS THAT STAND ALONE at close kin, the least like any other first')
    alone = [int(numpy.flatnonzero(kin == group)[0]) for group in order if numpy.sum(kin == group) == 1]
    for one in sorted(alone, key=lambda one: sizes[one].max()):
        near = int(numpy.argmax(sizes[one]))
        say(f'      {names[one]:<40} counting {plain[one]:+.2f}  nearest {table[one, near]:+.2f}  {names[near]:<40} '
            f'{titles[names[one]][:60]}')
    say()
    say(f'4. PLAIN COUNTING gives more than half of {int((plain > 0.5).sum())} methods\' order, a tenth to a half of '
        f'{int(((plain <= 0.5) & (plain > 0.1)).sum())}\'s, and less than a tenth of {int((plain <= 0.1).sum())}\'s.')
    say()
    say('HOW TO READ IT: a method alike to another is not wrong, and one that stands alone is not better: likeness')
    say('says only whether it adds a different view. Two methods can be alike in one game and apart in the other.')
    whole = time.monotonic() - began
    say(f'Worked {"IN MEMORY" if memory else "ON DISK"}, {whole:.1f} s.')
    return 0


if __name__ == '__main__':
    if len(sys.argv) not in (2, 3) or sys.argv[2:] not in ([], ['MEMORY']):
        say('Usage, from the DB folder of a tree: DB_PYTHON.bat <this file> POWERBALL [MEMORY]   (or OZLOTTO)')
        sys.exit(2)
    sys.exit(main(sys.argv[1], sys.argv[2:] == ['MEMORY']))
