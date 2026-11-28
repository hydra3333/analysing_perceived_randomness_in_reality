"""The laws of fair draws, and the two tails of an observed total under them.

What this file is for
    A ranking report says how far each track's totals lie from what fair draws give. This file works that out.
    For an observed total over n scored draws it gives both inclusive tails under fair draws: P_up, the chance of
    a total at least the observed, and P_lo, the chance of a total at most the observed; and from them the excess
    sigma, the deficit sigma and the signed Z. The tails are kept as logarithms, so that a very small one
    survives, and each is kept as a pair of bounds, so that one way of working serves three kinds of figure:
      exact    both bounds are the same (binomial tails; convolved laws above the reporting limit);
      bracket  MR1, whose law is worked on a fine grid twice, with every weight rounded down and rounded up;
      bound    a tail of a convolved law below what ordinary arithmetic holds reliably: "below 1e-290", never
               nought and never a figure.
    Every law depends only on the game and n, never on the ticket. A caller gathers every (n, observed) a run
    needs, for all its draws and tracks, and asks once: answer() walks n upward once, answering as it goes, and
    keeps no law afterwards. Nothing here reads a file or a result, and nothing here scores.

    The game's chances are not written again here: laws_of_game takes them, as exact fractions, from
    evaluation/divisions.py. A GameLaws can also be made by hand for a small invented game; the tests do that, to
    check every tail against full enumeration.

Which part of the design it carries out
    doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md (RAT-74) A4 (MR17.SUM and
    MR17.EQ), A5.1 (tails and Z), A5.2 (the exact laws), A5.3 (the MR1 bracket) and A5.4 (MR17.EQ's exact tail);
    the code plan v0.2 section 4 with the reviewer's C01 (the observed profile's own chance, added only when
    l_obs < u_obs) and C02 (binomial tails in logarithms; each convolved law checked to hold all its chance; a
    tail below the reporting limit shown as a bound; the MR1 lump beyond every boundary asked for). The measures'
    definitions are those of R3 v0.5 section 17 (17.4.4, 17.5.1, 17.6, 17.11).

Which of the project's own modules it uses
    evaluation.divisions   the exact one-draw chances of each game: main hits, the Powerball, the divisions

What uses it
    reporting/measures.py, and the tests.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from fractions import Fraction
from functools import cached_property

import numpy as np
from scipy.special import ndtri_exp

from evaluation import divisions

# The three kinds of figure (see the header). They are the plain words a report prints beside a figure.
EXACT, BRACKET, BOUND = 'exact', 'bracket', 'bound'
# The least tail of a convolved law that is given as a figure. A convolved law is worked in ordinary (64-bit)
# arithmetic, whose least normal number is about 2.2e-308; a sum of positive terms that comes to 1e-290 or more
# is right to many digits, and anything smaller is reported only as "below 1e-290" (Z beyond 36): the code
# plan's limit, the reviewer's C02.
REPORTING_LIMIT = 1e-290
LOG_REPORTING_LIMIT = math.log(REPORTING_LIMIT)
# A tail of a half or more gives no sigma: Z_plus and Z_minus are nought there (R3 17.5.1).
LOG_HALF = math.log(0.5)
# How far the total of a convolved law may lie from 1 before the run refuses it (C02: no chance lost silently).
TOTAL_TOLERANCE = 1e-9
# The MR1 grid: this many steps to one bit (a step of 0.0001 bit), fixed by the benchmark of the code plan.
MR1_STEPS_PER_BIT = 10000
# The rounding of one operation in 64-bit arithmetic, as a part of the result.
ROUNDING_UNIT = 2.0 ** -53
# The MR1 bounds are moved outward by this many times the worst rounding their sums can have gathered, so that
# rounding can never put a bound on the wrong side of the true tail.
OUTWARD_SAFETY = 4
# The first word of each kind of request (see the request functions below).
BINOMIAL_REQUEST, MAIN_REQUEST, SUM_REQUEST, EQUAL_SAY_REQUEST, RARITY_REQUEST = 'BINOMIAL', 'MAIN', 'SUM', 'EQ', 'MR1'


class LawFault(ValueError):
    """A law cannot be worked, or a request cannot be answered. The message says what was asked, what was found
    and what to do. The reporting part stops that game's reports; nothing is ever answered with a guess."""


