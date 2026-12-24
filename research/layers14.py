"""Finite Coleman cylinders, exact Iwasawa transitions mod p^H, slope audit."""
from math import comb
from global10 import logp, val
from local06 import C
from det13 import row, det
from local13 import param


def mu(a,T,q):
    if q==2:
        return (-1)**a,2
    assert q==3 and T%3
    return int(a%3==0)-int((a-T)%3==0),1


def layers(p,q,n):
    e=2 if p==2 else 1
    H=n+e
    P=p**H
    g=5 if p==2 else 1+p
    lg=logp(g,p,H+1)
    inv=pow(lg//p**e,-1,p**n)
    last=[0]*p**n
    for a in range(1,P):
        if a%p==0:
            continue
        z,d=mu(a,P,q)
        b=(logp(a,p,H+1)//p**e)*inv%p**n
        last[b]=(last[b]+z*pow(d*a,-1,P))%P
    lq=logp(q,p,H+1)
    half=lq//2 if p==2 else lq*pow(2,-1,P)
    mass=sum(last)%P
    assert (mass+(p-1)*(lq//p))%P==0
    c=p*C(p,0,H)*pow(p-1,-1,P)%P
    slope_num=(mass*half-lg*sum(i*t for i,t in enumerate(last)))%P
    assert (slope_num-mass*c)%P==0
    def moment(b,k):
        return sum(comb(i,k)*v for i,v in enumerate(b))%P
    for j in reversed(range(n)):
        T=p**j
        coarse=[sum(last[a::T])%P for a in range(T)]
        for k in range(1,6):
            carry=sum(last[a+b*T]*sum(comb(a,k-i)*comb(b*T,i)
                      for i in range(1,k+1)) for a in range(T) for b in range(p))
            assert (moment(last,k)-moment(coarse,k)-carry)%P==0
            assert carry%p**max(0,j-max(val(i,p) for i in range(1,k+1)))==0
        last=coarse
    print(p,q,n,H,mass,slope_num)


def triples():
    from itertools import combinations
    rows={n:row(n) for n in (25,26,29,33,36,43,49,53,60,64)}
    count=0
    for i,j,k in combinations(rows,3):
        a,div=rows[i]
        b=rows[j][0]
        c=rows[k][0]
        z=abs(det(a,b,c))
        assert z%div==0 and z*2**i<12*c[0]*max(map(abs,a+b+c))
        r=b[0]//a[0]
        assert r*a[0]==b[0]
        assert (b[2]-r*a[2])%2**(param(j,2)[3]+param(i,2)[0]-2)==0
        count+=1
    print('nonconsecutive and consecutive triples checked',count)


if __name__=='__main__':
    print('p q layers precision mass numerator')
    for p,q,n in [(2,3,8),(3,2,6),(5,2,4),(5,3,4),(7,2,3),(7,3,3)]:
        layers(p,q,n)
    triples()
