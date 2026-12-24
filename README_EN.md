> [中文](README.md) | English

# euler-gamma-research

Research notes, verification scripts, and finite computational certificates toward the irrationality of the Euler–Mascheroni constant $\gamma$.

**This project has NOT proved that $\gamma$ is irrational.** The central focus is identifying which arithmetic compatibility conditions genuinely constrain the archimedean constant and which still admit rational controls (such as $1/2$). All notes are research drafts and have not undergone peer review or complete formal verification.

> **Bilingual note:** The top-level repository documentation ([README_EN.md](README_EN.md), [RESEARCH_LOG_EN.md](RESEARCH_LOG_EN.md), [REPRODUCING_EN.md](REPRODUCING_EN.md)) and all Round 16–17 research papers ([research/en/gamma17.md](research/en/gamma17.md), [research/en/gamma16.md](research/en/gamma16.md), and 16A–17E) are provided in both English and Chinese. Historical working notes from Rounds 01–15 remain in Chinese (with English Open Math OS audit notes where applicable).

## Start Here

* [Research Log (English)](RESEARCH_LOG_EN.md) ([中文](RESEARCH_LOG.md)) records the problems, methods, counterexamples, and pivots across Rounds 1 through 17.
* [Round 17 Overview (English)](research/en/gamma17.md) ([中文](research/gamma17.md)) presents the confluent hypergeometric prime-cancellation benchmark, exact Sondow logarithmic decomposition, the non-triangularizable 3D rank-1 reset theorem, and the irregular-singularity Gevrey obstruction.
* [Round 16 Overview (English)](research/en/gamma16.md) ([中文](research/gamma16.md)) presents the positive-Binet-kernel barrier, arbitrary-dimensional hidden-state and singular projective recurrence obstructions, the Saff–Varga potential-theoretic speed limit, and an explicit degree-8 acceleration kernel.
* [Round 15 Overview](research/gamma15.md) covers continuous square-node perturbations, singular low-dimensional recurrence obstructions, and denominator reduction via a precomputed binary dictionary.
* [Round 14 Overview](research/gamma14.md) covers invertible recurrence limitations, exact local minimal denominators, linear-length consecutive high-coefficient segments, and fixed-kernel acceleration.
* [Round 13 Overview](research/gamma13.md) covers all-order derivative approximations on a fixed two-prime support, exact 2-adic denominators, and consecutive-layer height lower bounds.
* [Round 12 Overview](research/gamma12.md) introduces signed logarithmic differences and finite rational-exclusion certificates.
* [Reproducing Guide (English)](REPRODUCING_EN.md) ([中文](REPRODUCING.md)) explains the Python environment, replay scripts, certificates, and verification scope.
* [Baseline Model from Round 11](research/short11.md) defines the common logarithmic table and notation used throughout.

## Round 17 Results

