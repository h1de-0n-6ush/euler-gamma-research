> [中文](../gamma29.md) | English

# Round 29 — Overlapping Scales, Arithmetic Cancellation & Global Rigidity

**This project has NOT proved that $\gamma$ is irrational or transcendental.** Round 29 runs nine parallel tracks spanning both main research threads—overlapping scales and arithmetic cancellation (`29A–29E`) and arithmetic differential equations / nonlinear global rigidity (`29F–29G`)—backed by cross-model adversarial review (`29H`) and two strictly zero-history clean-room explorations (`29I`). Planned priorities `29A/B/C/D/E/F/G/H/I` are `16/14/12/12/10/12/8/8/8%`, not metered billing shares. Every claim is tagged under the five-tier rubric (**PROVED THEOREM / CONDITIONAL THEOREM / CONJECTURE / NUMERICAL EVIDENCE / OBSTRUCTION OR COUNTEREXAMPLE**). All asymptotic statements rely on the proofs below (uses of the prime number theorem are explicit); [check29.py](../check29.py) and [check29.txt](../check29.txt) provide finite verification only. No unverified international priority is claimed.

**Dependency tracking (Rule 35):** `29B` and `29C` use the definitions and two-level expansion of $R^{(p)}_{h,d}$ from [Round 27](gamma27.md) and the prime-band criterion from [Round 28](gamma28.md); the single-instance reverse-lifting equivalence in `29F` relies on [Round 26 Theorem 26A.1](gamma26.md) (unconditional non-mixed quotient); `29G` uses the meromorphic continuation and pole residues of $G(z)=\sum_{h\ge1}S_{p^h}z^h$ from [Round 28D](gamma28.md); `29A`, `29D`, `29E`, and `29I` are logically self-contained. External inputs include Binet's integral formula, Minkowski's convex-body theorem, Beukers (2006), Fischler–Rivoal (2024, `arXiv:2301.13518` / `arXiv:2301.01158`), and Van Assche–Wolfs (2025, `arXiv:2404.09799v3`).

---

## 1. Track 29A: Non-Geometric Overlapping Scales, Sublinear $\log q=o(M)$ & Effective-Scale Barrier

Let $2\le n_1=N<n_2<\cdots<n_k=M$ be integers and $a_i\in\mathbb Z$ satisfy
$$
A:=\sum_{i=1}^k a_i\ne0,\qquad \prod_{i=1}^k n_i^{a_i}=1\ \Bigl(\Longleftrightarrow \sum_{i=1}^k a_i\log n_i=0\Bigr),\qquad H:=\sum_{i=1}^k|a_i|,
$$
with $T=\sum_{i=1}^k a_i H_{n_i-1}$, reduced positive denominator $q=\operatorname{den}(T)$, error $E=|T-A\gamma|$, and step function $W(x)=\sum_{i:n_i>x}a_i$ ($W(0)=A,\ W(M)=0$).

### 1.1 Abel identity, short-interval LCM bound, and sublinear $\log q=o(M)$ families [PROVED THEOREM]

