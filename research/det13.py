"""Three-row test for the signed slope 1/2. Exact integer determinants."""
from math import gcd,prod
from local13 import seed, param
from joint13 import arb,ctx,convergent,nearest


def row(N):
    Q,W,(a,b,c),data=seed(N)
    ctx.prec=12*(W.bit_length()+N)+200
    x,y=-arb(2).log(),-arb(3).log()
    inv,q=convergent(y/x,32*W*2**N)
    z=(arb(Q)/2-x*a[1]-y*b[1]-arb(3)/2**(N+1))/(W*x)
    j=nearest(q*z)*inv%q
    i=nearest(z-j*y/x)
    A,B=a[1]+W*i,b[1]+W*j
    assert gcd(Q,A,B)==1
    gap=2**N*(arb(Q)/2-A*x-B*y)
    assert 1<gap<2
    div=prod(p**(m+2*e-param(N,p)[1]) for p,m,e,*_ in data)
    return (Q,A,B),div


def det(u,v,w):
    a,b,c=u
    d,e,f=v
    g,h,i=w
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


if __name__=='__main__':
    print('start triples nonzero min_div_bits max_det_bits')
    for start in (25,48,80):
        rows=[row(k) for k in range(start,start+10)]
        bits=[]
        for i in range(8):
            u,v,w=[z[0] for z in rows[i:i+3]]
            d=abs(det(u,v,w))
            assert d%rows[i][1]==0
            assert d*2**(start+i)<12*w[0]*max(map(abs,u+v+w))
            bits.append(d.bit_length())
        print(start,len(bits),sum(x>0 for x in bits),rows[0][1].bit_length(),max(bits))
