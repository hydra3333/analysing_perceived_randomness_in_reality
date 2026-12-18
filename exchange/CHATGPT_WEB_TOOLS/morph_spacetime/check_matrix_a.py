"""Rule 1257: independently exercise Claude's pinned MATRIX_A prover, invented draws only.
Run from a checkout at f5f752d plus this script:
python -I -B exchange/CHATGPT_WEB_TOOLS/morph_spacetime/check_matrix_a.py
Requires NumPy >=2.0; imports pinned source, never calls its real-file main().
"""
import importlib.util
from pathlib import Path
import sys
import multiprocessing as mp
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / 'exchange/CLAUDE_WEB_TOOLS/morph_spacetime/prover_matrix_a.py'
spec = importlib.util.spec_from_file_location('matrix_author', SRC)
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)

def local_oracle(x, lay, tag, t, j):
    # Direct explicit lists of observations, no packed codes or searchsorted.
    own = tuple(x[t-2:t+1, j])
    offs = [o for o, _ in lay.nb[tag][j]]
    patch = [int(x[z, i]) for _, i in lay.nb[tag][j] for z in range(t-2, t+1)]
    y, w = [], []
    for s in range(2, t):
        for k in range(p.N):
            if [o for o, _ in lay.nb[tag][k]] != offs or tuple(x[s-2:s+1,k]) != own:
                continue
            other = [int(x[z, i]) for _, i in lay.nb[tag][k] for z in range(s-2, s+1)]
            w.append(2.0 ** -sum(a != b for a, b in zip(patch, other)))
            y.append(int(x[s+1,k]))
    return (sum(a*b for a,b in zip(w,y))/sum(w) - sum(y)/len(y)) if y else 0.0

def job(args):
    kind, seed, T = args
    # Plant reproduction: restrict only the list of layouts (arms are independent);
    # preserve original plant generator's use of LAYS[6] BEFORE restriction.
    rng = np.random.default_rng([p.SEED, seed, {'FAIR':0,'DRIFT':1,'EXCLUSION':2}[kind]])
    make = {'FAIR':p.fair_history,'DRIFT':p.drift_history,'EXCLUSION':p.exclusion_history}[kind]
    draws = make(rng,T)
    assert all(len(set(d))==7 and all(1<=v<=47 for v in d) for d in draws)
    original_lays, original_arms = p.LAYS, p.ARMS
    try:
        if kind != 'FAIR':
            p.LAYS = [original_lays[6]]
            p.ARMS = p.arm_names()
        return {a: float(np.mean([m for m,_ in v])) for a,v in p.run(draws).items()}
    finally:
        p.LAYS, p.ARMS = original_lays, original_arms

def main():
    print(f'Python {sys.version.split()[0]}, NumPy {np.__version__}; seed {p.SEED}; no real data.')
    print(f'{len(p.LAYS)} layouts, {len(p.ARMS)} arms. WARM={p.WARM}, eta={p.ETA}, rho={p.FADE}.')
    rng=np.random.default_rng([p.SEED, 1283, 99])
    draws=p.fair_history(rng, 55)
    x=np.zeros((len(draws),p.N),dtype=np.int64)
    for t,d in enumerate(draws): x[t,np.array(d)-1]=1
    checked=0
    for lay in p.LAYS:
        # Verify diffusion at all boundaries, including invalid padding.
        assert np.all(lay.P>=0) and np.allclose(lay.P,lay.P.T)
        assert np.allclose(lay.P.sum(0),1) and np.allclose(lay.P.sum(1),1)
        for tag in ('4','8'):
            if tag=='8' and lay.same8: continue
            lib=p.local_library(x,lay,tag)
            for t in (5,17,40):
                a=p.local_scores(t,lib)
                b=np.array([local_oracle(x,lay,tag,t,j) for j in range(p.N)])
                assert np.max(np.abs(a-b))<1e-12, (lay.name,tag,t)
                # Target t+1 and all subsequent states change; past preserved.
                changed=x.copy()
                changed[t+1:]=np.roll(changed[t+1:],1,axis=1)
                assert np.array_equal(a,p.local_scores(t,p.local_library(changed,lay,tag)))
                checked += p.N
    print(f'LOCAL: {checked} candidate scores match explicit past-only oracle; future-suffix changes bit-identical.')
    full=p.run(draws)
    short=p.run(draws[:48])
    assert all(full[a][:len(short[a])]==short[a] for a in p.ARMS)
    assert all(len(v)==14 for v in full.values())
    print('All 99 arms: same predictions and scores for complete shared scored prefix; 14 origins in 55 frames.')
    # Independently reconstruct diffusion via edge exchanges, no matrix multiplication.
    count=0
    for lay in p.LAYS:
        edges=[(i,j) for i in range(p.N) for _,j in lay.nb['4'][i] if i<j]
        h=np.zeros(p.N)
        for t in range(len(draws)-1):
            spread=h.copy()
            for i,j in edges:
                delta=p.ETA*(h[j]-h[i])
                spread[i]+=delta; spread[j]-=delta
            h=p.FADE*spread+x[t]
            assert abs(h.sum()-p.K*(1-p.FADE**(t+1))/(1-p.FADE))<1e-10
            if t>=p.WARM:
                ticket=full['HEAT '+lay.name][t-p.WARM][1]
                chosen=np.array(sorted(v-1 for v in ticket))
                other=np.array(sorted(set(range(p.N))-set(chosen)))
                assert h[chosen].min()>=h[other].max()-1e-12
                count+=1
    print(f'HEAT: {count} readouts agree with independently reconstructed edge diffusion (ties allowed); mass recurrence holds.')
    # Exact theoretical conditional moments, independent of arm under iid fair.
    k,n=p.K,p.N
    mu=k*k/n
    var=k*(k/n)*(1-k/n)*(n-k)/(n-1)
    print(f'Fair one-ticket mean {mu:.9f}, SD of 189-origin mean {(var/189)**0.5:.9f}.')
    jobs=[('FAIR',s,230) for s in range(12)]+[(kind,s,230) for kind in ('DRIFT','EXCLUSION') for s in range(20)]
    with mp.Pool(4) as pool: runs=pool.map(job,jobs)
    f=np.array([[r[a] for a in p.ARMS] for r in runs[:12]])
    print('FAIR: 12 matched original seeds, all 99 arms, 230 frames, 189 origins; subset only.')
    print(f'Grand mean {f.mean():.6f}; min/max arm means {f.mean(0).min():.6f}/{f.mean(0).max():.6f}.')
    print('DRIFT/EXCLUSION: all 20 original seeds each; 7x7 and layout-free arms only.')
    for a in [a for a in p.ARMS if a.endswith(' 7x7')]+['FADING','ANALOG','FREQ','LAST']:
        print(f'{a:24s} {np.mean([r[a] for r in runs[12:32]]):.3f} {np.mean([r[a] for r in runs[32:]]):.3f}')
    print('PASS; only printed synthetic diagnostics; no real-file code path invoked.')

if __name__=='__main__':
    main()
