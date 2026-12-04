"""The laws of fair draws, and the two tails of an observed total under them.

What this file is for
    A ranking report says how far each track's totals lie from what fair draws give. This file works that out.
    For an observed total over n scored draws it gives both inclusive tails under fair draws: P_up, the chance of
    a total at least the observed, and P_lo, the chance of a total at most the observed; and from them the excess
    sigma, the deficit sigma and the signed Z. The tails are kept as logarithms, so that a very small one
    survives, and each is kept as a pair of bounds, so that one way of working serves three kinds of figure:
      exact    both bounds are the same (binomial tails; convolved laws above the reporting limit);
      bracket  MR1 and MR12, whose tails are worked on a fine grid twice, with every weight rounded down and
               rounded up;
      bound    a tail of a convolved law below what ordinary arithmetic holds reliably: "below 1e-290", never
               nought and never a figure.
    "Exact" means the exact theoretical law, evaluated in 64-bit arithmetic: sums of positive terms only, right
    to many digits, not to the last one.
    Every law depends only on the game and n, never on the ticket. A caller gathers every (n, observed) a run
    needs, for all its draws and tracks, and asks once: answer() walks n upward once, answering as it goes, and
    keeps no law afterwards. The answer to a request never depends on what else was asked with it: the same
    track at the same draw gets the same figures, to the last bit, asked alone or with every other draw.
    Nothing here reads a file or a result, and nothing here scores.

    The game's chances are not written again here: laws_of_game takes them, as exact fractions, from
    evaluation/divisions.py. A GameLaws can also be made by hand for a small invented game; the tests do that, to
    check every tail against full enumeration.

Which part of the design it carries out
    doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md (RAT-74) A4 (MR17.SUM and
    MR17.EQ), A5.1 (tails and Z), A5.2 (the exact laws), A5.3 (the MR1 bracket) and A5.4 (MR17.EQ's exact tail);
    the code plan v0.2 section 4 with the reviewer's C01 (the observed profile's own chance, added only when
    l_obs < u_obs) and C02 (binomial tails in logarithms; each convolved law checked to hold all its chance; a
    tail below the reporting limit shown as a bound), and the reviewer's S2-C01 (an answer does not depend on
    the other requests: the MR1 tails are worked directly, so nothing beyond the array is needed) and S2-C04 (a
    bound allows for rounding at the limit). The measures' definitions are those of R3 v0.5 section 17 (17.4.4,
    17.5.1, 17.6, 17.11). The phase 3 amendment, RAT-105
    (doc/Predictive_Randomness_Reporting_Phase_3_Amendment_v0_2.md) section 3.2: MR12's tails, the main barrel's
    information gain, worked by the same bracket as MR1's on a grid of its own, the weights from the cumulative
    chances of at least m main hits and the outcomes' chances from the masses of exactly m. Section 4: MR8's
    exact law, the longest run of draws with at least three main hits over a track's own stretches of
    consecutive scored draws, both tails worked directly, and fair draws' mean longest run beside it.

Which of the project's own modules it uses
    evaluation.divisions   the exact one-draw chances of each game: main hits, the Powerball, the divisions
    research.work_pool     Workers, Task, PoolFatal: the four walks of MR1 and MR12 on the job's workers (imported
                           where used; the multiprocessing design, RAT-140, Part C)

What uses it
    reporting/measures.py, and the tests.
"""
from __future__ import annotations

import math
import time
from dataclasses import dataclass
from fractions import Fraction
from functools import cached_property

import numpy as np
from scipy.special import ndtri_exp

from evaluation import divisions

