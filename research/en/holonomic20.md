> **Round 21 correction.** The blanket gauge invariance claim in §3 is withdrawn. The product gives reciprocal Gamma and twisting can change Fourier coefficients. The dichotomy survives independently. See [21A](gamma21.md) for the single-pole repair.

> [中文](../holonomic20.md) | English

# 20D: Zero-or-Infinite Dichotomy for Holonomic Integer $G$-Functions and Strict Clean-Room Exploration

This paper covers Round 20 Track 4 (20D, **strictly isolated from 20A/20B/20C and all Rounds 1–19 constructions**), comprising two independent components:
- **20D-1 (Holonomic integer $G$-functions & Gevrey-1 primitives, independently proved by Mistral 5 Flash):** delivers Round 20's sharpest unconditional global arithmetic results—**Master Theorem 20D.2** (automatic global integrality of algebraic, Fuchsian, and $G$-function primitives) and **Theorem 20D.3** (**Zero-or-Infinite Dichotomy $C_{\mathcal P}(B)\in\{0,\infty\}$** for EVERY holonomic integer $G$-function), completely eliminating the $0<C_{\mathcal P}(B)<\infty$ regime; proves holonomicity is strictly indispensable via an explicit $R\ge 1$ non-holonomic counterexample with $C_{\mathcal P}(B)=\log 2$; and proves unconditionally that $C_{\mathcal P}(B)=+\infty$ for square-root algebraic, elliptic Picard–Fuchs, and K3 Picard–Fuchs kernels.
- **20D-2 (Strict clean-room exploration, Inkling 2 Small):** given ONLY $\gamma=-\Gamma'(1)$ and the ultimate goal, independently proved the Gauge Theorem ($\Gamma_t(z)=e^{(t-\gamma)z}\Gamma(z)$) and rediscovered the CM/Hecke transcription; our independent audit also intercepted and documented three concrete errors in its draft (most notably conflating $W_0=u_D$ with $\gamma$ in ML-CM).

**Core verdict: this paper does NOT prove irrationality or transcendence of $\gamma$ or $\delta$**, but it establishes an exception-free global $0/\infty$ arithmetic dichotomy across the entire class of holonomic integer $G$-functions and sharpens the open problem of [19B](global19.md) to a single cross-place lifting principle.

---

## 1. Master Theorem 20D.2 and the Zero-or-Infinite Dichotomy ($C_{\mathcal P}(B)\in\{0,\infty\}$)

Let $B(t)=\sum_{n\ge 0}b_n t^n\in\mathbb Z[[t]]$, $D=d/dt$, and let $g_0(t)=\sum_{n\ge 1}c_n t^n\in t\mathbb Q[[t]]$ be the unique formal solution of $(1-D)g_0=B,\ g_0(0)=0$, so $c_N=-A_N/N!$ with $A_N=\sum_{k=0}^{N-1}k!b_k$. For each prime $p$, set $\mathcal S_p(B):=\sum_{k\ge 0}k!b_k\in\mathbb Z_p$, $\mathcal P(B):=\{p:\mathcal S_p(B)\ne 0\}$, and
$$C_{\mathcal P}(B):=\sum_{p\in\mathcal P(B)}\frac{\log p}{p-1}\in[0,\infty].$$
The $p$-adic decomposition $g_0(t)+\mathcal S_p(B)e^t=\mathcal S_p(B)+g_p^{\mathrm{int}}(t)\in\mathbb Z_p[[t]]$ gives $\mathcal S_p(B)=0\iff g_0\in\mathbb Z_p[[t]]$ (note $\mathcal S_p(B)\equiv 0\pmod p$ does NOT detect $\mathcal S_p(B)=0$, e.g. $B=p$).

### Lemma 20D.1 (Unbounded Denominators of Rational Multiples of $e^t$) [PROVED THEOREM]

Let $\lambda(t)\in\mathbb Q(t)$ be nonzero and suppose $H(t)=\lambda(t)e^t$ is a formal power series. Then for **every prime $p$**, the $p$-adic valuations of the coefficients of $H(t)$ are unbounded below.

