"""Exact checks for positive Binet kernels, unshifted square/cubic nodes, and cyclic-shift p-adic drift."""
from fractions import Fraction as F
from math import comb, factorial, isqrt, log, pi, prod, sqrt
import mpmath as mp
from flint import arb, ctx
from integer14 import harmonic
from table11 import primes


def check_log_free_lattice(N):
    ps = set(primes(N))
    basis = []
    for j in range(1, N + 1):
        if j in ps:
            continue
        vec = {j: 1}
        m = j
        for p in sorted(ps):
            if p * p > m:
                break
            while m % p == 0:
                m //= p
                vec[p] = vec.get(p, 0) - 1
        if m > 1:
            vec[m] = vec.get(m, 0) - 1
        # Exact multiplicative cancellation prod k^{vec[k]} == 1
        num = prod(k ** v for k, v in vec.items() if v > 0)
        den = prod(k ** (-v) for k, v in vec.items() if v < 0)
        assert num == den
        basis.append(vec)
    assert len(basis) == N - len(ps)
    return len(basis)


def check_lukacs_counterexample_refutation():
    # Group A claimed P_M(z) = (1 - M z)^2 gives I(c^{(M)}) -> 0 for N=3.
    # Exact verification shows I(c^{(M)}) / M^2 -> 2 * int_0^inf t^5 / ((e^{2pi t}-1)(t^2+1)(t^2+4)(t^2+9)) dt > 0.
    mp.mp.dps = 40
    h = harmonic(3)
    h0 = [None] + [h[j] - F(1, 2 * j) for j in range(1, 4)]
    E = [None] + [mp.euler + mp.log(j) - mp.mpf(h0[j].numerator) / h0[j].denominator for j in range(1, 4)]
    asymp = mp.quad(lambda t: 2 * t**5 / (mp.expm1(2 * mp.pi * t) * (t**2 + 1) * (t**2 + 4) * (t**2 + 9)), [0, 2, 10, mp.inf])
    ratios = []
    for M in (11, 71, 491, 5951):
        c1 = F((M + 1) ** 2, 24)
        c2 = -F((4 * M + 1) ** 2, 15)
        c3 = F((9 * M + 1) ** 2, 40)
        assert c1.denominator == 1 and c2.denominator == 1 and c3.denominator == 1
        val = int(c1) * E[1] + int(c2) * E[2] + int(c3) * E[3]
        assert val > 0
        ratios.append(float(val / (M * M * asymp)))
    assert abs(ratios[-1] - 1.0) < 1e-2
    return float(asymp), ratios


def check_christoffel_j0():
    mp.mp.dps = 50
    out = []
    for N in (10, 14, 18):
        j0 = N // 2
        m = (N - j0) // 2
        d0 = prod(i * i - j0 * j0 for i in range(j0 + 1, N + 1))

        def f(t, k):
            p = mp.mpf(1)
            t2 = t * t
            for j in range(j0, N + 1):
                p *= t2 + j * j
            return 2 * t ** (2 * k + 1) / (mp.expm1(2 * mp.pi * t) * p)

        M_mom = [mp.quad(lambda t: f(t, k) * d0, [0, 2, 10, mp.inf]) for k in range(2 * m + 1)]
        H = mp.matrix([[M_mom[i + j] for j in range(m + 1)] for i in range(m + 1)])
        Hinv = H ** -1
        z0 = -mp.mpf(j0 * j0)
        v = mp.matrix([z0 ** k for k in range(m + 1)])
        val = 1 / (v.T * Hinv * v)[0]
        out.append((N, j0, float(mp.log(val) / N)))
    return out


def check_unshifted_Tk():
    # Verify exact nonvanishing of T_k(n) = sum_{r=0}^{k-1} (-1)^r binom(2n, r) (n-r)^{2n} for 1 <= k <= n//8.
    checked = 0
    for n in (8, 16, 24, 32, 48):
        total = 0
        prev = 0
        for r in range(n // 8):
            term = comb(2 * n, r) * (n - r) ** (2 * n)
            if r > 0:
                assert term > prev
            prev = term
            total += (-1) ** r * term
            assert total != 0 and (total > 0) == (r % 2 == 0)
            checked += 1
    return checked


def check_cubic_nodes():
    ctx.prec = 256
    rows = []
    for n in (4, 5, 6, 7):
        h = harmonic(n ** 3)
        h0 = lambda k: h[k] - F(1, 2 * k)
        R = F(0)
        wsum = F(0)
        for j in range(1, n + 1):
            den = prod(j ** 3 - i ** 3 for i in range(1, n + 1) if i != j)
            w = F(j ** (3 * (n - 1)), den)
            wsum += w
            R += w * (3 * h0(j) - h0(j ** 3))
        assert wsum == 1
        err = abs(2 * arb.const_euler() - arb(R.numerator) / R.denominator)
        # Check last shell primes ((n-1)^3, n^3] survive in R.denominator (for p > 3 n^2)
        for p in primes(n ** 3):
            if p > (n - 1) ** 3 and p > 3 * n * n:
                assert R.denominator % p == 0
        rows.append((n, R.denominator.bit_length(), err.str(5)))
    return rows


def check_cyclic_shift_drift():
    # Counterexample to universal 1/(p-1) drift in dim d = k + 1 >= 3:
    # T(X) = 1 (+) B_k(X), B_k cyclic shift with X in bottom-left.
    # For odd prime p not dividing k, v_p(z_n)/n -> 1 / (k * (p - 1)).
    res = []
    for k in (2, 3):
        N = 600
        # Track z_1 = (1, 0, ..., 0), z_{n+1} = B_k(n) z_n
        # Specifically B_k(n) maps (v_0, v_1, ..., v_{k-1}) -> (v_1, v_2, ..., v_{k-1}, n * v_0)
        # Wait: start at n=1 with v = (1, 0, ..., 0); track valuation directly!
        for p in (5, 7, 11):
            v = [0] + [None] * (k - 1)  # None represents 0 (valuation +inf)
            for n in range(1, N + 1):
                vn = 0
                m = n
                while m % p == 0:
                    m //= p
                    vn += 1
                nv = [None] * k
                for i in range(k - 1):
                    nv[i] = v[i + 1]
                nv[k - 1] = None if v[0] is None else v[0] + vn
                v = nv
            vp_z = min(x for x in v if x is not None)
            ratio = vp_z / N
            target = 1.0 / (k * (p - 1))
            assert abs(ratio - target) < 0.015
            res.append((k + 1, p, round(ratio, 5), round(target, 5)))
    return res


if __name__ == '__main__':
    print('lattice ranks:', [(N, check_log_free_lattice(N)) for N in (10, 20, 30)])
    asymp, ratios = check_lukacs_counterexample_refutation()
    print('groupA refutation asymp:', f'{asymp:.8e}', 'ratios:', [round(x, 5) for x in ratios])
    print('christoffel j0=N/2:', [(N, j0, round(v, 4)) for N, j0, v in check_christoffel_j0()])
    print('unshifted Tk nonzero checks:', check_unshifted_Tk())
    print('cubic nodes (n, den_bits, err):')
    for row in check_cubic_nodes():
        print(' ', *row)
    print('cyclic shift drift (dim, p, observed, exact_limit):')
    for row in check_cyclic_shift_drift():
        print(' ', *row)
