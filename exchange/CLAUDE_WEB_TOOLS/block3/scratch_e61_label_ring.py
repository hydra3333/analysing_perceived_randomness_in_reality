# Scratch calculation for the block-of-three specifications of 2 December 2026 (E_22, E_41, E_61). Invented draws only;
# it reads no file of the project's results. It is not a method's code and decides nothing.
# Scratch for the E_61 specification: the label-ring travelling wave, exact in whole numbers (invented draws only).
import sys, random, time
sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','..','..','a_p_r_i_r_DEV','src','methods'))
from fractions import Fraction as F
from operator import itemgetter
from _shared.wave_fit_v1 import COSINE as C, lowest_step
R=512; Q=128
def position(j, low, n): return (2*R*(j-low)+n)//(2*n)%R            # the nearest ring step to 512*(j-low)/n
def route1(draws, low, high, waves):
    """Number by number: each number's time sums once a step (as wave_fit), then combined with its place on the ring."""
    T=len(draws); n=high-low+1; k=len(draws[0]); lags={}
    for lag in range(1,T+1):
        for j in draws[T-lag]: lags.setdefault(j,[]).append(lag)
    pick={j:(itemgetter(*v) if len(v)>1 else (lambda row,l=v[0]:(row[l],))) for j,v in lags.items()}
    pos={j:position(j,low,n) for j in range(low,high+1)}
    best=None
    for m in range(lowest_step(T),257):
        cos_t=[C[(m*l)%R] for l in range(T+1)]; sin_t=[C[(m*l-Q)%R] for l in range(T+1)]
        P={j:sum(g(cos_t)) for j,g in pick.items()}; S={j:sum(g(sin_t)) for j,g in pick.items()}
        for h in range(1,waves+1):
            cx=[C[(h*pos[j])%R] for j in range(low,high+1)]; sx=[C[(h*pos[j]-Q)%R] for j in range(low,high+1)]
            re=im=0
            for j in P:
                c,s=cx[j-low],sx[j-low]; re+=c*P[j]-s*S[j]; im+=c*S[j]+s*P[j]
            power=re*re+im*im
            if best is None or power>best[0]: best=(power,h,m,re,im)
    power,h,m,re,im=best
    den=T*k*10**18
    return (h,m),{j:F(re*C[(h*pos[j])%R]+im*C[(h*pos[j]-Q)%R],den) for j in range(low,high+1)}
def route2(draws, low, high, waves):
    """Draw by draw: each draw's sum round the ring, turned by its lag."""
    T=len(draws); n=high-low+1; k=len(draws[0]); pos={j:position(j,low,n) for j in range(low,high+1)}; best=None
    for h in range(1,waves+1):
        cd=[0]*(T+1); sd=[0]*(T+1)
        for lag in range(1,T+1):
            for j in draws[T-lag]: cd[lag]+=C[(h*pos[j])%R]; sd[lag]+=C[(h*pos[j]-Q)%R]
        for m in range(lowest_step(T),257):
            re=im=0
            for lag in range(1,T+1):
                ct=C[(m*lag)%R]; st=C[(m*lag-Q)%R]
                re+=cd[lag]*ct-sd[lag]*st; im+=cd[lag]*st+sd[lag]*ct
            power=re*re+im*im
            if best is None or power>best[0] or (power==best[0] and (m,h)<(best[2],best[1])): best=(power,h,m,re,im)
    power,h,m,re,im=best; den=T*k*10**18
    return (h,m),{j:F(re*C[(h*pos[j])%R]+im*C[(h*pos[j]-Q)%R],den) for j in range(low,high+1)}
if __name__=='__main__':
    rnd=random.Random(61)
    for (low,high,k,T) in ((1,35,7,450),(1,20,1,450),(1,47,7,237)):
        d=[rnd.sample(range(low,high+1),k) for _ in range(T)]
        for waves in (1,3):
            t=time.time(); a=route1(d,low,high,waves); t1=time.time()-t; t=time.time(); b=route2(d,low,high,waves); t2=time.time()-t
            print(high,k,T,'crests up to',waves,'chosen (crests, step)',a[0],'routes agree',a==b,f'{t1:.2f}s {t2:.2f}s')
    import math
    for n in (20,35,47):
        print('ring of',n,': size of the sum of all places, crests 1..3:',[round(math.hypot(sum(C[(h*position(j,1,n))%R] for j in range(1,n+1)),sum(C[(h*position(j,1,n)-Q)%R] for j in range(1,n+1)))/1e6,4) for h in (1,2,3)])
    # answer Q: Powerball barrel, the ball a quarter turn on each draw: 1, 6, 11, 16, 1, ...; 104 draws, the newest 16
    pb=[[(1,6,11,16)[t%4]] for t in range(104)]
    for waves in (1,3):
        key,s=route1(pb,1,20,waves); print('Q:',key,{j:str(s[j]) for j in (1,2,6,11,16)}, route2(pb,1,20,waves)==(key,s))
    # answer O: the ball alternating between opposite places 1 and 11: crests 1 and 3 tie at step 256; the fewer crests win
    op=[[(1,11)[t%2]] for t in range(104)]
    for waves in (1,3):
        key,s=route1(op,1,20,waves); print('O:',key,{j:str(s[j]) for j in (1,6,11,16)}, route2(op,1,20,waves)==(key,s))
    # a turn of every label by 5 places turns the scores with it (ring of 20: 5 places = 128 steps exactly)
    d=[rnd.sample(range(1,21),1) for _ in range(150)]; key,s=route1(d,1,20,3); key2,s2=route1([[(x[0]+4)%20+1] for x in d],1,20,3)
    print('turning the labels turns the scores:',key==key2 and all(s2[(j+4)%20+1]==s[j] for j in s))
