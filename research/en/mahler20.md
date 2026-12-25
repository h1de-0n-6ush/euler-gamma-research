> [中文](../mahler20.md) | English

# 20B: $q$-Gamma, the Lambert Series $S(q)$, and Mahler–Baker–Padé Obstructions

This paper addresses Round 20 Track 2 (20B, top priority), testing whether the $q$-Gamma midpoint acceleration discovered in [19C `d7`](blind19.md),
$$D(q):=\log\frac{1-\sqrt q}{1+\sqrt q}+\bigl(S(q)-S(\sqrt q)\bigr)\log q,\qquad D(e^{-\varepsilon})=\gamma-\frac{5}{288}\varepsilon^2+\frac{217}{691200}\varepsilon^4+O(\varepsilon^6),$$
where $S(q)=\sum_{n\ge 1}\frac{q^n}{1-q^n}=\sum_{n\ge 1}d(n)q^n$ ($|q|<1$), can be upgraded into a quantitative theorem excluding algebraic constants. Three independent lines (20B-1 prime-power twists & non-Mahler proofs, 20B-2 exact Gevrey-1 structure & Baker–Richardson barrier, and 20B-3 unconditional $q$-Padé denominator obstruction & alternative $q$-deformations) were carried out and independently audited.

**Core verdict: this paper does NOT prove that $\gamma$ is irrational or transcendental; instead, it proves three unconditional structural obstruction theorems.** Specifically: (i) none of $S(q)$, $T(q)=S(q)-S(q^2)$, $\gamma_q$, or $D(q)$ satisfies ANY nontrivial linear $k$-Mahler equation over $\mathbb C(q)$ for ANY integer $k\ge 2$; (ii) along $q_N=(1-1/N)^2$, even hypothetically granting polynomial-height algebraicity of $S(q_N^{2^{-j}})$ and an idealized inhomogeneous Baker bound, the Baker lower-bound exponent overwhelms the analytic decay exponent across ALL regimes of Richardson order $m=m(N)$, making $\kappa<2$ unreachable; and (iii) for every non-integral reciprocal $p=a/d>1$ ($d\ge 2$), the little-$q$-Legendre Padé approximant has exact irreducible denominator $d^{(3n^2-n)/2}$, causing cleared linear forms at $q=(b-1)/b$ ($b\ge 3$) to diverge to $+\infty$.

---

## 1. Prime-Power Root-of-Unity Identities and the Unconditional Linear Non-$k$-Mahler Theorem

### Proposition 20B.1 (Exact Prime-Power Twist Identity & Two-Term Radial Asymptotic) [PROVED THEOREM]

1. **Prime-power twist identity:** For any prime $p$, integer $a\ge 1$, and $|q|<1$, let $\mathcal E_m f(q):=\frac1m\sum_{r=0}^{m-1}f(e^{2\pi ir/m}q)$. The divisor recurrence $d(p^a n)=(a+1)d(n)-a\,d(n/p)$ (with $d(n/p)=0$ if $p\nmid n$) yields the exact identity
   $$\mathcal E_{p^a}S(q)=(a+1)S(q^{p^a})-a\,S(q^{p^{a+1}}).$$
   In particular, $S(q)+S(-q)=4S(q^2)-2S(q^4)$, and multiplicative composition yields e.g. $\mathcal E_6 S(q)=4S(q^6)-2S(q^{12})-2S(q^{18})+S(q^{36})$. Because $q^{p^{a+1}}$ enters, this is NOT a one-step Mahler relation in $S(q)$ and $S(q^p)$.
