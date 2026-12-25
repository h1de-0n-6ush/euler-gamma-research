"""Finite checks only. No inference from sampled primes."""
from math import factorial, lcm, prod
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from sympy import primerange


def mul(x, y):
    return [sum(x[i]*y[n-i] for i in range(n+1)) for n in range(len(x))]


N = 32
unit = [1]+[0]*N
count = 0
for d in range(1, 5):
    for M in combinations_with_replacement((1, 2, 3, 6), d):
        def kernel(T):
            a = unit
            for m in T:
                a = mul(a, [factorial(k)*m*(-m)**k for k in range(N+1)])
            return a
        a = kernel(M)
        L = 1
        for n, c in enumerate(a):
            L = lcm(L, n or 1)
            assert c*L**(d-1) % factorial(n) == 0
        if d > 1:
            subs = [kernel(M[:i]+M[i+1:]) for i in range(d)]
            shift = sum(Q(1,m) for m in M)
            for n in range(N+1):
                assert shift*a[n]+(n+d-1)*(a[n-1] if n else 0) == sum(b[n] for b in subs)
        for p in primerange(2, 20):
            # Rectangular prefix vs total-degree truncation at N.
            r = prod(sum(factorial(k)*m*(-m)**k for k in range(N)) for m in M)
            q, v = p, 0
            while q <= N:
                v += N//q-(d-1)
                q *= p
            assert (r-sum(a[:N])) % p**max(0,v) == 0
        count += 1
print("multisets",count,"max degree",d,"Taylor order",N)
print("denominators, convolution recurrence, rectangular tails OK")
