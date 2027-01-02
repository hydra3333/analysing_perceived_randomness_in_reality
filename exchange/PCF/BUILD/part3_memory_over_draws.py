"""PCF (R-062), step 7a, part 3: does the work of one draw keep memory that it should give back?

The program's own work of one draw (pcf_draw.work, with the C file and the whole lists) is done in one process for the same ten draws over
and over, six rounds for each game, and after each draw the process's own memory is looked at, as CHECK_MEMORY does. What a round leaves
behind would show as a rise from round to round that never ends; Python and NumPy keep some memory ready at first, and then it is level.
In the cloud, with gcc.   Run from anywhere:   python3 -B part3_memory_over_draws.py"""
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parents[3] / 'a_p_r_i_r_DEV/tests')]
import pcf_fixtures                                                     # noqa: E402,F401  (it builds the C file and sets the paths)
import pcf_database                                                     # noqa: E402
import pcf_draw                                                         # noqa: E402
import pcf_memory                                                       # noqa: E402
import pcf_rules as rules                                               # noqa: E402
import pcf_run                                                          # noqa: E402
import pcf_source                                                       # noqa: E402
from research import work_pool                                          # noqa: E402


def main() -> None:
    recipes = pcf_database.asked_for(pcf_run.read_lists(pcf_run.LISTS)[1])
    pulses = {seed: pulse for seed, (_, pulse) in rules.SEEDS.items()}
    print(f'{len(recipes):,} recipes at each draw. Memory of this process after each of ten draws, in MB:')
    for game in rules.BOARDS:
        source, last = pcf_source.invented(game, 7001), pcf_source.MARKED[game][1]
        work_pool._SHARED[pcf_draw.shared_name(game)] = pcf_draw.Shared(game, source.first, source.history, recipes, pulses)
        for each in range(1, 7):
            seen = []
            for draw in range(last - 36, last + 1, 4):
                pcf_draw.work(game, draw, list(recipes), True, {}, {})
                seen.append(f'{pcf_memory.own_memory() / 1e6:.0f}')
            print(f'{game:<10} round {each}: {" ".join(seen)}', flush=True)


if __name__ == '__main__':
    main()