**Proof.** Write $\lambda=a/b$ with $a,b\in\mathbb Q[t]$, $b(0)\ne 0$, $a\not\equiv 0$. If $H$ had bounded-below $p$-adic valuations, so would $a(t)e^t=b(t)H(t)$. Writing $a(t)=\sum_{j=0}^d a_j t^j$, for $n\ge d$ we have $[t^n](a(t)e^t)=Q(n)/n!$ with nonzero $Q(X)=\sum_{j=0}^d a_j X(X-1)\cdots(X-j+1)\in\mathbb Q[X]$. Picking $m\in\mathbb Z\setminus\{0\}$ with $mQ\in\mathbb Z[X]$, for all large $n$ ($Q(n)\ne 0$) we get $v_p(Q(n))\le\log_p|mQ(n)|-v_p(m)=O(\log n)$, contradicting Legendre's formula $v_p(n!)=\frac{n}{p-1}+O(\log n)$. (The rationality assumption $\lambda\in\mathbb Q(t)$ is essential.) $\square$

### Master Theorem 20D.2 (Automatic Global Integrality of D-Finite / Algebraic / Fuchsian Primitives) [PROVED THEOREM]

Let $B\in\mathbb Z[[t]]$ be arbitrary and $(1-D)g_0=B$ with $g_0(0)=0$. Suppose $L(g_0)=0$ for some nonzero $L\in\mathbb Q[t,D]$ satisfying $L(e^t)=\lambda(t)e^t\ne 0$ (in particular, this holds automatically whenever $g_0$ is **algebraic of ANY degree**, **holonomic with regular singularities on $\mathbb P^1$**, or **ANY $G$-function**). Then
$$\mathcal S_p(B)=0\quad(\forall\text{ primes }p),\qquad g_0(t)\in t\mathbb Z[[t]],\qquad C_{\mathcal P}(B)=0.$$

**Proof.** For any prime $p$, set $S=\mathcal S_p(B)$ and $H=g_0+Se^t\in\mathbb Z_p[[t]]$. Because $L\in\mathbb Q[t,D]$ maps $\mathbb Z_p[[t]]$ into $p^{-M}\mathbb Z_p[[t]]$ for some fixed $M$, $L(H)=L(g_0)+SL(e^t)=S\lambda(t)e^t$ has bounded-below $p$-adic valuations. If $S\ne 0$, then $\lambda(t)e^t=S^{-1}L(H)$ contradicts Lemma 20D.1. Hence $\mathcal S_p(B)=0$ for every $p$, so $g_0\in t\mathbb Z[[t]]$.

When $g_0$ is algebraic over $\overline{\mathbb Q}(t)$, regular-singular holonomic, or a $G$-function, Galois descent from $g_0\in\mathbb Q[[t]]$ provides a minimal annihilator $L_{\min}\in\mathbb Q[t,D]$. By the **André–Chudnovsky–Katz (ACK) Regularity Theorem** (Fresán–Jossen arXiv:2012.11005 Thm. 1.8(3); Fischler–Rivoal arXiv:1103.6022 Thm. 3), $L_{\min}$ is a $G$-operator and hence has regular singularities everywhere on $\mathbb P^1$ (including $\infty$). Since $e^t$ is irregular at $\infty$, $L_{\min}(e^t)\ne 0$, and the theorem applies. $\square$

> **Sharpness:** If $L(e^t)=0$, $g_0=e^t-1$ ($B=-1,\ L=D^2-D$) has $\mathcal S_p(-1)=-1\ne 0$ for all $p$; also algebraicity of $B$ does NOT imply algebraicity of $g_0$.

### Theorem 20D.3 (Zero-or-Infinite Dichotomy & Non-Holonomic $C_{\mathcal P}=\log 2$ Boundary) [PROVED THEOREM]

1. **Zero-or-Infinite Dichotomy:** For **every** holonomic integer $G$-function $B\in\mathbb Z[[t]]$ (positive radius of convergence),
   $$C_{\mathcal P}(B)\in\{0,\ +\infty\}.$$
   The intermediate regime $0<C_{\mathcal P}(B)<\infty$ is **strictly impossible**.
   *Proof:* Let $D_N=\operatorname{lcm}\text{ of den}(c_1,\dots,c_N)$. Since $g_0$ is D-finite with $|c_N|\le C^N$ and $\liminf\frac{\log D_N}{N}\ge C_{\mathcal P}(B)\ge\frac{\log D_N}{N}$, we have $C_{\mathcal P}(B)<\infty\iff\log D_N=O(N)\iff g_0$ is a $G$-function, which by Master Theorem 20D.2 forces $C_{\mathcal P}(B)=0$. $\square$
