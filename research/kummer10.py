"""Exact p-adic and lattice checks for a finite S-unit model."""
from search10 import ROOT, fmpz_mat,gso_floor,sys,isqrt,json
from local06 import cutoff
from math import factorial,prod
from fractions import Fraction as F
from functools import lru_cache
from verify09 import B,md
from time import time

def vp(i,p):
    if not i:
        raise ValueError
    r=0
    while not i%p:
        r+=1
        i//=p
    return r

def dwork(p,h):
    # local06.py evaluated on a circular buffer modulo p^(h-1+guard)
    k=h-1
    n=cutoff(p,k)
    guard=0
    while p**(guard+1)<=n:
        guard+=1
    r=p**guard
    M=r*p**k
    buf=[0]*p
    buf[0]=1
    # product (j-1)...(j-p+1)
    w=factorial(p-1)
    s=0
    for j in range(1,n+1):
        if j>p:
            w=w*(j-1)//(j-p)
        b=(buf[(j-1)%p]+(buf[j%p]*w if j>=p else 0))%M
        buf[j%p]=b
        l=vp(j,p)
        s=(s+b*p**(guard-l)*pow(j//p**l,-1,M))%M
    assert s%r==0
    return p*(s//r)*pow(p-1,-1,p**h)%p**h

@lru_cache(None)
def logcoef(p,h):
    return [md(F((-1)**(j-1)*p**j,j),p,h) for j in range(1,2*h+3)]

@lru_cache(None)
def log(p,h,a):
    # odd p only
    M=p**h
    t=(pow(a,p-1,M)-1)//p
    s=0
    for c in reversed(logcoef(p,h)):
        s=(s+c)*t%M
    return s*pow(p-1,-1,M)%M

def volkenborn(p,h):
    M=p**h
    co=[md(F((-1)**(j-1)*p**j,j)*B(j),p,h) for j in range(1,2*h+3)]
    z=0
    for a in range(1,p):
        s=0
        y=pow(a,-1,M)
        for c in reversed(co):
            s=(s+c)*y%M
        z+=s+log(p,h,a)
    return -z*pow(p-1,-1,M)%M

def data(P,h,primes):
    R=[0]*(2+len(primes))
    U=1
    for p in P:
        t=time()
        L=p**h
        c=volkenborn(p,h)
        if dwork(p,h)!=c:
            raise ArithmeticError('Dwork mismatch')
        assert not c%p
        print('two ways',p,h,c%p**3,round(time()-t,2),flush=True)
        values=[1,-c]+[log(p,h,a) for a in primes]
        R=[a+U*((b-a)*pow(U,-1,L)%L) for a,b in zip(R,values)]
        U*=L
    d=len(R)
    assert R[0]==1
    return fmpz_mat([[U]+[0]*(d-1)]+[[-R[i]]+[int(i==j) for j in range(1,d)] for i in range(1,d)])

def certificate(M,T=None):
    if T is None:
        R,T=M.lll(transform=True)
        assert R==T*M
    else:
        T=fmpz_mat(T)
        R=T*M
    if abs(T.det())!=1:
        raise ArithmeticError
    g=min(gso_floor(R))
    return isqrt((g-1)//(R.ncols())),T

def run(gen):
    P=[101,103,107,109]
    primes=[i for i in range(2,98) if all(i%d for d in range(2,i))]
    path=ROOT/'kummer10.json'
    h=180
    M=data(P,h,primes)
    if gen:
        bound,T=certificate(M)
        path.write_text(json.dumps([bound,[[int(x) for x in row] for row in T.tolist()]]))
    old,T=json.loads(path.read_text())
    bound,_=certificate(M,T)
    if bound!=old:
        raise ArithmeticError
    print('simultaneous',P,'coeffs',len(primes)+2,'bound',bound)
if __name__=='__main__':
    run('generate' in sys.argv)