# The function a worker runs for one walk of MR1's or MR12's tails. Only the tests change it, to plant a fault.
WALK_TASK = ('reporting.fair_laws', 'walk')
# The three kinds of figure (see the header). They are the plain words a report prints beside a figure.
EXACT, BRACKET, BOUND = 'exact', 'bracket', 'bound'
# The least tail of a convolved law that is given as a figure. A convolved law is worked in ordinary (64-bit)
# arithmetic, whose least normal number is about 2.2e-308; a sum of positive terms that comes to 1e-290 or more
# is right to many digits, and anything smaller is reported only as "below 1e-290" (Z beyond 36): the code
# plan's limit, the reviewer's C02.
REPORTING_LIMIT = 1e-290
LOG_REPORTING_LIMIT = math.log(REPORTING_LIMIT)
# What "below the limit" is stated as. A tail that ordinary arithmetic gives as just under the limit may in truth
# lie just over it, by the rounding of the sums that made it (about one part in a million million at most). The
# bound that is kept is therefore the limit and one part in a million more: far more than that rounding, and
# far too little to show in "below 1e-290" (the reviewer's S2-C04).
REPORTING_ALLOWANCE = 1e-6
LOG_REPORTING_BOUND = LOG_REPORTING_LIMIT + math.log1p(REPORTING_ALLOWANCE)
# A tail of a half or more gives no sigma: Z_plus and Z_minus are nought there (R3 17.5.1).
LOG_HALF = math.log(0.5)
# How far the total of a convolved law may lie from 1 before the run refuses it (C02: no chance lost silently).
TOTAL_TOLERANCE = 1e-9
# The MR1 grid: this many steps to one bit (a step of 0.0001 bit), fixed by the benchmark of the code plan.
MR1_STEPS_PER_BIT = 10000
# The MR12 grid (RAT-105 section 3.2): coarser than MR1's, because MR12's totals are large (about 0.9 bit at every
# draw, against MR1's rare prizes). Fixed by P3-S1's benchmark so that the two ends of a Z differ by no more than
# about 0.05 at the real histories' lengths: a target, not a guarantee; a wider bracket is reported as it is.
MR12_STEPS_PER_BIT = 1000
# The rounding of one operation in 64-bit arithmetic, as a part of the result.
ROUNDING_UNIT = 2.0 ** -53
# The MR1 bounds are moved outward by this many times the worst rounding that n draws of sums can have gathered
# (each draw: one product and one sum for each division and for "no prize"), so that rounding can never put a
# bound on the wrong side of the true tail. The allowance is made from the request's own n alone.
OUTWARD_SAFETY = 4
# The first word of each kind of request (see the request functions below).
BINOMIAL_REQUEST, MAIN_REQUEST, SUM_REQUEST, EQUAL_SAY_REQUEST, RARITY_REQUEST = 'BINOMIAL', 'MAIN', 'SUM', 'EQ', 'MR1'
# The request of MR12 (phase 3, RAT-105 section 3): the bits of surprise of a track's main hits.
INFORMATION_REQUEST = 'MR12'
# The requests of MR8 (phase 3, RAT-105 section 4): the tails of a longest run, and fair draws' mean longest run
# over the same stretches. The second is answered with a float, the mean, not a Tails.
LONGEST_RUN_REQUEST, RUN_LUCK_REQUEST = 'MR8', 'MR8.LUCK'
# MR8's h (R3 v0.5, MR8; declared in advance): a draw is a success for a track when its ticket has at least this
# many main hits there. A different h would be a new test.
LONGEST_RUN_HITS = 3
# The mean longest run is summed over r = 1, 2, ... while the chance of a run of r or more can still exceed this:
# bounded by n times the success chance to the power r, where n is the request's own scored draws, so that the
# mean depends on the request alone. What is left out is far below a float's precision of the mean.
NEGLIGIBLE_RUN_CHANCE = 1e-17
# The request of MR5.FROZEN (phase 2, RAT-92 section 2.3): the total of the places, in a frozen ranking, of the
# numbers drawn.
PLACES_REQUEST = 'PLACES'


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
    (-4.5, -4.5, True) for 0.0111; below it only "below the limit" is known, stated with its allowance for
    rounding: (-math.inf, LOG_REPORTING_BOUND, False). Refuses (LawFault) a value that is not a number from 0 to
    1 (rounding aside).
    """
    if not 0.0 <= value <= 1.0 + TOTAL_TOLERANCE:
        raise LawFault(f'a tail came out as {value!r}, which is not a chance. The law was worked wrongly; '
                       f'report it.')
    if value < REPORTING_LIMIT:
        return -math.inf, LOG_REPORTING_BOUND, False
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

    @cached_property
    def main_at_least(self) -> tuple:
        """The exact chance at one draw of at least m main hits, for m = 0 to 7, for example Fraction(41971, 336226)
        for Powerball and 3 or more (0.1248297, R3 17.4.4). The first is 1."""
        return tuple(sum(self.main[hits:], Fraction(0)) for hits in range(len(self.main)))

    @cached_property
    def main_hit_bits(self) -> tuple:
        """MR12's weight of each count of main hits, -log2 of the chance of at least that many (R3 17.6, MR12):
        0.0 for no hit, then for Powerball about 0.28, 1.21, 3.00, 5.78, 9.69, 15.06 and 22.68 bits for 1 to 7."""
        return (0.0,) + tuple(-log_of(chance) / math.log(2.0) for chance in self.main_at_least[1:])

    @cached_property
    def expected_main_bits_a_draw(self) -> float:
        """Fair draws' expected MR12 bits a draw: 0.911756 for Powerball and 0.879151 for Oz Lotto (R3 17.6)."""
        return math.fsum(float(chance) * bits for chance, bits in zip(self.main, self.main_hit_bits))

    @cached_property
    def main_bits_spread(self) -> float:
        """The fair-draw standard deviation of one draw's MR12 bits: 1.138676 for Powerball, 1.143974 for Oz Lotto
        (R3 17.6)."""
        mean = self.expected_main_bits_a_draw
        return math.sqrt(math.fsum(float(chance) * (bits - mean) ** 2
                                   for chance, bits in zip(self.main, self.main_hit_bits)))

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


def places_request(barrel: int, drawn: int, draws: int, observed: int) -> tuple:
    """Ask for the tails of a total of `observed` places over `draws` draws, `drawn` numbers drawn at a draw from a
    barrel of `barrel` (MR5.FROZEN), for example places_request(35, 7, 291, 5000). The tails are answered with the
    favourable end first: a low total is favourable (the numbers drawn stood near the top)."""
    return PLACES_REQUEST, barrel, drawn, draws, observed


