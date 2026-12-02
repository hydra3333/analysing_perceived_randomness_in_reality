# Scratch calculation for the block-of-three specifications of 2 December 2026 (E_22, E_41, E_61). Invented draws only;
# it reads no file of the project's results. It is not a method's code and decides nothing.
# Scratch for the E_41 specification: the quicker exact forms (invented draws only; not the method's code).
from fractions import Fraction as F
from math import comb
import random, time, sys
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from scratch_e41_context_tree_slow import node_counts, route1 as slow1
def ratio(c, kids):
    """P_e(child 0) * P_e(child 1) / P_e(node), by binomials: exact."""
    (a,b),(a0,b0),(a1,b1)=c,kids[0],kids[1]
    return F(comb(a+b,a0+b0)*comb(a,a0)*comb(b,b0), comb(2*a,2*a0)*comb(2*b,2*b0))
def fast1(seqs, D):
    """Route 1: r = (children's weighted chance)/(own estimator) bottom-up; then the sequential mixture down the path."""
    cnt=node_counts(seqs,D); q={}                     # q = P_w / P_e at each node = (1 + r) / 2 ; leaves 1
    r={}
    for ctx in sorted(cnt,key=len,reverse=True):
        if len(ctx)==D: q[ctx]=F(1); continue
        kids=[tuple(cnt.get(ctx+(z,),(0,0))) for z in (0,1)]
        r[ctx]=ratio(tuple(cnt[ctx]),kids)*q.get(ctx+(0,),1)*q.get(ctx+(1,),1); q[ctx]=(1+r[ctx])/2
    out={}; res=[]
    for x in seqs:
        ctx=tuple(x[len(x)-1-d] for d in range(D))
        if ctx not in out:
            p=None
            for d in range(D,-1,-1):
                c=ctx[:d]
                if c not in cnt: p=F(1,2); continue
                a,b=cnt[c]; kt=F(2*b+1,2*(a+b+1))
                p=kt if d==D else (kt+r[c]*p)/(1+r[c])
            out[ctx]=p
        res.append(out[ctx])
    return res
if __name__=='__main__':
    rnd=random.Random(41)
    for (n,k,T) in ((35,7,450),(20,1,450),(47,7,237),(35,7,60)):
        draws=[set(rnd.sample(range(n),k)) for _ in range(T)]
        seqs=[[int(j in d) for d in draws] for j in range(n)]
        for D in (8,12):
            t=time.time(); a=fast1(seqs,D); t1=time.time()-t
            ok = (a==slow1(seqs,D)) if (D==8 or T<300) else 'n/a'
            print(n,k,T,'D',D,f'{t1:.3f}s','equals the slow exact form:',ok)
    import numpy as np
    rng=np.random.default_rng(41)
    def world(T,n,k,gain):                             # planted rule: drawn two draws ago and not last draw -> weight raised
        X=np.zeros((T+1,n),int)
        for t in range(T+1):
            w=np.zeros(n)
            if t>=2 and gain: w=gain*(X[t-2]*(1-X[t-1]))
            X[t,np.argsort(-(w+rng.gumbel(size=n)))[:k]]=1
        return X
    for gain,N in ((0,150),(0.5,150),(1.0,150)):
        hits=[]
        for _ in range(N):
            X=world(300,35,7,gain); seqs=[list(map(int,X[:-1,j])) for j in range(35)]
            s=fast1(seqs,8); top=sorted(range(35),key=lambda j:(-s[j],rng.random()))[:7]; hits.append(X[-1,top].sum())
        print('planted gain',gain,'mean TOP hits',round(float(np.mean(hits)),3),'+/-',round(float(np.std(hits)/N**.5),3),'(fair 1.400)')
