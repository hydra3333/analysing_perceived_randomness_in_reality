"""E_41 speed side project: a trial of exact GMP rationals (gmpy2's mpq) against Python's fractions.Fraction.

What this file is for
    It answers two questions about E_41 (Context-Tree and Compression Prediction, RAT-122) on invented draws only:
    does E_41's exact calculation give exactly the same answers with gmpy2's mpq in place of Fraction, and how much
    faster is it? It reads E_41's living code, a_p_r_i_r_DEV/src/methods/E_041/core_v1.py, and runs two copies of
    it in this process: the reference, unchanged, and a candidate in which the one name Fraction (and the constant
    HALF made from it) is bound to gmpy2.mpq. Every equation, count and route is the same text; nothing in the
    living tree, the standard library or math.gcd is changed, and nothing is written anywhere.

    For each case it compares, for both routes: every number's score as an exact canonical ratio of whole numbers;
    the float the engine would publish (made the same way from that ratio, float(Fraction(numerator,
    denominator))), bit for bit; and the ranking those floats give. Then the times. It prints SAME or DIFFERENT for
    every case and route, the times and the measured speed ratio, and one final RESULT line.

    This is the owner's side project (decision log entries 593 to 595), outside the living tree. It is not part of
    the method, decides nothing and authorises nothing: adopting gmpy2 would be a separate decision of the owner's,
    with review.

How it is run (see README_E41_GMP_TRIAL.md beside it)
    <trial venv>\\Scripts\\python.exe -I -B <repository>\\exchange\\CLAUDE_WEB_TOOLS\\e41_speed\\e41_gmp_trial.py
    with --backend auto (the default: GMP if gmpy2 2.3.2 imports, otherwise the reference only, said plainly),
    --backend gmp (refuses if gmpy2 is absent) or --backend fraction (the reference only). --quick runs the small
    cases only.

Which of the project's own modules it uses
    E_041/core_v1.py (read and run, never changed), through its own imports: E_041.variants,
    _common.contract_forecast, _common.game_profiles. All standard library.

Exit codes
    0  every comparison SAME (or the reference only, when gmpy2 is absent in auto mode)
    1  some comparison DIFFERENT: stop; no speed claim
    2  the requested backend is broken, of another version, or absent in --backend gmp
"""
from __future__ import annotations

import argparse
import hashlib
import platform
import random
import statistics
import sys
import time
import types
from fractions import Fraction
from pathlib import Path

REPOSITORY = Path(__file__).resolve().parents[3]
DEV = REPOSITORY / 'a_p_r_i_r_DEV'
CORE = DEV / 'src' / 'methods' / 'E_041' / 'core_v1.py'
# With -I the script's own folder and PYTHONPATH are not on the path: DEV's source folders are put there, read only.
for _folder in (DEV / 'src', DEV / 'src' / 'methods'):
    if str(_folder) not in sys.path:
        sys.path.insert(0, str(_folder))

APPROVED_VERSION = '2.3.2'
ROUTES = ('context_tree_scores', 'context_tree_scores_by_definition')


def load_core(name, rational=None):
    """A private copy of E_41's core, run from its own unchanged text.

    name: a label for the copy, for example 'reference'.  rational: None for the reference, or gmpy2.mpq, which is
    then bound to the copy's own names Fraction and HALF (and nothing else).
    Returns the module.
    """
    text = CORE.read_bytes().decode('ascii')
    module = types.ModuleType(f'E_041_trial_{name}')
    module.__file__ = str(CORE)
    exec(compile(text, str(CORE), 'exec'), module.__dict__)
    if rational is not None:
        module.Fraction = rational
        module.HALF = rational(1, 2)
    return module


def exact_ratio(value):
    """(numerator, denominator) as plain Python ints, the canonical reduced form with a positive denominator (both
    Fraction and mpq keep their values reduced, with the sign on the numerator)."""
    return int(value.numerator), int(value.denominator)


