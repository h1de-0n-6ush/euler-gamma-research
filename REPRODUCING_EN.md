> [中文](REPRODUCING.md) | English

# Reproducing Guide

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

## Verification Details

All 41 replay entries across Rounds 1 through 18 pass (`run_checks.py` internally runs multiple subtests). In the `jets`, `rigidity`, `grid`, `barriers`, `confluent`, and `irregular` groups (plus five scripts in `signed`), stdout is compared line-by-line against the corresponding saved `.txt` certificate. Different library versions may affect printed ball-interval endpoints; if a formatting difference occurs, verify interval inclusion and library versions.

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

Passing finite tests certifies only the checked finite instances and does not constitute an asymptotic or formal proof. Early Lean snippets in the repository were not replayed in Rounds 12–18 and do not constitute a formal proof of irrationality or transcendence. When running individual scripts directly, change into `research/` first, and avoid running Round 10's `generate` mode during routine checks (it overwrites saved certificates).
