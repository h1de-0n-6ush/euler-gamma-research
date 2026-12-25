"""Exact finite checks for Round 23. No inference about real periods."""
from math import factorial
from fractions import Fraction as Q
from itertools import product
from sympy import primerange

N = 40
for m in (1, 2, 3, 6):
    a = Q(-1, m)
    y = [0]+[factorial(k)*(-m)**k for k in range(N)]
    # z^2 Y' = a Y - a z
    for j in range(1, N+1):
        assert (j-1)*y[j-1] == a*y[j] - a*(j == 1)
print("Euler differential systems OK", N)

# Nontrivial monodromy: a unipotent shift is invisible through length m-1.
for m in range(1, 7):
    v = [1]+[0]*m
    for j in range(m+1):
        assert v[-1] == int(j == m)
        v = [v[0]]+[v[k]+v[k-1] for k in range(1,m+1)]
print("abstract word bound OK through rank 7")

# y=1+4t, w=sqrt(y). (1-D)(w*y^k)=w*(y^k-(4k+2)y^(k-1)).
count = 0
for coeff in product(range(-2,3),repeat=4):
    b = list(coeff)
    h = [0]*4
    for k in range(3,0,-1):
        h[k] = b[k]
        b[k-1] += (4*k+2)*h[k]
    for k in range(4):
        assert coeff[k] == h[k] + (b[0] if not k else 0) - ((4*k+6)*h[k+1] if k<3 else 0)
    # At b=-1/4, y=4v. Compare the full-ray Gamma moment.
    weight = Q(1)
    moment = 0
    for j,c in enumerate(coeff):
        moment += c*weight
        weight *= 4*(Q(3,2)+j)
    assert moment == b[0]
    count += 1
print("half-power reductions", count)
for p in primerange(2, 80):
    for n in range(1, 50):
        j, v = p, 0
        while j <= n:
            v += n//j
            j *= p
        assert factorial(n) % (p**v) == 0 and factorial(n) % (p**(v+1))
        assert Q(v,n) <= Q(1,p-1)
print("factorial weights OK")
