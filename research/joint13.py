"""Construct and audit simultaneous signed moments on 2^i 3^j. No zeta in construction."""
from math import factorial, gcd, log
from local13 import seed, expand, verify_local
from table11 import weights
from flint import arb, ctx, arb_series as Series
from fixed12 import nearest


def approximation(K,n,half):
    # Unrounded Taylor rows of 11B, transformed to raw moments using Arb.
    raw=[arb(0) for _ in range(n+1)]
    logs=[None]+[arb(j).log() for j in range(1,K+2)]
    for q in (2,3):
        for j,b in enumerate(weights(q,K),1):
            z=arb(2*(q-1)*b.numerator)/b.denominator
            u=logs[q]/2-logs[j]
            for i in range(n+1):
                raw[i]+=z
                z*=u
    mass=-2*arb(18).log()
    vals=[arb(1)]+[raw[i]/(mass*factorial(i)) for i in range(1,n+1)]
    f=Series(vals,n+1)
    if half:
        f*=Series([0,arb(1)/2-vals[1]],n+1).exp()
    return f


def reference(n,half):
    # Deflated zeta for independent checking, only called after integers are fixed.
    s=Series([0,1],n+2)
    h=1+s*(1+s).zeta(deflate=True)
    even=Series([0],n+2)
    for q in (2,3):
        u=s*(arb(q).log()/2)
        even+=2*(q-1)*((-u).exp()-u.exp())
    ref=h*(even/s)/(-2*arb(18).log())
    if half:
        ref*=((arb(1)/2-arb.const_euler())*s).exp()
    return ref


def convergent(theta,limit):
    p0,p,q0,q=0,1,1,0
    z=theta
    while q<limit:
        c=int(z.floor().unique_fmpz())
        p0,p,q0,q=p,p0+c*p,q,q0+c*q
        z=1/(z-c)
    assert abs(theta-p/arb(q))*q*q<1
    return pow(p,-1,q),q


def build(N,half):
    Q,W,(a,b,c),data=seed(N)
    d=int(N/log(N))
    scale=2**N*factorial(d)
    K=2*(N+(Q*scale).bit_length()+40)
    ctx.prec=10*(W*scale).bit_length()+3*K+160
    ctx.cap=N+2
    # Conservative uniform proxy error, also valid for the translated target.
    assert 100*10**7*Q*scale*2**N < 2**(K//2)
    goal=approximation(K,N,half)
    s=Series([0,1],N+1)
    x,y=-arb(2).log(),-arb(3).log()
    theta=y/x
    inv,q=convergent(theta,32*W*scale)
    T=(x*s).exp()-1
    R=(y*s).exp()-1
    one=Series([1],N+1)
    current=Q*one
    tx=ry=one
    for k in range(1,N+1):
        mixed=tx*R
        tx=tx*T
        ry=ry*R
        current+=tx*a[k]+mixed*b[k]+ry*c[k]
        center=arb(3)/(2*scale)
        z=(Q*goal[k]-current[k]-center)/(W*x**k)
        j=(nearest(q*z)*inv)%q
        i=nearest(z-j*theta)
        a[k]+=W*i
        b[k]+=W*j
        current+=tx*(W*i)+mixed*(W*j)
        assert abs(scale*(Q*goal[k]-current[k])-arb(3)/2)<arb(1)/10
    return Q,W,(a,b,c),data,d,scale,q,K


def audit(N,half):
    Q,W,abc,data,d,scale,q,K=build(N,half)
    out=expand(Q,abc)
    assert sum(out.values())==Q and gcd(Q,*out.values())==1
    a,b,c=abc
    assert gcd(Q,a[1],b[1])==1
    verify_local(Q,out,data)
    true=reference(N,half)
    raw=[arb(0) for _ in range(N+1)]
    for (i,j),co in out.items():
        u=-i*arb(2).log()-j*arb(3).log()
        val=arb(co)
        for k in range(N+1):
            raw[k]+=val
            val*=u
    errors=[]
    for k in range(1,N+1):
        gap=(Q*true[k]-raw[k]/factorial(k))*scale
        assert gap>1 and gap<2,(k,gap)
        if k<=d:
            assert gap*factorial(k)<2*factorial(d)
        errors.append(gap)
    print(N,'half' if half else 'gamma',d,K,len(out),Q.bit_length(),q.bit_length(),
          max(abs(z).bit_length() for z in out.values()),sum(r for _,_,_,r,*_ in data),
          min(errors).str(6),max(errors).str(6),flush=True)


if __name__=='__main__':
    print('N slope d K rows bits_Q bits_grid bits_max local_count min_scaled max_scaled')
    for N in (16,32,64):
        for half in (False,True):
            audit(N,half)
