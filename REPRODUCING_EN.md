> [中文](REPRODUCING.md) | English

# Reproducing Guide

[Round 42](research/en/gamma42.md) — Run `python research/check42.py` with SymPy and assertions enabled. Compare the [snapshot](research/check42.txt).

[Round 41](research/en/gamma41.md) — Run `python research/check41.py` with SymPy and assertions enabled. Compare with [output](research/check41.txt).

[Round 38](research/en/gamma38.md) · [中文](research/gamma38.md) — Run `python research/check38.py` (Python 3.11+, standard library). 288 mixed and 432 single-column tests, 15 content checks. Finite evidence only.

Archived checks were verified on Windows with CPython 3.14.4, SymPy 1.14.0, mpmath 1.3.0, and python-flint 0.9.0. Create a fresh virtual environment on a Python version with prebuilt `python-flint` wheels. Once dependencies are installed, verification requires **no network access, platform account, or API key**.

```sh
python -m pip install -r requirements.txt
python replay.py
```

`replay.py` copies `research/` into a temporary directory and exits on the first failure. Scripts rely on `assert`, so do **not** run Python with `-O` / `PYTHONOPTIMIZE`. Individual groups can be replayed separately:

| Command | Scope | Entries |
|---|---|---:|
| `python replay.py early` | Recurrences, Smith reduction, local constants, interpolation, and power sums | 8 |
| `python replay.py tables` | Round 10 logarithmic tables, certificates, and lattice transforms | 6 |
| `python replay.py bounds` | Round 11 common tables, effective bounds, and finite denominator exclusion | 4 |
| `python replay.py signed` | Round 12 signed differences, translations, exact denominators, dual certificates, and fixed logs | 6 |
| `python replay.py jets` | Round 13 local inversion, simultaneous approximations, 2-adic optimality, and determinants | 5 |
| `python replay.py rigidity` | Round 14 minimal denominators, Iwasawa carries, fixed kernels, and square-node integer forms | 4 |
| `python replay.py grid` | Round 15 continuous square-node perturbations and precomputed binary-dictionary tables | 2 |
| `python replay.py barriers` | Round 16 positive Binet kernels, cyclic-shift drift, Saff–Varga limit, and degree-8 kernel | 2 |
| `python replay.py confluent` | Round 17 confluent prime spectra, exact Sondow decomposition, Arb threshold certificate, and 3D reset | 2 |
| `python replay.py irregular` | Round 18 $\operatorname{Sym}^d$ Dwork Smith invariants, pure-integer multi-prime counterexamples, Stokes identity, and Hermite–Padé | 2 |
| `python replay.py connection` | Round 19 closed-form $p$-curvature, global $R=1/2$ all-primes non-holonomic counterexamples, and six blind-experiment quantitative certificates | 3 |
| `python replay.py bridges` | Round 20 multi-discriminant CM identities, prime-power/non-Mahler/Gevrey-1/non-integral $q$-Padé, and non-split Kummer motives / $C_{\mathcal P}=\log 2$ counterexample | 3 |
| `python replay.py lifting` | Rounds 21–35 relation lifting, branch growth, opposite windings, two-point BVP, Stirling factorial tower, pure-monomial Shidlovskii/Casorati determinants, prime bands, overlapping scales, divergence certificate, cross-place product formulas & rank, two-point joint Padé, universal base-$p$ digit congruences, and recurrence-based cross-place transfer | 15 |

## Verification Details

All 62 replay entries across Rounds 1 through 35 pass (`run_checks.py` internally runs multiple subtests). In the `jets`, `rigidity`, `grid`, `barriers`, `confluent`, `irregular`, `connection`, `lifting`, and `bridges` groups (plus five scripts in `signed`), stdout is compared line-by-line against the corresponding saved `.txt` certificate. Different library versions may affect printed ball-interval endpoints; if a formatting difference occurs, verify interval inclusion and library versions.

