"""All raw derivatives via the small real logarithm of a rational 2,3-unit."""
from math import factorial, comb, gcd
from local13 import seed, expand, verify_local
from joint13 import Series, arb, ctx, approximation, reference, convergent, nearest


def small_unit(N,x,y):
    for b in range(1,N+1):
        a=nearest(b*y/x)
        lam=a*x-b*y
        if abs(lam)*N<1:
            assert 0<abs(lam) and a<=2*N
            return a,b,lam
    raise ArithmeticError("increase precision")


def raw(N,half,make_seed=seed):
    Q,W,abc,data=make_seed(N)
    seed_out=expand(Q,abc)
    scale=2**N
    K=2*(N+(Q*scale*factorial(N)).bit_length()+40)
    ctx.prec=10*(W*scale*factorial(N)).bit_length()+3*K+160
    ctx.cap=N+2
    assert 100*10**7*Q*scale*factorial(N)*2**N<2**(K//2)
    goal=approximation(K,N,half)
    x,y=-arb(2).log(),-arb(3).log()
    a,b,lam=small_unit(N,x,y)
    inv,q=convergent(y/x,32*W*scale)
    s=Series([0,1],N+1)
    one=Series([1],N+1)
    T=(x*s).exp()-1
    R=(y*s).exp()-1
    S=(lam*s).exp()-1
    tp=[one]
    sp=[one]
    for j in range(1,N+1):
        tp.append(tp[-1]*T)
        sp.append(sp[-1]*S)
    current=Q*one
    rp=one
    for k in range(1,N+1):
        rp=rp*R
        current+=tp[k]*abc[0][k]+(tp[k-1]*R)*abc[1][k]+rp*abc[2][k]
    out=dict(seed_out)
    def block(t,u,coef,use_y=False):
        # (X-1)^t (X^a Y^(-b)-1)^u times optional (Y-1)
        for l in range(t+1):
            base=coef*comb(t,l)*(-1)**(t-l)
            for m in range(u+1):
                i,j=l+a*m,-b*m
                z=base*comb(u,m)*(-1)**(u-m)
                if use_y:
                    out[i,j+1]=out.get((i,j+1),0)+z
                    z=-z
                out[i,j]=out.get((i,j),0)+z
    for k in range(1,N+1):
        center=arb(3)/(2*scale*factorial(k))
        for j in range(k-1):
            basis=tp[k-j]*sp[j]
            z=nearest((Q*goal[k]-current[k]-center)/(W*basis[k]))
            block(k-j,j,W*z)
            current+=basis*(W*z)
        z=(Q*goal[k]-current[k]-center)/(W*x*lam**(k-1))
        v=nearest(q*z)*inv%q
        u=nearest(z-v*y/x)
        block(1,k-1,W*u)
        block(0,k-1,W*v,True)
        current+=sp[k-1]*(T*(W*u)+R*(W*v))
        err=(Q*goal[k]-current[k])*scale*factorial(k)
        assert abs(err-arb(3)/2)<arb(1)/10
    out={key:z for key,z in out.items() if z}
    assert gcd(Q,*out.values())==1 and sum(out.values())==Q
    assert gcd(Q,sum(i*z for (i,j),z in out.items()),sum(j*z for (i,j),z in out.items()))==1
    assert all((out.get(key,0)-seed_out.get(key,0))%W==0 for key in out.keys()|seed_out.keys())
    verify_local(Q,out,data)
    ref=reference(N,half)
    vals=[arb(0) for _ in range(N+1)]
    for (i,j),z in out.items():
        u=i*x+j*y
        term=arb(z)
        for k in range(N+1):
            vals[k]+=term
            term*=u
    errors=[]
    for k in range(1,N+1):
        err=scale*(Q*ref[k]*factorial(k)-vals[k])
        assert err>1 and err<2,(k,err)
        errors.append(err)
    print(N,'half' if half else 'gamma',a,b,K,len(out),Q.bit_length(),
          max(abs(z).bit_length() for z in out.values()),
          min(errors).str(7),max(errors).str(7),flush=True)
    return Q,out


if __name__=='__main__':
    print('N slope a b K rows bits_Q bits_coeff min_scaled_raw max_scaled_raw')
    for n in (16,32,64):
        for half in (False,True):
            raw(n,half)
