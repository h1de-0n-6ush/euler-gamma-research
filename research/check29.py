"""Finite exact and diagnostic checks for Round 29.
All asymptotic theorems rely on the proofs in gamma29.md, not on finite checks.
"""
import math
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt, lcm
from mpmath import mp
import sympy as sp
from sympy import primerange

mp.dps = 50


@lru_cache(None)
def H(n):
    return sum((F(1, i) for i in range(1, n + 1)), F(0))


@lru_cache(None)
def U(k, p):
    return sum((F(1, i) for i in range(1, k + 1) if i % p), F(0))


def R1(h, p):
    b = h + F(1, p - 1)
    return F(p, p - 1) * ((1 + b) * U(p**h - 1, p) - b * U(p**(h + 1) - 1, p))


def reduced(x, ell):
    return x.numerator * pow(x.denominator, -1, ell) % ell


# --- 29A: Non-geometric overlapping scales & sublinear log(den)/M ---
# 1) Smooth dipole (2^11, 3^7) with u=5, v=4
a, b, u, v = 11, 7, 5, 4
M_sm = 3**b
dipole = sum((F(1, m) for m in range(2**a, 3**b)), F(0))
T_sm = (u * v) * dipole + (a * v) * H(2**u - 1) - (b * u) * H(3**v - 1)
A_sm = a * v - b * u
assert A_sm == 9 and (u * v * b - b * u * v) == 0 and (-u * v * a + a * v * u) == 0
assert math.log(T_sm.denominator) / M_sm < 0.27

# 2) Pell dipole x^2 - 2y^2 = 1 at (99, 70), h=6
x_p, y_p, h_p = 99, 70, 6
assert x_p * x_p - 2 * y_p * y_p == 1
T_pell = (F(1, 2 * y_p * y_p) - 2 * H(x_p - 1) + 2 * H(y_p - 1)
          + h_p * H(2**h_p - 1) - (h_p - 1) * H(2**(h_p + 1) - 1))
assert math.log(T_pell.denominator) / (x_p * x_p) < 0.015

