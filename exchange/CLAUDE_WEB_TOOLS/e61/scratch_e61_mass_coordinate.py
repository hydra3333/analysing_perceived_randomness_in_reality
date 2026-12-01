# Scratch check for stage 6 turn 29 (2 December 2026): E_61's three-mode guided flow. Is the |psi|^2 mass between
# particles conserved, and is the shared advance closed-form? Invented parameters only; it reads no file. Not a method.
# Run: python -I scratch_e61_mass_coordinate.py
import numpy as np
rng=np.random.default_rng(61)
alpha=0.37; beta=2*alpha
c=np.array([0.25*np.exp(1j*0.7), 0.9, 0.31*np.exp(-1j*1.9)]); c/=np.linalg.norm(c)      # modes -1, 0, +1 (c_0 dominant: node-free)
ks=np.array([-1,0,1])
def psi(th,t): return sum(ck*np.exp(1j*(k*th-alpha*k*k*t)) for ck,k in zip(c,ks))
def dpsi(th,t): return sum(1j*k*ck*np.exp(1j*(k*th-alpha*k*k*t)) for ck,k in zip(c,ks))
def vel(th,t): p=psi(th,t); return beta*np.imag(np.conj(p)*dpsi(th,t))/abs(p)**2
def F(th,t,n=20001):                                  # mass of |psi|^2 from 0 to th, as a fraction of the ring's
    out=[]
    for a in np.atleast_1d(th):
        x=np.linspace(0,a,n); y=abs(psi(x,t))**2; out.append(((y[:-1]+y[1:])/2*np.diff(x)).sum()/(2*np.pi))
    return np.array(out)
th=np.sort(rng.uniform(0,2*np.pi,6)); th0=th.copy(); T=40.0; h=0.0005; t=0.0; unwrapped=th.copy()
while t<T-1e-12:                                      # RK4 on the unwrapped angles
    k1=vel(unwrapped,t); k2=vel(unwrapped+h/2*k1,t+h/2); k3=vel(unwrapped+h/2*k2,t+h/2); k4=vel(unwrapped+h*k3,t+h)
    unwrapped=unwrapped+h/6*(k1+2*k2+2*k3+k4); t+=h
turns=np.floor(unwrapped/(2*np.pi)); frac=unwrapped-2*np.pi*turns
q0=F(th0,0.0); qT=turns+F(frac,T)
A=np.conj(c[1])*(c[2]-c[0])                           # c_0^* (c_1 - c_-1)
drift=abs(c[2])**2-abs(c[0])**2
g=(beta/(2*np.pi))*(drift*T+np.imag(A*(np.exp(-1j*alpha*T)-1)/(-alpha)))   # (1/2pi) * integral of the current at theta = 0
print('advance of each particle in mass coordinate:', np.round(qT-q0,6))
print('closed-form shared advance g(T):           ', round(float(g),6))
print('mean drift per unit time:', round(beta*drift/(2*np.pi),6), ' wobble amplitude:', round(beta*abs(A)/(alpha*2*np.pi),6))
# single mode: rigid rotation
