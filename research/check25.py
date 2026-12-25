"""Round 25 verification: Round 24 errata repairs, generalized two-point BVP,
coupled (F1, F2) differential system and p-adic arithmetic, mixed E/D intersection,
and four-target controls."""
from fractions import Fraction as Q
from math import factorial, lcm, log
import sympy as sp
from mpmath import mp

mp.dps = 55
j = mp.j
pi = mp.pi

# 1. Exact verification of Round 24 Erratum 1: H_r = (g_1 - g_{-1}) / (8*pi*i)
def g_branch(k, r, t_val):
    """Analytic continuation of (1-D)g = log^2(1+t) + 2r*log(1+t), g(0)=0
    after k turns around t=-1, evaluated at real t_val > -1 (y = 1 + t_val)."""
    y = mp.mpf(1) + t_val
    def f(w):
        return w * w + 2 * r * w
    # Path in v = 1+u: 1 -> eps, k loops on |v|=eps, eps -> y.
    # For k != 0, limit eps->0 gives int_1^0 e^{-v} f(log v) dv + int_0^y e^{-v} f(log v + 2*pi*i*k) dv.
    seg1 = mp.quad(lambda v: mp.exp(-v) * f(mp.log(v)), [1, 0])
    seg2 = mp.quad(lambda v: mp.exp(-v) * f(mp.log(v) + 2 * j * pi * k), [0, y])
    return -mp.exp(y) * (seg1 + seg2)

def Ein(y):
    return mp.quad(lambda v: (1 - mp.exp(-v)) / v, [0, y])

delta = mp.e * mp.e1(1)
assert abs(Ein(1) - mp.e1(1) - mp.euler) < mp.mpf('1e-50')
assert abs(mp.e * Ein(1) - delta - mp.e * mp.euler) < mp.mpf('1e-50')

controls = [
    ('half', mp.mpf('0.5')),
    ('sqrt2', mp.sqrt(2)),
    ('cbrt2', mp.root(2, 3)),
    ('gamma', mp.euler),
]

for label, r in controls:
    for t_val in [mp.mpf('0'), mp.mpf('0.7'), mp.mpf('-0.4')]:
        y = mp.mpf(1) + t_val
        g1 = g_branch(1, r, t_val)
        gm1 = g_branch(-1, r, t_val)
        H_from_8 = (g1 - gm1) / (8 * j * pi)
        H_exact = mp.exp(y) * Ein(y) - (mp.exp(y) - 1) * (mp.log(y) + r)
        F_exact = mp.log(y) + r + mp.exp(y) * mp.e1(y)
        assert abs(H_from_8 - H_exact) < mp.mpf('1e-45'), (label, t_val)
        assert abs(H_exact - (F_exact + (mp.euler - r) * mp.exp(y))) < mp.mpf('1e-45')
    # Verify t=0 initial values and E/D intersection
    H0 = mp.e * Ein(1) - r * (mp.e - 1)
    F0 = r + delta
    diff0 = H0 - F0
    assert abs(diff0 - mp.e * (mp.euler - r)) < mp.mpf('1e-48')
    if label == 'gamma':
        assert abs(diff0) < mp.mpf('1e-48')
    else:
        assert abs(diff0) > mp.mpf('1e-2')
print("Erratum 1 (8*pi*i) and H_r = F_r + (gamma-r)e^y across 4 controls OK")

# Verify monodromy blindness: H_r^{loop} - H_r = 2*pi*i*(1 - e^y)
for label, r in controls:
    y = mp.mpf('1.7')
    H_orig = mp.exp(y) * Ein(y) - (mp.exp(y) - 1) * (mp.log(y) + r)
    H_loop = mp.exp(y) * Ein(y) - (mp.exp(y) - 1) * (mp.log(y) + 2 * j * pi + r)
    assert abs((H_loop - H_orig) - 2 * j * pi * (1 - mp.exp(y))) < mp.mpf('1e-48')
print("Monodromy blindness H_r^loop - H_r = 2*pi*i*(1 - e^y) OK")