def places_one_draw(barrel: int, drawn: int) -> tuple:
    """The exact law of the total of the places of `drawn` numbers drawn from a barrel of `barrel`, the places a
    fair draw of `drawn` of 1 .. barrel: the chances of a total of drawn x (drawn + 1) / 2, the least, and every
    total after it. For example for 35 and 7 the totals run from 28 to 224, and luck's mean total is 126."""
    ways = [dict() for _ in range(drawn + 1)]
    ways[0][0] = 1
    for place in range(1, barrel + 1):
        for taken in range(drawn - 1, -1, -1):
            for total, count in list(ways[taken].items()):
                ways[taken + 1][total + place] = ways[taken + 1].get(total + place, 0) + count
    least = drawn * (drawn + 1) // 2
    choices = math.comb(barrel, drawn)
    return tuple(Fraction(ways[drawn].get(total, 0), choices) for total in range(least, max(ways[drawn]) + 1))


def rarity_request(draws: int, wins) -> tuple:
    """Ask for the tails of MR1 for a track that won division d `wins[d - 1]` times in `draws` draws, for example
    rarity_request(291, (0, 0, 0, 0, 0, 0, 1, 2, 5))."""
    return RARITY_REQUEST, draws, tuple(wins)


def information_request(draws: int, hit_counts) -> tuple:
    """Ask for the tails of MR12 for a track whose scored draws had exactly m main hits `hit_counts[m - 1]` times,
    for m = 1 to 7, in `draws` draws (the rest had none); for example information_request(291, (120, 90, 30, 8, 1,
    0, 0)). It is built from a track's counts of main hits by number of hits, as the track table keeps them."""
    return INFORMATION_REQUEST, draws, tuple(hit_counts)


def longest_run_request(stretches, longest: int) -> tuple:
    """Ask for the tails of MR8 for a track whose scored draws fall in stretches of consecutive draw numbers of
    these lengths, in draw order, and whose longest run of successes is `longest`; for example
    longest_run_request((291,), 4), or longest_run_request((120, 30, 141), 3) for a track with two gaps."""
    return LONGEST_RUN_REQUEST, tuple(stretches), longest


def run_luck_request(stretches) -> tuple:
    """Ask for fair draws' mean longest run over stretches of these lengths (MR8's "luck"), for example
    run_luck_request((291,)). The answer is a float."""
    return RUN_LUCK_REQUEST, tuple(stretches)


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
    """How long the MR1 arrays are: one more than the greatest upper total asked about, so that every total
    asked about has its own place in them. For example 61 for totals up to 60 grid steps."""
    return max(upper_totals) + 1


class RarityTails:
    """Both tails of a total of bits on the grid (MR1's, or MR12's), for one rounding of the weights, made one
    draw at a time.

    at_least[i] is the chance of a total of at least i grid steps and at_most[i] of at most i, for i from 0 to
    the array's length less one. Each tail is worked directly, as sums of positive terms: a small tail is never
    one minus a large one, and no chance beyond the array's end is ever needed. Every place is made only from the
    places at and below it, in the same order of operations whatever the array's length: so a figure depends
    only on the game, the grid, n and its own total, never on what else was asked with it (the reviewer's S2-C01).
    """

    def __init__(self, name: str, weights, chances, no_prize: float, length: int, measure: str = 'MR1') -> None:
        """name: which rounding this is, for the messages.  weights: each outcome's weight in whole grid steps (for
        MR1 each division's; for MR12 each count of main hits from 1 to 7).  chances, no_prize: the outcomes'
        chances and the chance of the outcome that weighs nothing (no prize; no main hit), as floats.
        length: the arrays' length (rarity_array_length).  measure: 'MR1' or 'MR12', for the messages."""
        self.name, self.weights, self.chances, self.no_prize = name, list(weights), list(chances), no_prize
        self.measure = measure
        self.at_least = np.zeros(length)
        self.at_least[0] = 1.0                  # before any draw the total is nought
        self.at_most = np.ones(length)
        self.draws = 0

    def advance(self) -> None:
        """Take in one more draw: with a prize of weight w, "at least i" needs "at least i - w" before it (which
        is certain for i up to w), and "at most i" needs "at most i - w" (which cannot be for i below w)."""
        length = len(self.at_least)
        at_least, at_most = self.at_least * self.no_prize, self.at_most * self.no_prize
        for weight, chance in zip(self.weights, self.chances):
            reach = min(weight, length)
            at_least[:reach] += chance
            if weight < length:
                at_least[weight:] += self.at_least[:length - weight] * chance
                at_most[weight:] += self.at_most[:length - weight] * chance
        self.at_least, self.at_most = at_least, at_most
        self.draws += 1

    def check(self) -> None:
        """Refuse (LawFault) tails that no longer hold all the chance between them (C02): "at most i" and "at
        least i + 1" must sum to 1 at every place, and "at least nought" must be 1."""
        gap = float(np.abs(self.at_most[:-1] + self.at_least[1:] - 1.0).max()) if len(self.at_least) > 1 else 0.0
        gap = max(gap, abs(float(self.at_least[0]) - 1.0))
        if gap > TOTAL_TOLERANCE:
            raise LawFault(f'the {self.measure} tails with weights rounded {self.name} miss 1 by {gap!r} after '
                           f'{self.draws} draws: chance was lost or made. No report is made from them; report this.')


