"""Finite regression for the proposed synchronization. No gamma digits."""
from fractions import Fraction as F
from math import comb, factorial as fac, lcm, gcd

if not __debug__:
    raise RuntimeError("Assertions required")

H, T = [F(0)], [0]
for j in range(1, 101):
    H.append(H[-1]+F(1,j))
    T.append(T[-1]+(-1)**(j-1)*fac(j-1))

def row(n):
    w = [comb(n,k)**2*fac(n+k) for k in range(n+1)]
    p = sum(t*(H[n+k]+2*H[n-k]-2*H[k]) for k,t in enumerate(w))
    assert p.denominator == 1
    return int(p), sum(w), sum(t*T[n-k] for k,t in enumerate(w))

L = 1
R = []
pairs = []
for n in range(49):
    L = lcm(L,n or 1)
    w = [fac(k)*comb(n,k)**2 for k in range(n+1)]
    B = sum(w)
    U = sum(t*T[n-k] for k,t in enumerate(w))
    R.append(sum(t*(2*H[n-k]-H[k]) for k,t in enumerate(w)))
    if n >= 2:
        assert R[n]-2*n*R[n-1]+(n-1)**2*R[n-2] == -F(n-2,n)
    if pairs:
        b,u = pairs[-1]
        assert b*U-u*B == fac(n-1)**2
    pairs.append((B,U))
    assert n*(n+3)*F(n+1,n+3) == (n+1)*(n+2)*F(n,n+2)
    p,q,s = row(n)
    pp,qq,ss = row(n+1)
    D,P,S = p*qq-pp*q,p*ss-pp*s,q*ss-qq*s
    a,b = L*R[n],L*B
    C = L*(D*U-B*P+R[n]*S)
    assert a.denominator == C.denominator == 1
    assert b*D*U-B*(b*P-a*S) == B*C
    assert int(C)%fac(n)**3 == 0
    if n >= 2:
        assert C < 0
        next_B = sum(fac(k)*comb(n+1,k)**2 for k in range(n+2))
        inside = 2*abs(C)*next_B < L*abs(D)*fac(n)**2
        assert inside == (n >= 4)  # finite range 2..48 only
    assert gcd(B,U) == gcd(B,fac(n)**2)
print("Finite synchronization, integer reduction and factorial divisibility OK (0..48)")
