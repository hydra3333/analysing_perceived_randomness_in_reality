"""AV: do the fast program and the study's own Python agree at EVERY length, from the last draws of av_games.GAMES to 104
draws further? INVENTED draws only. For each history: the fast program's 22 totals after each of the 105 last draws,
against the Python's, taken from one walk over the longest history, cut to each length; and, at three lengths, against
a walk made over that length alone. Then where forecasts fell over the longest, count by count.
Run:  python3 -B compare_later.py <av_fair, built>"""
import subprocess
import sys
import time
from dataclasses import replace
from pathlib import Path

import numpy as np

AV = Path(__file__).resolve().parents[3] / 'a_p_r_i_r_DEV/DB/AV'
sys.path.insert(0, str(AV))
import av_games         # noqa: E402
import av_invented      # noqa: E402
import av_walk          # noqa: E402

FURTHER, HISTORIES, ALONE = 104, (1, 500, 999, 1000, 9999), (0, 1, 57)
NAMES = av_walk.TOTALS + av_walk.WORST_TOTALS


def cut(whole, targets):
    """A walk as it stood after so many draws forecast: all its scores and choices to there, and nothing later."""
    def scores(kept):
        return av_walk.Scores(*(getattr(kept, name)[:, :targets] for name in ('hits', 'supplementaries', 'division', 'points')))
    followed = targets - av_games.SCORED_BEFORE_FOLLOWING
    return replace(whole, top=scores(whole.top), last=scores(whole.last), sevens=whole.sevens[:, :targets],
                   worst={rule: scores(kept) for rule, kept in whole.worst.items()},
                   chosen={name: taken[:followed] for name, taken in whole.chosen.items()})


bad = 0
for game in av_games.GAMES.values():
    begun, compared, places_compared = time.time(), 0, 0
    longest = replace(game, last=game.last + FURTHER)
    for number in HISTORIES:
        with_worst = number <= 999
        said = subprocess.run([sys.argv[1], game.id, str(number), str(number), '999', 'LATER', str(FURTHER)], check=True, capture_output=True,
                              text=True).stdout.splitlines()
        theirs = {}
        for line in said:
            if line.startswith('COUNT'):
                _, total, further, value, times = line.split(',')
                assert times == '1' and (NAMES[int(total)], int(further)) not in theirs
                theirs[NAMES[int(total)], int(further)] = int(value)
        draws, others = av_invented.history(longest, number)
        assert (draws[:game.draws], others[:game.draws]) == av_invented.history(game, number)
        fell = {}

        def keep(place, found, fell=fell):
            if place is not None:
                for stage, counts in av_walk.setting_places(found, scorer.main).items():
                    fell.update({(str(place), stage, at): times for at, times in counts.items()})
        scorer = av_walk.Scorer(longest, draws, others)
        whole = av_walk.walk(longest, draws, others, with_worst, keep)
        for further in range(FURTHER + 1):
            ours = av_walk.summary(cut(whole, game.targets + further))
            if further in ALONE:
                length = replace(game, last=game.last + further)
                alone = av_walk.summary(av_walk.walk(length, *av_invented.history(length, number), with_worst))
                if alone != ours:
                    bad += 1
                    print(f'  DIFFERENT: {game.id} history {number}, {further} further: a walk of that length alone')
            for name, value in ours.items():
                compared += 1
                if theirs.get((name, further)) != value:
                    bad += 1
                    print(f'  DIFFERENT: {game.id} history {number}, {further} further: {name}: {value} here, {theirs.get((name, further))} there')
            if len(ours) != sum(key[1] == further for key in theirs):
                bad += 1
                print(f'  DIFFERENT: {game.id} history {number}, {further} further: another number of totals')
        for line in said:
            if line.startswith('PLACE') and not line.startswith('PLACE,M'):
                _, setting, stage, at, total, _ = line.split(',')
                places_compared += 1
                if fell[setting, stage, at] != int(total):
                    bad += 1
                    print(f'  DIFFERENT: {game.id} history {number}: {line}')
    print(f'{game.id}: histories {", ".join(map(str, HISTORIES))}, each at {FURTHER + 1} lengths: {compared:,} totals and '
          f'{places_compared:,} counts of places compared; {time.time() - begun:.0f} s', flush=True)
print(f'{bad} DIFFERENT' if bad else 'ALL THE SAME')
sys.exit(1 if bad else 0)
