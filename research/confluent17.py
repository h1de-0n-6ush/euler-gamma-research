"""Exact integrality, Lucas periodicity, prime-cancellation spectra for confluent families, and d=3 rank-1 reset checks."""
from fractions import Fraction as F
from math import comb, factorial, gcd, isqrt, lcm, log
from flint import arb, ctx
from table11 import primes


def check_confluent_family():
    ctx.prec = 300
    gamma = arb.const_euler()
    Nmax = 170
    H = [F(0)]
    for k in range(1, Nmax):
        H.append(H[-1] + F(1, k))

    print('b n log_err log_A log_L log_phi log_gA')
    for b in (2, 3, 4):
        for n in (10, 20, 40, 60, 80):
            q = sum(comb(n, k) ** b * factorial(n + k) for k in range(n + 1))
            p_frac = sum(F(comb(n, k) ** b * factorial(n + k)) * (H[n + k] + b * H[n - k] - b * H[k])
                         for k in range(n + 1))
            assert p_frac.denominator == 1
            p = int(p_frac)
            nfac = factorial(n)
            assert q % nfac == 0
            A = q // nfac
            # Exact integrality: p/n! - (b+1)*H_n*A in Z
            rem = F(p, nfac) - (b + 1) * H[n] * A
            assert rem.denominator == 1
            # Exact coprimality gcd(A_n^{(b)}, n) == 1 from Lucas congruence A_n == A_0 = 1 (mod l) for l | n
            assert gcd(A, n) == 1
            L = lcm(*range(1, n + 1))
            C_int = int(F(p, nfac) * L)
            g_A = gcd(A, C_int)
            assert gcd(g_A, n) == 1
            g_red = gcd(p, q)
            den_red = q // g_red
            assert (L * A) % den_red == 0
            phi = (L * A) // den_red
            assert phi == gcd(L * A, C_int)
            err = abs(arb(p) / arb(q) - gamma)
            print(b, n, f'{float(err.log()):.3f}', f'{log(A):.2f}', f'{log(L):.2f}', f'{log(phi):.2f}', f'{log(g_A):.2f}')

    # Direct verification of Lucas periodicity A_n^{(b)} == A_{n mod l}^{(b)} (mod l)
    lucas_checks = 0
    for b in (2, 3, 4):
        A_tab = [sum(factorial(k) * comb(n, k) ** b * comb(n + k, k) for k in range(n + 1)) for n in range(45)]
        for ell in primes(43):
            for n in range(ell, 45):
                assert (A_tab[n] - A_tab[n % ell]) % ell == 0
                lucas_checks += 1
    print('lucas periodicity checks passed:', lucas_checks)


def check_d3_rank1_reset():
    # Verify non-triangularizable d=3 matrix T(X) = 1 (+) B(X) with a(X)=1, det(B(X)) != 0:
    # B(X) = [[0, 1], [X, 0]] (cyclic, det = -X) and a non-diagonalizable twist B2(X) = [[1, 1], [0, 1]] * [[X, 0], [0, 1]]?
    # Note: for B2(X) = [[X, 1], [0, 1]], (1,0)^t is invariant? No, [[0, 1], [X, 0]] is irreducible over Q(X) for X > 0
    # and we test a 2x2 non-triangularizable matrix over Q: B(X) = [[0, -1], [X, 0]] (eigenvalues +- sqrt(-X))
    # and check that in EVERY block of length 2p, v_p(z_n) increases by at least 1!
    def vp(m, p):
        if m == 0:
            return 10 ** 9
        c = 0
        while m % p == 0:
            m //= p
            c += 1
        return c

    tested = []
    # Matrix B(n) = [[0, -1], [n, 0]], z_1 = (1, 0)
    for p in (5, 7, 11, 13):
        z = [1, 0]
        vals = [0]
        N = 20 * p
        for n in range(1, N + 1):
            z = [-z[1], n * z[0]]
            vals.append(min(vp(z[0], p), vp(z[1], p)))
        # Check every block of length 2p gains at least 1
        for start in range(1, N - 2 * p + 1):
            assert vals[start + 2 * p] - vals[start] >= 1
        # Check actual drift >= 1/(2p)
        drift = vals[N] / N
        assert drift >= 1.0 / (2 * p)
        tested.append((p, round(drift, 5), round(1.0 / (2 * p), 5)))
    print('d=3 rank-1 reset checks (p, drift, 1/(2p)):', tested)


if __name__ == '__main__':
    check_confluent_family()
    check_d3_rank1_reset()
