> [中文](../gamma32.md) | English

# Round 32 — Joint Hermite–Padé Construction & Quantitative Arithmetic Lifting

**This round does NOT prove that the Euler–Mascheroni constant $\gamma$ is irrational or transcendental.** Round 32 executes six research tracks built on Round 31: explicit two-point joint Hermite–Padé approximants (`32A`), finite-precision Stirling-tower rank bounds with Smith saturation (`32B`), multi-point mixed identities and $p$-adic disjointness (`32C`), superlinear Padé orders and unbounded-preimage primitive denominator bounds (`32D`), a universal base-$p$ digit congruence law for Aptekarev sequences (`32E`), dual history-isolated clean-room explorations (`32F`), and cross-provider adversarial audits (`32R`). Every claim is strictly classified under the five-tier taxonomy, and no international priority is claimed without external peer review.

## Summary & Five-Tier Classification

| ID | Main Result | Tier | Dependencies |
|---|---|---|---|
| **32A.1** | Skew-symmetric Lagrange reduction $Ly=\mathbf 1$, $\det L>0$ ($r<\log(9/4)$), and displacement determinant formula for balanced two-point joint Padé | **Proved Theorem** | Self-contained |
| **32A.2** | Positive rising-factorial expansion and all-order positive integral $(-1)^v R_{\infty,n}(1)>0$ for EVERY $v\ge 1$ (strict odd-order nonvanishing) | **Proved Theorem** | 32A.1 |
| **32A.3** | All-term positive factorial decay $R_{0,n}(1)=\exp(-v\log v+O_r(v))$, Mellin–Barnes saddle asymptotic, and scale-invariant relative error $\exp(-4\sqrt{n/3}+O_r(\log n))$ | **Proved Theorem** | 32A.1–32A.2 |
| **32A.4** | Local $(v!)^2$ $p$-adic divisibility on the infinity side (Gauss lemma), archimedean obstruction $|D_n(R_{\infty,n}(1)-R_{0,n}(1))|/(v!)^2\to\infty$, and $r=19/12$ sign-flip counterexample | **Proved Theorem / Obstruction** | 32A.1–32A.3 |
| **32A Data** | Balanced $v=1..12$ ($\log\operatorname{scale}\approx 3.7v^2$, $\log\mathcal L_n^{\mathrm{prim}}$ up to $592.5$) and unbalanced $u+v=12$ diagnostics | **Numerical Evidence** | [check32.py](../check32.py) |
| **32B.1–32B.2** | **Lossless finite-precision rank inequality** for any rank-$c$ integer matrix and Smith-normal-form saturation refinement (exact identity $\|\widetilde M\|_{\wedge^c}=\|M\|_{\wedge^c}/g_M$) | **Proved Theorem** | [31D](gamma31.md) auxiliary matrix $A_N$ |
| **32B.3** | Varying-matrix corollary ($\log\|M_N\|_{\wedge^c}=o(N\log N)\Rightarrow\limsup\le(d-c)/d$) and sharp attaining $c$-row family from $A_N$ ($\log H(M_N)=\log N!+O_m(N)$) | **Proved Theorem** | 32B.1, [31D](gamma31.md) |
| **32C.1** | $2e^2(F_r(2)-G_r(2))-(F_r(4)-G_r(4))=e^4(\gamma-r)$, all-rational-point $p$-adic disjointness, and common-denominator gap | **Proved Theorem / Obstruction** | [31A–B](gamma31.md) |
| **32D.1–32D.2** | Superlinear $N(n)=O(n^\beta)\ (1\le\beta<4/3)$ bounded-preimage bound and **unbounded-preimage** density-1 obstruction for all $N(n)=o(n/\log n)$ | **Proved Obstruction** | [31V](gamma31.md) zero count & real bound |
| **32D.3** | Conditional extension to all $\beta<2$ under $\#\{s\bmod p:B_s\equiv 0\}=O_\delta(p^\delta)$ (empirically $\le 4$ zeros for $p<300$) | **Conditional Theorem / Numerical Evidence** | 32D.1, [31V](gamma31.md) |
| **32E.1–32E.2** | **All-prime ($p\ge 2$), all-index ($n\ge p$)** universal base-$p$ digit congruence law for Aptekarev's $p_n,q_n$ and exact equivalence $v_p(g_n)=v_p(n!)-a\iff 3H_k Q_{d_0}\not\equiv 0\pmod p$ | **Proved Theorem** | [30D](gamma30.md) explicit sums |
| **32F** | Dual clean-room explorations: Vacca series (deduplicated with 31H) and $K(x)=\frac{1}{1-x}+\frac{1}{\log x}$ kernel confined to $\mathbb Q+\log\mathbb Q_{>0}$ (deduplicated with 29I-2) | **Obstruction** | Independent re-proofs |

---

## 32A. Two-Point Joint Hermite–Padé: Explicit Structure, All-Order Sign & Archimedean Obstruction

Fix $r\in\mathbb Q$ and set
$$
F_r(z)=e^z\operatorname{Ein}(z)-r(e^z-1)=\sum_{k=1}^\infty\frac{H_k-r}{k!}z^k,\qquad
G_r(z)=r+e^z E_1(z)\sim r+\sum_{j=0}^\infty(-1)^j j!\,z^{-j-1}.
$$
For $u,v\ge 1$ and $n=u+v$, we seek a monic polynomial $Q_n(z)=\sum_{i=0}^n q_i z^i$ ($q_n=1$) and polynomials $A_n,B_n$ of degree $\le n$ satisfying
$$
R_{0,n}(z):=Q_n(z)F_r(z)-A_n(z)=O(z^{n+1+u})\quad(z\to 0),\qquad
R_{\infty,n}(z):=Q_n(z)G_r(z)-B_n(z)=O(z^{-v-1})\quad(z\to\infty).
$$
Since $F_r(1)-G_r(1)=e(\gamma-r)$, assuming $\gamma=r$ gives $A_n(1)-B_n(1)=R_{\infty,n}(1)-R_{0,n}(1)$. We analyze the balanced case $u=v$ ($n=2v$, $K=\{2v+1,\dots,3v\}$) in full and test unbalanced splits numerically.

