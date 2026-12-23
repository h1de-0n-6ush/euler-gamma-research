"""Prime-by-prime construction for the two-variable polynomial in round 13."""
from fractions import Fraction as F
from math import factorial, isqrt, prod, comb
from functools import lru_cache
from table11 import table, primes
from global10 import logp, val


def param(N,p):
    if p==2:
        d,h=2,1
    elif p==3:
        d,h=1,0
    else:
        d = min(val(2**(p-1)-1,p),val(3**(p-1)-1,p))
        h = val(108**(p-1)-1,p)-1
    m = N//(p*p)
    e = m+d+h
    return m,d,h,e,max(1,m//(d+1))


def reduce_mod(z,P):
    return z.numerator*pow(z.denominator,-1,P)%P


@lru_cache(None)
def moments(p,m,h,H,r):
    # Extra precision for the two divisions by the local mass.
    K = p*p*(m+2*h+2)
    _,rows = table(K)
    A = sum(a for q,j,a in rows)
    assert val(A,p)==h
    R = H+2*h+4
    mod = p**R
    logs = {j:logp(j,p,R+1) for j in range(1,K+2)}
    L = [(a,(logs[q]//2-logs[j])%mod) for q,j,a in rows] if p==2 else [
        (a,((logs[q]-2*logs[j])*pow(2,-1,mod))%mod) for q,j,a in rows]
    c = [F(1)]+[F(sum(a*pow(u,k,mod) for a,u in L)%mod,A) for k in range(1,r+1)]
    return -logs[2],-logs[3],c


def seed(N):
    ps = primes(isqrt(N))
    spec = {p:param(N,p) for p in ps}
    Q = prod(p**spec[p][3] for p in ps)
    W = Q*prod(p**spec[p][0] for p in ps)
    a,b,c = [[0]*(N+1) for _ in range(3)]
    data=[]
    for p,(m,d,h,e,r) in spec.items():
        P = p**(m+e)
        x,y,targets = moments(p,m,h,m+e,r)
        assert min(val(x,p),val(y,p))==d
        u,v = (x,y) if val(x,p)==d else (y,x)
        # Signed Stirling numbers of the first kind.
        coeff=[0]
        stir=[1]
        for k in range(1,r+1):
            stir=[0]+[stir[i-1]-(k-1)*(stir[i] if i<k else 0) for i in range(1,k+1)]
            raw=sum(stir[i]*(Q*targets[i]-v**i)/u**i for i in range(1,k+1))/factorial(k)
            assert raw.denominator%p!=0
            coeff.append(reduce_mod(raw,P))
        # Use 1 on the secondary linear term, zero on all mixed higher terms.
        f = W//P*pow(W//P,-1,P)
        if u==x:
            for i in range(1,r+1):
                a[i] += coeff[i]*f
            b[1] += f
        else:
            a[1] += f
            b[1] += coeff[1]*f
            for i in range(2,r+1):
                c[i] += coeff[i]*f
        data.append((p,m,e,r,x,y,targets))
    return Q,W,[[v%W for v in t] for t in (a,b,c)],data


def expand(Q,abc):
    """Polynomial in X=2^(-s),Y=3^(-s) as coefficients keyed by (i,j)."""
    a,b,c=abc
    out={(0,0):Q}
    def put(i,j,value):
        out[i,j]=out.get((i,j),0)+value
    for k in range(1,len(a)):
        for j in range(k+1):
            t=comb(k,j)*(-1)**(k-j)
            put(j,0,t*a[k])
            put(0,j,t*c[k])
        for j in range(k):
            t=comb(k-1,j)*(-1)**(k-1-j)*b[k]
            put(j,1,t)
            put(j,0,-t)
    return {k:v for k,v in out.items() if v}


def verify_local(Q,out,data):
    for p,m,e,r,x,y,targets in data:
        P=p**(m+e)
        for k in range(1,r+1):
            res=sum(a*pow(i*x+j*y,k,P) for (i,j),a in out.items())
            assert (res-reduce_mod(Q*targets[k],P))%P==0,(p,k)
        assert any(a%p for a in out.values())


if __name__=='__main__':
    for N in (16,32,64,128,256):
        Q,W,abc,data=seed(N)
        out=expand(Q,abc)
        verify_local(Q,out,data)
        print(N,Q.bit_length(),W.bit_length(),[(p,r) for p,m,e,r,*_ in data])
