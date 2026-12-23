"""Independent exact tests. Execute Python without -O."""
from jet05 import Q,weight,jets,v2,Hpow,base,prod,test
from math import factorial,comb,gcd,isqrt
from sympy import symbols,Matrix,eye,expand,cancel
from sympy import primerange
def algebra(M):
    z=symbols('z')
    for m in range(1,8):
        w=[weight(m,j) for j in range(m+1)]
        assert expand(sum(z**j*w[j] for j in range(m+1))-prod((4**k*z-1)/(4**k-1) for k in range(1,m+1)))==0
        for r in (0,1):
            d=[4**(j+r) for j in range(m+1)]
            assert cancel(sum(w[j]/(z+d[j]) for j in range(m+1))-z**m/prod(z+k for k in d))==0
    mu,a,b,R=jets(0)
    for m in range(1,M+1):
        last_mu,last_L,last_R=mu,b-a,R
        mu,a,b,R=jets(m)
        assert R-last_R==-mu*(b-a-last_L)
        assert v2(R-last_R)==2*m-1
        assert v2(b-a-last_L)==2*m-3
        assert v2(R+b-a-last_R-last_L)==2*m-3
        assert mu-last_mu==Q(4**m,4**m-1)
    print('partial fractions through 7 and exact 2-adic jumps through',M)
def large_primes(m):
    mu,a,b,R=jets(m)
    n=2**(m+1)
    ds=prod(4**j-1 for j in range(1,m+1))
    w=[weight(m,j) for j in range(m+1)]
    counts=[0]*3
    checked=0
    def H(n):return sum((Q(1,j) for j in range(1,n+1)),Q())
    cache={}
    for p in primerange(isqrt(n*n//m)+1,n+1):
        if ds%p==0 or p*p<=n:continue
        r=n//p
        if r not in cache:
            ar=sum(w[j]*H(r//2**(m-j+1)) for j in range(m+1))
            br=sum(w[j]*H(r//2**(m-j)) for j in range(m+1))
            assert br-ar>=w[m]/7
            cache[r]=(ar-mu*(br-ar),br-ar,ar-(mu-1)*(br-ar))
        checked+=1
        for i,(s,Z) in enumerate(zip(cache[r],(R,b-a,R+b-a))):
            assert s and (p*Z-s).numerator%p==0
            assert (Z.denominator%p==0)==(s.numerator%p!=0)
            counts[i]+=int(Z.denominator%p==0)
    print('m',m,'tested primes',checked,'survived R,L,T',counts)
def curvature():
    # z = a; act on z^j times e2. After k steps, vector coeffs (c,d)
    # are both at power j-k. Test derivative plus N/z.
    for p in primerange(2,100):
        for j in range(p):
            c,d=0,1
            for k in range(p):c,d=((j-k)*c+d)%p,(j-k)*d%p
            assert (c,d)==(p-1,0)
    print('Scale curvature verified on a basis over F_p(z^p) for p<100')
def tensor():
    X,Y,t,z,u=symbols('X Y t z u')
    for d in range(1,9):
        pp=expand(((1+u)*X-u*Y)**d)
        assert expand(pp.subs({X:z+u*t,Y:z+(u+1)*t})-z**d)==0
    print('invariant powers through 8')
if __name__=='__main__':
    assert __debug__
    algebra(13)
    for m in range(5,14):large_primes(m)
    curvature()
    tensor()
    test(13)

def endpoints():
    import mpmath as mp
    with mp.workdps(90):
        for z in ('0.03','1','4','16','42'):
            x=mp.mpf(z)
            r=mp.mpf(577)/1000
            u=mp.exp(x)*mp.quad(lambda t:mp.exp(-t)*(mp.log(t)+r),[0,x])
            v=mp.expm1(x)*(mp.log(x)+r)-mp.fsum(mp.harmonic(k)*x**k/mp.factorial(k) for k in range(1,360))
            w=(r-mp.euler)*mp.exp(x)-mp.log(x)-r-mp.exp(x)*mp.e1(x)
            assert max(abs(u-v),abs(u-w))<mp.mpf('1e-60')
    print('Endpoint integral, harmonic series, and E1 agree at five points')
if __name__=='__main__':endpoints()
