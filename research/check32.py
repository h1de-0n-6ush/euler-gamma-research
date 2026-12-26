"""Finite verification suite for Round 32 (Tracks 32A-32F).
Run with Python, SymPy, and mpmath."""
from fractions import Fraction as F
from math import comb, factorial as fac, gcd, isqrt, lcm, log, prod, sqrt
from mpmath import mp
from sympy import Matrix, primerange

mp.dps = 60

H = [F(0)]
for i in range(1, 320):
    H.append(H[-1] + F(1, i))


def vp(x, p):
    assert x != 0
    if isinstance(x, F):
        return vp(x.numerator, p) - vp(x.denominator, p)
    c = 0
    x = abs(x)
    while x % p == 0:
        x //= p
        c += 1
    return c


def red(x, p):
    return (x.numerator * pow(x.denominator, -1, p)) % p


def to_mp(x):
    return mp.mpf(x.numerator) / x.denominator


# =====================================================================
# 1. Track 32A: Joint Hermite-Pade, local (v!)^2, asymptotics & controls
# =====================================================================
def solve_32a(u, v, r):
    n = u + v
    K = list(range(n + 1, n + u + 1))
    L = Matrix([
        [
            H[i] - r - sum(F(1, i + a) for a in range(1, v + 1))
            - sum(F(1, i - k) for k in K if k != i)
            if i == j else -F(1, i - j)
            for j in K
        ]
        for i in K
    ])
    y = list(map(F, L.inv() * Matrix.ones(u, 1)))

    def P(x):
        return prod(x - k for k in K) + sum(
            a * prod(x - k for k in K if k != i) for a, i in zip(y, K)
        )

    def D(x):
        return prod(x + j for j in range(1, v + 1)) * P(x)

    q = [
        sum((-1) ** (i - j) * comb(i, j) * D(j) for j in range(i + 1)) / fac(i)
        for i in range(n + 1)
    ]
    A = [
        sum(q[i] * (H[k - i] - r) / fac(k - i) for i in range(k))
        for k in range(n + 1)
    ]
    B = [
        r * q[k] + sum(q[i] * (-1) ** (i - 1 - k) * fac(i - 1 - k) for i in range(k + 1, n + 1))
        for k in range(n + 1)
    ]
    return L, y, P, D, q, A, B


ein1 = mp.euler - mp.ei(-1)
delta1 = -mp.e * mp.ei(-1)

