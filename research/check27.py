"""Round 27 verification: rational zero-Laplace-monodromy subspace Z_Lap,
Laguerre-Pade exact (N!)^2 adelic balance, exact zeta''(0) Laurent identity,
Kubota-Leopoldt gamma_p^KL == +Gamma_p'(1) unification (plus Round 26 p=3 erratum
and exact CRT witness A=5070), and Track 27D-1 Ferguson Hankel determinant control."""
from fractions import Fraction as Q
from math import comb, factorial, prod
import sympy as sp
from mpmath import mp

mp.dps = 50

# 1. Track 27A (Leader Theorem 27A.1): Rational Z_Lap = (1 - d/dt)(Qbar(t)_reg)
t = sp.Symbol('t')
R_ex = t / ((1 + t) * (2 + t))
B_ex = sp.simplify(R_ex - sp.diff(R_ex, t))
B_ex_fn = sp.lambdify(t, B_ex, 'mpmath')
S_inf_ex = mp.quad(lambda u: mp.exp(-u) * B_ex_fn(u), [0, 1, 10, 50, mp.inf])
assert abs(S_inf_ex) < mp.mpf('1e-45')

# Verify general rational decomposition: S_infty(B) = R(0) + sum rho_a e^{-a} E_1(-a)
R2 = sp.Rational(3, 7) + t / (1 + t)
rho1, rho2 = sp.Rational(2, 5), sp.Rational(-3, 11)
B2 = sp.simplify(R2 - sp.diff(R2, t) + rho1 / (t + 1) + rho2 / (t + 2))
B2_fn = sp.lambdify(t, B2, 'mpmath')
S_inf2 = mp.quad(lambda u: mp.exp(-u) * B2_fn(u), [0, 1, 10, 50, mp.inf])
pred2 = mp.mpf(3) / 7 + mp.mpf(2) / 5 * mp.e * mp.e1(1) - mp.mpf(3) / 11 * mp.e**2 * mp.e1(2)
assert abs(S_inf2 - pred2) < mp.mpf('1e-44')
# Check Laplace residue annihilation of (1 - d/dt)(1/(t-a)^r) for r=1..6
a_sym = sp.Symbol('a')
for r_ord in range(1, 7):
    expr = sp.together((1 / (t - a_sym)**r_ord) - sp.diff(1 / (t - a_sym)**r_ord, t))
    # Coefficient of (t-a)^{-k} weighted by (-1)^{k-1}/(k-1)!
    res = sp.simplify(sp.series(sp.exp(-(t - a_sym)) * expr, t, a_sym, 1).removeO().coeff((t - a_sym)**(-1)))
    assert res == 0
print("Track 27A rational Z_Lap=(1-d/dt)R & S_infty(B)=R(0)+sum rho_a e^{-a}E_1(-a) (44 digits) OK")

