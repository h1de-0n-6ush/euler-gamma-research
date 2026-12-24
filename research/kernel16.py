"""Saff-Varga potential limit, refutation of loose 0.2495 bound, and degree-8 kernel acceleration."""
from fractions import Fraction as F
from math import cos, isqrt, pi
import mpmath as mp
import sympy as sp
from flint import arb, acb, ctx
from table11 import primes
from kernel14 import weights14, slope
from global10 import logp


def saff_varga_limit():
    # Exact evaluation of H_{1/2}(u) = psi(u) * ((psi(u)+3)/(1+3*psi(u)))^(1/2)
    # where psi(u) = (8u - 5 + 8*sqrt((u - 1/4)(u - 1))) / 3 with |psi| > 1.
    ctx.prec = 256
    def eval_H(u):
        s = ((u - arb(1) / 4) * (u - 1)).sqrt()
        p1 = (8 * u - 5 + 8 * s) / 3
        p2 = (8 * u - 5 - 8 * s) / 3
        psi = p1 if abs(p1) > abs(p2) else p2
        B = (psi + 3) / (1 + 3 * psi)
        return abs(psi) * abs(B).sqrt()
    zeta3 = acb(-arb(1) / 2, arb(3).sqrt() / 2)
    r3 = 1 / eval_H(1 - zeta3)
    r2 = 1 / eval_H(acb(2))
    return r3, r2


def check_sub_02495_real_poly():
    # Closed-form Jacobi polynomial V(t) = (1-t)^{m+1} * P_m^{(2m+1, 0)}(2t-1) * (A + B*t)
    # normalized so V(zeta_3) = 1. Its degree is N = 2m+2, ord_{t=1} V = m+1 = N/2.
    # For m = 30 (N = 62), ||V||_{[0,1]}^{1/N} < 0.247 < 0.2495, directly refuting
    # the invalid signed-measure lower bound 3^{1/4}/|phi(zeta_3)| ~ 0.2495.
    mp.mp.dps = 60
    m = 30
    b = m + 1
    N = 2 * m + 2
    z = mp.mpc(-0.5, mp.sqrt(3) / 2)
    val_z = ((1 - z) ** b) * mp.jacobi(m, 2 * m + 1, 0, 2 * z - 1)
    rhs = 1 / val_z
    B = mp.im(rhs) / mp.im(z)
    A = mp.re(rhs) - B * mp.re(z)

    def eval_V(t):
        return ((1 - t) ** b) * mp.jacobi(m, 2 * m + 1, 0, 2 * t - 1) * (A + B * t)

    assert abs(eval_V(z) - 1) < mp.mpf('1e-40')
    sup_val = max(abs(eval_V(mp.mpf(i) / 1000)) for i in range(1001))
    root = float(sup_val ** (mp.mpf(1) / N))
    assert root < 0.248
    return N, b, root


def poly_pow_weights(q, n):
    # Exact coefficients b_{qj} = [t^{j-1}] B_{q,n}(t) / j for B_{q,n} = R_q * (1 - V_q^n)
    # V_2(t) = -t^3 (1-t)^5 / 32, V_3(t) = t^2 (1-t)^4 (8t^2 - t - 1) / 81.
    t = sp.Symbol('t')
    if q == 2:
        fq = 1 + t
        V = -t**3 * (1 - t)**5 * sp.Rational(1, 32)
    else:
        fq = 1 + t + t**2
        V = t**2 * (1 - t)**4 * (8 * t**2 - t - 1) * sp.Rational(1, 81)
    Q, rem = sp.div(sp.Poly(1 - V**n, t, domain='QQ'), sp.Poly(fq, t, domain='QQ'))
    assert rem.is_zero
    B = sp.Poly(-sp.diff(fq, t), t, domain='QQ') * Q
    coeffs = B.all_coeffs()[::-1]
    N = 8 * n
    assert len(coeffs) <= N
    coeffs += [sp.Rational(0)] * (N - len(coeffs))
    out = []
    for j, c in enumerate(coeffs, 1):
        f = F(int(c.p), int(c.q))
        d = f.denominator
        while d % q == 0:
            d //= q
        assert d == 1
        out.append(f / j)
    return out


