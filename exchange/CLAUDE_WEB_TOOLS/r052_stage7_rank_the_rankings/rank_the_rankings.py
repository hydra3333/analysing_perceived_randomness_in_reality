"""EXPLORATION (R-052 stage 7): do the leaders of each ranking hit more AT THE NEXT DRAW than luck gives?

Run it from the DB folder of a tree, one game at a time (a minute or two each; it says what it is doing):
    DB_PYTHON.bat <this file> POWERBALL
    DB_PYTHON.bat <this file> OZLOTTO
With the word MEMORY after the game the whole database is first loaded into memory and worked in there:
    DB_PYTHON.bat <this file> POWERBALL MEMORY
It opens the game's latest database read-only, changes nothing and writes no file: it prints.

THE RULE, WRITTEN BEFORE ANY RESULT WAS LOOKED AT (26 December 2026; the owner chose the yardsticks, main hits and
prizes; decision log entry 1473):
  For each ranking the reports make (each row of the table "sort") and each draw D that has its ranking report:
    1. take the ranking as it was REPORTED THROUGH D. Nothing later than D is in it;
    2. look at draw D + 1 alone: what did each ranked prediction do there?
  A ranking of tracks lists TOP and WORST predictions alike, so its leaders are whichever predictions it puts first. A
  ranking of whole methods lists methods, and a method's prediction is its TOP one.
  THE MAIN FIGURE, "TOP 3": the main numbers hit at D + 1 by the predictions in places 1 to 3 at D (every one that ties
    there), a ticket, less luck's figure; the mean over the draws.
  BESIDE IT, for reading only:
    "LIST": the same hits over the whole list, as the top of the list less its bottom (the slope of a straight line
    through hits against standing, ties sharing their places);
    "PRIZES": prizes of any division won at D + 1 by the same leaders, for 100 tickets, beside luck's figure;
    "PB" (Powerball only): the Powerball hit at D + 1 by the same leaders, for 100 tickets, beside luck's figure.
  Z is a figure's mean over the draws divided by its standard error, taken from how the figure varied from draw to
  draw. If the draws are fair, draw D + 1 owes nothing to anything through D, so each draw's figure has luck's mean
  whatever the ranking, and the draws' figures do not lean on one another: Z is then near nought, give or take 1.
  LUCK'S YARDSTICK: with many rankings the best will look good by luck alone. So the real draw at each D + 1 is
  replaced by fair numbers taken at random, the same predictions and rankings are scored against them, and the best
  and the worst Z among the rankings are noted; that is done SETS times. It says how far luck alone carries the best.

WHAT IT CANNOT SHOW: it is exploration, and what it finds is suggestive only. The rule was made after the outcomes were
there to be seen, the rankings are those of today's methods looking back, and many of them are much alike. One game at
a time; the draw number is the only order used; nothing is read by date.
"""
import math
import sys
import time

import numpy

import db_session           # the supplied helper: DB_PYTHON.bat makes it importable

LEADERS = 3                 # the places of a ranking that are its leaders
SETS = 1000                 # how many sets of fair draws make luck's yardstick
SEED = 20261226             # the same seed and numpy give the same yardstick again
CHEAT, RANDOM = 'a ranking that cheats, by looking at the next draw', 'a ranking in random order'


def say(words: str = '') -> None:
    """Print one line at once, so that a wait is never silent."""
    print(words, flush=True)


def shared_places(ranks: numpy.ndarray) -> numpy.ndarray:
    """The places 1 to n of these ranks, ties sharing the mean of theirs. For example [1, 1, 3] gives [1.5, 1.5, 3]."""
    _, inverse, counts = numpy.unique(ranks, return_inverse=True, return_counts=True)
    ends = numpy.cumsum(counts)
    return (ends - (counts - 1) / 2.0)[inverse]


def weights(where: numpy.ndarray, ranks: numpy.ndarray, size: int) -> tuple:
    """A ranking's two rows of weights over a draw's predictions, and how many lead.

    where: the positions, among the draw's size predictions, of those the ranking ranks.  ranks: their ranks as
    reported (1 is first).  Returns (leaders, whole, count): leaders gives the mean over those in places 1 to
    LEADERS, or None if there is none; whole gives the slope of a straight line through a figure against standing
    (1 at the top of the list, 0 at its bottom), or None where every one ties; count is how many lead.
    """
    leaders = whole = None
    first = where[ranks <= LEADERS]
    if len(first):
        leaders = numpy.zeros(size)
        leaders[first] = 1.0 / len(first)
    if len(where) > 1:
        standing = 1.0 - (shared_places(ranks) - 1.0) / (len(where) - 1.0)
        centred = standing - standing.mean()
        spread = float(centred @ centred)
        if spread > 0.0:
            whole = numpy.zeros(size)
            whole[where] = centred / spread
    return leaders, whole, len(first)


