"""Signed finite differences on the common table. Construction uses no Euler constant."""
from math import comb, isqrt
from table11 import table, check_local, primes
from flint import arb, ctx


def proxy(K):
    # j |b_2j| = 2^(-K-1) sum_{h=j}^{K+1} binom(K+1,h)
    s = 0
    choose = 1
    x = y = arb(0)
    for j in range(K+1, 0, -1):
        s += choose
        choose = choose*j//(K+2-j)
        w = arb((-1)**j*s)/j
        x += w
        y += w*arb(j).log()
    assert 2*abs(x) >= 2**(K+1)
    return arb(2).log()/2 - y/x


def numerator(rows):
    return sum(a*(arb(q).log()/2-arb(j).log()) for q,j,a in rows)


def build(N, rational=False, direction=1, shift=1):
    """direction gives sign of A*target - numerator. shift is a positive integer."""
    assert N >= 8 and direction in (-1, 1) and shift >= 1
    D, original = table(N)
    M = (D-1) >> N
    A = sum(a for q,j,a in original)
    assert 0 < -A < 16*M*2**N
    # Allow arbitrary fixed shift via a conservative explicit beta bound.
    K = N*(2+(shift+1).bit_length()+shift)+16
    ctx.prec = 2*K+128
    target = arb(1)/2 if rational else proxy(K)
    tail = arb(0) if rational else arb(6)*abs(A)/(M*2**K)
    return correct(N,D,original,target,direction,shift,tail)


def correct(N,D,original,target,direction,shift,tail):
    A = sum(a for q,j,a in original)
    M = (D-1) >> N
    err = (A*target-numerator(original))/M
    digits = []
    change = {}
    logs = [None]+[arb(i).log() for i in range(1,(shift+1)*N+1)]
    for t in range(1, N+1):
        coeff = []
        c = -1
        for k in range(t+1):
            coeff.append((shift*t+k,c))
            c = -c*(t-k)//(k+1)
        h = sum(c*logs[j] for j,c in coeff)
        den = t*comb((shift+1)*t-1,t)
        # B(shift*t,t)=1/den
        assert h*den < 1 and h*den*(shift+1) > shift
        d = int((err/h+arb(1)/2).mid().floor().unique_fmpz())
        assert abs(err-d*h)*100 < 51*h
        if t == N:
            d -= direction
        digits.append(d)
        err -= d*h
        for j,c in coeff:
            change[j] = change.get(j,0)-d*c*M
    assert sum(change.values()) == 0
    values = {(q,j): a for q,j,a in original}
    for j,c in change.items():
        assert c % M == 0
        values[2,j] = values.get((2,j),0)+c
    rows = [(q,j,a) for (q,j),a in sorted(values.items())]
    assert sum(a for q,j,a in rows) == A
    gap = direction*(A*target-numerator(rows))/M
    assert 100*tail < h
    assert (gap-tail)*100 > 48*h and (gap+tail)*100 < 152*h
    if shift == 1:
        assert max(map(abs,digits[1:])) <= 6
    return D, rows, digits, h


def audit(N, rational=False, direction=1, shift=1):
    D, rows, digits, h = build(N,rational,direction,shift)
    M = (D-1) >> N
    A = sum(a for q,j,a in rows)
    for p in primes(isqrt(N)):
        check_local(N,D,rows,p)
    # Independent check only, after all integers are frozen.
    goal = arb(1)/2 if rational else arb.const_euler()
    gap = direction*(A*goal-numerator(rows))
    assert 48*M*h < 100*gap < 152*M*h
    print(N, '1/2' if rational else 'gamma', direction, shift, len(rows),
          abs(A).bit_length(), max(map(abs,digits[1:])),
          (gap/(M*h)).str(7), gap.str(7), (gap/abs(A)).str(7))


if __name__ == '__main__':
    print("N target sign shift rows bits_A max_later_digit gap/MH gap error")
    for n in (8,16,32,64,128,256,512):
        for rational in (False, True):
            audit(n,rational)
        audit(n,False,-1,2)
