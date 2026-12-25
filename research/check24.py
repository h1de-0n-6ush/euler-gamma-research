"""Exact Taylor tests and independent numerical contour checks."""
from fractions import Fraction as Q
from math import lcm, factorial
from mpmath import mp

L = 1
a = [Q(0)]
H = Q(0)
for n in range(1, 101):
    L = lcm(L,n)
    a.append(Q((-1)**(n-1),n))
    b = sum(a[k]*a[n-k] for k in range(1,n))
    assert b == 2*(-1)**n*H/n
    assert (L**2*b).denominator == 1
    assert (factorial(n)*b).denominator == 1
    H += Q(1,n)
print("Taylor convolution and denominators 100 OK")

# Independent triangular elimination on y^j log(y)^s.
for degree in range(13):
    for power in (1,2):
        row = [0,0,0]
        row[power] = 1
        for k in range(degree,0,-1):
            row = [k*row[0]+row[1],k*row[1]+2*row[2],k*row[2]]
        H = sum(Q(1,k) for k in range(1,degree+1))
        assert row[2] == factorial(degree)*(power == 2)
        assert row[1] == factorial(degree)*(1 if power == 1 else 2*H)
print("logarithmic normal forms through degree 12 OK")

mp.dps = 53
j = mp.j
pi = mp.pi
def contour(k,r):
    # In v=1+t integrate from 1 around the unit circle, then 1 to infinity.
    def f(w):
        return w*w+2*r*w
    circle = mp.quad(lambda u: mp.exp(1-mp.exp(j*u))*f(j*u)*j*mp.exp(j*u),
                     [k*pi*l/2 for l in range(5)]) if k else 0
    tail = mp.quad(lambda v: mp.exp(1-v)*f(mp.log(v)+2*j*pi*k),[1,3,10,mp.inf])
    return -circle-tail
for label,r in [('half',mp.mpf('0.5')),('sqrt2',mp.sqrt(2)),('cbrt2',mp.root(2,3)),('gamma',mp.euler)]:
    c = {k:contour(k,r) for k in (-1,0,1)}
    assert abs(c[1]-c[-1]-8*j*pi*mp.e*(mp.euler-r)) < mp.mpf('1e-44')
    assert abs(c[1]+c[-1]-2*c[0]-8*pi*pi*mp.e) < mp.mpf('1e-44')
    print(label,"branch identities OK")
for q,m in [(mp.mpf('0.5'),4),(-mp.mpf('0.5'),4),(mp.mpf('1.5'),8)]:
    b = -1/mp.mpf(m)
    Lq = mp.exp(-b)*m**q*mp.gammainc(q+1,-b,mp.inf)
    S = mp.quad(lambda t:mp.exp(-t)*(1+m*t)**q*(t-b),[0,2,mp.inf])
    assert abs(S-(q+1)*Lq+b)<mp.mpf('1e-44')
print("affine incomplete Gamma reduction OK")
