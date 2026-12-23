"""Finite common logarithm table with prefix rounding (10D)."""
from global10 import val,logp
from math import factorial, log, fsum, gcd
from local06 import C

def table(n):
    L=factorial(n)
    D=1+L*(1<<n)
    parts=[(p,p**val(L,p)) for p in range(2,n+1) if all(p%d for d in range(2,p))]
    for q in [2,3]:
        T=L//q**val(L,q)
        for h in range(1,q):
            res=target=old=0
            for j in range(1,h*T+1):
                c=q*(j%q==0)-1
                u=0
                for p,M in parts:
                    if (q*j)%p:
                        u+=c*pow(j*(L//M),-1,M)*(L//M)
                res=(res+u)%L
                target+=(2*D*c)//j
                new=target-((target-res+L//2)%L-L//2)
                b=new-old
                old=new
                assert abs(new-target)<=L//2 and (b-u)%L==0
                yield q,j,b

def check(n):
    L=factorial(n)
    D=1+L*(1<<n)
    rows=list(table(n))
    A=sum(a for q,j,a in rows)
    assert A<0
    y=fsum(a*(0.5*log(q)-log(j)) for q,j,a in rows)/A
    print("n, terms, 2|A|, slope",n,len(rows),-2*A,y)
    for p in [2,3,5,7]:
        if p>n: continue
        m=val(L,p)
        k=m+4
        mod=p**k
        # compare twice the weighted sum to twice the expected slope times A
        c=p*C(p,0,k-1)*pow(p-1,-1,mod)%mod
        e=sum(a*(logp(q,p,k)-2*logp(j,p,k)-2*c) for q,j,a in rows)%mod
        t=sum(q*logp(q,p,k+1) for q in (2,3) if q!=p)
        target=-(p-1)*(t//p)
        v1=min(k,val(A-D*target,p))
        v2=min(k,val(e,p))
        assert v1>=m and v2>=m
        print(" p,m,precision,v(A-D*Xlim),v(2Y-2cA)",p,m,k,v1,v2)
if __name__=='__main__':
    for n in range(4,11):
        check(n)
