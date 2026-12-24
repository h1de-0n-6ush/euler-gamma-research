"""Universal dictionary of binary fractions, followed by purely rational row conversion."""
from fractions import Fraction as F
from math import comb, prod, gcd, isqrt
from flint import arb, ctx
from table11 import primes, check_local
from kernel14 import weights14, slope
from global10 import logp


def nearest(z):
    return (2*z.numerator+z.denominator)//(2*z.denominator)


def dictionary(N,T,b,limit,bits):
    # No input rows or target. Integer approximations to individual logarithms.
    ctx.prec=8*N+2*T+200
    scale=1<<(5*N+T)
    logs=[0]
    for j in range(1,limit+1):
        z=arb(j).log()*scale
        a=int(z.mid().floor().unique_fmpz())
        assert abs(z-a)<2
        logs.append(a)
    H=[]
    for t in range(1,T+1):
        h=-sum((-1)**k*comb(t,k)*logs[b*t+k] for k in range(t+1))
        assert h>0
        H.append(h)
    # Columns r encode the real numbers 2^(-r), independently of all source data.
    tab=[]
    for r in range(bits+1):
        z=scale>>r
        digits=[]
        for h in H:
            d=(2*z+h)//(2*h)
            z-=d*h
            assert 2*abs(z)<=h
            digits.append(d)
        tab.append(digits)
    return scale,logs,tab


def linear(rows,ps):
    c={p:0 for p in ps}
    for (q,j),a in rows.items():
        c[q]+=F(a,2)
        for p in ps:
            if p>j:
                break
            while j%p==0:
                j//=p
                c[p]-=a
    return c


def build(n,long=False):
    N=9*n
    b,T,bits=1,46*N//100,N
    if long:
        ctx.prec=128
        b,T,bits=N,int((2*N/arb(N).log()).ceil().unique_fmpz()),2*N
    limit=max(N,(b+1)*T)
    ps=primes(2*limit)
    spare=next(p for p in ps if p>limit)
    scale,logs,tab=dictionary(N,T,b,spare,bits)
    mods=[(p,p**(N//(p*p))) for p in primes(isqrt(N))]
    M=prod(P for p,P in mods)
    D=1+(1<<(2*T if long else 3*N//5))*M
    source={}
    res={}
    for q in (2,3):
        for j,w in enumerate(weights14(q,n),1):
            source[q,j]=2*(q-1)*w
            res[q,j]=sum(q*w.numerator*(M//P)*pow(w.denominator*(M//P),-1,P)
                         for p,P in mods if q*j%p)%M
    X=sum(source.values())
    r=sum(res.values())%M
    A=r+M*nearest((D*X-r)/M)
    exact={k:A*v/X for k,v in source.items()}
    rows={k:r+M*nearest((exact[k]-r)/M) for k,r in res.items()}
    rows[2,1]+=A-sum(rows.values())
    def shift(j,v):
        rows[2,j]=rows.get((2,j),0)+v
        rows[2,1]-=v
    shift(spare,M)
    c=linear(rows,ps)
    assert all(z.denominator==1 for z in c.values())
    for p,P in mods:
        if A%p==0 and c[p]%p==0:
            shift(p,M//P)

    c=linear(rows,ps)
    goal=linear(exact,ps)
    ds=[0]*T
    for p in ps:
        if p>spare:
            break
        z=F(goal[p]-c[p],M)
        # Encode each rational coefficient and each log separately.
        u=nearest(z*(1<<bits))
        v=nearest(F(logs[p]*(1<<bits),scale))
        # Product to the chosen precision. No sum of real residuals is used.
        num=nearest(F(u*v,1<<bits))
        sgn=-1 if num<0 else 1
        whole,part=divmod(abs(num),1<<bits)
        for r in range(bits+1):
            digit=whole if r==0 else (part>>(bits-r))&1
            if digit:
                for t,d in enumerate(tab[r]):
                    ds[t]+=sgn*digit*d
    for t,d in enumerate(ds,1):
        for k in range(t+1):
            shift(b*t+k,M*d*(-1)**k*comb(t,k))
    assert sum(rows.values())==A
    c=linear(rows,ps)
    assert c[spare]==-M and gcd(A,*(int(z) for z in c.values()))==1
    full=[(q,j,a) for (q,j),a in rows.items()]
    for p,P in mods:
        check_local(N,D,full,p)
        for (q,j),a in rows.items():
            if (a-res.get((q,j),0))%P:
                assert q==2 and j in (1,p)
        for k in range(6):
            assert sum((a-res.get((q,j),0))*pow(logp(q,p,N//(p*p)+8)-2*logp(j,p,N//(p*p)+8),k,(P*2**k if p==2 else P))
                       for (q,j),a in rows.items())%((P*2**k if p==2 else P))==0
    return A,source,full


if __name__=='__main__':
    print('N exact_den_bits signed_gap conversion_over_source_error')
    for n in (8,15,16,32,48,64,-4,-8,-16):
        if n==-4:
            print("long input")
        A,source,rows=build(abs(n),n<0)
        n=abs(n)
        old=slope([(q,j,arb(w.numerator)/w.denominator) for (q,j),w in source.items()])
        new=slope(rows)
        gamma=arb.const_euler()
        err=old-gamma
        ratio=abs((new-old)/err)
        assert ratio<1 and err*(-1)**(n+1)>0
        print(9*n,abs(A).bit_length(),(A*(new-gamma)).str(7),ratio.str(6),flush=True)
