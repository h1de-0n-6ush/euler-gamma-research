r"""Exact verification for Round 19 Independent Task 3 (19C — Strict Clean-Room Blind Experiment):
Independently certifies all quantitative theorems & countermodels discovered by the 10-member
isolated Ultramath team (given ONLY gamma = -Gamma'(1), target gamma not in Q, and zero Rounds 1-18 context):
1. Non-numerical positivity gamma - 1/2 = int_0^inf e^{-t}(1/2 coth(t/2) - 1/t) dt > 0 and
   convergent Laguerre-Hankel-Schur zeta bounds 0 < gamma - 1/2 - v_N^T A_N^{-1} v_N <= 1/(2(N+1)).
2. Odd-zeta exponential period identity gamma = 1 - (1/2)log 2 - T.
3. Kronecker CM limit identity at tau = i: G^4 * X^4 = 4 * pi^3 * exp(gamma).
4. Dwork first-order jet counterexample Q(a) = 1 - (a/2)Gamma(a+1) (Q(0)=1, Q'(0)=-1/2) & p=2 scaling.
5. Barnes spectral zeta mixed-jet degeneracy J_1=-gamma, J_2=1/2, J_3=7/24, J_4=5/24, J_{x+1}=1/2-gamma.
6. q-Gamma midpoint Riemann-sum expansion D(e^{-eps}) = gamma - (5/288)eps^2 + (217/691200)eps^4 + O(eps^6).
"""
from fractions import Fraction as Q
from math import factorial
import flint
import mpmath as mp
import sympy as sp


def verify_positivity_and_laguerre_hankel():
    print('=== 1. Non-numerical positivity & Laguerre-Hankel-Schur zeta bounds ===')
    mp.mp.dps = 60
    # f(t) = 1/(e^t - 1) - 1/t + 1/2 = (1/2)coth(t/2) - 1/t > 0 on (0, inf)
    def f_ker(t):
        if t < mp.mpf('1e-8'):
            return t / 12 - (t**3) / 720 + (t**5) / 30240
        return mp.mpf('0.5') * mp.coth(t / 2) - 1 / t

    # Exact closed-form moments mu_0 = gamma - 1/2, mu_n = (n-1)! * (n*zeta(n+1) - 1 - n/2) for n >= 1
    Nmax = 6
    M_count = 2 * Nmax + 1
    mu = [mp.euler - mp.mpf('0.5')]
    for n in range(1, M_count):
        mu.append(mp.factorial(n - 1) * (n * mp.zeta(n + 1) - 1 - mp.mpf(n) / 2))

    # Cross-check mu_0..mu_4 directly against Laplace quadrature int_0^inf t^n e^{-t} f(t) dt
    for n in range(5):
        val_q = mp.quad(lambda t: (t**n) * mp.exp(-t) * f_ker(t), [0, 1, 10, mp.inf])
        assert abs(val_q - mu[n]) < mp.mpf('1e-35'), f'moment mismatch at n={n}'

    # Compute exact Schur bounds 0 < (gamma - 1/2) - v_N^T A_N^{-1} v_N <= 1/(2(N+1)) for N=1..6
    gaps = []
    for N in range(1, Nmax + 1):
        A = mp.matrix([[mu[i + j + 2] for j in range(N)] for i in range(N)])
        v = mp.matrix([mu[i + 1] for i in range(N)])
        schur_approx = (v.T * (A**-1) * v)[0]
        gap = mu[0] - schur_approx
        bound = mp.mpf(1) / (2 * (N + 1))
        assert gap > 0 and gap <= bound
        if N > 1:
            assert gap < gaps[-1][1]  # strictly decreasing residual
        gaps.append((N, gap, bound))
    print('Moments mu_0..mu_4 matched quadrature to 35 digits; Laguerre-Hankel-Schur residuals:')
    for N, gap, bound in gaps:
        print(f'  N={N}: 0 < gap={mp.nstr(gap, 8)} <= 1/(2(N+1))={mp.nstr(bound, 6)}')


def verify_odd_zeta_period():
    print('=== 2. Odd-zeta exponential period identity gamma = 1 - (1/2)log 2 - T ===')
    mp.mp.dps = 55
    # T = sum_{n>=1} (zeta(2n+1) - 1)/(2n+1)
    T_series = mp.nsum(lambda n: (mp.zeta(2 * n + 1) - 1) / (2 * n + 1), [1, mp.inf])
    # Integral representation T = int_0^inf [e^{-t}/(e^t - 1)] * [(sinh(t) - t)/t] dt
    def integrand(t):
        if t < mp.mpf('1e-8'):
            return (t / 6 + t**3 / 120) * mp.exp(-t) / (1 + t / 2 + t**2 / 6)
        return (mp.exp(-t) / (mp.exp(t) - 1)) * ((mp.sinh(t) - t) / t)

    T_int = mp.quad(integrand, [0, 1, 10, mp.inf])
    gamma_recon = 1 - mp.mpf('0.5') * mp.log(2) - T_series
    assert abs(T_series - T_int) < mp.mpf('1e-40')
    assert abs(gamma_recon - mp.euler) < mp.mpf('1e-45')
    print(f'T={mp.nstr(T_series, 16)}, |T_series-T_int|={mp.nstr(abs(T_series-T_int), 3)}, |gamma-(1-1/2 log2-T)|<1e-45 PASS')


