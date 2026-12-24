"""Fixed kernel at both cyclotomic poles, with exact polynomial and local checks."""
from fractions import Fraction as F
from math import comb, isqrt, prod
from flint import arb, ctx
from table11 import primes, check_local, table
from global10 import logp, val


def weights14(q,n):
    N=9*n
    d=(-64 if q==2 else -27)**n
    f=[1]*q
    rhs=[0]*(N+q-1)
    for j in range(1,q):
        rhs[j-1]-=j*d
        for k in range(6*n+1):
            rhs[j-1+3*n+k]+=j*(-1)**k*comb(6*n,k)
    quot=[]
    for j in range(N):
        z=rhs[j]
        quot.append(z)
        for h,a in enumerate(f):
            rhs[j+h]-=z*a
    assert not any(rhs)
    return [F(a,d*(j+1)) for j,a in enumerate(quot)]


def build(n):
    N=9*n
    mods=[(p,p**(N//(p*p))) for p in primes(isqrt(N))]
    M=prod(P for p,P in mods)
    D=1+3**N*M
    rows=[]
    for q in (2,3):
        for j,b in enumerate(weights14(q,n),1):
            r=sum(q*b.numerator*(M//P)*pow(b.denominator*(M//P),-1,P)
                  for p,P in mods if q*j%p)%M
            z=2*(q-1)*D*b
            a=r+M*((z-r+F(M,2))//M)
            assert 2*abs(a-z)<=M
            rows.append((q,j,a))
    assert len(rows)==2*N
    return D,rows


def slope(rows):
    return sum(a*(arb(q).log()/2-arb(j).log()) for q,j,a in rows)/sum(a for q,j,a in rows)


def verify(n):
    N=9*n
    D,rows=build(n)
    _,old=table(N-1)
    assert len(old)==len(rows)
    for p in primes(isqrt(N)):
        check_local(N,D,rows,p)
        m=N//(p*p)
        P=p**m
        # Compare higher derivatives to a separate, longer 11B table.
        D0,ref=table(N+7)
        def jets(data):
            v=[(a,logp(q,p,m+2)//2-logp(j,p,m+2) if p==2 else
                (logp(q,p,m+2)*pow(2,-1,P)-logp(j,p,m+2))) for q,j,a in data]
            return [sum(a*pow(z,k,P) for a,z in v)%P for k in range(7)]
        assert D%P==D0%P==1 and jets(rows)==jets(ref)
    ctx.prec=6*N+160
    gap=slope(rows)-arb.const_euler()
    assert gap*(-1)**(n+1)>0
    scaled=abs(gap)*(arb(81)/4)**(3*n)*arb(n).sqrt()
    print(N,len(rows),abs(slope(old)-arb.const_euler()).str(6),gap.str(6),scaled.str(7))


if __name__=='__main__':
    print('N rows abs_old new_signed scaled')
    for n in (2,3,4,7,8,12,16,24,32):
        verify(n)