def z_of(values: list) -> tuple:
    """(mean, Z, how many) of a figure's values draw by draw; Z is nan where it cannot be worked out."""
    count = len(values)
    if count < 2:
        return (values[0] if values else math.nan), math.nan, count
    mean = sum(values) / count
    spread = math.sqrt(sum((value - mean) ** 2 for value in values) / (count - 1))
    return mean, (mean / (spread / math.sqrt(count)) if spread > 0.0 else math.nan), count


def fair_sets(chance: numpy.random.Generator, span: int, drawn: int) -> numpy.ndarray:
    """SETS fair draws of a barrel, one a row: 1 where a number is drawn. span: how many numbers the barrel has."""
    picks = numpy.argpartition(chance.random((SETS, span)), drawn - 1, axis=1)[:, :drawn]
    sets = numpy.zeros((SETS, span))
    numpy.put_along_axis(sets, picks, 1.0, axis=1)
    return sets


def main(word: str, memory: bool) -> int:
    """Work the whole thing out for one game and print it. word: POWERBALL, OZLOTTO or a database's file name.
    memory: True to work on a copy of the whole database in memory."""
    began = time.monotonic()
    database = db_session.connect(word, readonly=True, memory=memory)
    opening = time.monotonic() - began
    game, fair_prize = database.execute('SELECT gam_id, gam_fair_any_prize FROM game').fetchone()
    low, high, drawn, fair_main = database.execute(
        "SELECT bar_low, bar_high, bar_drawn_count, bar_fair_hits_a_draw FROM barrel WHERE bar_id = 'MAIN'").fetchone()
    second = database.execute("SELECT bar_fair_hits_a_draw FROM barrel WHERE bar_id = 'POWERBALL'").fetchone()
    fair_second = second[0] if second else None
    span = high - low + 1
    sorts = database.execute('SELECT srt_id, mea_level, srt_title FROM sort JOIN measure ON mea_id = srt_mea_id '
                             'ORDER BY sort.rowid').fetchall()
    number_of = {identity: index for index, (identity, _, _) in enumerate(sorts)}
    draws = [row[0] for row in database.execute(
        'SELECT trr_drw_number FROM track_ranking UNION SELECT mtr_drw_number FROM method_ranking ORDER BY 1')]
    file_name = database.found.path.name
    role, stamp, last = database.execute('SELECT bld_tree_role, bld_stamp, bld_last_drw_number FROM build').fetchone()

    say()
    say(f'RANKING THE RANKINGS BY WHAT THEIR LEADERS DID AT THE NEXT DRAW - {game} - EXPLORATION, SUGGESTIVE ONLY')
    say(f'The database: {file_name} (tree {role}, built {stamp}, through draw {last}).')
    say(f'Reading {len(sorts)} rankings at {len(draws)} draws and scoring {SETS:,} sets of fair draws: a minute '
        f'or two.')

    chance = numpy.random.default_rng(SEED)
    seen = {name: [[] for _ in sorts] for name in ('top', 'list', 'prize', 'second', 'lead')}
    controls = {name: [] for name in (CHEAT, RANDOM, 'TOP', 'WORST')}
    totals = {name: numpy.zeros((2, len(sorts), SETS)) for name in ('top', 'list')}
    used = {name: numpy.zeros(len(sorts)) for name in ('top', 'list')}
    checked = wrong = pairs = 0
    for position, draw in enumerate(draws):
        outcome = database.execute('SELECT tkr_var_identity, tkr_type, tkr_main_matches, tkr_powerball_matches, '
                                   'tkr_division FROM ticket_result WHERE tkr_drw_number = ? ORDER BY 1, 2',
                                   (draw + 1,)).fetchall()
        if not outcome:
            continue                        # the last draw reported has no next draw yet
        pairs += 1
        place = {(variant, kind): index for index, (variant, kind, _, _, _) in enumerate(outcome)}
        size = len(outcome)
        main_hits = numpy.array([row[2] for row in outcome], dtype=float)
        second_hits = numpy.array([row[3] or 0 for row in outcome], dtype=float)
        prizes = numpy.array([1.0 if row[4] else 0.0 for row in outcome])
        tickets = numpy.zeros((size, span))
        for variant, kind, number in database.execute(
                "SELECT tkn_var_identity, tkn_type, tkn_number FROM ticket_number WHERE tkn_drw_number = ? "
                "AND tkn_bar_id = 'MAIN'", (draw + 1,)):
            if (variant, kind) in place:
                tickets[place[(variant, kind)], number - low] = 1.0
        real = numpy.zeros(span)
        for (number,) in database.execute("SELECT dnm_number FROM drawn_number WHERE dnm_drw_number = ? AND "
                                          "dnm_bar_id = 'MAIN' AND dnm_is_supplementary = 0", (draw + 1,)):
            real[number - low] = 1.0
        checked += size
        wrong += int((tickets @ real != main_hits).sum())

        ranked = {}
        for identity, variant, kind, rank in database.execute(
                'SELECT vtk_srt_id, vtk_var_identity, vtk_type, vtk_rank FROM v_track_rank WHERE vtk_drw_number = ? '
                'AND vtk_rank IS NOT NULL UNION ALL '
                "SELECT vmk_srt_id, vmk_var_identity, 'TOP', vmk_rank FROM v_method_rank WHERE vmk_drw_number = ? "
                'AND vmk_rank IS NOT NULL', (draw, draw)):
            if (variant, kind) in place:
                ranked.setdefault(identity, []).append((place[(variant, kind)], rank))

        lead_rows, list_rows = numpy.zeros((len(sorts), size)), numpy.zeros((len(sorts), size))
        has_lead, has_list = numpy.zeros(len(sorts), dtype=bool), numpy.zeros(len(sorts), dtype=bool)
        for identity, found in ranked.items():
            index = number_of[identity]
            where, ranks = numpy.array([one[0] for one in found]), numpy.array([one[1] for one in found])
            leaders, whole, count = weights(where, ranks, size)
            if leaders is not None:
                lead_rows[index], has_lead[index] = leaders, True
                seen['top'][index].append(float(leaders @ main_hits) - fair_main)
                seen['prize'][index].append(float(leaders @ prizes) - fair_prize)
                seen['second'][index].append(float(leaders @ second_hits) - (fair_second or 0.0))
                seen['lead'][index].append(count)
            if whole is not None:
                list_rows[index], has_list[index] = whole, True
                seen['list'][index].append(float(whole @ main_hits))

        everyone = numpy.arange(size)
        ahead = (main_hits[None, :] > main_hits[:, None]).sum(axis=1) + 1      # 1 for the most hits at D + 1
        cheat, _, _ = weights(everyone, ahead, size)
        anyhow, _, _ = weights(everyone, chance.permutation(size) + 1, size)
        controls[CHEAT].append(float(cheat @ main_hits) - fair_main)
        controls[RANDOM].append(float(anyhow @ main_hits) - fair_main)
        for kind in ('TOP', 'WORST'):
            of_kind = [index for (_, its_kind), index in place.items() if its_kind == kind]
            if of_kind:
                controls[kind].append(float(main_hits[of_kind].mean()) - fair_main)

        fair_hits = tickets @ fair_sets(chance, span, drawn).T         # each prediction against each set's draw
        for name, rows, has, less in (('top', lead_rows, has_lead, fair_main), ('list', list_rows, has_list, 0.0)):
            figures = (rows @ fair_hits - less) * has[:, None]
            totals[name][0] += figures
            totals[name][1] += figures ** 2
            used[name] += has
        if (position + 1) % 100 == 0:
            print(f'  ... {position + 1} of {len(draws)} draws read and scored, {time.monotonic() - began:.0f} s',
                  file=sys.stderr, flush=True)      # on the screen, even when the rest is sent to a file
    database.close()

    say()
    say(f'Rankings reported through draws {draws[0]} to {draws[-1]}, each read against the next draw: {pairs} draws.')
    luck = f'Luck: {fair_main:g} main hits a ticket; a prize for {100 * fair_prize:.2f} tickets in 100'
    say(luck + (f'; the Powerball for {100 * fair_second:.2f} in 100.' if second else '.'))
    say(f'Check of the scoring: the tickets read here, set against the real draws, give the database\'s own main')
    say(f'hits in {checked - wrong:,} of {checked:,} cases.'
        + ('  NOT ALL: THE YARDSTICK BELOW IS NOT TO BE RELIED ON.' if wrong else ''))
    say()
    say('THE CONTROLS (the first shows the test can see an effect; the others should be near luck)')
    for name, words in ((CHEAT, CHEAT), (RANDOM, RANDOM), ('TOP', 'every TOP prediction, whatever its place'),
                        ('WORST', 'every WORST prediction, whatever its place')):
        mean, z, count = z_of(controls[name])
        figure = 'its TOP 3' if name in (CHEAT, RANDOM) else 'all of them'
        say(f'  {words + ":":<52}{figure:>12} {mean:+.3f} hits a ticket against luck, Z {z:+.2f}')

    lines = []
    for index, (identity, level, title) in enumerate(sorts):
        top, top_z, count = z_of(seen['top'][index])
        whole, whole_z, _ = z_of(seen['list'][index])
        prize, prize_z, _ = z_of(seen['prize'][index])
        pb, pb_z, _ = z_of(seen['second'][index])
        lead = sum(seen['lead'][index]) / count if count else math.nan
        title = f'{title} [{"tracks" if level == "TRACK" else "methods"}]'
        lines.append((top_z, identity, count, lead, top, whole, whole_z, 100 * (prize + fair_prize), prize_z,
                      100 * (pb + (fair_second or 0.0)), pb_z, title))
    lines.sort(key=lambda line: (math.isnan(line[0]), -line[0] if not math.isnan(line[0]) else 0.0, line[1]))
    say()
    say('THE RANKINGS, the best first by the main figure (the Z of TOP 3). "lead" is how many predictions stood in')
    say('places 1 to 3 on average: where it is large, the ranking singles nothing out. A dash: not to be worked out.')
    say(f'      {"ranking":<22}{"draws":>6}{"lead":>7}{"TOP 3":>8}{"Z":>7}{"LIST":>8}{"Z":>7}{"PRIZES":>8}{"Z":>7}'
        + (f'{"PB":>7}{"Z":>7}' if second else '') + '  what it ranks by')

    def shown(value: float, form: str, width: int) -> str:
        return ('-' if math.isnan(value) else format(value, form)).rjust(width)

    for number, line in enumerate(lines):
        top_z, identity, count, lead, top, whole, whole_z, prize, prize_z, pb, pb_z, title = line
        say(f'{number + 1:>4}  {identity:<22}{count:>6}{shown(lead, ".1f", 7)}{shown(top, "+.3f", 8)}'
            f'{shown(top_z, "+.2f", 7)}{shown(whole, "+.3f", 8)}{shown(whole_z, "+.2f", 7)}{shown(prize, ".2f", 8)}'
            f'{shown(prize_z, "+.2f", 7)}' + (f'{shown(pb, ".2f", 7)}{shown(pb_z, "+.2f", 7)}' if second else '')
            + f'  {title}')

    say()
    say(f'LUCK\'S YARDSTICK for the best and the worst of these {len(sorts)} rankings: {SETS:,} sets of fair draws,')
    say(f'scored against the same predictions and rankings (seed {SEED}; numpy {numpy.__version__})')
    for name, words, column in (('top', 'TOP 3', 0), ('list', 'LIST ', 6)):
        count = numpy.where(used[name] > 1, used[name], numpy.nan)[:, None]
        mean = totals[name][0] / count
        spread = numpy.sqrt(numpy.maximum(totals[name][1] - count * mean ** 2, 0.0) / (count - 1))
        with numpy.errstate(divide='ignore', invalid='ignore'):
            z = numpy.where(spread > 0.0, mean / (spread / numpy.sqrt(count)), numpy.nan)
        best, worst = numpy.nanmax(z, axis=0), numpy.nanmin(z, axis=0)
        say(f'  {words}: luck\'s best ranking reaches Z {numpy.percentile(best, 50):+.2f} in half the sets and '
            f'{numpy.percentile(best, 95):+.2f} in 1 set of 20; its worst, {numpy.percentile(worst, 50):+.2f} and '
            f'{numpy.percentile(worst, 5):+.2f}.')
        real = [(line[column], line[1]) for line in lines if not math.isnan(line[column])]
        if real:
            (high_z, high_name), (low_z, low_name) = max(real), min(real)
            say(f'         HERE the best is {high_z:+.2f} ({high_name}): luck\'s best does as well in '
                f'{int((best >= high_z).sum()):,} of the {SETS:,} sets.')
            say(f'         HERE the worst is {low_z:+.2f} ({low_name}): luck\'s worst does as badly in '
                f'{int((worst <= low_z).sum()):,} of the {SETS:,} sets.')
    say()
    say(f'HOW TO READ IT: if luck does as well in more than about {SETS // 20} of the {SETS:,} sets, the best ranking')
    say('here is no more than the luckiest of many, and the rankings cannot be told apart by what follows them. Fewer')
    say('than that is a lead worth a proper study, not a finding. PRIZES and PB stand beside the main figure and have')
    say('no yardstick of their own.')
    whole = time.monotonic() - began
    say(f'Worked {"IN MEMORY" if memory else "ON DISK"}: {opening:.1f} s to {"load" if memory else "open"} the '
        f'database, {whole - opening:.1f} s of work, {whole:.1f} s in all.')
    return 0


if __name__ == '__main__':
    if len(sys.argv) not in (2, 3) or sys.argv[2:] not in ([], ['MEMORY']):
        say('Usage, from the DB folder of a tree: DB_PYTHON.bat <this file> POWERBALL [MEMORY]   (or OZLOTTO)')
        sys.exit(2)
    sys.exit(main(sys.argv[1], sys.argv[2:] == ['MEMORY']))
