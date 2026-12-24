> [中文](../confluent17.md) | English

# 17A: Arithmetic Prime-Cancellation Spectra of Confluent Log-Free Forms and Unified Benchmark

Executing our strategic pivot toward equal-scale log-free linear forms and systematic prime cancellation, this note first compiles a unified benchmark table of major log-free (and minimally coupled) rational approximation families for $\gamma$, then proves unified integrality, Lucas periodicity, and $n$-coprimality for the generalized Aptekarev–Hessami Pilehrood confluent hypergeometric family $F_n^{(b)}$ ($\forall b\ge1$), and explains why confluent derivatives resist standard Zudilin floor cancellation.

## 1. Unified Benchmark of Log-Free & Minimally Coupled Families

Here $D_n=\operatorname{lcm}(1,\ldots,n)\sim e^n$ and $b_n$ denotes the exact reduced denominator:

| Family | Form Structure | Archimedean Error $|p_n/q_n-\gamma|$ | Raw / Reduced Denominator $\log b_n$ | Core Obstruction |
|---|---|---|---|---|
| 14E Separated square nodes | $A_n\gamma-B_n$ (log-free) | $\exp(-\Theta(n))$ | $(3+o(1))n^2\le\log b_n\le(4+o(1))n^2$ | Quadratic log-den vs. linear decay |
| 15A Continuous square shifts | $A_n\gamma-B_n$ (log-free) | $4\sqrt\pi\,s_0 n^{-1/2}e^{-cn}$ ($c\approx3.054$) | $n^2+o(n^2)$ a.e.; $u=0$ has $\limsup\ge2n$ | Almost-everywhere quadratic divergence |
| 16A Higher-power nodes ($a\ge3$) | $A_n^{(a)}\gamma-B_n^{(a)}$ | $\exp(-(a-1)n\log n+O_a(n))$ | $\limsup\log b_n/n^{a-1}\ge a$ | $n^{a-1}\gg n\log n$, strictly worse |
| Aptekarev / Hessami Pilehrood ($b=2$) | $b_n\gamma-a_n$ (log-free) | $2\pi e^{-2\sqrt{2n}}(1+O(n^{-1/2}))$ | $n\log n+O(n)$ (negligible $g_A$) | Factorial den vs. subexponential error |
| Generalized confluent ($b=3,4$) | $b_n^{(b)}\gamma-a_n^{(b)}$ (log-free) | Observed $\exp(-c_b n^{(b-1)/b})$ | $n\log n+O_b(n)$ ($g_A\in\{1,7\}$ at $n=80$) | Still factorial den vs. subexponential error |
| Classical Sondow ($x^n(1-x)^ny^n(1-y)^n$) | Contains $\log m$ (**not** log-free) | Integral $\le(1/4)^{2n}$ | Log-free subspace imposes $\pi(N)$ eqs ([17B](sondow17.md)) | Classical kernel retains prime logs |

**Structural Mechanism:** Convergence of a balanced rational series $\sum_{k\ge1}R(k)$ forces its simple-pole residues to sum to zero, cancelling $\gamma$ alongside $\log K$. Known analytic ways to preserve $\gamma$ without $\log m$ fall into two regimes: confluent Laplace/hypergeometric derivatives with exponential decay $e^{-t}$ (creating the irregular-singularity mismatch between factorial denominators and subexponential errors) or explicit discrete log-elimination subspaces (16A and 17B).

## 2. Unified Integrality, Lucas Periodicity, and $n$-Coprimality for $F_n^{(b)}$

For any integers $b\ge1$ and $n\ge0$, set
$$
F_n^{(b)}(s)=\sum_{k=0}^n\frac{(n!)^b\,\Gamma(n+k+1+s)}{\Gamma(k+1+s)^b\,\Gamma(n-k+1-s)^b}.
$$
Using $\psi(m+1)=H_m-\gamma$, logarithmic differentiation at $s=0$ yields
$$
(H_{n+k}-\gamma)-b(H_k-\gamma)+b(H_{n-k}-\gamma)=(H_{n+k}+bH_{n-k}-bH_k)-\gamma,
$$
so identically (**zero logarithms**) $F_n^{(b)\prime}(0)=p_n^{(b)}-q_n^{(b)}\gamma$, where
$$
q_n^{(b)}=\sum_{k=0}^n\binom nk^b(n+k)!,\qquad
p_n^{(b)}=\sum_{k=0}^n\binom nk^b(n+k)!\bigl(H_{n+k}+bH_{n-k}-bH_k\bigr).
$$
Setting $b=2$ recovers the [Aptekarev–Hessami Pilehrood sequence](../aptekarev_gap.md).

**Theorem 1.** Put $A_n^{(b)}:=q_n^{(b)}/n!=\sum_{k=0}^n k!\binom nk^b\binom{n+k}k$, $B_n^{(b)}:=p_n^{(b)}/n!$, and $C_n^{(b)}:=D_n B_n^{(b)}$ ($D_n=\operatorname{lcm}(1,\ldots,n)$). For all $b\ge1$ and $n\ge0$:

