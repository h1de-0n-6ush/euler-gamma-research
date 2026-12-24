"""Exact verification for Round 18A, 18C, and 18D:
1. Sym^d(F_p) dual Frobenius orbits, exact beta_{d-m} valuations, and p-adic Smith invariants
   in the original Z-basis (X^m Y^{d-m}) across non-Wilson and Wilson primes.
2. Exact 3x3 Stokes-monodromy-central-connection identity and centralizer blindness to gamma,
   plus Arb certificate for u_{1/2}(x) exponential growth.
3. Explicit Legendre integral forms and exact Type-I Hermite-Pade forms for (1, e^{-z}, Ein(z)).
"""
import csv
from fractions import Fraction as Q
from itertools import combinations
from math import comb, factorial, lcm
import flint
import mpmath as mp
import sympy as sp
import local06


def v_p_int(n, p, cap=999):
    if n == 0:
        return cap
    n = abs(n)
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def smith_exponents_mod_pk(mat, p, K):
    """Exact p-adic Smith normal form exponents of an integer matrix modulo p^K."""
    mod = p**K
    n = len(mat)
    A = [[x % mod for x in row] for row in mat]
    exps = []
    for step in range(n):
        best_v = K
        piv = None
        for r in range(step, n):
            for c in range(step, n):
                val = A[r][c] % mod
                if val != 0:
                    vp = v_p_int(val, p, K)
                    if vp < best_v:
                        best_v = vp
                        piv = (r, c)
        assert piv is not None and best_v < K, f'precision p^{K} exhausted at step {step}'
        r0, c0 = piv
        A[step], A[r0] = A[r0], A[step]
        for r in range(n):
            A[r][step], A[r][c0] = A[r][c0], A[r][step]
        exps.append(best_v)
        pv = A[step][step]
        unit = (pv // (p**best_v)) % (p ** (K - best_v))
        inv_u = pow(unit, -1, p ** (K - best_v))
        # Eliminate column step below pivot
        for r in range(step + 1, n):
            if A[r][step] % mod != 0:
                q_mul = ((A[r][step] // (p**best_v)) * inv_u) % mod
                for c in range(step, n):
                    A[r][c] = (A[r][c] - q_mul * A[step][c]) % mod
        # Eliminate row step right of pivot
        for c in range(step + 1, n):
            A[step][c] = 0
    return tuple(exps)


def predicted_smith(coeffs, w):
    """Combinatorial formula M_t = min_{|K|=t} [sum eps_k + sum (t-1-i) k_i]."""
    d = len(coeffs) - 1
    eps = {}
    for m in range(d + 1):
        r_star = min(r for r in range(m, d + 1) if coeffs[r] != 0)
        eps[d - m] = w * (r_star - m)
    M = [0]
    for t in range(1, d + 2):
        best = 10**9
        for Kset in combinations(range(d + 1), t):
            val = sum(eps[k] for k in Kset) + sum((t - 1 - i) * Kset[i] for i in range(t - 1))
            if val < best:
                best = val
        M.append(best)
    return tuple(M[t] - M[t - 1] for t in range(1, d + 2)), eps


def orbit_matrix_mod_pk(coeffs, Bp, p, K):
    """Build (d+1)x(d+1) dual orbit matrix O_d(P~; F_p) in original Z-basis (X^m Y^{d-m}) mod p^K."""
    mod = p**K
    d = len(coeffs) - 1
    # Cur vector represents sum_{m=0}^d v[m] X^m Y^{d-m}.
    # Pullback F_p^*(X) = X + B_p Y, F_p^*(Y) = p Y:
    # (X + B_p Y)^m (p Y)^{d-m} = p^{d-m} sum_{r=0}^m comb(m,r) B_p^{m-r} X^r Y^{d-r}
    cols = []
    cur = [c % mod for c in coeffs]
    for j in range(d + 1):
        cols.append(cur)
        nxt = [0] * (d + 1)
        for m in range(d + 1):
            cm = cur[m]
            if cm == 0:
                continue
            pm = pow(p, d - m, mod)
            bpow = 1
            for r in range(m, -1, -1):
                nxt[r] = (nxt[r] + cm * pm * comb(m, r) * bpow) % mod
                bpow = (bpow * Bp) % mod
        cur = nxt
    return [[cols[j][m] for j in range(d + 1)] for m in range(d + 1)]


def verify_symd_frob():
    print('=== 1. Sym^d(F_p) dual Frobenius orbits & exact p-adic Smith invariants ===')
    # Load certified local06.csv
    csv_B = {}
    with open('local06.csv', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            p = int(row['prime'])
            k = int(row['k'])
            csv_B[p] = (int(row['B_mod_p_pow_kplus1']), k + 1)

    # 1a. Check P(X) = 2X - 1 (the 1/2 control) at ALL 15 primes in local06.csv
    smith_half = {}
    for p in sorted(csv_B):
        Bp, K = csv_B[p]
        O1 = orbit_matrix_mod_pk([-1, 2], Bp, p, K)
        exps = smith_exponents_mod_pk(O1, p, K)
        expected = (0, 1) if p == 2 else (0, 0)
        assert exps == expected, f'2X-1 failed at p={p}: {exps}'
        smith_half[p] = exps
    print(f'P(X)=2X-1 full rank at all 15 primes (2..47): p=2->{smith_half[2]}, odd p->(0, 0)')

    # 1b. Compute high-enough precision B_p for p in {5, 7, 11, 13, 17, 19} (includes Wilson p=5,13!)
    high_B = {}
    for p in (5, 7, 11, 13, 17, 19):
        k_need = 9 if p in (5, 13) else 7
        cp = local06.C(p, 0, k_need)
        Bp = p * cp
        # Cross-check against local06.csv
        B_csv, K_csv = csv_B[p]
        assert Bp % (p**K_csv) == B_csv
        w = v_p_int(Bp, p, k_need + 1)
        assert w == (2 if p in (5, 13) else 1)
        high_B[p] = (Bp, k_need + 1, w)

    polys = [
        ('X^2-X-1', [-1, -1, 1]),
        ('X^2-2', [-2, 0, 1]),
        ('X^3+X^2-X+1', [1, -1, 1, 1]),
        ('X^3-X-1', [-1, -1, 0, 1]),
        ('X^3-2', [-2, 0, 0, 1]),
    ]
    for name, coeffs in polys:
        d = len(coeffs) - 1
        res_nw = None
        res_w = None
        for p in (5, 7, 11, 13, 17, 19):
            Bp, K, w = high_B[p]
            assert p > max(d, max(abs(c) for c in coeffs))
            # Check exact beta_{d-m} valuations
            mod = p**K
            cp = (Bp * pow(p - 1, -1, mod)) % mod
            pred_s, eps = predicted_smith(coeffs, w)
            for m in range(d + 1):
                beta = 0
                for r in range(m, d + 1):
                    beta = (beta + comb(r, m) * coeffs[r] * pow(cp, r - m, mod)) % mod
                assert v_p_int(beta, p, K) == eps[d - m]
            # Compute Smith invariants in original Z-basis
            Od = orbit_matrix_mod_pk(coeffs, Bp, p, K)
            got_s = smith_exponents_mod_pk(Od, p, K)
            assert got_s == pred_s, f'{name} p={p}: got {got_s} != pred {pred_s}'
            # Check determinant valuation
            det_v_pred = comb(d + 1, 3) + sum(eps.values())
            assert sum(got_s) == det_v_pred
            if w == 1:
                res_nw = got_s
            else:
                res_w = got_s
        print(f'P(X)={name:12s}: non-Wilson(7,11,17,19) Smith={res_nw} sum={sum(res_nw)} | Wilson(5,13) Smith={res_w} sum={sum(res_w)}')

    # 1c. Symbolic check at infinity: P(alpha)=0 => rank(O_d) <= d, and P^2 => corank >= 2
    a, q, X, Y = sp.symbols('a q X Y')
    # General cubic P(X) = (X - a)(X^2 + b X + c) -> set b=1, c=2
    for deg, expr in [(2, (X - a * Y) * (X + Y)), (3, (X - a * Y) * (X**2 + X * Y + 2 * Y**2))]:
        cols = []
        cur = sp.expand(expr)
        for j in range(deg + 1):
            poly = sp.Poly(cur, X, Y)
            cols.append([poly.coeff_monomial(X**m * Y**(deg - m)) for m in range(deg + 1)])
            cur = sp.expand(cur.subs({X: X + (q - 1) * a * Y, Y: q * Y}, simultaneous=True))
        M_inf = sp.Matrix(cols).T
        assert sp.simplify(M_inf.det()) == 0
    # P^2 corank >= 2 check for d=1 -> P^2 has deg 2, matrix 3x3 has rank <= 1 (corank >= 2)
    cur = sp.expand((X - a * Y) ** 2)
    cols = []
    for j in range(3):
        poly = sp.Poly(cur, X, Y)
        cols.append([poly.coeff_monomial(X**m * Y**(2 - m)) for m in range(3)])
        cur = sp.expand(cur.subs({X: X + (q - 1) * a * Y, Y: q * Y}, simultaneous=True))
    assert sp.Matrix(cols).T.rank() == 1
    print('Symbolic inf-place check PASS: P(a)=0 => det O_d = 0; P^2 => corank >= 2')


def verify_stokes_and_half_control():
    print('=== 2. Exact 3x3 Stokes-monodromy-connection identity & 1/2 control ===')
    g, dlt, tpi = sp.symbols('gamma delta tpi')
    M0 = sp.Matrix([[1, 0, tpi], [0, 1, 0], [0, 0, 1]])
    Minf_hat = sp.Matrix([[1, 0, tpi], [0, 1, 0], [0, 0, 1]])
    St_pi = sp.Matrix([[1, -tpi, 0], [0, 1, 0], [0, 0, 1]])
    C0inf = sp.Matrix([[1, g, 0], [0, 1, 0], [0, 1, 1]])
    U_shift = sp.Matrix([[1, dlt, 0], [0, 1, 0], [0, 0, 1]])

    lhs = sp.simplify(Minf_hat * St_pi)
    rhs = sp.simplify(C0inf * M0 * C0inf.inv())
    assert lhs == rhs
    assert sp.simplify(U_shift * M0 - M0 * U_shift) == sp.zeros(3, 3)
    assert sp.simplify((U_shift * C0inf) * M0 * (U_shift * C0inf).inv() - lhs) == sp.zeros(3, 3)

    # Verify differential equation Y' = A(z) Y on Phi_0 = [v1, v2, v3] and w2
    z = sp.Symbol('z', positive=True)
    A = sp.Matrix([[0, 0, 0], [0, -1, 0], [1 / z, -1 / z, 0]])
    v1 = sp.Matrix([0, 0, 1])
    v3 = sp.Matrix([1, 0, sp.log(z)])
    assert sp.simplify(sp.diff(v1, z) - A * v1) == sp.zeros(3, 1)
    assert sp.simplify(sp.diff(v3, z) - A * v3) == sp.zeros(3, 1)
    # Check v2' = A v2 using Ein'(z) = (1 - e^{-z})/z and w2' = A w2 using E1'(z) = -e^{-z}/z
    assert sp.simplify((1 - sp.exp(-z)) / z - (A * sp.Matrix([1, sp.exp(-z), 0]))[2]) == 0
    assert sp.simplify((-sp.exp(-z)) / z - (A * sp.Matrix([0, sp.exp(-z), 0]))[2]) == 0

    # Certified Arb bound on |1/2 - gamma| and numerical check of u_{1/2}(x)
    flint.ctx.dps = 50
    gam = flint.arb.const_euler()
    diff_half = gam - flint.arb(1) / 2
    assert diff_half > flint.arb('0.07721566')
    mp.mp.dps = 45
    for x in (1, 2, 5):
        xm = mp.mpf(x)
        # Series representation u_{1/2}(x) = (e^x - 1)(log x + 1/2) - sum_{n>=1} H_n x^n / n!
        s_ser = (mp.exp(xm) - 1) * (mp.log(xm) + mp.mpf('0.5'))
        Hn = mp.mpf(0)
        for n in range(1, 140):
            Hn += mp.mpf(1) / n
            s_ser -= Hn * (xm**n) / mp.factorial(n)
        s_asy = (mp.mpf('0.5') - mp.euler) * mp.exp(xm) - mp.log(xm) - mp.mpf('0.5') - mp.exp(xm) * mp.e1(xm)
        assert abs(s_ser - s_asy) < mp.mpf('1e-35')
    print(f'3x3 Stokes identity Minf_hat*St_pi == C*M0*C^-1 PASS (free gamma); gamma-1/2 = {diff_half.str(12, radius=True)}')


def verify_hermite_pade_and_legendre():
    print('=== 3. Legendre integral & Type-I Hermite-Pade for (1, e^-z, Ein(z)) ===')
    mp.mp.dps = 65
    Ein1 = mp.euler + mp.e1(1)
    u = sp.Symbol('u')
    # 3a. Explicit Legendre integral forms L_n I_n(1) = L_n Ein(1) + A_tilde + B_tilde e^{-1} > 0
    for n in (2, 4, 8, 12, 16):
        P = sp.expand(sp.diff(u**n * (1 - u) ** n, u, n) / factorial(n))
        assert P.subs(u, 0) == 1
        Q_poly = sp.expand(sp.cancel((P - 1) / u))
        B = sum(sp.diff(Q_poly, u, j).subs(u, 1) for j in range(n))
        A = sp.integrate(Q_poly, (u, 0, 1)) - sum(sp.diff(Q_poly, u, j).subs(u, 0) for j in range(n))
        L = lcm(*range(1, n + 1))
        Ai = int(A * L)
        Bi = int(B * L)
        val = L * Ein1 + Ai + Bi * mp.exp(-1)
        assert val > 0
        pred = L * mp.sqrt(mp.pi) * mp.exp(-mp.mpf('0.5')) / (2 * mp.mpf(n) ** mp.mpf('1.5') * (4**n) * mp.factorial(n))
        ratio = val / pred
        assert mp.mpf('0.4') < ratio < mp.mpf('1.05')
        print(f'Legendre n={n:2d}: L_n*I_n(1)={mp.nstr(val, 6)}, ratio_to_asy={mp.nstr(ratio, 6)}')

    # 3b. Exact Type-I Hermite-Pade A_n(z) + B_n(z)e^{-z} + C_n(z)Ein(z) = O(z^{3n+2})
    rows_z1 = {}
    for n in range(1, 8):
        M = 3 * n + 2
        e_c = [sp.Rational((-1) ** k, factorial(k)) for k in range(M + 2)]
        ein_c = [sp.Integer(0)] + [sp.Rational((-1) ** (k - 1), k * factorial(k)) for k in range(1, M + 2)]
        mat_rows = [[e_c[k - j] for j in range(n + 1)] + [ein_c[k - j] for j in range(n + 1)] for k in range(n + 1, M)]
        ns = sp.Matrix(mat_rows).nullspace()
        assert len(ns) == 1
        bc = ns[0]
        B = list(bc[: n + 1])
        C = list(bc[n + 1 :])
        A = [-sum(B[j] * e_c[k - j] + C[j] * ein_c[k - j] for j in range(k + 1)) for k in range(n + 1)]
        v = A + B + C
        den = sp.ilcm(*[x.q for x in v])
        vi = [int(x * den) for x in v]
        g = sp.igcd(*vi)
        vi = [x // g for x in vi]
        A1 = sum(vi[: n + 1])
        B1 = sum(vi[n + 1 : 2 * n + 2])
        C1 = sum(vi[2 * n + 2 :])
        val = A1 + B1 * mp.exp(-1) + C1 * Ein1
        H = max(abs(A1), abs(B1), abs(C1))
        rows_z1[n] = (A1, B1, C1)
        print(f'HP-I n={n}: H={H} |R_n(1)|={mp.nstr(abs(val), 6)} log|R|/logH={mp.nstr(mp.log(abs(val))/mp.log(H), 5)}')

    # Verify nonvanishing 3x3 determinants for consecutive triples (n, n+1, n+2)
    dets_nonzero = []
    for n in range(1, 6):
        D3 = sp.Matrix([rows_z1[n], rows_z1[n + 1], rows_z1[n + 2]]).det()
        assert D3 != 0
        dets_nonzero.append((n, D3 != 0))
    print(f'Consecutive 3x3 HP-I determinants nonzero for n=1..5: {all(ok for _, ok in dets_nonzero)}')


if __name__ == '__main__':
    verify_symd_frob()
    verify_stokes_and_half_control()
    verify_hermite_pade_and_legendre()
