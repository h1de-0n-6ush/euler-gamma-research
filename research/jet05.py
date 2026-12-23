"""Exact rational jets, double precision checks and numerical Binet integral."""
from fractions import Fraction as Q
from math import prod,log
from functools import lru_cache
import csv
import mpmath as mp

@lru_cache(None)
def Hpow(k):
    if k==0:return Q(1)
    return Hpow(k-1)+sum((Q(1,j) for j in range(2**(k-1)+1,2**k+1)),Q(0))
def base(k):return Hpow(k)-Q(1,2**(k+1))
def weight(m,j):
    return Q((-1)**(m-j)*4**(j*(j+1)//2),prod(4**k-1 for k in range(1,j+1))*prod(4**k-1 for k in range(1,m-j+1)))
def jets(m):
    w=[weight(m,j) for j in range(m+1)]
    assert sum(w)==1
    for k in range(1,m+1):
        assert sum(w[j]*Q(1,4**(j*k)) for j in range(m+1))==0
    mu=sum(j*v for j,v in enumerate(w))
    assert mu==m+sum(Q(1,4**k-1) for k in range(1,m+1))
    a,b=(sum(v*base(j+r) for j,v in enumerate(w)) for r in (0,1))
    return mu,a,b,a+mu*(a-b)
def v2(a):
    def val(n):return (n&-n).bit_length()-1
    assert a
    return val(a.numerator)-val(a.denominator)
def real(q):return mp.mpf(q.numerator)/q.denominator
def error(m,r):
    f=lambda t: 2*t**(2*m+1)/mp.expm1(2*mp.pi*t)/mp.fprod(t*t+4**(j+r) for j in range(m+1)) if t else mp.mpf(0)
    return mp.quad(f,[0,1,3,8,20,mp.inf])
def test(M=12):
    prev=None
    with open('jet05.csv','w',newline='',encoding='utf-8') as file:
        out=csv.writer(file)
        out.writerow(['m','N','accuracy_digits','denominator_digits','log_den/N','v2_R','v2_R_step','log10_scaled_error','ratio_F_U'])
        for m in range(1,M+1):
            mu,a,b,r=jets(m)
            assert [v2(x) for x in [mu,a,b,r,b-a,r+b-a]]==[2,-1,-2,-1,-2,-2]
            dv=v2(r-prev) if prev else None
            prev=r
            prec=90+int(m*(m+1)*log(2,10))
            chk=[]
            for digits in (prec,prec+50):
                with mp.workdps(digits):
                    E=mp.euler-real(r)
                    U=real(b-a)-mp.log(2)
                    assert E>0 and U>0
                    assert mp.euler-real(a)+real(mu)*mp.log(2)>0
                    if digits==prec and m<=7:
                        for shift,x in [(0,a),(1,b)]:
                            direct=mp.euler+(real(mu)+shift)*mp.log(2)-real(x)
                            integral=error(m,shift)
                            assert abs(direct/integral-1)<mp.mpf('1e-38')
                    chk.append((mp.nstr(E,35),mp.nstr(U,35)))
                    accuracy=float(-mp.log10(E))
                    ratio=float((E-U)/U)
            assert chk[0]==chk[1]
            D=log(r.denominator,10)
            N=2**(m+1)
            out.writerow([m,N,round(accuracy,7),int(D)+1,round(D*log(10)/N,8),v2(r),dv,round(D-accuracy,7),round(ratio,8)])
            print(m,N,round(accuracy,3),int(D)+1,dv,round(ratio,5))
if __name__=='__main__':test()
