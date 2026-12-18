# The "sea": all of a rule's probability maps overlaid, showing at every point only the leading number and how
# strongly it leads. A picture and a few figures for the owner's question of 18 December 2026 ("is it flat?").
# It uses prover_map_evolution.py (same folder) for the coordinates, hills and weights, each draw added once.
# Reads ONE accepted results file given on the command line (the owner's copy; never committed), main numbers
# only, the latest ten draws left unread. SUGGESTIVE only; a description of maps, not a forecast.
# Run: python -I -B sea_picture.py <OZLOTTO_results_master.csv> [n_numbers] [holdout]   (writes sea_picture.png)
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib
matplotlib.use('Agg')
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

import prover_map_evolution as pm

BLUES = ['#ffffff', '#cce3fd', '#9dc8f7', '#6aabf1', '#338ced', '#2370cd', '#1757ac', '#0e3d7e']
INK, INK2 = '#191919', '#666666'


def sea(draws, n, rule):
    pm.RULE = rule
    pm.build_grid(pm.RING + pm.CAP + 1 if rule == 'history' else pm.RING + n)
    pos = pm.positions(draws, n)
    sums, cnt, seen = np.zeros((n, pm.G)), np.zeros(n), np.zeros(n)
    for t, d in enumerate(draws):
        for j in d:
            if j in pos[t]:
                sums[j - 1] += pm.hill(pos[t][j])
                cnt[j - 1] += 1
            seen[j - 1] += 1
    maps = (sums + pm.ALPHA * pm.BASE) / (cnt[:, None] + pm.ALPHA)
    w = (1 - pm.LAMBDA) / n + pm.LAMBDA * (seen + 1) / (pm.K * len(draws) + n)
    s = w[:, None] * maps
    total = s.sum(0)
    return {'share': s.max(0) / total, 'leader': s.argmax(0) + 1, 'weight': total / total.sum(),
            'cell': pm.CELL.copy(), 'gx': pm.GX.copy(), 'gy': pm.GY.copy(), 'rad': pm.RAD, 'flat': float(w.max())}


def figures(name, d, n):
    share, weight = d['share'], d['weight']
    flat = 1.0 / n
    print(f'{name}')
    print(f'   a perfectly flat sea would give every number {100 * flat:.1f} per cent at every point')
    print(f'   area where the leader holds under {200 * flat:.1f} per cent (in effect flat): '
          f'{100 * (share < 2 * flat).mean():.0f} per cent of the half-disk')
    print(f'   area where the leader holds over half: {100 * (share > 0.5).mean():.1f} per cent of the half-disk')
    print(f'   highest point of the sea: the leader holds {100 * share.max():.0f} per cent')
    print(f'   numbers that lead somewhere with at least {200 * flat:.1f} per cent: '
          f'{len(set(d["leader"][share >= 2 * flat]))} of {n}')
    print(f'   where the points themselves fall (weighted by all maps together), the leader holds '
          f'{100 * float((share * weight).sum()):.0f} per cent on average')


def panel(ax, d, title, caption, vmax):
    grid = np.full(d['cell'].shape, np.nan)
    inside = d['cell'] >= 0
    grid[inside] = d['share'][d['cell'][inside]]
    cmap = LinearSegmentedColormap.from_list('seq_blue', BLUES)
    cmap.set_bad('#ffffff')
    rad = d['rad']
    im = ax.imshow(grid, origin='lower', extent=[-rad, rad, 0, rad], cmap=cmap, vmin=0, vmax=vmax,
                   interpolation='nearest')
    arc = np.linspace(0, np.pi, 200)
    ax.plot(rad * np.cos(arc), rad * np.sin(arc), color='#c8c8c8', lw=0.8)
    ax.plot([-rad, rad], [0, 0], color='#c8c8c8', lw=0.8)
    chosen = []
    for g in np.argsort(-d['share']):
        if d['share'][g] < 0.30 or len(chosen) >= 16:
            break
        x, y = d['gx'][g], d['gy'][g]
        if all((x - a) ** 2 + (y - b) ** 2 >= 49 for a, b in chosen):
            chosen.append((x, y))
            ax.text(x, y, str(int(d['leader'][g])), fontsize=8, color=INK, ha='center', va='center',
                    path_effects=[pe.withStroke(linewidth=2.2, foreground='#ffffff')])
    ax.set_title(title, fontsize=12, color=INK, loc='left', pad=8)
    ax.text(0, -0.10 * rad, caption, fontsize=8.5, color=INK2, ha='center', va='top')
    ax.set_aspect('equal')
    ax.set_xlim(-rad - 3, rad + 3)
    ax.set_ylim(-0.02 * rad, rad + 2)
    ax.axis('off')
    return im


def main():
    path = sys.argv[1]
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 47
    holdout = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    with open(path, newline='') as handle:
        rows = list(csv.DictReader(handle))
    rows = rows[:len(rows) - holdout]
    draws = [[int(r[f'Drawn_{i}']) for i in range(1, pm.K + 1)] for r in rows]
    span = f'{rows[0]["Draw_Number"]} to {rows[-1]["Draw_Number"]}'
    print(f'Draws read: {span} ({len(draws)}); the latest {holdout} on file left unread. Each draw added once.')
    print(f'A hill is a round two-dimensional bell (Gaussian), width {pm.SIGMA} grid units, total volume 1.')
    order, hist = sea(draws, n, 'order'), sea(draws, n, 'history')
    figures('DRAWN-ORDER rule', order, n)
    figures('HISTORY rule', hist, n)
    vmax = max(order['share'].max(), hist['share'].max())
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.6), dpi=150)
    fig.patch.set_facecolor('#ffffff')
    fig.subplots_adjust(left=0.02, right=0.98, top=0.86, bottom=0.27, wspace=0.06)
    im = panel(axes[0], order, 'Drawn-order rule',
               'out from centre: gap to the next number drawn;  round the arc (right to left): gap to its partner',
               vmax)
    panel(axes[1], hist, 'History-based rule',
          'out from centre: its previous wait;  round the arc (right to left): draws since it last appeared', vmax)
    fig.suptitle(f'The sea: how strongly one number leads at each point (Oz Lotto main numbers, draws {span})',
                 fontsize=13, color=INK, x=0.02, ha='left', y=0.97)
    bar = fig.colorbar(im, cax=fig.add_axes([0.2, 0.135, 0.6, 0.028]), orientation='horizontal')
    bar.set_label('Share of the evidence held by the leading number at that point  '
                  f'(a flat sea is {100 / n:.1f} per cent everywhere)', fontsize=9, color=INK2)
    bar.ax.tick_params(labelsize=8, colors=INK2)
    bar.outline.set_visible(False)
    bar.set_ticks([0, 0.2, 0.4, 0.6, 0.8], labels=['0', '20%', '40%', '60%', '80%'])
    fig.text(0.02, 0.012, 'Labels: the leading number at the strongest places. White: no number favoured. '
             'Suggestive only; a description of the maps, not a forecast.', fontsize=8.5, color=INK2)
    out = Path(__file__).with_name('sea_picture.png')
    fig.savefig(out, facecolor='#ffffff')
    print(f'Wrote {out.name}')


if __name__ == '__main__':
    main()
