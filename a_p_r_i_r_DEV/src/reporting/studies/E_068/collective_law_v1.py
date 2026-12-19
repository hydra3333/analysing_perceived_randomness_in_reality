"""E_68 study: the collective two-wave law on the ring of the numbers, and its evidence in bits (pure module).

What this file is for
    The whole calculation of the E_68 study, worked out twice by two independent routes, in exact whole numbers and
    fractions. From a barrel's earlier draws it fixes, for each crest count h = 1, 2, 3, the law of the next draw
    (the chance of every seven-set, through the set's total place on the ring), and gives the factor of the set
    drawn: the law's chance over the fair chance. It also keeps the three bets' wealths and their fixed equal
    mixture, and turns an exact wealth into bits. It reads no file, uses Python's standard library only, and holds
    its own frozen constants, so that no later change elsewhere can change this frozen study.

Which part of the specification it carries out
    doc/Predictive_Randomness_E68_Study_Specification_v0_2.md (RAT-127): section 2 (the ring, the total place, the
    declared discrete law and its frozen table), section 3 (the calculation), section 4.1 (factors, wealths and
    the mixture; bits from exact fractions), section 6 (the second, independent route) and section 8 (the pure
    module's refusals).

Which of the project's own modules it uses
    None. (The tests check that its frozen table and lowest step equal those of src/methods/_shared/wave_fit_v1.py
    and that its ring_place equals E_61's place; this module imports neither.)

What uses it
    src/reporting/studies/E_068/study_e68.py (the study's program) and tests/test_research_study_E_068.py.
"""
from __future__ import annotations

import hashlib
import math
from dataclasses import dataclass
from fractions import Fraction
from math import comb, gcd

# The study's one identity (specification section 1).
STUDY_ID = 'E68_RING_TOTAL_PHASE_STUDY_V1'
# The frozen table's resolution: 512 steps round the circle; a quarter turn is 128 steps (cosine to sine); half a
# turn, 256 steps, is the fastest step, counted once (section 3, step 2).
STEPS = 512
QUARTER = 128
NYQUIST = 256
# The table's unit is 1,000,000; a product of two table entries is in units of 10^12, the scale of the floor's
# first term (section 3, step 5: 9 * T * 10^12).
UNIT2 = 10 ** 12
# The fewest earlier draws a law is fitted from (as E_57, E_58, E_59 and E_61).
MINIMUM_EARLIER_DRAWS = 104
# The crest counts, one bet each (section 4.1).
CRESTS = (1, 2, 3)
# The cap: the modulation is at most 9/10 at the peak of amp (section 3, step 5), so no set is ever more than
# 19 times as likely as another and every factor lies between 1/19 and 19.
CAP_NUMERATOR = 9
CAP_DENOMINATOR = 10
# The pin of COSINE: the SHA-256 of its 512 values as ASCII decimals joined by commas, no spaces, no newline
# (section 2.3; equal to src/methods/_shared/wave_fit_v1.py's COSINE_SHA256).
COSINE_SHA256 = '8f4425a979028a1030991445770e04b1d342f714e7ccbc3f2ba3f161c58ba3f0'

