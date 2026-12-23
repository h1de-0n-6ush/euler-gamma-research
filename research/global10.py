"""Check 10B. Real examples use floats. Finite-place sums are exact modulo p^h."""
from math import factorial,exp,log,fsum
from functools import lru_cache
from local06 import C
def val(x,p):
    if x==0: return 10**9
    t=0
    while x%p==0:
        t+=1
        x//=p
    return t

def inputs(L,q):
    T=L//q**val(L,q)
    for j in range(1,(q-1)*T+1):
        coef=(q-j//T-(1 if j%T else 0))*(q*(j%q==0)-1)
        yield j,coef

def arch(n):
    L=factorial(n)
    sx=sy=0.0
    for q in (2,3):
        z=[(j,c/(j*(1+exp(-L*log(q*j))))) for j,c in inputs(L,q)]
        sx+=fsum(b for j,b in z)
        sy+=fsum(b*(log(q)*0.5-log(j)) for j,b in z)
    return sx,sy/sx

@lru_cache(None)
def logp(t,p,h):
    t//=p**val(t,p)
    a=p**h
    # exp(k log(t)) for k=(p-1)p^h gives log(t) after dividing.
    m=pow(t,(p-1)*a,a*a)-1
    assert m%a==0
    return m//a*pow(p-1,-1,a)%a

def padic(n,p):
    L=factorial(n)
    m=val(L,p)
    h=m+5
    P=p**h
    assert L-1>h and L%(p-1)==0
    sx=sy=0
    for q in [2,3]:
        if p==q: continue
        for j,coef in inputs(L,q):
            if j%p==0: continue
            # scaled numerator 2Y uses log(q)/2 - log(j)
            a=pow(q*j,L,P*p)
            if p==2:
                assert (1+a)%4==2
                t=a*pow((1+a)//2,-1,P)
            else:
                t=2*a*pow(1+a,-1,P)
            u=t*coef*pow(j,-1,P)%P
            sx=(sx+u)%P
            lq=logp(q,p,h+1)
            if p==2:
                assert lq%2==0
                lq//=2
            else:
                lq=lq*pow(2,-1,P)%P
            sy=(sy+u*(lq-logp(j,p,h)))%P
    # two times the limiting X. Use guard digit before division by p
    v=sum(q*logp(q,p,h+1) for q in (2,3) if q!=p)
    assert v%p==0
    target=(-(p-1)*(v//p))%P
    c=p*C(p,0,h-1)*pow(p-1,-1,P)%P
    err=[min(h,val(t,p)) for t in (sx-target,sy-c*target,sy-c*sx)]
    assert min(err)>=m-1
    return n,p,m,h,err

if __name__=='__main__':
    print('n X Y/X (float)')
    for n in range(4,11):
        print(n,*arch(n))
    print('n p v_p(L) precision v_p(errors 2X,2Y,2Y-c*2X) capped at precision')
    for n in (5,7,8,9):
        for p in (2,3,5,7):
            if n>=p:
                print(*padic(n,p))