def published(value):
    """The float the engine would store, made from the exact ratio in one way for both backends."""
    numerator, denominator = exact_ratio(value)
    return float(Fraction(numerator, denominator))


def ranking(scores):
    """Every number ordered by its published float, best first; equal floats by the number (a fixed order: equal
    floats in both backends then rank alike, whatever tie rule the engine uses)."""
    return sorted(scores, key=lambda number: (-published(scores[number]), number))


def toys():
    """The specification's toys (section 6) and the unseen-context toy of the tests: D = 1, the barrel 1..1."""
    return [('toy A (4/5)', [[], [1], [1]], 1, 1, 1), ('toy B (3/14)', [[1], [], [1], [], [1]], 1, 1, 1),
            ('toy C (7/16)', [[], [], [], [1]], 1, 1, 1)]


TOY_ANSWERS = {'toy A (4/5)': (4, 5), 'toy B (3/14)': (3, 14), 'toy C (7/16)': (7, 16)}


def fixture_cases():
    """The tests' generic fixture (five blocks of seven in turn; the Powerball 1 to 4 in turn) before target offsets
    52 and 53, both depths, rings of 35, 47 and 20."""
    blocks = [list(range(1 + 7 * b, 8 + 7 * b)) for b in range(5)]
    cases = []
    for offset in (52, 53):
        main = [blocks[t % 5] for t in range(offset)]
        balls = [[t % 4 + 1] for t in range(offset)]
        for depth in (8, 12):
            cases.append((f'fixture {offset} main 1..35', main, 1, 35, depth))
            cases.append((f'fixture {offset} main 1..47', main, 1, 47, depth))
            cases.append((f'fixture {offset} Powerball 1..20', balls, 1, 20, depth))
    return cases


def long_cases():
    """Invented random histories (fixed seeds) at the prefixes of decision log entry 593: 572 and 1,145 draws of 7
    from 35 and of 1 from 20; 253 and 506 draws of 7 from 47. Both depths."""
    cases = []
    for seed, (low, high, drawn, lengths) in enumerate(((1, 35, 7, (572, 1145)), (1, 20, 1, (572, 1145)),
                                                        (1, 47, 7, (253, 506)))):
        chooser = random.Random(4100 + seed)
        draws = [chooser.sample(range(low, high + 1), drawn) for _ in range(max(lengths))]
        for length in lengths:
            for depth in (8, 12):
                cases.append((f'invented {length} draws, {drawn} of {low}..{high}', draws[:length], low, high, depth))
    return cases


def timed(function, convert, *arguments):
    """One timed call that ends with every score converted to the float the engine would publish (the reviewer's
    GMP-C01): the reference as the engine does it, float(score); the candidate by published(), the conversion it
    would need.

    function: a route of a core copy.  convert: float or published.  arguments: the route's arguments.
    Returns (scores, {number: published float}, seconds); the comparisons are made outside the timed part.
    """
    start = time.perf_counter()
    scores = function(*arguments)
    floats = {number: convert(score) for number, score in scores.items()}
    return scores, floats, time.perf_counter() - start


def peak_memory_megabytes():
    """The process's peak memory so far, in megabytes, where it is easy to read (Windows: peak working set; Linux:
    maximum resident size); None otherwise. GMP's own allocations are counted (they are the process's memory)."""
    try:
        if sys.platform == 'win32':
            import ctypes
            from ctypes import wintypes

            class Counters(ctypes.Structure):
                _fields_ = [('cb', wintypes.DWORD), ('PageFaultCount', wintypes.DWORD),
                            ('PeakWorkingSetSize', ctypes.c_size_t), ('WorkingSetSize', ctypes.c_size_t),
                            ('QuotaPeakPagedPoolUsage', ctypes.c_size_t), ('QuotaPagedPoolUsage', ctypes.c_size_t),
                            ('QuotaPeakNonPagedPoolUsage', ctypes.c_size_t),
                            ('QuotaNonPagedPoolUsage', ctypes.c_size_t), ('PagefileUsage', ctypes.c_size_t),
                            ('PeakPagefileUsage', ctypes.c_size_t)]
            counters = Counters()
            counters.cb = ctypes.sizeof(Counters)
            process = ctypes.windll.kernel32.GetCurrentProcess()
            if ctypes.windll.psapi.GetProcessMemoryInfo(process, ctypes.byref(counters), counters.cb):
                return counters.PeakWorkingSetSize / 2 ** 20
            return None
        import resource
        return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2 ** 10
    except Exception:                                        # memory is reported where easy, never required
        return None