2. **Two-term radial singularity at roots of unity:** Let $\zeta$ be a primitive $c$-th root of unity and $q=\zeta e^{-\varepsilon}$ ($\varepsilon\to 0^+$). Splitting $S(q)$ at $c\mid m$ gives
   $$S(\zeta e^{-\varepsilon})=\frac{-\log\varepsilon+\gamma-2\log c}{c\varepsilon}+O_c(1)=\frac{1}{c\varepsilon}\log\frac1\varepsilon+O_c\!\left(\frac1\varepsilon\right).$$
   For $T(q):=S(q)-S(q^2)$, since $\zeta^2$ has order $c$ for odd $c$ and $c/2$ for even $c$,
   $$T(\zeta e^{-\varepsilon})=\begin{cases}\dfrac{1}{2c\varepsilon}\log\dfrac1\varepsilon+O_c\!\left(\dfrac1\varepsilon\right), & c\text{ odd},\\[8pt] O_c\!\left(\dfrac1\varepsilon\right), & c\text{ even}.\end{cases}$$
   For $\gamma_q:=\log(1-q)-(\log q)S(q)$ on the universal cover with $\operatorname{Log}\zeta\ne 0$, $\gamma_{(\zeta e^{-\varepsilon})^{k^i}}=-\frac{\operatorname{Log}\zeta\,\gcd(c,k^i)}{c\,\varepsilon}\log\frac1\varepsilon+O_c(\frac1\varepsilon)$. Since roots of unity are dense on $|q|=1$, the unit circle is a natural boundary for $S,T,\gamma_q$.

### Theorem 20B.2 (Unconditional Linear Non-$k$-Mahler Theorem) [PROVED THEOREM]

For **every integer $k\ge 2$** and every $M\ge 0$, none of $S(q)$, $T(q)=S(q)-S(q^2)$, $\gamma_q$, or $D(q)$ satisfies any nontrivial linear $k$-Mahler equation
$$\sum_{i=0}^{M}P_i(q)\,f(q^{k^i})=R(q),\qquad P_i,R\in\mathbb C[q],\quad \text{not all zero}.$$

**Proof.**

1. **Case $S(q)$:** For each $s\in\{0,\dots,M\}$ and any prime $q_0\nmid k$, let $\zeta$ be a primitive root of order $c_s=k^s q_0$. The leading $\varepsilon^{-1}\log(1/\varepsilon)$ coefficient of $S((\zeta e^{-\varepsilon})^{k^i})$ is $\frac{\gcd(c_s,k^i)}{c_s k^i}=\frac1{c_s}A_{s,i}$, where $A_{s,i}=1$ for $i\le s$ and $A_{s,i}=k^{s-i}$ for $i>s$. Finiteness of $R(\zeta)$ forces $\sum_{i=0}^M A_{s,i}P_i(\zeta)=0$. Varying $q_0$ over infinitely many primes yields infinitely many roots on the unit circle, so the polynomial identity $\sum_{i=0}^M A_{s,i}P_i(z)\equiv 0$ holds for every $s=0,\dots,M$. Row reduction $R_s\leftarrow R_s-R_{s-1}$ shows $\det A=(1-1/k)^M\ne 0$, forcing $P_0\equiv\cdots\equiv P_M\equiv R\equiv 0$.
2. **Case $T(q)=S(q)-S(q^2)$ (all $k\ge 2$, repairing the $k=2^a$ gap in 20B-1):**
   - If $k$ is odd, taking $c_s=k^s q_0$ ($q_0\nmid 2k$ odd prime) yields odd orders throughout and coefficient matrix $\frac12 A$, invertible since $\det(\frac12 A)=2^{-(M+1)}(1-1/k)^M\ne 0$.
   - If $k=2^a h$ is even ($a\ge 1$, $h$ odd, including $k=2^a$ where $h=1$), take $c_s=2^{as}q_0$ ($q_0\nmid k$ odd prime) for $s=0,\dots,M$. For $i<s$, the order of $\zeta^{k^i}$ is divisible by $2^{a(s-i)}\ge 2$ (even), so the $\varepsilon^{-1}\log(1/\varepsilon)$ coefficient of $T((\zeta e^{-\varepsilon})^{k^i})$ vanishes identically; for $i\ge s$, $2^{as}\mid k^i$, so $\zeta^{k^i}$ has odd order $q_0$ and leading coefficient $\frac{1}{2q_0 k^i}$. Multiplying by $2q_0$ and letting $q_0$ vary yields the polynomial system
     $$\sum_{i=s}^{M}k^{-i}P_i(z)\equiv 0\qquad(s=0,1,\dots,M),$$
     which is upper triangular with nonzero diagonal $k^{-s}$, forcing $P_M\equiv\cdots\equiv P_0\equiv 0$.
