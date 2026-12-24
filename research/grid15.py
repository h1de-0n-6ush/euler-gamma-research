"""Exact shifts, modular prime survival, independent real-error check."""
from fractions import Fraction as F
from math import factorial, isqrt, prod
from flint import arb, ctx
from integer14 import harmonic
from table11 import primes


def params(n):
    L=1<<((isqrt(n-1)+1)+2*(n-1).bit_length())
    D=[(-1)**(n-j)*factorial(n-j)*factorial(n+j)//(2*j*j) for j in range(1,n+1)]
    return L,D


def rational(n,u):
    L,D=params(n)
    h=harmonic(n*n)
    w=[F((j*j*L-u)**(n-1),d*L**(n-1)) for j,d in enumerate(D,1)]
    assert sum(w)==1
    for z in (1,3):
        assert sum(a/(z+j*j) for j,a in enumerate(w,1))==F(z*L+u,L)**(n-1)/prod(z+j*j for j in range(1,n+1))
    def h0(k):
        return h[k]-F(1,2*k)
    return sum(a*(2*h0(j)-h0(j*j)) for j,a in enumerate(w,1))


def sweep(n):
    L,D=params(n)
    retained=[1]*(n*n)
    tests=0
    for p in primes(n*n):
        if p<=2*n:
            continue
        vals=[0]
        for k in range(1,n*n//p+1):
            vals.append((vals[-1]+pow(k,-1,p))%p)
        coeff=[vals[j*j//p]*pow(d,-1,p)%p for j,d in enumerate(D,1)]
        residues=[sum(c*pow(j*j*L-u,n-1,p) for j,c in enumerate(coeff,1))%p for u in range(p)]
        assert residues.count(0)<=n-1
        for u in range(n*n):
            if residues[u%p]:
                retained[u]*=p
        tests+=1
    for u in range(n*n):
        R=rational(n,u)
        assert prod(p for p in primes(n*n) if p>2*n and R.denominator%p==0)==retained[u]
    print(n,tests,n*n,retained.index(max(retained)),min(retained).bit_length(),max(retained).bit_length())


def saddle(n):
    ctx.prec=12*n+256
    y=arb(4)
    for _ in range(8):
        y-=(y-y.atan()-arb.pi())*(1+1/y**2)
    assert abs(y-y.atan()-arb.pi())<arb('1e-60')
    factor=(1+y*y)**n*arb(n).sqrt()*y/(4*arb.pi().sqrt())
    results=[]
    for u in (0,n*n-1):
        r=rational(n,u)
        gap=arb.const_euler()-arb(r.numerator)/r.denominator
        assert gap>0
        results.append((gap*factor).str(7))
    print(n,*results)


def zero_scan(stop):
    # Count upper-half primes that really disappear at the unshifted point.
    candidates=missed=0
    examples=[]
    ps=primes(stop**2)
    for n in range(6,stop+1):
        _,D=params(n)
        R=rational(n,0)
        for p in ps:
            if p>n*n:
                break
            if p<=n*n//2:
                continue
            candidates+=1
            start=isqrt(p)+1
            tail=sum(pow(j,2*n-2,p)*pow(D[j-1],-1,p) for j in range(start,n+1))%p
            assert (tail!=0)==(R.denominator%p==0)
            if not tail:
                missed+=1
                if len(examples)<6:
                    examples.append((n,p))
    print('zero scan',stop,candidates,missed,examples)


if __name__=='__main__':
    print('n primes shifts best_u min_bits max_bits')
    for n in (6,9,12,16,21):
        sweep(n)
    print('n scaled_zero scaled_last (numerical saddle)')
    for n in (8,16,32,64,96):
        saddle(n)
    zero_scan(96)