* **Round 12 (`signed`)**: [correct12.py](research/correct12.py) chooses integer rows before cross-checking against built-in $\gamma$; [translate12.py](research/translate12.py) checks target $1/2$; [support12.py](research/support12.py) verifies exact minimal common denominators by prime factorization; [farey12.py](research/farey12.py) and [independent12.py](research/independent12.py) generate and independently audit Farey rational bounds; [fixed12.py](research/fixed12.py) verifies two-log controls.
* **Round 13 (`jets`)**: Five scripts compared line-by-line against saved `.txt` outputs, verifying finite-place inversion, simultaneous approximations for $\gamma$ and $1/2$, exact 2-adic optimality, and three-layer determinant arithmetic.
* **Round 14 (`rigidity`)**: [minimal14.py](research/minimal14.py) checks 1,088 dyadic order/precision pairs, eight joint-denominator samples, and dual-target derivative intervals; [layers14.py](research/layers14.py) checks six Iwasawa cylinder-mass pairs and 120 three-layer combinations; [kernel14.py](research/kernel14.py) checks polynomial divisibility, local congruences (orders 0–6), and equal-row real intervals; [integer14.py](research/integer14.py) verifies rational interpolation, large prime survival, and finite error signs.
* **Round 15 (`grid`)**: [grid15.py](research/grid15.py) verifies exact perturbed denominators for $n\in\{6,9,12,16,21\}$, scans 18,268 upper-half pairs $(n,p)$ for $u=0$ up to $n=96$, and checks saddle normalization with Arb; [dict15.py](research/dict15.py) builds the target-free binary dictionary and verifies linear-input (to $N=576$) and longer-input (to $N=144$) primitive tables and local congruences (orders 0–5).
* **Round 16 (`barriers`)**:
  * [binet16.py](research/binet16.py) verifies exact log-free lattice ranks, refutes Group A's $P_M(z)=(1-Mz)^2$ counterexample (confirming $\Theta(M^2)$ growth), computes exact single-point Christoffel lower bounds at $j_0=N/2$, checks pre-peak nonvanishing of $T_k(n)$, verifies cubic-node denominators and errors, and confirms exact $1/(k(p-1))$ $p$-adic drift for $d=3,4$ cyclic-shift matrices.
  * [kernel16.py](research/kernel16.py) evaluates the exact Saff–Varga limits $r_*(1/2;\zeta_3)$ and $r_*(1/2;-1)$ via Arb, refutes the invalid $0.2495$ bound with a closed-form degree-62 Jacobi polynomial ($0.245472$), verifies exact order 0–5 local $p$-adic congruences of the degree-8 pair $(V_2,V_3)$ at $N=72,144$, and benchmarks archimedean acceleration against 14F up to $N=432$ (864 rows) at 1400-bit precision.
* **Round 17 (`confluent`)**:
  * [confluent17.py](research/confluent17.py) verifies exact integrality, coprimality $\gcd(A_n^{(b)},n)=\gcd(g_A^{(b)}(n),n)=1$, total cancellation $\phi_n$, and $A_n$-cancellation $g_A$ for $b=2,3,4$ through $n=80$, checks 1,047 Lucas congruences, and verifies the 3D non-triangularizable $2p$-block valuation gain at $p\in\{5,7,11,13\}$.
  * [sondow17.py](research/sondow17.py) verifies the exact Sondow logarithmic formula and the $+2\log2$ term at $n=1$ to 40 digits, checks 8 prime-independence basis polynomials and 12 diagonal identities, and certifies $\sup_{u\in[0.008,0.015]}\inf_{b>0}F_{\mathrm{red}}(u,b)\le0.99802<1$ via 70 Arb ball-arithmetic subintervals.
