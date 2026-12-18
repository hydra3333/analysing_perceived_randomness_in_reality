"""MORPHED_SPACETIME_GEOMETRY_PROBABILITY_MAPS: 4 invented draws.
Purpose: geometry/assignment/display demonstration, not a forecast.
Run: python morph_four_draws.py > morph_four_draws_output.txt
Writes morph_four_draws.svg in script directory. Python standard library only.
Owner discussion: exchange/Morph_Spacetime_Evolving_Discussion_20261218.md.
No real data, dependencies, engine, curve fitting, or method build.
"""
from collections import Counter, deque
from itertools import permutations
from math import cos, sin, pi, exp, ceil, hypot, fsum
from pathlib import Path
from random import Random
import sys

SEED = 20261218
N, K, FRAMES = 47, 7, 4
COST_SCALE = 10**9  # integer comparison/ties of squared 3D cost (unit dt)
SIGMA = 1.5         # illustrative KDE kernel, grid units
ALPHA, LAMBDA = 1.0, 0.25  # illustrative, NOT frozen choices
R = N - 1
COLORS = ['#0072b2','#d55e00','#009e73','#a43f87','#aa8100','#5364b4','#495057']


def frame(draw):
    """Return {label:(r,far,x,y)} for one known draw on the linear number axis."""
    result = {}
    for j in draw:
        gaps = [abs(j-i) for i in draw if i != j]
        r, far = min(gaps), max(gaps)
        theta = pi*far/R
        result[j] = (r, far, r*cos(theta), r*sin(theta))
    return result


def costs(a,b):
    """Integer cost matrix keyed by labels; add dt^2=1 to each squared distance."""
    return {(i,j):round(COST_SCALE*((a[i][2]-b[j][2])**2
                                  +(a[i][3]-b[j][3])**2+1))
            for i in a for j in b}


def competitive(a,b,c):
    """Deferred acceptance: ascending source queue, increasing (cost,label) preferences.
    Targets retain better (cost,source label); displaced claimant resumes its list.
    Return permutation in sorted source order and number of rejected/displaced proposals.
    """
    sources = sorted(a)
    remaining = {i:deque(sorted(b,key=lambda j:(c[i,j],j))) for i in sources}
    pending = deque(sources)
    held, bumps = {}, 0
    while pending:
        i = pending.popleft()
        j = remaining[i].popleft()
        if j not in held:
            held[j] = i
        elif (c[i,j],i) < (c[held[j],j],held[j]):
            pending.append(held[j]); held[j] = i; bumps += 1
        else:
            pending.append(i); bumps += 1
    assign = {i:j for j,i in held.items()}
    assert set(assign) == set(a) and set(assign.values()) == set(b)
    # No blocking pair under the same strict source/target preferences.
    for i in a:
        for j in b:
            assert not ((c[i,j],j) < (c[i,assign[i]],assign[i])
                        and (c[i,j],i) < (c[held[j],j],held[j]))
    return assign,bumps


def optimal(a,b,c):
    """Exact exhaustive global min of integer total cost; lexicographic target tie-break."""
    sources=sorted(a)
    best=min((sum(c[i,j] for i,j in zip(sources,p)),p)
             for p in permutations(sorted(b)))
    return dict(zip(sources,best[1])),best[0]


def paths(draws, mappings):
    """Compose per-transition bijections into seven paths, identified by first-frame label."""
    result = [[j] for j in draws[0]]
    for m in mappings:
        for path in result:
            path.append(m[path[-1]])
    assert all(sorted(p[t] for p in result)==draws[t] for t in range(FRAMES))
    return result


# Finite grid of unit-area cells with centres in an upper half-disk of radius 46.
GRID=[(x+0.5,y+0.5) for y in range(R) for x in range(-R,R)
      if (x+0.5)**2+(y+0.5)**2<=R**2]
BASE=1/len(GRID)