# 2. Exact verification of Round 24 Erratum 2: P(t) = 1 - m*lambda*((t-b) - (q+1))
for q_num, q_den, m in [(1, 2, 4), (-1, 2, 4), (3, 2, 8), (1, 3, 9)]:
    q = mp.mpf(q_num) / q_den
    b = -1 / mp.mpf(m)
    Lqm = mp.exp(-b) * (mp.mpf(m) ** q) * mp.gammainc(q + 1, -b, mp.inf)
    # Test the corrected witness P_corr(t) = 1 - m*Lqm*((t-b)-(q+1))
    S_corr = mp.quad(lambda t: mp.exp(-t) * ((1 + m * t) ** q) * (1 - m * Lqm * ((t - b) - (q + 1))),
                     [0, 2, 10, mp.inf])
    # Test the old erroneous witness P_old(t) = 1 + m*Lqm*((t-b)-(q+1))
    S_old = mp.quad(lambda t: mp.exp(-t) * ((1 + m * t) ** q) * (1 + m * Lqm * ((t - b) - (q + 1))),
                    [0, 2, 10, mp.inf])
    # Moment A of P_corr in v = t - b: p0 = 1 + m*Lqm*(q+1), p1 = -m*Lqm => A = p0 + p1*(q+1) = 1
    p0 = 1 + m * Lqm * (q + 1)
    p1 = -m * Lqm
    A_corr = p0 + p1 * (q + 1)
    assert abs(S_corr) < mp.mpf('1e-45')
    assert abs(S_old - 2 * Lqm) < mp.mpf('1e-45')
    assert abs(A_corr - 1) < mp.mpf('1e-48')
print("Erratum 2 (minus sign in 24D affine witness) OK")

# 3. Exact symbolic verification of Generalized Two-Point BVP on V = Q[y]*log(y) + Q[y]
y_sym = sp.Symbol('y', positive=True)
ell_sym = sp.log(y_sym)

def reduce_bvp(A_coeffs, B_coeffs):
    """Exact decomposition R(y) = A(y)*log(y) + B(y) = (1 - d/dy)h_0 + alpha*log(y) + beta,
    with h_0 in y*Q[y]*log(y) + y*Q[y]."""
    d = max(len(A_coeffs), len(B_coeffs)) - 1
    a = [Q(c) for c in A_coeffs] + [Q(0)] * (d + 1 - len(A_coeffs))
    b = [Q(c) for c in B_coeffs] + [Q(0)] * (d + 1 - len(B_coeffs))
    # h_0 = sum_{j=1}^d (u_j y^j log y + v_j y^j)
    # (1 - d/dy)(u_j y^j log y + v_j y^j) = u_j y^j log y - j u_j y^{j-1} log y
    #                                       + v_j y^j - (u_j + j v_j) y^{j-1}
    u = [Q(0)] * (d + 1)
    v = [Q(0)] * (d + 1)
    for j_idx in range(d, 0, -1):
        u[j_idx] = a[j_idx] + ((j_idx + 1) * u[j_idx + 1] if j_idx < d else Q(0))
        v[j_idx] = b[j_idx] + ((u[j_idx + 1] + (j_idx + 1) * v[j_idx + 1]) if j_idx < d else Q(0))
    alpha = a[0] + (u[1] if d >= 1 else Q(0))
    beta = b[0] + (u[1] + v[1] if d >= 1 else Q(0))
    return u, v, alpha, beta

# Check explicit closed forms alpha = sum j! a_j, beta = sum j! H_j a_j + sum k! b_k
# and exact monodromy H_R^{loop} - H_R = 2*pi*i*(Q_A(y) - alpha*e^y)
H_rat = [Q(0)]
for k in range(1, 13):
    H_rat.append(H_rat[-1] + Q(1, k))