### Theorem 32A.1 (Algebraic Reduction, Full Rank & Displacement Determinant) [Proved Theorem]

Put $D(x):=\sum_{i=0}^n q_i x^{\underline i}$ (monic of degree $2v$).

1. Infinity orthogonality $R_{\infty,n}(z)=O(z^{-v-1})$ holds iff $\int_0^\infty e^{-t}t^j Q_n(-t)\,dt=j!\,D(-1-j)=0$ for $0\le j<v$, i.e., $D(x)=(x+1)_v P(x)$ with $P$ monic of degree $v$.
2. Zero-side vanishing $[z^k](Q_n F_r)=0$ ($k\in K$) holds iff $(H_k-r)D(k)-D'(k)=0$ ($k\in K$). In Lagrange coordinates
   $$
   P(x)=T(x)+\sum_{i\in K} y_i\frac{T(x)}{x-i},\qquad T(x):=\prod_{j\in K}(x-j),
   $$
   this is equivalent to the $v\times v$ linear system $Ly=\mathbf 1$ with skew-symmetric off-diagonal entries $L_{ij}=-1/(i-j)$ ($i\ne j$) and diagonal
   $$
   L_{ii}=H_i-r-\sum_{a=1}^v\frac{1}{i+a}-\sum_{j\in K\setminus\{i\}}\frac{1}{i-j}
   =2H_i-H_{i+v}-H_{i-2v-1}+H_{3v-i}-r.
   $$
3. For every $v\ge 1$ and $r<\log(9/4)\approx 0.8109$, $L_{ii}$ strictly decreases in $i\in K$, and
   $$
   \min_{i\in K} L_{ii}=H_{3v}-H_{v-1}-(H_{4v}-H_{3v})-r>\log\frac94-r+\frac{1}{3v}=:c_0+\frac{1}{3v}>0.
   $$
   Thus $\operatorname{sym}(L)=\frac12(L+L^T)\succeq(c_0+\frac{1}{3v})I_v\succ 0$, giving $\det L>0$, $\|L^{-1}\|_2\le c_0^{-1}$, and a unique monic joint Padé polynomial $Q_n$.
4. With $X=\operatorname{diag}(i)_{i\in K}$, the displacement identity $LX-XL=\mathbf 1\mathbf 1^T-I$ yields $(xI-X)L+I=L(xI-X)+\mathbf 1\mathbf 1^T$, hence (by polynomial continuation at $K$)
   $$
   P(x)=\frac{\det\bigl((xI-X)L+I\bigr)}{\det L}=T(x)\frac{\det\bigl(L+(xI-X)^{-1}\bigr)}{\det L}.
   $$

**Proof sketch.** Direct integration yields (1). Using $\left.\frac{d}{dx}x^{\underline i}\right|_{x=k}=k^{\underline i}(H_k-H_{k-i})$ gives $k![z^k](Q_n F_r)=(H_k-r)D(k)-D'(k)$, and differentiating the Lagrange expansion gives $P(i)=y_i T'(i)$ and $P'(i)/T'(i)=1+y_i\sum_{j\ne i}\frac1{i-j}+\sum_{j\ne i}\frac{y_j}{i-j}$ without assuming $y_i\ne 0$, proving (2). Consecutive differences $L_{i+1,i+1}-L_{ii}<0$ place the minimum at $i=3v$, where separating $\frac{1}{3v}$ and applying integral comparison gives (3). The matrix determinant lemma on $L(xI-X)+\mathbf 1\mathbf 1^T$ gives (4). $\square$

### Lemma 32A.2 (All-Order Positive Integral & Strict Odd-Order Nonvanishing) [Proved Theorem]

Assume $r<\log 2\approx 0.6931$. For **every** integer $v\ge 1$, expanding $(-1)^v P(-u)=\sum_{j=0}^v c_j (u)_j$ in the rising-factorial basis yields $c_j>0$ for all $0\le j\le v$, and
$$
(-1)^v R_{\infty,n}(1)=v!\sum_{j=0}^v c_j\int_0^\infty\frac{e^{-y}y^{v+j}}{(1+y)^{v+1}}\,dy>0.
$$
Combined with $R_{0,n}(1)>0$ below, $R_{\infty,n}(1)-R_{0,n}(1)<0$ holds strictly for **every odd** $v\ge 1$.

**Proof.** Setting $x=-u$ in Theorem 32A.1(4) gives $(-1)^v P(-u)=\det(uI+C)$ with $C:=X-L^{-1}$. Since $r<\log 2$, Theorem 32A.1(3) gives $\min_i L_{ii}>\log(9/8)+\frac{1}{3v}>\frac{1}{v+2}$ for every $v\ge 1$ (as $\log(9/8)>1/9$ and $\frac{1}{v+2}-\frac{1}{3v}\le\frac19\iff 3(v-2)^2+6\ge 0$). Hence $\|L^{-1}\|_2<v+2$, so every eigenvalue $\lambda$ of $C$ satisfies $\operatorname{Re}\lambda\ge 2v+1-\|L^{-1}\|_2>v-1$. Factoring $\det(uI+C)$ over $\mathbb R$ into linear factors $(u+\lambda)$ ($\lambda>v-1$) and conjugate quadratic factors $(u+\lambda)(u+\bar\lambda)$ ($\operatorname{Re}\lambda>v-1$) and applying
$$
(u+\lambda)(u)_j=(u)_{j+1}+(\lambda-j)(u)_j,\qquad
(u+\lambda)(u+\bar\lambda)(u)_j=(u)_{j+2}+(2\operatorname{Re}\lambda-2j-1)(u)_{j+1}+|\lambda-j|^2(u)_j
$$
(with $j\le v-1$ for linear and $j\le v-2$ for quadratic steps) inductively proves every $c_j>0$. Substituting $u=1-s$ in the Mellin–Barnes integral of Theorem 32A.3 gives $(-1)^v R_{\infty,n}(1)=\sum_{j=0}^v c_j\frac{1}{2\pi i}\int_{c-i\infty}^{c+i\infty}\Gamma(v+1-u)\Gamma(u)\Gamma(u+j)\,du$ ($0<c<1$). Mellin inversion of the Beta integral gives $\frac{v!}{(1+1/y)^{v+1}}=\frac{1}{2\pi i}\int\Gamma(u)\Gamma(v+1-u)y^u\,du$; multiplying by $e^{-y}y^{j-1}$ and integrating over $(0,\infty)$ yields the claimed positive integral. $\square$

