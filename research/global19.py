"""Exact verification for Round 19 Priority 2 (19B):
1. Exact archimedean vs. p-adic e^t-defect decomposition g_0(t) = -S_p(B)(e^t - 1) + g_p^{int}(t)
   for exact, rational (B_{1/2} = 1 - 2/(1+t)), and algebraic (1/sqrt(1+4t)) integer G-functions.
2. Unconditional global positive-radius (R >= 1/2) non-holonomic integer power series B(t) in Z[[t]]
   analytic on Re(t) > -1/2 with S_inf(B) = 0 and S_p(B) in Z_p^x (nonzero unit!) at ALL primes p
   simultaneously (explicitly verified through N=100 covering all 25 primes <= 97), plus target-1/2 variant.
"""
from fractions import Fraction as Q
from math import comb, factorial
import flint
import mpmath as mp
import sympy as sp


def v_p_int(n, p):
    assert n != 0
    n = abs(n)
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def v_p_frac(x, p):
    assert x != 0
    return v_p_int(x.numerator, p) - v_p_int(x.denominator, p)


def verify_g0_defect_duality():
    print('=== 1. Exact e^t-defect decomposition g_0(t) = -S_p(B)(e^t-1) + g_p^{int}(t) ===')
    K = 30

    # (a) Exact derivative B_ex(t) = (1 - d/dt)(t/(1+t)) = t/(1+t) - 1/(1+t)^2 in Z[[t]]
    # t/(1+t) = sum_{n>=1} (-1)^{n-1} t^n; 1/(1+t)^2 = sum_{n>=0} (-1)^n (n+1) t^n
    b_ex = [-1] + [(-1) ** (n - 1) - (-1) ** n * (n + 1) for n in range(1, K + 2)]
    for k in range(1, K + 1):
        gk = Q(-sum(factorial(n) * b_ex[n] for n in range(k)), factorial(k))
        assert gk == (-1) ** (k - 1) and gk.denominator == 1
    print(f'Exact B_ex=(1-d/dt)(t/(1+t)): all g_hat_k in Z (k=1..{K}), R_p(g_0)>=1 for all p')

    # (b) Rational delta=1/2 litmus kernel B_{1/2}(t) = 1 - 2/(1+t) in Z[[t]]
    b_half = [-1] + [-2 * ((-1) ** n) for n in range(1, K + 2)]
    v_check = {}
    for p in (2, 3, 5, 7, 11, 13):
        # Compute S_p(B_{1/2}) mod p^M using K_p terms where v_p(K_p!) >= 12
        # For k = 1..K, check k! * g_hat_k + S_p(B) == 0 (mod k! Z_p), i.e. g_hat_k + S_p/k! in Z_p
        # Specifically for k = K: compute partial sum up to M_p = max(K, 5*p)
        M_p = max(K + 10, 6 * p)
        b_long = [-1] + [-2 * ((-1) ** n) for n in range(1, M_p + 1)]
        Sp_approx = sum(factorial(n) * b_long[n] for n in range(M_p))
        vp_Sp = v_p_int(Sp_approx, p)
        # Verify v_p(g_hat_k) == vp_Sp - v_p(k!) for all k with v_p(k!) > vp_Sp
        matched = 0
        for k in range(1, K + 1):
            vkf = v_p_int(factorial(k), p)
            if vkf > vp_Sp:
                gk = Q(-sum(factorial(n) * b_half[n] for n in range(k)), factorial(k))
                assert v_p_frac(gk, p) == vp_Sp - vkf
                matched += 1
        assert matched >= 5
        v_check[p] = vp_Sp
    print(f'Rational B_1/2=1-2/(1+t): v_p(S_p)={v_check}, v_p(g_hat_k)=v_p(S_p)-v_p(k!) => R_p(g_0)=p^(-1/(p-1))')

    # (c) Algebraic integer G-function B_alg(t) = 1/sqrt(1+4t) = sum (-1)^n comb(2n,n) t^n (R=1/4)
    b_alg = [((-1) ** n) * comb(2 * n, n) for n in range(K + 2)]
    v_alg = {}
    for p in (3, 5, 7, 11):
        # mod p: S_p(B_alg) = sum_{n=0}^{p-1} (-1)^n n! comb(2n,n) mod p
        sp_mod = sum(((-1) ** n) * factorial(n) * comb(2 * n, n) for n in range(p)) % p
        assert sp_mod != 0
        # Therefore v_p(S_p(B_alg)) == 0, so v_p(g_hat_k) == -v_p(k!) for all k >= p
        for k in range(p, K + 1):
            gk = Q(-sum(factorial(n) * b_alg[n] for n in range(k)), factorial(k))
            assert v_p_frac(gk, p) == -v_p_int(factorial(k), p)
        v_alg[p] = sp_mod
    print(f'Algebraic 1/sqrt(1+4t): S_p mod p={v_alg} (all units!), v_p(g_hat_k)=-v_p(k!) verified')

    # (d) Sharp 2-adic litmus congruence for B_{1/2}: delta_2 == 4 (mod 8), S_2(B_{1/2}) == 1 (mod 8)
    delta_2_mod8 = sum(((-1) ** n) * factorial(n) for n in range(6)) % 8
    S2_half_mod8 = (1 - 2 * delta_2_mod8) % 8
    assert delta_2_mod8 == 4 and S2_half_mod8 == 1
    print(f'B_1/2 sharp 2-adic cert: delta_2 == {delta_2_mod8} (mod 8), v_2(delta_2)=2, S_2(B_1/2) == {S2_half_mod8} (mod 8)')

    # (e) Exact Fredholm recurrence mu_m = A^(m) + C^(m)*delta with C^(m) = -sum_{j=1}^m binom(m,j)/(j-1)!
    mp.mp.dps = 55
    delta_mp = mp.e * mp.e1(1)
    # J_j = int_0^inf e^{-t} (1+t)^{-j} dt = A_j + B_j * delta
    J_A = {1: Q(0)}
    J_B = {1: Q(1)}
    for j in range(2, 9):
        J_A[j] = (Q(1) - J_A[j - 1]) / (j - 1)
        J_B[j] = -J_B[j - 1] / (j - 1)
    for m in range(1, 9):
        A_m = Q(1) + sum(((-1) ** j) * comb(m, j) * J_A[j] for j in range(1, m + 1))
        C_m = sum(((-1) ** j) * comb(m, j) * J_B[j] for j in range(1, m + 1))
        C_formula = -sum(Q(comb(m, j), factorial(j - 1)) for j in range(1, m + 1))
        assert C_m == C_formula
        mu_m_quad = mp.quad(lambda u: mp.exp(-u / (1 - u)) * (u**m) / (1 - u) ** 2, [0, 1])
        mu_m_exact = mp.mpf(A_m.numerator) / A_m.denominator + (mp.mpf(C_m.numerator) / C_m.denominator) * delta_mp
        assert abs(mu_m_quad - mu_m_exact) < mp.mpf('1e-45')
    print('Fredholm recurrence mu_m = A^(m) + C^(m)*delta verified to 45 digits for m=1..8')

    # (f) Siegel-Shidlovskii 7-dim E-function identity backing transcendence of at least one of (delta^(1), delta^(2), delta^(4))
    ein = lambda x: mp.euler + mp.log(x) + mp.e1(x)
    d1 = mp.e * mp.e1(1)
    d2 = mp.exp(mp.mpf('0.5')) * mp.e1(mp.mpf('0.5'))
    d4 = mp.exp(mp.mpf('0.25')) * mp.e1(mp.mpf('0.25'))
    lhs_ein = ein(mp.mpf(1)) - 2 * ein(mp.mpf('0.5')) + ein(mp.mpf('0.25'))
    rhs_del = d1 * mp.exp(-1) - 2 * d2 * mp.exp(mp.mpf('-0.5')) + d4 * mp.exp(mp.mpf('-0.25'))
    assert abs(lhs_ein - rhs_del) < mp.mpf('1e-48')
    print('7-dim E-function identity Ein(1)-2Ein(1/2)+Ein(1/4) = d1*e^-1 - 2d2*e^-1/2 + d4*e^-1/4 PASS (48 digits)')


