"""Run python check06.py. SymPy and mpmath are required."""
import math
from math import comb,prod,factorial
from fractions import Fraction as Q
import mpmath as mp
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
from local06 import coeff, v, cert, moments

def determinant_tests():
    total=0
    for p in (2,3,5,7,11):
        B=p*cert(p,4)
        r=p+1
        delta=(p-1)*r-B
        assert delta%p
        for d in range(1,10):
            x,y=r,1
            cols=[]
            for j in range(d+1):
                cols.append([x**(d-i)*y**i for i in range(d+1)])
                x,y=x+B*y,p*y
            mat=Matrix(cols).T
            expected=delta**comb(d+1,2)*p**comb(d+1,3)*prod(((p**h-1)//(p-1))**(d+1-h) for h in range(1,d+1))
            assert mat.det()==expected
            if d<=6:
                sm=smith_normal_form(mat,domain=ZZ)
                assert [v(abs(int(sm[i,i])),p) for i in range(d+1)]==[comb(i,2) for i in range(d+1)]
            total+=1
    print(total,'determinants, 30 Smith tests passed')
def counter(p,n=65):
    b=[1,0]
    for j in range(1,n): b.append(p*j*(b[-2]-b[-1]))
    c=[1]
    for j in range(n):c.append(c[-1]*p**p*(1-p*j))
    a=[sum(comb(j,i)*b[i]*c[j-i] for i in range(j+1)) for j in range(n+1)]
    # Check G'=G+(p^p-1)G/[(1+p^(p+1)t)(1+pt)] independently
    h=[a[j+1]-a[j] for j in range(n)]
    for j in range(n):
        assert h[j]+(p+p**(p+1))*j*h[j-1]+p**(p+2)*j*(j-1)*h[j-2]==(p**p-1)*a[j]
        assert a[j]%p**((j+1)//2)==0
    z=[((p-1 if j==0 else 0)-h[j]) for j in range(n)]
    assert all(x%p==0 for x in z)
    assert sum(z)//p==1-a[n]//p
    assert (sum(z)//p-1)%p**31==0

def real():
    mp.mp.dps=80
    # Exponential integral branch via a convergent series
    for z in (mp.mpf('0.25'),mp.mpf(1),mp.mpf(5)):
        for side in [-1,1]:
            s=-z+side*mp.j*mp.mpf('1e-65')
            branch=-mp.euler-mp.log(z)-side*mp.j*mp.pi-mp.fsum(z**k/(k*mp.factorial(k)) for k in range(1,220))
            assert abs(mp.e1(s)-branch)<mp.mpf('1e-58')
    # Substitute t=(1-y^2)/2, (y^2-1)/2 for the branch endpoint and the tail
    a=mp.quad(lambda y:2*(1-y*mp.exp(-(1-y*y)/2))/(1-y*y) if y!=1 else mp.mpf(2),[0,1])-mp.e1(mp.mpf('.5'))
    b=mp.quad(lambda y:2/(1+y*y),[0,1,mp.inf])
    m=mp.quad(lambda y: 2*(1-y*mp.exp(-(y*y-1)/2))/(y*y-1) if y!=1 else mp.mpf(0),[1,2,6,mp.inf])
    assert max(abs(x-mp.euler-mp.log(2)) for x in [a,m])<mp.mpf('1e-55')
    assert abs(b-mp.pi)<mp.mpf('1e-55')
    print('lateral mean',mp.nstr(a,25),'imaginary magnitude',mp.nstr(b,25))
    for p in [2,3,5,7]:
        A=mp.mpf(p-1)/p
        s=mp.quad(lambda t:(mp.exp(-A*t**p)-mp.exp(-t))/t,[0,1,2,5,mp.inf])
        assert abs(mp.log(A)+p*s-(p-1)*mp.euler)<mp.mpf('1e-50')
        B=mp.mpf(p)**(p+1)
        def hp(t):
            return ((1+B*t)/(1+p*t))**(mp.mpf(1)/p)*(B/p-1)/((1+B*t)*(1+p*t))
        yy=mp.quad(lambda t:((p-1)*mp.exp(-t)-hp(t))/p,[0,1/B,1,mp.inf])
        assert abs(yy)<mp.mpf('1e-55')
    print('real endpoint and counterexample integrals passed')
if __name__=='__main__':
    assert __debug__
    for p in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]:
        counter(p)
    print('15 local counterexamples passed')
    determinant_tests()
    real()

def pure_sector():
    from local06 import cutoff,red
    for p in (2,3,5,7,11):
        k=8
        n=cutoff(p,k)
        c=coeff(p,1,n)
        a=Q(p-1,p)
        for j in range(2*p+3):
            t=sum(c[i]*prod(range(i+1,i+j+1)) for i in range(n))
            q=(j+1)//p
            exp=Q(factorial(q-1),p)/a**q if (j+1)%p==0 else Q(0)
            assert t%(p**k)==red(exp,p,k)
    print('pure moments passed for primes 2,3,5,7,11')
if __name__=='__main__':pure_sector()