for deg in range(1, 10):
    A_c = [Q((-1)**k, k + 1) for k in range(deg + 1)]
    B_c = [Q(k + 2, k + 3) for k in range(deg + 1)]
    u, v, alpha, beta = reduce_bvp(A_c, B_c)
    alpha_formula = sum(factorial(k) * A_c[k] for k in range(deg + 1))
    beta_formula = sum(factorial(k) * H_rat[k] * A_c[k] + factorial(k) * B_c[k] for k in range(deg + 1))
    assert alpha == alpha_formula
    assert beta == beta_formula
    # Verify (1 - d/dy) h_0 + alpha*log(y) + beta == A(y)*log(y) + B(y) symbolically
    h0 = sum(sp.Rational(u[k].numerator, u[k].denominator) * y_sym**k * ell_sym
             + sp.Rational(v[k].numerator, v[k].denominator) * y_sym**k
             for k in range(1, deg + 1))
    R_sym = sum(sp.Rational(A_c[k].numerator, A_c[k].denominator) * y_sym**k * ell_sym
                + sp.Rational(B_c[k].numerator, B_c[k].denominator) * y_sym**k
                for k in range(deg + 1))
    lhs = sp.simplify(h0 - sp.diff(h0, y_sym)
                      + sp.Rational(alpha.numerator, alpha.denominator) * ell_sym
                      + sp.Rational(beta.numerator, beta.denominator) - R_sym)
    assert lhs == 0
    # Verify Q_A(y) = sum_k a_k sum_{r=0}^k (k!/(k-r)!) y^{k-r} satisfies (1 - d/dy)Q_A = A(y) + ... wait:
    # Check Q_A(y) - alpha = sum_{k=1}^deg u_k y^k!
    # Because H_R(y) = h_0(y) + alpha*H_0(y) + beta*(1 - e^y), its loop jump is:
    # 2*pi*i*(sum_{k=1}^deg u_k y^k + alpha*(1 - e^y)) = 2*pi*i*(Q_A(y) - alpha*e^y)!
    Q_A = sum(sp.Rational(A_c[k].numerator, A_c[k].denominator)
              * sum(sp.Rational(factorial(k), factorial(k - r)) * y_sym**(k - r) for r in range(k + 1))
              for k in range(deg + 1))
    poly_h0_log = sum(sp.Rational(u[k].numerator, u[k].denominator) * y_sym**k for k in range(1, deg + 1))
    assert sp.simplify(poly_h0_log + sp.Rational(alpha.numerator, alpha.denominator) - Q_A) == 0
    assert sp.simplify((Q_A - sp.diff(Q_A, y_sym)) - sum(sp.Rational(A_c[k].numerator, A_c[k].denominator) * y_sym**k for k in range(deg + 1))) == 0
print("Generalized Two-Point BVP reduction & monodromy through degree 9 OK")

# 4. Exact verification of 24B denominator bound & tail inequality (Art. 35 audit)
def v_p(n, p):
    v = 0
    while n > 0 and n % p == 0:
        n //= p
        v += 1
    return v

def v_p_fact(n, p):
    s = 0
    q = p
    while q <= n:
        s += n // q
        q *= p
    return s

def floor_log_p(n, p):
    k = 0
    q = p
    while q <= n:
        k += 1
        q *= p
    return k

for p in [2, 3, 5, 7, 11, 13, 17, 19, 23]:
    for n in range(1, 65):
        lhs_base = v_p_fact(n, p) - 2 * floor_log_p(n, p) - 1
        for m in range(n, 130):
            assert v_p_fact(m, p) - 2 * floor_log_p(m, p) >= lhs_base
print("24B p-adic tail valuation inequality audited OK")

# 5. Exact verification of coupled (F1, F2) differential system and p-adic integrality
N_ORD = 40
f1 = [(-1)**n * factorial(n) for n in range(N_ORD + 1)]
f2 = []
H_cur = Q(0)
for n in range(N_ORD + 1):
    val = Q((-1)**n * factorial(n)) * H_cur
    assert val.denominator == 1
    f2.append(val.numerator)
    H_cur += Q(1, n + 1)

# Verify z^2 F1' + (z+1) F1 = 1 and z^2 F2' + (z+1) F2 = -z F1 through order N_ORD-1
for n in range(N_ORD):
    lhs1 = (n - 1) * f1[n - 1] if n >= 1 else 0
    lhs1 += (f1[n - 1] if n >= 1 else 0) + f1[n]
    assert lhs1 == (1 if n == 0 else 0)

    lhs2 = (n - 1) * f2[n - 1] if n >= 1 else 0
    lhs2 += (f2[n - 1] if n >= 1 else 0) + f2[n]
    rhs2 = -f1[n - 1] if n >= 1 else 0
    assert lhs2 == rhs2
print("Coupled (F1, F2) ODE system & integrality n!*H_n = |s(n+1,2)| through order 40 OK")

# Verify BCY divisibility L_n^{a+2b-1} | den([z^n](F1^a F2^b) / n!) for degree d <= 3
def mul_series(A, B, N):
    res = [0] * (N + 1)
    for i in range(N + 1):
        ai = A[i]
        for k in range(N + 1 - i):
            res[i + k] += ai * B[k]
    return res