def verify_kronecker_cm_identity():
    print('=== 3. Kronecker CM limit identity at tau=i: G^4 * X^4 = 4*pi^3*exp(gamma) ===')
    mp.mp.dps = 50
    # beta(s) = L(s, chi_4) = sum_{n>=0} (-1)^n / (2n+1)^s (analytic at s=1!)
    chi4 = [0, 1, 0, -1]
    beta_1 = mp.dirichlet(1, chi4)
    assert abs(beta_1 - mp.pi / 4) < mp.mpf('1e-45')
    beta_p1 = mp.dirichlet(1, chi4, derivative=1)
    G = mp.gamma(mp.mpf('0.25'))
    X = mp.exp(beta_p1 / mp.pi)
    lhs = (G**4) * (X**4)
    rhs = 4 * (mp.pi**3) * mp.exp(mp.euler)
    rel_err = abs(lhs - rhs) / rhs
    assert rel_err < mp.mpf('1e-35')
    # Also check eta(i) = G / (2 * pi^(3/4))
    q_i = mp.exp(-2 * mp.pi)
    eta_i = (q_i ** (mp.mpf(1) / 24)) * mp.qp(q_i)
    eta_pred = G / (2 * (mp.pi ** (mp.mpf(3) / 4)))
    assert abs(eta_i - eta_pred) < mp.mpf('1e-45')
    print(f'eta(i)=G/(2pi^(3/4)) PASS; G^4*X^4={mp.nstr(lhs, 16)}, rel_err={mp.nstr(rel_err, 3)} PASS')


def verify_dwork_jet_counterexample():
    print('=== 4. Dwork first-order jet counterexample Q(a) = 1 - (a/2)Gamma(a+1) ===')
    a = sp.Symbol('a')
    # Q(a) = 1 + (1/2) int_0^inf x^a (1 - x) e^{-x} dx = 1 + (1/2)(Gamma(a+1) - Gamma(a+2)) = 1 - (a/2)Gamma(a+1)
    Q_expr = sp.simplify(1 + sp.Rational(1, 2) * (sp.gamma(a + 1) - sp.gamma(a + 2)))
    assert sp.simplify(Q_expr - (1 - a * sp.gamma(a + 1) / 2)) == 0
    assert Q_expr.subs(a, 0) == 1
    assert sp.simplify(sp.diff(Q_expr, a).subs(a, 0)) == sp.Rational(-1, 2)
    # p=2 Dwork pi satisfies pi^(2-1) = -2 => pi = -2, so pi * (-1/2) = 1 in Z_2^x
    pi_2 = sp.Integer(-2)
    assert pi_2 * sp.Rational(-1, 2) == 1
    print('Symbolic Q(0)=1, Q\'(0)=-1/2 PASS (gamma cancels!); at p=2, pi=-2 => pi*(-1/2)=1 in Z_2^x PASS')


def verify_barnes_mixed_jet():
    print('=== 5. Barnes spectral zeta mixed-jet degeneracy ===')
    # Z_N(s, 1) = sum_{r=0}^{N-1} c_{N,r} zeta(s-r) where P_N(j) = binom(j+N-2, N-1) = sum c_{N,r} j^r
    # J_N = d_s d_a Z_N|_{(0,1)} = -c_{N,0}*gamma - sum_{r=1}^{N-1} c_{N,r}*zeta(1-r)
    # Recall zeta(1-r) = -B_r / r for r >= 1 (with B_1 = -1/2 in sympy? Wait: sympy.bernoulli(1) = +1/2!)
    # Check sympy.zeta(1-r) directly!
    j = sp.Symbol('j')
    results = {}
    for N in range(1, 6):
        P_N = sp.expand(sp.prod([j + k for k in range(N - 1)]) / sp.Integer(factorial(N - 1)))
        poly = sp.Poly(P_N, j)
        c0 = poly.nth(0)
        rat_part = sum(-poly.nth(r) * sp.zeta(1 - r) for r in range(1, N))
        results[N] = (c0, sp.simplify(rat_part))
    assert results[1] == (1, 0)
    assert results[2] == (0, sp.Rational(1, 2))
    assert results[3] == (0, sp.Rational(7, 24))
    assert results[4] == (0, sp.Rational(5, 24))
    # Verify polynomial spectral zeta P(x) = x + 1 => J_{x+1} = 1/2 - gamma < 0 (Arb certified)
    flint.ctx.dps = 40
    J_x1 = flint.arb(1) / 2 - flint.arb.const_euler()
    assert J_x1 < 0
    print(f'Barnes J_N (coeff of -gamma, rational part): {results}; J_(x+1)=1/2-gamma={J_x1.str(10, radius=True)} < 0 PASS')


