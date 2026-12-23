"""Check both Farey certificates against Euler-Maclaurin, using exact rationals."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'.deps10'))
from flint import fmpq


def interval():
    n = 4096
    order = 2048
    scale = 1 << 14000
    def floor(x):
        return int(x.numerator)*scale//int(x.denominator)
    # Sum with outward rounding in units 1/scale.
    lower = floor(fmpq.harmonic(n)-fmpq(1,2*n))
    for j in range(1,order):
        lower += floor(fmpq.bernoulli(2*j)/(2*j*n**(2*j)))
    omitted = abs(fmpq.bernoulli(2*order))/(2*order*n**(2*order))
    assert omitted*scale < 1
    # log(n)=12 log(2)=24 atanh(1/3), bound the positive tail geometrically.
    power = 3
    L = 4500
    for j in range(L):
        lower += (-24*scale)//((2*j+1)*power)
        power *= 9
    assert 27*scale < (2*L+1)*power
    return Q(lower-2,scale),Q(lower+order+L+1,scale)


if __name__ == '__main__':
    lo,hi = interval()
    records = Path(__file__).with_name('farey12.txt').read_text(encoding='utf8').splitlines()
    assert len(records)==8
    for offset,bits,digits,exponent in ((0,3800,560,1125),(4,13600,2000,4005)):
        k,left,right = [Q(x.split()[1]) for x in records[offset+1:offset+4]]
        assert k.denominator==1 and left < lo < hi < right
        a,b = left.numerator,left.denominator
        c,d = right.numerator,right.denominator
        B = 10**digits
        assert max(b,d)<=B<b+d and b*c-a*d==1
        gap = min(lo-left,right-hi)
        assert gap > Q(1,10**exponent)
        # k is the proxy's floor, not necessarily the floor for gamma.
        if offset:
            assert abs((lo+hi)/2-k/(1<<bits)) < Q(10,1<<bits)
        print("Verified by exact rational enclosure",digits,exponent)