Summation by parts and Binet's formula yield
$$
T=\sum_{m=1}^{M-1}\frac{W(m)}{m},\qquad \int_1^M\frac{W(x)}{x}\,dx=0,\qquad
|T-A\gamma|\le\frac12\left|\sum_{i=1}^k\frac{a_i}{n_i}\right|+\frac{H}{12N^2}.
$$
For any short interval $[x-\ell+1,x]$ ($1\le\ell\le x$), splitting primes into $p\le\ell$ ($\le\pi(\ell)\log x$) and $p>\ell$ (dividing $\binom{x}{\ell}$, contributing $\le\ell\log(ex/\ell)$) gives
$$
\log\operatorname{lcm}(x-\ell+1,\ldots,x)\le \ell\log\frac{ex}{\ell}+\pi(\ell)\log x.
$$
This produces four explicit overlapping-scale families satisfying $\prod n_i^{a_i}=1,\ A\ne0,\ T-A\gamma\to0$, and $\log q=o(M)$ (breaking Round 28's $2/3$ geometric-scale floor):

1. **Smooth power dipole $(2^a,3^b)$**: taking continued-fraction convergents $a/b$ to $\log_2 3$ gives $\delta=|2^a-3^b|\ll M/\log M$; pairing with $2^u,3^v$ ($u=\lfloor a/3\rfloor,\ v=\lfloor b/2\rfloor$) and clearing factor $C=O((\log M)^2)$ makes $W=0$ on $[n_2,n_3)$, yielding $N\gg M^{1/3}$, $E=O((\log M)^2 M^{-1/3})\to0$, and $\log q=O(M\log\log M/\log M)=o(M)$.
2. **Pell and cubic dipoles**: fixed Pell $x^2-2y^2=1$ with bottom scale $n_1=2$ leaves a nonzero constant error $1-\log 2-\gamma\ne0$ [OBSTRUCTION]; passing to variable $D\to\infty$ in $x^2-Dy^2=1$ (or replacing $H_1$ by $hH_{2^h-1}-(h-1)H_{2^{h+1}-1}$ with $2^h\sim x$) restores $A=1,\ E\to0$, with $\log q=O(\sqrt M)$ via Chebyshev's $\psi(x)\sim x$. Similarly, $x^3-1=(x-1)(x^2+x+1)$ gives $A=-1,H=7,N=x-1,M=x^3$ and $\log q=O(M^{2/3})$.
3. **Square dipole plus lower core (arbitrarily slow in $M$)**: adding $T_\square=H_{x-2}-2H_{x-1}+H_x-H_{x^2-2}+H_{x^2-1}=-\frac{1}{x(x^2-1)}$ to $T_0=H_{t-1}+H_t-H_{w-1}$ ($w=t(t+1),\ x>w+2$) gives $A=1,\ H=9,\ N=t,\ M=x^2$, $E=O(1/t)\to0$, and $\log q\le\psi(w-1)+O(\log x)=O(t^2+\log x)$. Choosing $t=\lfloor(\log x)^2\rfloor$ achieves $\log q=O((\log M)^4)=o(M^\varepsilon)$, slower than any positive power of $M$.

### 1.2 Hidden effective-scale obstruction and universal lower bound [PROVED THEOREM / OBSTRUCTION]

The square-dipole family exposes a decisive trap: **$\log q=o(M)$ alone is not genuine Diophantine progress**, because $M=x^2$ can be inflated by top dipoles while both the analytic error and denominator remain governed by the lower effective scale $N=t$ (primes $\ell\in(w/2,w)$ outside $O(\log x)$ exceptions all divide $q$, forcing $\log q\ge c N^2$). More generally, strengthening the draft $M<2N$ window to arbitrary ratios $M=o(N^{3/2})$:

**Theorem 29A.1 (Universal Effective-Scale Denominator Bound) [PROVED THEOREM].** Let $T=\sum_{i=1}^k a_i H_{n_i-1}$ satisfy $\sum a_i\log n_i=0,\ A\ne0,\ N\ge2,\ M\ge32$ (since $e^{6\gamma}\approx31.92<32$). Put
$$
X:=\min\!\left(\frac{N}{2},\ \frac{|A|\log M}{6H}N\right).
$$
1. For every prime $\ell\in(\sqrt M,X]$, setting $m_i=\lfloor(n_i-1)/\ell\rfloor$ gives $n_i/\ell-1\le m_i<n_i/\ell$ with $n_i/\ell\ge2$, hence $|H_{m_i}-(\log n_i-\log\ell+\gamma)|<2\ell/N$ and $|F(\ell)-A(\gamma-\log\ell)|\le 2\ell H/N<\frac13|A|\log M<|A|(\log\ell-\gamma)$. Thus the exact rational residue $F(\ell)=\sum_{i=1}^k a_i H_{m_i}$ is nonzero with $\operatorname{sgn}(F(\ell))=-\operatorname{sgn}(A)$.
2. Fix any $\alpha\in(0,1/2)$ with $\alpha X>\sqrt M$ and set $J_\alpha:=\lfloor M/(\alpha X)\rfloor$. Every prime $\ell\in(\alpha X,X]$ satisfies $\ell>\sqrt M$ and $\ell>J_\alpha$, so $\gcd(\ell,\Lambda_{J_\alpha})=1$. Since $(m_1(\ell),\dots,m_k(\ell))$ jumps at most $kJ_\alpha$ times on $(\alpha X,X]$, the cleared nonzero integers $B_r=\Lambda_{J_\alpha}F(\ell)$ satisfy $\log|B_r|\le\psi(J_\alpha)+\log H+\log(1+\log J_\alpha)$, bounding the total logarithmic weight of exceptional primes $\ell\nmid q$ on $(\alpha X,X]$ by $(kJ_\alpha+1)(\psi(J_\alpha)+\log H+\log(1+\log J_\alpha))$.
3. Along any family with $kM^2=o(X^3)$ and $kM\log H=o(X^2)$, taking $M\to\infty$ and then $\alpha\to0^+$ yields by the prime number theorem the general effective-scale bound
$$
\log\operatorname{den}(T)\ge (1-o(1))X.
$$
When additionally $H/|A|=O(\log M)$ so that $X\asymp N$ (e.g., fixed $k$, $H/|A|=O(\log M)$, $M=o(N^{3/2})$, and $\log H=o(\sqrt N)$), this gives $\log\operatorname{den}(T)=\Omega(N)$ (Round 30 wording clarification: the direct bound holds in terms of $X$; $\Omega(N)$ requires retaining $H/|A|=O(\log M)$).
*Indispensability of height control (`29H-2` integer-scaling counterexample) [OBSTRUCTION]:* $H/|A|=O(\log M)$ and $M=o(N^{3/2})$ alone do NOT imply $\log q=\Omega(N)$. Setting $T_0=6H_{r^5-1}-5H_{r^6-1}$, $d=\operatorname{den}(T_0)$, and $(a_1,a_2)=(6d,-5d)$ satisfies $k=2$, $A=d$, $H/|A|=11$, $M=N^{6/5}=o(N^{3/2})$, and $X=\Omega(N)$, yet $T=dT_0\in\mathbb Z$ gives $\log\operatorname{den}(T)=0$ (verified in [check29.py](../check29.py)). Thus explicit height control $kM\log H=o(X^2)$ is sharp and necessary. Under such control in genuine overlapping regimes $M\asymp N$, $\log q$ stays linear in $N$, blocking $q|T-A\gamma|\to0$.

---

## 2. Track 29B: Möbius Operator Theory, Unconditional $C_3^{(3)}=163/180$ & All-$k$ Bounds

### 2.1 Continuum limit, Möbius inversion, and Mellin identity [PROVED THEOREM]

Writing $r_i=n_i/M\in(0,1]$, $w(t)=\sum_{r_i>t}a_i$, and $(\mathcal M w)(x)=f(x)=\sum_{j=1}^{\lfloor 1/x\rfloor}w(jx)/j$, exact inversion and Mellin factorization hold for all $x\in(0,1]$ and $\operatorname{Re}s>0$:
$$
w(x)=\sum_{d=1}^{\lfloor 1/x\rfloor}\frac{\mu(d)}{d}f(dx),\qquad
\int_0^1 x^{s-1}f(x)\,dx=\zeta(s+1)\int_0^1 u^{s-1}w(u)\,du.
$$
For any configuration of $k$ distinct scales, first-crossing atomic bands form a lower-triangular staircase matrix with unit diagonal, guaranteeing rank $\ge k$.

### 2.2 Uniform all-$k$ lower bounds and unconditional $C_3^{(3)}=163/180$ [PROVED THEOREM]

> **Draft interception note:** The initial `29B` draft substituted ordinary harmonic numbers $H_{3^{h+1-j}-1}$ for Round 27–28's $R^{(p)}_{h-j,1}$ (losing log cancellation and $U_p$) and left $C_3=163/180$ conditional on an unproved nondegeneracy hypothesis `ND_3` (unconditional bound only $29/36$). Below we prove both results **unconditionally** for the true Round 27–28 family and uncover exact **twin-band collisions** refuting naive global `ND_k`.

Fix an odd prime $p\ge3$ and $k\ge1$, and consider $T_{h,k}=\sum_{j=0}^{k-1}a_j R^{(p)}_{h-j,1}$ with $M=p^{h+1}$, $a_0\ne0$, $A=\sum a_j\ne0$, and $\log(2+\sum|a_j|)=o(M)$. With $U_p(K)=\sum_{1\le i\le K,\,p\nmid i}1/i$, $K_r=\lfloor K/p^r\rfloor$, $b=h+\frac{1}{p-1}$, and $y_j=a_j/a_0$, merging layers gives at $K=\lfloor(M-1)/\ell\rfloor$:
$$
\ell T_{h,k}\equiv \frac{p}{p-1}a_0 b\,F_K\pmod\ell,\qquad
F_K=-U_p(K)+\sum_{r=1}^k D_r U_p(K_r),\qquad \sum_{r=1}^k D_r=1+\frac{A/a_0}{b}.
$$
By Round 28's truncation theorem, $\frac{\log\operatorname{den}T_{h,k}}{M}=1-\sum_{K\ge1:F_K=0}\frac{1}{K(K+1)}+o(1)$. Let $C_k^{(p)}:=\inf\liminf_{h\to\infty}\frac{\log\operatorname{den}T_{h,k}}{M}$.

**Theorem 29B.1 (Universal $p$-tuple bound and sharpened $p=3$ trapping) [PROVED THEOREM].**
1. For every odd prime $p\ge3$ and fixed $k\ge1$: on each $p$-tuple $\{pJ,\dots,pJ+p-1\}$ ($J\ge1$), every $K_r$ ($r\ge1$) is constant while $U_p(K)$ increases strictly, so at most one $K$ per $p$-tuple vanishes (and $1\le K<p$ never vanishes). Hence
$$
C_k^{(p)}\ge 1-\sum_{J=1}^{\infty}\frac{1}{pJ(pJ+1)}
=1-\frac{\psi(1+1/p)+\gamma}{p}=1-\frac{\pi^2}{6p^2}+O(p^{-3}).
$$
For $p=3$ this already upgrades Round 28's $2/3$ lower bound to $\frac{\pi}{6\sqrt 3}+\frac{\log 3}{2}\approx0.851606$.
2. For $p=3$, exact rational verification ([check29.py](../check29.py)) certifies the following **conditional** distinctness properties: (a) all 6 ratios $U_3(K)/U_3(K_1)$ on $\{3..8\}$ are pairwise distinct; (b) **given** any first zero $K_1\in\{3..8\}$, all 18 values of $D_2$ on $\{9..26\}$ are pairwise distinct (and all nonzero for $K_1=3$); (c) **given** $K_1=3$ and any $K_2\in\{9..26\}$, all 54 values of $D_3$ on $\{27..80\}$ are pairwise distinct (valid uniformly for all $k\ge1$ since $K_4=0$ on $\{27..80\}$). Put $T_j:=\sum_{J\ge j}\frac{1}{3J(3J+1)}$. Four exhaustive cases apply:
   - Case 1 (no zero in $\{3..8\}$): loss $\le T_3\approx0.041251$;
   - Case 2 (first zero $K_1\in\{4..8\}$): loss $\le\frac{1}{20}+T_3\approx0.091251$;
   - Case 3 ($K_1=3$ and a zero $K_2\in\{9..26\}$): by (b)–(c), at most one $K_2\in\{9..26\}$ and one $K_3\in\{27..80\}$ vanish, giving loss $\le\frac1{12}+\frac1{90}+\frac1{756}+T_{27}\approx0.09993343$;
   - Case 4 ($K_1=3$ and no zero in $\{9..26\}$): triplet bounds on $J\ge9$ alone bound loss by $\frac1{12}+T_9\approx0.096141<0.09993343$.
   Combining all four cases unconditionally traps $C_k^{(3)}$ for every $k\ge1$:
$$
0.90006657<1-\frac1{12}-\frac1{90}-\frac1{756}-T_{27}
\le C_k^{(3)}\le 1-\sum_{j=1}^{k-1}\frac{1}{3^j(3^j+1)},
$$
so $\lim_{k\to\infty}C_k^{(3)}\in[0.900066,\,0.904063]$, decisively ruling out $C_k^{(3)}\to0$. *(Note: as caught by `29H-2`, the unconditioned claim "at most one zero on $\{9..26\}$" without assuming a prior zero in $\{3..8\}$ is **false**—the explicit choice $D_1=42/55,\ D_2=3303/3080$ kills both $F_9=F_{12}=0$ simultaneously with $A/a_0=\frac{1233b}{3080(b-2)}\ne0$, verified in [check29.py](../check29.py); the conditional four-case split avoids this cleanly.)*

**Theorem 29B.2 (Unconditional exact constant $C_3^{(3)}=163/180$) [PROVED THEOREM].**
For $p=3,\ k=3$, unconditionally without `ND_3`,
$$
C_3^{(3)}=1-\frac{1}{12}-\frac{1}{90}=\frac{163}{180}\approx0.905556.
$$
*Proof sketch:* The upper bound is achieved by $D_1=3/2,\ D_2=-9/280$, giving $y_1=\frac{2-b}{2(b-1)}$, $y_2=\frac{b(271-131b)}{280(b-2)(b-1)}$, $A/a_0=\frac{9b}{280(b-2)}\ne0$, integer weights of height $O(\log h)$, exact cancellation of $K=3,9$, and injective $D_3(b)$ excluding all fixed $K\ge27$ eventually. For the lower bound, four exhaustive cases apply: (i) no zero in $\{3..8\}$ gives loss $\le\sum_{J\ge3}\frac1{3J(3J+1)}<0.0413<\frac{17}{180}$; (ii) a zero $K_1\in\{4..8\}$ gives loss $\le\frac1{20}+\sum_{J\ge3}\frac1{3J(3J+1)}<0.0913<\frac{17}{180}$; (iii) $K_1=3$ and a zero $K_2\in\{9..26\}$ gives the exact identity $A/a_0=-bD_2/(b-2)$, so $A\ne0$ forces $D_2\ne0$ and strict injectivity of $D_3(b)=\frac{1+D_2-b(D_2+1/2)}{b-2}$, preventing any persistent zero at fixed $K\ge27$ and yielding loss $\frac1{12}+\frac1{K_2(K_2+1)}\le\frac{17}{180}$; (iv) $K_1=3$ and no zero in $\{9..26\}$ solves $F_K=0$ on $\{27..35\}$ for $y_2=R_K(b)=-P_K(b)/Q_K(b)$ with $Q_K(b)=2-b/2\ne0$ ($h\ge4$); all 9 rational functions $R_{27},\dots,R_{35}$ are pairwise distinct, so at most one vanishes for large $h$, bounding total loss by $\frac1{12}+\frac1{756}+\sum_{J\ge12}\frac1{3J(3J+1)}<\frac1{12}+\frac1{90}=\frac{17}{180}$. $\square$

**Theorem 29B.3 (Exact twin-band collisions) [OBSTRUCTION / COUNTEREXAMPLE].**
For $U_p$ and $k$ layers, whenever $p^{k+1}\mid K$, both $p\mid K$ and $p\mid\lfloor K/p^r\rfloor$ ($1\le r\le k$) hold, forcing $U_p(\lfloor(K-1)/p^r\rfloor)=U_p(\lfloor K/p^r\rfloor)$ for all $0\le r\le k$, hence $F_{K-1}\equiv F_K$ identically (e.g. for $p=3$: $F_{26}\equiv F_{27}$ at $k=2$; $F_{80}\equiv F_{81}$ and $F_{161}\equiv F_{162}$ at $k=3$). This disproves naive global non-collision (`ND_k`) for $U_p$ while leaving Round 28C's $11/12$ and Theorem 29B.2 intact.

---

## 3. Track 29C: Multi-Base Overlapping Approximants, Exact Limit $1/p$ & Corrected 3-Base Cascades

### 3.1 Exact two-base limit $1/p$ and strict real non-cancellation [PROVED THEOREM]

Fix odd primes $3\le p<q$ with aligned top scales $M_p=p^{h+1}\sim q^{k+1}=M_q$, $\delta=|M_p-M_q|=O(M/\log M)$. Consider $T=aR^{(p)}_{h,1}+cR^{(q)}_{k,1}$ with exact top cancellation $a\frac{p}{p-1}b_p+c\frac{q}{q-1}b_q=0$.
1. **Eventual $A\ne0$ and gap strips**: Strict decrease of $f(x)=\frac{x}{(x-1)\log x}$ ($x>1$) gives $\frac{p}{p-1}b_p=(f(p)+o(1))\log M>\frac{q}{q-1}b_q$ for sufficiently large $M$, hence $A=a+c\ne0$ eventually (an asymptotic statement, not claiming every small finite $h,k$). All aligned primes $\ell\in(M/p,\min(M_p,M_q))$ with $\lfloor(M_p-1)/\ell\rfloor=\lfloor(M_q-1)/\ell\rfloor$ cancel identically; misaligned boundary strips (e.g., $\ell=313$ for $M_3=729,M_5=625$) contribute $O(\delta\log(M/\delta))=o(M)$.
2. **Complete step-monotonicity proof and exact constant $1/p$**: For $K=\lfloor M/\ell\rfloor\ge p$, the normalized limiting residue is $-B_K=\Phi_p(K)-\Phi_q(K)$ with $\Phi_r(K)=(1+\frac1r)H_{\lfloor K/r\rfloor}-\frac1r H_{\lfloor K/r^2\rfloor}$. For any integer $r\ge3$ and $K\ge r$, write $m=\lfloor K/r\rfloor,n=\lfloor K/(r+1)\rfloor,c=\lfloor K/r^2\rfloor,d=\lfloor K/(r+1)^2\rfloor$. The exact step identity
$$
r\bigl(\Phi_r(K)-\Phi_{r+1}(K)\bigr)=(r+1)(H_m-H_n)-(H_c-H_d)+\frac{H_n-H_d}{r+1}
$$
proves $\Phi_r(K)>\Phi_{r+1}(K)$ completely (closing `29H-2`'s gap on draft `29C`'s sketch for $d=0,1$):
   - *Case 0 ($c=d$)*: positive if $m>n$; if $m=n\ge1$ then $n<r\implies d=0$, so $H_n-H_d=H_m>0$.
   - *Case 1 ($d=0,c\ge1$)*: for $r\ge3$, $(r+1)^2<2r^2$ forces $c=1$; on $r^2\le K<r(r+1)$, $(r+1)(H_m-H_n)=\frac{r+1}{r}>1$; on $r(r+1)\le K<(r+1)^2$, $(r+1)(H_m-H_n)=1$ while $H_r/(r+1)>0$.
   - *Case 2a ($d\ge1,c>d$, $x:=K/(r+1)^2\ge7$)*: convexity bounds $H_b-H_a\in(\log\frac{b+1}{a+1},\log\frac{b+1/2}{a+1/2})$ yield $(r+1)(H_m-H_n)>1-\frac1x$ and $H_c-H_d<\frac2r+\frac{1}{x-1/2}$, with margin $\ge 1-\frac17-\frac23-\frac2{13}=\frac{10}{273}>0$.
   - *Case 2b ($1\le x<7$, $r\ge15$)*: $(1+1/15)^2=256/225$ and $d\le6$ force $c=d+1$; for $2\le d\le6$, $(r+1)(H_m-H_n)-(H_c-H_d)>1-\frac{256}{225(d+1)}-\frac{1}{d+1}\ge\frac{194}{675}>0$; for $d=1,c=2$, $m\le2r+4,n\ge2r-2,m\ge n+1$, so $(r+1)(H_m-H_n)+\frac{H_n-H_1}{r+1}\ge\frac{r+1}{2r+4}+\frac{1}{r+1}>\frac12=H_2-H_1$.
   - *Case 2c ($3\le r\le14$, $r\le K<7(r+1)^2\le1575$)*: exhausted in exact rational arithmetic in [check29.py](../check29.py).
   Telescoping gives $-B_K=\Phi_p(K)-\Phi_q(K)>0$ for all $3\le p<q,\ K\ge p$, certifying
$$
\lim_{M\to\infty}\frac{\log\operatorname{den}\bigl(aR^{(p)}_{h,1}+cR^{(q)}_{k,1}\bigr)}{M}=\frac{1}{p}\qquad(3\le p<q),
$$
achieving $1/3$ for $(3,5)$ and smashing Round 28's $11/12$ and $2/3$ barriers.
3. **Non-cancelling real error**: With $A>0$ ($a<0<c$), Round 27's expansion $R^{(p)}_{h,1}-\gamma\sim\frac{p^3(1-p^{-2})b_p}{12M_p^2}=\frac{p(p^2-1)b_p}{12M_p^2}$ (Round 30 correction restoring the omitted $1-p^{-2}$ factor) and top cancellation $|a|\frac{p}{p-1}b_p=|c|\frac{q}{q-1}b_q$ give the exact ratio $|a|E_p/(|c|E_q)\sim\frac{(p-1)^2(p+1)}{(q-1)^2(q+1)}<1$, so $T-A\gamma\sim\frac{|a|b_p}{12M^2}\frac{p}{p-1}[(q-1)^2(q+1)-(p-1)^2(p+1)]>0$ has order $\Theta((\log M)^2/M^2)$ (and analogously for any fixed depths $d,e$). From the first-order denominator asymptotic $\log\operatorname{den}(T)=\frac Mp+o(M)$ alone, one directly obtains $\log(\operatorname{den}(T)|T-A\gamma|)=\frac Mp+o(M)\to+\infty$ (Round 30 clarification: sharper $-2\log M+O(\log\log M)$ remainder claims require a second-order denominator bound) [OBSTRUCTION].

### 3.2 Corrected 3-base cascade and multi-base tree barrier [PROVED THEOREM / OBSTRUCTION]

> **Draft interception note:** Draft `29C` §3.1 wrote $a_pQ_p-a_rA_r=0$ and claimed surviving rate $1/\min(q,pr)$ (claiming $1/11$ for $(3,11,5)$). Because $S^{(p)}_M=H_{M-1}-\frac1p H_{M/p-1}$, the true coefficient of $H_{M/p-1}$ in $R^{(p)}_{h,1}$ is $Q_p+\frac1p A_p$, and $R^{(p)}_{h,1}$ leaves a nonzero $M/p^2$ layer with coefficient $-\frac{1+b_p}{p-1}$.

The corrected 3-base system $a_pA_p+a_qA_q=0,\ a_p(Q_p+\frac1pA_p)-a_rA_r=0$ leaves surviving scales $M/q,M/p^2,M/(pr)$ and yields the rigorous **$\limsup$ upper bound**
$$
\limsup_{M\to\infty}\frac{\log\operatorname{den}(T)}{M}\le\frac{1}{\min(q,p^2,pr)}
$$
(giving $\le1/7$ for $(3,7,5)$, verified in [check29.py](../check29.py), and $\le1/9$—not $1/11$—for $(3,11,5)$; per `29H-2`, promoting this to an exact limit would require a matching 3-base lower-band nonvanishing theorem). Binary $s$-base cascades aligned via Kronecker's theorem prove $\inf_{\text{finite cascades}}\limsup(\log\operatorname{den}T)/M=0$, yet the surviving leaf scale $N_*$ forces parent scale $N_i\le N_*^2$, real error $\gg N_*^{-4}$, and variable-depth clearing height $\prod_{i=1}^{d-1}(p^{2i}-1)\sim p^{d(d-1)}$, maintaining $\operatorname{den}(T)|T-A\gamma|\to+\infty$.

---

## 4. Track 29D: Integer Lattices, Smith Normal Form & Modular Cancellation Thresholds

Let $B\in\mathbb Z^{r_{\mathrm{lin}}\times k}$ be a primitive integer basis of all exact linear constraints (log, moment, exact band), with kernel lattice $\mathcal L=\ker_{\mathbb Z}B$ of rank $m=k-r_{\mathrm{lin}}$, Euclidean covolume $V_L=\sqrt{\det(BB^T)}$, and $h_{\mathrm{lin}}=\log V_L$. For $P\subset(\sqrt M,M-1]$ (per `29H-2`, $\ell=M$ is excluded as it does not divide $\operatorname{lcm}(1,\dots,M-1)$, e.g. $M=5,H_4=25/12$), modular cancellation $F_\ell(a)\equiv0\pmod\ell$ ($v_\ell(T)\ge0$) strictly relaxes $F_\ell(a)=0$.

**Theorem 29D.1 (CRT index, Minkowski bound, and sharp trade-off) [PROVED THEOREM].**
1. With active prime weight $W_{\mathrm{ind}}=\sum_{\ell\in P,\,\bar\phi_\ell\ne0}\log\ell$, $[\mathcal L:\mathcal L_P]=e^{W_{\mathrm{ind}}}$ and Minkowski's theorem yields a nonzero $a\in\mathcal L_P$ with $\log\|a\|_\infty\le(W_{\mathrm{ind}}+h_{\mathrm{lin}})/m+\log C_m$ ($C_m=2V_m^{-1/m}\sim\sqrt{2m/(\pi e)}$).
2. Writing $E_{\mathrm{analytic}}=(2d+2)\log N-\log(kC_d)$, when $m\ge2$, all $\ell\in P$ are active ($W_P=W_{\mathrm{ind}}$), and $A(a)\ne0$, the cleared-product upper bound turns negative iff
$$
W_P>\frac{m}{m-1}\left(\psi(M-1)-E_{\mathrm{analytic}}+\frac{h_{\mathrm{lin}}}{m}+\log C_m\right)\qquad(m\ge2),
$$
while $m=1$ yields zero net gain (height penalty equals denominator saving); if inactive primes occur, the separate terms $W_{\mathrm{ind}}/m-W_P$ must be retained.
3. **Three explicit obstructions [OBSTRUCTION / COUNTEREXAMPLE]**:
   - *Unavoidable $2\sqrt M$ residual in the universal clearing-LCM upper bound*: even after cancelling all first-order primes on $(\sqrt M,M-1]$, $\psi(M-1)-W_{\max}(M)\sim 2\sqrt M$ remains in the universal LCM upper bound (not a deterministic lower bound on individual reduced denominators), blocking all fixed or slow $k$ ($E=O(\log M)$) under Minkowski bounds.
   - *Dense harmonic lattice $\Lambda_M$ Hadamard penalty*: for $n_i=1,\dots,M$, $m=M-\pi(M)-(d+1)$, but Hadamard's bound on primitive moment rows contributes $\sigma_d\psi(M)/m\sim d^2$, defeating the $O(d\log M)$ analytic gain (whether the true Gram determinant beats Hadamard remains [OPEN / CONJECTURE]).
   - *Modular-forced $A=0$ collapse under short-vector height*: if $n_i\in(U,M]$ ($U>M/2$) and $P\subset(M/2,U)$, then every floor equals $1$, so $F_\ell(a)=A(a)\equiv0\pmod\ell$ forces $e^{W_P}\mid A(a)$; combined with $\|a\|_\infty\le R:=C_m\exp((W_{\mathrm{ind}}+h_{\mathrm{lin}})/m)$ and the strict height inequality $kR<e^{W_P}$, $|A(a)|\le kR<e^{W_P}$ forces $A(a)=0$.

Worked cases ($n=(2,3,4,6)$, $b=13$, and a 19-prime 2D Gauss-reduced modular lattice on $R_5,R_4$ with 0/19 survivors) are verified in [check29.py](../check29.py).

---

## 5. Track 29E: Analytic–Arithmetic Compatibility & Exact Bookkeeping

For log-free harmonic forms, $T-A\gamma=-B/2-2\int_0^\infty K(t^2)\frac{t\,dt}{e^{2\pi t}-1}$ with $K(u)=\sum\frac{a_i}{u+n_i^2}$, $B=\sum\frac{a_i}{n_i}$, $\mu_r=\sum\frac{a_i}{n_i^{2r}}$.

**Theorem 29E.1 ($W$-dictionary, exact gain bookkeeping, and compatibility counterexample) [PROVED THEOREM / OBSTRUCTION].**
1. The same step function $W(m)$ simultaneously governs $T$, $K(u)$, $\mu_r$, and $F(\ell)=\sum_{1\le s\le(M-1)/\ell}\frac{W(\ell s)}{s}$, with no purely algebraic implication among positivity, moment vanishing, and band cancellation.
2. With $D=\operatorname{den}(T)$ and $\Delta=\log L_M-\log D\ge0$, $G_D:=-\log|T-A\gamma|-\log D=G_{L_M}+\Delta$. Scalar scaling satisfies $\operatorname{den}(cT)|cT-cAx|=\frac{|c|}{\gcd(D,c)}D|T-Ax|\ge D|T-Ax|$ (zero net Diophantine gain).
3. **Explicit three-property counterexample**: $T=-7H_0+32H_1-16H_3=8/3$ ($A=9$) has strictly positive $K(u)=\frac{9u(u+36)}{(u+1)(u+4)(u+16)}>0$, vanishing moment $\mu_1=0$, and integral scaled value $3T=8\in\mathbb Z$, refuting naive algebraic incompatibility. Adding two nonnegative kernels ($a,c>0,B_p=B_q=0$) yields $|T-A\gamma|=\exp(-\min(E_p,E_q)+o(1))$ (dominated by the weaker exponent).
4. **Classical special kernels [OBSTRUCTION]**: Aptekarev, Rivoal, Hessami Pilehrood, and Van Assche–Wolfs approximants all have quality $\to0$; Sondow's $d_{2n}I_n\to0$ retains real logarithms and requires a fractional-part comparison rather than a Binet bound.

---

## 6. Track 29F: Specific Mixed $E/\text{Э}$ Intersection $F_r(1)=r+\delta$

Let $F_r(z)=e^z\operatorname{Ein}(z)-r(e^z-1)$, $G_r(z)=r+e^zE_1(z)$, $L=zD^2+(1-2z)D+(z-1)$, and $h_r(z)=1+r(z-1)$.

**Theorem 29F.1 (Exact difference, minimal order-3 operator, and single-instance equivalences) [PROVED THEOREM].**
1. $L(F_r)=L(G_r)=h_r$ and $F_r(z)-G_r(z)=e^z(\log z+\gamma-r)$, so $F_r(1)-(r+\delta)=e(\gamma-r)$.
2. The minimal homogeneous linear differential operator of $F_r$ over $\mathbb C(z)$ has exact order $3$: $\mathcal A_r=(h_rD-r)L$, with $z=1$ ordinary and all roots of $h_r=0$ apparent; local ODE regularity gives no obstruction [OBSTRUCTION].
3. For every $r\in\overline{\mathbb Q}$, Beukers (2006) applied to $(1,e^z,e^z\operatorname{Ein}(z))$ proves $1,e,e\operatorname{Ein}(1)$ are $\overline{\mathbb Q}$-linearly independent, so $F_r(1)$ is transcendental. Combined with [Theorem 26A.1](gamma26.md) (for $\Psi_r(z)=F_r(z)-r-z^{-1}f(1/z)$, $\Psi_r/(z-1)$ is never mixed), the following are equivalent for a single fixed $r\in\overline{\mathbb Q}$:
   $$\mathrm{NZ}_r:\ F_r(1)\ne r+\delta \iff \gamma\ne r \iff \text{single-instance FR Conj. 1} \iff \text{single-instance FR Conj. 3}.$$
   No reduction to Conjecture 2 alone works directly because the subtracted coefficient $F_r(1)-r$ is transcendental [OBSTRUCTION].

**Theorem 29F.2 (Quantitative no-go between $E$-measures and Gompertz approximants) [PROVED THEOREM / OBSTRUCTION].**
For $K=\mathbb Q(r),\ d=[K:\mathbb Q]$, Fischler–Rivoal (`arXiv:2301.01158`, Theorem 1, whose general-field exponent is $dN^d$; corrected in Round 30 `30F` from the draft's $3d+\varepsilon$) applied to the closed 3-component $E$-system $(1,e^z,F_r)$ certifies exponent $d\cdot 3^d+\varepsilon$ ($3+\varepsilon,18+\varepsilon,81+\varepsilon$ on $1/2,\sqrt2,2^{1/3}$; for rational $r$, Round 30 `30F` sharpens the single-value exponent to exact $2+\varepsilon$ via `arXiv:2312.12043`). Van Assche–Wolfs (2025, `arXiv:2404.09799v3`, Theorem 1.3) achieve $U_n=\exp(-4n^{3/4}-\frac12n^{1/2}+\frac38n^{1/4})$ with $\log Q_n\sim n\log n$, i.e., quality $4/(n^{1/4}\log n)\to0$ (Aptekarev: $4/(n^{1/2}\log n)\to0$), failing to cross by a factor $\exp((d\cdot 3^d+\varepsilon+o(1))n\log n)\to\infty$.

---

## 7. Track 29G: Nonlinear Global Arithmetic Rigidity & Algebraic Independence of $\{G(p^{2j}z)\}_{j\in\mathbb Z}$

Using [Round 28D](gamma28.md), for any prime $p\ge2$ and $q=p^2$, $G(z)=\sum_{h\ge1}S_{p^h}z^h$ is meromorphic on $\mathbb C$ with a double pole at $z=1$ and simple poles at $z=q^k$ ($k\ge1$) with principal part $\frac{A_k}{1-z/q^k}$, where $A_k=\frac{(p^{2k-1}-1)B_{2k}}{2k}=(-1)^{k-1}\frac{p^{2k-1}-1}{(2\pi)^{2k}}(2k-1)!\,\zeta(2k)$.

### 7.1 Algebraic independence of even-power shifts $\{G(p^{2j}z)\}_{j\in\mathbb Z}$ [PROVED THEOREM]

> **Key breakthrough:** Draft `29G` withdrew its naive single-pole independence attempt after hitting the $z=1$ double pole and the $q$-Pochhammer counterexample $F(z)=\prod_{n\ge1}(1-z/q^n)^{-1}$ (which satisfies $(1-qz)F(qz)-F(z)=0$). Using **Dirichlet-series factorization of the Bernoulli residues**, we obtain a self-contained proof that genuinely bypasses $q$-Pochhammer (verified by independent cross-model audit `29H-3`).

**Theorem 29G.1 (Algebraic independence of $\{G(p^{2j}z)\}_{j\in\mathbb Z}$) [PROVED THEOREM].**
For every prime $p\ge2$, the functions $\{G(p^{2j}z)\}_{j\in\mathbb Z}$ are algebraically independent over $\mathbb C(z)$; in particular, $G(z)$ satisfies no nontrivial algebraic $q$-difference equation over $\mathbb C(z)$ with $q=p^2$.

*Proof:* By $z\mapsto q^m z$ invariance of $\mathbb C(z)$, it suffices to treat $g_j(z)=G(q^j z)$ ($0\le j\le r$). Suppose $P(z,g_0,\dots,g_r)\equiv0$ for a nonzero $P=\sum_{\mathbf e}c_{\mathbf e}(z)X^{\mathbf e}\in\mathbb C[z,X_0,\dots,X_r]$ of maximal total degree $D=\max\{|\mathbf e|:c_{\mathbf e}\not\equiv0\}\ge1$.
1. At $z=q^k$ ($k\ge1$), $q^{k+j}\ge q\ge4>1$, so the double pole at $1$ never enters and each $g_j(z)=A_{k+j}/u+O(1)$ in $u=1-z/q^k$. Setting the $u^{-D}$ coefficient to zero gives $\sum_{|\mathbf e|=D}c_{\mathbf e}(q^k)\prod_{j=0}^r A_{k+j}^{e_j}=0$ ($\forall k\ge1$).
2. Substituting Euler's formula for $B_{2(k+j)}$ and dividing by $(-1)^{(k-1)D}(2\pi)^{-2kD}((2k-1)!)^D$ gives
$$
\sum_{|\mathbf e|=D}\widetilde c_{\mathbf e}(q^k)\,F_{\mathbf e}(k)\prod_{j=0}^r \zeta(2k+2j)^{e_j}=0\qquad(\forall k\ge1),
$$
where $\widetilde c_{\mathbf e}(X)=(-1)^{\sum je_j}(2\pi)^{-2\sum je_j}c_{\mathbf e}(X)\prod_{j=0}^r(p^{2j-1}X-1)^{e_j}$ (nonzero iff $c_{\mathbf e}\not\equiv0$) and $F_{\mathbf e}(k)=\prod_{j=1}^r\prod_{t=0}^{2j-1}(2k+t)^{e_j}\in\mathbb Z[k]$ satisfies $F_{\mathbf e}(k)>0$ ($\forall k\ge1$) and $\deg F_{\mathbf e}\le 2rD$.
3. Put $d_{\max}=\max_{|\mathbf e|=D}\deg\widetilde c_{\mathbf e}$, expand $\widetilde c_{\mathbf e}(X)=\sum_{s=0}^{d_{\max}}\beta_{\mathbf e,d_{\max}-s}X^{d_{\max}-s}$, and let $E_{\max}=\{\mathbf e:|\mathbf e|=D,\ \beta_{\mathbf e,d_{\max}}\ne0\}\ne\emptyset$. Dividing by $q^{d_{\max}k}=p^{2d_{\max}k}$ and expanding $\prod_{j=0}^r\zeta(2k+2j)^{e_j}=\sum_{m\ge1}a_{\mathbf e}(m)m^{-2k}$ yields $\sum_{n=1}^\infty R_n(k)n^{-2k}=0$ ($\forall k\ge1$), where $R_n(k)=\sum_{|\mathbf e|=D}\sum_{0\le s\le d_{\max},\,p^s\mid n}\beta_{\mathbf e,d_{\max}-s}a_{\mathbf e}(n/p^s)F_{\mathbf e}(k)$ has $\deg R_n\le 2rD$ and $|R_n(k)|\le C(1+k)^{2rD}n^{D-1}$.
4. **Discrete tail induction:** If $n\ge1$ is minimal with $R_n\not\equiv0$, then for $2k\ge D+1$,
$$
\sum_{m=n+1}^\infty m^{D-1}\left(\frac nm\right)^{2k}\le \left(\frac{n}{n+1}\right)^{2k}(n+1)^{D-1}\left(1+\frac{n+1}{2k-D}\right),
$$
so multiplying by $(1+k)^{2rD}$ tends to $0$ exponentially as $k\to\infty$, contradicting $R_n\not\equiv0$. Hence $R_n(k)\equiv0$ for all $n\ge1$.
5. **Squarefree extraction and Vandermonde:** Whenever $p\nmid n$, only $s=0$ contributes; setting $k=1$ yields $\sum_{\mathbf e\in E_{\max}}\gamma_{\mathbf e}a_{\mathbf e}(n)=0$ with $\gamma_{\mathbf e}=\beta_{\mathbf e,d_{\max}}F_{\mathbf e}(1)\ne0$. For distinct primes $\ell_1,\dots,\ell_M\ne p$, $a_{\mathbf e}(\ell_1\cdots\ell_M)=\prod_{b=1}^M P_{\mathbf e}(\ell_b^{-2})$ where $P_{\mathbf e}(x)=\sum_{j=0}^r e_j x^j$ are pairwise distinct. Inducting on $M$ via infinitude of primes gives $H_M(y_1,\dots,y_M):=\sum_{\mathbf e\in E_{\max}}\gamma_{\mathbf e}\prod_{b=1}^M P_{\mathbf e}(y_b)\equiv0$ identically. Choosing $x_0$ separating $\{P_{\mathbf e}(x_0)\}$ and evaluating at $y_1=\dots=y_M=x_0$ ($0\le M<|E_{\max}|$) gives a nonsingular Vandermonde system forcing $\gamma_{\mathbf e}=0$, contradiction. $\square$

For $q$-Pochhammer $F(z)$, $|\operatorname{Res}(F;q^k)|\asymp q^{-k(k-3)/2}$ decays rather than carrying $\zeta(2k)$ factors, so no conflict arises. Joint algebraic independence including odd shifts $G(p^{2j+1}z)$ remains open.

### 7.2 Maximal simple-pole ADE criterion, doubly-exponential counterexample & global height barrier [PROVED THEOREM / OBSTRUCTION]

1. **Maximal simple-pole form [PROVED THEOREM]**: Any differential polynomial $P(z,y,\dots,y^{(r)})$ with nonzero maximal simple-pole form $F_P(z,R)\not\equiv0$ cannot annihilate $G$, because $\log|\rho_k|=2k\log(2k)+O(k)\gg\log(q^k)$.
2. **Hypertranscendence counterexamples [OBSTRUCTION]**: Equal-weight cancellation occurs for $P(y)=yy''-2(y')^2$ ($F_P\equiv0$). Fixing draft `29G`'s shrinking-residue example $\tan(e^{e^z})$, the meromorphic function $h(z)=e^{e^z}/\sin z$ satisfies an explicit polynomial ADE over $\mathbb Q$ (certified symbolically in [check29.py](../check29.py)) yet has doubly-exponentially growing residues $|\operatorname{Res}(h;n\pi)|=e^{e^{n\pi}}$. Full hypertranscendence of $G$ remains open.
3. **Shift blindness vs. Hankel sensitivity [PROVED THEOREM / OBSTRUCTION]**: $G_\alpha(z)=G(z)+a_p(\alpha-\gamma)\frac{z}{1-z}$ has identical higher poles and residues for every $\alpha\in\{1/2,\sqrt2,2^{1/3}\}$. The nonlinear Hankel transform $\mathcal A_h=\frac{(h+1)S_{p^h}-hS_{p^{h+1}}}{a_p}-\frac{\log p}{p-1}=\gamma+O(hp^{-2h})$ genuinely detects shifts ($\mathcal A_h^{(\alpha)}\to\alpha$) but has denominator $\exp(O(p^h))$, blocking irrationality.
4. **Global rational determinant discreteness [PROVED THEOREM / OBSTRUCTION]**: A degree-$d$ integer polynomial on rationals of common denominator $B$ yields only $|D|_\infty\ge B^{-d}$; the single-prime counterexample $D_\ell=\ell^{-d}$ is a unit at every $p\ne\ell$ yet $|D_\ell|_\infty\to0$, showing positive-density $p$-adic nonvanishing (Round 26B) cannot substitute for a common global object with all-prime height control.

---

## 8. Track 29I: Zero-History Clean-Room Explorations

1. **29I-1 (Route deduplication) [PROVED THEOREM / OBSTRUCTION]**: Independently re-derived Euler–Maclaurin with rational $\operatorname{atanh}$ log approximants $Q_{n,K,k}$, proving strict one-sidedness $Q_{n,K,k}>\gamma$ for odd $K$ and the balancing obstruction $D_{n,K,k}E_{n,K,k}\sim\exp(cn\log n)\to+\infty$. Archived as deduplicated classical harmonic approximation.
2. **29I-2 (Two structural results) [PROVED THEOREM / OBSTRUCTION]**:
   - **Bernstein log-free master identity and 3-line sign-definite floor**: $\int_0^1 P(t)(\frac{1}{1-t}+\frac{1}{\log t})\,dt=\gamma P(1)+\log M(P)-S(P)$ combined with $\frac12<f(t)<1$ (**note**: `29H-3` intercepted an algebra slip in the source memo's Lemma 1 and repaired it via $F'(u)>0\iff 2\sinh(u/2)>u$ for $u>0$) yields $L_{d+1}|S(P)-P(1)\gamma|\ge\frac12$ for every nonzero log-free $P\in\mathbb Z[t]$ nonnegative on $[0,1]$ (plus $\gamma>79/140$ from $P_5=t^2+t^4+t^5-t^8-t^9$).
   - **Beurling prime axiom-blindness obstruction**: For $t>-\log 2$, replacing primes $2,3$ by $2e^t,3e^t$ defines the Beurling Euler product $\Lambda_t(s)=\zeta(s)\frac{(1-2^{-s})(1-3^{-s})}{(1-(2e^t)^{-s})(1-(3e^t)^{-s})}$ with nonnegative Dirichlet coefficients, simple pole at $s=1$, and normalized Euler–Kronecker constant $\kappa(\Lambda_t)=\gamma+\phi_2(t)+\phi_3(t)$. Using only $\frac12<\gamma<1$ and elementary log bounds (zero decimal digits of $\gamma$), the intermediate value theorem proves $\kappa(\Lambda_t)$ attains all three controls $\{1/2,2^{1/3},\sqrt2\}$, ruling out pure Euler-product/nonnegativity/simple-pole spectral approaches.

---

## 9. Control-Target Table, Track 29H Cross-Model Audit & Literature Positioning

### 9.1 Mandatory four-target control table (Rule 24)

| Track / Mechanism | $\gamma$ | $1/2$ | $\sqrt2$ | $2^{1/3}$ | Discrimination Verdict |
|---|---|---|---|---|---|
| `29A–29E` harmonic approximants | Approximates $A\gamma$, but $D|T-A\gamma|\to\infty$ | Same denominators; linear error | Same denominators; linear error | Same denominators; linear error | Denominators target-independent; no family reaches $D|T-A\tau|\to0$ |
| `29F` $F_r(1)=r+\delta$ | Minimal order 3; $F_\gamma$ non-$E$ | $d=1$, needs $3+\varepsilon$ (`30F`: $2+\varepsilon$); $F_{1/2}(1)\approx1.306$ | $d=2$, needs $18+\varepsilon$ (`30F` fix from $6+\varepsilon$); $F_{\sqrt2}(1)\approx-0.265$ | $d=3$, needs $81+\varepsilon$ (`30F` fix from $9+\varepsilon$); $F_{2^{1/3}}(1)\approx4.8\times10^{-4}$ | No ODE degeneration; Gompertz quality $\to0$ fails all three |
| `29G` higher-pole $q$-diff / ADE | $\{G(p^{2j}z)\}$ alg. indep.; higher poles blind | Identical higher poles/residues | Identical higher poles/residues | Identical higher poles/residues | Higher poles blind to shifts; Hankel $\mathcal A_h\to\alpha$ blocked by height |
| `29I-2` Beurling axioms | $\kappa(\Lambda_0)=\gamma$ | $\exists t_1:\ \kappa(\Lambda_{t_1})=1/2$ | $\exists t_3:\ \kappa(\Lambda_{t_3})=\sqrt2$ | $\exists t_2:\ \kappa(\Lambda_{t_2})=2^{1/3}$ | Pure Euler-product + simple-pole axioms cannot exclude any control |

### 9.2 Track 29H cross-model adversarial review & intercepted draft defects

Nine Wave-1 research sessions and three Wave-2 cross-model audit sessions all completed and were harvested, with every objection resolved under Rule 35:

| Audit | Model | Scope | Verdict & Applied Repairs |
|---|---|---|---|
| `29H-1` | GLM 5.4 (`high`) | `28A–28D`, `26B` & publishability | **`28A–28D` PASS** (independently computed exact reduced denominators up to $h=11,M=531441$, getting $0.9172\to11/12$, and unique zero $K=3$ for $2\le h<200,K\le400$); **`26B` caught a repairable notation bug**: [gamma26.md](gamma26.md) Theorem 26B.1 Part 2 wrote per-prime valuation error $O_{d,m}(\log K_n)$ omitting base $p$ (should be $O_{d,m}(\log_p K_n)$ so weighting by $\log p$ sums to $O_{d,m}(K_n)$), transparently patched in both [gamma26.md](../gamma26.md) and [en/gamma26.md](gamma26.md) (along with distinct-row wording in 26B.2). |
| `29H-2` | Kimi K3.1 Pro (`max`) | `29A–29D` & lead proofs | **`29A` 1a, `29B` 2a/2c/2d, `29C` 3c PASS**; flagged 5 precision fixes all resolved here: (1) `29A` scaling counterexample $T=d(6H_{r^5-1}-5H_{r^6-1})\in\mathbb Z$ and $M\ge32$ threshold, addressed by explicit $kM\log H=o(X^2)$ (e.g. $\log H=o(\sqrt N)$); (2) `29B` 2b counterexample $D_1=42/55,D_2=3303/3080$ ($F_9=F_{12}=0$), addressed via the unconditional 4-case conditional proof; (3) `29C` 3b incomplete draft sketch at $d=0,1$, closed by the complete step-monotonicity proof (Cases 0–2c + `check29.py` $3\le r\le14$ base); (4) `29C` 3d scoped to rigorous $\limsup\le1/\min(q,p^2,pr)$; (5) `29D` tightened to $P\subset(\sqrt M,M-1]$, clarifying $2\sqrt M$ as universal LCM residual and stating $kR<e^{W_P}$ explicitly. |
| `29H-3` | DeepSeek V4.1 Flash (`max`) | `29E–29G`, `29I-2` & Theorem 29G.1 | **Theorem 29G.1, `29E`, `29F` (including `arXiv:2404.09799v3` Theorem 1.3 verification), maximal-pole criterion & $h(z)=e^{e^z}/\sin z$ PASS** (with explicit discrete tail estimate confirming genuine bypass of $q$-Pochhammer); **`29I-2` PASS WITH FIX** (caught Lemma 1 monotonicity direction error, fixed via $2\sinh(u/2)>u$). |

- **Consolidated intercepted draft defects**: `29A` ($M<2N$ restriction & missing $\log H$ hypothesis), `29B` (ordinary harmonic substitution, `ND_3` hypothesis, unconditioned $\{9..26\}$ bullet), `29C` (Lemma 1.1 sketch, omitted $+\frac1pA_p$ & $M/p^2$ layer, $\limsup$ scope), `29D` ($\ell=M$ endpoint), `29G` (withdrawn single-pole attempt & shrinking-residue $\tan(e^{e^z})$), `29I-2` (Lemma 1 monotonicity slip), `26B.1` ($O_{d,m}(\log_p K_n)$ base-$p$ omission). All defects are repaired and anchored by exact checks in [check29.py](../check29.py).

### 9.3 Literature positioning & publishability assessment (Rule 36)

Against Shiu (2016/2024, `arXiv:1607.02863`), Hessami Pilehrood (2007, `arXiv:0708.2771`), Fischler–Rivoal (2024, `arXiv:2301.13518` / `arXiv:2301.01158`), Van Assche–Wolfs (2025, `arXiv:2404.09799v3`), and Sondow (`math/0209070`):
- **Extensions / new applications of known frameworks**: `29D` lattice/congruence thresholds, `29E` bookkeeping, `29F` intersection calibration and $E$-measure comparison, `29I-1` deduplication.
- **Potentially original standalone results (pending direct full-text check of Wu–Chen 2018 & Wu–Yan 2022 and external peer review)**: Round 27–28's arbitrary-depth denominator asymptotic $\log q_{h,d}=\vartheta(M)+O_p(M^{1-\eta})$ together with Round 29's extensions—unconditional $C_2^{(3)}=11/12$, $C_3^{(3)}=163/180$, all-$k$ bound $C_k^{(3)}>0.900066$, exact two-base limit $1/p$ and cascade $\inf\limsup=0$, effective-scale lower bound Theorem 29A.1, and the Bernoulli–Dirichlet algebraic independence theorem 29G.1 for $\{G(p^{2j}z)\}_{j\in\mathbb Z}$. No international priority is claimed prior to full checking of Wu–Chen (2018) and Wu–Yan (2022).
