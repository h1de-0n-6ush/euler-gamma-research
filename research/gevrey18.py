"""Exact verification for Round 18B: multi-prime Gevrey-1 kernels, pure-integer
Sym^d counterexamples, and rational (1 - d/dt) Borel reduction."""
from fractions import Fraction as Q
from math import comb, factorial, gcd, prod
import mpmath as mp
import sympy as sp


def v_p(n, p):
    assert n != 0
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def poly_mul(a, b, N):
    out = [Q(0)] * (N + 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        lim = min(len(b), N + 1 - i)
        for j in range(lim):
            out[i + j] += ai * b[j]
    return out


def binom_series(alpha, c, N):
    """Ordinary Taylor coefficients of (1 + c*t)^alpha up to t^N."""
    out = [Q(1)]
    cur = Q(1)
    for k in range(1, N + 1):
        cur = cur * (alpha - (k - 1)) * c / k
        out.append(cur)
    return out


def h_p_series(p, N):
    """Ordinary Taylor coefficients of h_p(t) = ((1 + p^(p+1) t)/(1 + p t))^(1/p)."""
    num = binom_series(Q(1, p), Q(p ** (p + 1)), N)
    den = binom_series(Q(-1, p), Q(p), N)
    return poly_mul(num, den, N)


def h_S_series(S, N):
    out = [Q(1)] + [Q(0)] * N
    for p in S:
        out = poly_mul(out, h_p_series(p, N), N)
    return out


def exp_times(f_ord, N):
    """Return exact exponential coefficients a_n = n! [t^n] (e^t * f(t)) for n=0..N."""
    a = []
    for n in range(N + 1):
        # n! sum_{k=0}^n f_k / (n-k)! = sum_{k=0}^n (n!/(n-k)!) f_k
        s = Q(0)
        fall = 1
        for k in range(n + 1):
            s += fall * f_ord[k]
            fall *= (n - k)
        a.append(s)
    return a


def min_val_bound(n, q):
    """Exact theoretical lower bound min_{0<=m<=n} (ceil(m/2) + v_q((n-m)!))."""
    best = 10**9
    for m in range(n + 1):
        k = n - m
        vk = 0
        t = k // q
        while t:
            vk += t
            t //= q
        best = min(best, (m + 1) // 2 + vk)
    return best


def verify_multi_prime_Z():
    print('=== 1. Multi-prime kernel Z_S(t) = (M-1) - e^t h_S\'(t) ===')
    mp.mp.dps = 45
    for S, N in [((2, 3), 48), ((3, 5), 44), ((2, 3, 5), 36)]:
        M = prod(S)
        h = h_S_series(S, N + 1)
        a = exp_times(h, N + 1)
        for n, an in enumerate(a):
            assert an.denominator == 1, f'non-integer a_{n} for S={S}'
        ai = [an.numerator for an in a]
        # Verify a_1 = 1 + sum_{p in S} (p^p - 1)
        assert ai[0] == 1
        assert ai[1] == 1 + sum(p**p - 1 for p in S)
        # z_0 = M - a_1, z_n = a_n - a_{n+1} for n >= 1
        z = [M - ai[1]] + [ai[n] - ai[n + 1] for n in range(1, N)]
        # Verify telescoping partial sums
        ps = 0
        for n in range(N):
            ps += z[n]
            assert ps == M - ai[n + 1]
        # Verify simultaneous q-adic valuation lower bound for EVERY q in S
        v_end = {}
        refute_half = []
        for q in S:
            for n in range(1, N + 1):
                if ai[n] != 0:
                    vq = v_p(ai[n], q)
                    lb = min_val_bound(n, q)
                    assert vq >= lb, f'bound failed S={S} q={q} n={n}: {vq} < {lb}'
                    if vq < (n + 1) // 2 and len(refute_half) < 3:
                        refute_half.append((q, n, vq, (n + 1) // 2))
            v_end[q] = v_p(ai[N], q) if ai[N] != 0 else 999
        # Real Laplace integral int_0^inf e^{-t} Z_S(t) dt = (M-1) - int_0^inf h_S'(t) dt
        # Substitute t = u / (1 - u) on [0, 1] for 40-digit quadrature of h_S'(t)
        def h_S_val(t):
            r = mp.mpf(1)
            for p in S:
                r *= ((1 + mp.mpf(p ** (p + 1)) * t) / (1 + p * t)) ** (mp.mpf(1) / p)
            return r

        def h_S_deriv(t):
            hv = h_S_val(t)
            logd = mp.mpf(0)
            for p in S:
                logd += mp.mpf(p**p - 1) / ((1 + p * t) * (1 + mp.mpf(p ** (p + 1)) * t))
            return hv * logd

        integral_Z = (M - 1) - mp.quad(lambda u: h_S_deriv(u / (1 - u)) / (1 - u) ** 2, [0, 1])
        assert abs(integral_Z) < mp.mpf('1e-30'), f'integral mismatch {integral_Z}'
        print(f'S={S} M={M} N={N} a1={ai[1]} v_q(a_N)={v_end} |int_Z|<1e-30')
        if refute_half:
            print(f'  refutes ceil(n/2) claim at {refute_half}')


def orbit_rank_sym(d, coeffs, c_val, q):
    """Exact rank of (d+1)x(d+1) dual orbit matrix O_d(P~; F) over Q or Q(sqrt)."""
    X, Y = sp.symbols('X Y')
    P_hom = sum(coeffs[m] * X**m * Y**(d - m) for m in range(d + 1))
    # Dual pullback F^*(X) = X + (q-1)*c*Y, F^*(Y) = q*Y
    cols = []
    cur = P_hom
    for j in range(d + 1):
        poly = sp.Poly(sp.expand(cur), X, Y)
        cols.append([poly.coeff_monomial(X**m * Y**(d - m)) for m in range(d + 1)])
        cur = sp.expand(cur.subs({X: X + (q - 1) * c_val * Y, Y: q * Y}, simultaneous=True))
    return sp.Matrix(cols).T.rank()


def verify_pure_integer_sym_counterexamples():
    print('=== 2. Pure-integer multi-prime Sym^d counterexamples ===')
    mp.mp.dps = 45
    S = (3, 5)
    M = prod(S)
    N = 34
    hS = h_S_series(S, N + 1)
    aZ = exp_times(hS, N + 1)
    zS = [M - aZ[1].numerator] + [aZ[n].numerator - aZ[n + 1].numerator for n in range(1, N)]

    cases = [
        # (name, d, poly_coeffs [a0..ad], xi, u_series, alpha_sym, alpha_mp, u_mp_fn)
        (
            'r=1/2 (d=1)',
            1,
            [-1, 2],
            0,
            poly_mul([Q(1), Q(1)] + [Q(0)] * N, binom_series(Q(-1), Q(2), N + 1), N + 1),
            sp.Rational(1, 2),
            mp.mpf('0.5'),
            lambda t: (1 + t) / (1 + 2 * t),
        ),
        (
            'sqrt(2) (d=2)',
            2,
            [-2, 0, 1],
            1,
            poly_mul(binom_series(Q(1, 2), Q(8), N + 1), binom_series(Q(-1, 2), Q(4), N + 1), N + 1),
            sp.sqrt(2),
            mp.sqrt(2),
            lambda t: mp.sqrt((1 + 8 * t) / (1 + 4 * t)),
        ),
        (
            '2^(1/3) (d=3)',
            3,
            [-2, 0, 0, 1],
            1,
            poly_mul(binom_series(Q(1, 3), Q(18), N + 1), binom_series(Q(-1, 3), Q(9), N + 1), N + 1),
            sp.cbrt(2),
            mp.cbrt(2),
            lambda t: ((1 + 18 * t) / (1 + 9 * t)) ** (mp.mpf(1) / 3),
        ),
    ]

    for name, d, coeffs, xi, u_ser, alpha_sym, alpha_mp, u_mp in cases:
        # Check u_ser has exact integer ordinary Taylor coefficients
        for k, ck in enumerate(u_ser):
            assert ck.denominator == 1, f'{name}: non-integer u coeff at k={k}'
        uh = poly_mul(u_ser, hS, N + 1)
        d_ser = exp_times(uh, N + 1)
        for n, dn in enumerate(d_ser):
            assert dn.denominator == 1
        di = [dn.numerator for dn in d_ser]
        assert di[0] == 1
        # W_S(t) = 1 + U_S'(t) - U_S(t) => w_0 = d_1, w_n = d_{n+1} - d_n (n>=1)
        w = [di[1]] + [di[n + 1] - di[n] for n in range(1, N)]
        # K_S = W_S + xi * Z_S
        k_seq = [w[n] + xi * zS[n] for n in range(N)]
        # Check partial sum = d_N + xi * (M - aZ_N)
        assert sum(k_seq) == di[N] + xi * (M - aZ[N].numerator)
        v_conv = {}
        for q in S:
            err_q = sum(k_seq) - xi * M
            v_conv[q] = v_p(err_q, q) if err_q != 0 else 999
            assert v_conv[q] >= min_val_bound(N, q)
        # Check real Laplace integral (1/M) * int_0^inf e^{-t} K_S(t) dt = alpha_mp
        # Since e^{-t} W_S(t) = e^{-t} + (u*h_S)'(t), integrate (u*h_S)' via u'(t)h_S(t)+u(t)h_S'(t)
        def h_S_mp(t):
            r = mp.mpf(1)
            for p in S:
                r *= ((1 + mp.mpf(p ** (p + 1)) * t) / (1 + p * t)) ** (mp.mpf(1) / p)
            return r

        def h_S_logd(t):
            s = mp.mpf(0)
            for p in S:
                s += mp.mpf(p**p - 1) / ((1 + p * t) * (1 + mp.mpf(p ** (p + 1)) * t))
            return s

        if d == 1:
            u_logd = lambda t: -1 / ((1 + t) * (1 + 2 * t))
        elif d == 2:
            u_logd = lambda t: 2 / ((1 + 4 * t) * (1 + 8 * t))
        else:
            u_logd = lambda t: 3 / ((1 + 9 * t) * (1 + 18 * t))

        def integrand_KS(s):
            t = s / (1 - s)
            h_v = h_S_mp(t)
            u_v = u_mp(t)
            # e^{-t} K_S(t) = (1 + xi*(M-1)) e^{-t} + (u*h_S)'(t) - xi * h_S'(t); int e^{-t} dt = 1
            return (u_v * h_v * (u_logd(t) + h_S_logd(t)) - xi * h_v * h_S_logd(t)) / (1 - s) ** 2

        real_K = (1 + xi * (M - 1) + mp.quad(integrand_KS, [0, 1])) / M
        assert abs(real_K - alpha_mp) < mp.mpf('1e-28'), f'{name}: real_K err {real_K - alpha_mp}'
        # Check Sym^d orbit ranks at inf vs every q in S
        for q in S:
            r_inf = orbit_rank_sym(d, coeffs, alpha_sym, q)
            r_fin = orbit_rank_sym(d, coeffs, sp.Integer(xi), q)
            assert r_inf == d, f'{name} q={q}: r_inf={r_inf}'
            assert r_fin == d + 1, f'{name} q={q}: r_fin={r_fin}'
        print(f'{name}: S={S} xi={xi} k_0..k_2={k_seq[:3]} v_q(sum-xi*M)={v_conv} ranks=(inf:{d}, q in S:{d+1})')


def verify_rational_borel_reduction():
    print('=== 3. Exact rational reduction modulo (1 - d/dt)g(t), g(0)=0 ===')
    t = sp.Symbol('t')
    B = t**2 - 3 * t + 5 + sp.Rational(1, 1) / (t + 1) ** 2 + sp.Rational(2, 1) / (t + 2) ** 3 - sp.Rational(3, 1) / (t + 1)
    # Reduce polynomial part: (1-d/dt) Q = P => Q = sum P^(k)
    # For P = t^2 - 3t + 5: P' = 2t - 3, P'' = 2 => Q = t^2 - t + 4, Q(0) = 4, Q_tilde = t^2 - t
    # For 1/(t+1)^2: (1-d/dt)(1/(t+1) - 1) = 1/(t+1)^2 + 1/(t+1) - 1
    #   => 1/(t+1)^2 = (1-d/dt)(1/(t+1) - 1) - 1/(t+1) + 1
    # For 2/(t+2)^3: (1-d/dt)(1/(t+2)^2 - 1/4) = 2/(t+2)^3 + 1/(t+2)^2 - 1/4
    #   and 1/(t+2)^2 = (1-d/dt)(1/(t+2) - 1/2) - 1/(t+2) + 1/2
    #   => 2/(t+2)^3 = (1-d/dt)(1/(t+2)^2 - 1/(t+2) + 1/4) + 1/(t+2) - 1/4
    g = (t**2 - t) + (1 / (t + 1) - 1) + (1 / (t + 2) ** 2 - 1 / (t + 2) + sp.Rational(1, 4))
    assert sp.simplify(g.subs(t, 0)) == 0
    B_red = sp.Rational(19, 4) - 4 / (t + 1) + 1 / (t + 2)
    diff = sp.simplify(B - B_red - (g - sp.diff(g, t)))
    assert diff == 0
    # Verify real Laplace integral of (1-d/dt)g vanishes
    mp.mp.dps = 40
    R_fn = sp.lambdify(t, sp.simplify(g - sp.diff(g, t)), 'mpmath')
    I_R = mp.quad(lambda s: mp.exp(-s) * R_fn(s), [0, mp.inf])
    assert abs(I_R) < mp.mpf('1e-32')
    # Verify p-adic formal sum telescopes to 0 at every odd prime p (where poles -1,-2 are p-adic units)
    ser = sp.series(g - sp.diff(g, t), t, 0, 35).removeO()
    poly = sp.Poly(ser, t)
    r_terms = [sp.Rational(poly.nth(n)) * factorial(n) for n in range(35)]
    partial = sum(r_terms)
    g_ser = sp.series(g, t, 0, 36).removeO()
    g_poly = sp.Poly(g_ser, t)
    assert partial == -sp.Rational(g_poly.nth(35)) * factorial(35)
    vals = {p: v_p(partial.p, p) - v_p(partial.q, p) for p in (3, 5, 7)}
    # Also note p=2 diverges for pole alpha=-2 since v_2(-2)=1 > 0
    v2 = v_p(partial.p, 2) - v_p(partial.q, 2)
    assert v2 < 0 and all(vals[p] >= 5 for p in (3, 5, 7))
    print(f'B_red = {B_red}, |int_0^inf e^-t (1-d/dt)g|<1e-32, v_p(S_35)={vals}, v_2(S_35)={v2}')


if __name__ == '__main__':
    verify_multi_prime_Z()
    verify_pure_integer_sym_counterexamples()
    verify_rational_borel_reduction()
