"""Exact Sondow log-structure checks, diagonal family, and tightened 16A Lukacs-Chebyshev threshold."""
from fractions import Fraction as F
from math import comb, isqrt, log, pi, sqrt
import mpmath as mp
from flint import arb, ctx
from table11 import primes


def sondow_eval_exact(coeffs):
    assert sum(coeffs.values()) == 0
    N = max(max(a, b) for a, b in coeffs)
    H = [F(0)]
    for k in range(1, N + 1):
        H.append(H[-1] + F(1, k))
    A = sum(c for (a, b), c in coeffs.items() if a == b)
    B = sum(c * H[a] for (a, b), c in coeffs.items() if a == b)
    lam = [F(0)] * (N + 1)
    for (a, b), c in coeffs.items():
        if a == b:
            continue
        lo, hi = (a, b) if a < b else (b, a)
        for m in range(lo + 1, hi + 1):
            lam[m] += F(c, hi - lo)
    # Exact structural identity sum_{m=1}^N lambda_m(P) == -A(P)
    assert sum(lam[1:]) == -A
    ps = primes(N)
    plog = {p: F(0) for p in ps}
    for m in range(2, N + 1):
        if lam[m] == 0:
            continue
        x = m
        for p in ps:
            while x % p == 0:
                x //= p
                plog[p] += lam[m]
    return A, B, lam, plog


def check_sondow_identities():
    mp.mp.dps = 40
    # 1. N=1: (1-x)(1-y) -> 2*gamma - 1 (log-free)
    P1 = {(0, 0): 1, (1, 0): -1, (0, 1): -1, (1, 1): 1}
    A1, B1, _, L1 = sondow_eval_exact(P1)
    num1 = mp.quad(lambda x, y: (1 - x) * (1 - y) / ((1 - x * y) * (-mp.log(x * y))), [0, 1], [0, 1])
    ex1 = A1 * mp.euler - mp.mpf(B1.numerator) / B1.denominator
    assert abs(num1 - ex1) < mp.mpf('1e-35') and all(v == 0 for v in L1.values())

    # 2. Classic Sondow n=1: x(1-x)y(1-y) -> 2*gamma - 5/2 + 2*log(2) (NOT log-free!)
    Ps = {(1, 1): 1, (2, 1): -1, (1, 2): -1, (2, 2): 1}
    As, Bs, _, Ls = sondow_eval_exact(Ps)
    assert As == 2 and Bs == F(5, 2) and Ls == {2: F(-2, 1)}
    nums = mp.quad(lambda x, y: x * (1 - x) * y * (1 - y) / ((1 - x * y) * (-mp.log(x * y))), [0, 1], [0, 1])
    exs = As * mp.euler - mp.mpf(Bs.numerator) / Bs.denominator - (-2) * mp.log(2)
    assert abs(nums - exs) < mp.mpf('1e-35')

    # 3. N=2 nonnegative log-free P(x,y) = (1-x)^2(1-y)^2 + 3(x-y)^2 -> A=0, J=1/2
    P2 = {}
    c1 = [1, -2, 1]
    for a in range(3):
        for b in range(3):
            P2[(a, b)] = c1[a] * c1[b]
    P2[(2, 0)] += 3
    P2[(1, 1)] -= 6
    P2[(0, 2)] += 3
    A2, B2, _, L2 = sondow_eval_exact(P2)
    assert A2 == 0 and B2 == F(-1, 2) and L2 == {2: F(0, 1)}

    # 4. Exact independence basis P_p = x^{p-1} y^p - 1 for primes p <= 19
    for p in primes(19):
        Pp = {(p - 1, p): 1, (0, 0): -1}
        Ap, _, lamp, plogp = sondow_eval_exact(Pp)
        assert Ap == -1
        for m in range(1, p + 1):
            assert lamp[m] == (1 if m == p else 0)
        for q, v in plogp.items():
            assert v == (1 if q == p else 0)

    # 5. Diagonal family P(x,y) = (xy)^r (1-xy)^s (s even >= 2): J == 1 / (s * comb(r+s, s))
    diag_checks = 0
    for r in range(1, 5):
        for s in (2, 4, 6):
            Pd = {(r + k, r + k): (-1) ** k * comb(s, k) for k in range(s + 1)}
            Ad, Bd, _, Ld = sondow_eval_exact(Pd)
            assert Ad == 0 and all(v == 0 for v in Ld.values())
            assert -Bd == F(1, s * comb(r + s, s))
            diag_checks += 1
    print('Sondow exact checks: n=1 log coeff =', Ls[2], '| basis primes = 8 | diag identities =', diag_checks)


