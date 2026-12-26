"""Finite checks only. Run with Python and SymPy."""
from fractions import Fraction as F
from math import isqrt, comb, factorial as fac, lcm, gcd
from sympy import Matrix, primerange


def v(x, p=2):
    assert x
    if isinstance(x, F):
        return v(x.numerator,p)-v(x.denominator,p)
    a=0
    while x%p==0:
        x//=p
        a+=1
    return a


A=[1]
C=0
H=[F(0)]
for n in range(1,513):
    A.append(n*A[-1]+1)
    C=n*C+A[-2]
    H.append(H[-1]+F(1,n))
    assert C%2==n%2
    assert all((A[n]-A[j])%(n-j)==0 for j in range(n))
    B=sum(comb(n,i)**2*fac(i) for i in range(min(n,3)+1))
    assert v(B)==n%2
for k in range(2,9):
    assert sum(A[n]%(2**k)==0 for n in range(2**k,2**(k+1)))==1
for r in [F(0),F(1,2),F(-3,7)]:
    E=F(0)
    for n in range(1,512):
        E=n*E+H[n]-r
        k=n.bit_length()-1
        if k>=3 and v(A[n])!=k:
            assert v(E)==min(0,v(A[n])-k)
# Recompute actual mixed fractions, including exceptional-block exclusions.
E=F(0)
for n in range(1,70):
    E+=H[n]/fac(n)
    k=n.bit_length()-1
    if k<2 or v(A[n])==k:
        continue
    for N in [1,2,3,8,11,18]:
        b=[comb(N,i)**2*fac(i) for i in range(N+1)]
        u=sum(b[i]*(-1)**j*fac(j) for i in range(N) for j in range(N-i))
        X=E-F(u,sum(b))
        assert v(X)==-v(fac(n))+min(0,v(A[n])-k)
        assert v(X*fac(n)/A[n])==-max(k,v(A[n]))
for a, expected in [(0,[0,1,0]),(2,[2,0,2]),(7,[2,0,2]),(22,[1,2,1])]:
    assert [int(H[i].numerator*pow(H[i].denominator,-1,3)%3)
            for i in range(3*a,3*a+3)] == expected
for n in range(1,513):
    assert A[n]%3 and (1+n*n+2*comb(n,2)**2)%3
for r in [F(0),F(1,3),F(2,9)]:
    t=F(0)
    for n in range(1,513):
        t=n*t+H[n]-r
        if v(H[n],3)<-2:
            assert v(t-fac(n)*r,3)==v(H[n],3)
assert A[7]==13700 and v(sum(F(fac(7),fac(j))*H[j] for j in range(1,8)))==3
print("Ternary harmonic tree and mixed valuations OK")
print("Falling factorial, dyadic exceptional classes and mixed truncations OK")

Bfull=[1,2]
for n in range(1,240):
    Bfull.append(2*(n+1)*Bfull[-1]-n*n*Bfull[-2])
for n in range(1,65):
    assert Bfull[n]==sum(fac(i)*comb(n,i)**2 for i in range(n+1))
    u=sum(fac(i)*comb(n,i)**2*(-1)**j*fac(j) for i in range(n) for j in range(n-i))
    Y=(sum(H[i]/fac(i) for i in range(1,n+1))-F(u,Bfull[n]))*fac(n)/A[n]
    for p in primerange(isqrt(n)+1,n+1):
        if A[n]*Bfull[n]*H[n//p].numerator%p:
            assert v(Y,p)==-1
for p in primerange(3,120):
    for seq in (A,Bfull):
        assert all((seq[i+p]-seq[i])%p==0 for i in range(p))
        for h in range(1,p):
            assert sum(seq[i]%p==seq[i+h]%p==0 for i in range(p-h))<=h-1
print("Prime bands, modular periods and short gap counts OK")

for n in range(1,100):
    Q=P=0
    for i in range(n+1):
        w=comb(n,i)**2*fac(n+i)
        Q+=w
        P+=w*(H[n+i]+2*H[n-i]-2*H[i])
    assert P.denominator==1
    for p in primerange(2,n+1):
        if n%p==0:
            assert v(Q,p)==v(fac(n),p)
            if n==p**v(n,p):
                assert v(gcd(int(P),Q),p)==v(fac(n),p)-v(n,p)+(p==3)
print("Aptekarev prime powers OK")


def mul(a,b,m):
    return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(m+1)]


for m in range(4):
    d=m+2
    for N in range(1,6):
        L=lcm(*range(1,N+1))
        T=d*N+m+4
        G=[[1]+[0]*m]
        for k in range(1,T):
            G.append(mul(G[-1],[-k,-1]+[0]*m,m))
        rows=[]
        for j in range(d):
            a=[F(0)]*T
            row=[F(0)]*d
            for i in range(N+1):
                f=[F(comb(j,t)*i**(j-t)) if t<=j else F(0) for t in range(m+1)]
                for length,sign,b in [(i,-1,d-1),(N-i,1,d)]:
                    for h in range(1,length+1):
                        f=mul(f,[F(comb(b+t-1,t)*sign**t,h**t) for t in range(m+1)],m)
                for r in range(m+1):
                    c=(-1)**(i+r+(d-1)*(N-i))*fac(i)*comb(N,i)**d*f[m-r]
                    assert (L**m*c).denominator==1
                    row[r+1]+=c
                    for k in range(i,T):
                        a[k]+=c*G[k-i][r]
            row[0]=-sum(a[:N])
            rows.append(row)
            t=d*N+m-j
            assert not any(a[N:t])
            assert a[t]==(-1)**N*fac(N)**d
            assert all((x/fac(N)**d).denominator==1 for x in a[t:])
        assert abs(Matrix(rows).det())==fac(N)**d
print("Type I shifted rows, orders, divisibility and determinant OK")
