"""Exact rational short table. Optional Arb verifies real examples."""
from fractions import Fraction as F
from math import prod,isqrt,comb
from global10 import logp,val
from local06 import C
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'.deps10'))

def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]

def alpha(q,N):
    if q==2:
        return [F((-1)**(k+1),2**(k+1)) for k in range(N+1)]
    assert q==3
    a=[F(-1),F(1,3)]
    for k in range(2,N+1):
        a.append(-a[k-1]-a[k-2]/3)
    return a[:N+1]

def weights(q,N):
    a=alpha(q,N)
    # common denominator, integer shift from T to X=T+1
    L=q**(N+1)
    c=[0]*(N+1)
    for k,b in enumerate(a):
        assert L%b.denominator==0
        term=int(b*L)*(-1)**k
        for i in range(k+1):
            c[i]+=term
            term=-term*(k-i)//(i+1)
    return [F(x,(i+1)*L) for i,x in enumerate(c)]

def table(N):
    parts=[(p,p**(N//(p*p))) for p in primes(isqrt(N))]
    M=prod(m for p,m in parts)
    D=M*(1<<N)+1
    rows=[]
    for q in (2,3):
        for j,b in enumerate(weights(q,N),1):
            r=0
            for p,m in parts:
                if q*j%p:
                    r+=q*b.numerator*(M//m)*pow(b.denominator*(M//m),-1,m)
            r%=M
            target=2*(q-1)*D*b
            a=r+M*((target-r+F(M,2))//M)
            assert 2*abs(a-target)<=M
            for p,m in parts:
                if q*j%p:
                    assert (a*b.denominator-q*b.numerator)%m==0
                else:
                    assert a%m==0
            rows.append((q,j,a))
    return D,rows

def check_local(N,D,rows,p):
    m=N//(p*p)
    h=m+5
    mod=p**h
    X=sum(a for q,j,a in rows)
    t=sum(q*logp(q,p,h+1) for q in (2,3) if p!=q)
    assert t%p==0
    limit=-(p-1)*(t//p)
    c=p*C(p,0,h-1)*pow(p-1,-1,mod)%mod
    y2=sum(a*(logp(q,p,h)-2*logp(j,p,h)) for q,j,a in rows)
    errX=min(h,val((X-D*limit)%mod,p))
    errYX=min(h,val((y2-2*c*X)%mod,p))
    if min(errX,errYX)<m:
        raise ArithmeticError((N,p,m,errX,errYX))
    return [p,m,errX,errYX,val(X,p)]

def real(N,D,rows):
    from flint import arb,ctx
    ctx.prec=3*N+256
    X=sum(a for q,j,a in rows)
    y=sum(a*(arb(q).log()-2*arb(j).log()) for q,j,a in rows)
    err=abs(y/(2*X)-arb.const_euler())
    assert err>0
    return str(err.str(9)),str((arb(X)/D).str(10))

def run(N,arb=True):
    D,rows=table(N)
    X=sum(a for q,j,a in rows)
    assert X<0
    print("N rows denominator_bits abs_error X/D",N,len(rows),(2*abs(X)).bit_length(),*(real(N,D,rows) if arb else []))
    for p in primes(isqrt(N)):
        print(*check_local(N,D,rows,p))
if __name__=='__main__':
    print("local columns p m v(X-D*limit) v(2Y-2cX) v(X); errors capped at m+5")
    for N in [16,32,64,128,256,512]:
        run(N,'--local-only' not in sys.argv)