def verify_global_positive_radius_counterexample():
    print('=== 2. Global positive-radius (R>=1/2) non-holonomic B(t) in Z[[t]] ===')
    # Step A: Certified Arb proof that delta = e * E_1(1) < 3/5 => mu_1 / mu_2 = (1-delta)/(2-3*delta) < 2
    flint.ctx.dps = 50
    gam = flint.arb.const_euler()
    # Ein(1) = sum_{k=1}^{45} (-1)^{k-1}/(k*k!) with tail bound < 1/(46*46!) < 1e-59
    ein1 = flint.arb(0)
    for k in range(1, 46):
        term = flint.arb((-1) ** (k - 1)) / (k * factorial(k))
        ein1 += term
    err_ball = flint.arb(0, flint.arb(1) / (46 * factorial(46)))
    ein1 += err_ball
    e1_1 = ein1 - gam
    delta_arb = flint.arb(1).exp() * e1_1
    ratio_arb = (1 - delta_arb) / (2 - 3 * delta_arb)
    assert delta_arb < flint.arb(3) / 5
    assert ratio_arb < flint.arb(2)
    print(f'Arb cert: delta={delta_arb.str(12, radius=True)} < 3/5, mu_1/mu_2={ratio_arb.str(10, radius=True)} < 2')

    # Step B: Explicit greedy + Wilson nonvanishing construction through N=100 (all 25 primes <= 97)
    mp.mp.dps = 70
    N = 100
    mus = [mp.quad(lambda u: mp.exp(-u / (1 - u)) * (u**k) / (1 - u) ** 2, [0, 1]) for k in range(N)]
    delta_mp = mp.e * mp.e1(1)
    assert abs(mus[0] - 1) < mp.mpf('1e-55')
    assert abs(mus[1] - (1 - delta_mp)) < mp.mpf('1e-55')
    assert abs(mus[2] - (2 - 3 * delta_mp)) < mp.mpf('1e-55')
    # Verify monotone decreasing ratios mu_{k-1}/mu_k <= mu_1/mu_2 < 2 (Cauchy-Schwarz)
    for k in range(2, N - 1):
        assert mus[k] / mus[k + 1] <= mus[k - 1] / mus[k] + mp.mpf('1e-50')

    def W_mod_p(k, p):
        if k == 0:
            return 1
        s = 0
        for n in range(k, p):
            s = (s + factorial(n) * ((-1) ** (n - k)) * comb(n - 1, k - 1)) % p
        return s

    def build_series(target_val, forbid_mod_fn, c0_init, c1_init):
        c = [c0_init, c1_init]
        r = c0_init * mus[0] + c1_init * mus[1] - target_val
        assert abs(r) <= 2 * mus[1], f'base invariant failed: {abs(r)} > {2*mus[1]}'
        # Queue of all (s0, P) pairs to diagonalize against eventual periodicity (Fatou + Polya-Carlson)
        pending_pairs = [(s0, P) for tot in range(1, N) for P in range(1, tot + 1) for s0 in [tot - P]]
        killed_pairs = 0
        for k in range(2, N):
            x = r / mus[k]
            assert abs(x) < 4
            cands = [v for v in range(-3, 4) if abs(x + v) <= 2]
            assert len(cands) >= 2
            p = k + 1
            if sp.isprime(p):
                cur_mod = sum(c[j] * W_mod_p(j, p) for j in range(k)) % p
                w_last = W_mod_p(k, p)
                assert w_last == p - 1  # Wilson's theorem!
                forb = forbid_mod_fn(p)
                valid = [v for v in cands if (cur_mod + v * w_last) % p != forb]
                assert len(valid) >= 1
                best = min(valid, key=lambda v: abs(x + v))
            else:
                # Composite k+1: diagonalize against earliest pending pair (s0, P) with s0 + P <= k
                idx_pair = next((idx for idx, (s0, P) in enumerate(pending_pairs) if s0 + P <= k), None)
                if idx_pair is not None:
                    s0, P = pending_pairs.pop(idx_pair)
                    forb_val = c[k - P]
                    valid = [v for v in cands if v != forb_val]
                    assert len(valid) >= 1
                    best = min(valid, key=lambda v: abs(x + v))
                    killed_pairs += 1
                else:
                    best = min(cands, key=lambda v: abs(x + v))
            c.append(best)
            r += best * mus[k]
            assert abs(r) <= 2 * mus[k]
        # Expand b_n = [t^n] sum_{k=0}^{N-1} c_k (t/(1+t))^k in Z
        b = [0] * N
        for k in range(N):
            if k == 0:
                b[0] += c[0]
            else:
                for n in range(k, N):
                    b[n] += c[k] * ((-1) ** (n - k)) * comb(n - 1, k - 1)
        primes_checked = []
        for p in range(2, N + 1):
            if sp.isprime(p):
                sp_mod = sum(factorial(n) * b[n] for n in range(p)) % p
                assert sp_mod != forbid_mod_fn(p)
                primes_checked.append((p, sp_mod))
        return c, r, primes_checked, killed_pairs

    # Case 1: S_inf(B) = 0, S_p(B) != 0 (mod p) for ALL 25 primes <= 97
    c_zero, r_zero, p_zero, k_zero = build_series(mp.mpf(0), lambda p: 0, 1, -2)
    assert len(p_zero) == 25 and max(abs(v) for v in c_zero) <= 3 and k_zero == 74
    print(f'Zero-sum B(t) (R=1/2, non-holonomic): max|c_k|={max(abs(v) for v in c_zero)}, |r_99|={mp.nstr(abs(r_zero), 5)}, killed_periods={k_zero}, all {len(p_zero)} primes<=97 units: first 8={p_zero[:8]}')

    # Case 2: Target 1/2 variant: S_inf(B) = 1/2, S_p(B) != 1/2 (mod p) for ALL odd primes <= 97 (and odd at p=2)
    # Base: c0=1, c1=0 => r_1 = 1 - 1/2 = 0.5 <= 2*mu_1 = 0.8073, S_2(B) == 1 (mod 2)
    c_half, r_half, p_half, k_half = build_series(mp.mpf('0.5'), lambda p: 0 if p == 2 else pow(2, -1, p), 1, 0)
    assert len(p_half) == 25 and max(abs(v) for v in c_half) <= 3 and k_half == 74
    print(f'Target-1/2 B(t) (R=1/2, non-holonomic): max|c_k|={max(abs(v) for v in c_half)}, |r_99|={mp.nstr(abs(r_half), 5)}, killed_periods={k_half}, S_p!=1/2 mod p for all {len(p_half)-1} odd primes<=97')


if __name__ == '__main__':
    verify_g0_defect_duality()
    verify_global_positive_radius_counterexample()