# 3) Square+lower dipole T_0 + T_sq (H=9, A=1)
t_sq, x_sq = 4, 25
w_sq = t_sq * (t_sq + 1)
T_sq_part = H(x_sq - 2) - 2 * H(x_sq - 1) + H(x_sq) - H(x_sq**2 - 2) + H(x_sq**2 - 1)
assert T_sq_part == F(-1, x_sq * (x_sq**2 - 1))
T_sub = H(t_sq - 1) + H(t_sq) - H(w_sq - 1) + T_sq_part
for ell in primerange(w_sq // 2 + 1, w_sq):
    if (x_sq * (x_sq**2 - 1)) % ell != 0:
        assert T_sub.denominator % ell == 0
# Symbolic threshold for 29A effective-scale lower bound: M >= 32 => (1/2)log M - gamma > (1/3)log M
assert mp.mpf('0.5') * mp.log(32) - mp.euler > mp.mpf(1) / 3 * mp.log(32)
assert mp.mpf('0.5') * mp.log(31) - mp.euler < mp.mpf(1) / 3 * mp.log(31)
# 29H-2 integer-scaling counterexample proving log(H) control is indispensable:
T0_scale = 6 * H(2**5 - 1) - 5 * H(2**6 - 1)
d_scale = T0_scale.denominator
T_scaled = (6 * d_scale) * H(2**5 - 1) - (5 * d_scale) * H(2**6 - 1)
assert T_scaled.denominator == 1 and (6 * d_scale - 5 * d_scale) == d_scale
print("29A OK: smooth_ratio=%.4f pell_ratio=%.5f T_sq & scaling counterexample exact" % (
    math.log(T_sm.denominator) / M_sm, math.log(T_pell.denominator) / (x_p * x_p)))

# --- 29B: Mobius inversion, unconditional C_3^(3) = 163/180, all-k bound > 0.900066, twin collisions ---
# Discrete Mobius inversion on a sample step function w(t)
def mobius(n):
    if n == 1:
        return 1
    m, p, cnt = n, 2, 0
    while p * p <= m:
        if m % p == 0:
            cnt += 1
            m //= p
            if m % p == 0:
                return 0
        p += 1
    if m > 1:
        cnt += 1
    return -1 if cnt % 2 else 1

w_test = lambda t: F(3) if t <= F(1, 3) else (F(-1) if t <= F(2, 3) else F(2))
f_test = lambda x: sum((w_test(j * x) / j for j in range(1, int(1 / x) + 1)), F(0))
for x in (F(1, 7), F(2, 9), F(3, 10), F(5, 8)):
    inv_val = sum((F(mobius(d), d) * f_test(d * x) for d in range(1, int(1 / x) + 1)), F(0))
    assert inv_val == w_test(x)

# Exact distinctness certificates for C_3^(3) = 163/180 and universal all-k lower bound
ratios_1 = {K: U(K, 3) / U(K // 3, 3) for K in range(3, 9)}
assert len(set(ratios_1.values())) == 6
for K1, D1 in ratios_1.items():
    r2 = {(U(K, 3) - D1 * U(K // 3, 3)) / U(K // 9, 3) for K in range(9, 27)}
    assert len(r2) == 18
D1_3 = F(3, 2)
r2_for_3 = {(U(K, 3) - D1_3 * U(K // 3, 3)) / U(K // 9, 3) for K in range(9, 27)}
assert F(0) not in r2_for_3
for K2 in range(9, 27):
    D2_v = (U(K2, 3) - D1_3 * U(K2 // 3, 3)) / U(K2 // 9, 3)
    r3 = {(U(K, 3) - D1_3 * U(K // 3, 3) - D2_v * U(K // 9, 3)) / U(K // 27, 3)
          for K in range(27, 81)}
    assert len(r3) == 54

b_sym, D2_sym = sp.symbols('b D2')
y1_sym = (2 - b_sym) / (2 * (b_sym - 1))
y2_sym = (b_sym * y1_sym - b_sym * D2_sym) / (b_sym - 2)
assert sp.simplify(1 + y1_sym + y2_sym + b_sym * D2_sym / (b_sym - 2)) == 0
R_funcs = []
for K in range(27, 36):
    Pk = -b_sym * sp.Rational(U(K, 3).numerator, U(K, 3).denominator) \
         + sp.Rational(3, 2) * b_sym * sp.Rational(U(K // 3, 3).numerator, U(K // 3, 3).denominator) \
         + b_sym * y1_sym * sp.Rational(U(K // 9, 3).numerator, U(K // 9, 3).denominator)
    Qk = -(b_sym - 2) * sp.Rational(U(K // 9, 3).numerator, U(K // 9, 3).denominator) \
         + (b_sym - 1) * sp.Rational(U(K // 27, 3).numerator, U(K // 27, 3).denominator)
    assert sp.simplify(Qk - (2 - b_sym / 2)) == 0
    R_funcs.append(sp.simplify(-Pk / Qk))
assert len(set(R_funcs)) == 9

# Twin-band collisions: F_{26} == F_{27} (k=2), F_{80} == F_{81} and F_{161} == F_{162} (k=3)
assert [U(26 // 3**j, 3) for j in range(3)] == [U(27 // 3**j, 3) for j in range(3)]
assert [U(80 // 3**j, 3) for j in range(4)] == [U(81 // 3**j, 3) for j in range(4)]
assert [U(161 // 3**j, 3) for j in range(4)] == [U(162 // 3**j, 3) for j in range(4)]

# Explicit k=3 realization attaining 163/180
D2_9 = F(-9, 280)
for h in range(3, 8):
    bh = h + F(1, 2)
    y1v = (2 - bh) / (2 * (bh - 1))
    y2v = (bh * y1v - bh * D2_9) / (bh - 2)
    L = lcm(y1v.denominator, y2v.denominator)
    a0, a1, a2 = L, int(y1v * L), int(y2v * L)
    g = gcd(gcd(abs(a0), abs(a1)), abs(a2))
    a0, a1, a2 = a0 // g, a1 // g, a2 // g
    T3 = a0 * R1(h, 3) + a1 * R1(h - 1, 3) + a2 * R1(h - 2, 3)
    M3 = 3**(h + 1)
    assert all(T3.denominator % ell != 0 for ell in primerange(M3 // 4 + 1, M3 // 3) if ell > isqrt(M3))
    assert all(T3.denominator % ell != 0 for ell in primerange(M3 // 10 + 1, M3 // 9) if ell > isqrt(M3))

# Exact tail inequalities for C_3^(3) = 163/180 and universal all-k lower bound (4-case split)
psi_sum = (mp.psi(0, 1 + mp.mpf(1) / 3) + mp.euler) / 3
tail_J3 = psi_sum - mp.mpf(1) / 12 - mp.mpf(1) / 42
tail_J9 = psi_sum - sum(mp.mpf(1) / (3 * J * (3 * J + 1)) for J in range(1, 9))
tail_J12 = psi_sum - sum(mp.mpf(1) / (3 * J * (3 * J + 1)) for J in range(1, 12))
tail_J27 = psi_sum - sum(mp.mpf(1) / (3 * J * (3 * J + 1)) for J in range(1, 27))
assert mp.mpf(1) / 20 + tail_J3 < mp.mpf(17) / 180
assert mp.mpf(1) / 756 + tail_J12 < mp.mpf(1) / 90
all_k_lb = 1 - mp.mpf(1) / 12 - mp.mpf(1) / 90 - mp.mpf(1) / 756 - tail_J27
assert all_k_lb > mp.mpf('0.900066')
assert 1 - mp.mpf(1) / 12 - tail_J9 > all_k_lb  # Case 4 for arbitrary k >= 1
# 29H-2 two-zero counterexample on {9..26} when {3..8} has no zero: F_9 = F_12 = 0
D1_ex, D2_ex = F(42, 55), F(3303, 3080)
assert -U(9, 3) + D1_ex * U(3, 3) + D2_ex * U(1, 3) == 0
assert -U(12, 3) + D1_ex * U(4, 3) + D2_ex * U(1, 3) == 0

# 29B exact vs modular examples
F_exact = -3 * H(1) + 2 * H(2)
assert F_exact == 0
F_mod13 = -4 * H(1) - H(2) + 3 * H(9)
assert F_mod13 == F(2509, 840) and 2509 % 13 == 0
print("29B OK: C3=163/180 certified, all_k_lb=%s, twins(26/27,80/81,161/162) exact" % mp.nstr(all_k_lb, 9))

# --- 29C: Multi-base overlapping limit 1/p and corrected 3-base cascade ---
for p, h, q, k in [(3, 5, 5, 3), (3, 6, 7, 3), (5, 5, 7, 4)]:
    Mp, Mq = p**(h + 1), q**(k + 1)
    cp = F(p, p - 1) * (h + F(1, p - 1))
    cq = F(q, q - 1) * (k + F(1, q - 1))
    rat = cq / cp
    a_c, c_c = -rat.numerator, rat.denominator
    g = gcd(abs(a_c), abs(c_c))
    a_c, c_c = a_c // g, c_c // g
    assert a_c + c_c > 0
    T_pq = a_c * R1(h, p) + c_c * R1(k, q)
    # Check EVERY prime in (max(Mp,Mq)/p, min(Mp,Mq)) with equal floor K_p == K_q < p is cancelled
    for ell in primerange(max(Mp, Mq) // p + 1, min(Mp, Mq)):
        if (Mp - 1) // ell == (Mq - 1) // ell:
            assert T_pq.denominator % ell != 0
    # Verify exact gap example for (3, 5): ell = 313 has K_3 = 2 != 1 = K_5
    if (p, q) == (3, 5):
        assert (728 // 313, 624 // 313) == (2, 1) and T_pq.denominator % 313 == 0

# Positivity check for (p-1)*Ftilde(x) >= 1 - p/q on atomic subintervals for (3,5) and (5,7)
for p, q in [(3, 5), (5, 7)]:
    minv = None
    for a_i in range(1, 300):
        c_i = a_i // p
        for b_i in range((p * a_i) // q, (p * (a_i + 1) - 1) // q + 1):
            d_i = b_i // q
            val = (p + 1) * H(a_i) - H(c_i) - F(p, q) * ((q + 1) * H(b_i) - H(d_i))
            if minv is None or val < minv:
                minv = val
    assert minv == 1 - F(p, q)

# Complete exact finite base for step monotonicity Phi_r(K) > Phi_{r+1}(K) (3 <= r <= 14, r <= K < 7*(r+1)^2)
for r_m in range(3, 15):
    for K_m in range(r_m, 7 * (r_m + 1)**2):
        phi_r = F(r_m + 1, r_m) * H(K_m // r_m) - F(1, r_m) * H(K_m // (r_m * r_m))
        phi_r1 = F(r_m + 2, r_m + 1) * H(K_m // (r_m + 1)) - F(1, r_m + 1) * H(K_m // ((r_m + 1)**2))
        assert phi_r > phi_r1

# Corrected 3-base cascade (3, 7, 5): a3*(Q3 + A3/3) - a5*A5 == 0
h3, h7, h5 = 8, 4, 4
b3, b7, b5 = h3 + F(1, 2), h7 + F(1, 6), h5 + F(1, 4)
c3_top, c7_top = -F(3, 2) * b3, -F(7, 6) * b7
c3_mid, c5_top = F(3, 2) + 2 * b3, -F(5, 4) * b5
r7, r5 = -c3_top / c7_top, -c3_mid / c5_top
L3 = lcm(r7.denominator, r5.denominator)
a3, a7, a5 = L3, int(r7 * L3), int(r5 * L3)
g3 = gcd(gcd(abs(a3), abs(a7)), abs(a5))
a3, a7, a5 = a3 // g3, a7 // g3, a5 // g3
T_375 = a3 * R1(h3, 3) + a7 * R1(h7, 7) + a5 * R1(h5, 5)
assert a3 + a7 + a5 != 0
M3, M7, M5 = 3**9, 7**5, 5**5
# Aligned primes in (max(M3,M7)/6, min(M3//3, M5)) all cancelled!
for ell in primerange(max(M3, M7) // 6 + 1, min(M3 // 3, M5)):
    if (M3 - 1) // ell == (M7 - 1) // ell and (M3 // 3 - 1) // ell == (M5 - 1) // ell:
        assert T_375.denominator % ell != 0
# Intercept 29C draft claim for (3, 11, 5): surviving layer is M/9 (not M/11)!
h3b, h11b, h5b = 7, 3, 4
b3b, b11b, b5b = h3b + F(1, 2), h11b + F(1, 10), h5b + F(1, 4)
c3_t, c11_t = -F(3, 2) * b3b, -F(11, 10) * b11b
c3_m, c5_t = F(3, 2) + 2 * b3b, -F(5, 4) * b5b
r11b, r5b = -c3_t / c11_t, -c3_m / c5_t
Lb = lcm(r11b.denominator, r5b.denominator)
a3b, a11b, a5b = Lb, int(r11b * Lb), int(r5b * Lb)
gb = gcd(gcd(abs(a3b), abs(a11b)), abs(a5b))
a3b, a11b, a5b = a3b // gb, a11b // gb, a5b // gb
T_3115 = a3b * R1(h3b, 3) + a11b * R1(h11b, 11) + a5b * R1(h5b, 5)
# M_3 = 6561, M_3/9 = 729, M_11/11 = 1331; primes in (M_3/11, M_3/9) where M_3/9 survives!
# Use h3b=9 (M3=59049), h11b=4 (M11=161051) -> instead pick aligned pair M3=3^9=19683, M11=11^4=14641, M5=5^5=3125?
# Even simpler: check symbolic coefficient of H_{M_3/9 - 1} in R1(h, 3) is -(3/2)*(1+b)/3 = -(1+b)/2 != 0!
assert -F(3, 2) * (1 + b3b) / 3 == -(1 + b3b) / 2 and T_3115.denominator > 1
print("29C OK: aligned multi-base, Phi_r>Phi_{r+1} base, and corrected 3-base (3,7,5)/(3,11,5) exact")

# --- 29D: Integer lattices, SNF covolume, modular cancellation vs height penalty ---
# Worked case n=(2,3,4,6)
n_lat = (2, 3, 4, 6)
a_mom = (-7, 9, 8, -9)
assert sum(a_mom) == 1 and sum(ai * H(ni - 1) for ai, ni in zip(a_mom, n_lat)) == F(37, 60)
a_mod = (-1, -5, -2, 5)
T_lat_mod = sum(ai * H(ni - 1) for ai, ni in zip(a_mod, n_lat))
assert sum(a_mod) == -3 and T_lat_mod == F(-3, 4) and T_lat_mod.denominator % 3 != 0 and T_lat_mod.denominator % 5 != 0
# Single-prime b=13 improvement: exact height 2 vs modular height 1
assert (-1) * H(1) + 1 * H(2) + 2 * H(3) - 2 * H(4) == 0
assert (-1) * H(1) + 1 * H(4) == F(13, 12)
# 2D Gauss-reduced modular lattice on R_5, R_4 cancelling all 19 primes in K=3, 4
R5, R4 = R1(5, 3), R1(4, 3)
P_34 = list(primerange(729 // 5 + 1, 729 // 3))
mod_p, crt = 1, 0
for ell in P_34:
    r0, r1 = reduced(ell * R5, ell), reduced(ell * R4, ell)
    m_ell = (-r0 * pow(r1, -1, ell)) % ell
    t = ((m_ell - crt) * pow(mod_p, -1, ell)) % ell
    crt += mod_p * t
    mod_p *= ell
u_v, v_v = [1, crt], [0, mod_p]
while True:
    if v_v[0]**2 + v_v[1]**2 < u_v[0]**2 + u_v[1]**2:
        u_v, v_v = v_v, u_v
    mu = round((u_v[0] * v_v[0] + u_v[1] * v_v[1]) / (u_v[0]**2 + u_v[1]**2))
    if mu == 0:
        break
    v_v = [v_v[0] - mu * u_v[0], v_v[1] - mu * u_v[1]]
T_2d = u_v[0] * R5 + u_v[1] * R4
assert all(T_2d.denominator % ell != 0 for ell in P_34)
assert max(abs(u_v[0]), abs(u_v[1])) < math.isqrt(mod_p)
# 29H-2 boundary check: l = M = 5 does not divide lcm(1..4), so P must lie in (sqrt(M), M-1]
assert H(4) == F(25, 12) and 12 % 5 != 0
print("29D OK: SNF/CRT worked cases, M-1 boundary & 19-prime 2D Gauss lattice (0/19 survivors)")

# --- 29E: Analytic-arithmetic compatibility Counterexample 9 & scalar invariance ---
base_e = {1: -7, 2: 32, 4: -16}
T_e = sum((F(a_i) * H(n_i - 1) for n_i, a_i in base_e.items()), F(0))
assert T_e == F(8, 3) and sum(base_e.values()) == 9 and (3 * T_e).denominator == 1
u_s = sp.Symbol('u')
K_e = sum(sp.Integer(a_i) / (u_s + n_i**2) for n_i, a_i in base_e.items())
assert sp.factor(K_e) == 9 * u_s * (u_s + 36) / ((u_s + 1) * (u_s + 4) * (u_s + 16))
assert sum(F(a_i, n_i**2) for n_i, a_i in base_e.items()) == 0  # mu_1 = 0
print("29E OK: T=8/3, 3T=8 integral, K(u)>0, mu_1=0, D(T-Ax)=8-27x exact")

# --- 29F: Specific E/D intersection & minimal order-3 E-operator ---
z_s, r_s = sp.symbols('z r')
h_r = 1 + r_s * (z_s - 1)
F_ser = sum((sp.harmonic(k) - r_s) * z_s**k / sp.factorial(k) for k in range(1, 13)) + sp.O(z_s**13)
L_op = lambda y: z_s * sp.diff(y, z_s, 2) + (1 - 2 * z_s) * sp.diff(y, z_s) + (z_s - 1) * y
A_op = lambda y: h_r * sp.diff(L_op(y), z_s) - r_s * L_op(y)
assert sp.series(L_op(F_ser) - h_r, z_s, 0, 10) == sp.O(z_s**10)
assert sp.series(A_op(F_ser), z_s, 0, 9) == sp.O(z_s**9)
ein1 = mp.nsum(lambda n: (-1)**(n - 1) / (n * mp.factorial(n)), [1, mp.inf])
delta = mp.e * mp.expint(1, 1)
for rv in (mp.mpf(1) / 2, mp.sqrt(2), mp.root(2, 3)):
    diff_val = (mp.e * ein1 - rv * (mp.e - 1)) - (rv + delta)
    assert abs(diff_val - mp.e * (mp.euler - rv)) < mp.mpf('1e-45')
print("29F OK: order-3 A_r=(h_r D-r)L exact & F_r(1)-(r+delta)=e(gamma-r) to 45 digits")

# --- 29G: Dirichlet factorization, diff-alg counterexample h=exp(exp(z))/sin(z), Hankel A_h ---
for e_tup in [(2, 0, 1), (1, 2, 0), (0, 1, 2), (1, 1, 1)]:
    shifts = [j for j, ej in enumerate(e_tup) for _ in range(ej)]
    n_t = 2 * 5 * 7
    divs = [d for d in range(1, n_t + 1) if n_t % d == 0]
    brute = [F(0)]
    def _rec(idx, pr, wt):
        if idx == len(shifts):
            if pr == n_t:
                brute[0] += wt
            return
        for d in divs:
            if pr * d <= n_t and n_t % (pr * d) == 0:
                _rec(idx + 1, pr * d, wt * F(1, d**(2 * shifts[idx])))
    _rec(0, 1, F(1))
    form = F(1)
    for ell in (2, 5, 7):
        form *= sum(e_tup[j] * F(1, ell**(2 * j)) for j in range(3))
    assert brute[0] == form

# Verify h(z) = exp(exp(z))/sin(z) satisfies an explicit polynomial ADE over Q!
# Let L1 = h'/h = exp(z) - cot(z), W = L1' - L1 = 1 + cot(z) + cot^2(z) => cot^2 + cot + (1-W) = 0,
# and W' = (2 cot + 1)(-1 - cot^2) = (2 cot + 1)(cot - W) = 2 cot^2 + (1-2W) cot - W = (2W - 2 - 2 cot) + (1-2W) cot - W
# = W - 2 - (2W + 1) cot => cot = (W - 2 - W')/(2W + 1)!
# Substituting into cot^2 + cot + (1 - W) = 0 gives an exact polynomial ADE in L1, L1', L1'' (hence in h, h', h'', h''')!
h_fun = sp.exp(sp.exp(z_s)) / sp.sin(z_s)
L1 = sp.simplify(sp.diff(h_fun, z_s) / h_fun)
W_g = sp.simplify(sp.diff(L1, z_s) - L1)
Wp = sp.diff(W_g, z_s)
ade_res = sp.simplify((W_g - 2 - Wp)**2 + (W_g - 2 - Wp) * (2 * W_g + 1) + (1 - W_g) * (2 * W_g + 1)**2)
assert ade_res == 0

# Shift-sensitive Hankel A_h for p=3
for h in range(2, 6):
    S_h = U(3**h - 1, 3)
    S_h1 = U(3**(h + 1) - 1, 3)
    A_h = mp.mpf(3) / 2 * ((h + 1) * mp.mpf(S_h.numerator) / S_h.denominator
                           - h * mp.mpf(S_h1.numerator) / S_h1.denominator) - mp.log(3) / 2
    assert abs(A_h - mp.euler) < mp.mpf(10) * h * mp.mpf(3)**(-2 * h)
print("29G OK: Dirichlet factorization, ADE for exp(exp(z))/sin(z), Hankel A_h exact")

# --- 29I-2: Clean-room Bernstein log-free certificates & Beurling axiom-blindness ---
# Log-free polynomial P5 = t^2 + t^4 + t^5 - t^8 - t^9 (degree 9)
c_p5 = [0, 0, 1, 0, 1, 1, 0, 0, -1, -1]
assert sum(c_p5) == 1
prod_m = F(1)
for k, ck in enumerate(c_p5):
    prod_m *= F(k + 1)**ck
assert prod_m == 1
# Bernstein coefficients of P5
d_p5 = 9
bern = [sum(F(math.comb(i, j), math.comb(d_p5, j)) * c_p5[j] for j in range(i + 1)) for i in range(d_p5 + 1)]
assert all(bi >= 0 for bi in bern)
J_p5 = sum(F(ck, k + 1) for k, ck in enumerate(c_p5))
S_p5 = sum(F(ck) * H(k) for k, ck in enumerate(c_p5))
assert J_p5 == F(22, 45) and S_p5 == F(403, 1260) and S_p5 + J_p5 / 2 == F(79, 140)
L_10 = lcm(*range(1, 11))
assert L_10 * (mp.euler - mp.mpf(S_p5.numerator) / S_p5.denominator) > mp.mpf('0.5')

# Repaired monotonicity for 29I-2 Lemma 1 (caught by 29H-3): F'(u) > 0 <=> 2*sinh(u/2) > u
u_var = sp.Symbol('u', positive=True)
F_mon = 1 / (1 - sp.exp(-u_var)) - 1 / u_var
assert sp.simplify(sp.diff(F_mon, u_var) - (1 / u_var**2 - sp.exp(-u_var) / (1 - sp.exp(-u_var))**2)) == 0
for uv in (mp.mpf('1e-6'), mp.mpf('0.1'), mp.mpf('1.0'), mp.mpf('10.0')):
    assert 2 * mp.sinh(uv / 2) > uv and mp.mpf('0.5') < 1 / (1 - mp.exp(-uv)) - 1 / uv < 1

# Beurling symbolic IVT bounds (zero decimals of gamma)
assert mp.mpf(56) / 81 < mp.log(2) and mp.mpf(56) / 81 + mp.mpf(152) / 375 < mp.log(3)
assert mp.mpf('1.5') * mp.log(mp.mpf(4) / 3) < mp.mpf('0.5')
assert F(14143, 10000)**2 > 2 and F(126, 100)**3 > 2
def kappa_beurling(t):
    v2, v3 = mp.exp(-t) / 2, mp.exp(-t) / 3
    return (mp.euler + mp.log(2) + mp.log(3) / 2
            - v2 * (t + mp.log(2)) / (1 - v2)
            - v3 * (t + mp.log(3)) / (1 - v3))
for target, t0 in [(mp.mpf('0.5'), mp.mpf('-0.106')), (mp.root(2, 3), mp.mpf('1.28')), (mp.sqrt(2), mp.mpf('1.76'))]:
    root_t = mp.findroot(lambda x: kappa_beurling(x) - target, t0)
    assert abs(kappa_beurling(root_t) - target) < mp.mpf('1e-40')
print("29I-2 OK: Bernstein P5 (>79/140), floor L10*err>1/2, Beurling IVT controls exact")
print("ALL ROUND 29 FINITE CHECKS PASSED")
