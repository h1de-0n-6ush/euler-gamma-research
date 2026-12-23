"""Exact prime coefficients and minimal denominators without enlarging support."""
from math import gcd, isqrt
from correct12 import arb, ctx, correct, numerator, proxy, table, primes, check_local


def factors(rows,A):
    c = {}
    for q,j,a in rows:
        c[q] = c.get(q,0)+a
        d = 2
        while d*d <= j:
            while j%d == 0:
                j //= d
                c[d] = c.get(d,0)-2*a
            d += 1
        if j > 1:
            c[j] = c.get(j,0)-2*a
    den = 2*abs(A)//gcd(2*A,*c.values())
    assert all(n%2==0 for n in c.values())
    return den,c


def run(N):
    T = 11*N//25
    ell = primes(N)[-1]
    assert 2*T < ell and 2*ell>N+1
    D,rows = table(N)
    M = (D-1) >> N
    A = sum(a for q,j,a in rows)
    assert A%4==2 and 0 < -A < 16*M*2**N
    old,base = factors(rows,A)
    C = sum(a for q,j,a in rows if j==ell)
    # Remove all prime powers shared with M, without factoring A.
    B = abs(A)
    while gcd(B,M)>1:
        B //= gcd(B,M)
    k = 0
    while gcd(B,C+k*M)>1:
        k += 1
    changes = {ell:k*M}
    for p in primes(isqrt(N)):
        if A%p==0 and (base.get(p,0)//2)%p==0:
            changes[p] = M//(p**(N//(p*p)))
    changes[1] = -sum(changes.values())
    tagged = [(q,j,a+(changes.get(j,0) if q==2 else 0)) for q,j,a in rows]
    K = 4*N+16
    ctx.prec = 2*K+128
    target = proxy(K)
    # correct() needs M, encoded using its step count T. Restore original D for all checks.
    _,out,digits,h = correct(T,1+(M<<T),tagged,target,1,1,arb(6)*abs(A)/(M*2**K))
    assert len(rows)==len(out) and sum(a for q,j,a in out)==A
    assert all((a-b)%M==0 and (q,j)==(r,i) for (q,j,a),(r,i,b) in zip(tagged,out))
    den,c = factors(out,A)
    assert c[ell]==-2*(C+k*M)
    assert den==abs(A)
    for p in primes(isqrt(N)):
        mod = p**(N//(p*p))
        assert all(v%mod==0 for j,v in changes.items() if j not in (1,p))
        assert (changes.get(p,0)+changes[1])%mod==0
        check_local(N,D,out,p)
    gap = A*arb.const_euler()-numerator(out)
    assert 48*M*h < 100*gap < 152*M*h
    print(N,T,ell,k,abs(A).bit_length(),abs(A)//old,abs(A)//den,len(changes)-2,gap.str(7))


if __name__=='__main__':
    ctx.prec=128
    assert sum(arb(p).log()/p**2 for p in primes(64))+(1+arb(64).log())/64 < arb(56)/100
    print("N T prime k bits_A A/old_den A/new_den local_fixes gap")
    for n in [32,48,64,96,128,256,512,1024]:
        run(n)
