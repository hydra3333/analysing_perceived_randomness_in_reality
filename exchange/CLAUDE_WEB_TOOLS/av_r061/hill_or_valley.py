"""R-061: does a hill bend a path differently from a valley of the same shape? No draws at all: one round mark and passing balls.

The surface is height h = A exp(-r^2 / 2). A ball held to it, with gravity G, moves in plan by  a = -grad h (G + v'Hv) / (1 + |grad h|^2).
With G = 0 it goes as straight as the surface lets it (a geodesic of the surface, which is a Riemannian manifold).  python3 -B hill_or_valley.py"""
import numpy as np


def path(height: float, gravity: float, start, speed, seconds: float = 6., ticks: int = 6000) -> np.ndarray:
    """The places passed, seen from above."""
    def pull(at, v):
        h = height * np.exp(-.5 * at @ at)
        slope, bend = -h * at, h * (np.outer(at, at) - np.eye(2))
        return -slope * (gravity + v @ bend @ v) / (1 + slope @ slope)
    at, v, tick, kept = np.array(start, float), np.array(speed, float), seconds / ticks, []
    for _ in range(ticks + 1):
        kept.append(at.copy())
        a1 = pull(at, v)
        a2 = pull(at + tick / 2 * v, v + tick / 2 * a1)
        a3 = pull(at + tick / 2 * v + tick ** 2 / 4 * a1, v + tick / 2 * a2)
        a4 = pull(at + tick * v + tick ** 2 / 2 * a2, v + tick * a3)
        at, v = at + tick * v + tick ** 2 / 6 * (a1 + a2 + a3), v + tick / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
    return np.array(kept)


if __name__ == '__main__':
    print('A ball passes a round mark at 0.7 to one side, from 3 to the left, speed 1. Its place to the side after 6 (0.700 is straight on)')
    for size in (.2, .5):
        for gravity in (0, 1):
            ends = [path(sign * size, gravity, (-3, .7), (1, 0))[-1] for sign in (1, -1)]
            print(f'  mark {size} high or deep, {"gravity" if gravity else "no gravity: curved surface alone"}: '
                  f'hill {ends[0][1]:.3f}, valley {ends[1][1]:.3f}')
    print('COUNTS, if every number is equally likely: the usual spread of how often each has come')
    for what, draws, chance in (('Powerball mains', 453, 7 / 35), ('Oz Lotto mains', 240, 7 / 47), ('the Powerball itself', 453, 1 / 20)):
        mean, spread = draws * chance, (draws * chance * (1 - chance)) ** .5
        print(f'  {what}, {draws} draws: {mean:.1f} each, give or take {spread:.1f}, or {100 * spread / mean:.0f}%')