# 2. Track 27B (Leader Adelic Balance): Laguerre-Pade exact remainder in (N!)^2 Z[[z]]
for N in range(1, 8):
    Q_c = [comb(N, j) * factorial(N) // factorial(N - j) for j in range(N + 1)]
    F_c = [((-1)**k) * factorial(k) for k in range(2 * N + 6)]
    prod_c = [0] * (2 * N + 6)
    for j in range(N + 1):
        for k in range(2 * N + 6 - j):
            prod_c[j + k] += Q_c[j] * F_c[k]
    assert all(x == 0 for x in prod_c[N:2 * N])
    for m in range(2 * N, 2 * N + 6):
        exact_m = ((-1)**m) * (factorial(m - N)**2) // factorial(m - 2 * N)
        assert prod_c[m] == exact_m
        assert prod_c[m] % (factorial(N)**2) == 0
print("Track 27B Laguerre-Pade exact tail (-1)^m (m-N)!^2/(m-2N)! in (N!)^2 Z (N=1..7) OK")

# 3. Track 27C: Exact zeta'(0), zeta''(0), Kubota-Leopoldt gamma_p^KL == +Gamma_p'(1), & R26 p=3 erratum
eps, g0, g1, L_sym = sp.symbols('eps g0 g1 L_sym')
rhs = (2 / (2 * sp.pi)) * (1 - L_sym * eps + L_sym**2 * eps**2 / 2) \
      * (-(sp.pi / 2) * eps + (sp.pi**3 / 48) * eps**3) \
      * (1 - g0 * eps + (g0**2 / 2 + sp.pi**2 / 12) * eps**2) \
      * (1 / eps + g0 - g1 * eps)
ser_z0 = sp.series(rhs, eps, 0, 3).removeO()
assert sp.simplify(ser_z0.coeff(eps, 0) + sp.Rational(1, 2)) == 0
assert sp.simplify(ser_z0.coeff(eps, 1) - L_sym / 2) == 0
assert sp.simplify(2 * ser_z0.coeff(eps, 2) - (-L_sym**2 / 2 - sp.pi**2 / 24 + g0**2 / 2 + g1)) == 0
z0_1 = mp.diff(mp.zeta, 0, 1)
z0_2 = mp.diff(mp.zeta, 0, 2)
gamma1 = mp.stieltjes(1)
assert abs(z0_1 + mp.mpf('0.5') * mp.log(2 * mp.pi)) < mp.mpf('1e-45')
assert abs(z0_2 - (-mp.mpf('0.5') * mp.log(2 * mp.pi)**2 - mp.pi**2 / 24 + mp.euler**2 / 2 + gamma1)) < mp.mpf('1e-45')

def log_p_mod(x, p, k):
    M_big = p**(k + 12)
    y = pow(x, p - 1, M_big)
    u = y - 1
    assert u % p == 0
    total = Q(0)
    pw = u
    for j in range(1, k + 16):
        total += Q((-1)**(j - 1) * pw, j)
        pw = (pw * u) % M_big
    total /= (p - 1)
    return (total.numerator * pow(total.denominator, -1, p**k)) % (p**k)

def bernoulli_minus(j):
    if j == 1:
        return Q(-1, 2)
    b = sp.bernoulli(j)
    return Q(b.p, b.q)

for p, k in [(3, 5), (5, 4), (7, 3)]:
    M = p**k
    h2 = p**(k + 2)
    mod_big = h2 * M
    gp = 1
    for j in range(1, h2 + 1):
        if j % p != 0:
            gp = (gp * j) % mod_big
    assert (gp + 1) % h2 == 0
    morita_d1 = ((gp + 1) // h2) % M

    lp_fac = log_p_mod(prod(range(1, p)), p, k + 1)
    assert lp_fac % p == 0
    kl_sum = -Q(lp_fac, p)
    for j in range(1, k + 14):
        Bj = bernoulli_minus(j)
        if Bj == 0:
            continue
        inv_sum = sum(Q(1, a**j) for a in range(1, p))
        kl_sum += Q((-1)**j) * Bj / j * (p**(j - 1)) * inv_sum
    kl_mod = (kl_sum.numerator * pow(kl_sum.denominator, -1, M)) % M
    assert kl_mod == morita_d1

# Verify Round 26 p=3 erratum: Gamma_3'(1) == 6 mod 9 (so gamma_3 = -Gamma_3'(1) == 3 mod 9, v_3=1)
# and exact CRT witness A = 5070 matching all five true residues mod {9, 25, 7, 11, 13}
gp3_82 = prod(j for j in range(1, 82) if j % 3 != 0)
assert ((gp3_82 + 1) // 81) % 81 == 51  # 51 == 24 mod 27 == 6 mod 9 == 0 mod 3
assert (-(gp3_82 + 1) // 81) % 9 == 3
assert 5070 % 9 == 3 and 5070 % 25 == 20 and 5070 % 7 == 2 and 5070 % 11 == 10 and 5070 % 13 == 0
print("Track 27C zeta''(0), exact gamma_p^KL==+Gamma_p'(1) (mod 3^5,5^4,7^3), R26 p=3 erratum & A=5070 OK")

# 4. Track 27D-1: Exact Ferguson Hankel determinant control P_n/Q_n = lambda*(1 - 1/(n+2)^2) for nu = lambda*dx
lam = sp.Symbol('lam', positive=True)
for n in range(7):
    # a_0 = 0, a_k = lam / (k + 1) for k >= 1
    def a_ent(k):
        return sp.Integer(0) if k == 0 else lam / (k + 1)
    P_mat = sp.Matrix(n + 2, n + 2, lambda i, j: a_ent(i + j))
    Q_mat = sp.Matrix(n + 1, n + 1, lambda i, j: lam / (i + j + 3))
    ratio = sp.simplify(-P_mat.det() / Q_mat.det())
    expected = lam * (1 - sp.Rational(1, (n + 2)**2))
    assert sp.simplify(ratio - expected) == 0
print("Track 27D-1 Ferguson Hankel determinant control P_n/Q_n = lam*(1 - 1/(n+2)^2) (n=0..6) OK")
# Common rational object for the two regularizations.
for p in (3,5,7):
    for h in (1,2,3):
        N=p**h
        units=[a for a in range(1,N) if a%p]
        for k in (1,2,3):
            x=p*k
            common=prod(Q(a+x,a) for a in units)
            shifted=prod(Q(N+a,a) for a in range(1,x) if a%p)
            assert common==shifted
            slope=sum(Q(1,a) for a in range(1,x) if a%p)
            assert (common-1-N*slope).numerator % (N*N)==0
        assert prod(units)*factorial(N//p)*p**(N//p)==factorial(N)
        assert sum(Q(1,a) for a in units)==sum(Q(1,a) for a in range(1,N))-sum(Q(1,p*a) for a in range(1,N//p))
# Symmetric completed-zeta perturbation has nonzero endpoint limits.
s=sp.Symbol('s')
f=sp.sin(sp.pi*s)/(sp.pi*s*(1-s))
assert sp.simplify(f.subs(s,1-s)-f)==0
assert sp.limit(f,s,1)==1 and sp.limit(f,s,0)==1
print("Unit product, harmonic splitting and symmetric perturbation OK")
# Section 27F: exact two-layer fractions and local congruences.
from sympy import primerange


def unit_sum(limit, prime):
    return sum((Q(1, j) for j in range(1, limit) if j % prime), Q(0))


def residue(value, prime):
    return value.numerator * pow(value.denominator, -1, prime) % prime


for p, max_h in [(3, 6), (5, 4), (7, 3)]:
    for h in range(1, max_h + 1):
        N = p**h
        M = p*N
        b = h + Q(1, p-1)
        r = Q(p, p-1)*((1+b)*unit_sum(N,p)-b*unit_sum(M,p))
        assert r.numerator % (p*N) == 0 and r.denominator % p
        assert mp.mpf(r.numerator)/r.denominator > mp.euler
        for ell in primerange(max(p, int(M**0.5))+1, M):
            k = (M-1)//ell
            a = unit_sum(k//p+1,p)
            c = unit_sum(k+1,p)
            predicted = Q(p,p-1)*(a+b*(a-c))
            assert residue(ell*r,ell) == residue(predicted,ell)
            assert (r.denominator % ell == 0) == (residue(predicted,ell) != 0)
    print("Two layers", p, max_h, "height bits", r.denominator.bit_length())
# Three layers cancelling the first Euler-Maclaurin term.
h, w = sp.symbols("h w")
for p in (3,5,7):
    b = h + sp.Rational(1,p-1)
    u = sp.Rational(1,p**2)
    # W(1)=1, W'(1)=-b, W(u)=0
    W = (w-u)/(1-u)*(1-(b+1/(1-u))*(w-1))
    assert W.subs(w,1)==1 and sp.simplify(W.diff(w).subs(w,1)+b)==0
    assert W.subs(w,u)==0 and sp.expand(W.subs(w,u**2))!=0
print("Three-layer moment cancellation OK")
# Variable depth: compare the moment construction to the rational kernel
# exactly, then independently reconstruct three finite sums by integration.
def extrapolation_weights(p, h, d):
    u = Q(1,p*p)
    coeff = [Q(1)]
    for i in range(1,d):
        z = u**i
        coeff = [(x-y*z)/(1-z) for x,y in zip([0]+coeff,coeff+[0])]
    slope = sum(j*c for j,c in enumerate(coeff))
    c = h+Q(1,p-1)+slope
    return [(1+c)*x-c*y for x,y in zip(coeff+[0],[0]+coeff)]


for p in (3,5,7):
    u = Q(1,p*p)
    for d in range(1,10):
        h = d+1
        wts = extrapolation_weights(p,h,d)
        assert sum(wts)==1 and sum(j*x for j,x in enumerate(wts))==-h-Q(1,p-1)
        assert all(x.denominator % p for x in wts)
        def moment(k):
            return sum(x*u**(k*j) for j,x in enumerate(wts))
        assert all(moment(k)==0 for k in range(1,d))
        A = (-1)**(d-1)*moment(d)
        B = u**(d*(d+1)//2)
        assert A>0
        for a in (Q(1,17),Q(3,4),Q(1000)):
            direct = sum(x*a*u**j/(1+a*u**j) for j,x in enumerate(wts))
            assert direct == a**d*(A+a*B)/prod(1+a*u**j for j in range(d+1))
print("Exact extrapolation kernel through depth 9 OK")


def real(x):
    return mp.mpf(x.numerator)/x.denominator


for p,h,d in [(3,1,1),(3,2,3),(5,1,3)]:
    N = p**h
    wts = extrapolation_weights(p,h,d)
    R = Q(p,p-1)*sum(x*unit_sum(N*p**j,p) for j,x in enumerate(wts))
    assert R.numerator % (N*p)==0
    def integrand(t):
        a = (t/N)**2
        E = sum(real(x)*a/(p**(2*j)+a) for j,x in enumerate(wts))
        return E*(1/(p*mp.expm1(2*mp.pi*t/p))-1/mp.expm1(2*mp.pi*t))/t
    error = 2*real(Q(p,p-1))*mp.quad(integrand,[0,1,3,10,mp.inf])
    assert error>0 and abs(real(R)-mp.euler-error)<mp.mpf('1e-42')
print("Independent Binet integrals OK")
print("ALL ROUND 27 VERIFICATIONS PASSED")
