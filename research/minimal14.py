"""Exact local costs at finite precision, followed by the 13C archimedean lift."""
from fractions import Fraction as F
from math import factorial, prod, isqrt, gcd
from global10 import val
from local13 import param, moments, primes, reduce_mod, expand, verify_local
from raw13 import raw


def vp(z,p):
    return val(z.numerator,p)-val(z.denominator,p)


def diagonal(c,u):
    # Row k is the value of D(D-u)...(D-(k-1)u) at zero.
    row=list(c)
    for j in range(len(c)-1):
        row=[b-j*u*a for a,b in zip(row,row[1:])]
        yield row[0]


def cost(ts,u,p,m):
    return max([0]+[k*val(u,p)+val(factorial(k),p)-vp(t,p)
                    for k,t in enumerate(ts,1) if vp(t,p)<m])


def optimal(N):
    places=[]
    Q=W=1
    for p in primes(isqrt(N)):
        m,d,h,old,r=param(N,p)
        x,y,c=moments(p,m,h,m+old,r)
        u,v=(x,y) if val(x,p)==d else (y,x)
        ts=list(diagonal(c,u))
        e=cost(ts,u,p,m)
        if p==2:
            a=min(r,m-1)
            assert e==a+val(factorial(a),2)
        elif d==1:
            assert e<=h
        assert 0<=e<=old
        places.append((p,m,e,r,x,y,c,u,v,ts))
        Q*=p**e
        W*=p**(e+m)
    abc=[[0]*(N+1) for _ in range(3)]
    data=[]
    for p,m,e,r,x,y,c,u,v,ts in places:
        data.append((p,m,e,r,x,y,c))
        P=p**(m+e)
        f=W//P*pow(W//P,-1,P)
        abc[1 if u==x else 0][1]+=f
        falling=1
        for k,t in enumerate(ts,1):
            falling*=v-(k-1)*u
            z=F((Q*t if vp(t,p)<m else 0)-falling,u**k*factorial(k))
            assert vp(z,p)>=0
            abc[0 if u==x else (1 if k==1 else 2)][k]+=f*reduce_mod(z,P)
    abc=[[a%W for a in row] for row in abc]
    return Q,W,abc,data


def dyadic():
    # Recompute the target to one high precision and test every smaller cutoff.
    _,u,c=moments(2,35,1,90,32)
    ts=list(diagonal(c,u))
    assert [vp(t,2) for t in ts]==list(range(1,33))
    for r in range(1,33):
        for m in range(1,35):
            a=min(r,m-1)
            assert cost(ts[:r],u,2,m)==a+val(factorial(a),2)
    print('dyadic cutoffs',32*34)


if __name__=='__main__':
    dyadic()
    print('N original_Q_bits minimum_Q local_exponents')
    for N in (16,25,32,48,64,100,128,256):
        Q,W,abc,data=optimal(N)
        assert gcd(Q,abc[0][1],abc[1][1])==1
        verify_local(Q,expand(Q,abc),data)
        old=prod(p**param(N,p)[3] for p,*_ in data)
        print(N,old.bit_length(),Q,[z[2] for z in data])
    print('N slope a b K rows bits_Q bits_coeff min_scaled_raw max_scaled_raw')
    for N in (16,32,64):
        for half in (False,True):
            raw(N,half,optimal)