2. **Corollary (Single-pole rational family):** For every $r=a/b\in\mathbb Q$, $B_{a,b}=a-b/(1+t)$ is never integer-exact for $b\ne 0$, yielding $\sum_{p:\delta_p\ne r}\frac{\log p}{p-1}=+\infty$ unconditionally for every rational $r$.
3. **Non-holonomic boundary counterexample (proving holonomicity is indispensable):** Let $u_n$ be the odd part of $n!$, $a_n=v_2(n!)$, and $w_n$ the odd part of $n+1$. Starting from $A_1=b_0=1$, recursively choose $0\le b_n<w_n$ solving $2^{a_n}b_n\equiv -A_n/u_n\pmod{w_n}$ and set $A_{n+1}=A_n+n!b_n$. Then $|b_n|\le n$ (**radius $R(B)\ge 1$**), $u_n\mid A_n$ forces $c_n=-(A_n/u_n)/2^{a_n}$ to be $p$-integral for every odd prime $p$ ($\mathcal S_p(B)=0,\ \forall p\ge 3$), while $c_2=-1/2$ ($\mathcal S_2(B)\ne 0$), yielding
   $$C_{\mathcal P}(B)=\log 2\in(0,\infty).$$
   By part (1), this $R\ge 1$ series is necessarily non-holonomic (verified to $n=60$ in [bridge20.py](../bridge20.py)).

---

## 2. Archimedean Laplace Implication and Concrete Algebraic / Picard–Fuchs Kernels

### Theorem 20D.4 (Exactness Forces $\mathcal S_\infty(B)=0$ & Benchmark Kernels) [PROVED THEOREM]

Assume a holonomic integer $G$-function $B\in\mathbb Z[[t]]$ continues analytically along $[0,\infty)$ with subexponential growth, so $\mathcal S_\infty(B):=\int_0^\infty e^{-t}B(t)\,dt$ converges and $e^{-T}g_0(T)=-\int_0^T e^{-t}B(t)\,dt\to-\mathcal S_\infty(B)$.

1. **Exactness implication (explicit full hypotheses):** Let $B\in\mathbb Z[[t]]$ be a holonomic integer $G$-function extending holomorphically and subexponentially along $[0,\infty)$. If $C_{\mathcal P}(B)<\infty$ (equivalently $\mathcal P(B)=\varnothing$ by Theorem 20D.3), then $g_0\in t\mathbb Z[[t]]$ is an integer $G$-function extending holomorphically along $[0,\infty)$ (via $g_0(T)=-e^T\int_0^T e^{-t}B(t)\,dt$), so ACK regularity at $\infty$ forces moderate growth $g_0(T)=O(T^M(\log T)^K)$, hence $e^{-T}g_0(T)\to 0$ and $\mathcal S_\infty(B)=0$. Contrapositively:
   $$\mathcal S_\infty(B)\ne 0\implies\mathcal P(B)\ne\varnothing\implies C_{\mathcal P}(B)=+\infty.$$
