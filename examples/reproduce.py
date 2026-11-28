"""Local bounded numerical demonstration; no network, no file writes. Not a proof."""
import math, sys, time
import numpy as np
import scipy
from scipy.optimize import brentq
from scipy.linalg import eigvalsh, cholesky, solve_triangular
import mpmath as mp

# Use exact endpoint classification for these rational demonstration inputs.
def angles(r,t):
    r=np.asarray(r,dtype=float); k=int(np.argmax(r)); b=r[k]; mask=np.arange(len(r))!=k
    s=math.fsum(r[mask]); tc=np.arcsin(r/b).sum()
    if t==0:return np.zeros(len(r))
    if t==math.pi and b>=s:
        a=np.zeros(len(r));a[k]=math.pi;return a
    if t<=tc:
        j=brentq(lambda j: np.arcsin(np.minimum(1,r*j)).sum()-t,0,1/b,xtol=1e-14)
        return np.arcsin(np.minimum(1,r*j))
    # Parameterize by the largest edge angle. At t=pi the trivial endpoint
    # may also be stationary; use the descending-current root strictly before pi.
    def f(z):return z+np.arcsin(r[mask]/b*np.sin(z)).sum()-t
    hi=math.pi if t<math.pi else math.pi-1e-7
    z=brentq(f,math.pi/2,hi,xtol=1e-14)
    a=np.arcsin(r/b*np.sin(z)); a[k]=z; return a

def matrix(r,t):
    n=len(r); B=np.zeros((n,n),complex)
    for i in range(n):
        B[i,i]=-1; B[i,(i+1)%n]=np.exp(1j*t) if i==n-1 else 1
    return B.conj().T @ np.diag(1/np.asarray(r)) @ B

def value(K,m):
    L=cholesky(K,lower=True); X=solve_triangular(L,np.diag(np.sqrt(m)),lower=True)
    return 1/eigvalsh(X.conj().T@X)[-1]

def main():
    start=time.perf_counter(); rng=np.random.default_rng(131313)
    print('Python',sys.version.split()[0], 'NumPy',np.__version__,'SciPy',scipy.__version__,'mpmath',mp.__version__)
    print('seed 131313; fixed rational examples, bounded floating-point checks')
    cases=[([1,1,1],3,2),([2,1,1],2,2),([3,1,1],4/3,1),([4,3,2,1],None,2),([2,2,1],None,2)]
    nchecks=0; ncompetitors=0; max_psd=0.; max_value=0.; max_comp=0.
    for r,expected,nullity in cases:
        for t in [.1,.7,1.7,2.7,math.pi]:
            a=angles(r,t);g=2*np.sin(a/2)**2/np.array(r);E=2*g.sum(); d=g+np.roll(g,1);m=d/E
            K=matrix(r,t); C=K-np.diag(d); scale=np.linalg.norm(K,2); v=eigvalsh(C)
            assert abs(a.sum()-t)<1e-10 and abs(m.sum()-1)<1e-12
            assert abs(value(K,m)/E-1)<1e-10
            max_psd=max(max_psd,-v[0]/scale); max_value=max(max_value,abs(value(K,m)/E-1)); assert v[0]>-1e-11*scale
            for _ in range(40):
                m2=rng.dirichlet(np.ones(len(r))); a2=t*rng.dirichlet(np.ones(len(r)))
                max_comp=max(max_comp,value(K,m2)/E-1,1-np.sum(4*np.sin(a2/2)**2/np.array(r))/E)
                assert value(K,m2)<=E*(1+1e-10) and np.sum(4*np.sin(a2/2)**2/np.array(r))>=E*(1-1e-10); ncompetitors+=2
            if t==math.pi:
                assert sum(abs(v)<1e-9*scale)==nullity
                if expected is not None: assert abs(E-expected)<1e-11
                print('pi',r,'energy',E,'mass',m.tolist(),'certificate nullity',nullity)
            nchecks+=1
    print('phase certificates',nchecks,'competitor comparisons',ncompetitors,'max relative negative PSD',max_psd,'max relative value residual',max_value,'max improvement',max_comp)
    # Critical triangle: 90 digits, solve complement z=pi-alpha_1.
    mp.mp.dps=90
    for exponent in [6,12,24,36]:
        delta=mp.mpf(10)**(-exponent); lo=mp.mpf(0); hi=mp.pi/2
        for _ in range(310):
            z=(lo+hi)/2
            if z-2*mp.asin(mp.sin(z)/2)>delta:hi=z
            else:lo=z
        z=(lo+hi)/2; a=mp.asin(mp.sin(z)/2)
        E=(1+mp.cos(z))+4*(1-mp.cos(a)); m3=2*(1-mp.cos(a))/E
        ratio=(2-E)/(mp.mpf('1.5')*delta**(mp.mpf(4)/3)); mass=m3/(mp.mpf('.5')*delta**(mp.mpf(2)/3))
        print('critical delta=1e-'+str(exponent),'energy ratio',mp.nstr(ratio,18),'mass ratio',mp.nstr(mass,18));assert abs(ratio-1)<mp.mpf('.001') and abs(mass-1)<mp.mpf('.001')
    from fractions import Fraction as F
    l=[F(1,2),F(1,4),F(1,4)];q=[(l[i-1]+l[i])/2 for i in range(3)];x=[sum(l[:i]) for i in range(3)]
    D=F(1,12)-sum(q[i]*q[j]*(x[j]-x[i])*(1-x[j]+x[i]) for i in range(3) for j in range(i+1,3));assert D==sum(a**3 for a in l)/12==F(5,384)
    print('exact trapezoid weights',q,'Dmin',D);print('PASS; elapsed seconds',time.perf_counter()-start)
if __name__=='__main__':main()