def log_of(chance: Fraction) -> float:
    """The natural logarithm of a positive exact fraction, for example log_of(Fraction(1, 20)) is -2.9957...
    Taken as the difference of two logarithms of whole numbers, so that no small chance is first rounded."""
    return math.log(chance.numerator) - math.log(chance.denominator)


def sigma_of(log_tail: float) -> float:
    """The sigma of a one-sided tail given by its natural logarithm (R3 17.5.1): the normal deviate whose upper
    tail it is, and nought for a tail of a half or more.

    For example sigma_of(math.log(0.0111058)) is 2.28673; sigma_of(0.0) is 0.0; sigma_of(-math.inf) is math.inf.
    The deviate comes from the logarithm itself (scipy.special.ndtri_exp), never from one minus the tail.
    """
    if log_tail >= LOG_HALF:
        return 0.0
    if log_tail == -math.inf:
        return math.inf
    return max(0.0, -float(ndtri_exp(log_tail)))


@dataclass(frozen=True)
class Tails:
    """Both inclusive tails of one observed total under fair draws, each as two bounds of its natural logarithm.

    log_up_low, log_up_high: the bounds of log P_up (P_up: the chance of a total at least the observed).
    log_lo_low, log_lo_high: the bounds of log P_lo (P_lo: the chance of a total at most the observed).
    kind: EXACT (each pair of bounds is one number), BRACKET (MR1) or BOUND (a tail below the reporting limit).
    A lower bound of nought is -math.inf: that is a bound, never the tail itself, which is above nought for
    every total that can be observed. The sigmas and Z below are worked once for each Tails and kept with it.
    """
    log_up_low: float
    log_up_high: float
    log_lo_low: float
    log_lo_high: float
    kind: str

    @cached_property
    def excess_sigma_bounds(self) -> tuple:
        """(least, greatest) Z_plus, for example (1.80, 1.80); the greatest is math.inf for a bound of nought."""
        return sigma_of(self.log_up_high), sigma_of(self.log_up_low)

    @cached_property
    def deficit_sigma_bounds(self) -> tuple:
        """(least, greatest) Z_minus, for example (0.0, 0.0)."""
        return sigma_of(self.log_lo_high), sigma_of(self.log_lo_low)

    @cached_property
    def signed_z_bounds(self) -> tuple:
        """(least, greatest) signed Z = Z_plus - Z_minus (A5.1; A5.3): the least from the greatest P_up and the
        least P_lo, the greatest from the opposite ends. For example (1.8012, 1.8012), or (-math.inf, -36.4)."""
        (excess_low, excess_high), (deficit_low, deficit_high) = self.excess_sigma_bounds, self.deficit_sigma_bounds
        return excess_low - deficit_high, excess_high - deficit_low

    @cached_property
    def provisional_z(self) -> float | None:
        """The one number a list is ordered by where the bounds differ (A5.3): the midpoint of two finite bounds;
        the finite bound where the other is unbounded; None where neither is finite. For an exact figure it is
        the figure itself. It is a place in a list, not a claim about the tail."""
        low, high = self.signed_z_bounds
        if math.isfinite(low) and math.isfinite(high):
            return (low + high) / 2
        if math.isfinite(low):
            return low
        return high if math.isfinite(high) else None


def exact_tails(log_up: float, log_lo: float) -> Tails:
    """The Tails of two tails known by their logarithms, for example exact_tails(0.0, math.log(0.0111058))."""
    log_up, log_lo = min(log_up, 0.0), min(log_lo, 0.0)
    return Tails(log_up, log_up, log_lo, log_lo, EXACT)


def bounds_of_value(value: float) -> tuple:
    """(log of the lower bound, log of the upper bound, whether it is a figure) for one tail of a convolved law.

    value: the tail as ordinary arithmetic gave it. At or above the reporting limit it is a figure, for example
    (-4.5, -4.5, True) for 0.0111; below it only "below the limit" is known: (-math.inf, LOG_REPORTING_LIMIT,
    False). Refuses (LawFault) a value that is not a number from 0 to 1 (rounding aside).
    """
    if not 0.0 <= value <= 1.0 + TOTAL_TOLERANCE:
        raise LawFault(f'a tail came out as {value!r}, which is not a chance. The law was worked wrongly; '
                       f'report it.')
    if value < REPORTING_LIMIT:
        return -math.inf, LOG_REPORTING_LIMIT, False
    log_value = min(math.log(value), 0.0)
    return log_value, log_value, True


