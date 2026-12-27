"""Round 35 finite identities; no estimate of gamma is used."""
from math import gcd, lcm, factorial as fac, comb
from fractions import Fraction as F
from sympy import Matrix, symbols, cancel, primerange

def coeff(x):
    return ((128*x**3+40*x*x-82*x-45)/(16*x-15),
            -x**2*(256*x**3-240*x*x+64*x-7)/(16*x-15),
            x*x*(x-1)**2*(16*x+1)/(16*x-15))

x=symbols('x')
def exterior(x):
    a,_,c=coeff(x+1)
    _,b,d=coeff(x+2)
    return (-b/(x+2)**2,-d*a/((x+1)*(x+2))**2,
            d*c/(x*(x+1)*(x+2))**2)

for f,L in zip(exterior(x),(16,-8,1)):
    assert cancel(f/x**2).limit(x, float('inf'))==L

rows=[(0,1,0),(2,3,1),(31,50,24)]
# s_2=4*31-2*50
for i in range(2,81):
    a,b,c=coeff(F(i))
    w=[a*u+b*v+c*w for u,v,w in zip(rows[-1],rows[-2],rows[-3])]
    assert all(t.denominator==1 for t in w)
    rows.append(tuple(map(int,w)))

Y=[]
for i,(v,w) in enumerate(zip(rows,rows[1:])):
    S,T,D=Matrix(v).cross(Matrix(w))
    G=gcd(S,T,D)
    assert G%fac(i)**2==0
    assert ((fac(i+1)**2)*(16*i+17))%(G//fac(i)**2)==0
    Y.append(int(D)//fac(i)**2)
    for a,b in [(0,1),(1,2),(4,7)]:
        assert gcd(b*D,-b*T-a*S)%G==0
for j in range(1,len(Y)-2):
    assert Y[j+2]==sum(f*y for f,y in zip(exterior(F(j)),Y[j+1::-1]))
    for p in primerange(5,100):
        if j*(j+1)*(16*j+1)*(16*j-15)%p:
            assert any(y%p for y in Y[j-1:j+2])
print('Aptekarev wedge, local states and content OK')

B,U=[1,2],[0,1]
for n in range(1,81):
    for a in (B,U):
        a.append(2*(n+1)*a[-1]-n*n*a[-2])
for n in range(1,80):
    assert B[n]==sum(fac(k)*comb(n,k)**2 for k in range(n+1))
    assert gcd(B[n],U[n])==gcd(B[n],fac(n)**2)
    assert B[n]*U[n+1]-U[n]*B[n+1]==fac(n)**2
for P,Q in [(1,2),(0,1),(5,7),(-3,11),(1,1)]:
    Z=[Q*u-P*b for u,b in zip(U,B)]
    c=[gcd(u,b) for u,b in zip(U,B)]
    def exclusive(z):
        return [abs(u)//gcd(u,v) for u,v in zip(z,z[1:])]
    K=exclusive(Z)
    Kp=exclusive([u//v for u,v in zip(Z,c)])
    for n in range(1,65):
        if not K[n]:
            continue
        assert (K[n]*c[n+1])%Kp[n]==0
        t,a=0,1
        for h in range(1,14):
            if K[n+h]:
                assert a%gcd(K[n],K[n+h])==0
            t,a=a,2*(n+h+1)*a-(n+h)**2*t
print('Euler content, primitive transfer and gap divisibility OK')

for l in (2,3,5,7,11,13):
    for a in range(1,5):
        m=l**a
        for i in range(m,len(B)):
            assert (B[i]-B[i%m])%m==0

for j in range(1,55):
    for h in range(1,11):
        def row(i):
            return (i%7+1,i%5)
        r,t=(1,0),(0,1)
        for i in range(j,j+h):
            r,t=t,tuple(2*(i+2)*b-(i+1)**2*a for a,b in zip(r,t))
        xx,yy=row(j+h)
        u,v=[xx*a+yy*b for a,b in zip(r,t)]
        x0,y0=row(j)
        det=x0*v-y0*u
        assert u<=0 and v>0 and det>0
        for P,Q in ((1,2),(4,7),(-9,5)):
            def z(i):
                return Q*U[i]-P*B[i]
            def w(i):
                return sum(a*b for a,b in zip(row(i),(z(i),z(i+1))))//gcd(z(i),z(i+1))
            assert det%gcd(w(j),w(j+h))==0
print('Periodic Euler values and varying lattice rows OK')

H=[F(0)]
for i in range(1,161):
    H.append(H[-1]+F(1,i))
L=1
W,R,V,S=[],[],[],[]
for n in range(75):
    L=lcm(L,n or 1)
    T=[comb(n,k)**2*(fac(n+k)//fac(n)) for k in range(n+1)]
    assert sum(T)*fac(n)==rows[n][1]
    r=sum(t*(H[n+k]-H[n]+2*(H[n-k]-H[n])-2*H[k]) for k,t in enumerate(T))
    assert r.denominator==1 and (r+3*H[n]*sum(T))*fac(n)==rows[n][0]
    terms=[fac(i)*comb(n,i)**3 for i in range(n+1)]
    W.append(sum(terms))
    R.append(sum(w*(3*H[n-i]-2*H[i]) for i,w in enumerate(terms)))
    V.append(W[n]-n*W[n-1])
    S.append(R[n]-n*R[n-1])
    if not n:
        continue
    assert V[n]>0
    assert V[n]==sum(w*(1-F(k*k,n*n)) for k,w in enumerate(terms))
    assert S[n]==sum(w*((1-F(k*k,n*n))*(3*H[n-k]-2*H[k])-F(2*k,n*n))
                     for k,w in enumerate(terms))
    for p in primerange(5,n+1):
        if p*p>n:
            t=p*S[n]-3*H[n//p]*V[n%p]
            assert t.numerator%p==0 and t.denominator%p
    if n>=4:
        def abc(m):
            d=(m+1)**2*(8*m-9)
            return (F(24*m**3+13*m*m-32*m-18,d),
                    F(-24*m**3+75*m*m-52*m+5,d),F((m-1)**2*(8*m-1),d))
        a,b,c=abc(n-1)
        _,e,f=abc(n-2)
        lam=a+b+c-1
        rho=lam/(sum(abc(n-2))-1)
        for seq in (V,S):
            assert seq[n]/F(fac(n))==sum(g*seq[n-i]/fac(n-i) for i,g in enumerate(
                (lam-b-c+rho,-c+rho*(e+f),rho*f),1))
    a,b=(S[n]/V[n]).as_integer_ratio()
    p,q,s=rows[n]
    pp,qq,ss=rows[n+1]
    D,P0,S0=p*qq-pp*q,p*ss-pp*s,q*ss-qq*s
    for j in (1,n//2,n,77):
        Z=b*D*U[j]-B[j]*(b*P0-a*S0)
        assert Z%gcd(fac(n)**2*fac(j)**2,fac(n)**3//L)==0
print('Analytic interpolation values, modified kernel and mixed divisor OK')

from itertools import combinations
normals=[]
for i in range(1,46):
    m=Matrix(rows[i]).cross(Matrix(rows[i+1]))/fac(i)**2
    assert m[2]>0
    normals.append(tuple(map(int,m)))

def triple(a,b,c):
    x,y,z=a
    u,v,w=b
    r,s,t=c
    return x*(v*t-w*s)+y*(w*r-u*t)+z*(u*s-v*r)
assert all(triple(*t)>0 for t in combinations(normals,3))
for k in range(1,len(B)-2):
    gap=F(U[k+1],B[k+1])-F(U[k],B[k])
    assert gap>F(U[k+2],B[k+2])-F(U[k+1],B[k+1])>0
for i in range(2,36):
    ss,tt,dd=normals[i-1]
    for a,b in ((1,2),(0,1),(3,5),(7,11)):
        projection=F(-b*tt-a*ss,b*dd)
        hits=0
        for j in range(1,75):
            hits+=2*abs(projection-F(U[j],B[j]))<F(fac(j)**2,B[j]*B[j+1])
        assert hits<=1
print('All sampled nonconsecutive wedge triples and Euler isolation OK')

# Cross multipliers after separate primitive reduction.
for P,Q in [(1,2),(0,1),(5,7),(-3,11),(1,1)]:
    Z=[Q*u-P*b for u,b in zip(U,B)]
    c=[gcd(u,b) for u,b in zip(U,B)]
    for j in range(1,75):
        g=gcd(Z[j],Z[j+1])
        a,b=Z[j]//c[j],Z[j+1]//c[j+1]
        gp=gcd(a,b)
        assert c[j]*c[j+1]*gp%g==0
        for x,y in [(1,0),(1,1),(j,j+1)]:
            v=(x*a+y*b)//gp
            raw=(x*c[j+1]*Z[j]+y*c[j]*Z[j+1])//g
            assert raw==v*(c[j]*c[j+1]*gp//g)
print('Primitive cross multipliers OK')
