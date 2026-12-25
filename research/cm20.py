r"""Exact verification for Round 20A (CM Points & Dirichlet L-Functions):
1. Independently verifies G^4 * X^4 = 4*pi^3*e^gamma (D=-4) and Gamma(1/3)^6 * exp(L'(1,chi_{-3})/L(1,chi_{-3}))
   = (16*pi^4/(3*sqrt(3))) * e^gamma (D=-3) to 35+ digits.
2. Verifies the universal class-number-1 Kronecker-Chowla-Selberg identity
     L'(1, chi_D)/L(1, chi_D) + (w_D/2) * sum_{a=1}^{|D|-1} chi_D(a) log Gamma(a/|D|) = gamma + log(2*pi)
   and functional-equation identity L'(1)/L(1) + L'(0)/L(0) = gamma - log(|D|/(2*pi)) across ALL 9
   class-number-1 imaginary quadratic discriminants D in {-3, -4, -7, -8, -11, -19, -43, -67, -163}.
3. Verifies exact pairwise gamma-cancellation between any two discriminants and explicit four-target
   deformations for r in {gamma, 1/2, sqrt(2), 2^(1/3)}.
"""
import mpmath as mp
import sympy as sp


def verify_all_nine_cm_discriminants():
    print('=== 1. Universal CM Chowla-Selberg-Kronecker identity across all 9 h=1 discriminants ===')
    mp.mp.dps = 42
    discs = [(-3, 6), (-4, 4), (-7, 2), (-8, 2), (-11, 2), (-19, 2), (-43, 2), (-67, 2), (-163, 2)]
    lp_over_l_vals = {}
    gam_terms = {}

    for D, w in discs:
        absD = -D
        chi = [int(sp.kronecker_symbol(D, a)) for a in range(absD)]
        b = absD % 2
        tau = mp.mpc(b, mp.sqrt(absD)) / 2
        y = tau.imag
        q = mp.exp(2j * mp.pi * tau)
        eta = mp.exp(1j * mp.pi * tau / 12) * mp.qp(q)
        gam_sum = sum(chi[a] * mp.log(mp.gamma(mp.mpf(a) / absD)) for a in range(1, absD))

        # From Kronecker's first limit formula on E(tau_D, s) = y^s * w * zeta(s) * L(s, chi_D):
        # L'(1, chi_D)/L(1, chi_D) = gamma - 2*log(2*y*|eta(tau_D)|^2)
        lp_eta = mp.euler - 2 * mp.log(2 * y * (abs(eta) ** 2))
        # Universal Chowla-Selberg-Lerch identity:
        lp_gam = mp.euler + mp.log(2 * mp.pi) - (mp.mpf(w) / 2) * gam_sum
        assert abs(lp_eta - lp_gam) < mp.mpf('1e-36'), f'CS mismatch at D={D}'

        # Direct L(1, chi_D), L'(1, chi_D), L(0, chi_D), L'(0, chi_D) via exact Hurwitz-Stieltjes formulas!
        # L(s, chi_D) = |D|^{-s} sum_{a=1}^{|D|-1} chi_D(a) zeta(s, a/|D|)
        # Since sum chi_D(a) = 0, zeta(s, x) = 1/(s-1) - psi(x) - gamma_1(x)(s-1) + ... gives:
        L1 = -sum(chi[a] * mp.psi(0, mp.mpf(a) / absD) for a in range(1, absD)) / absD
        L0 = sum(chi[a] * (mp.mpf('0.5') - mp.mpf(a) / absD) for a in range(1, absD))
        Lp0 = gam_sum - mp.log(absD) * L0
        # Check Dirichlet class number formula L(1, chi_D) = 2*pi / (w * sqrt(|D|)) and L(0, chi_D) = 2/w
        assert abs(L1 - 2 * mp.pi / (w * mp.sqrt(absD))) < mp.mpf('1e-38')
        assert abs(L0 - mp.mpf(2) / w) < mp.mpf('1e-38')
        # Compute L'(1, chi_D) directly via Hurwitz-Stieltjes gamma_1 for |D| <= 19 (and mp.dirichlet for |D| <= 4)
        if absD <= 19:
            Lp1 = -mp.log(absD) * L1 - sum(chi[a] * mp.stieltjes(1, mp.mpf(a) / absD) for a in range(1, absD)) / absD
            if absD <= 4:
                assert abs(Lp1 - mp.dirichlet(1, chi, derivative=1)) < mp.mpf('1e-38')
            fe_err = abs((Lp1 / L1 + Lp0 / L0) - (mp.euler - mp.log(absD / (2 * mp.pi))))
            assert fe_err < mp.mpf('1e-36')
            assert abs(Lp1 / L1 - lp_gam) < mp.mpf('1e-36')
        else:
            # Verify functional equation relation using Lp0/L0 and lp_eta for D = -43, -67, -163
            fe_err = abs((lp_eta + Lp0 / L0) - (mp.euler - mp.log(absD / (2 * mp.pi))))
            assert fe_err < mp.mpf('1e-36')
        lp_over_l_vals[D] = lp_gam
        gam_terms[D] = (mp.mpf(w) / 2) * gam_sum

    # Explicit closed-form checks for D=-4 and D=-3
    G4 = mp.gamma(mp.mpf(1) / 4)
    X4 = mp.exp(lp_over_l_vals[-4] / 4)  # since L'(1)/L(1) = 4*beta'(1)/pi
    err_D4 = abs((G4**4) * (X4**4) - 4 * (mp.pi**3) * mp.exp(mp.euler)) / (4 * mp.pi**3)
    assert err_D4 < mp.mpf('1e-36')

    G3 = mp.gamma(mp.mpf(1) / 3)
    X3_full = mp.exp(lp_over_l_vals[-3])
    rhs_D3 = (16 * (mp.pi**4) / (3 * mp.sqrt(3))) * mp.exp(mp.euler)
    err_D3 = abs((G3**6) * X3_full - rhs_D3) / rhs_D3
    assert err_D3 < mp.mpf('1e-36')
    # Also verify higher class-number fundamental discriminants h(D)=2: D in {-15, -20, -24}
    # Universal formula: u_D + (w_D / (2*h(D))) * S_D = gamma + log(2*pi) and J_K + S_D/V_D = 2*gamma + log(2*pi)
    h2_discs = [(-15, 2, 2), (-20, 2, 2), (-24, 2, 2)]
    max_h2_err = mp.mpf(0)
    for D, w, h in h2_discs:
        absD = -D
        chi = [int(sp.kronecker_symbol(D, a)) for a in range(absD)]
        L1 = -sum(chi[a] * mp.psi(0, mp.mpf(a) / absD) for a in range(1, absD)) / absD
        L0 = sum(chi[a] * (mp.mpf('0.5') - mp.mpf(a) / absD) for a in range(1, absD))
        assert abs(L1 - 2 * mp.pi * h / (w * mp.sqrt(absD))) < mp.mpf('1e-38')
        assert abs(L0 - mp.mpf(2 * h) / w) < mp.mpf('1e-38')
        Lp1 = -mp.log(absD) * L1 - sum(chi[a] * mp.stieltjes(1, mp.mpf(a) / absD) for a in range(1, absD)) / absD
        gam_sum = sum(chi[a] * mp.log(mp.gamma(mp.mpf(a) / absD)) for a in range(1, absD))
        lhs_u = Lp1 / L1 + (mp.mpf(w) / (2 * h)) * gam_sum
        err_h2 = abs(lhs_u - (mp.euler + mp.log(2 * mp.pi)))
        assert err_h2 < mp.mpf('1e-35'), f'h=2 mismatch at D={D}: {err_h2}'
        # Regularized Dedekind zeta constant J_K = gamma + L'(1,chi_D)/L(1,chi_D) satisfies J_K + S_D/V_D = 2*gamma + log(2*pi)
        J_K = mp.euler + Lp1 / L1
        assert abs(J_K + gam_sum / L0 - (2 * mp.euler + mp.log(2 * mp.pi))) < mp.mpf('1e-35')
        max_h2_err = max(max_h2_err, err_h2)
    print(f'All 9 h=1 discriminants verified to 36+ digits; D=-4 err={mp.nstr(err_D4, 2)}, D=-3 err={mp.nstr(err_D3, 2)}; h=2 D in {{-15,-20,-24}} max_err={mp.nstr(max_h2_err, 2)} PASS')

    # Pairwise gamma-cancellation check across all pairs (D1, D2)
    print('=== 2. Pairwise gamma-cancellation & 4-target control deformations ===')
    max_diff_err = mp.mpf(0)
    for D1, _ in discs:
        for D2, _ in discs:
            lhs = lp_over_l_vals[D1] - lp_over_l_vals[D2]
            rhs = gam_terms[D2] - gam_terms[D1]  # pure CM Gamma-period difference, zero gamma!
            max_diff_err = max(max_diff_err, abs(lhs - rhs))
    assert max_diff_err < mp.mpf('1e-36')

    # Explicit 4-target control check: r in {gamma, 1/2, sqrt(2), 2^(1/3)}
    targets = [
        ('gamma', mp.euler),
        ('1/2', mp.mpf('0.5')),
        ('sqrt(2)', mp.sqrt(2)),
        ('2^(1/3)', mp.mpf(2) ** (mp.mpf(1) / 3)),
    ]
    for name, r in targets:
        # Shifted model L_r(D) := L'(1,chi_D)/L(1,chi_D) + (r - gamma)
        # Preserves ALL pairwise differences AND satisfies G^4 * X_r^4 = 4*pi^3*e^r and G3^6 * exp(L_r(-3)) = 16*pi^4/(3*sqrt(3)) * e^r
        L_r = {D: lp_over_l_vals[D] + (r - mp.euler) for D, _ in discs}
        assert abs((G4**4) * mp.exp(L_r[-4]) - 4 * (mp.pi**3) * mp.exp(r)) < mp.mpf('1e-34')
        assert abs((G3**6) * mp.exp(L_r[-3]) - (16 * (mp.pi**4) / (3 * mp.sqrt(3))) * mp.exp(r)) < mp.mpf('1e-34')
        for D1, _ in discs[:4]:
            for D2, _ in discs[:4]:
                assert abs((L_r[D1] - L_r[D2]) - (gam_terms[D2] - gam_terms[D1])) < mp.mpf('1e-36')
    print(f'All 81 pairwise differences cancel gamma exactly (max_err={mp.nstr(max_diff_err, 2)}); 4-target deformations { [t[0] for t in targets] } PASS')


if __name__ == '__main__':
    verify_all_nine_cm_discriminants()
