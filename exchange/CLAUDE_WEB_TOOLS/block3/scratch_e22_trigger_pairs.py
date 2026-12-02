# Scratch calculation for the block-of-three specifications of 2 December 2026 (E_22, E_41, E_61). Invented draws only;
# it reads no file of the project's results. It is not a method's code and decides nothing.
# Scratch for the E_22 specification (invented draws only; not the method's code).
from fractions import Fraction as F
import random
def scores(draws, low, high, lags, c):
    """draws oldest first (lists); returns {number: Fraction}. Directed pair rates, centred, shrunk; self excluded."""
    T=len(draws); sets=[frozenset(d) for d in draws]; out={j:F(0) for j in range(low,high+1)}
    for l in range(1,lags+1):
        if T-l < 1: continue
        base={j:0 for j in out}
        for t in range(l,T):                         # successor positions (0-based) l..T-1
            for j in sets[t]: base[j]+=1
        for i in sets[T-l]:                          # the trigger draw for the target at this lag
            occ=[s for s in range(T-l) if i in sets[s]]
            n=len(occ)
            follow={}
            for s in occ:
                for j in sets[s+l]: follow[j]=follow.get(j,0)+1
            for j in out:
                if j==i: continue
                out[j]+=F(follow.get(j,0)*(T-l)-n*base[j], (T-l)*(n+c))
    return out
if __name__=='__main__':
    blocks=[tuple(range(1+7*b,8+7*b)) for b in range(5)]
    main=[list(blocks[o%5]) for o in range(52)]; pb=[[o%4+1] for o in range(52)]
    s=scores(main,1,35,1,52); print('main lag1:',{k:str(s[k]) for k in (1,8,15,22,29)})
    s=scores(main,1,47,1,52); print('oz 36..47:',set(str(s[k]) for k in range(36,48)))
    s=scores(pb,1,20,1,52); print('pb lag1:',{k:str(s[k]) for k in (1,2,3,4,5)})
    s=scores(main,1,35,4,52); print('main lags4:',{k:str(s[k]) for k in (1,8,15,22,29)})
    s=scores(pb,1,20,4,52); print('pb lags4:',{k:str(s[k]) for k in (1,2,3,4,5)})
    # invented worlds: fair, and a planted trigger (after number a, number b's weight is raised)
    import numpy as np
    rng=np.random.default_rng(22)
    def world(T,n,k,boost):
        partner=rng.permutation(n); d=[]; prev=None
        for t in range(T+1):
            w=np.zeros(n)
            if prev is not None and boost:
                for i in prev: w[partner[i]]+=boost
            pick=np.argsort(-(w+rng.gumbel(size=n)))[:k]; d.append([int(x)+1 for x in pick]); prev=pick
        return d
    for boost,N in ((0,300),(0.6,300),(1.0,300)):
        res={1:[],4:[]}
        for _ in range(N):
            d=world(300,35,7,boost)
            for L in (1,4):
                s=scores(d[:-1],1,35,L,52); top=sorted(s,key=lambda j:(-s[j],rng.random()))[:7]
                res[L].append(len(set(top)&set(d[-1])))
        print('boost',boost,{L:(round(float(np.mean(v)),3),round(float(np.std(v)/N**.5),3)) for L,v in res.items()},'(fair 1.400)')