def chance_of_counts(draws: int, counts, chances, nothing: Fraction) -> float:
    """The exact multinomial chance of one profile of outcomes, as the nearest float: outcome i happened
    counts[i] times in `draws` draws, and the outcome that weighs nothing at the others (the reviewer's C01).

    counts: how often each outcome happened.  chances: each outcome's exact chance a draw (the masses: for MR12 the
    chance of exactly m main hits, never of at least m).  nothing: the exact chance of the weightless outcome.
    It is worked in whole numbers and divided once, for example 0.2336... for one Division 9 win in 29 Powerball
    draws; a chance too small for a float is 0.0.
    """
    ways, left = 1, draws
    for count in counts:
        ways *= math.comb(left, count)
        left -= count
    top, bottom = ways * nothing.numerator ** left, nothing.denominator ** left
    for count, chance in zip(counts, chances):
        top, bottom = top * chance.numerator ** count, bottom * chance.denominator ** count
    return top / bottom


def chance_of_profile(draws: int, wins, laws: GameLaws) -> float:
    """The exact multinomial chance of one division profile, as the nearest float: division d won wins[d - 1]
    times in `draws` draws and no prize at the others (chance_of_counts, for MR1)."""
    return chance_of_counts(draws, wins, laws.division_chances, laws.no_prize)


def bracket_tails(up_low: float, up_high: float, lo_low: float, lo_high: float, measure: str = 'MR1') -> Tails:
    """The BRACKET Tails of four bounds of chances. A lower bound below the reporting limit is given as nought
    and an upper bound below it as the reporting bound: neither is ever a figure. measure: 'MR1' or 'MR12', for
    the message. Refuses (LawFault) bounds out of order."""
    if not (0.0 <= up_low <= up_high and 0.0 <= lo_low <= lo_high):
        raise LawFault(f'the {measure} bounds are out of order (P_up {up_low!r} to {up_high!r}, P_lo {lo_low!r} to '
                       f'{lo_high!r}). The bracket was worked wrongly; report it.')

    def log_low(value: float) -> float:
        """The logarithm of a lower bound: nought below the reporting limit."""
        return math.log(value) if value >= REPORTING_LIMIT else -math.inf

    def log_high(value: float) -> float:
        """The logarithm of an upper bound: the reporting bound below the limit; never above 1."""
        return min(math.log(value), 0.0) if value >= REPORTING_LIMIT else LOG_REPORTING_BOUND

    return Tails(log_low(up_low), log_high(up_high), log_low(lo_low), log_high(lo_high), BRACKET)


def answer_bit_totals(game_id: str, measure: str, requests, chances, weight_chances, nothing: Fraction,
                      steps_per_bit: int, answers: dict, workers=None, timing: dict | None = None) -> None:
    """Answer every request for the tails of a total of bits, MR1's or MR12's (A5.3, with the reviewer's C01 and
    C02; RAT-105 section 3.2), walking n upward once.

    game_id, measure: for the messages, for example 'POWERBALL' and 'MR12'.  requests: tuples (kind, n, counts),
    counts[i] being how often outcome i happened in the n draws.  chances: each outcome's exact chance a draw, the
    MASSES (MR1: each division's; MR12: exactly m main hits, m = 1 to 7).  weight_chances: the exact chances its
    weights are made from, -log2 of each (MR1: the same; MR12: AT LEAST m main hits).  nothing: the exact chance
    of the outcome that weighs nothing (no prize; no main hit).  steps_per_bit: the grid.  answers: the dict the
    answers are put in, {request: Tails}.  workers: the job's Workers, or None (everything in this process).
    timing: None, or a dict from new_walk_timing to which each walk's time is added.
    A track with only the weightless outcome needs no grid: its P_up is 1 and its P_lo the chance of that outcome
    at all n draws, both exact. For the others the tails of the total are worked twice on the grid, with every
    weight rounded down (L) and rounded up (U), and the observed total lies between l_obs and u_obs by the same
    roundings. Then
        P(L >= u_obs) <= P_up <= P(U >= l_obs)    and    P(U <= l_obs) <= P_lo <= P(L <= u_obs),
    and when l_obs < u_obs the track's own profile, which is in both true tails and in neither lower bound, has
    its exact chance (from the masses) added to both lower bounds. The bounds are then moved outward by more than
    the rounding that n draws of sums can have gathered: an allowance made from the request's own n alone. So the
    answer to a request is the same, to the last bit, whatever else is asked with it. Refuses (LawFault) a profile
    that cannot be, tails that have lost chance, or a total outside the array.
    The work is in three steps (the multiprocessing design, RAT-140, Part C): prepare_bit_totals (here), walk (the
    two roundings' tails, each on a worker or here) and finish_bit_totals (here, in today's order).
    """
    plan = prepare_bit_totals(game_id, measure, requests, chances, weight_chances, nothing, steps_per_bit, answers)
    if plan is not None:
        finish_bit_totals(plan, run_walks(game_id, [plan], workers, timing)[0], answers)


