"""Pure integer certification for the Dwork logarithmic coefficient."""
from math import prod, factorial, comb
from fractions import Fraction as Q
def v(n,p):
    assert n
    i=0
    while n%p==0:i+=1;n//=p
    return i
def red(x,p,k):
    x=Q(x);q=p**k
    assert x.denominator%p
    return (x.numerator*pow(x.denominator,-1,q))%q
def cutoff(p,k):
    # For p^l <= n < p^(l+1), v_p((n-1)!) >= (n-1)/(p-1)-(l+1)
    # use n*(p-1)/p^2-2*l-3 also for n! d_n /n. A doubling range version:
    # log_p(n) <= log_2(n); n>=2^j. The bound increases at every later j.
    j=1
    while 2**j*(p-1)<p*p*(k+2*j+6):j+=1
    return 2**j
def coeff(p,b,N):
    # c_n=n!d_n for a=b-1/p; c_n=c_(n-1)+(1-pb)(n-1)...(n-p+1)c_(n-p)
    c=[1]
    for n in range(1,N+1):
        c.append(c[-1]+((1-p*b)*prod(range(n-p+1,n))*c[n-p] if n>=p else 0))
    return c
def C(p,b,k):
    N=cutoff(p,k)
    c=coeff(p,b,N)
    # allow for p powers dividing index without assuming integrality of individual terms
    a=0
    while p**(a+1)<=N:a+=1
    mod=p**(a+k)
    s=0
    for n in range(1,N):
        l=v(n,p)
        s=(s+(c[n]%mod)*p**(a-l)*pow(n//p**l,-1,mod))%mod
    assert s%p**a==0
    return s//p**a
def logunit(p,k):
    # log_p(1-p) with tail n-v_p(n)>=n/2
    return red(-sum((Q(p**j,j) for j in range(1,2*k+2)),Q(0)),p,k)
def cert(p,k):
    t=C(p,0,k)
    assert (p*t-p*C(p,1,k)-logunit(p,k+1))%p**(k+1)==0
    for b in (0,1):
        cs=coeff(p,b,6*p)
        for j in range(6*p+1):
            m=j//p
            f=sum((-1)**n*comb(j,n)*cs[n] for n in range(j+1))
            expect=(-1)**((p+1)*m)*(p*b-1)**m*(factorial(j)//(factorial(m)*p**m)) if j%p==0 else 0
            assert f==expect
    return t
def moments(sign,N):
    g=[1,1+sign]
    for n in range(1,N):
        g.append((1+sign*(2*n+1))*g[-1]-sign*2*n*g[-2])
    return g
def check2(K):
    B=2*cert(2,K)
    for s in (1,-1):
        N=4*(K+8)
        g=moments(s,N)
        for n in range(2,N+1):
            h=n//2
            expected=(n+1)//2 if s==1 else (h if n%2==0 else h+2+v(h,2))
            assert v(g[n],2)==expected
        assert red(sum(Q(x,n) for n,x in enumerate(g) if n),2,K+1)==B
    return B
if __name__=='__main__':
    import csv
    with open('local06.csv','w',newline='') as o:
        w=csv.writer(o)
        w.writerow(['prime','k','B_mod_p_pow_kplus1','C_mod_p_pow_k','terms_bound','C_mod_p'])
        for p,k in [(2,31),(3,9),(5,7),(7,6),(11,5),(13,5),(17,4),(19,4),(23,4),(29,4),(31,4),(37,4),(41,3),(43,3),(47,3)]:
            c=cert(p,k)
            assert p<5 or c%p==((factorial(p-1)+1)//p)%p
            print(p,k,c%p,p*c,cutoff(p,k))
            w.writerow([p,k,p*c,c,cutoff(p,k),c%p])
    print('B2 mod 2^32',check2(31))