def tails_of_values(at_least: float, at_most: float) -> Tails:
    """The Tails of two tails of a convolved law, as ordinary arithmetic gave them: EXACT where both are at or
    above the reporting limit, otherwise BOUND with the small one given as "below the limit"."""
    up_low, up_high, up_is_figure = bounds_of_value(at_least)
    lo_low, lo_high, lo_is_figure = bounds_of_value(at_most)
    return Tails(up_low, up_high, lo_low, lo_high, EXACT if up_is_figure and lo_is_figure else BOUND)


@dataclass(frozen=True)
class GameLaws:
    """The exact one-draw chances of a game under fair draws: all that a law of a total is made from.

    game_id: the game, for example 'POWERBALL' (or an invented name, in a test).
    main: the chance of 0, 1, ... main hits by one entry at one draw, exact fractions that sum to 1.
    powerball: the chance that the entry's Powerball is the one drawn, or None for a game without one.
    division_chances: the chance of each prize division for one entry at one draw, division 1 first.
    Refuses (LawFault) chances that are not exact fractions between 0 and 1 or do not sum as they must.
    """
    game_id: str
    main: tuple
    powerball: Fraction | None
    division_chances: tuple

    def __post_init__(self) -> None:
        """Refuse chances that cannot be a game's (see the class)."""
        every = list(self.main) + list(self.division_chances) + ([] if self.powerball is None else [self.powerball])
        if any(type(chance) is not Fraction or not 0 < chance < 1 for chance in every):
            raise LawFault(f'{self.game_id}: every chance must be an exact fraction strictly between 0 and 1.')
        if sum(self.main) != 1 or not self.division_chances or sum(self.division_chances) >= 1:
            raise LawFault(f'{self.game_id}: the main-hit chances must sum to 1, and the division chances to less '
                           f'than 1.')

    @cached_property
    def main_mean(self) -> Fraction:
        """Fair draws' expected main hits a draw, for example Fraction(7, 5) for Powerball."""
        return sum((hits * chance for hits, chance in enumerate(self.main)), Fraction(0))

    @cached_property
    def main_variance(self) -> Fraction:
        """The fair-draw variance of one draw's main hits, for example Fraction(392, 425) for Powerball."""
        return sum((hits * hits * chance for hits, chance in enumerate(self.main)), Fraction(0)) - self.main_mean ** 2

    @property
    def powerball_variance(self) -> Fraction:
        """The fair-draw variance of one draw's Powerball hit, for example Fraction(19, 400)."""
        return self.powerball * (1 - self.powerball)

    @property
    def no_prize(self) -> Fraction:
        """The chance of no prize at one draw, for example about 0.97726 for Powerball."""
        return 1 - sum(self.division_chances)

    @cached_property
    def division_bits(self) -> tuple:
        """Each division's weight in MR1, -log2 of its chance, division 1 first; for example 27.003 bits for
        Powerball's Division 1 and 6.026 for its Division 9 (R3 17.4.2)."""
        return tuple(-log_of(chance) / math.log(2.0) for chance in self.division_chances)

    @cached_property
    def expected_bits_a_draw(self) -> float:
        """Fair draws' expected MR1 bits a draw, for example 0.153679 for Powerball (R3 17.6, MR1)."""
        return math.fsum(float(chance) * bits for chance, bits in zip(self.division_chances, self.division_bits))

    def division_set_chance(self, division_numbers) -> Fraction:
        """The chance of a prize in any of a set of divisions, for example division_set_chance((2, 3))."""
        return sum((self.division_chances[number - 1] for number in sorted(set(division_numbers))), Fraction(0))


def laws_of_game(game_id: str) -> GameLaws:
    """The fair-draw chances of 'POWERBALL' or 'OZLOTTO', taken from evaluation/divisions.py (R3 17.4).
    Refuses (ValueError, from that module) any other game."""
    chances = divisions.division_probabilities(game_id)
    return GameLaws(game_id=game_id, main=divisions.main_match_probabilities(game_id),
                    powerball=divisions.PB_HIT_PROBABILITY if game_id == divisions.POWERBALL else None,
                    division_chances=tuple(chances[number] for number in sorted(chances)))


# ---------------------------------------------------------------- what may be asked

def binomial_request(draws: int, chance: Fraction, observed: int) -> tuple:
    """Ask for the tails of `observed` wins in `draws` draws of an event of exact chance `chance` a draw (every
    MR4 event, and MR7.PB), for example binomial_request(291, Fraction(51597, 3362260), 0)."""
    return BINOMIAL_REQUEST, draws, chance, observed


