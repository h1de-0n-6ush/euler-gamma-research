"""Second interval evaluation of every lattice input via shifted Euler-Maclaurin."""
import search10 as s
from search10 import arb,ctx,json,ROOT,points
from flint import fmpq
from functools import lru_cache
from fractions import Fraction as F
@lru_cache(None)
def coef(j):
    return fmpq.bernoulli(2*j)/(2*j)

@lru_cache(None)
def check_point(x,bits):
    ctx.prec=bits+200
    t=bits//6+16
    m=bits//3+32
    w=arb(x.numerator)/x.denominator
    y=w+m
    b=1/(y*y)
    poly=arb(0)
    for j in range(t-1,0,-1):
        poly=poly*b+arb(coef(j))
    rem=abs(arb(coef(t))*b**t)
    est=y.log()-1/(2*y)-b*poly+arb(0,rem)
    est-=sum(1/(w+j) for j in range(m))
    return est

def check():
    n=0
    for tag in ['grid10','mixed10','alg10']:
        for line in (ROOT/(tag+'.jsonl')).read_text().splitlines():
            r,_=json.loads(line)
            mode=r.get('mode','farey')
            bits=r['bits']
            for a,d in points(mode,r['q']):
                y=check_point(F(a,d),bits)
                ctx.prec=bits+200
                direct=(arb(a)/d).digamma()
                for k in r.get('rad',[1]):
                    scale=arb(k).sqrt()*(1<<bits)
                    l=(y*scale).floor().unique_fmpz()
                    u=(direct*scale).floor().unique_fmpz()
                    if l is None or u is None or l!=u:
                        raise ArithmeticError((a,d,bits,k))
                    n+=1
        print(tag,'cumulative floors',n,flush=True)
if __name__=='__main__':
    check()
