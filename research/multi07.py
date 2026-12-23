"""Small tests of the simultaneous factorial interpolation identity.
Does not evaluate the very large diagonal degree in multi07.md.
"""
from newton07 import data
from local06 import cert,red,v
from fractions import Fraction as Q
from math import gcd,prod,factorial,comb
from sympy import factorint,primerange
from sympy.ntheory.modular import crt
import mpmath as mp
def block(M):
    ps=list(map(int,factorint(M)))
    assert prod(ps)==M and M>1
    js=[i for i in range(1,M) if gcd(i,M)==1]
    d=len(js)
    w=prod(js)*prod(p**(d//(p-1)) for p in ps)
    return ps,js,d,w
def logp_int(x,p,k):
    assert x>0
    y=x//(p**v(x,p))
    a=(y**(p-1)-1)%(p**(k+4))
    return red(sum((Q((-1)**(j+1)*a**j,j) for j in range(1,2*k+1)),Q())/(p-1),p,k)
def test_derivative(M,tweak=1):
    ps,js,d,w=block(M)
    prec=10
    N=64
    steps=[]
    for j in js:
        u=Q(1,tweak) if j==1 else j
        ds=list(data(N,M,j,u))
        for p in ps:
            assert all(x==0 or v(abs(x.numerator),p)-v(x.denominator,p)>=(i+1)//2 for i,x in enumerate(ds))
        steps.append(sum((-1)**(i-1)*ds[i]/i for i in range(1,N+1)))
    sm=sum(steps)
    for p in ps:
        B=p*cert(p,prec)
        target=(logp_int(w,p,prec)-logp_int(tweak,p,prec)+B*d//(p-1))%p**prec
        assert red(sm,p,prec)==target,(M,p,target)
    mp.mp.dps=55
    lhs=mp.fsum(mp.log(mp.mpf(j)/M)-mp.digamma(mp.mpf(j)/M) for j in js)-mp.log(tweak)
    assert abs(lhs-mp.log(w)+mp.log(tweak)-d*mp.euler)<mp.mpf('1e-48')
    print('M',M,'tweak digits',len(str(tweak)),'primes',ps,'ok')
def diagonal(ps,shift=False):
    M=prod(ps)
    ps,js,d,W=block(M)
    s=len(ps)
    mods=[p**(s+1+v(d,p)) for p in ps]
    values=[]
    for p,h in zip(ps,mods):
        g=(5 if p==2 else 1+p) if shift else 1
        values.append((W//(p**(d//(p-1))))*pow(g,-d,h)-W)
    c,H=map(int,crt(mods,values))
    assert c>0 and gcd(W+c,M)==1 and (W+c-1)%M==0
    for p,h in zip(ps,mods):
        sig=(logp_int(W,p,s+1+v(d,p))-logp_int(W+c,p,s+1+v(d,p)))%h
        g=(5 if p==2 else 1+p) if shift else 1
        assert (sig-d*logp_int(g,p,s+1+v(d,p)))%h==0
    print('M',M,'shift',shift,'H digits',len(str(H)),'W digits',int(mp.log10(W))+1)
    return W+c
if __name__=='__main__':
    for m in (2,3,5,6,10,15,30,42,70,105,210):test_derivative(m)
    for count in (3,4,5):
        ps=list(primerange(2,20))[:count]
        for shift in [False,True]:
            w=diagonal(ps,shift)
            if count<=4:test_derivative(prod(ps),w)
