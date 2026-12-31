"""R-062 (PCF): the reviewer's two pencil examples against the short way of judging luck (joint turn 19, section 2), worked out in full.

Every way that the coins can fall is gone through; no chance and no draw is used. The SHORT WAY freezes the calls that were made and asks
what they would do on fresh coins. TRUTH is what the rules do when they may answer to what has gone before.
Run:   python3 -B short_way_counterexamples.py"""
from fractions import Fraction
from itertools import product

HEADS, TAILS = 1, 0


def best_of_two() -> None:
    """Three tosses. Two rules call heads twice; if just one of those calls came true they part at the third, else both call heads."""
    def calls(seen: tuple) -> tuple:
        return (HEADS, HEADS, HEADS), (HEADS, HEADS, TAILS if sum(seen) == 1 else HEADS)

    def best(sheets: tuple, coins: tuple) -> int:
        return max(sum(call == coin for call, coin in zip(sheet, coins)) for sheet in sheets)
    ways = list(product((HEADS, TAILS), repeat=3))
    truth = Fraction(sum(best(calls(one[:2]), one) >= 2 for one in ways), len(ways))
    short = sum(Fraction(sum(best(calls(one[:2]), fresh) >= 2 for fresh in ways), len(ways)) for one in ways) / len(ways)
    print(f'1. The best of two rules has 2 or more right in 3: truth {truth}, the short way {short} on average')


def one_less_another(mark: Fraction = Fraction(5, 100)) -> None:
    """Eight tosses, A calls heads and B tails; after five heads out of five, B copies A. The figure is A's right calls less B's."""
    ways = list(product((HEADS, TAILS), repeat=8))
    flagged = 0
    for one in ways:
        apart = 5 if sum(one[:5]) == 5 else 8                       # tosses on which A and B call differently
        lead = sum(1 if coin == HEADS else -1 for coin in one[:apart])
        fresh = [sum(1 if coin == HEADS else -1 for coin in other) for other in product((HEADS, TAILS), repeat=apart)]
        flagged += Fraction(sum(each >= lead for each in fresh), len(fresh)) <= mark
    print(f'2. A less B is called a {mark} event or rarer: truth {Fraction(flagged, len(ways))} = {flagged / len(ways):.4f}; '
          f'a fair test allows {float(mark):.4f} at most')


if __name__ == '__main__':
    best_of_two()
    one_less_another()
