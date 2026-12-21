"""Independent RAT-191 build review for 6c157d6c. Invented draws only.
Run from an isolated source checkout with python -B check_exit_order.py.
Uses the two cores directly, then checks the reasons for the planted faults
using the two authors' test modules. No operational tree or data required.
"""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import random
import sys

DEV = Path('a_p_r_i_r_DEV').resolve()
SEED = 1911335
sys.path[:0] = [str(DEV / p) for p in ('src', 'src/methods', 'tests')]
from E_029 import core_v1 as first
from E_030 import core_v1 as link


def reference(draws, labels):
    """Return first scores, all off-diagonal slopes and query scores using pair differences."""
    first_scores = dict.fromkeys(labels, 0)
    for row in draws:
        for other in row[1:]:
            first_scores[row[0]] += 1
            first_scores[other] -= 1
    slopes = {}
    query = dict.fromkeys(labels, Fraction())
    for i in labels:
        positions = [(row.index(i), set(nxt)) for row, nxt in zip(draws, draws[1:]) if i in row]
        denominator = 0
        terms = Counter()
        for (a, left), (b, right) in combinations(positions, 2):
            delta = 2 * (a - b)
            denominator += delta ** 2
            for j in left - right:
                terms[j] += delta
            for j in right - left:
                terms[j] -= delta
        last = draws[-1] if draws else []
        weight = last.index(i) - last[::-1].index(i) if i in last else 0
        for j in labels:
            if i != j:
                slopes[i, j] = Fraction(terms[j], denominator) if denominator else Fraction()
                query[j] += weight * slopes[i, j]
    return first_scores, slopes, query


def check():
    """Compare every entry, including unused links, before float conversion."""
    rng = random.Random(SEED)
    cases = pairs = labels_checked = 0
    for n, k in [(35, 7), (47, 7), (20, 1), (6, 3), (8, 4)]:
        labels = range(1, n + 1)
        for t in (0, 1, 2, 3, 12, 51, 52, 53, 104, 239, 452):
            draws = [rng.sample(labels, k) for _ in range(t)]
            a, g, b = reference(draws, labels)
            args = draws, 1, n
            assert first.first_out_scores(*args) == first.first_out_scores_by_ball(*args) == a
            assert link.exit_links(*args) == link.exit_links_by_occasion(*args) == g
            assert link.exit_link_scores(*args) == link.exit_link_scores_by_occasion(*args) == b
            cases += 1
            pairs += len(g)
            labels_checked += len(b)
    print('Exact agreement, cases', cases, 'links', pairs, 'scores per family', labels_checked)


def faults(module, name, reason):
    """Trace actual mutant outcomes, including failures hidden by answers_by's exception catch."""
    old = module.planted_core
    outcomes = []
    def trace(*changes):
        core = old(*changes)
        route = name if any(key in changes[0][0] for key in reason[0]) else module.ROUTES[0].__name__
        original = getattr(core, route)
        def observe(*args):
            try:
                result = original(*args)
            except ValueError as exc:
                assert reason[1] in str(exc), str(exc)
                outcomes.append('closed form')
                raise
            except Exception as exc:
                outcomes.append(type(exc).__name__)
                raise
            outcomes.append('returned')
            return result
        setattr(core, route, observe)
        return core
    module.planted_core = trace
    try:
        cls = module.PlantedFaultsInTheCalculationAreCaught
        for test in sorted(x for x in dir(cls) if x.startswith('test_')):
            outcomes.clear()
            getattr(cls(test), test)()
            expected = 'closed form' if 'closed_form' in test else 'returned'
            assert outcomes and set(outcomes) == {expected}, (test, outcomes)
            print(module.FAMILY, test, expected)
    finally:
        module.planted_core = old


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    print('Python', sys.version.split()[0], 'seed', SEED)
    for family in ('E_029', 'E_030'):
        for path in (DEV / 'src/methods' / family / 'core_v1.py',
                     DEV / 'tests' / f'test_research_method_{family}.py'):
            print(path.relative_to(DEV).as_posix(), sha256(path.read_bytes()).hexdigest())
    from research.variant_folders import find_variants
    variants, refused = find_variants(DEV / 'src/methods')
    print('Discovery', len(variants), len({v.method_id for v in variants}), 'refused', refused)
    assert not refused and len(variants) == 106 and len({v.method_id for v in variants}) == 40
    check()
    import test_research_method_E_029 as a
    import test_research_method_E_030 as b
    faults(a, 'first_out_scores_by_ball', (('position ==', 'draw.index'), 'the totals'))
    faults(b, 'exit_link_scores_by_occasion', (('centred =',), 'the centred weights'))
    for module in (a, b):
        cls = module.PlantedFaultsAtTheInterfaceAreCaught
        for test in sorted(x for x in dir(cls) if x.startswith('test_')):
            old = module.run_generic
            def observe_case(*args):
                try:
                    old(*args)
                except module.dc.CaseFailed as exc:
                    print(module.FAMILY, test, str(exc).split(': expected')[0][:145])
                    raise
            module.run_generic = observe_case
            try:
                getattr(cls(test), test)()
            finally:
                module.run_generic = old
        for test in sorted(x for x in dir(module.TheOrderStatus) if x.startswith('test_')):
            getattr(module.TheOrderStatus(test), test)()
        print(module.FAMILY, 'status refused by original and accepted by mutant')
    print('PASS')