N_PROD = 25
L_tab = [1]
for n in range(1, N_PROD + 1):
    L_tab.append(lcm(L_tab[-1], n))

for a in range(4):
    for b in range(4 - a):
        if a + b == 0:
            continue
        ser = [1] + [0] * N_PROD
        for _ in range(a):
            ser = mul_series(ser, f1[:N_PROD + 1], N_PROD)
        for _ in range(b):
            ser = mul_series(ser, f2[:N_PROD + 1], N_PROD)
        exp_L = a + 2 * b - 1
        for n in range(1, N_PROD + 1):
            c_n = Q(ser[n], factorial(n))
            assert (c_n * (L_tab[n] ** exp_L)).denominator == 1
print("BCY multinomial denominator bound L_n^{a+2b-1} through degree 3, order 25 OK")

# Verify non-degeneracy of small simultaneous Pade / Shidlovskii determinant for (1, F1, F2)
z_sym = sp.Symbol('z')
# Construct A0, A1, A2 of degree n=3 with ord_0(A0 + A1*F1 + A2*F2) >= 3*3 + 2 = 11
n_deg = 3
vars_a = sp.symbols(f'a0:{n_deg+1} b0:{n_deg+1} c0:{n_deg+1}')
A0_p = sum(vars_a[i] * z_sym**i for i in range(n_deg + 1))
A1_p = sum(vars_a[n_deg + 1 + i] * z_sym**i for i in range(n_deg + 1))
A2_p = sum(vars_a[2 * (n_deg + 1) + i] * z_sym**i for i in range(n_deg + 1))
F1_poly = sum(f1[i] * z_sym**i for i in range(14))
F2_poly = sum(f2[i] * z_sym**i for i in range(14))
R_expr = sp.Poly(sp.expand(A0_p + A1_p * F1_poly + A2_p * F2_poly), z_sym)
eqs = [R_expr.nth(k) for k in range(11)]
M_mat, _ = sp.linear_eq_to_matrix(eqs, vars_a)
ns = M_mat.nullspace()
assert len(ns) == 1
vec = ns[0]
# Clear denominators
den_lcm = sp.ilcm(*[sp.fraction(x)[1] for x in vec])
vec = [int(x * den_lcm) for x in vec]
row0 = [
    sum(vec[i] * z_sym**i for i in range(n_deg + 1)),
    sum(vec[n_deg + 1 + i] * z_sym**i for i in range(n_deg + 1)),
    sum(vec[2 * (n_deg + 1) + i] * z_sym**i for i in range(n_deg + 1)),
]
# Operator D_* = z^2 d/dz on row vector v: v -> z^2 v' + v * M_sys
M_sys = sp.Matrix([
    [0, 0, 0],
    [1, -(z_sym + 1), 0],
    [0, -z_sym, -(z_sym + 1)],
])
def step_row(row):
    v = sp.Matrix([row])
    dv = sp.Matrix([[sp.diff(e, z_sym) * z_sym**2 for e in row]])
    nxt = dv + v * M_sys
    return [sp.expand(nxt[0, i]) for i in range(3)]

row1 = step_row(row0)
row2 = step_row(row1)
shid_mat = sp.Matrix([row0, row1, row2])
det_shid = sp.factor(sp.expand(shid_mat.det()))
assert det_shid != 0
# Verify det_shid is divisible by z^11 and nonzero at z=1
det_poly = sp.Poly(det_shid, z_sym)
assert all(det_poly.nth(k) == 0 for k in range(11))
assert det_shid.subs(z_sym, 1) != 0
print(f"Shidlovskii matrix for (1, F1, F2) at n=3 non-degenerate: ord_0>=11, det(1)={det_shid.subs(z_sym,1)} OK")

# 6. Empirical mod-p nonvanishing Mertens weight for S_p(B_r) = 2*r*U_p(1) - 2*V_p(1)
def primes_up_to(lim):
    sieve = [True] * (lim + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(lim**0.5) + 1):
        if sieve[i]:
            for k in range(i * i, lim + 1, i):
                sieve[k] = False
    return [i for i, ok in enumerate(sieve) if ok]