* **Round 18 (`irregular`)**:
  * [tensor18.py](research/tensor18.py) computes exact $p$-adic Smith normal forms directly in the original integral basis $(X^m Y^{d-m})$ for $2X-1$ across all 15 primes $2\le p\le 47$ and for five quadratic/cubic polynomials at non-Wilson ($w=1$) and Wilson ($w=2$) primes; symbolically verifies $\widehat M_\infty\operatorname{St}_\pi=C_{0\to\infty}(\gamma)M_0C_{0\to\infty}(\gamma)^{-1}$ and centralizer invariance for free $\gamma$, certifies $\gamma-\frac12>0.07721566$ via Arb, and checks both shifted-Legendre linear forms ($n\le 16$) and exact Type-I Hermite–Padé forms ($n\le 7$, all five consecutive $3\times 3$ determinants nonzero).
  * [gevrey18.py](research/gevrey18.py) verifies exact integrality, telescoping, 30-digit real quadrature, and simultaneous $q$-adic valuation bounds for $Z_S(t)$ at $S\in\{\{2,3\},\{3,5\},\{2,3,5\}\}$ (explicitly refuting $v_q\ge\lceil n/2\rceil$), checks single pure-integer-sequence $\operatorname{Sym}^d$ counterexamples for $1/2,\sqrt2,2^{1/3}$ over $S=\{3,5\}$ (including 28-digit direct Laplace quadrature), and verifies exact rational $(1-\partial_t)$ reduction with $g(0)=0$ and the pole-valuation convergence boundary.
* **Round 19 (`connection`)**:
  * [connection19.py](research/connection19.py) symbolically verifies constant-gauge conjugation $T_cA_0T_c^{-1}=A_c$, exact closed-form $p$-curvature for $p\in\{2,3,5,7,11,13\}$ and characteristic polynomial $\lambda^2(\lambda-1)$, Kurepa $1-2\delta_p\bmod p$ scan over all $25$ primes $p\le 97$ (zeros $\{3,7,17\}$), the non-additive rank-3 rational control $B(z)$, the common rational scalar ODE and recurrence, Bost's $D^p=1\ne 0$ failure, and Dwork's limiting idempotent.
  * [global19.py](research/global19.py) verifies exact $e^t$-defect decomposition (exact, rational $B_{1/2}$, algebraic $1/\sqrt{1+4t}$), sharp $B_{1/2}$ mod-8 congruence ($\delta_2\equiv 4\pmod 8$), Fredholm moment recurrence ($m\le 8$, 45 digits), the 7-dim $E$-function identity (48 digits), Arb ball-arithmetic certificate $\delta<3/5\implies\mu_1/\mu_2<2$, and $N=100$ zero-integral and target-$1/2$ all-primes unit non-holonomic constructions (all $25$ primes $p\le 97$ and $74$ composite-step period diagonalizations).
  * [blind19.py](research/blind19.py) independently certifies all six quantitative identities from the 10-direction clean-room blind experiment: non-numerical positivity moments and $N=1,\dots,6$ Laguerre–Hankel–Schur residuals, odd-$\zeta$ period $T$ (45 digits), CM Kronecker identity $G^4X^4=4\pi^3e^\gamma$ (50 digits, relative error $0.0$), Dwork first-jet $Q(a)=1-\frac a2\Gamma(a+1)$ and $p=2$ scaling, Barnes mixed-jet degeneracy $J_1,\dots,J_5$ and $J_{x+1}<0$, and both symbolic and 50-digit Clausen–Lambert verification of $D(e^{-\varepsilon})$.
* **Round 20 (`bridges`)**:
  * [cm20.py](research/cm20.py) verifies the universal CM master identity and Dedekind zeta regularization to 42 digits across all 9 $h=1$ and 3 $h=2$ ($D\in\{-15,-20,-24\}$) discriminants, all 81 pairwise $\gamma$-cancellations, and 4-target deformations.
  * [mahler20.py](research/mahler20.py) verifies divisor recurrences, prime-power twists $\mathcal E_{p^a}S$ & $\mathcal E_6S$ (40 digits), symbolic $\det A=\det\widetilde A=(1-1/k)^M$, radial $S(\zeta e^{-\varepsilon})$ and universal-cover $D(e^{-x})$ odd/even parity, exact $c_{2k}/d_{2k}$ & $k=7$ sign flip & Borel ratio, 4-target $q$-midpoint controls, and irreducible non-integral little-$q$-Legendre denominators $d^{(3n^2-n)/2}$ for $p\in\{3/2,4/3,5/4\}$.
  * [bridge20.py](research/bridge20.py) certifies to 42 digits all three non-split $\mathbb Q(z)$-defined irregular motives ($a=\frac12,\mu=4$ for $1/2$, plus the $a=1$ splitting check), symbolic $\psi_p^3=\psi_p^2\ne 0$ and positive-definite $\det H_r=1$, mod-$p<200$ scans and exact Laplace integrals for benchmark algebraic & Picard–Fuchs kernels, Master Theorem 20D.2 recurrences, and the $R\ge 1$ non-holonomic $C_{\mathcal P}=\log 2$ counterexample through $n=60$.