def prepare_bit_totals(game_id: str, measure: str, requests, chances, weight_chances, nothing: Fraction,
                       steps_per_bit: int, answers: dict) -> dict | None:
    """The first step of answer_bit_totals, in the job: check every request, answer at once those with only the
    weightless outcome, and work out what each walk needs: the rounded weights, each request's lower and upper
    place, the arrays' common length, and the (n, place) points each rounding must give. Returns None when no
    walk is needed, else the plan {'measure': ..., 'by_draws': ..., 'observed': ..., 'length': ..., 'walks':
    (the walk arguments of the rounding down, and of the rounding up), ...}. Refuses (LawFault) as before."""
    count_of_outcomes = len(chances)
    by_draws = {}
    for request in requests:
        draws, counts = (request[1], request[2]) if len(request) == 3 else (None, ())
        if (type(draws) is not int or draws < 1 or len(counts) != count_of_outcomes
                or any(type(count) is not int or count < 0 for count in counts) or sum(counts) > draws):
            raise LawFault(f'{game_id}: {measure} was asked for {counts!r} in {draws!r} draws, which cannot be.')
        if any(counts):
            by_draws.setdefault(draws, []).append(request)
        else:
            answers[request] = exact_tails(0.0, draws * log_of(nothing))
    if not by_draws:
        return None
    rounded = [whole_bits_bounds(chance, steps_per_bit) for chance in weight_chances]
    down, up = [pair[0] for pair in rounded], [pair[1] for pair in rounded]
    observed = {request: (sum(weight * count for weight, count in zip(down, request[2])),
                          sum(weight * count for weight, count in zip(up, request[2])))
                for found in by_draws.values() for request in found}
    length = rarity_array_length(upper for _, upper in observed.values())
    floats, nothing_float = [float(chance) for chance in chances], float(nothing)
    last, checks = max(by_draws), sorted(by_draws)
    low_points = sorted({(draws, observed[request][1]) for draws, found in by_draws.items() for request in found
                         if 0 <= observed[request][1] < length})
    high_points = sorted({(draws, observed[request][0]) for draws, found in by_draws.items() for request in found
                          if 0 <= observed[request][0] < length})
    return {'game_id': game_id, 'measure': measure, 'by_draws': by_draws, 'observed': observed, 'length': length,
            'chances': chances, 'nothing': nothing, 'count_of_outcomes': count_of_outcomes,
            'walks': ((measure, 'down', down, floats, nothing_float, length, last, checks, low_points),
                      (measure, 'up', up, floats, nothing_float, length, last, checks, high_points))}


def walk(measure: str, name: str, weights, chances, no_prize: float, length: int, last: int, checks, points) -> dict:
    """The second step, in a worker (or the job at one worker): one rounding's RarityTails, advanced through
    n = 1 .. last, checked at each n of `checks` (as today), its two tails read at each (n, place) of `points`.

    Returns {'measure': 'MR1', 'name': 'down', 'seconds': 1.9, 'points': [(n, place, at_least, at_most), ...]},
    or, if a check fails, the same with the points read before n (the requests of earlier n are answered before
    the fault is raised, as in one process) and 'fault': the LawFault's text, 'fault_at': n. seconds: the walk's
    time here (perf_counter); never part of a report. Anything else raised is not caught.
    """
    started = time.perf_counter()
    tails = RarityTails(name, weights, chances, no_prize, length, measure)
    checking, wanted, values = set(checks), {}, []
    for draws, place in points:
        wanted.setdefault(draws, []).append(place)
    for draws in range(1, last + 1):
        tails.advance()
        if draws not in checking:
            continue
        try:
            tails.check()
        except LawFault as fault:
            return {'measure': measure, 'name': name, 'seconds': time.perf_counter() - started, 'points': values,
                    'fault': str(fault), 'fault_at': draws}
        for place in wanted.get(draws, ()):
            values.append((draws, place, float(tails.at_least[place]), float(tails.at_most[place])))
    return {'measure': measure, 'name': name, 'seconds': time.perf_counter() - started, 'points': values}


def new_walk_timing() -> dict:
    """The time of a run's fair-law walks, filled by run_walks: the walks received, their seconds summed where they
    ran, and the longest with its name, for example {'walks': 4, 'seconds': 52.0, 'longest': 21.3,
    'longest_walk': 'MR1 up'}. A walk handed out and never received (after a failure or a stop) is not counted."""
    return {'walks': 0, 'seconds': 0.0, 'longest': 0.0, 'longest_walk': None}


def run_walks(game_id: str, plans, workers, timing: dict | None) -> list:
    """The walks of the plans given (None for a plan that is not there), on the workers, in order; returns, for
    each plan, (the rounding down's reply, the rounding up's), each checked (walk_reply), or None for a plan that is
    not there. workers: the job's Workers, or None (everything in this process)."""
    from research.work_pool import Task, Workers
    workers = workers if workers is not None else Workers(1)
    specs = [spec for plan in plans if plan is not None for spec in plan['walks']]
    replies = []
    for task, reply in workers.run((Task(*WALK_TASK, spec, f'{spec[0]} {spec[1]}') for spec in specs),
                                   f'{game_id} fair-law walks', exact_total=len(specs)):
        checked = walk_reply(reply, task.args)
        replies.append(checked)
        if timing is not None:
            timing['walks'] += 1
            timing['seconds'] += checked['seconds']
            if checked['seconds'] > timing['longest'] or timing['longest_walk'] is None:
                timing['longest'], timing['longest_walk'] = checked['seconds'], f'{task.args[0]} {task.args[1]}'
    results, at = [], 0
    for plan in plans:
        if plan is None:
            results.append(None)
            continue
        results.append((replies[at], replies[at + 1]))
        at += 2
    return results