ps = primes_up_to(500)
# For prime p, U_p(1) mod p = sum_{j=0}^{p-1} (-1)^j j! mod p,
# and V_p(1) mod p = sum_{j=0}^{p-1} (-1)^j (j! H_j) mod p (note j! H_j = 0 mod p for j >= p since p | j! and v_p(H_j) >= -floor(log_p j) -> wait:
# for j=p, p! H_p = (p-1)! * p * (H_{p-1} + 1/p) == (p-1)! == -1 mod p!
# CAREFUL! p! H_p is NOT 0 mod p! Its value mod p is (-1) = (p-1)! mod p!
# For j >= 2p, v_p(j!) >= 2 while v_p(H_j) >= -1 until j=p^2 where v_p(p^2!) = p+1 >= 3 > 2!
# In fact for j >= p^2, v_p(j! H_j) >= v_p(j!) - floor(log_p j) >= 1 for all p >= 2!
# Wait: for p=2, j=2: 2! H_2 = 3 == 1 mod 2; j=3: 3! H_3 = 11 == 1 mod 2; j=4: 4! H_4 = 50 == 0 mod 2!
# Compute exact V_p(1) mod p using all j with v_p(j!) - floor_log_p(j, p) == 0!
def U_V_mod_p(p):
    # Check exact truncation bound: for p >= 3, j >= 2p gives v_p(j!) >= 2;
    # can v_p(j!) <= floor_log_p(j, p) for j >= 2p?
    # For j=p: v_p=1, fl=1 (diff 0). For j=2p (p>=3): v_p=2, fl=1 (diff 1). For p=2: j=1,2,3 have diff<=0, j>=4 has v_2(j!)>=3>2.
    # For j in [p, 2p-1], ONLY term 1/p inside H_j has denominator p, so j! H_j == (j!/p) mod p!
    # Wait: compute EXACTLY using integer f2[j] up to max(2*p, 4) for safety (checked below!).
    lim_j = max(2 * p, 6)
    u_mod = 0
    v_mod = 0
    # Compute j! H_j mod p via recurrence: s(j+1, 2) = j * s(j, 2) + (j-1)!
    # Check: 0!H_0=0, 1!H_1=1, 2!H_2=3 = 2*1+1!, 3!H_3=11 = 3*3+2!, 4!H_4=50 = 4*11+3!
    fact_prev = 1  # (j-1)! mod p for j>=1
    s2 = 0         # j! H_j mod p
    fact_cur = 1   # j! mod p
    for jj in range(lim_j):
        if jj == 0:
            u_mod = (u_mod + 1) % p
        else:
            fact_prev = fact_cur
            fact_cur = (fact_cur * jj) % p
            s2 = (jj * s2 + fact_prev) % p
            sign = 1 if (jj % 2 == 0) else -1
            u_mod = (u_mod + sign * fact_cur) % p
            v_mod = (v_mod + sign * s2) % p
    return u_mod, v_mod

# Cross-check recurrence against exact f2 for small p
for p_test in [2, 3, 5, 7, 11]:
    u_m, v_m = U_V_mod_p(p_test)
    u_ex = sum(f1[jj] for jj in range(N_ORD + 1)) % p_test
    v_ex = sum(f2[jj] for jj in range(N_ORD + 1)) % p_test
    assert u_m == u_ex and v_m == v_ex, (p_test, u_m, u_ex, v_m, v_ex)

# Check nonvanishing of S_p(B_{1/2}) = U_p(1) - 2*V_p(1) in Z_p (mod p and mod p^2) for ALL primes p <= 500
def U_V_mod_pk(p, k):
    M = p ** k
    # For j >= (k+2)*p + 4, v_p(j!) - floor_log_p(j, p) >= k for all p >= 2
    lim_j = max((k + 3) * p, 12)
    u_mod = 0
    v_mod = 0
    fact_prev = 1
    s2 = 0
    fact_cur = 1
    for jj in range(lim_j):
        if jj == 0:
            u_mod = 1 % M
        else:
            fact_prev = fact_cur
            fact_cur = (fact_cur * jj) % M
            s2 = (jj * s2 + fact_prev) % M
            sign = 1 if (jj % 2 == 0) else -1
            u_mod = (u_mod + sign * fact_cur) % M
            v_mod = (v_mod + sign * s2) % M
    return u_mod, v_mod

mod_p_zeros = []
mod_p2_zeros = []
tot_w = sum(log(p) / (p - 1) for p in ps)
nz_p_w = 0.0
for p in ps:
    u_m, v_m = U_V_mod_p(p)
    if (u_m - 2 * v_m) % p != 0:
        nz_p_w += log(p) / (p - 1)
    else:
        mod_p_zeros.append(p)
        u2, v2 = U_V_mod_pk(p, 2)
        if (u2 - 2 * v2) % (p * p) == 0:
            mod_p2_zeros.append(p)
