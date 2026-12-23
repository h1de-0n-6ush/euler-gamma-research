"""Two-prime approximation with prescribed denominator and signed distance."""
from math import prod, isqrt, gcd
from correct12 import ctx, arb, primes, proxy
from global10 import val, logp
from local06 import C


def local(N):
    ps = primes(isqrt(N))
    d = {p: (2 if p==2 else 1 if p==3 else min(val(2**(p-1)-1,p),val(3**(p-1)-1,p))) for p in ps}
    Q = 2**N*prod(p**d[p] for p in ps if p!=2)
    W = Q*prod(p**(N//(p*p)) for p in ps)
    a = b = 0
    checks = []
    for p in ps:
        h = N//(p*p)+val(Q,p)
        P = p**h
        x,y = logp(2,p,h),logp(3,p,h)
        z = Q*p*C(p,0,h-1)*pow(p-1,-1,P)%P
        v = p**d[p]
        assert x%v==y%v==z%v==0
        if (x//v)%p:
            i,j = ((z-y)//v)*pow(x//v,-1,P//v)%(P//v),1
        else:
            i,j = 1,((z-x)//v)*pow(y//v,-1,P//v)%(P//v)
        f = W//P*pow(W//P,-1,P)
        a += i*f
        b += j*f
        checks.append((x,y,z,P))
    return Q,W,a%W,b%W,checks


def nearest(t):
    k = int((t+arb(1)/2).mid().floor().unique_fmpz())
    assert abs(t-k)*100<51
    return k


def test(N):
    Q,W,a,b,checks = local(N)
    ctx.prec = 12*W.bit_length()+256
    x,y = arb(2).log(),arb(3).log()
    theta = y/x
    scale = 2**N
    t = theta
    h0,h,k0,k = 0,1,1,0
    while k < 16*W*scale:
        digit = int(t.floor().unique_fmpz())
        h0,h,k0,k = h,h0+digit*h,k,k0+digit*k
        t = 1/(t-digit)
    assert abs(theta-h/arb(k))*k*k < 1
    K = N+Q.bit_length()+12
    approx = proxy(K)
    for label,target in [('gamma',approx),('half',arb(1)/2)]:
        r = (Q*target-a*x-b*y-arb(3)/(2*scale))/(W*x)
        j = nearest(k*r)*pow(h,-1,k)%k
        i = nearest(r-j*theta)
        u,v = a+i*W,b+j*W
        assert gcd(Q,u,v)==1
        assert all((u*xx+v*yy-zz)%mod==0 for xx,yy,zz,mod in checks)
        err = scale*(Q*target-u*x-v*y)
        assert 100*abs(err-arb(3)/2)<11
        assert Q*scale*6*100 < 2**K
        print(N,label,Q.bit_length(),W.bit_length(),k.bit_length(),
              max(abs(u),abs(v)).bit_length(),err.str(8))


if __name__=='__main__':
    print("N target bits_Q bits_W bits_convergent bits_coeff scaled_proxy_gap")
    for n in [16,32,64,128,256]:
        test(n)
