"""Exact modular checks. No external packages. Bernoulli numbers use B1=-1/2."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial

@lru_cache(None)
def B(n):
    if n==0:
        return F(1)
    return -sum(comb(n+1,j)*B(j) for j in range(n))/(n+1)

def v(n,p):
    if not n:
        return 10**6
    a=0
    while n%p==0:
        n//=p
        a+=1
    return a

def md(x,p,h):
    x=F(x)
    assert x.denominator%p
    return x.numerator*pow(x.denominator,-1,p**h)%p**h

def scaled_moment(l,p,h):
    # p * B_l(1) mod p^h by splitting into p classes.
    # Class p contributes p^l B_l(1), hence vanishes here.
    assert l>h+1
    M=p**h
    return sum(md(B(i)*p**i,p,h)*comb(l,i)*sum(pow(a,l-i,M) for a in range(1,p))
               for i in range(h+1))%M

def log_unit(a,p,h):
    # h digits, odd p only
    M=p**h
    t=(pow(md(a,p,h),p-1,M)-1)%M
    assert t%p==0 and p!=2
    return md(sum(F((-1)**(i-1)*t**i,i) for i in range(1,2*h+3))/(p-1),p,h)

def norm_D(x,p,h):
    # D_p(x)/u_p. Integrate log on each of the p-1 unit discs.
    t=0
    for b in range(p):
        a=x+b
        if not md(a,p,1):
            continue
        t+=log_unit(a,p,h)
        t+=sum((-1)**(i-1)*(p/a)**i*B(i)/i for i in range(1,2*h+4))
    return md(F(t)/(p-1),p,h)

def test_power(N,p):
    k=N**3
    m=v(N,p)
    assert m>=2 and k%(p-1)==0
    h=3*m
    M=p**h
    # Direct two power sums with guard digits.
    T=p**(h+4*m-1)
    a=sum(pow(j,k,T) for j in range(1,N+1))%T
    b=sum(pow(j,2*k,T) for j in range(1,N+1))%T
    z=md(F(a-b,k*b),p,h)
    # Independent Bernoulli ratios.
    A=scaled_moment(k,p,2*h)
    C=scaled_moment(2*k,p,2*h)
    r=md(F(A-C,k*C),p,h)
    X=scaled_moment(k-2,p,2*h)
    Y=scaled_moment(2*k-2,p,2*h)
    e=F(N*N,6)*((k-1)*F(X,C)-2*(2*k-1)*F(A*Y,C*C))
    assert md(z-r-e,p,h)==0
    assert md(z-r-F(N*N,6),p,2*m)==0
    zstar=md(z-F(N*N,6*(1+N**6)),p,h)
    assert v(zstar-r,p)>=2*m
    val=min(h,v(z-r,p))
    if p in [2,3]:
        assert val==2*m-1
    else:
        assert val>=2*m+1
    if p==2:
        assert r==3883981006%M
    else:
        assert r==(-norm_D(F(1),p,h))%M
    if p>=5:
        assert (r+p*((factorial(p-1)+1)//p))%p**2==0
    print("power",N,p,m,z,r,val,min(h,v(zstar-r,p)))

def test_fourier(p,q,h):
    # q divides p-1, so all roots in Q_p. Construct a Teichmuller lift.
    assert (p-1)%q==0
    M=p**h
    z=next(x for x in range(2,p) if pow(x,q,p)==1 and all(pow(x,j,p)!=1 for j in range(1,q)))
    z=pow(z,p**h,M)
    assert pow(z,q,M)==1
    for a in range(1,q+1):
        rhs=-log_unit(q,p,h)
        for b in range(1,q):
            u=log_unit(1-pow(z,b,M),p,h)
            w=log_unit(1-pow(z,b*p,M),p,h)
            rhs+=pow(z,-a*b,M)*F(p*u-w,p-1)
        lhs=norm_D(F(a,q),p,h)-norm_D(F(1),p,h)
        assert md(lhs-rhs,p,h)==0
    print("Fourier",p,q,h,"OK")

def test_twist(p,h):
    # q=3 inert. In Qp[z]/(z^2+z+1), z^p=z^2.
    # log(1-z)=log(3)/2. Thus D(1/3)-D(1) normalized is -3 log(3)/2.
    assert p%3==2
    for a in [1,2]:
        assert md(norm_D(F(a,3),p,h)-norm_D(F(1),p,h)+F(3,2)*log_unit(3,p,h),p,h)==0
    print("inert q=3",p,h,"OK")

if __name__=="__main__":
    print("power columns: N p m Z r valuation corrected_valuation (capped at 3m)")
    for n,p in [(4,2),(8,2),(16,2),(24,2),(18,3),(54,3),(720,3),(50,5),(294,7),(1210,11),(1014,13)]:
        test_power(n,p)
    for p,q in [(5,4),(7,3),(11,5),(13,12),(17,8),(31,15)]:
        test_fourier(p,q,6)
    for p in (5,11,17):
        test_twist(p,6)
