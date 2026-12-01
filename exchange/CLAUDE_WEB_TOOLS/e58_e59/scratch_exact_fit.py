# Scratch calculation for the E_58 and E_59 specification v0.1 (1 December 2026): the exact whole-number form of the
# fit of section 3, written twice (route1, route2) plus a quicker copy of route1. Invented draws only; it reads no file.
# It is not the method's code and decides nothing. Run: python -I scratch_exact_fit.py
from fractions import Fraction
from operator import itemgetter
import hashlib, math, random, time
SCALE=10**6; STEPS=512; HALF=256; QUARTER=128
def cosine_table():
    """Nearest whole number to SCALE*cos(pi*j/256), j = 0..511, by whole-number arithmetic only."""
    PI=Fraction(31415926535897932384626433832795028841971693993751,10**49)
    def cos_fraction(x):
        term=Fraction(1); total=Fraction(1); n=0
        while abs(term)>Fraction(1,10**30):
            n+=2; term=-term*x*x/(n*(n-1)); total+=term
        return total
    first=[]
    for j in range(QUARTER+1):
        v=cos_fraction(PI*j/HALF)*SCALE
        first.append(int(v+Fraction(1,2)) if v>=0 else -int(-v+Fraction(1,2)))
    first[QUARTER]=0
    t=[0]*STEPS
    for j in range(STEPS):
        r=j%STEPS
        if r<=QUARTER: t[j]=first[r]
        elif r<=HALF: t[j]=-first[HALF-r]
        elif r<=HALF+QUARTER: t[j]=-first[r-HALF]
        else: t[j]=first[STEPS-r]
    return tuple(t)
C=cosine_table()
assert all(C[j]==round(SCALE*math.cos(math.pi*j/256)) for j in range(STEPS)), 'differs from math.cos'
print('table sha256', hashlib.sha256(','.join(map(str,C)).encode()).hexdigest()[:16], C[:3], C[127:130], C[256])

