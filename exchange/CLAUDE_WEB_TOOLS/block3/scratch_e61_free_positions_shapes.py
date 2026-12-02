# Scratch calculation for the block-of-three specifications of 2 December 2026 (E_22, E_41, E_61). Invented draws only;
# it reads no file of the project's results. It is not a method's code and decides nothing.
# Scratch prototype for the E_61 specification (floating point; invented worlds only; not the method's code).
import numpy as np, time, sys
R=512; TWO=2*np.pi
SHAPES={'RIGID':2.0,'HALF':0.5,'QUARTER':0.25,'EIGHTH':0.125}
def ecc(rho): return float(np.sqrt(1-(1-rho)**2))
def kepler_table(rho):
    """chi on the ring for each mean anomaly on the ring: chi + e sin chi = M (in ring steps)."""
    e=ecc(rho); x=np.arange(R*64)/64.0; K=x+e*R/TWO*np.sin(TWO*x/R)          # increasing in x
    return np.interp(np.arange(R), K, x)                                       # fractional ring steps
TABLES={}
for name,rho in SHAPES.items():
    chi=kepler_table(rho); M=np.arange(R)[:,None]; s=np.arange(R)[None,:]
    G=(M-s).astype(float) if rho==2.0 else chi[(M+int(round(1/rho-1))*s)%R]-s/rho   # ring steps (rigid: theta = M - s)
    TABLES[name]=(np.cos(TWO*G/R), np.sin(TWO*G/R))
def fit(X, shapes, k, mgrid=64, pgrid=16):
    """X: T x n indicators (earlier draws, oldest first). Returns (scores, chosen)."""
    T,n=X.shape; lags=np.arange(T,0,-1)                                       # row r has lag T-r
    Ms=np.arange(0,R,R//mgrid); phis=TWO*np.arange(pgrid)/pgrid
    best=None
    for m in range(-(-4*256//T),257):
        s=(m*lags)%R; H=np.zeros((R,n)); np.add.at(H,s,X); Hall=np.bincount(s,minlength=R).astype(float)
        Hc=H-(k/n)*Hall[:,None]
        for name in shapes:
            C,S=TABLES[name]
            Ac=C[Ms]@Hc; As=S[Ms]@Hc                                          # mgrid x n
            for p in (phis if name!='RIGID' else phis[:1]):
                L=Ac*np.cos(p)+As*np.sin(p); A=L.max(0).sum()
                if best is None or A>best[0]: best=(A,m,name,p)
    A,m,name,p=best; C,S=TABLES[name]
    s=(m*lags)%R; H=np.zeros((R,n)); np.add.at(H,s,X); Hall=np.bincount(s,minlength=R).astype(float); Hc=H-(k/n)*Hall[:,None]
    L=(C@Hc)*np.cos(p)+(S@Hc)*np.sin(p); Mj=L.argmax(0)                       # refine on the full ring
    return C[Mj,0]*np.cos(p)+S[Mj,0]*np.sin(p), (m,name,round(p,3))
def world(kind, T=450, n=35, k=7, kappa=0.5, rng=None):
    t=np.arange(-T,1)                                                         # last row is the target (t = 0)
    if kind=='fair': logw=np.zeros((T+1,n))
    else:
        rho=SHAPES[kind]; e=ecc(rho); wbar=np.pi*rng.integers(20,200)/256; alpha=wbar/rho; nu=alpha-wbar
        M0=rng.uniform(0,TWO,n); phi=rng.uniform(0,TWO)
        Mt=M0[None,:]-nu*t[:,None]; chi=Mt.copy()
        for _ in range(60): chi=chi-(chi+e*np.sin(chi)-Mt)/(1+e*np.cos(chi))  # Newton (e < 1)
        logw=kappa*np.cos(chi+alpha*t[:,None]-phi)
    idx=np.argpartition(-(logw+rng.gumbel(size=logw.shape)),k,axis=1)[:,:k]
    X=np.zeros((T+1,n)); np.put_along_axis(X,idx,1.0,axis=1); return X
if __name__=='__main__':
    rng=np.random.default_rng(61); N=int(sys.argv[1]) if len(sys.argv)>1 else 60
    for kind,kappa in (('fair',0),('RIGID',0.5),('HALF',0.7),('QUARTER',0.7)):
        hits={'rigid only':[], 'all shapes':[]}; chosen={}; t0=time.time()
        for _ in range(N):
            X=world(kind,kappa=kappa,rng=rng)
            for label,shapes in (('rigid only',('RIGID',)),('all shapes',tuple(SHAPES))):
                sc,ch=fit(X[:-1],shapes,7); top=np.argsort(-sc+rng.uniform(0,1e-9,len(sc)))[:7]; hits[label].append(X[-1,top].sum())
                if label=='all shapes': chosen[ch[1]]=chosen.get(ch[1],0)+1
        print(kind,kappa,{a:(round(float(np.mean(v)),3),round(float(np.std(v)/N**.5),3)) for a,v in hits.items()},'chosen',chosen,f'{(time.time()-t0)/N:.1f}s a world')
