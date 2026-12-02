# Scratch calculation for the block-of-three specifications of 2 December 2026 (E_22, E_41, E_61). Invented draws only;
# it reads no file of the project's results. It is not a method's code and decides nothing.
# Scratch for the E_41 specification (invented draws only; not the method's code): context-tree weighting by counts.
from fractions import Fraction as F
import random, time
def tables(N):
    odd=[1]; fact=[1]
    for i in range(1,N+1): odd.append(odd[-1]*(2*i-1)); fact.append(fact[-1]*i)
    return odd,fact
def node_counts(seqs, D):
    """seqs: one 0/1 list a number (oldest first). Returns {context tuple (most recent first): [zeros, ones]}."""
    cnt={}
    for x in seqs:
        for t in range(D,len(x)):
            ctx=tuple(x[t-1-d] for d in range(D))
            for d in range(D+1):
                cnt.setdefault(ctx[:d],[0,0])[x[t]]+=1
    return cnt
def route1(seqs, D):
    """Predictive chance of a 1 next for each sequence, by the sequential (beta) form. Exact."""
    cnt=node_counts(seqs,D); N=sum(cnt[()]); odd,fact=tables(N+1)
    pe=lambda a,b: F(odd[a]*odd[b], (1<<(a+b))*fact[a+b])
    pw={}
    for ctx in sorted(cnt,key=len,reverse=True):
        a,b=cnt[ctx]; e=pe(a,b)
        if len(ctx)==D: pw[ctx]=e
        else: pw[ctx]=(e+pw.get(ctx+(0,),1)*pw.get(ctx+(1,),1))/2
    out=[]
    for x in seqs:
        ctx=tuple(x[len(x)-1-d] for d in range(D)); p=None
        for d in range(D,-1,-1):
            c=ctx[:d]
            if c not in cnt: p=F(1,2); continue
            a,b=cnt[c]; kt=F(2*b+1,2*(a+b+1))
            if d==D: p=kt
            else:
                beta=pe(a,b)/(2*pw[c]); p=beta*kt+(1-beta)*p
        out.append(p)
    return out
def route2(seqs, D):
    """The same by the definition: weighted probability of the data with a 1 appended in that context, over without."""
    cnt=node_counts(seqs,D)
    def weighted(counts):
        N=sum(counts[()]); odd,fact=tables(N+1); pw={}
        for ctx in sorted(counts,key=len,reverse=True):
            a,b=counts[ctx]; e=F(odd[a]*odd[b],(1<<(a+b))*fact[a+b])
            pw[ctx]=e if len(ctx)==D else (e+pw.get(ctx+(0,),1)*pw.get(ctx+(1,),1))/2
        return pw[()]
    base=weighted(cnt); out=[]; memo={}
    for x in seqs:
        ctx=tuple(x[len(x)-1-d] for d in range(D))
        if ctx not in memo:
            c2={k:list(v) for k,v in cnt.items()}
            for d in range(D+1): c2.setdefault(ctx[:d],[0,0])[1]+=1
            memo[ctx]=weighted(c2)/base
        out.append(memo[ctx])
    return out
if __name__=='__main__':
    rnd=random.Random(41)
    for (n,k,T) in ((35,7,450),(20,1,450),(47,7,237),(35,7,60)):
        draws=[set(rnd.sample(range(n),k)) for _ in range(T)]
        seqs=[[int(j in d) for d in draws] for j in range(n)]
        for D in (8,12):
            t=time.time(); a=route1(seqs,D); t1=time.time()-t
            t=time.time(); b=route2(seqs,D) if D==8 or T<300 else a; t2=time.time()-t
            print(n,k,T,'D',D,'agree',a==b,f'{t1:.2f}s {t2:.2f}s','distinct scores',len(set(a)),'range',round(float(min(a)),4),round(float(max(a)),4))
    # toy by hand: D=1, one sequence 0,1,1  -> symbols with full context: t=1 (ctx 0 -> 1), t=2 (ctx 1 -> 1)
    print('toy D=1 [0,1,1]:',route1([[0,1,1]],1), route2([[0,1,1]],1))
