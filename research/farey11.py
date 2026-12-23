"""Certified finite denominator exclusion from the log table and the 11C bound only."""
from table11 import table
from flint import arb,ctx
from fractions import Fraction as F
from math import isqrt

def bracket(z,B):
    a,b,c,d=0,1,1,1
    P,Q=z.numerator,z.denominator
    while b+d<=B:
        u=P*b-Q*a
        v=Q*c-P*d
        if u==v:
            raise ArithmeticError("midpoint denominator too small")
        if u>v:
            t=min((u-1)//v,(B-b)//d)
            a,b=a+t*c,b+t*d
        else:
            t=min((v-1)//u,(B-d)//b)
            c,d=c+t*a,d+t*b
    assert c*b-a*d==1 and b<=B and d<=B and b+d>B
    return F(a,b),F(c,d)

def certify(N,digits):
    assert N>=512
    ctx.prec=3*N+256
    D,rows=table(N)
    A=sum(a for q,j,a in rows)
    z=sum(a*(arb(q).log()-2*arb(j).log()) for q,j,a in rows)/(2*A)
    scale=1<<N
    k=int((z*scale).floor().unique_fmpz())
    assert z*scale>=k and z*scale<k+1
    center=F(2*k+1,2*scale)
    radius=F(1,2*scale)+F(20,isqrt(3**(N+1)))
    lo,hi=bracket(center,10**digits)
    gap=min(center-lo,hi-center)-radius
    assert gap>0
    t=1
    while F(1,10**t)>=gap: t+=1
    print("N",N,"B=10^",digits,"strict lower bound 10^-",t)
    print("lower",lo)
    print("upper",hi)
    print("floor(2^N * Z_N)",k)

if __name__=="__main__":
    certify(512,55)
    certify(1024,110)
    certify(2048,230)