1. $A_n^{(b)}\in\mathbb Z$ and $B_n^{(b)}-(b+1)H_n A_n^{(b)}\in\mathbb Z$; hence $C_n^{(b)}\in\mathbb Z$ and
$$
b_n^{(b)}:=\operatorname{den}\!\left(\frac{p_n^{(b)}}{q_n^{(b)}}\right)
=\frac{D_n A_n^{(b)}}{\phi_n^{(b)}},\qquad
\phi_n^{(b)}:=\gcd\!\bigl(D_n A_n^{(b)},\,C_n^{(b)}\bigr).
$$
2. For every prime $\ell$ and $n=\ell m+r$ ($0\le r<\ell$), $A_n^{(b)}\equiv A_r^{(b)}\pmod\ell$.
3. Letting $g_A^{(b)}(n):=\gcd\!\bigl(A_n^{(b)},\,C_n^{(b)}\bigr)$ denote the factor actually cancelling from $A_n^{(b)}$, for all $n\ge1$,
$$
\boxed{\gcd\!\bigl(A_n^{(b)},\,n\bigr)=1,\qquad \gcd\!\bigl(g_A^{(b)}(n),\,n\bigr)=1.}
$$
Thus no systematic prime-cancellation factor supported on prime divisors of $n$ can divide $A_n^{(b)}$ (this does not by itself exclude cancellation at primes $\ell\nmid n$).

**Proof.** Rewrite $H_{n+k}+bH_{n-k}-bH_k-(b+1)H_n=(H_{n+k}-H_n)+b(H_{n-k}-H_n)-bH_k$. For each $0\le k\le n$, every denominator in $H_{n+k}-H_n$ divides $(n+k)!/n!=k!\binom{n+k}k$, every denominator in $H_{n-k}-H_n$ divides $n!/(n-k)!=k!\binom nk$, and every denominator in $H_k$ divides $k!$, proving (1). Modulo $\ell$, all terms with $k\ge\ell$ vanish via $k!$, while for $0\le k<\ell$ Lucas's theorem gives $\binom{m\ell+r}k\equiv\binom rk$ and $\binom{m\ell+r+k}k\equiv\binom{r+k}k\pmod\ell$, proving (2). When $\ell\mid n$ ($r=0$), $A_n^{(b)}\equiv A_0^{(b)}=1\pmod\ell$, yielding (3). $\square$

**Remark ($\phi_n$ vs. $g_A$).** One must not conflate $\phi_n^{(b)}=\gcd(D_n A_n^{(b)},C_n^{(b)})$ with $g_A^{(b)}(n)=\gcd(A_n^{(b)},C_n^{(b)})$: when a prime $\ell\mid n$ cancels from the denominator of $H_n$ itself (e.g., $n=20,\ell=5$ where $v_5(H_{20})\ge0$), $\ell$ can divide $\gcd(D_n,C_n)\mid\phi_n$ without dividing $A_n^{(b)}$. Such cancellation at most reduces $D_n\sim e^n$, never touching the factorial scale $\log A_n^{(b)}\ge n\log n+O_b(n)$ (and $\log q_n^{(b)}\sim2n\log n$).

## 3. Measured Cancellation Spectra & Resistance to Zudilin Symmetries

[confluent17.py](../confluent17.py) and [confluent17.txt](../confluent17.txt) verify exact values for $b=2,3,4$ through $n=80$ alongside 1,047 Lucas congruences:

| $b$ | $\log|p_n/q_n-\gamma|$ at $n=80$ | $\log A_n^{(b)}$ | $\log D_n$ | $\log\phi_n^{(b)}$ | $\log g_A^{(b)}(n)$ |
|---:|---:|---:|---:|---:|---:|
| 2 | $-23.620$ ($\sim-2\sqrt{2n}$) | $391.97$ | $79.46$ | $4.60$ | $0.00$ ($g_A=1$) |
| 3 | $-59.111$ ($\approx-3.18n^{2/3}$) | $418.11$ | $79.46$ | $4.88$ | $0.00$ ($g_A=1$) |
| 4 | $-67.618$ ($\approx-2.53n^{3/4}$) | $454.67$ | $79.46$ | $7.05$ | $1.95$ ($g_A=7$) |

In balanced hypergeometric proofs (Apéry, Rhin–Viola, Zudilin), permutation-group symmetries turn factorial valuations into nonnegative floor-function sums. By contrast, differentiating at $s=0$ breaks single-parameter invariance and introduces harmonic poles $v_p(H_m)\ge-\lfloor\log_p m\rfloor$ whose clearing consumes $D_n$ without creating shared divisors; forcing $\Phi_n\mid\gcd(A_n,D_n B_n)$ requires a symmetry preserving the derivative direction and lifting congruences simultaneously to the differentiated numerator—and even exponential $\log g_A=O(n)$ still falls short of factorial $A_n$.