def exact_peak_and_constant(prec=700):
    ctx.prec = prec
    t = sp.Symbol('t')
    V3 = t**2 * (1 - t)**4 * (8 * t**2 - t - 1) / 81
    dV3 = sp.factor(sp.diff(V3, t))
    assert sp.expand(dV3 + t * (1 - t)**3 * (64 * t**3 - 39 * t**2 - 3 * t + 2) / 81) == 0

    def P(x): return 64 * x**3 - 39 * x**2 - 3 * x + 2
    def dP(x): return 192 * x**2 - 78 * x - 3
    t1 = arb('0.23238')
    t2 = arb('0.60083')
    for _ in range(15):
        t1 -= P(t1) / dP(t1)
        t2 -= P(t2) / dP(t2)
    assert abs(P(t1)) < arb('1e-120') and abs(P(t2)) < arb('1e-120')
    def eval_V3(x): return x**2 * (1 - x)**4 * (8 * x**2 - x - 1) / 81
    v1 = eval_V3(t1)
    v2 = eval_V3(t2)
    v2_peak = -arb(3)**3 * arb(5)**5 / arb(2)**29
    assert v1 < 0 and abs(v1) > abs(v2) and abs(v1) > abs(v2_peak)
    ddV3 = sp.diff(V3, t, 2)
    v3pp_t1 = sum(int(c.p) * arb(t1)**k / int(c.q)
                  for k, c in enumerate(sp.Poly(ddV3, t, domain='QQ').all_coeffs()[::-1]))
    phi_pp = v3pp_t1 / v1
    assert phi_pp < 0
    neg_R3 = (1 + 2 * t1) / (1 + t1 + t1**2)
    H3 = arb(3).log() / 2 + (-t1.log()).log()
    assert H3 > 0
    C_star = (2 * neg_R3 * H3 / arb(18).log()) * (2 * arb.pi() / (-phi_pp)).sqrt()
    return t1, abs(v1), abs(v2), abs(v2_peak), C_star


def check_local_and_compare():
    r3, r2 = saff_varga_limit()
    print('Saff-Varga r*(1/2; zeta_3) and r*(1/2; -1):')
    print(' ', r3.str(10), r2.str(10))
    N_ref, b_ref, root_ref = check_sub_02495_real_poly()
    print(f'Jacobi-extremal N={N_ref} b={b_ref} root={root_ref:.6f} (< 0.2495)')
    t1, b1, b2, bv2, C_star = exact_peak_and_constant(700)
    print('Degree-8 V3 peak t1:', t1.str(10), 'base1:', (b1**(arb(1)/8)).str(9),
          'base2:', (b2**(arb(1)/8)).str(9), 'V2_base:', (bv2**(arb(1)/8)).str(9))

    for n8, n9 in ((9, 8), (18, 16)):
        N = 8 * n8
        assert N == 9 * n9
        w16 = {q: poly_pow_weights(q, n8) for q in (2, 3)}
        w14 = {q: weights14(q, n9) for q in (2, 3)}
        for p in primes(isqrt(N)):
            mp_val = N // (p * p)
            P_mod = p ** mp_val
            prec = mp_val + 8
            for k in range(6):
                mod = P_mod * (2 ** k if p == 2 else 1)
                lhs = 0
                rhs = 0
                for q in (2, 3):
                    if q == p:
                        continue
                    for j in range(1, N + 1):
                        if j % p == 0:
                            continue
                        u = logp(q, p, prec) - 2 * logp(j, p, prec)
                        uk = pow(u, k, mod)
                        a16 = q * w16[q][j - 1]
                        a14 = q * w14[q][j - 1]
                        lhs = (lhs + a16.numerator * pow(a16.denominator, -1, mod) * uk) % mod
                        rhs = (rhs + a14.numerator * pow(a14.denominator, -1, mod) * uk) % mod
                assert lhs == rhs
        print(f'Local p-adic match orders 0..5 passed at N={N} for primes {primes(isqrt(N))}')

    print('N err_14F err_16C ratio_to_laplace')
    ctx.prec = 1400
    gamma = arb.const_euler()
    t1, b1, _, _, C_star = exact_peak_and_constant(1400)
    for n9 in (8, 16, 32, 48):
        N = 9 * n9
        n8 = N // 8
        rows14 = [(q, j, arb(2 * (q - 1) * w.numerator) / w.denominator)
                  for q in (2, 3) for j, w in enumerate(weights14(q, n9), 1)]
        rows16 = [(q, j, arb(2 * (q - 1) * w.numerator) / w.denominator)
                  for q in (2, 3) for j, w in enumerate(poly_pow_weights(q, n8), 1)]
        e14 = slope(rows14) - gamma
        e16 = slope(rows16) - gamma
        pred = ((-1) ** (n8 + 1)) * C_star * (b1 ** n8) / arb(n8).sqrt()
        ratio = e16 / pred
        assert abs(e16) < abs(e14) and ratio > 0
        print(N, abs(e14).str(5), abs(e16).str(5), ratio.str(6))


if __name__ == '__main__':
    check_local_and_compare()