# 1,000,000 times cos(pi * j / 256), rounded to a whole number, for j = 0 .. 511: the study's own frozen copy.
COSINE = (
    1000000, 999925, 999699, 999322, 998795, 998118, 997290, 996313, 995185, 993907, 992480, 990903,
    989177, 987301, 985278, 983105, 980785, 978317, 975702, 972940, 970031, 966976, 963776, 960431,
    956940, 953306, 949528, 945607, 941544, 937339, 932993, 928506, 923880, 919114, 914210, 909168,
    903989, 898674, 893224, 887640, 881921, 876070, 870087, 863973, 857729, 851355, 844854, 838225,
    831470, 824589, 817585, 810457, 803208, 795837, 788346, 780737, 773010, 765167, 757209, 749136,
    740951, 732654, 724247, 715731, 707107, 698376, 689541, 680601, 671559, 662416, 653173, 643832,
    634393, 624859, 615232, 605511, 595699, 585798, 575808, 565732, 555570, 545325, 534998, 524590,
    514103, 503538, 492898, 482184, 471397, 460539, 449611, 438616, 427555, 416430, 405241, 393992,
    382683, 371317, 359895, 348419, 336890, 325310, 313682, 302006, 290285, 278520, 266713, 254866,
    242980, 231058, 219101, 207111, 195090, 183040, 170962, 158858, 146730, 134581, 122411, 110222,
    98017, 85797, 73565, 61321, 49068, 36807, 24541, 12272, 0, -12272, -24541, -36807,
    -49068, -61321, -73565, -85797, -98017, -110222, -122411, -134581, -146730, -158858, -170962, -183040,
    -195090, -207111, -219101, -231058, -242980, -254866, -266713, -278520, -290285, -302006, -313682, -325310,
    -336890, -348419, -359895, -371317, -382683, -393992, -405241, -416430, -427555, -438616, -449611, -460539,
    -471397, -482184, -492898, -503538, -514103, -524590, -534998, -545325, -555570, -565732, -575808, -585798,
    -595699, -605511, -615232, -624859, -634393, -643832, -653173, -662416, -671559, -680601, -689541, -698376,
    -707107, -715731, -724247, -732654, -740951, -749136, -757209, -765167, -773010, -780737, -788346, -795837,
    -803208, -810457, -817585, -824589, -831470, -838225, -844854, -851355, -857729, -863973, -870087, -876070,
    -881921, -887640, -893224, -898674, -903989, -909168, -914210, -919114, -923880, -928506, -932993, -937339,
    -941544, -945607, -949528, -953306, -956940, -960431, -963776, -966976, -970031, -972940, -975702, -978317,
    -980785, -983105, -985278, -987301, -989177, -990903, -992480, -993907, -995185, -996313, -997290, -998118,
    -998795, -999322, -999699, -999925, -1000000, -999925, -999699, -999322, -998795, -998118, -997290, -996313,
    -995185, -993907, -992480, -990903, -989177, -987301, -985278, -983105, -980785, -978317, -975702, -972940,
    -970031, -966976, -963776, -960431, -956940, -953306, -949528, -945607, -941544, -937339, -932993, -928506,
    -923880, -919114, -914210, -909168, -903989, -898674, -893224, -887640, -881921, -876070, -870087, -863973,
    -857729, -851355, -844854, -838225, -831470, -824589, -817585, -810457, -803208, -795837, -788346, -780737,
    -773010, -765167, -757209, -749136, -740951, -732654, -724247, -715731, -707107, -698376, -689541, -680601,
    -671559, -662416, -653173, -643832, -634393, -624859, -615232, -605511, -595699, -585798, -575808, -565732,
    -555570, -545325, -534998, -524590, -514103, -503538, -492898, -482184, -471397, -460539, -449611, -438616,
    -427555, -416430, -405241, -393992, -382683, -371317, -359895, -348419, -336890, -325310, -313682, -302006,
    -290285, -278520, -266713, -254866, -242980, -231058, -219101, -207111, -195090, -183040, -170962, -158858,
    -146730, -134581, -122411, -110222, -98017, -85797, -73565, -61321, -49068, -36807, -24541, -12272,
    0, 12272, 24541, 36807, 49068, 61321, 73565, 85797, 98017, 110222, 122411, 134581,
    146730, 158858, 170962, 183040, 195090, 207111, 219101, 231058, 242980, 254866, 266713, 278520,
    290285, 302006, 313682, 325310, 336890, 348419, 359895, 371317, 382683, 393992, 405241, 416430,
    427555, 438616, 449611, 460539, 471397, 482184, 492898, 503538, 514103, 524590, 534998, 545325,
    555570, 565732, 575808, 585798, 595699, 605511, 615232, 624859, 634393, 643832, 653173, 662416,
    671559, 680601, 689541, 698376, 707107, 715731, 724247, 732654, 740951, 749136, 757209, 765167,
    773010, 780737, 788346, 795837, 803208, 810457, 817585, 824589, 831470, 838225, 844854, 851355,
    857729, 863973, 870087, 876070, 881921, 887640, 893224, 898674, 903989, 909168, 914210, 919114,
    923880, 928506, 932993, 937339, 941544, 945607, 949528, 953306, 956940, 960431, 963776, 966976,
    970031, 972940, 975702, 978317, 980785, 983105, 985278, 987301, 989177, 990903, 992480, 993907,
    995185, 996313, 997290, 998118, 998795, 999322, 999699, 999925,
)