2. **Unconditional proof of $C_{\mathcal P}=+\infty$ for benchmark algebraic & Picard–Fuchs kernels (note minus signs place all branch points on $(-\infty,0)$ so holomorphy on $[0,\infty)$ holds unconditionally):**
   - **Square-root algebraic:** $B(t)=(1+4t)^{-1/2}=\sum(-1)^n\binom{2n}{n}t^n\in\mathbb Z[[t]]$ (singularity only at $t=-1/4<0$) has $\mathcal S_\infty(B)=\frac{\sqrt\pi}{2}e^{1/4}\operatorname{erfc}(1/2)>0\implies C_{\mathcal P}(B)=+\infty$;
   - **Elliptic Picard–Fuchs:** $E(t)={}_2F_1(\frac12,\frac12;1;-16t)=\sum(-1)^n\binom{2n}{n}^2 t^n\in\mathbb Z[[t]]$ (branch point at $t=-1/16<0$) satisfies Euler's integral $E(t)=\frac1\pi\int_0^1 u^{-1/2}(1-u)^{-1/2}(1+16tu)^{-1/2}\,du>0$ on $[0,\infty)\implies\mathcal S_\infty(E)>0\implies C_{\mathcal P}(E)=+\infty$;
   - **K3 Picard–Fuchs:** $K(t)={}_3F_2(\frac12,\frac12,\frac12;1,1;-64t)=\sum(-1)^n\binom{2n}{n}^3 t^n\in\mathbb Z[[t]]$ (branch point at $t=-1/64<0$) satisfies the iterated Euler integral $K(t)=\frac1{\pi^2}\iint_{[0,1]^2}\frac{(1+64tuv)^{-1/2}}{\sqrt{u(1-u)v(1-v)}}\,du\,dv>0$ on $[0,\infty)\implies\mathcal S_\infty(K)>0\implies C_{\mathcal P}(K)=+\infty$;
   - **Algebraic exact zero-Laplace control:** $B_0=(1-D)(\sqrt{1+4t}-1)=\frac{4t-1}{\sqrt{1+4t}}-1\in\mathbb Z[[t]]$ has $C_{\mathcal P}(B_0)=0$ and $\mathcal S_\infty(B_0)=0$.
3. **Core open question & non-circular conditional lemma:**
   - **[OPEN / CONJECTURE]** Does there exist ANY non-exact holonomic integer $G$-function $B$ extending subexponentially on $[0,\infty)$ with $\mathcal S_\infty(B)=0$? (For $B_{a,b}=a-b/(1+t)$, nonexistence is equivalent to $\delta\notin\mathbb Q$.)
   - **[CONDITIONAL THEOREM]** **Missing Lemma X (Finite-relation lifting):** for any admissible holonomic integer $G$-functions $B_1,\dots,B_m$ and $a_i\in\mathbb Q$, $\sum a_i\mathcal S_\infty(B_i)=0\implies\sum a_i\mathcal S_p(B_i)=0$ for every prime $p$. Modulo Lemma X, no non-exact holonomic integer $G$-function can have $\mathcal S_\infty(B)=0$ (and $\delta\notin\mathbb Q$).

---

## 3. Strict Clean-Room Exploration (20D-2) Findings and Audit Interceptions

Given ONLY $\gamma=-\Gamma'(1)$ and the target $\gamma\notin\mathbb Q$, Inkling 2 Small (20D-2) independently produced:
1. **[WITHDRAWN in 21A] Gauge claim:** $\Gamma_t(z):=ze^{tz}\prod_{n\ge 1}(1+\frac zn)e^{-z/n}=e^{(t-\gamma)z}\Gamma(z)$ and Barnes $G_t(z)=\exp((t-\gamma)\binom{z}{2})G(z)$, proving zeros, growth order, Hadamard products, Kummer sine harmonics $\{\frac{\log n}{\pi n}\}$, and Stokes/monodromy/$p$-curvature data are completely blind to $t\in\{\gamma,1/2,\sqrt2,2^{1/3}\}$, whereas Bohr–Mollerup log-convexity is purely order-topological with zero arithmetic content.
2. **Independent clean-room convergence:** independently re-derived Siegel–Shidlovskii independence of $1,e^{-1},\operatorname{Ein}(1)$ and the exact CM/Hecke transcription $\gamma=\frac{\sqrt{|D|}}{\pi L(0,\chi_D)}L'(1,\chi_D)+\frac{L'(0,\chi_D)}{L(0,\chi_D)}+\log|D|-\log(2\pi)$ (matching 20A!).
3. **Three intercepted bugs logged in [20R](audit20.md):**
   - **ML-CM conflation (Part IV):** defined $W_0:=\frac{\sqrt{|D_K|}}{\pi L(0,\chi_K)}L'(1,\chi_K)=\gamma+\log(2\pi)-S_D/V_D$, yet wrote "$\gamma=W_0$" in the proof of the conditional theorem and applied Baker directly to $W_0$ while dropping $S_D/V_D-\log(2\pi)$ (which contains $\log\Gamma(a/|D|)$ and $\log\pi$, untouched by Baker);
   - **Missing $\log 2$ in Kummer's formula (Part I (iii)):** wrote $\frac{1-2x}{2}(\gamma+\log\pi)$ instead of $(\frac12-x)(\gamma+\log(2\pi))$;
   - **Numerical typo (Part V):** misprinted $\gamma$ as `0.577215577110237...` instead of `0.577215664901532...`.