assert mod_p_zeros == [2, 3, 7, 11]
assert mod_p2_zeros == []
print(f"Empirical S_p(B_(1/2)) over p<=500: mod-p zeros={mod_p_zeros} (all nonzero mod p^2; 100% nonzero in Z_p), mod-p weight ratio={nz_p_w/tot_w:.4f} OK")

# 6b. Verify Track 25E clean-room ODE system Y_c' = A*Y_c and rational gauge P_a
z_s, c_s, a_s = sp.symbols('z c a')
Ein_f = sp.Function('Ein')(z_s)
E1_f = sp.Function('E1')(z_s)
# Derivatives: Ein'(z) = (1 - e^{-z})/z, E1'(z) = -e^{-z}/z
A_25e = sp.Matrix([
    [0, -1 / z_s, 1 / z_s],
    [0, -1, 0],
    [0, 0, 0],
])
Y_25e = sp.Matrix([
    [c_s + Ein_f, E1_f, 1],
    [sp.exp(-z_s), sp.exp(-z_s), 0],
    [1, 0, 0],
])
dY_25e = Y_25e.diff(z_s).subs({
    sp.diff(Ein_f, z_s): (1 - sp.exp(-z_s)) / z_s,
    sp.diff(E1_f, z_s): -sp.exp(-z_s) / z_s,
})
assert sp.simplify(dY_25e - A_25e * Y_25e) == sp.zeros(3, 3)
assert sp.simplify(Y_25e.det() + sp.exp(-z_s)) == 0
p_a = a_s * z_s / (1 + z_s)
P_a = sp.eye(3) + p_a * sp.Matrix([[0, 0, 1], [0, 0, 0], [0, 0, 0]])
A_a = sp.simplify(P_a * A_25e * P_a.inv() + P_a.diff(z_s) * P_a.inv())
assert sp.simplify(A_a[0, 2] - (1 / z_s + sp.diff(p_a, z_s))) == 0
print("Track 25E irregular system Y_c' = A*Y_c and rational gauge P_a verified OK")

# 7. Mixed E/D verification: E_{1,2}(-z) = Ein(z)/z, e*E_{1,2}(-1) - delta = e*gamma,
# and Laguerre-Stieltjes Padé saddle-scale barrier for delta = e*E_1(1)
E12_neg1 = mp.nsum(lambda k: ((-1)**k) / (mp.factorial(k) * (k + 1)**2), [0, mp.inf])
assert abs(E12_neg1 - Ein(1)) < mp.mpf('1e-50')
assert abs(mp.e * E12_neg1 - delta - mp.e * mp.euler) < mp.mpf('1e-50')