3. **Universal-cover cases $\gamma_q$ and $D(q)$ (explicit branch convention, per Audit 20R-1):** For $\gamma_q$ and $D(q)$, **single-valued principal branches on a slit disk cannot be used naively**, because $\operatorname{Arg}(\zeta^{2k^i})\pmod{2\pi}$ and the principal square-root sign $\pm\zeta^{k^i}$ jump with $i$. Instead, work on the **universal cover** of the punctured disk—equivalently in the logarithmic coordinate $x=-\operatorname{Log}q$ ($\operatorname{Re}x>0$), where $q=e^{-x}$, $\sqrt q=e^{-x/2}$, and $\operatorname{Log}(q^{k^i})=-k^i x$ are globally single-valued and holomorphic—with $F(x):=\gamma_{e^{-x}}=\log(1-e^{-x})+xS(e^{-x})$ and $D(e^{-x})=2F(x/2)-F(x)$.
   - For $F(x)$: at $x=\varepsilon-\operatorname{Log}\zeta$ ($\zeta$ primitive of order $c_s=k^s q_0$, $\operatorname{Log}\zeta\in i(0,2\pi)$), the $k^i$ in $k^i x$ cancels the $k^i$ in the radial scale $k^i\varepsilon$, giving $F(k^i x)=-\frac{\operatorname{Log}\zeta}{\operatorname{ord}(\zeta^{k^i})\,\varepsilon}\log\frac1\varepsilon+O(\frac1\varepsilon)$. Dividing by $-\frac{\operatorname{Log}\zeta}{c_s}$ and varying the prime $q_0\nmid k$ yields $\sum_{i=0}^M k^{\min(s,i)}P_i(z)\equiv 0$ ($\det=k^{M(M-1)/2}(k-1)^M\ne 0$), forcing $P_i\equiv 0$.
   - For $D(e^{-x})=2F(x/2)-F(x)$: write $\zeta=e^{2\pi ir/c}$ ($\operatorname{Log}\zeta=2\pi ir/c\ne 0$) with covering square root $\eta=e^{\pi ir/c}$ ($\eta^2=\zeta$). Since $2F(k^i x/2)=-\frac{2\operatorname{Log}\zeta}{\operatorname{ord}(\eta^{k^i})\,\varepsilon}\log\frac1\varepsilon+O(\frac1\varepsilon)$,
     $$D(e^{-k^i x})=\left(\frac{1}{\operatorname{ord}(\zeta^{k^i})}-\frac{2}{\operatorname{ord}(\eta^{k^i})}\right)\frac{\operatorname{Log}\zeta}{\varepsilon}\log\frac1\varepsilon+O\!\left(\frac1\varepsilon\right).$$
     Because $\eta^2=\zeta$, the parenthesized factor vanishes identically whenever $\operatorname{ord}(\eta^{k^i})$ is **even**, and equals $-\frac{1}{\operatorname{ord}(\eta^{k^i})}\ne 0$ whenever $\operatorname{ord}(\eta^{k^i})$ is **odd**. Hence:
     * for odd $k$, choose $c_s=k^s q_0$ (odd prime $q_0\nmid 2k$) and **even** $r=2m$ ($\gcd(2m,c_s)=1$), making $\operatorname{ord}(\eta)=c_s$ and all $\operatorname{ord}(\eta^{k^i})$ odd, which yields $\sum_{i=0}^M k^{\min(s,i)}P_i(z)\equiv 0$ ($\det\ne 0$);
     * for even $k=2^a h$ ($a\ge 1$), use $r=2m$ at $s=0$ ($\operatorname{ord}(\eta)=q_0$ odd), and for $s\ge 1$ take $\eta=e^{2\pi ir/(2^{as}q_0)}$ ($\gcd(r,2q_0)=1$, so $\zeta=\eta^2$ has primitive order $2^{as-1}q_0$ and $\operatorname{Log}\zeta\ne 0$). Then $\operatorname{ord}(\eta^{k^i})$ is even (coeff $0$) for $i<s$, and equals the odd prime $q_0$ (coeff $-\frac{\operatorname{Log}\zeta}{q_0}$, independent of $i$ since $k^i$ cancels!) for $i\ge s$. Varying $q_0\nmid k$ gives the unit upper-triangular system $\sum_{i=s}^M P_i(z)\equiv 0$ ($s=0,\dots,M$, $\det=1$), forcing $P_i\equiv 0$ for **every $k\ge 2$**. $\square$

