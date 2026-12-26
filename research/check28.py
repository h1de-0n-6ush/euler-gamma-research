"""Finite checks for Round 28. Weights do not use a real target."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, prod, lcm
from mpmath import mp
from sympy import primerange


@lru_cache(None)
def U(k, p):
    return sum((F(1, i) for i in range(1, k+1) if i % p), F(0))


def R(h, p):
    b = h + F(1, p-1)
    return F(p, p-1)*((1+b)*U(p**h-1,p)-b*U(p**(h+1)-1,p))


def reduced(x, ell):
    return x.numerator*pow(x.denominator, -1, ell) % ell


mp.dps = 60
for h in range(2, 8):
    N = 3**h
    M = 3*N
    a, c = 4*h-2, 3-2*h
    b = h+F(1,2)
    T = a*R(h,3)+c*R(h-1,3)
    assert a+c == 2*h+1
    removed = 0
    for ell in primerange(isqrt(M)+1,M):
        k = (M-1)//ell
        profile = -U(k,3)+F(3,2)*U(k//3,3)+F(c,a)*U(k//9,3)
        assert reduced(ell*T,ell) == reduced(F(3,2)*a*b*profile,ell)
        if k == 3:
            assert T.denominator % ell
            removed += 1
    err = (mp.mpf(T.numerator)/T.denominator-(a+c)*mp.euler)*N**2/h**2
    print(h, "removed K=3", removed, "bits", T.denominator.bit_length(),
          "scaled error", mp.nstr(err, 9))

for p in (3,5,7):
    for k in range(1, 200):
        assert U(k,p)-U(k//p,p) >= F(1,3)
    for j in range(1, 16):
        vals=[U(k,p) for k in range(p*j,p*j+p)]
        assert len(set(vals)) == p
    for d in range(1, 8):
        # Reversed limiting weights after normalizing by the leading coefficient.
        coeff=[F(1), F(-1)]
        for i in range(1,d):
            coeff=[x-y*F(1,p**(2*i)) for x,y in zip(coeff+[0],[0]+coeff)]
        for k in range(1, 200):
            assert sum(x*U(k//p**j,p) for j,x in enumerate(coeff)) > 0

# Build the original polynomial in ascending order, including 1/c.
for p, h, d in [(3, 1, 5), (3, 3, 3), (5, 2, 2), (7, 1, 2)]:
    M = p**(h+d)
    powers = [p**(2*i) for i in range(1, d)]
    c = h + F(1, p-1) + sum(F(v, v-1) for v in powers)
    w = [1+c, -c]
    for v in powers:
        w = [(v*x-y)/(v-1) for x, y in zip([0]+w, w+[0])]
    assert sum(w) == 1 and sum(j*x for j,x in enumerate(w)) == -h-F(1,p-1)
    scale = (p-1)**2 * prod((v-1)**2 for v in powers)
    cleared = [scale*F(p,p-1)*x for x in reversed(w)]
    assert all(x.denominator == 1 for x in cleared)
    value = sum(x*U(M//p**j-1,p) for j,x in enumerate(cleared))/scale
    K = isqrt(M)-1
    lam = lcm(*range(1,K+1))
    for ell in primerange(M//(K+1)+1,M):
        k = M//ell
        B = lam*sum(x*U(k//p**j,p) for j,x in enumerate(cleared))
        assert B.denominator == 1
        assert reduced(ell*scale*lam*value,ell) == B % ell
        if B % ell:
            assert value.denominator % ell == 0
print("Prime bands, limiting profiles and cleared residues OK")