# Verify Laguerre-Stieltjes Pade form n!*int_0^inf e^{-t} L_n(t)/(1+t) dt = (n!*a_n)*delta + b_n
# grows like n!*exp(-2*sqrt(n)) >> 1 (demonstrating the E vs D saddle separation barrier)
from math import comb as mcomb
for n_lag in [10, 20, 30]:
    a_int = 0
    b_int = 0
    for k in range(n_lag + 1):
        c_k = ((-1)**k) * mcomb(n_lag, k) * (factorial(n_lag) // factorial(k))
        a_int += c_k * ((-1)**k)
        s_k = sum(((-1)**(k - 1 - j_i)) * factorial(j_i) for j_i in range(k))
        b_int += c_k * s_k
    rem_lag = abs(mp.mpf(a_int) * delta + mp.mpf(b_int))
    # Verify exact match with direct integral of n!*L_n(t)/(1+t)
    if n_lag == 10:
        direct_int = mp.quad(
            lambda t: mp.exp(-t) * sum(((-1)**k) * mcomb(n_lag, k) * (factorial(n_lag) // factorial(k)) * (t**k)
                                       for k in range(n_lag + 1)) / (1 + t),
            [0, 5, 20, mp.inf]
        )
        assert abs(abs(direct_int) - rem_lag) < mp.mpf('1e-40')
    # Verify subexponential decay rem/n! ~ exp(-2*sqrt(n)) while unnormalized rem >> 1
    ratio_log = float(mp.log(rem_lag / mp.factorial(n_lag)))
    assert -2.1 * (n_lag ** 0.5) < ratio_log < -1.8 * (n_lag ** 0.5)
    assert rem_lag > mp.mpf('1e3')
print("Mixed E/D identity e*E_{1,2}(-1)-delta=e*gamma & Laguerre-Stieltjes saddle barrier OK")

# 8. Two-origin Padé-Taylor family gamma_n = E_n(1) - e_n^{-1} * P_n(1)/Q_n(1) (Track 25B)
prev_ratio = 1.0
for n_p in [5, 10, 15, 20, 25]:
    Qn = sum(Q(mcomb(n_p, j_i), factorial(j_i)) for j_i in range(n_p + 1))
    Pn = sum(
        Q(mcomb(n_p, j_i), factorial(j_i)) * sum((-1)**k * factorial(k) for k in range(j_i))
        for j_i in range(1, n_p + 1)
    )
    En = sum(Q((-1)**(j_i + 1), j_i * factorial(j_i)) for j_i in range(1, n_p + 1))
    einv_n = sum(Q((-1)**k, factorial(k)) for k in range(n_p + 1))
    gn = En - einv_n * (Pn / Qn)
    err_g = abs(mp.mpf(gn.numerator) / gn.denominator - mp.euler)
    ratio_g = float(-mp.log(err_g)) / log(gn.denominator)
    assert log(gn.denominator) > n_p * log(n_p)
    assert ratio_g < prev_ratio
    prev_ratio = ratio_g
print(f"Two-origin Pade-Taylor family (n=5..25) verified: -log|err|/log(q_25)={prev_ratio:.4f} -> 0 OK")

# 9. Audit of 25C Borel transform: B(2r*Y1 - 2*Y2)(s) = B_r(s), and exact closed form
#    B(Y1^2)(s) = log(2+s)*log(1+s) - Li_2((1+s)/(2+s)) + Li_2(1/(2+s)) has leading log degree 1
#    (2*pi*i * log(s+2)), NOT log^2(s+2) (intercepting 25C Lemma (1.6) exponent slip).
y1_c = [0] + [(-1)**n * factorial(n) for n in range(15)]
y2_c = [0] + [f2[n] for n in range(15)]
# Verify B(2*r*Y1 - 2*Y2)(s) = log^2(1+s) + 2*r*log(1+s) for r = 1/2 through order 15
for n in range(1, 16):
    # [s^n] B(Y1 - 2*Y2) = (y1_c[n] - 2*y2_c[n]) / n!
    lhs_b = Q(y1_c[n] - 2 * y2_c[n], factorial(n))
    # [s^n](log^2(1+s) + log(1+s)) = 2*(-1)^n*H_{n-1}/n + (-1)^{n-1}/n
    H_prev = sum(Q(1, k) for k in range(1, n))
    rhs_b = Q(2 * ((-1)**n), n) * H_prev + Q((-1)**(n - 1), n)
    assert lhs_b == rhs_b
# Verify exact closed form for B(Y1^2)(s) at s = 1/3 (well inside |s|<1) and asymptotics at s -> -2
y1_sq_c = [sum(y1_c[k] * y1_c[n - k] for k in range(n + 1)) for n in range(16)]
def B_Y1_sq(z):
    return mp.log(2 + z) * mp.log(1 + z) - mp.polylog(2, (1 + z) / (2 + z)) + mp.polylog(2, 1 / (2 + z))
s_test = mp.mpf('0.2')
ser_val = sum(mp.mpf(y1_sq_c[n]) / mp.factorial(n) * (s_test**n) for n in range(16))
assert abs(B_Y1_sq(s_test) - ser_val) < mp.mpf('1e-11')
# Check leading singularity at s = -2 + 1e-12*exp(i*pi/4) is 2*pi*i*log(s+2) + O(1)
w_small = mp.mpf('1e-12') * mp.exp(mp.j * mp.pi / 4)
val_near_m2 = B_Y1_sq(-2 + w_small)
assert abs(val_near_m2 / mp.log(w_small) - 2 * j * pi) < mp.mpf('0.2')
assert abs(val_near_m2 / (mp.log(w_small)**2)) < mp.mpf('0.25')
print("Borel audit: B(2r*Y1-2*Y2)=B_r and B(Y1^2)(s) ~ 2*pi*i*log(s+2) (log degree 1) OK")
print("ALL ROUND 25 VERIFICATIONS PASSED")
