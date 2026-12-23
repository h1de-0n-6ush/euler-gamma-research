"""Certify the 2-adic cost of reproducing a prefix of local derivatives."""
from math import factorial
from local13 import moments
from global10 import val


def run(r):
    m=r+1
    x,y,c=moments(2,m,1,2*m+3,r)
    assert val(y,2)==2
    stir=[1]
    exps=[]
    for k in range(1,r+1):
        stir=[0]+[stir[i-1]-(k-1)*(stir[i] if i<k else 0) for i in range(1,k+1)]
        z=sum(stir[i]*c[i]/y**i for i in range(1,k+1))/factorial(k)
        e=val(z.denominator,2)-val(z.numerator,2)
        emax=k+val(factorial(k),2)
        assert e<=emax+1
        if k%2==0:
            assert e==emax
        exps.append(e)
    assert max(exps)==r+val(factorial(r),2)
    print(r,m,max(exps))


if __name__=='__main__':
    print("order precision minimum_v2")
    for r in (2,4,8,12,16,24,32,48,64):
        run(r)