def choose_backend(requested):
    """Import gmpy2 as the option asks. Returns (mpq or None, a description), or exits with code 2.

    auto: gmpy2 absent (not installed at all) -> None, said plainly; present but failing to load, or of another
        version -> failure, never a quiet fallback.  gmp: absent -> failure too.  fraction: None.
    """
    if requested == 'fraction':
        return None, 'Fraction reference only (as asked)'
    try:
        import gmpy2
    except ModuleNotFoundError as error:
        if error.name == 'gmpy2' and requested == 'auto':
            print('GMP not installed; Fraction reference only')
            return None, 'Fraction reference only (gmpy2 not installed)'
        print(f'FAIL: gmpy2 could not be imported: {type(error).__name__}: {error}')
        sys.exit(2)
    except Exception as error:                               # a broken install (a DLL that will not load, say)
        print(f'FAIL: gmpy2 is installed but does not load: {type(error).__name__}: {error}')
        sys.exit(2)
    version = gmpy2.version()
    if version != APPROVED_VERSION:
        print(f'FAIL: gmpy2 {version} is installed; this trial is for gmpy2 {APPROVED_VERSION} only.')
        sys.exit(2)
    library = gmpy2.mp_version() if hasattr(gmpy2, 'mp_version') else 'unknown'
    return gmpy2.mpq, f'gmpy2 {version} ({library})'


