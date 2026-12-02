# Scratch calculation for the block-of-three specifications of 2 December 2026 (E_22, E_41, E_61). Invented draws only;
# it reads no file of the project's results. It is not a method's code and decides nothing.
# Scratch: is the single-mode (rigid) E_61 a different forecaster from E_58, or the same in disguise? Invented worlds, floats.
import numpy as np, sys
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); import scratch_e61_free_positions_shapes as e61
rng=np.random.default_rng(6158); M=256
def e58(X):                                   # amplitude-weighted: OLS with constant; frequency by pooled explained sum
    T,n=X.shape; lag=np.arange(T,0,-1); best=None
    for m in range(-(-4*M//T),M):
        w=np.pi*m/M; D=np.column_stack([np.ones(T),np.cos(w*lag),np.sin(w*lag)]); B=D.T@X; th=np.linalg.solve(D.T@D,B)
        E=(B*th).sum()-(X.sum(0)**2).sum()/T
        if best is None or E>best[0]: best=(E,m,th[1])
    return best[2],best[1]
def rigid(X,k):                               # phase only: every number the same swing; frequency by summed amplitudes
    T,n=X.shape; lag=np.arange(T,0,-1); Xc=X-k/n; best=None
    for m in range(-(-4*M//T),M):
        w=np.pi*m/M; U=np.cos(w*lag)@Xc; V=np.sin(w*lag)@Xc; amp=np.hypot(U,V); A=amp.sum()
        if best is None or A>best[0]: best=(A,m,U/np.maximum(amp,1e-300))
    return best[2],best[1]
for kind,kappa,N in (('fair',0,300),('RIGID',0.35,300),('RIGID',0.5,300),('HALF',0.7,300)):
    h58=[];h61=[];ov=[];same=0
    for _ in range(N):
        X=e61.world(kind,kappa=kappa,rng=rng); a,ma=e58(X[:-1]); b,mb=rigid(X[:-1],7)
        ta=np.argsort(-a+rng.uniform(0,1e-9,35))[:7]; tb=np.argsort(-b+rng.uniform(0,1e-9,35))[:7]
        h58.append(X[-1,ta].sum()); h61.append(X[-1,tb].sum()); ov.append(len(set(ta)&set(tb))); same+=(ma==mb)
    f=lambda v:(round(float(np.mean(v)),3),round(float(np.std(v)/N**.5),3))
    print(kind,kappa,'E_58 form',f(h58),' rigid E_61 form',f(h61),' same frequency chosen',same,'of',N,' TOP sevens share',round(float(np.mean(ov)),2),'of 7')