> **[AUDIT INTERCEPTION & OPEN STATUS]** Section 4 of the initial 20B-1 draft proposed a proof of *nonlinear algebraic* $k$-Mahler independence for $S(q)$, which failed our independent audit on two counts (evaluating a boundary expansion at $\eta\ne\zeta$ and falsely claiming $F_D=\nabla F_D=0$ on a basis forces $F_D\equiv 0$, refuted by $Y_0Y_1$). Nonlinear algebraic $k$-Mahler nonexistence for $S(q)$ is therefore strictly kept as **[OPEN / CONJECTURE]** (see [20R](audit20.md)).

---

## 2. Exact Gevrey-1 Coefficients, the $k=7$ Sign Flip, and the Baker–Richardson Barrier

Set $F(x):=\gamma_{e^{-x}}=\log(1-e^{-x})+x S(e^{-x})$, so $D(e^{-x})=2F(x/2)-F(x)$.

### Theorem 20B.3 (Exact Gevrey-1 Closed Form, $k=7$ Sign Definiteness, & Borel Singularities) [PROVED THEOREM]

1. **Exact coefficients:** Shifting the Mellin contour of $\int_0^\infty x^{s-1}S(e^{-x})\,dx=\Gamma(s)\zeta(s)^2$ and combining with $\log(1-e^{-x})$ gives formal asymptotic series $F(x)\sim\gamma-\frac{x}{4}+\sum_{k\ge 1}c_{2k}x^{2k}$ and $D(e^{-x})\sim\gamma+\sum_{k\ge 1}d_{2k}x^{2k}$, with exact closed forms for all $k\ge 1$:
   $$c_{2k}=\frac{B_{2k}(1-B_{2k})}{2k\,(2k)!},\qquad d_{2k}=(2^{1-2k}-1)\,c_{2k}.$$
   In particular $d_2=-\frac5{288}$ and $d_4=\frac{217}{691200}$, recovering [19C `d7`](blind19.md).
2. **Sign flip at $k=7$:** For $1\le k\le 6$, $|B_{2k}|<1$ and $c_{2k}$ alternates with sign $(-1)^{k-1}$. Starting at $k=7$ ($B_{14}=7/6>1$), $|B_{2k}|=\frac{2(2k)!\zeta(2k)}{(2\pi)^{2k}}>1$ for every $k\ge 7$, forcing strict sign definiteness:
   $$c_{2k}<0,\qquad d_{2k}>0\qquad(\forall k\ge 7).$$
3. **Gevrey-1 growth and optimal truncation:** $|c_{2k}|=\frac{4(2k-1)!}{(4\pi^2)^{2k}}(1+O(4^{-k}))$ (verified to 12 digits at $k=20$ in [mahler20.py](../mahler20.py)). Thus $F$ and $D$ are strictly Gevrey-1 in $\varepsilon$ with non-removable logarithmic Borel singularities at $\pm 4\pi^2$ and single-point optimal truncation scale $\exp(-4\pi^2/\varepsilon+O(\log(1/\varepsilon)))$.

### Theorem 20B.4 (Quantitative Baker–Richardson Barrier) [PROVED METHODOLOGICAL BARRIER]