Passing finite tests certifies only the checked finite instances and does not constitute an asymptotic or formal proof. Early Lean snippets in the repository were not replayed in Rounds 12–20 and do not constitute a formal proof of irrationality or transcendence. When running individual scripts directly, change into `research/` first, and avoid running Round 10's `generate` mode during routine checks (it overwrites saved certificates).

Round 21 adds `python replay.py lifting` with line-by-line comparison against [lift21.txt](research/lift21.txt).

Round 22 adds [lift22.py](research/lift22.py) to `python replay.py lifting`, checked against [lift22.txt](research/lift22.txt).

Round 23 adds [check23.py](research/check23.py) to `python replay.py lifting`, compared to [check23.txt](research/check23.txt).

Round 24 adds [check24.py](research/check24.py) to `python replay.py lifting`, compared with [check24.txt](research/check24.txt).

Round 25 adds [check25.py](research/check25.py) to `python replay.py lifting`, compared line-by-line against [check25.txt](research/check25.txt) (verifying both repaired Round 24 errata, generalized two-point BVP reduction and monodromy, `24B` tail valuation, the coupled $(F_1,F_2)$ system and BCY multinomial denominators, Shidlovskii determinant non-degeneracy, mod-$p^2$ nonvanishing for $p\le500$, Track 25E irregular system and gauge shift, mixed $E/D$ Laguerre–Stieltjes saddle barrier, the two-origin Padé family, and the $\mathcal B(Y_1^2)$ log-degree interception), bringing the repository to 52 entries through Round 25.

Round 26 adds [check26.py](research/check26.py) to `python replay.py lifting`, compared line-by-line against [check26.txt](research/check26.txt) (verifying 26A's rank-2 $L_{\mathrm{mix}}$, exact order-3/2/4/5 operators and $4\times4$ determinant, refutation of `26A`'s $n=4,6$ divisibility step and $G_c$'s irregular Borel ODE, 26B's Stirling-tower ODE/Borel chain, $F_3$ $\operatorname{Li}_2(-s)$ correction, 42-digit $e\Gamma(-u,1)$ identity, Kolchin–Ostrowski triangular bridge, Kummer multinomial denominators, pure-monomial Shidlovskii determinants for $M=3\ (n\le5)$ and $M=4\ (n\le3)$, exact height $H(\operatorname{Sym}^dD_m)=d$, $p\le300$ nonvanishing of $U_p(1),V_{p,2}$, plus 26D-1 digamma Borel/Binet and 26D-4 Morita $\gamma_5\equiv20\pmod{25}$ and CRT witnesses $A=65,30095$ (Wilson residues only at 3, see Round 27)), bringing the repository to **53** reproducible entries.

Round 27 adds [check27.py](research/check27.py) to `python replay.py lifting` — [check27.txt](research/check27.txt)

Round 27 also checks exact two-layer reductions at three primes, the extrapolation kernel through depth 9, and three Binet integrals against finite rational sums. The finite checks do not establish the asymptotics.

Round 28 adds [check28.py](research/check28.py) → [check28.txt](research/check28.txt) in the lifting group. The 55 entries include exact cleared residue checks and finite real diagnostics. Asymptotics require the proofs.

