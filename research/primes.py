from math import isqrt
def residue(p):
    a,b,c=1,-1,0
    for n in range(p-1):
        a,b,c=((a+2*b+c)%p,(a*n**3+b*(1-3*n*n)+c*(3*n+2))%p,(3*a*(n*n-1)*(n*n+n+1)-b*(n+1)*(8*n*n+n+5)+6*c*n*(n+1))%p)
    return (a+2*b+c)%p
primes=[p for p in range(2,10001) if all(p%i for i in range(2,isqrt(p)+1))]
print(len(primes),primes[-1],[(p,r) for p in primes if (r:=residue(p))!=1][:10])