def main_request(draws: int, observed: int) -> tuple:
    """Ask for the tails of a total of `observed` main hits over `draws` draws (MR7.MAIN)."""
    return MAIN_REQUEST, draws, observed


def sum_request(draws: int, observed: int) -> tuple:
    """Ask for the tails of main hits plus Powerball hits, `observed` in all, over `draws` draws (MR17.SUM)."""
    return SUM_REQUEST, draws, observed


def equal_say_request(draws: int, main_observed: int, powerball_observed: int) -> tuple:
    """Ask for the tails of MR17.EQ for these two totals over `draws` draws."""
    return EQUAL_SAY_REQUEST, draws, main_observed, powerball_observed


def rarity_request(draws: int, wins) -> tuple:
    """Ask for the tails of MR1 for a track that won division d `wins[d - 1]` times in `draws` draws, for example
    rarity_request(291, (0, 0, 0, 0, 0, 0, 1, 2, 5))."""
    return RARITY_REQUEST, draws, tuple(wins)


# ---------------------------------------------------------------- binomial tails, in logarithms

def log_combinations(draws: int) -> np.ndarray:
    """The natural logarithm of C(draws, k) for k = 0 .. draws, each from the exact whole number."""
    return np.array([math.log(math.comb(draws, count)) for count in range(draws + 1)])


def binomial_log_terms(draws: int, chance: Fraction, log_combination: np.ndarray) -> np.ndarray:
    """The logarithm of the chance of exactly k wins, k = 0 .. draws, for an event of exact chance `chance`."""
    counts = np.arange(draws + 1)
    return log_combination + counts * log_of(chance) + (draws - counts) * log_of(1 - chance)


def binomial_log_tails(draws: int, chance: Fraction, log_combination: np.ndarray) -> tuple:
    """Both tails of a binomial count, in logarithms, each summed from its far end (R3 17.11; C02).

    draws: n.  chance: the event's exact chance a draw.  log_combination: log_combinations(draws).
    Returns (log P(X >= k), log P(X <= k)), two arrays over k = 0 .. draws; for example for draws 291 and
    Powerball's Division 9 the second array begins log(0.0111058). They hold at any size: nothing underflows.
    """
    log_terms = binomial_log_terms(draws, chance, log_combination)
    at_least = np.minimum(np.logaddexp.accumulate(log_terms[::-1])[::-1], 0.0)
    at_most = np.minimum(np.logaddexp.accumulate(log_terms), 0.0)
    at_least[0] = at_most[draws] = 0.0      # "at least nought" and "at most all" are certain: exactly 1
    return at_least, at_most


# ---------------------------------------------------------------- a total over n draws, by convolution

class TotalLaw:
    """The law of a total over n fair draws, for n = 1, 2, ..., made one draw at a time (A5.2): the n-th power of
    the one-draw law. It is worked in ordinary arithmetic; sums of positive terms only."""

    def __init__(self, name: str, one_draw) -> None:
        """name: what the total is, for the messages.  one_draw: the exact chances of a total of 0, 1, ... at
        one draw."""
        self.name = name
        self.one_draw = np.array([float(chance) for chance in one_draw])
        self.law = np.array([1.0])
        self.draws = 0

    def advance(self) -> None:
        """Take in one more draw. Refuses (LawFault) a law that no longer holds all its chance (C02)."""
        self.law = np.convolve(self.law, self.one_draw)
        self.draws += 1
        total = float(self.law.sum())
        if abs(total - 1.0) > TOTAL_TOLERANCE:
            raise LawFault(f'the law of {self.name} over {self.draws} draws holds {total!r} of its chance, not 1. '
                           f'No report is made from it; report this.')

    def tails(self) -> tuple:
        """(P(total >= s), P(total <= s)) as two arrays over s = 0 .. the greatest total, each summed from its
        far end, so that a small tail is the sum of its own small terms."""
        at_least, at_most = np.cumsum(self.law[::-1])[::-1], np.cumsum(self.law)
        at_least[0] = at_most[-1] = 1.0         # "at least nought" and "at most all" are certain: exactly 1
        return at_least, at_most


