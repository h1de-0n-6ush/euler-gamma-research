"""Rational checks first. Arb is used only after the coefficients are frozen."""
from fractions import Fraction as F
from math import prod
from flint import arb, ctx
from table11 import primes


def harmonic(n):
    a=[F(0)]
    for k in range(1,n+1):
        a.append(a[-1]+F(1,k))
    return a


def square(n):
    S=list(range(1,n))+[2*n]
    h=harmonic(4*n*n)
    def corrected(j):
        return h[j]-F(1,2*j)
    w={j:F(j**(2*n-2),prod(j*j-i*i for i in S if i!=j)) for j in S}
    assert sum(w.values())==1
    for z in (0,1,5,17,n*n):
        assert sum(w[j]/(z+j*j) for j in S)==F(z**(n-1),prod(z+j*j for j in S))
    R=sum(w[j]*(2*corrected(j)-corrected(j*j)) for j in S)
    P=[p for p in primes(4*n*n) if p>n*n]
    assert all(R.denominator%p==0 and R.denominator%(p*p)!=0 for p in P)
    ctx.prec=20*n+150
    err=arb.const_euler()-arb(R.numerator)/R.denominator
    assert err>0
    assert err*R.denominator>1
    print(n,R.denominator.bit_length(),len(P),err.str(8))


def control(s):
    n=2**s
    R=harmonic(n)[n]-2*s*sum(F(1,(2*k+1)*3**(2*k+1)) for k in range(s))
    assert all(R.denominator%p==0 for p in primes(n) if p>n//2)
    assert arb(R.numerator)/R.denominator-arb.const_euler()>0


if __name__=='__main__':
    print('n denominator_bits surviving_primes error')
    for n in (6,8,12,16,24,32,48):
        square(n)
    for s in range(4,10):
        control(s)
    print('harmonic controls 4..9 passed')