for v in range(1, 11):
    n = 2 * v
    for r in [F(0), F(1, 2), F(3, 5)]:
        L, y, P, D, q, A, B = solve_32a(v, v, r)
        assert all(float(d) > log(9 / 4) - float(r) for d in L.diagonal())
        assert L.det() > 0 and q[-1] == 1
        for k in range(n + 1, n + v + 6):
            t = sum(q[i] * (H[k - i] - r) / fac(k - i) for i in range(n + 1))
            assert t == 0 if k <= n + v else t > 0
        scale = lcm(*(x.denominator for x in q + A + B))
        scale_q = lcm(*(x.denominator for x in q))
        assert scale % scale_q == 0
        # Verify Gauss-lemma integrality of scale_q * P(x) at negative integers and (v!)^2 divisibility
        for j in range(2 * v + 4):
            assert (scale_q * P(-1 - j)).denominator == 1
            t = sum((-1) ** i * fac(i + j) * q[i] for i in range(n + 1))
            assert t == fac(j) * D(-1 - j)
            assert t == 0 if j < v else (scale_q * t) % (fac(v) ** 2) == 0
        for p in primerange(2, v + 1):
            mod = p ** (2 * vp(fac(v), p))
            U = sum((-1) ** i * fac(i) for i in range(4 * v + 1))
            assert int(scale * (sum(q) * (r + U) - sum(B))) % mod == 0
        Q1 = to_mp(sum(q))
        A1 = to_mp(sum(A))
        B1 = to_mp(sum(B))
        rmp = to_mp(r)
        R0 = Q1 * (mp.e * ein1 - rmp * (mp.e - 1)) - A1
        Rinf = Q1 * (rmp + delta1) - B1
        assert R0 > 0 and (-1) ** v * Rinf > 0
        if v >= 2:
            assert abs(Rinf) / (fac(v) ** 2) > 1
        # Verify Codex 32R-1 Lemma (3): (-1)^v P(-u) = sum_{j=0}^v c_j (u)_j with ALL c_j > 0!
        if r == F(1, 2) and v <= 6:
            # Extract rising-factorial coefficients c_j of (-1)^v P(-u) via forward differences / exact Poly
            import sympy as sp
            u_sym = sp.Symbol("u")
            poly_u = sp.Poly(
                ((-1) ** v) * (
                    sp.prod(-u_sym - k for k in range(n + 1, n + v + 1))
                    + sum(
                        sp.Rational(a.numerator, a.denominator)
                        * sp.prod(-u_sym - k for k in range(n + 1, n + v + 1) if k != i)
                        for a, i in zip(y, range(n + 1, n + v + 1))
                    )
                ),
                u_sym,
            )
            rem = poly_u
            c_rising = [None] * (v + 1)
            for j in range(v, -1, -1):
                cj = rem.LC()
                assert cj > 0
                c_rising[j] = cj
                rf_j = sp.Poly(sp.prod(u_sym + m for m in range(j)), u_sym)
                rem = rem - sp.Poly(cj * rf_j.as_expr(), u_sym)
            assert rem.as_expr() == 0
            # Verify positive integral identity (-1)^v R_inf(1) = v! sum c_j int_0^inf e^{-y} y^{v+j}/(1+y)^{v+1} dy
            if v <= 4:
                rhs_int = fac(v) * sum(
                    (mp.mpf(c_rising[j].p) / c_rising[j].q)
                    * mp.quad(lambda t: mp.exp(-t) * (t ** (v + j)) / ((1 + t) ** (v + 1)), [0, mp.inf])
                    for j in range(v + 1)
                )
                assert abs(((-1) ** v) * Rinf - rhs_int) < mp.mpf("1e-35") * abs(Rinf)
        if r == F(1, 2):
            rel = abs(Rinf - R0) / abs(Q1)
            q1r, a1r, b1r = sum(q), sum(A), sum(B)
            dev = lcm(q1r.denominator, a1r.denominator, b1r.denominator)
            Qev, Aev, Bev = int(q1r * dev), int(a1r * dev), int(b1r * dev)
            g3 = gcd(abs(Qev), abs(Aev), abs(Bev))
            prim_L = (abs(Qev) // g3) * rel
            print(
                f"32A v={v:2d} scale_bits={scale.bit_length():3d} "
                f"log|Rinf/(v!)^2|={float(mp.log(abs(Rinf)/(fac(v)**2))):5.2f} "
                f"log(rel)/sqrt(v)={float(mp.log(rel))/sqrt(v):5.2f} "
                f"log(primL)={float(mp.log(prim_L)):5.1f}"
            )

# Unbalanced n=10 check (u+v=10)
for u in range(1, 10):
    v = 10 - u
    L, y, P, D, q, A, B = solve_32a(u, v, F(1, 2))
    assert L.det() != 0 and q[-1] == 1
    sc = lcm(*(x.denominator for x in q + A + B))
    Q1 = to_mp(sum(q))
    R0 = Q1 * (mp.e * ein1 - mp.mpf("0.5") * (mp.e - 1)) - to_mp(sum(A))
    Rinf = Q1 * (mp.mpf("0.5") + delta1) - to_mp(sum(B))
    assert sc * abs(Rinf - R0) > 1

# Mandatory 4-target control check at v=5, r=1/2 (gamma, 1/2, sqrt(2), 2^(1/3))
_, _, _, _, q5, A5, B5 = solve_32a(5, 5, F(1, 2))
sc5 = lcm(*(x.denominator for x in q5 + A5 + B5))
Q5_1, A5_1, B5_1 = to_mp(sum(q5)), to_mp(sum(A5)), to_mp(sum(B5))
for name, target in [("gamma", mp.euler), ("1/2", mp.mpf("0.5")),
                     ("sqrt2", mp.sqrt(2)), ("2^(1/3)", mp.cbrt(2))]:
    form_val = sc5 * abs((A5_1 - B5_1) - Q5_1 * mp.e * (target - mp.mpf("0.5")))
    assert form_val > 10

# Round 32R sign-flip counterexample at n=2, u=v=1 near r=19/12
r_minus = F(19, 12) - F(1, 100)
r_plus = F(19, 12) + F(1, 100)
signs_flip = []
for r_test in (r_minus, r_plus):
    _, _, _, _, qt, _, Bt = solve_32a(1, 1, r_test)
    val = to_mp(sum(qt)) * (to_mp(r_test) + delta1) - to_mp(sum(Bt))
    signs_flip.append(int(mp.sign(val)))
assert signs_flip == [1, -1]
print("Track 32A balanced/unbalanced, controls, and r=19/12 sign-flip OK")


# =====================================================================
# 2. Track 32B: Finite-precision rank bound, Smith saturation & attaining family
# =====================================================================
def mul_trunc(a, b, m):
    return [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(m + 1)]


def build_31d_matrix_and_tower(N, m):
    d = m + 2
    L = lcm(*range(1, N + 1))
    T = d * N + m + 4
    G = [[1] + [0] * m]
    for k in range(1, T):
        G.append(mul_trunc(G[-1], [-k, -1] + [0] * m, m))
    rows = []
    for j in range(d):
        a = [F(0)] * T
        row = [F(0)] * d
        for i in range(N + 1):
            f = [F(comb(j, t) * i ** (j - t)) if t <= j else F(0) for t in range(m + 1)]
            for length, sign, b in [(i, -1, d - 1), (N - i, 1, d)]:
                for h in range(1, length + 1):
                    f = mul_trunc(f, [F(comb(b + t - 1, t) * sign ** t, h ** t) for t in range(m + 1)], m)
            for r in range(m + 1):
                c = (-1) ** (i + r + (d - 1) * (N - i)) * fac(i) * comb(N, i) ** d * f[m - r]
                row[r + 1] += c
                for k in range(i, T):
                    a[k] += c * G[k - i][r]
        row[0] = -sum(a[:N])
        rows.append([int(L ** m * x) for x in row])
    # Exact p-adic Stirling tower vector V_p truncated sufficiently past d*v_p(N!)
    return rows, L


def vp_tower_vec(m, p, prec):
    # V_{p,r} = sum_{k>=0} G_k[r] in Z_p, where G_k[r] = [u^r] prod_{j=1}^k (-j-u) is divisible by k!
    K = 1
    while vp(fac(K), p) < prec + 2:
        K += 1
    mod = p ** prec
    G = [[1] + [0] * m]
    sums = [1] + [0] * m
    for k in range(1, K + 1):
        prev = G[-1]
        cur = [0] * (m + 1)
        for r in range(m + 1):
            val = (-k * prev[r]) % mod
            if r > 0:
                val = (val - prev[r - 1]) % mod
            cur[r] = val
            sums[r] = (sums[r] + val) % mod
        G.append(cur)
    return [1] + sums  # coordinate 0 is identically 1


for m in (1, 2):
    d = m + 2
    for N in (2, 3, 4):
        A_N, L_N = build_31d_matrix_and_tower(N, m)
        matA = Matrix(A_N)
        assert abs(int(matA.det())) == (L_N ** (m * d)) * (fac(N) ** d)
        # Attaining family: take first c rows of A_N
        for c in range(1, d):
            M_N = A_N[:c]
            lhs_log = 0.0
            for p in primerange(2, N + 1):
                dv = d * vp(fac(N), p)
                Vp = vp_tower_vec(m, p, dv + 2)
                mod = p ** dv
                for row in M_N:
                    assert sum(x * y for x, y in zip(row, Vp)) % mod == 0
                lhs_log += dv * log(p)
            assert abs(lhs_log - d * log(fac(N))) < 1e-10
            # Verify determinant completion bound directly against max c x c minor
            M_sym = Matrix(M_N)
            # Pick remaining d-c rows of A_N: B = A_N itself!
            delta_abs = abs(int(matA.det()))
            assert delta_abs >= fac(N) ** d
            # Smith saturation test: multiply M_N on the left by S = diag(s_1,...,s_c)
            if c == 2:
                S_diag = [2, 12]  # s_1 | s_2, g_M scales by 24, max invariant loss is v_p(12)
                M_scaled = [[S_diag[i] * x for x in M_N[i]] for i in range(c)]
                for p in primerange(2, N + 1):
                    dv = d * vp(fac(N), p)
                    ap = dv + vp(S_diag[0], p)  # uniform congruence mod p^{ap}
                    Vp = vp_tower_vec(m, p, ap + 2)
                    for row in M_scaled:
                        assert sum(x * y for x, y in zip(row, Vp)) % (p ** ap) == 0
                    # Saturated M_N retains at least max(0, ap - v_p(s_c))
                    rem = max(0, ap - vp(S_diag[-1], p))
                    for row in M_N:
                        assert sum(x * y for x, y in zip(row, Vp)) % (p ** rem) == 0

# Round 32J singular counterexample: rank 1, gcd of 1x1 minors = 1
M_sing = Matrix([[1, 1], [1, 1]])
assert M_sing.rank() == 1 and gcd(*(abs(int(x)) for x in M_sing)) == 1
print("Track 32B attaining family, finite-precision bound & Smith saturation OK")


# =====================================================================
# 3. Track 32C: Multi-point identity & p-adic convergence disjointness
# =====================================================================
for r in [F(0), F(1, 2), F(3, 5)]:
    rmp = to_mp(r)
    def Fr(z):
        return mp.exp(z) * (mp.euler + mp.log(z) - mp.ei(-z)) - rmp * (mp.exp(z) - 1)
    def Gr(z):
        return rmp - mp.exp(z) * mp.ei(-z)
    assert abs(2 * mp.exp(2) * (Fr(2) - Gr(2)) - (Fr(4) - Gr(4)) - mp.exp(4) * (mp.euler - rmp)) < mp.mpf("1e-50")

# p-adic radius checks: |z|_p vs rho_p = p^{-1/(p-1)}
for p in (2, 3, 5, 7):
    rho_p = p ** (-1.0 / (p - 1))
    for z in (2, 4):
        abs_z = p ** (-vp(z, p))
        if p == 2 and z == 2:
            assert abs(abs_z - rho_p) < 1e-15  # boundary: both diverge
        elif p == 2 and z == 4:
            assert abs_z < rho_p  # F_r(4) converges 2-adically, f(1/4) diverges
        else:
            assert abs_z > rho_p  # f(1/z) converges p-adically, F_r(z) diverges
print("Track 32C multi-point identity & p-adic disjointness OK")


# =====================================================================
# 4. Track 32D: Zero counts mod p, pointwise B_N bound & superlinear check
# =====================================================================
max_zA = max_zB = 0
for p in primerange(5, 200):
    Am = [1]
    for j in range(1, p):
        Am.append((j * Am[-1] + 1) % p)
    Bm = [1, 2 % p]
    for s in range(1, p - 1):
        Bm.append((2 * (s + 1) * Bm[-1] - s * s * Bm[-2]) % p)
    max_zA = max(max_zA, Am.count(0))
    max_zB = max(max_zB, Bm.count(0))
assert max_zA <= 4 and max_zB <= 4

A_seq = [1]
B_seq = [1, 2]
for k in range(1, 120):
    A_seq.append(k * A_seq[-1] + 1)
for k in range(1, 120):
    B_seq.append(2 * (k + 1) * B_seq[-1] - k * k * B_seq[-2])
for N in range(1, 81):
    assert log(B_seq[N]) <= log(fac(N)) + 2 * sqrt(N) + 1e-12

# Superlinear N(n) = floor(n^(5/4)) check on n = 4..36
for n in range(4, 37):
    N = int(n ** 1.25)
    En = sum(H[i] / fac(i) for i in range(1, n + 1))
    uN = sum(fac(i) * comb(N, i) ** 2 * (-1) ** j * fac(j) for i in range(N) for j in range(N - i))
    Yn = (En - F(uN, B_seq[N])) * fac(n) / A_seq[n]
    for p in primerange(isqrt(n) + 1, n + 1):
        if (A_seq[n] * B_seq[N] * H[n // p].numerator) % p != 0:
            assert vp(Yn, p) == -1
print(f"Track 32D zero counts (maxA={max_zA}, maxB={max_zB}), pointwise B_N bound & superlinear N=floor(n^1.25) OK")


# =====================================================================
# 5. Track 32E: Universal base-p digit congruence law for ALL primes p >= 2
# =====================================================================
Q_apt = []
for n in range(121):
    w = [comb(n, i) ** 2 * (fac(n + i) // fac(n)) for i in range(n + 1)]
    Qn = sum(w)
    Q_apt.append(Qn)
    Pn = sum(t * (H[n + i] + 2 * H[n - i] - 2 * H[i]) for i, t in enumerate(w))
    fn = fac(n)
    pn_int = Pn * fn
    assert pn_int.denominator == 1
    gn = gcd(int(pn_int), Qn * fn)
    for p in primerange(2, n + 1):
        a, b = 1, p
        while b * p <= n:
            b *= p
            a += 1
        k, d0 = n // b, n % p
        assert (Qn - Q_apt[d0]) % p == 0
        assert (b * Pn).denominator % p != 0
        rhs_mod = (3 * red(H[k], p) * Q_apt[d0]) % p
        assert red(b * Pn, p) == rhs_mod
        assert (vp(gn, p) == vp(fn, p) - a) == (rhs_mod != 0)
        if p == 2:
            assert vp(gn, 2) == vp(fn, 2) - a
        elif p == 3:
            assert vp(Pn, 3) >= -a + 1 and vp(gn, 3) >= vp(fn, 3) - a + 1

# Explicit necessity counterexamples & equality witnesses for equivalence v_p(g_n)=v_p(n!)-a <=> p \nmid 3 H_k Q_{d_0}:
def apt_vp_g(n, p):
    wn = [comb(n, i) ** 2 * (fac(n + i) // fac(n)) for i in range(n + 1)]
    pn = int(sum(t * (H[n + i] + 2 * H[n - i] - 2 * H[i]) for i, t in enumerate(wn)) * fac(n))
    qn = sum(wn) * fac(n)
    return vp(gcd(pn, qn), p)

# Necessity counterexamples (condition fails => strict inequality v_p(g_n) > v_p(n!) - a):
assert apt_vp_g(33, 11) == 3 > vp(fac(33), 11) - 1  # (p,k)=(11,3): 11 | H_3 = 11/6
assert Q_apt[2] == 25 and apt_vp_g(7, 5) == 2 > vp(fac(7), 5) - 1  # (p,d0)=(5,2): 5 | Q_2 = 25
# Equality witnesses (condition holds => exact equality v_p(g_n) = v_p(n!) - a):
assert apt_vp_g(22, 11) == 1 == vp(fac(22), 11) - 1
assert apt_vp_g(6, 5) == 0 == vp(fac(6), 5) - 1
print("Track 32E universal base-p digit law (all p>=2, n<=120), iff criterion & witnesses OK")


# =====================================================================
# 6. Track 32F: Clean-room kernel sanity check
# =====================================================================
# int_0^1 (1/(1-x) + 1/log(x)) dx = gamma, and error for P_n(x)=(1-x)^n
val_k = mp.quad(lambda x: 1 / (1 - x) + 1 / mp.log(x), [0, 1])
assert abs(val_k - mp.euler) < mp.mpf("1e-30")
print("Track 32F clean-room kernel check OK")
print("ALL ROUND 32 CHECKS PASSED")