def least_whole_at_least(step: int, ratio: Fraction) -> int:
    """The least whole number x with x >= step * sqrt(ratio), settled in whole numbers (A5.4): no rounding
    decides a boundary. For example with ratio Fraction(6272, 323): step 1 gives 5 (4.4066 rounded up), step -1
    gives -4, step 0 gives 0."""
    target, divisor = ratio.numerator * step * step, ratio.denominator
    root = math.isqrt(target // divisor)        # the whole part of |step| * sqrt(ratio)
    if step > 0:
        return root if divisor * root * root == target else root + 1
    return -root


def greatest_whole_at_most(step: int, ratio: Fraction) -> int:
    """The greatest whole number x with x <= step * sqrt(ratio); for example step 1 gives 4, step -1 gives -5."""
    return -least_whole_at_least(-step, ratio)


def whole_offsets(greatest_step: int, ratio: Fraction) -> tuple:
    """least_whole_at_least and greatest_whole_at_most for every step from -greatest_step to greatest_step, as
    two arrays in which step s is at place s + greatest_step. For example whole_offsets(1, Fraction(6272, 323))
    is (array([-4, 0, 5]), array([-5, 0, 4]))."""
    steps = range(-greatest_step, greatest_step + 1)
    return (np.array([least_whole_at_least(step, ratio) for step in steps]),
            np.array([greatest_whole_at_most(step, ratio) for step in steps]))


def equal_say_tails(draws: int, main_observed: int, powerball_observed: int, main_at_least: np.ndarray,
                    main_at_most: np.ndarray, powerball_chances: np.ndarray, offsets: tuple) -> Tails:
    """The exact tails of MR17.EQ (A5.4).

    E = (M - mean) / sd of M + (B - mean) / sd of B over the draws. "E at least the observed" is, for each
    Powerball total b, "M at least main_observed + (powerball_observed - b) * sqrt(ratio)", where ratio is the
    one-draw variance of main hits over that of the Powerball hit (6272/323 for Powerball; free of n).
    main_at_least, main_at_most: TotalLaw.tails() of the main hits over these draws.
    powerball_chances: the chance of each Powerball total b = 0 .. draws.
    offsets: whole_offsets(a greatest step of at least `draws`, ratio).
    Returns the Tails: P_up = sum over b of P(B = b) x P(M >= the least whole M that does it), and P_lo likewise.
    """
    greatest = len(main_at_least) - 1
    places = powerball_observed - np.arange(draws + 1) + (len(offsets[0]) - 1) // 2
    least, most = main_observed + offsets[0][places], main_observed + offsets[1][places]
    # P(M >= t) is 1 for t <= 0 and 0 beyond the greatest total; P(M <= t) is 0 below 0 and 1 from the greatest.
    at_least = np.append(main_at_least, 0.0)[np.clip(least, 0, greatest + 1)]
    at_most = np.concatenate(([0.0], main_at_most))[np.clip(most + 1, 0, greatest + 1)]
    return tails_of_values(min(math.fsum(powerball_chances * at_least), 1.0),
                           min(math.fsum(powerball_chances * at_most), 1.0))


# ---------------------------------------------------------------- MR1: the bracket

def whole_bits_bounds(chance: Fraction, steps_per_bit: int) -> tuple:
    """A division's MR1 weight, -log2(chance), rounded down and up to whole grid steps, proved in whole numbers.

    chance: the division's exact chance a draw.  steps_per_bit: the grid, for example 10000.
    Returns (down, up) with down <= -log2(chance) * steps_per_bit <= up and up - down at most 1; for example
    (60260, 60261) for Powerball's Division 9. The two are equal only when the weight lies exactly on the grid
    (a chance that is a power of one half). No floating point is used, so no weight can round the wrong way.
    """
    top, bottom = chance.numerator ** steps_per_bit, chance.denominator ** steps_per_bit
    down = bottom.bit_length() - top.bit_length()       # within one of the answer
    while (top << (down + 1)) <= bottom:
        down += 1
    while down > 0 and (top << down) > bottom:
        down -= 1
    return (down, down) if (top << down) == bottom else (down, down + 1)


def rarity_array_length(upper_totals) -> int:
    """How long the MR1 arrays are: one more than the greatest upper total asked about, so that every boundary
    asked about is inside the array and the lump lies wholly beyond them all (C02). For example 61 for totals
    up to 60 grid steps."""
    return max(upper_totals) + 1


def rarity_step(law: np.ndarray, lump: float, weights, chances, no_prize: float) -> tuple:
    """One more draw of the MR1 total on the grid: (the law after it, the lump after it).

    law: the chance of each total in grid steps, as far as the array runs.  lump: all the chance of totals
    beyond the array.  weights: each division's weight in whole grid steps.  chances, no_prize: the divisions'
    chances and the chance of no prize, as floats. Chance that moves past the array's end joins the lump, and
    the lump never comes back: a total can only grow.
    """
    size = len(law)
    after = law * no_prize
    for weight, chance in zip(weights, chances):
        if weight < size:
            after[weight:] += law[:size - weight] * chance
            lump += float(law[size - weight:].sum()) * chance
        else:
            lump += float(law.sum()) * chance
    return after, lump


def partial_sums(law: np.ndarray, cuts) -> tuple:
    """The sums of a law below and from each of some places, in one pass.

    law: an array of chances.  cuts: places from 0 to len(law).
    Returns (below, from_here): below[c] is the sum of law[:c] and from_here[c] the sum of law[c:], each
    gathered from its own far end. For example partial_sums(np.array([.5, .3, .2]), {1}) is ({1: 0.5}, {1: 0.5}).
    """
    size = len(law)
    inner = sorted(cut for cut in set(cuts) if 0 < cut < size)
    pieces = np.add.reduceat(law, [0] + inner)
    rising, falling = np.cumsum(pieces), np.cumsum(pieces[::-1])[::-1]
    below, from_here = {0: 0.0, size: float(rising[-1])}, {0: float(falling[0]), size: 0.0}
    for position, cut in enumerate(inner):
        below[cut], from_here[cut] = float(rising[position]), float(falling[position + 1])
    return below, from_here


def log_chance_of_profile(draws: int, wins, laws: GameLaws) -> float:
    """The logarithm of the exact multinomial chance of one division profile: division d won wins[d - 1] times
    in `draws` draws and no prize at the others (the reviewer's C01)."""
    prizes = sum(wins)
    return (math.lgamma(draws + 1) - math.lgamma(draws - prizes + 1) - sum(math.lgamma(count + 1) for count in wins)
            + (draws - prizes) * log_of(laws.no_prize)
            + sum(count * log_of(chance) for count, chance in zip(wins, laws.division_chances) if count))


def bracket_tails(up_low: float, up_high: float, lo_low: float, lo_high: float) -> Tails:
    """The BRACKET Tails of four bounds of chances. A lower bound below the reporting limit is given as nought
    and an upper bound below it as the limit: neither is ever a figure. Refuses (LawFault) bounds out of order."""
    if not (0.0 <= up_low <= up_high and 0.0 <= lo_low <= lo_high):
        raise LawFault(f'the MR1 bounds are out of order (P_up {up_low!r} to {up_high!r}, P_lo {lo_low!r} to '
                       f'{lo_high!r}). The bracket was worked wrongly; report it.')

    def log_low(value: float) -> float:
        """The logarithm of a lower bound: nought below the reporting limit."""
        return math.log(value) if value >= REPORTING_LIMIT else -math.inf

    def log_high(value: float) -> float:
        """The logarithm of an upper bound: never below the reporting limit, never above 1."""
        return min(math.log(max(value, REPORTING_LIMIT)), 0.0)

    return Tails(log_low(up_low), log_high(up_high), log_low(lo_low), log_high(lo_high), BRACKET)


def answer_rarity(laws: GameLaws, requests, steps_per_bit: int, answers: dict) -> None:
    """Answer every MR1 request (A5.3, with the reviewer's C01 and C02), walking n upward once.

    laws: the game's chances.  requests: rarity_request tuples.  steps_per_bit: the grid.
    answers: the dict the answers are put in, {request: Tails}.
    A track without a prize needs no grid: its P_up is 1 and its P_lo the chance of no prize in n draws, both
    exact. For the others the law of the total is worked twice on the grid, with every weight rounded down (L)
    and rounded up (U), and the observed total lies between l_obs and u_obs by the same roundings. Then
        P(L >= u_obs) <= P_up <= P(U >= l_obs)    and    P(U <= l_obs) <= P_lo <= P(L <= u_obs),
    and when l_obs < u_obs the track's own profile, which is in both true tails and in neither lower bound, has
    its exact chance added to both lower bounds. The bounds are then moved outward by more than the rounding
    their sums can have gathered. Refuses (LawFault) a profile that cannot be, a law that has lost chance, or a
    boundary outside the array.
    """
    count_of_divisions = len(laws.division_chances)
    by_draws = {}
    for request in requests:
        draws, wins = (request[1], request[2]) if len(request) == 3 else (None, ())
        if (type(draws) is not int or draws < 1 or len(wins) != count_of_divisions
                or any(type(count) is not int or count < 0 for count in wins) or sum(wins) > draws):
            raise LawFault(f'{laws.game_id}: MR1 was asked for {wins!r} in {draws!r} draws, which cannot be.')
        if any(wins):
            by_draws.setdefault(draws, []).append(request)
        else:
            answers[request] = exact_tails(0.0, draws * log_of(laws.no_prize))
    if not by_draws:
        return
    rounded = [whole_bits_bounds(chance, steps_per_bit) for chance in laws.division_chances]
    down, up = [pair[0] for pair in rounded], [pair[1] for pair in rounded]
    observed = {request: (sum(weight * count for weight, count in zip(down, request[2])),
                          sum(weight * count for weight, count in zip(up, request[2])))
                for found in by_draws.values() for request in found}
    size = rarity_array_length(upper for _, upper in observed.values())
    last_draws = max(by_draws)
    chances, no_prize = [float(chance) for chance in laws.division_chances], float(laws.no_prize)
    outward = OUTWARD_SAFETY * (size + last_draws * (count_of_divisions + 2)) * ROUNDING_UNIT
    low_law, high_law = np.zeros(size), np.zeros(size)
    low_law[0] = high_law[0] = 1.0
    low_lump = high_lump = 0.0
    for draws in range(1, last_draws + 1):
        low_law, low_lump = rarity_step(low_law, low_lump, down, chances, no_prize)
        high_law, high_lump = rarity_step(high_law, high_lump, up, chances, no_prize)
        for name, total in (('down', float(low_law.sum()) + low_lump), ('up', float(high_law.sum()) + high_lump)):
            if abs(total - 1.0) > TOTAL_TOLERANCE:
                raise LawFault(f'{laws.game_id}: the MR1 law with weights rounded {name} holds {total!r} of its '
                               f'chance after {draws} draws, not 1. No report is made from it; report this.')
        found = by_draws.get(draws)
        if not found:
            continue
        for request in found:
            lower, upper = observed[request]
            if not 0 <= lower <= upper < size:
                raise LawFault(f'{laws.game_id}: an MR1 boundary ({lower}, {upper}) lies outside the array of '
                               f'{size}; the lump would be counted wrongly. Report this.')
        low_below, low_from = partial_sums(low_law, {cut for request in found
                                                     for cut in (observed[request][1], observed[request][1] + 1)})
        high_below, high_from = partial_sums(high_law, {cut for request in found
                                                        for cut in (observed[request][0], observed[request][0] + 1)})
        for request in found:
            lower, upper = observed[request]
            own = math.exp(log_chance_of_profile(draws, request[2], laws)) if lower < upper else 0.0
            answers[request] = bracket_tails(
                up_low=(low_from[upper] + low_lump + own) * (1.0 - outward),
                up_high=min((high_from[lower] + high_lump) * (1.0 + outward), 1.0),
                lo_low=(high_below[lower + 1] + own) * (1.0 - outward),
                lo_high=min(low_below[upper + 1] * (1.0 + outward), 1.0))


# ---------------------------------------------------------------- answering a run's requests

def answer_binomials(laws: GameLaws, requests, answers: dict) -> None:
    """Answer every binomial request: one pair of tail arrays for each (draws, chance) asked about."""
    wanted, combinations = {}, {}
    for request in requests:
        draws, chance, observed = request[1:] if len(request) == 4 else (None, None, None)
        if (type(draws) is not int or draws < 1 or type(chance) is not Fraction or not 0 < chance < 1
                or type(observed) is not int or not 0 <= observed <= draws):
            raise LawFault(f'{laws.game_id}: a count of {observed!r} in {draws!r} draws at chance {chance!r} was '
                           f'asked for, which cannot be.')
        wanted.setdefault((draws, chance), []).append(request)
    for (draws, chance), found in wanted.items():
        if draws not in combinations:
            combinations[draws] = log_combinations(draws)
        at_least, at_most = binomial_log_tails(draws, chance, combinations[draws])
        for request in found:
            answers[request] = exact_tails(float(at_least[request[3]]), float(at_most[request[3]]))


def answer_totals(laws: GameLaws, requests, answers: dict) -> None:
    """Answer every MR7.MAIN, MR17.SUM and MR17.EQ request, walking n upward once and keeping no law.

    Refuses (LawFault) a total that cannot be, a request for the Powerball in a game without one, or a law that
    has lost chance.
    """
    by_draws = {}
    greatest_main = len(laws.main) - 1
    for request in requests:
        kind, draws = request[0], (request[1] if len(request) > 1 else None)
        if kind != MAIN_REQUEST and laws.powerball is None:
            raise LawFault(f'{laws.game_id} has no Powerball: {kind} cannot be asked of it.')
        most = {MAIN_REQUEST: (greatest_main,), SUM_REQUEST: (greatest_main + 1,),
                EQUAL_SAY_REQUEST: (greatest_main, 1)}[kind]
        if (type(draws) is not int or draws < 1 or len(request) != 2 + len(most)
                or any(type(total) is not int or not 0 <= total <= limit * draws
                       for total, limit in zip(request[2:], most))):
            raise LawFault(f'{laws.game_id}: {request!r} asks for a total that cannot be.')
        by_draws.setdefault(draws, []).append(request)
    if not by_draws:
        return
    main_law = TotalLaw('main hits', laws.main)
    sum_law = offsets = None
    if laws.powerball is not None:
        chance = laws.powerball
        sum_law = TotalLaw('main hits plus Powerball hits', [
            (1 - chance) * (laws.main[hits] if hits <= greatest_main else 0)
            + chance * (laws.main[hits - 1] if hits >= 1 else 0) for hits in range(greatest_main + 2)])
        if any(request[0] == EQUAL_SAY_REQUEST for found in by_draws.values() for request in found):
            offsets = whole_offsets(max(by_draws), laws.main_variance / laws.powerball_variance)
    for draws in range(1, max(by_draws) + 1):
        main_law.advance()
        if sum_law is not None:
            sum_law.advance()
        found = by_draws.get(draws)
        if not found:
            continue
        main_at_least, main_at_most = main_law.tails()
        kinds = {request[0] for request in found}
        if SUM_REQUEST in kinds:
            sum_at_least, sum_at_most = sum_law.tails()
        if EQUAL_SAY_REQUEST in kinds:
            powerball_chances = np.exp(binomial_log_terms(draws, laws.powerball, log_combinations(draws)))
        for request in found:
            if request[0] == MAIN_REQUEST:
                answers[request] = tails_of_values(float(main_at_least[request[2]]), float(main_at_most[request[2]]))
            elif request[0] == SUM_REQUEST:
                answers[request] = tails_of_values(float(sum_at_least[request[2]]), float(sum_at_most[request[2]]))
            else:
                answers[request] = equal_say_tails(draws, request[2], request[3], main_at_least, main_at_most,
                                                   powerball_chances, offsets)


def answer(laws: GameLaws, requests, steps_per_bit: int = MR1_STEPS_PER_BIT) -> dict:
    """Answer everything a run asks of a game's fair-draw laws, each law walked upward in n once.

    laws: the game's chances (laws_of_game).  requests: any number of the request tuples above, for all the
    draws and tracks of the run; a request made twice is answered once.  steps_per_bit: the MR1 grid.
    Returns {request: Tails}, for example {('MAIN', 291, 420): Tails(...), ...}. No law is kept afterwards.
    Refuses (LawFault) a request it does not know or that cannot be, and a law that has lost chance.
    """
    sorted_out = {BINOMIAL_REQUEST: [], MAIN_REQUEST: [], SUM_REQUEST: [], EQUAL_SAY_REQUEST: [], RARITY_REQUEST: []}
    for request in set(requests):
        if not isinstance(request, tuple) or not request or request[0] not in sorted_out:
            raise LawFault(f'{laws.game_id}: {request!r} is not a request this file knows. Use the request '
                           f'functions of reporting/fair_laws.py.')
        sorted_out[request[0]].append(request)
    answers = {}
    answer_binomials(laws, sorted_out[BINOMIAL_REQUEST], answers)
    answer_totals(laws, sorted_out[MAIN_REQUEST] + sorted_out[SUM_REQUEST] + sorted_out[EQUAL_SAY_REQUEST], answers)
    answer_rarity(laws, sorted_out[RARITY_REQUEST], steps_per_bit, answers)
    return answers
