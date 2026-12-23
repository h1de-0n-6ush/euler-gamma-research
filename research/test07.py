"""Independent arithmetic checks for the Newton derivative and its cluster set."""
from newton07 import *
from local06 import red
import csv
import mpmath as mp
def auxiliary(N):
    # independent normalized even and odd truncation recurrence
    c,a,s,L=Q(0),Q(1),Q(0),Q(0)
    for k in range(N+1):
        b=4*c*(1-4*k)/(2*k+1)
        yield k,c,a,s,L,L+32*s/a,L+(32*s+8*c/(2*k+1))/(a+b)
        j=k+1
        u=-(4*j-1)/((5-4*j)*(3-4*j)*(1+16*c))
        c1=-j*(1-2*(4*j-1)*c/((2*j-1)*(1+16*c)))/(4*j+1)
        a1=1+4*j*u*(a+b)
        s1=j*u*(4*s+2*k*a/(16*k*k-1)-c*(1-4*k)/((2*k+1)*(3-4*j)))
        L+=Q(16*k,1-16*k*k)
        c,a,s=c1,a1,s1
def test_aux(N=300):
    allrat=list(table(2*N+1))
    assert len(allrat)==2*N+2
    scaled=[]
    for k,c,a,s,L,E,O in auxiliary(N):
        for j,r in [(2*k,E),(2*k+1,O)]:
            n,D,P,V,R=allrat[j]
            assert n==j and V/P==r
            assert val(P)==-k-val(factorial(2*k))
        assert val(a-1)>=2
        assert val(s)>=0
        scaled.append([red(x,2,24) for x in (c-k*(1+2*k),s-k*(k-1),O/8-(5*k*k-4*k),E,O)])
    for i,xx in enumerate(scaled):
        for j in range(i):
            yy=scaled[j]
            h=val(i-j)
            for l,e in enumerate([3,1,3]):
                assert val(xx[l]-yy[l])>=h+e,(l,i,j)
            if h>0:
                assert val(xx[3]-yy[3])==h+3
            if i%2 and j%2:
                assert val(xx[4]-yy[4])>=6
                if h>=2:assert val(xx[4]-yy[4])==h+4
    print('independent recurrences and all pairs through k=',N,'OK')
def real_table(K=15):
    mp.mp.dps=75
    d0,d1=mp.mpf(0),mp.mpf(1)
    P,V,D,B,H=mp.mpf(0),mp.mpf(0),mp.mpf(0),mp.mpf(1),mp.mpf(0)
    targets={2**h+t for h in range(2,K+1) for t in [0,3]}
    exact={n:r for n,_,_,_,r in table(130) if n in targets}
    with open('real07.csv','w',encoding='utf8',newline='') as f:
        w=csv.writer(f);w.writerow(['N','D_0','log_derivative_half','R_N','R_minus_gamma'])
        for n in range(2**K+4):
            if n:D+=(-1)**(n-1)*d1/n
            P+=B*d1;V+=H*d1
            if n in targets:
                r=(D+V/P)/2
                if n in exact:assert abs(r-mp.mpf(exact[n].numerator)/exact[n].denominator)<mp.mpf('1e-60')
                w.writerow([n]+[mp.nstr(x,21) for x in (D,V/P,r,r-mp.euler)])
            B,H=B*(mp.mpf('.5')-n)/(n+1),(B+H*(mp.mpf('.5')-n))/(n+1)
            d0,d1=d1,(-4*n*d1-2*n*d0)/(1+2*n)
    print('real table through',max(targets))
def balls(K=14):
    # All operations below are in Z/2^K, without any divisions by 2
    mod=1<<K
    def inv(q):return pow(q,-1,mod)
    c,a,s,L=0,1,0,0
    even=set();odd=set();other=set()
    for k in range(1<<(K-2)):
        b=4*c*(1-4*k)*inv(2*k+1)%mod
        E=(L+32*s*inv(a))%mod
        O=(L+(32*s+8*c*inv(2*k+1))*inv(a+b))%mod
        if k%2==0:even.add(E);other.add(O)
        else:odd.add(O)
        j=k+1
        u=-(4*j-1)*inv((5-4*j)*(3-4*j)*(1+16*c))
        c1=-j*(1-2*(4*j-1)*c*inv((2*j-1)*(1+16*c)))*inv(4*j+1)%mod
        a1=(1+4*j*u*(a+b))%mod
        s1=j*u*(4*s+2*k*a*inv(16*k*k-1)-c*(1-4*k)*inv((2*k+1)*(3-4*j)))%mod
        L=(L+16*k*inv(1-16*k*k))%mod
        c,a,s=c1,a1,s1
    assert even==set(range(0,mod,16)) and odd==set(range(8,mod,64)) and other<=even
    print('mod',mod,'even and odd half-log-derivative image sizes:',len(even),len(odd))
if __name__=='__main__':
    assert __debug__
    test_aux()
    balls(17)
    real_table()