### Theorem 32A.3 (Archimedean Asymptotics & Scale-Invariant Relative Error) [Proved Theorem]

Fix $r\in\mathbb Q$ with $r<\log 2$. Denote by $\|\cdot\|_1$ the Schatten trace norm and $\|\cdot\|_2$ the operator norm.

1. **Zero-side positivity & factorial decay.** For every integer $k>3v$, $A(k):=L+W_k$ ($W_k=\operatorname{diag}(1/(k-i))_{i\in K}\succ 0$) is strictly accretive ($\operatorname{sym}(A(k))\succeq c_0 I_v$), so $D(k)>0$ and $(A(k)^{-1})_{ii}>0$. Logarithmic differentiation gives
   $$
   \frac{(H_k-r)D(k)-D'(k)}{D(k)}=H_k-r-\sum_{a=1}^v\frac{1}{k+a}-\sum_{i\in K}\frac{1}{k-i}+\operatorname{tr}(A(k)^{-1}W_k^2)>0,
   $$
   since the first four terms increase with $k$ and exceed $\log\frac{(3v+2)(3v+1)}{(v+1)(4v+1)}-r\ge\log 2-r>0$ at $k=3v+1$. Thus $R_{0,n}(1)>0$. Using $|\det(I+X)|\le\exp(\|X\|_1)$ and $\|AB\|_1\le\|A\|_2\|B\|_1$ gives $1\le\det(I+L^{-1}W_k)\le\exp((\log v+1)/c_0)=O(v^{1/c_0})$, and comparing with $b_k=(k+v)^{2v}/k!$ yields
   $$
   R_{0,n}(1)=\exp\bigl(-v\log v+O_r(v)\bigr)>0.
   $$
2. **Mellin–Barnes saddle asymptotic.** With $a=\sqrt{2v/3}$,
   $$
   (-1)^v R_{\infty,n}(1)=(1+o_r(1))\frac{\sqrt a}{2\sqrt\pi}\Gamma(v-a)\Gamma(1+a)^2|P(-1-a)|
   =\exp\!\left(2v\log v+\Bigl(\log\frac{27}{4}-2\Bigr)v-2\sqrt{\frac{2v}{3}}+O_r(\log v)\right).
   $$
   Hence $R_{\infty,n}(1)-R_{0,n}(1)\ne 0$ with sign $(-1)^v$ for every odd $v\ge 1$ and all sufficiently large even $v$.
3. **Scale-invariant relative error.** From $Q_n(1)=e^{-1}\sum_{k\ge 0}D(k)/k!$,
   $$
   \frac{|R_{\infty,n}(1)-R_{0,n}(1)|}{|Q_n(1)|}=\exp\!\left(-4\sqrt{\frac{2v}{3}}+O_r(\log v)\right)=\exp\!\left(-4\sqrt{\frac{n}{3}}+O_r(\log n)\right).
   $$

**Proof sketch.** (2) Substituting $(1+t)^{-1}=\frac{1}{2\pi i}\int\Gamma(s)\Gamma(1-s)t^{-s}\,ds$ ($0<\operatorname{Re}s<1$) into $R_{\infty,n}(1)=\int_0^\infty\frac{e^{-t}}{1+t}Q_n(-t)\,dt$ cancels $\Gamma(s)$ and gives $R_{\infty,n}(1)=\frac{1}{2\pi i}\int_{c-i\infty}^{c+i\infty}\Gamma(s+v)\Gamma(1-s)^2 P(s-1)\,ds$ ($-v<c<1$). Shift to $c=-a$ ($a<v$ for all $v\ge 1$), set $s=-a+it$, $x=-1-a+it$, $W(t)=\operatorname{diag}(1/(x-i))$, $M(t)=L+W(t)$. For $v\ge 3$, $c_1:=\log(9/4)-r-\frac{1}{2v+2+a}\ge\log(9/8)-\frac{1}{8+\sqrt 2}>0.011>0$, so $\|M(0)^{-1}\|_2\le c_1^{-1}$, while $\|W(t)\|_1<\log(3/2)$ for all $t\in\mathbb R$; applying $|\det(I+X)|\le\exp(\|X\|_1)$ to $L^{-1}W(t)$ and $-M(0)^{-1}W(0)$ yields $\exp(-\log(3/2)/c_1)\le\det M(0)/\det L\le\exp(\log(3/2)/c_0)$ and $|\det M(t)/\det L|\le\exp(\log(3/2)/c_0)$ uniformly in $t$. Under $t=\sqrt a\,u$, $|\det(I+X)-1|\le\exp(\|X\|_1)-1$ and $\|W(t)-W(0)\|_1\le|t|/(4v)$ give $\det M(t)/\det M(0)=1+O_r(|u|v^{-3/4})$, while $\phi'(0)t=O_r(a^{-1/2}|u|)$ and cubic Gamma error $O(|t|^3/a^2)=O(a^{-1/2}|u|^3)$ vanish pointwise. Globally, integral comparison gives $|\Gamma(1+a-it)/\Gamma(1+a)|^2\le\exp(-(a+1)g(|t|/(a+1)))$ with $g(w)=2w\arctan w-\log(1+w^2)$: for $0\le w\le 1$, $g(w)\ge w^2/2$ beats product growth $\le\exp(t^2/(12v))$; for $w\ge 1$, $(a+1)g(w)\ge(\frac\pi 2-\log 2)|t|>0.877|t|$ while $\log(1+y^2)\le y$ bounds product growth by $\exp(\frac12\log(3/2)|t|)<\exp(0.203|t|)$, leaving net exponential decay $\le C_r\exp(-0.674|t|)$. Dominated convergence yields the prefactor, and Stirling expansion (with exact cancellation of $a\log v$ and $a\log(3/2)$) gives the logarithmic scale.

(3) On $0\le k<v/4$ (large $v$), $\operatorname{sym}(L+W(k))\succeq(c_0-\frac{4}{7v})I_v\succ 0$, so all $D(k)$ share sign $(-1)^v$ with $\Theta_r(1)$ determinant ratio, peaking at $k\sim\sqrt{2v/3}$ with log-sum $2v\log v+(\log(27/4)-2)v+2a+O_r(\log v)$. For $k\ge v/4$, $\|y\|_2\le\sqrt v/c_0$ yields $|D(k)|/k!\le(1+v^{3/2}/c_0)(k+3v)^{2v}/k!$, summing to $\le\exp(\frac74 v\log v+O_r(v))$, negligible. $\square$

### Theorem 32A.4 (Local $(v!)^2$ Divisibility & Archimedean Obstruction) [Proved Theorem / Obstruction]

1. **Local $(v!)^2$ divisibility (Proved Theorem).** If $D_n\in\mathbb Z_{>0}$ clears denominators of $Q_n(z)$ ($D_n Q_n\in\mathbb Z[z]$), then $D_n D(x)\in\mathbb Z[x]$. Since $(x+1)_v\in\mathbb Z[x]$ is monic and divides $D_n D(x)$ in $\mathbb Q[x]$, Euclidean division in $\mathbb Z[x]$ gives $D_n P(x)\in\mathbb Z[x]$. Hence for all $j\ge v$,
   $$
   D_n\cdot j!D(-1-j)=(-1)^v(v!)^2\frac{j!}{v!}\binom jv\bigl(D_n P(-1-j)\bigr)\in(v!)^2\mathbb Z.
   $$
   When $D_n$ also clears $B_n(1)$, evaluating the Laurent identity at $z=1$ in $\mathbb Q_p$ gives $D_n(Q_n(1)(r+U_p)-B_n(1))\in(v!)^2\mathbb Z_p$ for every prime $p$.
2. **Archimedean obstruction (Proved Obstruction).** Since $q_n=1$, every nonzero integer scaling $D_n Q_n\in\mathbb Z[z]$ satisfies $|D_n|\ge 1$. Even after dividing by the full infinity-side factor $(v!)^2$ (which $A_n(1)$ does not share), Theorem 32A.3 implies
   $$
   \frac{|D_n(R_{\infty,n}(1)-R_{0,n}(1))|}{(v!)^2}\ge\frac{|R_{\infty,n}(1)|-R_{0,n}(1)}{(v!)^2}
   =\exp\!\left(v\log\frac{27}{4}-2\sqrt{\frac{2v}{3}}-O_r(\log v)\right)\longrightarrow+\infty.
   $$
   Moreover, the scale-invariant relative error $\exp(-4\sqrt{n/3}+O_r(\log n))$ is strictly slower than single-point Euler Padé ($\exp(-4\sqrt n)$). Empirically (**Numerical Evidence**, [check32.py](../check32.py)), for $r=1/2, v=1..12$ both $\log D_n$ and the primitive 30A form $\log\mathcal L_n^{\mathrm{prim}}$ grow quadratically as $\approx 3.7v^2$ (reaching $537.2$ and $592.5$ at $v=12$) due to $\operatorname{num}(\det L)$; unbalanced splits $u+v=12$ likewise diverge across all $u=1..11$.
3. **Sign-flip counterexample beyond $r<\log(9/4)$ (Obstruction).** For $n=2,u=v=1$ and $r\in\mathbb Q\setminus\{19/12\}$, the unique monic solution is $Q_r(z)=a_r+b_r z+z^2$ with $a_r=b_r-2$, $b_r=\frac{12r-7}{19-12r}$, and (correcting `Round 32R`'s draft constant term $+1-s\to -s$)
   $$
   R_{\infty,2}(1)=(2s-1)b_r-s,\qquad s:=\int_0^\infty\frac{e^{-t}}{1+t}\,dt=\delta\approx 0.596347>\frac12.
   $$
   Thus $R_{\infty,2}(1)=(7-33s)/19<0$ at $r=0$, whereas $R_{\infty,2}(1)\to+\infty$ as $r\uparrow 19/12$ and $R_{\infty,2}(1)\to-\infty$ as $r\downarrow 19/12$ (inconsistent at $r=19/12$).

---

## 32B. Finite-Precision Stirling-Tower Rank Bounds, Smith Saturation & Attaining Family

Continuing [31D](gamma31.md), fix $m\ge 0$, $d=m+2$, $L_N=\operatorname{lcm}(1,\dots,N)$, and $\mathbf V_p=(1,V_{p,0},\dots,V_{p,m})^t\in\mathbb Z_p^d$ (entry $0$ identically $1$). From 31D, the explicit integer matrix $A_N:=L_N^m P_N(1)\in\mathbb Z^{d\times d}$ satisfies $\det A_N=\pm L_N^{md}(N!)^d\ne 0$, $\|A_N\|_\infty\le N!\exp(O_m(N))$, and $A_N\mathbf V_p\equiv\mathbf 0\pmod{p^{d v_p(N!)}}$ in $\mathbb Z_p^d$ for every prime $p$.

### Theorem 32B.1 (Lossless Finite-Precision Rank Inequality) [Proved Theorem]

Let $M\in\mathbb Z^{c\times d}$ ($1\le c<d$) be any integer matrix of rank $c$ satisfying $M\mathbf V_p\equiv\mathbf 0\pmod{p^{a_p}}$ in $\mathbb Z_p^c$ ($a_p\in\mathbb Z_{\ge 0}$). With $\|M\|_{\wedge^c}:=\max_{|I|=c}|\det M_I|$ and $H(M):=\max_{i,j}|M_{ij}|$, every $N\ge 1$ satisfies
$$
\sum_p\min\bigl(a_p,\,d v_p(N!)\bigr)\log p
\le (d-c)\log N!+\log\|M\|_{\wedge^c}+O_m(N)
\le (d-c)\log N!+c\log H(M)+O_m(N).
$$

**Proof.** By Steinitz exchange, adjoin $d-c$ rows of $A_N$ to $M$ to obtain a nonsingular integer matrix $B\in\mathbb Z^{d\times d}$ with $\Delta:=\det B\in\mathbb Z\setminus\{0\}$. For each prime $p\le N$, set $b_p:=\min(a_p,d v_p(N!))$. Because entry $0$ of $\mathbf V_p$ is $1$, replacing column $0$ of $B$ by $B\mathbf V_p$ preserves $\det B$ in $\mathbb Z_p$ while making column $0$ divisible by $p^{b_p}$; hence $p^{b_p}\mid\Delta$ in $\mathbb Z$ (without any primitivity or mod-$p$ full-rank assumption on $M$), giving $\log|\Delta|\ge\sum_p b_p\log p$. Laplace expansion along $M$ plus Hadamard on the complementary $(d-c)\times(d-c)$ block of $A_N$ yields $|\Delta|\le\binom dc\|M\|_{\wedge^c}(d-c)^{(d-c)/2}(N!\exp(O_m(N)))^{d-c}$, and $\|M\|_{\wedge^c}\le c^{c/2}H(M)^c$. Taking logarithms completes the proof. $\square$

### Theorem 32B.2 (Smith-Normal-Form Saturation Refinement) [Proved Theorem]

Write the Smith normal form $M=U[S\mid 0]W$ ($U\in\mathrm{GL}_c(\mathbb Z)$, $W\in\mathrm{GL}_d(\mathbb Z)$, $S=\operatorname{diag}(s_1,\dots,s_c)$, $1\le s_1\mid\cdots\mid s_c$), so $g_M=\prod_{i=1}^c s_i=\det S$. Setting $\widetilde M:=[I_c\mid 0]W\in\mathbb Z^{c\times d}$ gives $M=US\widetilde M$, $g_{\widetilde M}=1$, and the exact Cauchy–Binet identity $\|\widetilde M\|_{\wedge^c}=\|M\|_{\wedge^c}/g_M$. From $S(\widetilde M\mathbf V_p)=U^{-1}(M\mathbf V_p)\equiv\mathbf 0\pmod{p^{a_p}}$ and $s_i\mid s_c$, we obtain $\widetilde M\mathbf V_p\equiv\mathbf 0\pmod{p^{\max(0,a_p-v_p(s_c))}}$. Applying Theorem 32B.1 to $\widetilde M$ yields
$$
\sum_p\min\bigl(\max(0,\,a_p-v_p(s_c)),\,d v_p(N!)\bigr)\log p
\le (d-c)\log N!+\log\|M\|_{\wedge^c}-\log g_M+O_m(N).
$$
This resolves `Round 32J`'s singular-matrix critique (e.g., $[[1,1],[1,1]]$ has rank $1$ and $g=1$): saturation subtracts $\log g_M$ on the RHS at the exact local cost $v_p(s_c)$ on the LHS.

### Proposition 32B.3 (Varying-Matrix Corollary & Sharp Attaining Family) [Proved Theorem]

1. For any rank-$c$ sequence $M_N\in\mathbb Z^{c\times d}$ with $\log\|M_N\|_{\wedge^c}=o(N\log N)$,
   $$
   \limsup_{N\to\infty}\frac{\sum_p\min(a_p(N),d v_p(N!))\log p}{d\log N!}\le\frac{d-c}{d}.
   $$
2. **Attaining family:** Taking $M_N$ to be any $c$ rows of $A_N=L_N^m P_N(1)$ gives $\operatorname{rank}(M_N)=c$ and $a_p(N)=d v_p(N!)$ for all $p$, so $\mathrm{LHS}=d\log N!$. Substituting $M_N$ back into Theorem 32B.1 immediately forces the two-sided height asymptotic
   $$
   c\log N!-O_m(N)\le\log\|M_N\|_{\wedge^c}\le c\log H(M_N)+O_m(1)\le c\log N!+O_m(N),
   $$
   so $\log H(M_N)=\log N!+O_m(N)$ and $\mathrm{RHS}=(d-c)\log N!+c\log N!+O_m(N)=\mathrm{LHS}+O_m(N)$. Hence Theorem 32B.1 is tight up to $O_m(N)$, and any universal upper bound $\alpha\log N!+\beta\log H(M)+O_m(N)$ must satisfy $\alpha+\beta\ge d$.

**Open gap:** No mechanism is known to deduce congruences beating $(d-c)/d$ with $\log H(M_N)=o(N\log N)$ from $\gamma=r\in\mathbb Q$.

---

## 32C. Multi-Point Mixed Identity & $p$-Adic Disjointness

### Proposition 32C.1 [Proved Theorem / Obstruction]

1. **Identity (Proved Theorem).** For real $z>0$, $F_r(z)-G_r(z)=e^z(\gamma+\log z-r)$, eliminating $\log 2$ via
   $$
   2e^2\bigl(F_r(2)-G_r(2)\bigr)-\bigl(F_r(4)-G_r(4)\bigr)=e^4(\gamma-r).
   $$
2. **All-point $p$-adic disjointness (Proved Obstruction, continuing 31A–B).** Over $\mathbb C_p$, $F_r(z)$ converges iff $|z|_p<\rho_p:=p^{-1/(p-1)}$, while $f(1/z)=\sum_{n\ge 0}(-1)^n n!z^{-n}$ converges iff $|z|_p>\rho_p$ (both diverge on $|z|_p=\rho_p$). Thus no rational point $z\in\mathbb Q^\times$ admits simultaneous convergence at any prime. Specifically for $z\in\{2,4\}$: at $p=2$, $|2|_2=1/2=\rho_2$ (both diverge) and $|4|_2=1/4<1/2$ (only $F_r(4)$ converges); for all odd $p\ge 3$, $|2|_p=|4|_p=1>\rho_p$ (only $f(1/2),f(1/4)$ converge).
3. **Common-denominator gap (Obstruction, summarizing `Round 32C`).** Evaluating a joint two-point Padé polynomial $Q_n$ at $z=2,4$ clears denominators simultaneously, but yields neither height-relative $o(q^{-1})$ smallness nor elimination of the transcendental factors $e^2,e^4$.

---

## 32D. Superlinear Padé Orders & Unbounded-Preimage Primitive Denominators

Using [31V](gamma31.md)'s notation $Y_{n,N}=(E_n(0)-U_N/B_N)/(A_n/n!)=H_n-(C_n+n!U_N/B_N)/A_n$, the results below inherit 31V's three proved inputs: (i) $A_s,B_s\bmod p$ have period dividing $p$ with $O(p^{2/3})$ zeros per period for odd $p$; (ii) $v_p(Y_{n,N})=-1$ for $\sqrt n<p\le n$ unless $p\mid A_n B_N\operatorname{num}(H_{\lfloor n/p\rfloor})$; (iii) $|Y_{n,N}-\gamma|\ge\exp(-4\sqrt N-O(\log N))$ once $4\sqrt N\le\frac12 n\log n$.

### Theorem 32D.1 (Superlinear Extension, $1\le\beta<4/3$) [Proved Obstruction, depending on 31V]

If $N(n)\to\infty$ satisfies $N(n)\le C_1 n^\beta$ ($1\le\beta<4/3$) with uniformly bounded preimage multiplicity $\#\{n:N(n)=m\}\le M_0$, then on a set of natural density $1$,
$$
\log\operatorname{den}(Y_{n,N})\ge(1-o(1))n,\qquad
\operatorname{den}(Y_{n,N})|Y_{n,N}-\gamma|\ge\exp\bigl((1-o(1))n\bigr),
$$
with at most $O_\varepsilon(X^{\beta-1/3})$ exceptions in $[X,2X)$ for each fixed $\varepsilon>0$.

**Proof.** On $[X,2X)$, $A_n$, $p\le X^{2/3}$, and $\operatorname{num}(H_{\lfloor n/p\rfloor})$ contribute total exceptional prime weight $O(X^{5/3})$ as in 31V. Bounded preimage multiplicity and period-$p$ zero counts bound the $B_{N(n)}$ weight by $\ll M_0\sum_{p\le 2X}(1+X^\beta/p)p^{2/3}\log p=O(X^{\beta+2/3})$. By Markov's inequality, at most $O_\varepsilon(X^{\beta-1/3})$ indices in $[X,2X)$ lose $\ge\varepsilon X/2$ weight; summing dyadic blocks gives $O_\varepsilon(T^{\beta-1/3})=o(T)$ since $\beta<4/3$, and diagonalizing over $\varepsilon=1/k$ yields natural density $1$. Finally $4\sqrt{N(n)}=O(n^{\beta/2})=o(n)\ll n\log n$ gives the second bound. $\square$

### Theorem 32D.2 (Unbounded-Preimage Theorem for $N(n)=o(n/\log n)$) [Proved Obstruction, depending on 31V]

Drop the bounded-preimage assumption completely. For **any** sequence $N(n)\to\infty$ with $N(n)=o(n/\log n)$, both density-$1$ bounds of Theorem 32D.1 hold, with at most $O_\varepsilon(X^{2/3})$ exceptions in $[X,2X)$ for each fixed $\varepsilon>0$.

**Proof.** From $B_N=N!\sum_{j=0}^N\binom Nj/j!\le N!e^{2\sqrt N}$, we have pointwise $\sum_{p\mid B_{N(n)}}\log p\le\log B_{N(n)}\le N(n)\log N(n)+2\sqrt{N(n)}=o(n)$. Hence for any fixed $\varepsilon>0$ and all sufficiently large $X$, the $B_{N(n)}$ deficit is uniformly $<\varepsilon X/4$ for **every** $n\in[X,2X)$. Any index losing $\ge\varepsilon X/2$ total weight must therefore lose $\ge\varepsilon X/4$ from the $A_n$, $p\le X^{2/3}$, and $H_{\lfloor n/p\rfloor}$ parts, whose combined weight on $[X,2X)$ is $O(X^{5/3})$ independently of $N(n)$, yielding at most $O_\varepsilon(X^{2/3})$ failures. $\square$

**Remark 32D.3 (Conditional Threshold & Numerical Evidence) [Conditional Theorem / Numerical Evidence].** If $\#\{s\bmod p:B_s\equiv 0\pmod p\}=O_\delta(p^\delta)$ for every $\delta>0$, the proof extends to all $\beta<2$, matching the real-side threshold $4\sqrt N\ll n\iff N=o(n^2)$. Empirically ([check32.py](../check32.py)), $\max\text{zeros}(A_s,B_s\bmod p)\le 4$ across $5\le p<300$; sparse subsequences remain unexcluded.

---

## 32E. Universal Base-$p$ Digit Congruence Law for Aptekarev Sequences

With [30D](gamma30.md)/[31C](gamma31.md) notation, $w_{n,i}=\binom ni^2\prod_{j=1}^i(n+j)$, $h_{n,i}=H_{n+i}+2H_{n-i}-2H_i$, $Q_n=q_n/n!=\sum_{i=0}^n w_{n,i}\in\mathbb Z$, $P_n=p_n/n!=\sum_{i=0}^n w_{n,i}h_{n,i}\in\mathbb Q$, and $g_n=\gcd(p_n,q_n)$.

### Theorem 32E.1 (Universal Base-$p$ Digit Congruence Law) [Proved Theorem]

For **every prime $p\ge 2$** and **every integer $n\ge p$**, put $a:=\lfloor\log_p n\rfloor\ge 1$, $k:=\lfloor n/p^a\rfloor\in\{1,\dots,p-1\}$, and $d_0:=n\bmod p\in\{0,\dots,p-1\}$. Then in $\mathbb Z_{(p)}$,
$$
Q_n\equiv Q_{d_0}\pmod p,\qquad
p^a P_n\in\mathbb Z_{(p)},\qquad
p^a P_n\equiv 3H_k Q_{d_0}\pmod p.
$$

**Proof.**
1. For $i\ge p$, $p\mid\prod_{j=1}^i(n+j)\mid w_{n,i}$; for $d_0<i<p$, Lucas gives $p\mid\binom ni\Rightarrow p^2\mid w_{n,i}$; for $0\le i\le d_0$, Lucas and $n+j\equiv d_0+j\pmod p$ give $w_{n,i}\equiv w_{d_0,i}\pmod p$. Summing gives $Q_n\equiv Q_{d_0}\pmod p$.
2. For all $0\le i\le n$, $v_p(H_{n-i}),v_p(H_i)\ge -a$, and $n+i\le 2p^{a+1}-2<2p^{a+1}\le p^{a+2}$ (valid for all $p\ge 2$): thus $v_p(p^a h_{n,i})\ge 0$ when $n+i<p^{a+1}$, whereas $v_p(p^a h_{n,i})=-1$ when $n+i\ge p^{a+1}$ (unique multiple $p^{a+1}$ in $[1,n+i]$). Write $n=mp+d_0$ ($m\le p^a-1$) and partition $0\le i\le n$ into four disjoint cases:
   * **Case 1 ($n+i\ge p^{a+1}$):** $p^{a+1}\in\{n+1,\dots,n+i\}\Rightarrow v_p(w_{n,i})\ge a+1\ge 2$, so $v_p(p^a w_{n,i}h_{n,i})\ge a\ge 1$. If also $i\le d_0$, then $d_0+i\ge p$, so $p\mid w_{d_0,i}$ as well.
   * **Case 2 ($i\ge p$, $n+i<p^{a+1}$):** $v_p(w_{n,i})\ge 1$ and $v_p(p^a h_{n,i})\ge 0\Rightarrow v_p\ge 1$.
   * **Case 3 ($d_0<i<p$, $n+i<p^{a+1}$):** Lucas gives $v_p(w_{n,i})\ge 2\Rightarrow v_p\ge 2$.
   * **Case 4 ($0\le i\le d_0$, $n+i<p^{a+1}$):** If $d_0+i\ge p$, then $(m+1)p\in\{n+1,\dots,n+i\}$ and $p\in\{d_0+1,\dots,d_0+i\}$, so $p\mid w_{n,i}$ and $p\mid w_{d_0,i}$. If $d_0+i<p$, then $a\ge 1\Rightarrow p\mid kp^a\Rightarrow mp\ge kp^a$ and $m\le(k+1)p^{a-1}-1$, hence
     $$
     kp^a\le mp\le n-i\le n\le n+i\le(k+1)p^a-1<(k+1)p^a,\qquad 0\le i<p\le p^a.
     $$
     Using $p^a H_N\equiv H_{\lfloor N/p^a\rfloor}\pmod p$ ($0\le N<p^{a+1}$) gives $p^a h_{n,i}\equiv H_k+2H_k-0=3H_k\pmod p$ and $w_{n,i}\equiv w_{d_0,i}\pmod p$.

   Summing over $0\le i\le n$ yields $p^a P_n\equiv 3H_k Q_{d_0}\pmod p$. $\square$

### Corollary 32E.2 (Exact Valuation Equivalence & $p=2,3$ Consequences) [Proved Theorem]

Since $v_p(g_n)=v_p(n!)+\min\{v_p(P_n),v_p(Q_n)\}$, $Q_n\in\mathbb Z$, and $a\ge 1$, Theorem 32E.1 implies the exact equivalence for **all primes $p\ge 2$ and all $n\ge p$**:
$$
v_p(g_n)=v_p(n!)-a\iff 3H_k Q_{d_0}\not\equiv 0\pmod p.
$$
In particular:
1. **$p=2$ (exception-free exact formula):** $k=1$ ($H_1=1$) and $Q_0=1,Q_1=3\equiv 1\pmod 2$, so $v_2(g_n)=v_2(n!)-\lfloor\log_2 n\rfloor$ for **every integer $n\ge 2$**.
2. **$p=3$:** $v_3(P_n)\ge 1-a$ and $v_3(g_n)\ge v_3(n!)-a+1$ for every $n\ge 3$.
3. **$p\ge 5$, $n=kp^a$ ($1\le k\le p-1$, removing $k<p/2$):** since $Q_0=1$, $v_p(g_n)=v_p(n!)-a\iff p\nmid H_k$.

**Necessity counterexamples & equality witnesses:** $(p,n)=(11,33)$ ($11\mid H_3=11/6$) gives $v_{11}(g_{33})=3>2$, and $(5,7)$ ($5\mid Q_2=25$) gives $v_5(g_7)=2>0$, proving neither nonvanishing condition can be dropped. Equality is attained at $(11,22)$ ($v_{11}(g_{22})=1$), $(5,6)$ ($v_5(g_6)=0$), and the infinite family $n=p^a$ ($p\ne 3$).

---

## 32F. Dual History-Isolated Clean-Room Explorations [Obstruction]

* **32F1 (Vacca dyadic series):** Re-derives $\frac{M}{2^{M+1}}\le\gamma-S_M\le\frac{M+1}{2^M}$ and Chebyshev LCM divergence (deduplicated with [31H](gamma31.md), which further proves the reduced-denominator bound).
* **32F2 (Kernel $K(x)=\frac{1}{1-x}+\frac{1}{\log x}$):** For all $P\in\mathbb Z[x]$ with $P(1)=0$, $\int_0^1 P(x)K(x)\,dx\in\mathbb Q+\log\mathbb Q_{>0}$, with $P(x)=1-x^n$ recovering $H_n-\log(n+1)$ (error $1/(2n)$ vs. height $e^{(1+o(1))n}$); Lindemann–Weierstrass rules out nontrivial vanishing while $\gamma$ sits at $P\equiv 1$ outside the class (deduplicated with [29I-2](gamma29.md)).

---

## Mandatory Four-Target Control Table

| Target $\tau$ | 32A Joint Padé (fixed $r\in\mathbb Q,r<\log 2$) | 32B Rank Bound | 32D Primitive Denominator ($Y_{n,N}$) | 32E Aptekarev Congruences |
|---|---|---|---|---|
| $\gamma$ | Relative error $\exp(-4\sqrt{n/3}+O(\log n))$, yet $|D_n(R_\infty-R_0)|/(v!)^2\to\infty$ | Purely finite-place; not forced by $\gamma=r$ | $\operatorname{den}(Y)|Y-\gamma|\ge e^{(1-o(1))n}$ (density 1) | Exact $v_p(g_n)$; no zero-tending form |
| $1/2$ | Same $Q_n,A_n,B_n,D_n$; relative error $\to e|\gamma-\frac12|>0$, obstruction persists | Target-independent | Same denominator; error bounded away from $0$ | Target-independent |
| $\sqrt 2$ | Same $Q_n,A_n,B_n,D_n$; relative error $\to e|\gamma-\sqrt 2|>0$ ($\sqrt 2\notin\mathbb Q$ inadmissible as $r$) | Target-independent | Same denominator; error bounded away from $0$ | Target-independent |
| $2^{1/3}$ | Same $Q_n,A_n,B_n,D_n$; relative error $\to e|\gamma-2^{1/3}|>0$ ($2^{1/3}\notin\mathbb Q$ inadmissible as $r$) | Target-independent | Same denominator; error bounded away from $0$ | Target-independent |

No decimal digits of $\gamma$ are used in any proof or control check.

---

## 32R. Cross-Model Adversarial Audits, Errata & Priority Screening

### Audit & Repair Log

Round 32 combined six completed Open Math OS sessions (`32C`, `32I`, `32J`, `32R`, `32F1`, `32F2`) with two independent cross-provider adversarial audits (`32R-1` Codex `gpt-6.3-astra` `high` on `32A+32E`; `32R-2` Claude `claude-opus-5-6` `high` on `32B+32C+32D`):

1. **Corrected `Round 32R`'s $n=2$ constant term:** Replaced the draft $+1-s$ by the verified exact $R_{\infty,2}(1)=(2s-1)b_r-s$ (fixing the sign at $r=0$ to $(7-33s)/19<0$ while preserving the pole sign flip across $r=19/12$).
2. **Resolved `Round 32J`'s two critiques:** Replaced the determinant-quotient estimate in 32A with the $t$-independent Schatten trace-norm bound and enlarged the tail decay margin to $<-0.674|t|$; replaced naive $g_M$-division in 32B with the lossless Theorem 32B.1 and exact Smith saturation Theorem 32B.2 (verified against $[[1,1],[1,1]]$).
3. **Incorporated `32R-1` (Codex) repairs & upgrades:** Adopted the all-order positive integral Lemma 32A.2 (closing the finite odd-$v$ sign gap); switched the local saddle step to dominated convergence under $t=\sqrt a\,u$; fixed the tail scaling $(a+1)g(w)\ge(\frac\pi 2-\log 2)|t|$ and control wording; upgraded 32E to the exact equivalence 32E.2 and reclassified $(11,33),(5,7)$ as necessity counterexamples alongside equality witnesses $(11,22),(5,6)$.
4. **Incorporated `32R-2` (Claude) precision fixes:** Added the two-sided height proof $\log H(M_N)=\log N!+O_m(N)$ in Proposition 32B.3 (stating sharpness precisely as $\alpha+\beta\ge d$); made explicit the uniform $<\varepsilon X/4$ sublinear $B_{N(n)}$-deficit step in Theorem 32D.2.

### Literature & Priority Screen (Rule 36)

* **Known foundations:** Two-point Hermite–Padé / multiple orthogonal approximants to $\gamma,\delta$ (Aptekarev 2009, Rivoal 2012, Van Assche–Wolfs 2025); $p$-adic Euler factorial series bounds (BCY 2004, Matala-aho–Zudilin 2017/2018, Seppälä 2018, Ernvall-Hytönen et al. 2021); harmonic $p$-adic congruences (Wolstenholme, Eswarathasan–Levine).
* **Candidate original results within this repository (international priority unverified, not externally peer-reviewed):** Theorems 32A.1–32A.4 (explicit skew-symmetric Lagrange reduction, positive rising-factorial integral sign lemma, and archimedean obstruction for balanced joint $E/\text{Э}$ Padé), Theorems 32B.1–32B.3 (lossless finite-precision rank bound, Smith saturation, and attaining $c$-row family), Theorems 32D.1–32D.2 (superlinear $1\le\beta<4/3$ and unbounded-preimage $o(n/\log n)$ obstructions), and Theorems 32E.1–32E.2 (universal all-prime base-$p$ digit congruence law and exact gcd-valuation equivalence for Aptekarev sequences).

### Reproducible Finite Checks

[check32.py](../check32.py) and [check32.txt](../check32.txt) are integrated into `python replay.py lifting` (**59** total replay entries), verifying balanced/unbalanced 32A (including 35-digit check of Lemma 32A.2's positive integral, $(v!)^2$ divisibility, 4-target controls, and $r=19/12$ sign flip), 32B's attaining family and Smith saturation, 32C's 50-digit identity and $p$-adic radii, 32D's zero counts, pointwise $B_N$ bound, and $N=\lfloor n^{5/4}\rfloor$, 32E's universal congruence and exact equivalence across all $2\le p\le n\le 120$ with both necessity counterexamples and equality witnesses, and 32F's kernel check. Finite checks verify only tested instances and do not replace asymptotic proofs; irrationality and transcendence of $\gamma$ remain open.
