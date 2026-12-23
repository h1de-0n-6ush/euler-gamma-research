"""Translate the archimedean template to slope 1/2. No Euler constant used."""
from math import log, isqrt, prod
from correct12 import table, arb, ctx, correct, numerator, check_local, primes


def translate(N):
    ctx.prec = 7*N+128
    D, rows = table(N)
    A = sum(a for q,j,a in rows)
    M = (D-1) >> N
    m = int(N/log(N))
    v = [arb(2).log()/2-arb(j).log() for j in range(1,m+2)]
    denom = [prod(x-y for j,y in enumerate(v) if j!=i) for i,x in enumerate(v)]
    target = arb(1)/2
    delta = target-numerator(rows)/A
    c = [arb(0) for x in v]
    freq = [(arb(q).log()/2-arb(j).log(),a) for q,j,a in rows]
    for u,a in freq:
        for w,sign in ((u+delta,1),(u,-1)):
            dif = [w-x for x in v]
            left = [arb(1)]
            for diff in dif:
                left.append(left[-1]*diff)
            right = arb(1)
            for i in range(m,-1,-1):
                c[i] += sign*a*left[i]*right/denom[i]
                right *= dif[i]
    for k in range(m+1):
        got = sum(z*x**k for z,x in zip(c,v))
        want = sum(a*((u+delta)**k-u**k) for u,a in freq)
        assert (got-want).contains(0) and abs(got-want)*2**N < D
    rounded = [int((z/M+target).mid().floor().unique_fmpz())*M for z in c[:-1]]
    assert all(100*abs(z-r)<51*M for z,r in zip(c,rounded))
    rounded.append(-sum(rounded))
    new = [(q,j,a+(rounded[j-1] if q==2 and j<=m+1 else 0)) for q,j,a in rows]
    _, out, digits, h = correct(N,D,new,target,1,1,arb(0))
    assert sum(a for q,j,a in out)==A
    for p in primes(isqrt(N)):
        check_local(N,D,out,p)
    diff = (A*target-numerator(out))/(M*h)
    assert 49 < 100*diff < 151
    shifted = [(arb(q).log()/2-arb(j).log(),a) for q,j,a in out]
    errors = [abs(sum(a*u**k for u,a in shifted)-sum(a*(u+delta)**k for u,a in freq))/D
              for k in range(1,5)]
    assert all(e < arb(2)**(-N//2) for e in errors)
    print(N,m,digits[0],diff.str(7),*(e.str(5) for e in errors))


if __name__=='__main__':
    print("N degree first_digit signed_ratio absolute_moment_errors_k=1..4")
    for n in [32,64,128,256,512]:
        translate(n)