* **[Confluent Hypergeometric Benchmark & Prime-Cancellation Spectrum (17A)](research/en/confluent17.md)** ([中文](research/confluent17.md)) compiles a unified scoreboard of major log-free $\gamma$ approximation families and proves exact integrality $B_n^{(b)}-(b+1)H_nA_n^{(b)}\in\mathbb Z$, Lucas periodicity $A_n^{(b)}\equiv A_{n\bmod\ell}^{(b)}\pmod\ell$, and coprimality $\gcd(A_n^{(b)},n)=\gcd(g_A^{(b)}(n),n)=1$ for all $b\ge1$ in the generalized Aptekarev–Hessami Pilehrood family $F_n^{(b)}$; exact arithmetic through $n=80$ confirms virtually zero prime cancellation dividing $A_n^{(b)}$.
* **[Exact Sondow Log Decomposition & Tightened Positive-Kernel Window (17B)](research/en/sondow17.md)** ([中文](research/sondow17.md)) establishes the exact logarithmic formula for polynomial-weighted Sondow double integrals and corrects 16D's loose wording (the classical kernel $x(1-x)y(1-y)$ equals $2\gamma-\frac52+2\log2$ and is **not** log-free), determines the exact log-free subspace dimension $N^2+2N-\pi(N)$ and a Cauchy–Schwarz lower bound, rigorously tightens 16A's unconditional positive-Binet-kernel divergence threshold to $\delta_0=0.015$ via a 70-subinterval Arb ball-arithmetic certificate, and proves smooth-support prime constraints force only $O_u(N/\log N)=o(N)$ zero entries.
* **[Non-Triangularizable 3D Rank-1 Reset Theorem (17C)](research/en/rank17.md)** ([中文](research/rank17.md)) removes the triangularizability hypothesis of 16B in dimension $d=3$: working over the unramified completion $K_{\mathfrak p}/\mathbb Q_p$ and $\mathbb P^1(\mathbb F_q)$, whenever $D=\det\overline T\not\equiv0$ and $r_p(a)=0$, every block of length $2p$ gains at least $+1$ valuation, yielding the universal drift $\liminf v_p(z_n)/n\ge\frac{1}{2p}$ (matching 16B's cyclic-shift constant $1/2$ asymptotically), $\log H_n/n\to+\infty$, and $\liminf\log H_n/(n\log n)\ge\frac{1}{2D_F(2+\beta)}$ under uniform local precision.
* **[Irregular Singularity & Arithmetic Gevrey Boundary (17D)](research/en/stokes17.md)** ([中文](research/stokes17.md)) verifies Rivoal's theorem (at least one of $\gamma,\delta=eE_1(1)$ is transcendental) via a self-contained linear-independence proof and localizes the arithmetic Gevrey-1 / relation-lifting gap for the Euler exponential motive. See [Audit 17E](research/en/audit17.md) for the full review record.

## Round 16 Results

* **[Positive Binet Kernels & Log-Free Lattice (16A)](research/en/binet16.md)** ([中文](research/binet16.md)) determines the exact rank $N-\pi(N)$ of the log-free harmonic lattice $\Lambda_N$ and isolates the exact pigeonhole nonvanishing gap. Using Lukács decomposition and Legendre–Chebyshev estimates, it proves unconditionally that any nonzero integer vector $c\in\mathbb Z^N$ with nonnegative Binet kernel $K(t^2)\ge0$ and any nonzero entry $c_j\ne0$ at $j\le0.008N$ satisfies $L_N I(c)\to+\infty$ (with a subexponential lower bound when $j=o(N)$). It also proves pre-peak nonvanishing of $T_k(n)$ for the unshifted Round 15 node ($u=0$) and shows that higher-power log-free nodes $a\ge3$ are strictly worse than square nodes.
* **[Hidden-State & High-Dimensional Singular Recurrences (16B)](research/en/hidden16.md)** ([中文](research/hidden16.md)) combines Round 14's consecutive high segments, a fixed Vandermonde inversion, and the Gelfond–Schneider theorem for $\log2/\log3$ to rule out **arbitrary-dimensional** constant-coefficient hidden-state linear recurrences (allowing singular matrices, Jordan blocks, multiple dominant eigenvalues, and arbitrary projective rescaling), while exhibiting a 4-dimensional variable-coefficient continued-fraction counterexample at the boundary. On the $p$-adic side, it extends Round 15's $M_2(\mathbb Q(X))$ obstruction to $M_d(\mathbb Q(X))$ via a fixed finite Galois field $K/\mathbb Q$ and the Frobenius–Smith condition $r_p(\det\overline T)>r_p(a)$, while disproving any universal $1/(p-1)$ drift lower bound for $d\ge3$ using explicit cyclic-shift matrices achieving exact rate $1/(k(p-1))$.
* **[Potential-Theoretic Speed Limit & Degree-8 Acceleration Kernel (16C)](research/en/kernel16.md)** ([中文](research/kernel16.md)) gives a self-contained subharmonic maximum-principle proof of the exact Saff–Varga speed limit $r_*(1/2;\zeta_3)\approx0.2303114919$ for all polynomial kernels vanishing to order $\ge N/2$ at $t=1$, together with $\mathbb Z[1/q][t]$ density achievability. It constructs an explicit degree-8 pair $V_2(t)=-t^3(1-t)^5/32$ and $V_3(t)=t^2(1-t)^4(8t^2-t-1)/81$ with base $0.341565<1/(1+\sqrt3)$, preserving all finite-place congruences while beating Round 14's real error by 9 decimal digits at 576 rows ($1.53\times10^{-136}$ vs. $1.36\times10^{-127}$) and 13.4 digits at 864 rows ($8.27\times10^{-204}$).
* **[Transcendence Gap, Inter-Layer Collapse & Shift Boundaries (16D)](research/en/bridge16.md)** ([中文](research/bridge16.md)) quantifies the gap between Round 15's singly-exponential error and available Baker–Waldschmidt/Mahler lower bounds, proves that small-error integer-coefficient logarithm elimination across pure log tables unconditionally collapses to $Q=0$ (even without assuming $\gamma\in\mathbb Q$), and clarifies why rejecting all shifts $\delta\ne0$ imposes no constraint on $\gamma\notin\mathbb Q$. See [Audit 16E](research/en/audit16.md) for the full review record.

## Round 15 Results

[Continuous Square Nodes](research/grid15.md) removes the isolated node of 14E, derives the exact saddle-point leading term, proves that all but an $O(n^{-1/2})$ fraction of tiny dyadic perturbations retain reduced denominator logarithm $n^2+o(n^2)$, and exhibits finite cancellation counterexamples at $u=0$ ($n=8$, $p=37,41$).

[Three-Coordinate Singular Recurrence Obstruction](research/projective15.md) uses consecutive high segments and the transcendence of $\log2/\log3$ to rule out first-order rational projective recurrences even with singular layers. [Two-by-Two Almost-All-Primes Cost](research/rank15.md) proves that non-eventually-constant projective orbits converging exponentially at primes with $\sum\frac{\log p}{p-1}=\infty$ have superexponential height, and $\ge\frac{1}{2(2+\beta)}n\log n$ log-height under uniform local precision.

[Precomputed Binary Dictionary](research/dict15.md) converts the fixed kernel of 14F into a jointly primitive integer table with $0<|A\gamma-L|\to0$ without reading $\gamma$ or the total real residual; however, $L$ still contains ordinary real logarithms. See [15E](research/audit15.md) for the audit record.

## Round 14 Results

[Exact Local Denominators](research/minimal14.md) decomposes raw derivative congruences into independent falling-factorial coordinates, giving the exact 2-adic minimal denominator exponent $a+v_2(a!)$ with $a=\min(r,m-1)$; even at simultaneous minimal denominators across all finite places, the real first-order target $1/2$ remains admissible. [Continuous Height Theorem](research/det14.md) strengthens the $\limsup$ lower bound to linear-length consecutive segments.

[Fixed Cyclotomic Sources](research/source14.md) proves finite-order identification at a single good prime, and [Invertible Recurrences](research/return14.md) shows when $p$-adic recurrence return forces constant rational slopes. [Fixed-Kernel Recurrence](research/kernel14.md) accelerates archimedean convergence via $K(t)=t(1-t)^2$, while [Square-Node Integer Forms](research/integer14.md) eliminates all logarithms at the cost of quadratic log-denominators.

## Round 13 & Round 12 Highlights

* [Simultaneous Two-Prime Approximation](research/raw13.md) controls the first $N$ raw derivatives for both $\gamma$ and $1/2$ while preserving all finite-place congruences. [2-Adic Denominator Theorem](research/dyadic13.md) and [Three-Layer Determinant Bound](research/det13.md) establish exact even-order local costs and exponential height lower bounds.
* [Exact Denominator Support](research/support12.md) achieves $0<|A\gamma-L|\to0$ with exact minimal denominator $|A|$ for $L=\sum_\ell C_\ell\log\ell$, while [Translation Control](research/translate12.md) and [Fixed Two-Log Control](research/fixed12.md) construct rational controls.
* Independent [Finite Certificates](research/certificates12.md) establish
$$
\left|\gamma-\frac{a}{d}\right|>10^{-4005}\qquad(a\in\mathbb Z,\ 1\le d\le 10^{2000}),
$$
which is strictly a finite exclusion and cannot be extrapolated to arbitrary denominators.

## Repository Notes

The `research/` directory preserves relative file paths so existing verification scripts import cleanly. No third-party full-text papers, private platform sessions, API keys, or local environments are stored in this repository. Parallel mathematical exploration and independent adversarial audits used Open Math OS alongside local independent verification; see [RESEARCH_LOG_EN.md](RESEARCH_LOG_EN.md) for exact attribution.