def kernel(z):
    """Boundary-renormalized discrete Gaussian around observed position z; exact support grid."""
    raw=[exp(-((x-z[0])**2+(y-z[1])**2)/(2*SIGMA**2)) for x,y in GRID]
    norm=fsum(raw)
    return [v/norm for v in raw]


def map_history(frames):
    """Causally accumulate normalized per-label map masses through each frame.
    Prior is ALPHA uniform pseudo observations on fixed support grid.
    Separate empirical prevalence weights use one pseudocount per label.
    No map reads the subsequent frame. Returns examples for all labels.
    """
    sums={j:[0.0]*len(GRID) for j in range(1,N+1)}
    count=Counter()
    output=[]
    for t,f in enumerate(frames):
        for j,(_,_,x,y) in f.items():
            for q,v in enumerate(kernel((x,y))):
                sums[j][q]+=v
            count[j]+=1
        m={j:[(v+ALPHA*BASE)/(count[j]+ALPHA) for v in sums[j]]
           for j in sums}
        w={j:(1-LAMBDA)/N+LAMBDA*(count[j]+1)/(K*(t+1)+N)
           for j in sums}
        for p in m.values():
            assert abs(fsum(p)-1)<1e-12 and min(p)>0
        assert abs(fsum(w.values())-1)<1e-12 and min(w.values())>0
        output.append((m,dict(count),w))
    return output


