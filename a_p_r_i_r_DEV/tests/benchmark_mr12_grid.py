"""MR12's grid benchmark: how wide its Z brackets are, and what its walk costs, at the real histories' lengths.

What this file is for
    The phase 3 amendment (RAT-105, section 3.2, with the reviewer's qualification 2) fixes MR12's grid by a
    benchmark whose target is that the two ends of a Z differ by no more than 0.05 at the real histories'
    lengths: a target, not a guarantee. This script is that benchmark, kept with the slice so that it can be run
    again if the grid or the histories' lengths change. It uses invented profiles of main hits only: no file is
    read and no draw is used. It is not part of the suite (it takes about half a minute).

    For each game, each length and each aimed Z (both tails), it builds a profile whose MR12 total lies about that
    many spreads from luck, answers all of a game's profiles in one walk, as a run of the reports does, and
    prints the walk's time and peak memory, then each Z bracket and its width.

How to run it (in a_p_r_i_r_DEV)
    python -B -I tests/benchmark_mr12_grid.py            the production grid
    python -B -I tests/benchmark_mr12_grid.py 100 1000   other grids, in steps a bit

Which part of the design it carries out
    doc/Predictive_Randomness_Reporting_Phase_3_Amendment_v0_2.md (RAT-105) section 3.2.

Which of the project's own modules it uses
    reporting.fair_laws   the laws of each game, MR12's request and its answers

What uses it
    Nothing; it is run by hand. P3-S1's commit gives its output.
"""
import math
import sys
import time
import tracemalloc
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parents[1] / 'src'), str(Path(__file__).resolve().parents[1] / 'src' / 'methods')]

from reporting import fair_laws as fl  # noqa: E402  (after the path is set)

# The lengths examined, in scored draws: about today's histories (450 for Powerball, 236 for Oz Lotto, at the end
# of November 2026), a shorter and a longer one.
LENGTHS = {'POWERBALL': (100, 300, 450, 600), 'OZLOTTO': (100, 236, 400)}
# The Zs aimed at, both tails.
AIMED = (-3, -2, 2, 3, 4)
# The benchmark's target for a bracket's width (RAT-105 3.2).
TARGET_WIDTH = 0.05
# How close, in bits, a built profile's total must come to the aimed total.
CLOSE_ENOUGH = 0.6


def profile_near(laws, draws: int, aimed: float) -> tuple:
    """Counts of draws with 1 to 7 main hits whose MR12 total lies about `aimed` spreads from luck.

    laws: the game's laws.  draws: the profile's length.  aimed: the spreads from luck, for example 3.
    Returns the counts, for example (160, 110, 40, 12, 2, 0, 0) for 450 Powerball draws near +3. It starts at luck's
    own profile and moves one draw at a time up or down one count of hits until it is close enough.
    Refuses (ValueError) if no such profile is reached in a hundred thousand moves.
    """
    counts = [int(round(float(chance) * draws)) for chance in laws.main]
    counts[0] += draws - sum(counts)
    wanted = draws * laws.expected_main_bits_a_draw + aimed * math.sqrt(draws) * laws.main_bits_spread
    for _ in range(100000):
        total = math.fsum(count * bits for count, bits in zip(counts, laws.main_hit_bits))
        if abs(total - wanted) < CLOSE_ENOUGH:
            return tuple(counts[1:])
        if total < wanted:
            hits = max(hits for hits in range(7) if counts[hits] > 0 and (hits < 4 or aimed > 2))
            counts[hits], counts[hits + 1] = counts[hits] - 1, counts[hits + 1] + 1
        else:
            hits = min(hits for hits in range(1, 8) if counts[hits] > 0)
            counts[hits], counts[hits - 1] = counts[hits] - 1, counts[hits - 1] + 1
    raise ValueError(f'{laws.game_id}: no profile of {draws} draws near {aimed:+} spreads was reached.')


def benchmark(steps_per_bit: int) -> float:
    """Print the benchmark at one grid, both games; return the widest bracket found, for example 0.0334."""
    widest = 0.0
    for game_id, lengths in LENGTHS.items():
        laws = fl.laws_of_game(game_id)
        asked = {(draws, aimed): fl.information_request(draws, profile_near(laws, draws, aimed))
                 for draws in lengths for aimed in AIMED}
        tracemalloc.start()
        started = time.perf_counter()
        answers = {}
        fl.answer_information(laws, list(set(asked.values())), steps_per_bit, answers)
        seconds = time.perf_counter() - started
        peak = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()
        widths = {key: answers[request].signed_z_bounds for key, request in asked.items()}
        game_widest = max(high - low for low, high in widths.values())
        widest = max(widest, game_widest)
        print(f'{steps_per_bit} steps a bit, {game_id}: one walk to {max(lengths)} draws {seconds:.1f} s, peak memory '
              f'{peak / 1e6:.0f} MB; widest Z bracket {game_widest:.4f}')
        for (draws, aimed), (low, high) in sorted(widths.items()):
            print(f'    {draws:4d} draws, aimed {aimed:+d}: Z {low:+.4f} to {high:+.4f} (width {high - low:.4f})')
    return widest


def main(arguments) -> int:
    """Run the benchmark at each grid given (the production grid if none) and say whether the target was met.
    Returns 0 if every bracket met the target, 1 otherwise."""
    grids = [int(argument) for argument in arguments] or [fl.MR12_STEPS_PER_BIT]
    met = True
    for steps_per_bit in grids:
        widest = benchmark(steps_per_bit)
        met = met and widest <= TARGET_WIDTH
        print(f'{steps_per_bit} steps a bit: widest {widest:.4f}, target {TARGET_WIDTH}: '
              f'{"met" if widest <= TARGET_WIDTH else "NOT met"}')
    return 0 if met else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