Along $q_N=(1-1/N)^2$ ($\varepsilon_N=-\log q_N=\frac2N+O(N^{-2})$),
$$D(q_N)=-\log(2N-1)+2\bigl(S(q_N)-S(\sqrt{q_N})\bigr)\log\frac{N-1}{N},\qquad D(q_N)-\gamma=-\frac{5}{72N^2}+O(N^{-3}).$$
For iterative $m$-root Richardson extrapolation $D_m(e^{-x})=\sum_{j=0}^m w_{m,j}F(2^{-j}x)$, the weight polynomial $W_m(z)=2(z-\frac12)\prod_{r=1}^{m-1}\frac{z-4^{-r}}{1-4^{-r}}$ annihilates powers up to $x^{2m-2}$ with $|w_{m,0}|=\exp(-m(m-1)\log 2+O(1))$ and rational coefficient logarithmic height $h(w_{m,j})=\Theta(m^2)$.

1. **Homogeneous vs. inhomogeneous obstruction:** Baker–Wüstholz / Matveev / Waldschmidt bound *homogeneous* linear forms in logarithms away from $0$; they do NOT apply to $|D_m(q_N)-A|$ for nonzero algebraic $A$ (since $e^A$ is transcendental by Lindemann–Weierstrass).
2. **Uniform failure of the threshold $U_{m,N}>B_{m,N}$ across all four regimes:** Even hypothetically granting polynomial-height algebraicity $h(S(q_N^{2^{-j}}))\le C_b\log N$ and an idealized inhomogeneous Baker lower bound $|\Lambda|>e^{-B_{m,N}}$ with standard height scaling:
   - At $m=1$, even at bounded degree, $B_{1,N}\ge C_0(\log N)^3$ (at least $(\log N)^2$ from two argument heights), and $e^{-C_0(\log N)^3}\ll N^{-\kappa}$ for every fixed $\kappa>0$, so $\kappa<2$ is provably unreachable.
   - For general $m=m(N)\ge 1$, Richardson weight heights force $H_{\mathrm{coeff}}\ge c_5(m^2+\log N)$, which multiplied by at least one argument height $\ge c_6\log N$ (ignoring both the $m+2$ number-of-logs factor and the degree factor $2^m$) yields $B_{m,N}\ge c_7(m^2+\log N)\log N$. In the first three regimes ($1\le m\le c\sqrt N$), the analytic error exponent satisfies $U_{m,N}\le C_4(m^2+m\log N)$. In Regime 4 ($m\ge c\sqrt N$), **repairing a reversed-inequality slip in the 20B-2 draft**, the true error is governed by $\min_j\{(m-j)^2\log 2+2^j\cdot 2\pi^2 N\}$, giving $U_{m,N}\le m^2\log 2+2\pi^2 N+O(m)=O(m^2)$ since $N=O(m^2)$. Consequently, across ALL four regimes uniformly,
     $$\frac{B_{m,N}}{U_{m,N}}\ge c'\log N\longrightarrow+\infty,$$
     and the contradiction threshold $U_{m,N}>B_{m,N}$ is never crossed. $\square$

---

## 3. Unconditional $q$-Padé Denominator Obstruction and Alternative $q$-Deformations

For integer $p\ge 2$ ($q=1/p$), Erdős (1948), Borwein (1991–1992), and Van Assche (2001) use little-$q$-Legendre Padé approximants $P_n(x\mid q)$ to prove irrationality of $S(1/p)$ with rational approximation exponent $\mu=\frac{2\pi^2}{\pi^2+2}\approx 1.663<2$ (irrationality measure $\le 2.50828\dots$). Moving to non-integral $p=a/d>1$ triggers an exact denominator wall:

### Theorem 20B.5 (Exact Non-Integral $q$-Padé Denominator Obstruction) [PROVED THEOREM]