Round 29 adds [check29.py](research/check29.py) → [check29.txt](research/check29.txt) in the `lifting` group, bringing the repository to **56** reproducible entries: overlapping-scale dipoles & scaling counterexample, exact distinctness certificates for $C_3^{(3)}=163/180$, all-$k$ bounds, twin-band collisions & two-zero $\{9..26\}$ counterexample, the complete $\Phi_r>\Phi_{r+1}$ finite base ($3\le r\le14$) & corrected 3-base cascades, 19-prime 2D Gauss modular lattice & $M-1$ boundary, $T=8/3$ compatibility counterexample, minimal order-3 $\mathcal A_r$, Dirichlet factorization & symbolic ADE for $e^{e^z}/\sin z$, and Bernstein sign-definite floor & Beurling IVT controls. Asymptotics require the proofs.

Round 30 adds [check30.py](research/check30.py) → [check30.txt](research/check30.txt) in the `lifting` group, bringing the repository to **57** reproducible entries: Round 29 errata checks, primitive-form $\mathcal L$ scaling invariance/covolumes/$T_h$ three-term expansion, cross-base Binet $r=1,2$ own-prime valuations & cofactor heights, Mellin–Gamma dictionary/$(t-1)^m$/$L_n^2$/Van Assche–Wolfs $n=2$ mismatch & top-band invariance, Aptekarev's 22-term symbolic divergence certificate & double integral $I_n$ with unconditional $G_n^{(2)}/G_n^{(3,\mathrm{pair})}\mid D_{n+2}$ plus `GAP L`/Hessami–Pilehrood local counterexamples, arbitrary-depth Stirling-tower Theorem 30E-I (positive integral & $L_N^m$ clearing) and Theorem 30E-II (exact pure-monomial Casorati determinant & Vandermonde divisibility), fixed-$r$ symbolic Lagrange/Green identities, $G(p)=-1/2$ & odd-power asymptotics, and dyadic Bertrand primes & Delannoy–Legendre moments. Asymptotics require the proofs.

Round 31 [check31.py](research/check31.py) → [check31.txt](research/check31.txt) (`python replay.py lifting`). 58 replay entries. Finite checks only.

Round 32 adds [check32.py](research/check32.py) → [check32.txt](research/check32.txt) in `python replay.py lifting`, bringing the repository to **59** reproducible entries: balanced ($v\le 10$, including 35-digit check of Lemma 32A.2's positive integral and $(v!)^2$ divisibility) and unbalanced ($u+v=10$) 32A checks, 4-target controls, and $r=19/12$ sign flip; 32B attaining family and Smith saturation; 32C multi-point identity and $p$-adic disjointness; 32D zero counts, pointwise $B_N$ bound, and superlinear $N=\lfloor n^{5/4}\rfloor$; 32E universal base-$p$ digit congruence and exact iff criterion across all $2\le p\le n\le 120$ (with necessity counterexamples and equality witnesses); and 32F kernel sanity check. Asymptotic statements rely on the proofs in the reports.

Round 33 adds [check33.py](research/check33.py) → [check33.txt](research/check33.txt) in `python replay.py lifting`, bringing the repository to **60** reproducible entries: 33A finite sum, all-prime $(n!)^2\mathbb Z_p$ bridge, normalized digit law, and $(3,4)$ counterexample; 33D all-pair $(n!)^2\mid g_{n,m}$, period-4 parity $R_n\equiv\binom{n+1}{2}\pmod 2$, exact prime laws, Smith invariants, and unbalanced 32A primitive checks; 33B elimination identity, $3\times 3$ determinant triple nonvanishing, Casorati–integral identity, 2D positive sum, height ledger, $(4,0,2)$ residual counterexample, and 4-target controls; 33C all-order $m=0..4$ generating-function mirror, Double-$\Delta$, and Triple-$\Delta=(-1)^{N(m+1)}$30E-I checks; and 33E derangement–Newton series and 55-digit Borel sum. Asymptotic statements rely on the proofs in the reports.

Round 34 adds [check34.py](research/check34.py) → [check34.txt](research/check34.txt) to the lifting group. All 61 entries passed. These finite checks cover projected minors, adjacent gcd, six-row divisibility, residues, the recurrence, its removable pole and prime bands.

Round 35 adds [check35.py](research/check35.py) → [check35.txt](research/check35.txt) to the lifting group. The 62 entries include finite tests of exterior recurrences, local content, spacing, asymmetric transfers, the modified kernel and mixed divisors.
