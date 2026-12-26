"""Finite checks only for Round 34."""
from fractions import Fraction as F
from math import factorial as fac, comb, gcd, lcm
from sympy import Matrix, primerange, symbols, cancel

def apt_seqs(Nmax=46):
    def run(u0, u1, u2):
        u = [F(u0), F(u1), F(u2)]
        for k in range(2, Nmax):
            a0 = 16 * k - 15
            a1 = 128 * k**3 + 40 * k**2 - 82 * k - 45
            a2 = -k**2 * (256 * k**3 - 240 * k**2 + 64 * k - 7)
            a3 = k**2 * (k - 1)**2 * (16 * k + 1)
            u.append((a1 * u[k] + a2 * u[k - 1] + a3 * u[k - 2]) / a0)
        assert all(x.denominator == 1 for x in u)
        return [int(x) for x in u]
    q = run(1, 3, 50)
    p = run(0, 2, 31)
    r = run(-2, 1, 0)
    s = [4 * p[k] - 2 * q[k] - r[k] for k in range(Nmax + 1)]
    return p, q, r, s


def euler_pade(Nmax=25):
    B, U = [], []
    for N in range(Nmax + 1):
        b = [fac(k) * comb(N, k) ** 2 for k in range(N + 1)]
        B.append(sum(b))
        U.append(sum(b[i] * ((-1) ** j) * fac(j) for i in range(N) for j in range(N - i)))
    return B, U



p,q,_,s=apt_seqs()
B,U=euler_pade()
for n in range(1,22):
    cas=fac(n)**2*fac(n+1)**2*(16*n+17)
    assert abs(Matrix([[p[i],q[i],s[i]] for i in range(n,n+3)]).det())==cas
    for a,b in [(0,1),(1,2),(4,7),(-3,5)]:
        for N in [1,3,n,23]:
            T=sum((-1)**k*fac(k) for k in range(2*N))
            assert gcd(B[N],B[N+1])==1
            allZ=[]
            basis=[]
            for i,j in [(n,n+1),(n,n+2),(n+1,n+2)]:
                D=p[i]*q[j]-p[j]*q[i]
                P=p[i]*s[j]-p[j]*s[i]
                S=q[i]*s[j]-q[j]*s[i]
                A,C=b*D,b*P-a*S
                d=gcd(A,C)
                assert d%fac(i)**2==0 and d%gcd(D,P,S)==0
                g=gcd(D,P,S)
                t=gcd(D//g,C//g)
                assert (d//g)%t==0 and (b*t)%(d//g)==0
                assert gcd(b*p[i]-a*q[i], b*p[j]-a*q[j])%t==0
                z=[A*U[k]-C*B[k] for k in (N,N+1)]
                assert gcd(*z)==d*gcd(fac(N)**2,A//d*T-C//d)
                allZ+=z
                basis.extend([A*T-C, fac(N)**2*A])
            assert gcd(*allZ)==gcd(*basis)
            assert cas%gcd(*allZ)==0
print("Projected minors, consecutive Euler gcd and six-row bound OK")

x=symbols("x")
def T(x):
    den=(x+1)**2*(8*x-9)
    return Matrix([[(24*x**3+13*x**2-32*x-18)/den,
                    (-24*x**3+75*x**2-52*x+5)/den,
                    (x-1)**2*(8*x-1)/den],[1,0,0],[0,1,0]])

pair=(T(x)*T(x-1)).applyfunc(cancel)
assert pair.subs(x,F(9,8)).det().is_Rational
assert pair.subs(x,F(9,8)).det()==F(-49,23409)
H=[F()]
for i in range(1,161):
    H.append(H[-1]+F(1,i))
w=[]
for n in range(151):
    terms=[fac(i)*comb(n,i)**3 for i in range(n+1)]
    R=sum(t*(3*H[n-i]-2*H[i]) for i,t in enumerate(terms))
    w.append((sum(terms),R))
    if n<10:
        for k in range(n+1):
            # after f(z)=prod(z+i)/Gamma(1+n+z), logarithmic derivative
            c=F(fac(n)**3,fac(n-k))
            slope=-H[n-k]
            for i in range(n+1):
                if i!=k:
                    c/= (i-k)**2
                    slope-=F(2,i-k)
            assert c==terms[k] and slope==2*H[k]-3*H[n-k]
    if n>=3:
        for j in (0,1):
            v=Matrix([w[n-i][j]/F(fac(n-i)) for i in (1,2,3)])
            assert (T(x).subs(x,n-1)*v)[0]==w[n][j]/F(fac(n))
    for l in primerange(5,n+1):
        if l*l>n:
            a=n//l
            z=l*R-3*H[a]*w[n%l][0]
            assert z.numerator%l==0 and z.denominator%l
print("Residues, recurrence, removable singularity and denominator bands OK")