def walk_reply(reply, spec) -> dict:
    """Check a walk's reply against the walk asked for: the task ran; the same measure and rounding; a proper time;
    either a LawFault described with the n it happened at (one of the n checked) or none; and exactly the points
    asked for (for a fault, those before its n), each with two finite float tails from 0 to 1 + TOTAL_TOLERANCE (the
    rounding allowed a probability; nought, a tail that underflowed, is a tail). Types are checked before values are
    compared. A tail is never changed here. Returns the reply's value; anything else is a failure of the workers
    (PoolFatal)."""
    from research.work_pool import PoolFatal
    measure, name, *_, checks, points = spec
    if not reply.ok:
        raise PoolFatal(f'a fair-law walk ({measure} {name}) could not run ({reply.error_type}: {reply.error_text}).')
    value = reply.value
    seconds = value.get('seconds') if type(value) is dict else None
    if (type(value) is not dict or any(type(key) is not str for key in value) or type(value.get('measure')) is not str
            or type(value.get('name')) is not str or value['measure'] != measure or value['name'] != name
            or type(seconds) is not float or not math.isfinite(seconds) or seconds < 0):
        raise PoolFatal(f'the reply of a fair-law walk ({measure} {name}) is not well formed.')
    wanted = list(points)
    if set(value) == {'measure', 'name', 'seconds', 'points', 'fault', 'fault_at'}:
        if type(value['fault']) is not str or type(value['fault_at']) is not int or value['fault_at'] not in checks:
            raise PoolFatal(f'the fault reported by a fair-law walk ({measure} {name}) is not well formed.')
        wanted = [point for point in wanted if point[0] < value['fault_at']]
    elif set(value) != {'measure', 'name', 'seconds', 'points'}:
        raise PoolFatal(f'the reply of a fair-law walk ({measure} {name}) is not well formed.')
    found = value['points']
    if (type(found) is not list
            or any(type(item) is not tuple or len(item) != 4 or type(item[0]) is not int or type(item[1]) is not int
                   or type(item[2]) is not float or type(item[3]) is not float for item in found)
            or [(item[0], item[1]) for item in found] != wanted):
        raise PoolFatal(f'the reply of a fair-law walk ({measure} {name}) does not give the points asked for.')
    if not all(math.isfinite(tail) and 0.0 <= tail <= 1.0 + TOTAL_TOLERANCE for item in found for tail in item[2:]):
        raise PoolFatal(f'a fair-law walk ({measure} {name}) gave a tail that is not a probability.')
    return value


def finish_bit_totals(plan: dict, walks: tuple, answers: dict) -> None:
    """The last step, in the job, in today's order: at each n asked about, the rounding down's fault, then the
    rounding up's, then each request (a total outside the array; the own profile's chance; the outward bounds; the
    bracket). Refuses (LawFault) as answer_bit_totals did, at the same place."""
    low, high = walks
    low_points = {(item[0], item[1]): item[2:] for item in low['points']}
    high_points = {(item[0], item[1]): item[2:] for item in high['points']}
    game_id, measure, length = plan['game_id'], plan['measure'], plan['length']
    for draws in sorted(plan['by_draws']):
        for result in (low, high):
            if result.get('fault_at') == draws:
                raise LawFault(result['fault'])
        outward = OUTWARD_SAFETY * (draws * (plan['count_of_outcomes'] + 2) + 1) * ROUNDING_UNIT
        for request in plan['by_draws'][draws]:
            lower, upper = plan['observed'][request]
            if not 0 <= lower <= upper < length:
                raise LawFault(f'{game_id}: an {measure} total ({lower}, {upper}) lies outside the array of '
                               f'{length}. Report this.')
            own = chance_of_counts(draws, request[2], plan['chances'], plan['nothing']) if lower < upper else 0.0
            low_at_least, low_at_most = low_points[(draws, upper)]
            high_at_least, high_at_most = high_points[(draws, lower)]
            answers[request] = bracket_tails(
                up_low=(low_at_least + own) * (1.0 - outward),
                up_high=min(high_at_least * (1.0 + outward), 1.0),
                lo_low=(high_at_most + own) * (1.0 - outward),
                lo_high=min(low_at_most * (1.0 + outward), 1.0), measure=measure)


def answer_rarity(laws: GameLaws, requests, steps_per_bit: int, answers: dict) -> None:
    """Answer every MR1 request (answer_bit_totals, with each division's chance as both its mass and its weight's
    chance, and no prize as the weightless outcome). Refuses (LawFault) as answer_bit_totals does."""
    answer_bit_totals(laws.game_id, 'MR1', requests, *rarity_arguments(laws), steps_per_bit, answers)


def rarity_arguments(laws: GameLaws) -> tuple:
    """MR1's outcomes' chances, its weights' chances and its weightless outcome's chance."""
    return laws.division_chances, laws.division_chances, laws.no_prize


def information_arguments(laws: GameLaws) -> tuple:
    """MR12's outcomes' chances (exactly 1 to 7 main hits), its weights' chances (at least 1 to 7) and its
    weightless outcome's chance (no main hit)."""
    return laws.main[1:], laws.main_at_least[1:], laws.main[0]


