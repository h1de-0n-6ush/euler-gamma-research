# gamma10a summary — digamma relations with nonzero total coefficient

Swarm `audit` (8 members, 12 min, deepseek/deepseek-v4.1-flash). Two reports were accepted; no nonzero-total-coefficient relation was found. The main outcome is an exact reformulation of the target and sharp unconditional restrictions.

## 1. Fixed denominator: exact reformulation (unconditional)

Fix \(q\ge 2\), \(\zeta=\zeta_q=e^{2\pi i/q}\), and take principal logarithms
\[
L_b=\log(1-\zeta^b)\qquad (1\le b\le q-1),\qquad
V_q=\operatorname{span}_{\overline{\mathbb Q}}\{L_1,\ldots,L_{q-1}\}.
\]
Including \(a=q\) (so \(\psi(1)=-\gamma\)) and extracting the coefficients by discrete Fourier transform gives, from the Gauss–Diamond formula,
\[
\sum_{a=1}^q c_a\psi(a/q)=-S\gamma-S\log q+\sum_{b=1}^{q-1}C_bL_b,
\quad S=\sum_{a=1}^q c_a,\quad
C_b=\sum_{a=1}^q c_a\zeta^{-ab}.
\]
Also \(\sum_{b=1}^{q-1}L_b=\log q\) (the principal arguments cancel). Hence:

**Theorem 1 (equivalence; checked in `conditional_schanuel_gamma_m8.md`).**
There exist \(c_a\in\overline{\mathbb Q}\), not all zero, with
\[
\sum_{a=1}^q c_a\psi(a/q)=0\qquad\text{and}\qquad S=\sum_{a=1}^q c_a\ne0
\tag{R_q}
\]
if and only if \(\gamma\in V_q\).

Indeed, under (R_q), divide by \(S\) and use \(\sum L_b=\log q\). Conversely, if
\(\gamma=\sum_{b=1}^{q-1}\beta_bL_b\), put \(S=1\), \(C_b=\beta_b+1\), and
\[
c_a=\frac1q\left(1+\sum_{b=1}^{q-1}(\beta_b+1)\zeta^{ab}\right)\in\mathbb Q(\zeta_q).
\]
Then \(\sum c_a=1\) and \(\sum c_a\psi(a/q)=0\). This is a complete parametrization of all possible nonzero-sum relations.

Concrete cases (all open):
- \(q=2\): \(V_2=\overline{\mathbb Q}\log2\), so (R_2) iff \(\gamma/\log2\in\overline{\mathbb Q}\).
- \(q=3\): \(V_3=\overline{\mathbb Q}\log3+\overline{\mathbb Q}\pi\).
- \(q=4\): \(V_4=\overline{\mathbb Q}\log2+\overline{\mathbb Q}\pi\).
- \(q=5\): \(\dim_{\overline{\mathbb Q}}V_5=3\) (two independent real cyclotomic logarithms and \(i\pi\)).

## 2. Strength and sharp restriction

**Corollary 2 (Baker).** Any relation (R_q) implies that \(\gamma\) is transcendental. For a nonzero element of \(V_q\) is a nonzero \(\overline{\mathbb Q}\)-linear form in logarithms of algebraic numbers, hence transcendental by Baker's theorem, while \(\gamma\ne0\).

Consequently:
- proving a relation (R_q) would prove transcendence of \(\gamma\), far beyond the open irrationality of \(\gamma\);
- if \(\gamma\) were algebraic (in particular rational), (R_q) would be impossible for every \(q\);
- proving \(\gamma\notin V_q\) does not by itself prove transcendence (or irrationality) of \(\gamma\), since algebraic \(\gamma\) also lies outside \(V_q\).

This is the sharp unconditional restriction obtained in this run.

## 3. The sum-zero sector

If \(S=0\), then
\[
\sum_a c_a\psi(a/q)=0
\iff
\sum_{b=1}^{q-1}C_bL_b=0,\qquad C_b=\sum_a c_a\zeta^{-ab}.
\]
By Baker's homogeneous theorem, these relations are exactly the \(\overline{\mathbb Q}\)-span of the rational multiplicative/branch relations among the numbers \(1-\zeta^b\). Thus all reflection, distribution and cyclotomic-unit identities live here, and none has \(S\ne0\). Prior `transfer09.md` already proves the real-to-\(p\)-adic comparison on this sum-zero sector, with an equivalence for symmetric coefficients. No new nonzero-sum relation arises from this sector.

## 4. Deformation model (unconditional, separate from the original problem)

`qdigamma_model_m1.md` proves that for every fixed \(n\ge2\), the functions
\[
Q\mapsto \psi_Q(a/n),\qquad a=1,\ldots,n,\quad 0<Q<1,
\]
are linearly independent over \(\mathbb C\). The proof is a rigorous \(Q=e^{-t}\to0\) asymptotic separation. Hence there is no constant-coefficient relation in this fixed-base deformation, and any relation at \(Q=1\) would be a genuinely special-value phenomenon. The limit \(Q\to1\) does not lift relations backwards, so this does not exclude (R_q) at \(Q=1\).

## 5. Conditional / conjectural status

From `conditional_schanuel_gamma_m8.md`:
- Schanuel's conjecture does not decide (R_q). It is compatible with both \(\gamma\in V_q\) and \(\gamma\notin V_q\).
- Conditional on Schanuel, if \(\gamma=\sum\beta_i\lambda_i\) in a \(\mathbb Q\)-basis \(\lambda_i\) of the logarithms:
  - if all \(\beta_i\in\mathbb Q\), then \(e^{N\gamma}\in\overline{\mathbb Q}^\times\) for some \(N\), and \(\gamma\) is transcendental;
  - otherwise \(\gamma,\lambda_i\) are \(\mathbb Q\)-linearly independent and
    \(\operatorname{trdeg}_{\mathbb Q}\mathbb Q(\gamma,\lambda_i,e^\gamma)=d+1\), so \(e^\gamma\) is transcendental over \(\overline{\mathbb Q}(\lambda_i)\).
- The nonmembership statement \(\gamma\notin V_q\) is open for every \(q\ge2\). It is not a consequence of Schanuel in its standard form.
- Kontsevich–Zagier's expectation \(\gamma\notin\mathcal P\) (periods) would imply \(\gamma\notin V_q\) for all \(q\), since all logarithms of algebraic numbers are periods and \(\mathcal P\) is a \(\overline{\mathbb Q}\)-algebra.

## 6. Not completed / gaps

No member submitted a proof of (R_q), a proof of \(\gamma\notin V_q\), a certified numerical exclusion table, a character/class-number relation lattice, an unrestricted real-vs-\(p\)-adic kernel comparison, an irrational-algebraic-argument analysis, or a completed second-order Stieltjes analysis. `second_order_obstruction_m6.md` is only a work-in-progress definition note and is not used here. The exact remaining gap is the arithmetic membership question \(\gamma\in V_q\) (or its negation); Baker, Schanuel-type conjectures, and period expectations do not settle it.

## Files

- `gamma10a/conditional_schanuel_gamma_m8.md` — accepted: DFT equivalence, concrete low-\(q\) cases, conditional Schanuel analysis.
- `gamma10a/qdigamma_model_m1.md` — accepted: fixed-base \(q\)-digamma linear-independence theorem.
- `gamma10a/second_order_obstruction_m6.md` — unsubmitted partial note; no verified conclusion.