def lowest(span): return -(-4*HALF//span)                       # two full periods fit in the span
def route1(draws, low, high, window):
    """draws oldest first (each a set); window None = all. Returns (m, {number: Fraction score})."""
    T=len(draws)
    def sums(span, m):
        cos_row=[C[(m*lag)%STEPS] for lag in range(span+1)]; sin_row=[C[(m*lag-QUARTER)%STEPS] for lag in range(span+1)]
        return cos_row, sin_row
    def fit(span, m, want_scores):
        cos_row,sin_row=sums(span,m)
        sc=sum(cos_row)-cos_row[0]; scc=sum(v*v for v in cos_row)-cos_row[0]**2
        Scc=span*scc-sc*sc
        lags={}
        for lag in range(1,span+1):
            for number in draws[T-lag]: lags.setdefault(number,[]).append(lag)
        if m==HALF:
            total=0; alpha={}
            for number,where in lags.items():
                U=span*sum(cos_row[l] for l in where)-len(where)*sc; total+=U*U; alpha[number]=Fraction(U*SCALE,Scc)
            return Fraction(total,span*Scc), alpha
        ss=sum(sin_row)-sin_row[0]; sss=sum(v*v for v in sin_row)-sin_row[0]**2
        scs=sum(a*b for a,b in zip(cos_row,sin_row))-cos_row[0]*sin_row[0]
        Sss=span*sss-ss*ss; Scs=span*scs-sc*ss; D=Scc*Sss-Scs*Scs
        total=0; alpha={}
        for number,where in lags.items():
            U=span*sum(cos_row[l] for l in where)-len(where)*sc; V=span*sum(sin_row[l] for l in where)-len(where)*ss
            total+=Sss*U*U-2*Scs*U*V+Scc*V*V
            if want_scores: alpha[number]=Fraction((Sss*U-Scs*V)*SCALE,D)
        return Fraction(total,span*D), alpha
    span=T if window is None else window
    best=None
    for m in range(lowest(span),HALF+1):
        e,_=fit(T,m,False)
        if best is None or e>best[0]: best=(e,m)
    _,alpha=fit(span,best[1],True)
    return best[1], {number: alpha.get(number,Fraction(0)) for number in range(low,high+1)}

def route1_fast(draws, low, high, window):
    """The same as route1 with the inner sums done by itemgetter (C speed)."""
    T=len(draws); span=T if window is None else window
    def getters(length):
        lags={}
        for lag in range(1,length+1):
            for number in draws[T-lag]: lags.setdefault(number,[]).append(lag)
        return {n:(itemgetter(*w) if len(w)>1 else (lambda row,w=w:(row[w[0]],)),len(w)) for n,w in lags.items()}
    def fit(length, m, got, want_scores):
        cos_row=[C[(m*lag)%STEPS] for lag in range(length+1)]
        sc=sum(cos_row)-cos_row[0]; scc=sum(v*v for v in cos_row)-cos_row[0]**2; Scc=length*scc-sc*sc
        if m==HALF:
            total=0; alpha={}
            for number,(g,count) in got.items():
                U=length*sum(g(cos_row))-count*sc; total+=U*U; alpha[number]=Fraction(U*SCALE,Scc)
            return Fraction(total,length*Scc), alpha
        sin_row=[C[(m*lag-QUARTER)%STEPS] for lag in range(length+1)]
        ss=sum(sin_row)-sin_row[0]; sss=sum(v*v for v in sin_row)-sin_row[0]**2
        scs=sum(map(int.__mul__,cos_row,sin_row))-cos_row[0]*sin_row[0]
        Sss=length*sss-ss*ss; Scs=length*scs-sc*ss; D=Scc*Sss-Scs*Scs
        total=0; alpha={}
        for number,(g,count) in got.items():
            U=length*sum(g(cos_row))-count*sc; V=length*sum(g(sin_row))-count*ss
            total+=Sss*U*U-2*Scs*U*V+Scc*V*V
            if want_scores: alpha[number]=Fraction((Sss*U-Scs*V)*SCALE,D)
        return Fraction(total,length*D), alpha
    got=getters(T); best=None
    for m in range(lowest(span),HALF+1):
        e,_=fit(T,m,got,False)
        if best is None or e>best[0]: best=(e,m)
    _,alpha=fit(span,best[1],getters(span),True)
    return best[1], {number: alpha.get(number,Fraction(0)) for number in range(low,high+1)}

def route2(draws, low, high, window):
    """Second route: draw by draw with bit masks, the three-by-three normal equations solved by elimination in fractions."""
    T=len(draws); span=T if window is None else window
    masks=[sum(1<<(n-low) for n in d) for d in draws]; width=high-low+1
    def solve(length, m):
        cols=2 if m==HALF else 3
        G=[[0]*cols for _ in range(cols)]; B=[[0]*cols for _ in range(width)]
        for lag in range(1,length+1):
            x=[1,C[(m*lag)%STEPS]]+([] if m==HALF else [C[(m*lag-QUARTER)%STEPS]])
            for a in range(cols):
                for b in range(cols): G[a][b]+=x[a]*x[b]
            mask=masks[T-lag]; i=0
            while mask:
                if mask&1:
                    for a in range(cols): B[i][a]+=x[a]
                mask>>=1; i+=1
        # invert G by elimination in fractions
        A=[[Fraction(v) for v in row]+[Fraction(int(r==c)) for c in range(cols)] for r,row in enumerate(G)]
        for p in range(cols):
            piv=A[p][p]; A[p]=[v/piv for v in A[p]]
            for r in range(cols):
                if r!=p and A[r][p]!=0: f=A[r][p]; A[r]=[v-f*w for v,w in zip(A[r],A[p])]
        inv=[row[cols:] for row in A]
        total=Fraction(0); alpha=[]
        for i in range(width):
            theta=[sum(inv[a][b]*B[i][b] for b in range(cols)) for a in range(cols)]
            total+=sum(theta[a]*B[i][a] for a in range(cols))-Fraction(B[i][0]**2,length)
            alpha.append(theta[1]*SCALE)
        return total, alpha
    best=None
    for m in range(lowest(span),HALF+1):
        e,_=solve(T,m)
        if best is None or e>best[0]: best=(e,m)
    _,alpha=solve(span,best[1])
    return best[1], {low+i:alpha[i] for i in range(width)}

if __name__=='__main__':
    rnd=random.Random(58)
    draws=[frozenset(rnd.sample(range(1,36),7)) for _ in range(450)]
    for window in (None,104,52):
        s=time.time(); a=route1(draws,1,35,window); t1=time.time()-s
        s=time.time(); f=route1_fast(draws,1,35,window); tf=time.time()-s
        s=time.time(); b=route2(draws,1,35,window); t2=time.time()-s
        print('window',window,'m',a[0],'routes agree',a==b==f,f'route1 {t1:.2f}s fast {tf:.2f}s route2 {t2:.2f}s','score range',float(min(a[1].values())),float(max(a[1].values())))