---

## 4. Mandatory Four-Target Control Test $\{\gamma,\ 1/2,\ \sqrt2,\ 2^{1/3}\}$

Set $T_r:=\gamma-r$ ($r\in\{0,1/2,\sqrt2,2^{1/3}\}$). By the elementary bound $1/2<\gamma<1$ (e.g. Frullani $\gamma-\frac12=\int_0^\infty e^{-t}(\frac12\coth(t/2)-\frac1t)\,dt>0$), all four $T_r$ are nonzero.

| Criterion | Layer | $\gamma\ (r=0)$ | $1/2$ | $\sqrt2$ | $2^{1/3}$ | Verdict |
|---|---|---|---|---|---|---|
| Exact / $C_{\mathcal P}<\infty$ / algebraic or Fuchsian primitive realizing $\mathcal S_\infty(B)=T_r$ | Finite place + holonomic rigidity | **Impossible** ($C_{\mathcal P}=\infty$ required) | **Impossible** ($C_{\mathcal P}=\infty$) | **Impossible** ($C_{\mathcal P}=\infty$) | **Impossible** ($C_{\mathcal P}=\infty$) | Necessary condition common to all 4; does not separate algebraicity |
| Sign of $T_r$ & Bohr–Mollerup log-convexity | Archimedean analytic | $T_0>0$; log-convex | $T_{1/2}>0$; non-convex | $T_{\sqrt2}<0$; non-convex | $T_{2^{1/3}}<0$; non-convex | Pure real-order analysis; zero arithmetic content |
| Missing Lemma X (archimedean $\to p$-adic relation lifting) | **Global arithmetic (cond.)** | Excludes $\delta\in\mathbb Q$ | Requires realizing $T_{1/2}$ | Requires realizing $T_{\sqrt2}$ | Requires realizing $T_{2^{1/3}}$ | Clean cross-place lifting principle; open |

---

## 5. Status Classification and Strategic Verdict

- **[PROVED THEOREM]** Lemma 20D.1 (unbounded $p$-adic denominators of $\lambda(t)e^t$), Master Theorem 20D.2 (automatic global integrality of algebraic/Fuchsian/$G$-function primitives), Theorem 20D.3 (Zero-or-Infinite Dichotomy $C_{\mathcal P}(B)\in\{0,\infty\}$ & $R\ge 1$ non-holonomic $C_{\mathcal P}=\log 2$ counterexample), Theorem 20D.4 ($\mathcal S_\infty\ne 0\implies C_{\mathcal P}=\infty$ & benchmark kernels), and the Gauge Theorem.
- **[CONDITIONAL THEOREM]** Missing Lemma X (finite-relation lifting) rules out all non-exact zero-Laplace holonomic integer $G$-functions (implying $\delta\notin\mathbb Q$).
- **[OPEN / CONJECTURE]** Existence of non-exact holonomic integer $G$-functions with $\mathcal S_\infty(B)=0$; irrationality/transcendence of $\gamma$ and $\delta$.

In the 20-Round Route Elimination Conference [20T](triage20.md), **Holonomic Integer $G$-Function Zero-or-Infinite Dichotomy & Cross-Place Relation Lifting (Lemma X)** is placed in **Group 3 (Genuine New Structural Breakthrough Potential)** as the top theoretical engine to deepen in Round 21.

Verification script: [bridge20.py](../bridge20.py) (mod-$p<200$ zeros & exact Laplace integrals, symbolic recurrence for Theorem 20D.2, and $R\ge 1$ non-holonomic $C_{\mathcal P}=\log 2$ counterexample verified to $n=60$).
