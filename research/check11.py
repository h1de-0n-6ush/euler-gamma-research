from table11 import table,primes,logp,val
from flint import ctx,arb,acb
from math import comb
ctx.prec=2048
euler=arb.const_euler()
c3=3*acb.stieltjes(2).real+6*euler*acb.stieltjes(1).real+2*euler**3

def check(N):
    D,rows=table(N)
    X=sum(a for q,j,a in rows)
    data=[(a,arb(q).log()/2-arb(j).log()) for q,j,a in rows]
    u,v,w=[sum(a*t**k for a,t in data)/X for k in (1,2,3)]
    err=u-euler
    diff=w-3*u*v+2*u**3-c3
    sign=[-1,1,1,1,1,1,1,-1,-1,-1,-1,-1][N%12]
    assert sign*err>0
    R=1/(arb(3).sqrt()**(N+1))
    if N>=512:
        assert R/(500*N*N)<abs(err) and abs(err)<20*R
    return sign,abs(err).str(6),abs(diff).str(6)

if __name__=="__main__":
    assert 40**2*512**4*(513)**4*3**513<4**512
    # The coefficient a is zero for N=0,6 mod 12, so the sign uses b.
    for N in [512+i for i in range(12)]:
        print(N,*check(N),flush=True)
    for p in (2,3,5,7,11,13,17,19):
        t=sum(q*logp(q,p,9) for q in [2,3] if q!=p)
        print("p and valuation of limiting X",p,val(t,p)-1)