def answer_information(laws: GameLaws, requests, steps_per_bit: int, answers: dict) -> None:
    """Answer every MR12 request (RAT-105 section 3.2): answer_bit_totals with the masses of exactly 1 to 7 main
    hits as the outcomes' chances, the chances of at least 1 to 7 main hits as their weights' chances, and no main
    hit as the weightless outcome. Refuses (LawFault) as answer_bit_totals does."""
    answer_bit_totals(laws.game_id, 'MR12', requests, *information_arguments(laws), steps_per_bit, answers)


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


def answer_places(laws: GameLaws, requests, answers: dict) -> None:
    """Answer every MR5.FROZEN request, walking n upward once for each barrel and keeping no law. Each Tails has
    the favourable end as its P_up: P_up = P(total <= observed), P_lo = P(total >= observed); both include the
    observed total. A tail below the reporting limit is a bound, as for MR7.MAIN (A5.2; the reviewer's P2-D02).

    Refuses (LawFault) a total that cannot be, and a law that has lost chance.
    """
    by_barrel = {}
    for request in requests:
        _, barrel, drawn, draws, observed = request if len(request) == 5 else (None,) * 5
        least = drawn * (drawn + 1) // 2 if type(drawn) is int else None
        if (type(barrel) is not int or type(drawn) is not int or not 1 <= drawn < barrel or type(draws) is not int
                or draws < 1 or type(observed) is not int
                or not draws * least <= observed <= draws * (least + drawn * (barrel - drawn))):
            raise LawFault(f'{laws.game_id}: {request!r} asks for a total of places that cannot be.')
        by_barrel.setdefault((barrel, drawn), {}).setdefault(draws, []).append(request)
    for (barrel, drawn), by_draws in by_barrel.items():
        law = TotalLaw(f'the places of {drawn} numbers of {barrel}', places_one_draw(barrel, drawn))
        least = drawn * (drawn + 1) // 2
        for draws in range(1, max(by_draws) + 1):
            law.advance()
            if draws not in by_draws:
                continue
            at_least, at_most = law.tails()
            for request in by_draws[draws]:
                place = request[4] - draws * least
                answers[request] = tails_of_values(float(at_most[place]), float(at_least[place]))


class RunTables:
    """For one success chance a draw, the chance that a run of r successes is, and is not, reached within L
    consecutive draws, for r = 1 .. most_run and L = 0 .. most_draws: the tables MR8's tails and mean are made
    from (R3 v0.5, MR8: the dynamic programme over run lengths 0 .. r - 1, the mass that reaches r absorbed).

    reached[r][L] and not_reached[r][L] are each worked directly, as sums of positive terms: neither is ever one
    less the other, so a tiny tail keeps its digits. Each place depends only on r, L and the chance, never on how
    far the tables run, so an answer never depends on what else was asked with it.
    """

    def __init__(self, chance: float, most_run: int, most_draws: int, measure: str = 'MR8') -> None:
        """chance: the success chance a draw, for example 0.1248297 for Powerball.  most_run, most_draws: how far
        the tables run.  measure: for the messages. Refuses (LawFault) tables that have lost or made chance."""
        self.reached, self.not_reached = {}, {}
        for run in range(1, most_run + 1):
            lengths = np.zeros(run)             # the chance of each current run length 0 .. run - 1, not yet reached
            lengths[0] = 1.0
            reached, not_reached = [0.0], [1.0]
            absorbed = 0.0
            for _ in range(most_draws):
                absorbed += chance * lengths[-1]
                after = np.empty(run)
                after[0] = (1.0 - chance) * lengths.sum()
                after[1:] = chance * lengths[:-1]
                lengths = after
                reached.append(absorbed)
                not_reached.append(float(lengths.sum()))
            gap = max(abs(a + b - 1.0) for a, b in zip(reached, not_reached))
            if gap > TOTAL_TOLERANCE:
                raise LawFault(f'the {measure} tables for a run of {run} miss 1 by {gap!r}: chance was lost or made. '
                               f'No report is made from them; report this.')
            self.reached[run], self.not_reached[run] = reached, not_reached


def runs_needed_for_mean(chance: float, draws: int) -> int:
    """How many terms of the mean longest run are summed for `draws` scored draws: the least r at which draws x
    chance ** r falls below NEGLIGIBLE_RUN_CHANCE (a bound of the chance of a run of r or more), at least 1. For
    example 23 for 600 Powerball draws."""
    run = 1
    while draws * chance ** run >= NEGLIGIBLE_RUN_CHANCE:
        run += 1
    return run


def longest_run_tails(tables: RunTables, stretches, longest: int) -> tuple:
    """(P_up, P_lo) of a longest run over stretches of these lengths: P_up the chance of a longest run of at least
    `longest`, the sum over the stretches of "no run of that length before this stretch, and one within it"; P_lo
    the chance of a longest run of at most `longest`, the product over the stretches of "no run of one more".
    Both are sums and products of positive terms. A longest run of 0 has P_up = 1."""
    at_least = 1.0
    if longest > 0:
        at_least, before = 0.0, 1.0
        for length in stretches:
            at_least += before * tables.reached[longest][length]
            before *= tables.not_reached[longest][length]
    at_most = 1.0
    for length in stretches:
        at_most *= tables.not_reached[longest + 1][length]
    return at_least, at_most


