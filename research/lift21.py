"""Exact finite prefix and division tests. Euler constant used only as a numerical control."""
from fractions import Fraction as F
from math import factorial, lcm, gcd, comb
from sympy import primerange
from mpmath import mp

def test(b):
    A=0
    D=1
    for n,a in enumerate(b,1):
        A+=factorial(n-1)*a
        c=-F(A,factorial(n))
        D=lcm(D,c.denominator)
        assert D==c.denominator
        for p in primerange(2,n+1):
            q=p
            while factorial(n)%(q*p)==0:
                q*=p
            if factorial(n)%p==0:
                assert gcd(D,q)==q//gcd(A,q)
    return D.bit_length()

if __name__=='__main__':
    for n in (12,40,100):
        print(n,test([(-1)**k for k in range(n)]),test([-1]+[-k for k in range(1,n)]))
    h=[0]+[(-1)**k*comb(2*k,k) for k in range(100)]
    for a in (-3,0,5):
        b=[h[k]-(k+1)*h[k+1]+(a if k==0 else 0) for k in range(100)]
        A=0
        for n,v in enumerate(b,1):
            A+=factorial(n-1)*v
            assert A==a-factorial(n)*h[n]
        print('common value',a,'prefixes',n)
    for r in (F(1,2),F(-3,7)):
        constant=F(2,3)
        prev=constant
        total=0
        for k in range(100):
            term=(-1)**k*factorial(k)
            total+=term
            current=constant-r-total
            assert current-prev == -term-(r if k==0 else 0)
            prev=current
    mp.dps=60
    for name,r in [('gamma',mp.euler),('half',mp.mpf('0.5')),('sqrt2',mp.sqrt(2)),('cbrt2',mp.root(2,3))]:
        ein=mp.nsum(lambda k:(-1)**(k+1)/(k*mp.factorial(k)),[1,mp.inf])
        delta=mp.quad(lambda t:mp.exp(-t)/(1+t),[0,mp.inf])
        assert abs(mp.e*(ein-r)-delta-mp.e*(mp.euler-r))<mp.mpf('1e-48')
        print(name,mp.nstr(mp.e*(ein-r)-delta,10) if name!='gamma' else 'residual < 1e-48')