def svg(draws,frames,allpaths,costs_by_method,history,example):
    """Create parallel flattened timeslice views, both exact assignments, shared label-map zoom."""
    W,H=1400,1040
    cx=[190,530,870,1210]
    plot_r=ceil(max(v[0] for f in frames for v in f.values())+1)
    scale=132/plot_r
    baselines=[289,576,881]
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         '<rect width="100%" height="100%" fill="#ffffff"/>',
         '<style>text{font-family:Arial,sans-serif;fill:#172638}.heading{font-weight:700;font-size:22px}.small{font-size:14px}.label{font-weight:700;font-size:15px}</style>']
    def add(s): out.append(s)
    def txt(x,y,s,size=14,weight='normal',color='#172638',anchor='start'):
        add(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{s}</text>')
    def pos(t,j,b):
        p=frames[t][j]
        return cx[t]+scale*p[2],b-scale*p[3]
    def protractor(t,b):
        x=cx[t];r=plot_r*scale
        add(f'<path d="M {x-r:.2f} {b} A {r} {r} 0 0 1 {x+r:.2f} {b} Z" fill="#f7fafc" stroke="#b8c8d5" stroke-width="1.1"/>')
        for rr in [4,8]:
            if rr>=plot_r: continue
            a=rr*scale
            add(f'<path d="M {x-a:.2f} {b} A {a:.2f} {a:.2f} 0 0 1 {x+a:.2f} {b}" fill="none" stroke="#d3dce4" stroke-dasharray="4 4"/>')
        add(f'<path d="M {x} {b} v {-r}" stroke="#d3dce4" stroke-dasharray="4 4"/>')
        add(f'<circle cx="{x}" cy="{b}" r="2.2" fill="#718096"/>')
    txt(40,33,'MORPHED SPACETIME — four invented draws',28,'700')
    txt(40,58,'Same positions in both rows; each colour follows one constructed path. Time increases left to right (unit spacing).',16)
    for m,(name,pp) in enumerate(allpaths.items()):
        base=baselines[m]
        txt(40,base-185,name,22,'700')
        for t in range(FRAMES):
            protractor(t,base)
            txt(cx[t],base-149,f'D{t}',18,'700',anchor='middle')
            txt(cx[t],base+25,', '.join(map(str,draws[t])),14,anchor='middle')
        # All segments drawn before point markers and text. Coordinates exact to display precision.
        for k,p in enumerate(pp):
            for t in range(FRAMES-1):
                x,y=pos(t,p[t],base);xx,yy=pos(t+1,p[t+1],base)
                add(f'<path d="M {x:.2f} {y:.2f} L {xx:.2f} {yy:.2f}" fill="none" stroke="{COLORS[k]}" stroke-width="2.3" stroke-opacity=".70"/>')
        for t in range(FRAMES):
            coords=[pos(t,p[t],base) for p in pp]
            # Small deterministic leader-line labels, repel other labels/points.
            # Label coordinates need not be the precise data coordinates; dots always are.
            used=[]
            for k,p in enumerate(pp):
                x,y=coords[k]
                add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4.7" fill="{COLORS[k]}" stroke="#fff" stroke-width="1.1"/>')
            for k,p in sorted(enumerate(pp),key=lambda kv:(coords[kv[0]][1],coords[kv[0]][0])):
                x,y=coords[k]
                candidates=[]
                for dist in [15,23,31,40,50,61]:
                    for angle in [225,315,180,0,270,90,135,45]:
                        xx=x+dist*cos(angle*pi/180); yy=y+dist*sin(angle*pi/180)
                        if not (cx[t]-148<=xx<=cx[t]+148 and base-139<=yy<=base+9):continue
                        bad=sum(abs(xx-u)<30 and abs(yy-v)<20 for u,v in used)
                        bad+=sum(abs(xx-u)<15 and abs(yy-v)<12 for u,v in coords)
                        candidates.append((bad,dist,xx,yy))
                _,_,xx,yy=min(candidates)
                used.append((xx,yy))
                add(f'<path d="M {x:.2f} {y:.2f} L {xx:.2f} {yy:.2f}" stroke="{COLORS[k]}" stroke-opacity=".8" stroke-width="1" fill="none"/>')
                add(f'<rect x="{xx-13:.2f}" y="{yy-9:.2f}" width="26" height="18" rx="4" fill="#ffffff" stroke="{COLORS[k]}" stroke-width=".9"/>')
                add(f'<text x="{xx:.2f}" y="{yy+5:.2f}" font-size="14" font-weight="700" style="fill:{COLORS[k]}" text-anchor="middle">{p[t]}</text>')
        for t,c in enumerate(costs_by_method[name]):
            txt((cx[t]+cx[t+1])/2,base+51,f'cost {c/COST_SCALE:.3f}',13,anchor='middle')
    # Probability layer shared: created from geometrical positions, not path assignment.
    base=baselines[2]
    txt(40,base-195,f'Example evolving probability map: number {example}',22,'700')
    txt(40,base-172,'Same for both mappings: per-label mass on unit grid cells, after reading each draw. Display zoom; common intensity scale.',15)
    vmax=max(max(h[0][example]) for h in history)
    def heat(q):
        # Single common monochromatic scale; zero visually nearly white.
        value=min(1.0,q/vmax)
        lo=(243,248,251); hi=(5,96,117)
        return '#'+''.join(f'{round(a+(b-a)*value):02x}' for a,b in zip(lo,hi))
    for t,(maps,count,w) in enumerate(history):
        protractor(t,base)
        txt(cx[t],base-149,f'After D{t}',18,'700',anchor='middle')
        # Show only centres within visual radius: full map spans radius 46.
        for (x,y),q in zip(GRID,maps[example]):
            if x*x+y*y>plot_r**2:continue
            xx=cx[t]+scale*(x-.5);yy=base-scale*(y+.5)
            add(f'<rect x="{xx:.2f}" y="{yy:.2f}" width="{scale+.02:.2f}" height="{scale+.02:.2f}" fill="{heat(q)}"/>')
        for s in range(t+1):
            if example in frames[s]:
                x,y=pos(t,example,base) if s==t else (cx[t]+scale*frames[s][example][2],base-scale*frames[s][example][3])
                add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="none" stroke="#d55e00" stroke-width="2.3"/>')
        txt(cx[t],base+24,f'{count.get(example,0)} observations; weight {100*w[example]:.2f}%',14,anchor='middle')
        txt(cx[t],base+43,f'max cell mass {max(maps[example])*100:.2f}%',13,anchor='middle')
    txt(40,965,'Map intensity (common scale)',14,'700')
    for i in range(100):add(f'<rect x="{245+2*i}" y="953" width="2.1" height="15" fill="{heat(vmax*i/99)}"/>')
    txt(235,966,'0',13,anchor='end')
    txt(455,966,f'{vmax*100:.2f}% mass/cell',13)
    add('<circle cx="680" cy="961" r="5" fill="none" stroke="#d55e00" stroke-width="2.3"/>')
    txt(695,966,'observed location of example label (past or present)',14)
    txt(40,993,'Costs: summed squared spatial distance + 1 per pair, rounded to 10⁻⁹ before comparison. Lower is the global objective only.',15)
    txt(40,1016,'Four synthetic draws · no extrapolation or predictive validation · circles/lines are constructed geometry, not physical ball paths.',15)
    add('</svg>')
    return '\n'.join(out)+'\n'


def main():
    sys.stdout.reconfigure(newline='\r\n')  # repository text convention
    rng=Random(SEED)
    draws=[sorted(rng.sample(range(1,N+1),K)) for _ in range(FRAMES)]
    frames=[frame(s) for s in draws]
    print(f'Python {sys.version.split()[0]}; seed {SEED}; four independent PRNG samples, no real data')
    for t,f in enumerate(frames):
        print(f'D{t}: {draws[t]}')
        for j,(r,far,x,y) in f.items():
            print(f'  {j:2d} near={r:2d} far={far:2d} x={x:+.6f} y={y:+.6f}')
    cm,gm=[],[]
    cc,gc=[],[]
    for t,(a,b) in enumerate(zip(frames,frames[1:])):
        c=costs(a,b)
        ca,bumps=competitive(a,b,c);ga,best=optimal(a,b,c)
        co=sum(c[i,j] for i,j in ca.items())
        assert best<=co
        cm.append(ca);gm.append(ga);cc.append(co);gc.append(best)
        print(f'D{t}->D{t+1}: competitive {co/COST_SCALE:.9f}; optimal {best/COST_SCALE:.9f}; rejected/displaced {bumps}')
        print('  competitive:', sorted(ca.items()))
        print('  optimal:    ', sorted(ga.items()))
        print('  identical mappings:',ca==ga)
    names=['A · Competitive mapping','B · Globally optimal mapping']
    pp=dict(zip(names,[paths(draws,cm),paths(draws,gm)]))
    totals=dict(zip(names,[cc,gc]))
    for name,p in pp.items():
        print(name,'cost',f'{sum(totals[name])/COST_SCALE:.9f}')
        for trajectory in p: print(' ', ' -> '.join(map(str,trajectory)))
    hist=map_history(frames)
    counts=Counter(j for s in draws for j in s)
    example=min(counts,key=lambda j:(-counts[j],j))
    print(f'Grid {len(GRID)} cells, sigma {SIGMA}, alpha {ALPHA}; illustrative lambda {LAMBDA}')
    print(f'Illustrative map label {example} (lowest among most frequent over these four; selected ONLY for display)')
    for t,(m,count,w) in enumerate(hist):
        peak=max(m[example]);where=GRID[m[example].index(peak)]
        ties=sum(q==peak for q in m[example])
        print(f'  D{t} count={count.get(example,0)}, max mass={peak:.9f}, first peak cell={where} ({ties} tied peak cells), weight={w[example]:.9f}')
    print('PASS mechanics: both bijections; competitive stable; optimal costs <= competitive; all 47 maps each frame positive, normalized; weights sum 1.')
    print('No next-draw prediction, curve fit, real data, or scientific power claim.')
    image=svg(draws,frames,pp,totals,hist,example)
    Path(__file__).with_name('morph_four_draws.svg').write_text(image,encoding='utf-8',newline='\r\n')
    print('Wrote morph_four_draws.svg')


if __name__=='__main__':
    main()
