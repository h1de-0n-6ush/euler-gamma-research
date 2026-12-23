"""Strict finite rational exclusion via certified log sums and exact Stern-Brocot."""
from fractions import Fraction as Q
from correct12 import ctx, arb, proxy, build, numerator
from farey11 import bracket
from math import comb
import sys


def certify(z, bits, extra, digits):
    scale = 1 << bits
    k = int((z*scale).floor().unique_fmpz())
    assert z*scale >= k and z*scale < k+1
    c = Q(2*k+1,2*scale)
    eps = Q(1,2*scale)+extra
    B = 10**digits
    left,right = bracket(c,B)
    gap = min(c-left,right-c)-eps
    assert gap > Q(1,10**(2*digits+5))
    print("bits",bits,"B=10^",digits,"strict lower bound 10^-",2*digits+5)
    print("k",k)
    print("left",left)
    print("right",right)


def signed():
    n = 1024
    D,rows,_,h = build(n,False,-1,2)
    A = sum(a for q,j,a in rows)
    M = (D-1) >> n
    error = Q(2*M,abs(A)*n*comb(3*n-1,n))
    certify(numerator(rows)/A,3800,error,560)


def direct():
    K = 13600
    ctx.prec = K+256
    certify(proxy(K),K,Q(6,1<<K),2000)


if __name__ == '__main__':
    if 'direct' not in sys.argv:
        signed()
    if 'signed' not in sys.argv:
        direct()