def check_tightened_binet_threshold():
    # Rigorous Arb interval certification on [0.008, 0.015] for
    # F_red(u, b) = 2*pi*sqrt(b) + int_u^1 log((v^2 + b)/(v^2 - u^2)) dv + (1 - u)*acosh(1 + 2 u^2 / b).
    # Using closed-form antiderivatives evaluated on Arb balls covering each subinterval [u_lo, u_hi],
    # certifying sup_{u in [0.008, 0.015]} inf_{b > 0} F_red(u, b) < 0.999 unconditionally.
    ctx.prec = 128

    def F_red_arb(u_ball, b_rat):
        b = arb(b_rat.numerator) / arb(b_rat.denominator)
        s = b.sqrt()
        one = arb(1)
        F1_1 = (one + b).log() - 2 + 2 * s * (one / s).atan()
        F1_u = u_ball * (u_ball * u_ball + b).log() - 2 * u_ball + 2 * s * (u_ball / s).atan()
        F2_1 = (one - u_ball) * (one - u_ball).log() + (one + u_ball) * (one + u_ball).log() - 2
        F2_u = (2 * u_ball) * (2 * u_ball).log() - 2 * u_ball
        G = (F1_1 - F1_u) - (F2_1 - F2_u)
        x = one + 2 * u_ball * u_ball / b
        acosh_x = (x + (x * x - one).sqrt()).log()
        return 2 * arb.pi() * s + G + (one - u_ball) * acosh_x

    # Partition [0.008, 0.015] into 70 subintervals of width 0.0001, pick an explicit rational b_i on each,
    # and certify the entire interval rigorously via Arb ball arithmetic.
    worst_upper = arb(0)
    for k in range(70):
        u_lo = F(80 + k, 10000)
        u_hi = F(80 + k + 1, 10000)
        u_mid = (u_lo + u_hi) / 2
        rad = (u_hi - u_lo) / 2
        u_ball = arb(u_mid.numerator) / arb(u_mid.denominator) + arb(0, float(rad) * 1.0001)
        best_val = None
        for m in range(15, 75, 2):
            sb = F(m, 1000)
            v = F_red_arb(u_ball, sb * sb)
            if best_val is None or v.upper() < best_val.upper():
                best_val = v
        assert best_val < arb('0.999')
        if best_val.upper() > worst_upper:
            worst_upper = best_val.upper()

    # Pointwise check at u=0.015 and u=0.016
    v15 = min((F_red_arb(arb(15) / 1000, F(m, 1000) ** 2) for m in range(10, 80)), key=lambda z: z.upper())
    v16 = min((F_red_arb(arb(16) / 1000, F(m, 1000) ** 2) for m in range(10, 80)), key=lambda z: z.upper())
    assert v15 < arb(1) and v16 > arb(1)
    print('Rigorous Arb sup on [0.008, 0.015] <=', worst_upper.str(6), '| F(0.015)=', v15.str(6), '| F(0.016)=', v16.str(6))

    # Also verify o(N) smooth-support removal fraction for u=0.5, 0.7
    counts = []
    for u_num, u_den in ((1, 2), (7, 10)):
        N = 10000
        j0 = (N * u_num) // u_den
        r = N - j0
        removed = 0
        for p in primes(N):
            if p <= r:
                continue
            k_lo = (j0 + p - 1) // p
            k_hi = N // p
            removed += max(0, k_hi - k_lo + 1)
        counts.append((f'{u_num}/{u_den}', r, removed, round(removed / r, 4)))
    print('Smooth-support removed in [uN,N] at N=10000 (u, len, removed, frac):', counts)


if __name__ == '__main__':
    check_sondow_identities()
    check_tightened_binet_threshold()