def answer_longest_runs(laws: GameLaws, requests, answers: dict) -> None:
    """Answer every MR8 request and every request for its mean (RAT-105 section 4), from one set of tables.

    laws: the game's chances; the success chance is that of at least LONGEST_RUN_HITS main hits.
    requests: longest_run_request and run_luck_request tuples.  answers: the dict the answers are put in: a Tails
    for a longest run (EXACT, or BOUND below the reporting limit), a float for a mean, for example 2.64 for one
    stretch of 450 Powerball draws (the sum over r of the chance of a longest run of at least r).
    Refuses (LawFault) stretches that cannot be (none, or a length that is not a whole number of at least 1), a
    longest run longer than the longest stretch, and tables that have lost chance.
    """
    if not requests:
        return
    chance = float(laws.main_at_least[LONGEST_RUN_HITS])
    most_run, most_draws = 1, 1
    for request in requests:
        stretches = request[1] if len(request) >= 2 else None
        longest = request[2] if request[0] == LONGEST_RUN_REQUEST and len(request) == 3 else 0
        if (not isinstance(stretches, tuple) or not stretches or len(request) != (3 if request[0] == LONGEST_RUN_REQUEST
                                                                                  else 2)
                or any(type(length) is not int or length < 1 for length in stretches)
                or type(longest) is not int or not 0 <= longest <= max(stretches)):
            raise LawFault(f'{laws.game_id}: {request!r} asks for a longest run that cannot be.')
        most_draws = max(most_draws, max(stretches))
        most_run = max(most_run, longest + 1, runs_needed_for_mean(chance, sum(stretches))
                       if request[0] == RUN_LUCK_REQUEST else 1)
    tables = RunTables(chance, most_run, most_draws)
    for request in requests:
        if request[0] == LONGEST_RUN_REQUEST:
            answers[request] = tails_of_values(*longest_run_tails(tables, request[1], request[2]))
        else:
            stretches = request[1]
            answers[request] = math.fsum(longest_run_tails(tables, stretches, run)[0]
                                         for run in range(1, runs_needed_for_mean(chance, sum(stretches)))
                                         if run <= max(stretches))


def answer(laws: GameLaws, requests, steps_per_bit: int = MR1_STEPS_PER_BIT,
           information_steps_per_bit: int = MR12_STEPS_PER_BIT, workers=None, timing: dict | None = None) -> dict:
    """Answer everything a run asks of a game's fair-draw laws, each law walked upward in n once.

    laws: the game's chances (laws_of_game).  requests: any number of the request tuples above, for all the
    draws and tracks of the run; a request made twice is answered once.  steps_per_bit: the MR1 grid.
    information_steps_per_bit: the MR12 grid.  workers: the job's Workers, or None (everything in this process):
    the four walks of MR1 and MR12 (two roundings each) run on them.  timing: None, or a dict from new_walk_timing.
    Returns {request: Tails}, for example {('MAIN', 291, 420): Tails(...), ...}, and for a request for MR8's mean
    the mean, a float. No law is kept afterwards.
    Refuses (LawFault) a request it does not know or that cannot be, and a law that has lost chance.
    """
    sorted_out = {BINOMIAL_REQUEST: [], MAIN_REQUEST: [], SUM_REQUEST: [], EQUAL_SAY_REQUEST: [], RARITY_REQUEST: [],
                  INFORMATION_REQUEST: [], LONGEST_RUN_REQUEST: [], RUN_LUCK_REQUEST: [], PLACES_REQUEST: []}
    for request in set(requests):
        if not isinstance(request, tuple) or not request or request[0] not in sorted_out:
            raise LawFault(f'{laws.game_id}: {request!r} is not a request this file knows. Use the request '
                           f'functions of reporting/fair_laws.py.')
        sorted_out[request[0]].append(request)
    answers = {}
    answer_binomials(laws, sorted_out[BINOMIAL_REQUEST], answers)
    answer_totals(laws, sorted_out[MAIN_REQUEST] + sorted_out[SUM_REQUEST] + sorted_out[EQUAL_SAY_REQUEST], answers)
    # MR1 and MR12: both prepared, their four walks run together, then each finished in today's order. A fault in
    # preparing MR12 is kept until MR1 is finished, so that MR1's faults come first, as they did.
    rarity = prepare_bit_totals(laws.game_id, 'MR1', sorted_out[RARITY_REQUEST], *rarity_arguments(laws),
                                steps_per_bit, answers)
    kept = None
    try:
        information = prepare_bit_totals(laws.game_id, 'MR12', sorted_out[INFORMATION_REQUEST],
                                         *information_arguments(laws), information_steps_per_bit, answers)
    except LawFault as fault:
        information, kept = None, fault
    walked = run_walks(laws.game_id, [rarity, information], workers, timing)
    if rarity is not None:
        finish_bit_totals(rarity, walked[0], answers)
    if kept is not None:
        raise kept
    if information is not None:
        finish_bit_totals(information, walked[1], answers)
    answer_longest_runs(laws, sorted_out[LONGEST_RUN_REQUEST] + sorted_out[RUN_LUCK_REQUEST], answers)
    answer_places(laws, sorted_out[PLACES_REQUEST], answers)
    return answers