Let $p=a/d>1$ with $\gcd(a,d)=1$ and $d\ge 2$. Then $F_n(p):=P_n(p^n\mid p^{-1})=\sum_{k=0}^n\binom{n}{k}_p\binom{n+k}{k}_p(-1)^k p^{k(k-1)/2}\in\mathbb Z[p]$ is monic-up-to-sign (leading coefficient $(-1)^n$) of exact degree $E(n)=\frac{3n^2-n}{2}$. Hence $v_\ell(F_n(a/d))=-E(n)v_\ell(d)$ for every prime $\ell\mid d$, giving the exact **irreducible denominator**
$$\operatorname{den}\bigl(P_n(p^n\mid p^{-1})\bigr)=d^{(3n^2-n)/2}.$$
Any multiplier $M_n$ clearing $P_n(p^n\mid p^{-1})$ satisfies $|M_n|\ge d^{(3n^2-n)/2}$. Meanwhile, the **raw** (un-cleared by $d_n(p)$) archimedean remainder $R_n(p):=P_n(p^n\mid p^{-1})S(1/p)-\mathcal B_n(p)$ satisfies the exact orthogonality formula
$$R_n(p)=\frac{1}{P_n(p^n\mid p^{-1})}\sum_{j=0}^{\infty}\frac{P_n(p^{-j}\mid p^{-1})^2 p^{-j}}{p^n-p^{-j}},$$
where $\sum_{j\ge 0}P_n(p^{-j}\mid p^{-1})^2 p^{-j}=\frac{p^{-n}}{1-p^{-2n-1}}$ and $p^n-1\le p^n-p^{-j}\le p^n$ make the sum $p^{-2n}(1+O(p^{-n}))$, while all zeros of $P_n$ lying in $[0,1]$ give $|P_n(p^n\mid p^{-1})|=p^{\frac32 n^2+O(n)}$. Hence $\log|R_n(p)|=-(\frac32+o(1))n^2\log p+O(n)$ holds unconditionally for **every real $p>1$** (note that the $-1.196 n^2\log p$ exponent at integer $p$ is for $d_n(p)R_n(p)$ after multiplying by the cyclotomic denominator $d_n(p)\approx p^{(3/\pi^2)n^2}$, which does not cancel $d^{(3n^2-n)/2}$). Combined with $|M_n|\ge d^{(3n^2-n)/2}$, for the target family $q=(b-1)/b$ ($p=b/(b-1),\ d=b-1,\ b\ge 3$) we have $d/p=(b-1)^2/b\ge 4/3$, forcing divergence:
$$|M_n R_n(p)|\ge\exp\!\left(\frac32 n^2\log\frac{(b-1)^2}{b}+O(n)\right)\longrightarrow+\infty\qquad(n\to\infty).$$
As $b\to\infty$, the archimedean decay rate $\frac{3}{2b}\to 0$ while the denominator growth rate $\frac32\log(b-1)\to\infty$. (Irrationality of $S(2/3)$ itself remains **[OPEN]** in the audited literature.)

### Proposition 20B.6 (Reduction of All Standard $q$-Deformations) [PROVED THEOREM]

Every standard $q$-deformation reduces explicitly to $S(q)$ mixed with transcendental logarithms $\log q,\ \log(1-q)$:
- **Renormalized Lambert:** $\gamma_S(q)=(-\log q)S(q)+\log(-\log q)=\gamma+\frac x4-\frac{x^2}{144}+O(x^4)$ (accelerated $\gamma_S^{[1]}(q)=\gamma+O((1-q)^2)$), with transcendental multiplier $-\log q$ at rational $q$.
- **Kurokawa–Wakayama:** $\gamma_Q=(Q-1)S(1/Q)+\frac{Q-1}{\log Q}\log\frac{Q-1}{\sqrt Q}=\gamma+O(Q-1)$; irrationality of $\gamma_p$ for integer $p\ge 2$ remains **[OPEN]**.
- **Jackson $q$-digamma:** $-\psi_q(1)=\log(1-q)-(\log q)S(q)=\gamma-\frac x4+\frac{5x^2}{144}+O(x^3)$, blocked by $\log q$.
- **$q$-harmonic sums:** $H_n^{(e^{-x})}$ couples two limits $(n,x)$ with denominators $\approx b^{n(n+1)/2}$ vs. error $O(1/b)$.

---

## 4. Mandatory Four-Target Control Test $\{\gamma,\ 1/2,\ \sqrt2,\ 2^{1/3}\}$

With $q=e^{-\varepsilon}$, every control $r\in\{1/2,\sqrt2,2^{1/3}\}$ admits both the explicit $q$-midpoint function $M_r(q):=r(-\log q)\sqrt q/(1-q)=r-\frac{r}{24}\varepsilon^2+\frac{7r}{5760}\varepsilon^4+O(\varepsilon^6)$ and algebraic deformations $C_{1/2}=\frac12+(1-q)^2,\ C_{\sqrt2}=\sqrt{2+2(1-q)^2},\ C_{2^{1/3}}=\sqrt[3]{2+(1-q)^2}$, all matching $D(q)$'s $O(\varepsilon^2)$ rate:

| Criterion | Layer | $\gamma$ | $1/2$ | $\sqrt2$ | $2^{1/3}$ | Discriminating power |
|---|---|---|---|---|---|---|
| Bernoulli / Richardson denominators (von Staudt–Clausen, $4^r-1$) | Finite place | Depends on $k,m$, not limit | Same | Same | Same | Zero discriminating power |
| $O(\varepsilon^2)$ convergence rate & even-power series | Archimedean analytic | Pass ($D(e^{-\varepsilon})$) | Pass ($M_{1/2},C_{1/2}$) | Pass ($M_{\sqrt2},C_{\sqrt2}$) | Pass ($M_{2^{1/3}},C_{2^{1/3}}$) | **Completely blind** |
| Non-existence of linear $k$-Mahler ODE (Thm. 20B.2) | Analytic functional eq. | $S,T,\gamma_q,D$ ruled out | N/A | N/A | N/A | Rules out Mahler route itself |
| Baker–Richardson threshold $U_{m,N}>B_{m,N}$ (Thm. 20B.4) | **Global arithmetic** | Fails ($B\gg U$ & inhomogeneous missing) | Fails (nonzero limit) | Fails (nonzero limit) | Fails (nonzero limit) | Produces no contradiction |
| Integer-base $q$-Padé ($\mu\approx 1.663<2$); non-integral $q=(b-1)/b$ | **Global arithmetic** | Neither reaches $\gamma$ | Only integer-base $S(1/p)$ excludes rationals; non-integral diverges | $\mu<2$ permits quadratics | $\mu<2$ permits cubics | Sub-Roth even for integers; fails completely for $q=(b-1)/b$ |

---

## 5. Status Classification and Strategic Verdict

- **[PROVED THEOREM]** Proposition 20B.1 (prime-power twists & two-term radial asymptotics), Theorem 20B.2 (unconditional linear non-$k$-Mahler theorem for $S,T,\gamma_q,D$ across all $k\ge 2$), Theorem 20B.3 (exact $c_{2k},d_{2k}$, $k=7$ sign flip, Borel radius $4\pi^2$), Theorem 20B.4 (4-regime Baker–Richardson barrier with Regime-4 non-perturbative correction), Theorem 20B.5 (exact irreducible non-integral $q$-Padé denominator $d^{(3n^2-n)/2}$), Proposition 20B.6 (reduction of all standard $q$-deformations).
- **[CONDITIONAL THEOREM]** None without unproved and conjecturally false hypotheses on algebraicity of $S(q)$ plus inhomogeneous linear forms in logarithms.
- **[OPEN / CONJECTURE]** Nonlinear algebraic $k$-Mahler independence of $S(q)$; irrationality of $S(2/3)$, $S((b-1)/b)$ ($b\ge 3$), $\gamma_p$, $-\psi_{1/p}(1)$, and $\gamma$.

**Final verdict on 20B:** The $q$-Gamma midpoint expansion $D(e^{-\varepsilon})$ cannot be upgraded into a quantitative transcendence or irrationality theorem via linear Mahler theory, Baker–Matveev bounds, Richardson extrapolation, or little-$q$-Legendre $q$-Padé approximants. Placed in **Group 1 (Fundamentally Obstructed)** in the 20-Round Route Elimination Conference [20T](triage20.md).

Verification script: [mahler20.py](../mahler20.py) (40-digit verification of $\mathcal E_{p^a}S$ & $\mathcal E_6S$, symbolic $\det A=\det\widetilde A=(1-1/k)^M$, two-term root-of-unity asymptotics, exact $c_{2k}/d_{2k}$ & $k=7$ sign flip, 4-target $q$-midpoint controls, and exact irreducible denominators $d^{(3n^2-n)/2}$ for $p\in\{3/2,4/3,5/4\}$).