class StudyRefused(ValueError):
    """Arguments the calculation cannot take (specification section 8): the message says which and why."""


def cosine_digest() -> str:
    """The SHA-256 of COSINE in its pinned form (the 512 values as ASCII decimals joined by commas, no spaces, no
    newline). Returns, for example, '8f4425a9...', which must equal COSINE_SHA256."""
    return hashlib.sha256(','.join(str(value) for value in COSINE).encode('ascii')).hexdigest()


def lowest_step(earlier_count: int) -> int:
    """Route 1's slowest step a history allows: two full turns (1024 / m draws) must fit in it.

    earlier_count: the number of earlier draws the law is fitted from, for example 104.
    Returns ceiling(1024 / earlier_count), for example 10 for 104 and 3 for 450.
    """
    return -(-2 * STEPS // earlier_count)


def ring_place(position: int, ring_size: int) -> int:
    """Route 1's rounding: where a ring position sits on the table's 512 steps, the nearest step to
    512 * position / ring_size (E_61's rule, section 2.3).

    position: 0 to ring_size - 1.  ring_size: n, the barrel's count of numbers.
    Returns 0 to 511, for example 128 for position 5 of a ring of 20.
    """
    return (2 * STEPS * position + ring_size) // (2 * ring_size) % STEPS


def candidate_steps(earlier_count: int) -> list:
    """Route 1's candidate steps for a history of earlier_count draws (section 3, step 2), in the order route 1
    tries them: 0, then lowest_step to 256, then -lowest_step to -255 (256 counted once).
    Returns, for 104 draws, [0, 10, 11, ..., 256, -10, -11, ..., -255]."""
    first = lowest_step(earlier_count)
    return [0] + list(range(first, NYQUIST + 1)) + [-step for step in range(first, NYQUIST)]


def better_candidate(new: tuple, best: tuple | None) -> bool:
    """The choice rule (section 3, step 4): greater power wins; equal powers go to the smaller |step|, then to the
    positive step. new and best are (power, step, ...). Returns True if new should replace best."""
    if best is None or new[0] > best[0]:
        return True
    return new[0] == best[0] and (abs(new[1]), new[1] < 0) < (abs(best[1]), best[1] < 0)


def check_barrel(low: int, high: int) -> int:
    """Refuse a barrel the calculation cannot take; return its ring size n (high - low + 1), for example 35."""
    if type(low) is not int or type(high) is not int or high - low + 1 < 2:
        raise StudyRefused(f'the barrel {low} to {high} is not a ring of at least two numbers; give the main '
                           f'barrel\'s lowest and highest numbers.')
    return high - low + 1


def check_draws(earlier_draws, low: int, high: int) -> tuple:
    """Refuse earlier draws the law cannot be fitted from (section 8); return (n, k): the ring size and the count
    drawn each time, for example (35, 7).

    earlier_draws: the earlier draws, oldest first, each a list of whole numbers.  low, high: the barrel's range.
    Refuses (StudyRefused): fewer than 104 earlier draws; a draw of another size than the first; a number twice
    or outside the barrel; a draw that is not a list of whole numbers.
    """
    ring_size = check_barrel(low, high)
    if len(earlier_draws) < MINIMUM_EARLIER_DRAWS:
        raise StudyRefused(f'{len(earlier_draws)} earlier draws were given; the law needs at least '
                           f'{MINIMUM_EARLIER_DRAWS}. The first target of a game is its 105th draw.')
    drawn_count = len(earlier_draws[0])
    if not 1 <= drawn_count < ring_size:
        raise StudyRefused(f'the first earlier draw holds {drawn_count} numbers; a draw must hold at least one and '
                           f'fewer than the barrel\'s {ring_size}.')
    for index, draw in enumerate(earlier_draws):
        check_set(draw, low, high, drawn_count, f'earlier draw {index + 1} (oldest first)')
    return ring_size, drawn_count


def check_set(numbers, low: int, high: int, drawn_count: int, where: str) -> None:
    """Refuse a set that is not a legal draw of the barrel (StudyRefused), naming where it came from."""
    if (not isinstance(numbers, (list, tuple)) or any(type(number) is not int for number in numbers)
            or len(numbers) != drawn_count or len(set(numbers)) != drawn_count
            or any(not low <= number <= high for number in numbers)):
        raise StudyRefused(f'{where} is {list(numbers) if isinstance(numbers, (list, tuple)) else numbers!r}: not '
                           f'{drawn_count} different whole numbers from {low} to {high}.')


def check_crest(crest: int) -> None:
    """Refuse a crest count outside 1 to 3 (StudyRefused)."""
    if crest not in CRESTS:
        raise StudyRefused(f'crest count {crest!r} is not one of {CRESTS}.')


@dataclass(frozen=True)
class FrozenLaw:
    """One crest's law for one target, fixed from the earlier draws (section 3).

    crest: h.  ring_size, drawn_count: n and k.  earlier_count: T.  step: the chosen signed step.  zc, zs: the
    arrow sum's two parts.  floor: the floor of the weights.  capped: True when the floor was raised to hold the
    modulation at 9/10.  weights: W(a) for ring positions a = 0 .. n - 1, whole numbers above nought.
    normaliser: Z_h. For example, a ring of four with the ball stepping round gives crest 1 step 128,
    zc 0, zs 104,000,000, floor 2,080,000,000,000,000 (capped), weights (2080, 3952, 2080, 208) * 10^12.
    """
    crest: int
    ring_size: int
    drawn_count: int
    earlier_count: int
    step: int
    zc: int
    zs: int
    floor: int
    capped: bool
    weights: tuple
    normaliser: int

    def weight_of_total(self, total_place: int) -> int:
        """W((h * s) mod n) for a total place s."""
        return self.weights[self.crest * total_place % self.ring_size]

    def chance_of_total(self, total_place: int) -> Fraction:
        """Route 1's exact chance of one set whose total place is s, for example Fraction(19, 40)."""
        return Fraction(self.weight_of_total(total_place), self.normaliser)

    def factor_of_total(self, total_place: int) -> Fraction:
        """Route 1's factor of a set of total place s: its chance over the fair chance 1 / C(n, k), for example
        Fraction(19, 10)."""
        return Fraction(self.weight_of_total(total_place) * comb(self.ring_size, self.drawn_count), self.normaliser)

    def description(self) -> tuple:
        """The law's whole description as the report gives it: (step, zc, zs, floor, capped), for example
        (128, 0, 104000000, 2080000000000000, True)."""
        return (self.step, self.zc, self.zs, self.floor, self.capped)


def weights_and_floor(earlier_count: int, ring_size: int, zc: int, zs: int) -> tuple:
    """Route 1's weights of section 3, step 5, for ring positions a = 0 .. n - 1 (route 2 has its own,
    weights_route_2).

    amp(a) = 2 (zc COSINE[place(a)] + zs COSINE[place(a) - 128]); floor = max(9 T 10^12, 10 peak);
    W(a) = floor + 9 amp(a). Returns (weights as a tuple, floor, capped), for example for the stepping ball on a
    ring of four ((2080, 3952, 2080, 208) times 10^12, 2080 * 10^12, True).
    """
    amps = []
    for position in range(ring_size):
        place = ring_place(position, ring_size)
        amps.append(2 * (zc * COSINE[place] + zs * COSINE[(place - QUARTER) % STEPS]))
    peak = max(abs(amp) for amp in amps)
    plain_floor = CAP_NUMERATOR * earlier_count * UNIT2
    floor = max(plain_floor, CAP_DENOMINATOR * peak)
    return tuple(floor + CAP_NUMERATOR * amp for amp in amps), floor, floor > plain_floor


# ---------------------------------------------------------------------------------------------------------------
# Route 1 (section 6, first column): totals by the sum, counts built up number by number, the search draw by draw
# with the best kept as it goes, the law from the table of weights.
# ---------------------------------------------------------------------------------------------------------------

def total_place_route_1(numbers, low: int, ring_size: int) -> int:
    """A set's total place (section 2.1): the sum of (j - low) over its numbers, mod n. For example [1, 2] on a
    ring of four from 1 gives 1."""
    return sum(number - low for number in numbers) % ring_size


def counts_route_1(ring_size: int, drawn_count: int) -> list:
    """N[s], the number of k-sets of a ring of n whose total place is s, built up number by number (sets by size
    and total place). Returns a list of n whole numbers, for example [1, 2, 1, 2] for pairs on a ring of four."""
    table = [[0] * ring_size for _ in range(drawn_count + 1)]
    table[0][0] = 1
    for position in range(ring_size):
        for size in range(drawn_count, 0, -1):
            below, row = table[size - 1], table[size]
            for total in range(ring_size):
                row[total] += below[(total - position) % ring_size]
    return table[drawn_count]


def search_route_1(places: list) -> tuple:
    """The chosen step and arrow sum (section 3, steps 2 to 4), draw by draw, candidates in order.

    places: each earlier draw's table step p, oldest first (the newest has lag 1).
    Returns (step, zc, zs), for example (128, 0, 104000000).
    """
    earlier_count = len(places)
    lags = range(earlier_count, 0, -1)                   # the oldest draw has lag T, the newest lag 1
    cosine = COSINE
    best = None
    for step in candidate_steps(earlier_count):
        zc = zs = 0
        for place, lag in zip(places, lags):
            index = (place + step * lag) % STEPS
            zc += cosine[index]
            zs += cosine[(index - QUARTER) % STEPS]
        candidate = (zc * zc + zs * zs, step, zc, zs)
        if better_candidate(candidate, best):
            best = candidate
    return best[1], best[2], best[3]


def law_route_1(earlier_draws, low: int, high: int, crest: int, counts=None) -> FrozenLaw:
    """One crest's law for the target after earlier_draws, by route 1.

    earlier_draws: the earlier draws, oldest first, each a list of the barrel's numbers.  low, high: the barrel.
    crest: h, 1 to 3.  counts: N[s] from counts_route_1 (made here if not given; give it to save time).
    Returns the FrozenLaw. Refuses (StudyRefused) as check_draws and check_crest do.
    """
    ring_size, drawn_count = check_draws(earlier_draws, low, high)
    check_crest(crest)
    if counts is None:
        counts = counts_route_1(ring_size, drawn_count)
    places = [ring_place(crest * total_place_route_1(draw, low, ring_size) % ring_size, ring_size)
              for draw in earlier_draws]
    step, zc, zs = search_route_1(places)
    weights, floor, capped = weights_and_floor(len(earlier_draws), ring_size, zc, zs)
    normaliser = sum(counts[total] * weights[crest * total % ring_size] for total in range(ring_size))
    return FrozenLaw(crest, ring_size, drawn_count, len(earlier_draws), step, zc, zs, floor, capped, weights,
                     normaliser)


def factor_route_1(law: FrozenLaw, observed, low: int, high: int) -> Fraction:
    """The factor of the observed set under a law, by route 1's total. Refuses an observed set that is not a legal
    draw (StudyRefused). For example Fraction(19, 10)."""
    check_set(observed, low, high, law.drawn_count, 'the observed set')
    return law.factor_of_total(total_place_route_1(observed, low, law.ring_size))


# ---------------------------------------------------------------------------------------------------------------
# Route 2 (section 6, second column): totals from a tally of ring positions, counts by the closed form, the arrow
# sums grouped by total place with every candidate's power listed and the choice made over the list, the
# normaliser from floor * C(n, k) + 9 * the sum of N[s] * amp.
# ---------------------------------------------------------------------------------------------------------------

def total_place_route_2(numbers, low: int, ring_size: int) -> int:
    """A set's total place from a tally: the numbers' ring positions counted into n slots, then the weighted sum
    of the slots, mod n. For example [1, 2] on a ring of four from 1 gives 1."""
    tally = [0] * ring_size
    for number in numbers:
        tally[number - low] += 1
    return sum(position * count for position, count in enumerate(tally)) % ring_size


def moebius(value: int) -> int:
    """Moebius's function mu(value), for example mu(6) = 1, mu(4) = 0, mu(7) = -1."""
    result, factor = 1, 2
    while factor * factor <= value:
        if value % factor == 0:
            value //= factor
            if value % factor == 0:
                return 0
            result = -result
        factor += 1
    return -result if value > 1 else result


def ramanujan_sum(divisor: int, total: int) -> int:
    """Ramanujan's sum c_d(s): the sum over the divisors e of gcd(d, s) of mu(d / e) * e. For example c_7(0) = 6
    and c_7(1) = -1."""
    common = gcd(divisor, total)
    return sum(moebius(divisor // part) * part for part in range(1, common + 1) if common % part == 0)


def counts_route_2(ring_size: int, drawn_count: int) -> list:
    """N[s] by the closed form (section 6; von Sterneck's count):
    N[s] = (1/n) * the sum over d | gcd(n, k) of (-1)^(k + k/d) * c_d(s) * C(n/d, k/d).
    Returns a list of n whole numbers, for example [1, 2, 1, 2] for pairs on a ring of four."""
    common = gcd(ring_size, drawn_count)
    divisors = [divisor for divisor in range(1, common + 1) if common % divisor == 0]
    counts = []
    for total in range(ring_size):
        value = sum((-1) ** (drawn_count + drawn_count // divisor) * ramanujan_sum(divisor, total)
                    * comb(ring_size // divisor, drawn_count // divisor) for divisor in divisors)
        if value % ring_size:
            raise ArithmeticError(f'the closed form gave {value} for total place {total}, not a multiple of '
                                  f'{ring_size}: the formula is broken.')
        counts.append(value // ring_size)
    return counts


def ring_place_route_2(position: int, ring_size: int) -> int:
    """Route 2's own rounding of a ring position onto the table's steps: 512 * position / ring_size as an exact
    fraction, plus a half, rounded down, taken round the circle. For example 128 for position 5 of a ring of 20."""
    return int(Fraction(STEPS * position, ring_size) + Fraction(1, 2)) % STEPS


def candidates_route_2(earlier_count: int) -> list:
    """Route 2's own candidate steps: 0, and every step m from -255 to 256 whose size is at least the smallest
    whole number of steps that makes two full turns (1024 steps) in earlier_count draws. 256 is in the list once
    (-256 is the same step). For 104 draws the smallest is 10, so 0, -255 .. -10 and 10 .. 256."""
    slowest = 1
    while slowest * earlier_count < 2 * STEPS:
        slowest += 1
    return [step for step in range(-(NYQUIST - 1), NYQUIST + 1) if step == 0 or abs(step) >= slowest]


def search_route_2(totals: list, ring_size: int, crest: int) -> tuple:
    """The chosen step and arrow sum by total place (section 6): each total place's list of lags, every
    candidate's power listed, the choice made over the list.

    totals: each earlier draw's total place, oldest first.  Returns (step, zc, zs), for example (128, 0, 104000000).
    """
    earlier_count = len(totals)
    lags_by_total = {}
    for index, total in enumerate(totals):
        lags_by_total.setdefault(total, []).append(earlier_count - index)
    groups = [(ring_place_route_2(crest * total % ring_size, ring_size), lags)
              for total, lags in sorted(lags_by_total.items())]
    listed = []
    for step in candidates_route_2(earlier_count):
        zc = zs = 0
        for place, lags in groups:
            for lag in lags:
                index = (place + step * lag) % STEPS
                zc += COSINE[index]
                zs += COSINE[(index + 3 * QUARTER) % STEPS]      # the sine: a quarter turn back is three forward
        listed.append((zc * zc + zs * zs, step, zc, zs))
    greatest = max(power for power, _, _, _ in listed)
    chosen = min((entry for entry in listed if entry[0] == greatest), key=lambda entry: (abs(entry[1]), entry[1] < 0))
    return chosen[1], chosen[2], chosen[3]


def amps_route_2(ring_size: int, zc: int, zs: int) -> list:
    """Route 2's own amp(a) for ring positions a = 0 .. n - 1: 2 * zc * COSINE[place] + 2 * zs * the sine at
    place, with route 2's rounding. For example [0, 208000000000000, 0, -208000000000000] for the stepping ball."""
    amps = []
    for position in range(ring_size):
        place = ring_place_route_2(position, ring_size)
        amps.append(2 * zc * COSINE[place] + 2 * zs * COSINE[(place + 3 * QUARTER) % STEPS])
    return amps


def law_route_2(earlier_draws, low: int, high: int, crest: int, counts=None) -> FrozenLaw:
    """One crest's law for the target after earlier_draws, by route 2, which shares only the frozen constants and
    the argument checks with route 1. Arguments and refusals as law_route_1; counts from counts_route_2.
    Its floor is 10 times the greatest size of amp when that exceeds 9 * T * 10^12 (capped), else 9 * T * 10^12;
    its weights are floor + 9 * amp; its normaliser is floor * C(n, k) + 9 * the sum of N[s] * amp((h s) mod n)."""
    ring_size, drawn_count = check_draws(earlier_draws, low, high)
    check_crest(crest)
    if counts is None:
        counts = counts_route_2(ring_size, drawn_count)
    totals = [total_place_route_2(draw, low, ring_size) for draw in earlier_draws]
    step, zc, zs = search_route_2(totals, ring_size, crest)
    amps = amps_route_2(ring_size, zc, zs)
    greatest_size = max(max(amps), -min(amps))
    plain = CAP_NUMERATOR * len(earlier_draws) * UNIT2
    capped = CAP_DENOMINATOR * greatest_size > plain
    floor = CAP_DENOMINATOR * greatest_size if capped else plain
    weights = tuple(floor + CAP_NUMERATOR * amp for amp in amps)
    normaliser = (floor * comb(ring_size, drawn_count)
                  + CAP_NUMERATOR * sum(counts[total] * amps[crest * total % ring_size] for total in range(ring_size)))
    return FrozenLaw(crest, ring_size, drawn_count, len(earlier_draws), step, zc, zs, floor, capped, weights,
                     normaliser)


def chance_route_2(law: FrozenLaw, total_place: int) -> Fraction:
    """Route 2's own exact chance of one set of total place s under route 2's law: its weight over Z."""
    return Fraction(law.weights[(law.crest * total_place) % law.ring_size], law.normaliser)


def factor_route_2(law: FrozenLaw, observed, low: int, high: int) -> Fraction:
    """The factor of the observed set under route 2's own law, by route 2's total and its own arithmetic: the
    set's chance times C(n, k). Refuses as factor_route_1."""
    check_set(observed, low, high, law.drawn_count, 'the observed set')
    return chance_route_2(law, total_place_route_2(observed, low, law.ring_size)) * comb(law.ring_size,
                                                                                          law.drawn_count)


def laws_agree(first: FrozenLaw, second: FrozenLaw, counts_1, counts_2) -> bool:
    """True when route 1's law (first) and route 2's law (second) are equal (section 6): the two routes' counts,
    the law's identity (crest, n, k, T), the step, zc, zs, the floor, capped, and the exact chance of every total
    place s with N[s] > 0, each route's chance by its own arithmetic."""
    if list(counts_1) != list(counts_2):
        return False
    identity = ('crest', 'ring_size', 'drawn_count', 'earlier_count')
    if [getattr(first, name) for name in identity] != [getattr(second, name) for name in identity]:
        return False
    if first.description() != second.description():
        return False
    return all(first.chance_of_total(total) == chance_route_2(second, total)
               for total in range(first.ring_size) if counts_1[total] > 0)


# ---------------------------------------------------------------------------------------------------------------
# The evidence (section 4.1): three wealths, their fixed equal mixture, bits from exact fractions.
# ---------------------------------------------------------------------------------------------------------------

class Wealths:
    """The three bets' wealths, each starting at 1, and their fixed equal mixture (never rebalanced).

    For example after factors (1/10, 19/10, 1/10): wealths (1/10, 19/10, 1/10), mixture 7/10.
    """

    def __init__(self):
        self.by_crest = [Fraction(1)] * len(CRESTS)

    def multiply(self, factors) -> None:
        """Multiply each crest's wealth by its factor; factors is a list of three Fractions in crest order."""
        if len(factors) != len(CRESTS):
            raise StudyRefused(f'{len(factors)} factors were given; one is needed for each of the crests {CRESTS}.')
        self.by_crest = [wealth * factor for wealth, factor in zip(self.by_crest, factors)]

    def mixture(self) -> Fraction:
        """The mixture's wealth: the three wealths' mean, for example Fraction(7, 10)."""
        return sum(self.by_crest) / len(CRESTS)


def bits_of(wealth: Fraction) -> float:
    """log2 of an exact positive wealth, worked from its numerator's and denominator's own base-2 logarithms (never
    by turning the fraction into a float). For example 0.926 (to three places) for Fraction(19, 10)."""
    return math.log2(wealth.numerator) - math.log2(wealth.denominator)


def bits_text(wealth: Fraction) -> str:
    """Bits to three decimal places, for example '0.926', '-3.322' and '0.000' (never '-0.000')."""
    text = f'{bits_of(wealth):.3f}'
    return '0.000' if text == '-0.000' else text


def reached(wealth: Fraction, bits: int) -> bool:
    """True when the wealth reached 2^bits, equality included, decided on the exact fraction."""
    return wealth >= Fraction(2) ** bits