def verify_q_gamma_midpoint_expansion():
    print('=== 6. q-Gamma midpoint Riemann-sum expansion D(e^{-eps}) ===')
    # Exact symbolic derivation of gamma_{e^{-eps}} = log(1 - e^{-eps}) + eps * L(eps)
    # where L(eps) ~ (gamma - log eps)/eps + 1/4 - sum_{k>=1} zeta(1-2k)^2 * eps^{2k-1} / (2k-1)!
    eps = sp.Symbol('eps')
    log_part = sp.series(sp.log((1 - sp.exp(-eps)) / eps), eps, 0, 7).removeO()
    L_tail = sp.Rational(1, 4) * eps - sum((sp.zeta(1 - 2 * k) ** 2) * (eps ** (2 * k)) / factorial(2 * k - 1) for k in range(1, 4))
    gamma_q_poly = sp.expand(log_part + L_tail)
    # Check exact coefficients of gamma_{e^{-eps}} - gamma through eps^6
    c1 = gamma_q_poly.coeff(eps, 1)
    c2 = gamma_q_poly.coeff(eps, 2)
    c3 = gamma_q_poly.coeff(eps, 3)
    c4 = gamma_q_poly.coeff(eps, 4)
    assert c1 == sp.Rational(-1, 4)
    assert c2 == sp.Rational(5, 144)
    assert c3 == 0
    assert c4 == sp.Rational(-31, 86400)
    # Midpoint form D(e^{-eps}) = 2*gamma_{e^{-eps/2}} - gamma_{e^{-eps}}
    D_poly = sp.expand(2 * gamma_q_poly.subs(eps, eps / 2) - gamma_q_poly)
    d1 = D_poly.coeff(eps, 1)
    d2 = D_poly.coeff(eps, 2)
    d3 = D_poly.coeff(eps, 3)
    d4 = D_poly.coeff(eps, 4)
    assert d1 == 0
    assert d2 == sp.Rational(-5, 288)
    assert d3 == 0
    assert d4 == sp.Rational(217, 691200)

    # Independent high-precision numerical check via direct Lambert series S(q) = sum_{m>=1} q^m/(1-q^m)
    mp.mp.dps = 50
    def S_lambert(q):
        # Clausen acceleration: sum_{m>=1} q^m/(1-q^m) = sum_{n>=1} q^{n^2} * (1 + q^n)/(1 - q^n)
        s = mp.mpf(0)
        n = 1
        while True:
            qn = q**n
            term = (q ** (n * n)) * (1 + qn) / (1 - qn)
            s += term
            if term < mp.mpf('1e-48'):
                break
            n += 1
        return s

    for e_str in ('0.1', '0.01', '0.001'):
        ev = mp.mpf(e_str)
        q = mp.exp(-ev)
        sq = mp.exp(-ev / 2)
        gq = mp.log(1 - q) + ev * S_lambert(q)
        gsq = mp.log(1 - sq) + (ev / 2) * S_lambert(sq)
        Dq = 2 * gsq - gq
        # Check exact midpoint identity D(q) = log((1-sqrt(q))/(1+sqrt(q))) + (S(q) - S(sqrt(q)))*log(q)
        Dq_alt = mp.log((1 - sq) / (1 + sq)) + (S_lambert(q) - S_lambert(sq)) * (-ev)
        assert abs(Dq - Dq_alt) < mp.mpf('1e-45')
        # Check expansion remainder against O(eps^6)
        pred_g = mp.euler - ev / 4 + mp.mpf(5) / 144 * ev**2 - mp.mpf(31) / 86400 * ev**4
        pred_D = mp.euler - mp.mpf(5) / 288 * ev**2 + mp.mpf(217) / 691200 * ev**4
        assert abs(gq - pred_g) < mp.mpf('1e-3') * (ev**6)
        assert abs(Dq - pred_D) < mp.mpf('1e-3') * (ev**6)
    print(f'Symbolic gamma_q coeffs (eps^1..4): ({c1}, {c2}, {c3}, {c4}); midpoint D(q) coeffs: ({d1}, {d2}, {d3}, {d4}) PASS')
    print('Direct Clausen-Lambert quadrature matches D(e^{-eps}) = gamma - (5/288)eps^2 + (217/691200)eps^4 + O(eps^6) PASS')


if __name__ == '__main__':
    verify_positivity_and_laguerre_hankel()
    verify_odd_zeta_period()
    verify_kronecker_cm_identity()
    verify_dwork_jet_counterexample()
    verify_barnes_mixed_jet()
    verify_q_gamma_midpoint_expansion()