def main():
    parser = argparse.ArgumentParser(description='E_41: exact GMP rationals against Fraction, invented draws only.')
    parser.add_argument('--backend', choices=('auto', 'gmp', 'fraction'), default='auto')
    parser.add_argument('--quick', action='store_true', help='the toys and the fixture only')
    parser.add_argument('--repeats', type=int, default=3, help='timed runs of each long case (default 3)')
    options = parser.parse_args()
    if options.repeats < 1:
        parser.error('--repeats must be 1 or more')

    mpq, backend = choose_backend(options.backend)
    print('E_41 GMP trial (invented draws only; nothing is written)')
    print(f'  Python      {sys.version.split()[0]} {platform.architecture()[0]} on {platform.platform()}')
    print(f'  interpreter {sys.executable}')
    print(f'  backend     {backend}')
    print(f'  E_41 core   {CORE}  SHA-256 {hashlib.sha256(CORE.read_bytes()).hexdigest()}')

    reference = load_core('reference')
    candidate = load_core('gmp', mpq) if mpq is not None else None
    cases = toys() + fixture_cases() + ([] if options.quick else long_cases())
    differences = 0
    totals = {('reference', route): 0.0 for route in ROUTES} | {('gmp', route): 0.0 for route in ROUTES}
    long_names = {case[0] for case in long_cases()}
    for name, draws, low, high, depth in cases:
        repeats = options.repeats if name in long_names else 1
        backends = [('reference', reference, float)] + ([('gmp', candidate, published)] if candidate else [])
        roster = list(range(low, high + 1))
        line = []
        results, floats, times = {}, {}, {}
        for repeat in range(repeats):
            # The backends' order alternates from one repeat to the next, to balance the timings.
            for label, module, convert in (backends if repeat % 2 == 0 else backends[::-1]):
                for route in ROUTES:
                    scores, published_floats, seconds = timed(getattr(module, route), convert, draws, low, high,
                                                              depth)
                    times.setdefault((label, route), []).append(seconds)
                    wanted_type = Fraction if label == 'reference' else type(mpq(1, 2))
                    problem = None
                    if sorted(scores) != roster:
                        problem = f'the numbers scored are not exactly {low}..{high}'
                    elif any(type(score) is not wanted_type for score in scores.values()):
                        problem = f'a score is not a {wanted_type.__name__}'
                    elif (label, route) in results and (
                            {n: exact_ratio(s) for n, s in scores.items()}
                            != {n: exact_ratio(s) for n, s in results[label, route].items()}
                            or {n: f.hex() for n, f in published_floats.items()}
                            != {n: f.hex() for n, f in floats[label, route].items()}):
                        problem = f'repeat {repeat + 1} differs from repeat 1'           # the reviewer's GMP-C02
                    if problem:
                        print(f'DIFFERENT: {name} depth {depth} {label} {route}: {problem}')
                        differences += 1
                    if (label, route) not in results:
                        results[label, route], floats[label, route] = scores, published_floats
        for label, _, _ in backends:
            for route in ROUTES:
                middle = statistics.median(times[label, route])
                if name in long_names:
                    totals[label, route] += middle
                    line.append(f'{label} route {ROUTES.index(route) + 1} {middle:.3f}s')
        # The two routes of the reference must agree (they did when E_41 was reviewed).
        same_routes = ({n: exact_ratio(s) for n, s in results['reference', ROUTES[0]].items()}
                       == {n: exact_ratio(s) for n, s in results['reference', ROUTES[1]].items()})
        line.append('reference routes ' + ('SAME' if same_routes else 'DIFFERENT'))
        differences += not same_routes
        if name in TOY_ANSWERS:                              # the hand-worked answers of the specification
            right = all(exact_ratio(scores[1]) == TOY_ANSWERS[name] for scores in results.values())
            line.append('hand answer ' + ('SAME' if right else 'DIFFERENT'))
            differences += not right
        if candidate is not None:
            for index, route in enumerate(ROUTES, start=1):
                ref, gmp = results['reference', route], results['gmp', route]
                same = (sorted(ref) == sorted(gmp) == roster
                        and all(exact_ratio(ref[n]) == exact_ratio(gmp[n]) for n in ref)
                        and all(floats['reference', route][n].hex() == floats['gmp', route][n].hex() for n in ref)
                        and all(floats['reference', route][n].hex() == published(ref[n]).hex() for n in ref)
                        and ranking(ref) == ranking(gmp))
                line.append(f'route {index} GMP ' + ('SAME' if same else 'DIFFERENT'))
                differences += not same
        print(f'  {name}, depth {depth}: ' + '; '.join(line))

    print(f'  peak memory {peak_memory_megabytes() or 0:.0f} MB: the whole process, both backends together, not a '
          f'comparison (0: not read on this system)')
    if differences:
        print(f'RESULT: DIFFERENT in {differences} comparison(s). Stop: no speed claim; paste this output to Claude.')
        return 1
    if candidate is None:
        print('RESULT: reference only; every reference comparison SAME. No GMP measurement.')
        return 0
    if options.quick:
        print('RESULT: SAME on the small cases (exact ratios, published floats, rankings). Run without --quick for the '
              'times.')
        return 0
    reference_time = totals['reference', ROUTES[0]] + totals['reference', ROUTES[1]]
    gmp_time = totals['gmp', ROUTES[0]] + totals['gmp', ROUTES[1]]
    print('  The times are the calculation and the conversion of every score to its published float (median of the '
          'repeats); not a whole research job.')
    for index, route in enumerate(ROUTES, start=1):
        print(f'  long cases, route {index}: Fraction {totals["reference", route]:.2f}s, '
              f'GMP {totals["gmp", route]:.2f}s, '
              f'{totals["reference", route] / totals["gmp", route]:.2f} times as fast')
    print(f'RESULT: SAME everywhere (every repeat; exact ratios, published floats, rankings, both routes). Long cases, '
          f'calculation plus conversion, both routes: Fraction {reference_time:.2f}s, GMP {gmp_time:.2f}s: GMP '
          f'{reference_time / gmp_time:.2f} times as fast.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
