"""Newton interpolation of the odd Gaussian reciprocal moments. Use Python 3."""
from fractions import Fraction as Q
from math import comb, prod, factorial
from local06 import C
from functools import lru_cache

def val(r):
    r=Q(r)
    if not r:return float("inf")
    def v(n):return (n & -n).bit_length()-1
    return v(r.numerator)-v(r.denominator)

def data(N,M=2,j=1,u=1):
    # d_n=Delta^n f(0), f(k)=u^k / product(j+iM, i<k)
    x,y=Q(0),Q(1)
    for i in range(N+1):
        yield y
        x,y=y,((u-j-2*M*i)*y-M*i*x)/(j+M*i)

def evaluate(N,z,M=2,j=1,u=1):
    a,b=Q(1),Q(0)
    P,V=Q(0),Q(0)
    for i,d in enumerate(data(N,M,j,u)):
        P+=d*a
        V+=d*b
        a,b=a*(z-i)/(i+1),(a+b*(z-i))/(i+1)
    return P,V

def ratio(N,z):
    P,V=evaluate(N,z)
    return V/P

def table(N):
    z=Q(1,2)
    a,b,D=Q(1),Q(0),Q(0)
    P,V=Q(0),Q(0)
    for i,d in enumerate(data(N)):
        if i:
            D+=(-1)**(i-1)*d/i
        P+=d*a
        V+=d*b
        if P:yield i,D,P,V,(D+V/P)/2
        a,b=a*(z-i)/(i+1),(a+b*(z-i))/(i+1)
def test():
    for i,d in enumerate(data(2000)):
        if i==1:assert d==0
        elif i%2==0:assert val(d)==i//2
        else:assert val(d)==i//2+3+val(i//2)
    for M in (2,3,5,6,10,30):
        for j in range(1,M):
            from math import gcd
            if gcd(j,M)>1:continue
            f=Q(1)
            ar=list(data(13,M,j,j))
            for k in range(14):
                assert sum(comb(k,i)*ar[i] for i in range(k+1))==f
                f*=Q(j,j+k*M)
    L=Q(C(2,0,64))
    assert ratio(3,Q(1,2))==Q(-8,207)
    ref=[ratio(i,Q(1,2)) for i in range(13)]
    for i,D,P,V,R in table(1024+12):
        h=max(0,i.bit_length()-1)
        t=i-(1<<h)
        if h>=4 and t<=12:
            assert val(D-2*L)>=min(63,(i+1)//2-h-1)
            if h>=7:
                assert val(V/P-ref[t])>=h-2,(h,t,val(V/P-ref[t]))
            if t in [0,3]:
                print(h,t,float(R),val(R-L-ref[t]/2),val(P),val(V/P))
if __name__=='__main__':test()


