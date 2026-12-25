> [中文](../gamma25.md) | English

# Round 25 — Arithmetic Connection Constants, Logarithmic Monodromy & Mixed $E/D$ Intersection

**No irrationality or transcendence proof for $\gamma$.** Following the [37-Article Collaboration Rules](../../COLLABORATION_RULES_EN.md), Round 25 concentrates on five tracks plus two independent cross-model adversarial audits: 25A audits and repairs two formula errata in [Round 24](gamma24.md), traces downstream dependencies, and independently re-audits `24B`/`24D`; 25B investigates dual normalization between the finite branch point $t=-1$ and $t=+\infty$ together with the two-point logarithmic boundary-value problem; 25C compares the three cross-place initial values at $t=0$, gives a self-contained purely algebraic proof of $\mathbb C(z)$-algebraic independence of $(F_1,F_2)$, and proves a quantitative joint $p$-adic polynomial nonvanishing theorem for $(U_p(1),V_p(1))$; 25D audits mixed $E$-function / $D$-series arithmetic, sharpens the Fischler–Rivoal intersection deduction on $e\operatorname{Ein}(1)-r(e-1)=r+\delta$, and proves the two-scale saddle separation obstruction; 25E conducts a strictly history-isolated clean-room exploration. All reproducible checks are in [check25.py](../check25.py) with saved output [check25.txt](../check25.txt).

**Dependency graph (Articles 32 & 35).** 25A and 25E are mutually independent; 25B builds on the repaired $H_r$ of 25A and [24A–24B](gamma24.md), [23B–23C](gamma23.md); 25C builds on `24B`'s formula for $S_p(B_r)$ and the Bertrand–Chirskii–Yebbou (2004) $F$-series method; 25D uses the $H_r(0)=F_r(0)$ identity from 25A/25B together with Siegel–Shidlovskii / Beukers (2006) and Fischler–Rivoal (2024, `arXiv:2301.13518`).

---

## 25A. Round 24 errata repair, dependency trace, and re-audit of 24B/24D

### 25A.1 Verification and repair of the two Round 24 errata [Proved Theorem]

1. **Erratum 1 (`24B supplement` normalization factor).** Put $y=1+t$, $\ell=\log y$ (real branch at $t=0$), $D=\frac{d}{dt}=\frac{d}{dy}$, $B_r(t)=\ell^2+2r\ell$ ($r\in\mathbb Q$), $(1-D)g=B_r$, $g(0)=0$. Winding $+1$ and $-1$ turns around $t=-1$ sends $\ell\mapsto\ell\pm2\pi i$, so
   $$
   B_r^{(+)}-B_r^{(-)}
   =\big[(\ell+2\pi i)^2+2r(\ell+2\pi i)\big]-\big[(\ell-2\pi i)^2+2r(\ell-2\pi i)\big]
   =8\pi i(\ell+r).
   $$
   Hence $(1-D)(g_1-g_{-1})=8\pi i(\ell+r)$, and the exact normalization must be
   $$
   H_r(t):=\frac{g_1(t)-g_{-1}(t)}{8\pi i}
   $$
   (originally printed $4\pi i$ in Round 24; repaired transparently in [en/gamma24.md](gamma24.md) and the [Chinese version](../gamma24.md)).
   The basepoint segment $\int_1^\varepsilon$ cancels in $g_1-g_{-1}$ and the $\varepsilon$-circle costs $O(\varepsilon(1+|\log\varepsilon|^2))\to0$, giving
   $$
   (1-D)H_r=\ell+r,\qquad
   H_r(-1^+)=0,\qquad
   H_r(t)=-e^y\int_0^y e^{-v}(\log v+r)\,dv
   =e^y\operatorname{Ein}(y)-(e^y-1)(\log y+r),
   $$
   together with $H_r(0)=e\operatorname{Ein}(1)-r(e-1)$ and $\lim_{t\to+\infty}e^{-t}H_r(t)=\frac{c_1-c_{-1}}{8\pi i}=e(\gamma-r)$, restoring complete consistency across `24B supplement`.

2. **Erratum 2 (`24D` converse affine witness sign).** For rational $m>0$, nonintegral rational $q>-1$, $W(t)=(1+mt)^q$, $b=-1/m<0$, and $L_{q,m}=S_\infty(W)=e^{1/m}m^q\Gamma(q+1,1/m)>0$, the incomplete Gamma recurrence $\Gamma(q+2,a)=(q+1)\Gamma(q+1,a)+a^{q+1}e^{-a}$ ($a=-b=1/m$) gives
   $$
   S_\infty((t-b)W)=(q+1)L_{q,m}-b=(q+1)L_{q,m}+\frac1m,
   \qquad
   J:=S_\infty\!\big(W((t-b)-(q+1))\big)=\frac1m\ne0.
   $$
   When $L_{q,m}=\lambda\in\mathbb Q$, the originally printed $P_{\mathrm{old}}(t)=1+m\lambda((t-b)-(q+1))$ evaluates to $S_\infty(WP_{\mathrm{old}})=2\lambda\ne0$ [Counterexample / Obstruction]. Replacing the sign by
   $$
   P(t):=1-m\lambda\big((t-b)-(q+1)\big)
   $$
   gives $S_\infty(WP)=L_{q,m}-m\lambda\cdot\frac1m=0$, while in $v=t-b$ we have $P(b+v)=(1+m\lambda(q+1))-m\lambda v$ and leading moment coefficient $A=1+m\lambda(q+1)-m\lambda(q+1)=1\ne0$.

3. **Downstream dependency trace (Article 35) [Proved Theorem].** A repository-wide grep confirms neither erroneous formula was cited elsewhere; Erratum 1 is a nonzero rescaling by $2$ and Erratum 2 repairs the explicit converse witness, so **every main theorem of Round 24 (`24A`–`24D`) remains intact**. [check25.py](../check25.py) certifies both repaired identities to 55 digits across all four controls and four $(q,m)$ test pairs.

### 25A.2 Independent re-audit of 24B denominator bound and normal form [Proved Theorem]

Independent verification (Kimi K3.1 Pro `high` plus exhaustive local checks) confirms every step of `24B`: for $B=P(y)\ell^2+Q(y)\ell+R(y)$ ($P,Q,R\in\mathbb Q[y]$) and $a\in\mathbb Q$, after clearing fixed denominators, write $B-a=\sum b_nt^n$, $\beta_n=n!b_n$, $A_n=\sum_{j<n}\beta_j$:

- **Exponential-generating integrality:** From $n![t^n]\ell=(-1)^{n-1}(n-1)!$, $n![t^n]\ell^2=2(-1)^n(n-1)!H_{n-1}=2(-1)^n|s(n,2)|$, and binomial shifts $(1+t)^k$, we have $\beta_n\in\mathbb Z$ for all $n\ge0$ and $v_p(\beta_n)\ge v_p(n!)-2\lfloor\log_p n\rfloor$ for $n\ge1$.
- **Tail valuation inequality:** For $f_p(m):=v_p(m!)-2\lfloor\log_p m\rfloor$, increments are nonnegative except at $m=p$ (drop $-1$; at $m=p^k,k\ge2$ the jump is $k-2\ge0$), so $f_p(j)\ge f_p(n)-1$ for all $j\ge n\ge1$ (equality at $p=2,n=1,j=2$).
- **$L_N^3$ denominator bound:** The zero-initial primitive $g=\sum c_nt^n$ has $c_n=-A_n/n!$. For $p>n$, $A_n\in\mathbb Z\implies v_p(c_n)\ge0$; when $S_p=0$ and $p\le n$, $-A_n/n!=\sum_{j\ge n}\beta_j/n!$ yields $v_p(c_n)\ge -2\lfloor\log_p n\rfloor-1\ge -3\lfloor\log_p n\rfloor$. Hence the common denominator through $N$ divides $L_N^3\prod_{S_p\ne0}p^{v_p(N!)}$, making $g$ a $G$-function whenever exceptional weights are summable.
- **Normal form and $S_p(B_r)$:** The reduction $B=(1-D)h+A\ell^2+C\ell$ is unique in the polynomial-log class with $h=F(y)\ell^2+G(y)\ell+K(y)$ and $F(0)=G(0)=0$, giving $A=\sum j!P_j$, $C=\sum j!(Q_j+2H_jP_j)$, and $S_p(B_r)=2\sum_{j\ge0}(-1)^j j!(r-H_j)$.

---

## 25B. Dual normalization between $t=-1$ and $t=+\infty$ and the two-point BVP

### 25B.1 Dual decomposition and classification of the generalized BVP [Proved Theorem]

By the classical identity $\operatorname{Ein}(y)-E_1(y)=\gamma+\log y$ ([DLMF 6.2.4](https://dlmf.nist.gov/6.2)), for every $r\in\mathbb Q$,
$$
H_r(t)
=e^y\operatorname{Ein}(y)-(e^y-1)(\log y+r)
=\underbrace{\log y+r+e^yE_1(y)}_{F_r(t)}+(\gamma-r)e^y,
$$
where $F_r(t)$ is the unique solution of $(1-D)F=\log y+r$ with $\lim_{t\to+\infty}e^{-t}F(t)=0$ and $H_r(t)$ is the unique solution with $\lim_{t\to-1^+}H(t)=0$. Hence $\gamma=r$ is equivalent to solvability of the two-point boundary-value problem
$$
(\mathrm{BVP}_r):\quad
(1-D)F=\log(1+t)+r,\qquad
\lim_{t\to-1^+}F(t)=0,\qquad
\lim_{t\to+\infty}e^{-t}F(t)=0.
$$

Extend $(\mathrm{BVP}_r)$ to $\mathcal V:=\mathbb Q[y]\log y\oplus\mathbb Q[y]$ ($R(y)=A(y)\log y+B(y)$ with $A=\sum a_jy^j$, $B=\sum b_ky^k$), and put $\mathcal E_0:=(1-D)(y\mathcal V)$.

> **Theorem 25B.1 (Generalized two-point logarithmic BVP classification [Proved Theorem]).**
> 1. Define the two $\mathbb Q$-linear functionals on $\mathcal V$:
>    $$
>    \alpha(R):=\sum_{j\ge0}j!\,a_j,\qquad
>    \beta(R):=\sum_{j\ge0}j!H_j\,a_j+\sum_{k\ge0}k!\,b_k.
>    $$
>    Then $\mathcal E_0=\ker\alpha\cap\ker\beta$, $\dim_{\mathbb Q}(\mathcal V/\mathcal E_0)=2$, and every $R\in\mathcal V$ admits a unique decomposition $R=(1-D)h_0+\alpha(R)\log y+\beta(R)$ with $h_0\in y\mathcal V$.
> 2. The unique subexponential solution $F_R(y)=e^y\int_y^\infty e^{-v}R(v)\,dv$ and finite-zero solution $H_R(y)=-e^y\int_0^y e^{-v}R(v)\,dv$ satisfy
>    $$
>    H_R(y)-F_R(y)=-M(R)e^y=\big(\alpha(R)\gamma-\beta(R)\big)e^y,
>    \qquad
>    M(R):=\int_0^\infty e^{-v}R(v)\,dv=\beta(R)-\alpha(R)\gamma.
>    $$
>    Thus $(\mathrm{BVP}_R)$ is solvable iff $\alpha(R)\gamma=\beta(R)$.

*Proof.* For $h_0=yu\log y+yv$, $(1-D)h_0=(Tu)\log y+(Tv-u)$ with $T(y^n)=y^{n+1}-(n+1)y^n$ injective, $\ker(\sum n!c_n)=\operatorname{im}T$, and $\sum_n(Ty^n)_n n!H_n=(n+1)!H_{n+1}-(n+1)n!H_n=n!$. Hence $\alpha,\beta$ vanish on $\mathcal E_0$ and uniquely determine $u,v$ on $\ker\alpha\cap\ker\beta$. Integrating against $e^{-v}$ via $\int_0^\infty e^{-v}v^n\log v\,dv=n!(H_n-\gamma)$ yields $M(R)=\beta(R)-\alpha(R)\gamma$. $\square$

### 25B.2 Monodromy blindness and looped-sheet exponential explosion [Proved Theorem]

> **Theorem 25B.2 (Generalized monodromy and looped-sheet explosion [Proved Theorem]).**
> Set $Q_A(y):=(1-D)^{-1}A(y)=\sum_{r\ge0}D^rA(y)\in\mathbb Q[y]$ ($Q_A(0)=\alpha(R)$). Let $H_R^{(m)},F_R^{(m)}$ denote the **analytic continuations** of the original solutions $H_R,F_R$ after $m\in\mathbb Z$ counterclockwise loops around $y=0$ (not a newly decay-normalized solution for $R+2\pi imA$). Then
> $$
> H_R^{(m)}(y)-H_R(y)=F_R^{(m)}(y)-F_R(y)=2\pi i m\big(Q_A(y)-\alpha(R)e^y\big).
> $$
> In particular, for $(\mathrm{BVP}_r)$ ($A\equiv1,Q_A\equiv1,\alpha=1$), $H_r^{(m)}-H_r=F_r^{(m)}-F_r=2\pi i m(1-e^y)$ is completely independent of $r$ and $\gamma$. Even if $\gamma=r\in\mathbb Q$ kills exponential growth on the principal branch ($H_r=F_r$):
> 1. every nontrivial analytically continued looped branch ($m\ne0$) still explodes exponentially: $\lim_{t\to+\infty}e^{-t}F_r^{(m)}(t)=-2\pi i me\ne0$;
> 2. at $t=0$ ($y=1$), $F_r(t=0)=H_r(t=0)=e\operatorname{Ein}(1)-r(e-1)\notin\overline{\mathbb Q}$ unconditionally by Siegel–Shidlovskii on $(1,e^z,e^z\operatorname{Ein}(z))$.
>
> Thus $F_r$ is never a $G$-function at $t=0$ even if $\gamma=r\in\mathbb Q$ (matching [Round 23](gamma23.md)'s finite branch criterion without yielding a contradiction).

### 25B.3 Logical equivalence, rank-3 gauge blindness, and two-origin Padé obstruction [Counterexample / Obstruction]

1. **Exact logical equivalence:** On $\mathcal V$, asserting that every BVP-solvable $R\in\mathcal V$ belongs to $\mathcal E_0$ (or satisfies $F_R(t=0)\in\overline{\mathbb Q}$ at $t=0,y=1$, or is a $G$-function at $t=0$) is logically equivalent to $\gamma\notin\mathbb Q$ and supplies no independent arithmetic constraint. (Specifying $t=0$, i.e. $y=1$, is essential: at $y=0$, every BVP-solvable $R$ satisfies $F_R(y=0)=M(R)=0$.)
2. **Rank-3 rational gauge equivalence:** On $\frac{d}{dy}(X,L_0,C)^T=\begin{pmatrix}1&-1&-r\\0&0&1/y\\0&0&0\end{pmatrix}(X,L_0,C)^T$, the constant shear $G=I+(s-r)E_{13}$ ($X\mapsto X+(s-r)C$) conjugates parameter $r$ to parameter $s$ over $\mathbb Q(y)$ whenever $s-r\in\mathbb Q$. Hence monodromy, formal normal forms, Stokes matrices (up to $G$-conjugation and basis normalization), and de Rham/Betti realization existence are equivalent across all rational $r\in\mathbb Q$: if $\gamma$ were rational, no $\mathbb Q(y)$-gauge invariant could obstruct $r-\gamma=0$.
3. **Two-origin Padé–Taylor obstruction and four-function degeneracy:**
   - Coupling the $[n-1/n]$ Laguerre Padé approximant $P_n(y)/Q_n(y)$ ($Q_n(y)=L_n(-y)$) to $S(y)=e^yE_1(y)$ at $y=\infty$ ($S(y)-P_n(y)/Q_n(y)\sim 2\pi e^y e^{-4\sqrt{ny}}$) with Taylor truncations $E_n(1)=\sum_{j=1}^n\frac{(-1)^{j+1}}{j\cdot j!}$ and $e_n^{-1}=\sum_{k=0}^n\frac{(-1)^k}{k!}$ at $y=0$ produces the two-origin rational sequence $\gamma_n:=E_n(1)-e_n^{-1}\frac{P_n(1)}{Q_n(1)}\in\mathbb Q$ satisfying
     $$
     |\gamma-\gamma_n|=O(e^{-4\sqrt n}),\qquad
     H_n^{\mathrm{Pad}}\le L_n\cdot n!\cdot|n!Q_n(1)|=\exp\big((2+o(1))n\log n\big).
     $$
     Exact evaluation in [check25.py](../check25.py) through $n=25$ confirms almost no denominator cancellation ($\log q_{25}=145.08$ vs. $-\log|\gamma-\gamma_{25}|=18.42$, ratio dropping monotonically from $0.4234$ to $0.1270\to0$). An irrationality proof would require an extreme *upper* bound $\log q_n<4\sqrt n$.
   - Direct four-function Hermite–Padé on $(1,e^y,\operatorname{Ein}(y),\log y)$ degenerates at both endpoints: ordinary Taylor vanishing at $y=0$ kills the $\log y$ coefficient, while $e^y$ dominates all polynomial-log terms at $y=+\infty$.

---

## 25C. Cross-place initial values at $t=0$ and quantitative joint $p$-adic nonvanishing of $(U_p(1),V_p(1))$

### 25C.1 Three distinguished initial values and the Borel bridge [Proved Theorem]

At $t=0$ ($y=1$), $(1-D)H=\log(1+t)+r$ ($r\in\mathbb Q$) singles out three canonical initial values:
$$
H_r(0)=e\operatorname{Ein}(1)-r(e-1)\in\mathbb R\setminus\overline{\mathbb Q},\qquad
F_r(0)=r+\delta\in\mathbb R,\qquad
H_{r,p}(0)=r+U_p(1)\in\mathbb Q_p,
$$
with $H_r(0)-F_r(0)=e(\gamma-r)$, $\delta=eE_1(1)$, and $U_p(1)=\sum_{j\ge0}(-1)^jj!\in\mathbb Z_p$. For Round 24's kernel $B_r=\ell^2+2r\ell$, a second $p$-adic factorial sum enters:
$$
S_p(B_r)=2rU_p(1)-2V_p(1),\qquad
V_p(1):=\sum_{j\ge0}(-1)^j j!H_j\in\mathbb Z_p\quad\big(j!H_j=|s(j+1,2)|\in\mathbb Z\big).
$$
For $F_1(z)=\sum_{n\ge0}n!(-z)^n$, $F_2(z)=\sum_{n\ge0}n!H_n(-z)^n$, and $Y_i(z)=zF_i(z)$, the formal Borel transforms are $\mathcal B(Y_1)(s)=\log(1+s)$ and $\mathcal B(Y_2)(s)=-\frac12\log^2(1+s)$, giving the exact generating identity $\mathcal B(2rY_1-2Y_2)(s)=B_r(s)$.

### 25C.2 Coupled ODE system and self-contained purely algebraic independence proof [Proved Theorem]

Direct coefficient comparison via $H_{n+1}=H_n+\frac1{n+1}$ yields the exact coupled $\mathbb Z[z]$-system
$$
Y_1'+\frac{1}{z^2}Y_1=\frac{1}{z},\qquad
Y_2'+\frac{1}{z^2}Y_2=-\frac{1}{z}Y_1
\quad\Longleftrightarrow\quad
z^2F_1'+(z+1)F_1=1,\qquad
z^2F_2'+(z+1)F_2=-zF_1.
$$

> **Theorem 25C.1 (Purely algebraic independence proof [Proved Theorem]).** The formal power series $F_1(z),F_2(z)$ (equivalently $Y_1(z),Y_2(z)$) are algebraically independent over $\mathbb C(z)$.

*Proof (strictly algebraic inside $\mathbb C((z))$, requiring neither analytic continuation nor Picard–Vessiot machinery).*
1. **Homogeneous uniqueness:** For any $g=\sum_{n\ge k}c_nz^n\in\mathbb C((z))\setminus\{0\}$ ($c_k\ne0$), $v_0(g')\ge k-1>k-2=v_0(z^{-2}g)$, so $g'+z^{-2}g=0$ has only $g=0$ in $\mathbb C((z))$.
2. **$Y_1\notin\mathbb C(z)$:** Any $r\in\mathbb C(z)$ solving $r'+z^{-2}r=z^{-1}$ equals $Y_1$ by Step 1, contradicting divergence of $Y_1$ (and independently impossible by pole orders at $\mathbb C^*,0,\infty$).
3. **Transcendence of $Y_1$ over $\mathbb C(z)$:** If $P(Y_1)=Y_1^m+a_{m-1}Y_1^{m-1}+\cdots+a_0=0$ is monic minimal over $\mathbb C(z)$, differentiating and subtracting $-mz^{-2}P(Y_1)=0$ eliminates $Y_1^m$; the $Y_1^{m-1}$ coefficient yields $(-a_{m-1}/m)'+z^{-2}(-a_{m-1}/m)=z^{-1}$, forcing $Y_1=-a_{m-1}/m\in\mathbb C(z)$ by Step 1, contradicting Step 2.
4. **Descent from algebraic to rational in $K_1:=\mathbb C(z,Y_1)$:** Since $K_1$ is $\frac{d}{dz}$-closed, applying the same elimination to a monic minimal polynomial $Y_2^m+b_{m-1}Y_2^{m-1}+\cdots+b_0=0$ over $K_1$ gives $R'+z^{-2}R=-z^{-1}Y_1$ for $R:=-b_{m-1}/m\in K_1\subset\mathbb C((z))$, so Step 1 forces $Y_2=R\in K_1$.
5. **Elimination of $T$-denominators:** Identify $K_1\cong\mathbb C(z)(T)$ ($T\mapsto Y_1$) with $\mathcal D=\partial_z+(-z^{-2}T+z^{-1})\partial_T$, and write $R=P/Q$ ($P,Q\in\mathbb C(z)[T]$ coprime, $Q$ monic in $T$). Any monic irreducible factor $q\mid Q$ satisfies $q\mid\mathcal D(q)$, forcing $\mathcal D(q)=-(\deg_Tq)z^{-2}q$; comparing the $T^{d-1}$ coefficient ($d=\deg_Tq$) yields $(-c_{d-1}/d)'+z^{-2}(-c_{d-1}/d)=z^{-1}$, contradicting Step 2. Hence $Q=1$ and $R=\sum_{k=0}^d r_k(z)T^k\in\mathbb C(z)[T]$ ($r_d\ne0$).
6. **Degree exhaustion:** $d=0$ misses $-z^{-1}T$; $d=1$ gives $r_1'(z)=-1/z$, impossible in $\mathbb C(z)$ (residue $0\ne-1$ at $0$); $d\ge2$ gives $r_d'/r_d=(d-1)/z^2$, impossible since logarithmic derivatives of nonzero rational functions have only simple poles. $\square$

*(Audit interception record: Track 25C also drafted an analytic Borel-convolution proof claiming in Lemma (1.6) that $\mathcal B(Y_1^aY_2^b)(s)$ has leading singularity $c_{a,b}\log^{a+2b}(s+N)$ at $s=-N$. Both local verification and `25R-2` (Mistral 5 Flash) independently refuted this lemma (wrong location and wrong log degree): on the principal sheet the dominant singularity of $\mathcal B(Y_1^2)(s)$ is an endpoint collision at $s=-1$ behaving as $2(1+s)\log(1+s)$, while continuing the exact closed form $\mathcal B(Y_1^2)(s)=\log(2+s)\log(1+s)-\operatorname{Li}_2(\frac{1+s}{2+s})+\operatorname{Li}_2(\frac{1}{2+s})$ around $s=-1$ to $s=-2$ cancels both $\pm\frac12\log^2(s+2)$ terms identically and yields $2\pi i\log(s+2)+O(1)$ (log degree $1$, not $2$; verified in [check25.py](../check25.py)). Using the purely algebraic proof above avoids this analytic pitfall completely and was accepted cleanly by `25R-1`.)*

### 25C.3 Quantitative joint $p$-adic polynomial nonvanishing [Proved Theorem]

> **Theorem 25C.2 (Quantitative joint $p$-adic nonvanishing [Proved Theorem] — specialization of Bertrand–Chirskii–Yebbou 2004 to $(F_1,F_2)$).**
> For every nonzero $P(X,Y)\in\mathbb Q[X,Y]$ of total degree $d\ge1$, with $M:=\binom{d+2}{2}$,
> $$
> \liminf_{x\to\infty}\frac{1}{\log x}
> \sum_{\substack{p\le x\\ P(U_p(1),V_p(1))\ne0}}\frac{\log p}{p-1}
> \ge\frac{1}{M}=\frac{1}{\binom{d+2}{2}}.
> $$
> **Corollary (quantitative upgrade of Round 24B):** For all $r,a\in\mathbb Q$, $S_p(B_r)-a=-a+2rU_p(1)-2V_p(1)$ has $d=1,M=3$, hence
> $$
> \liminf_{x\to\infty}\frac{1}{\log x}
> \sum_{\substack{p\le x\\ S_p(B_r)\ne a}}\frac{\log p}{p-1}\ge\frac13.
> $$

*Proof outline (verifying $L_n$-clearing, Siegel's lemma, $D_*=z^2\frac{d}{dz}$ Shidlovskii rank at $z=1$, and uniform $p$-adic tail drops).*
1. **Closed system and multinomial denominators:** The $M$ monomials $\mathbf f=(F_1^aF_2^b)_{a+b\le d}$ ($f_1\equiv1$) are $\mathbb C(z)$-linearly independent by Theorem 25C.1 and satisfy $z^2\mathbf f'=\mathcal M(z)\mathbf f$ with $\mathcal M(z)\in M_M(\mathbb Z[z])$ of entry degree $\le1$ and ordinary point $z=1$. By Kummer's theorem for multinomial coefficients and $\operatorname{den}(H_k)\mid L_k$, $\operatorname{den}([z^m](F_1^aF_2^b)/m!)\mid L_m^{a+2b-1}\mid L_m^{2d}$ and $|[z^m](F_1^aF_2^b)/m!|\le(m+1)^d(1+\log(m+1))^d$.
2. **Weighted Siegel's lemma:** Putting $A_i(z)=\sum_{j=0}^n j!b_{i,j}z^j$ ($b_{i,j}\in\mathbb Z$) and multiplying row $r$ of $[z^r](\sum A_if_i)=0$ by $L_r^{2d+1}/r!$ produces an integer linear system with entries $\le C_d^r$. Solving $K=\lfloor(M-\varepsilon)n\rfloor$ equations in $M(n+1)$ unknowns gives nonzero $b_{i,j}\in\mathbb Z$ with $|b_{i,j}|\le\exp(O_{d,\varepsilon}(n))$, hence $R_0=\mathbf A_0\cdot\mathbf f$ has $\operatorname{ord}_0R_0\ge K$ and $\|\mathbf A_0\|_1\le\exp((1+o(1))n\log n)$.
3. **$D_*$-iteration and ordinary-point finite-jet Wronskian lemma:** Setting $\mathbf A_{k+1}=z^2\mathbf A_k'+\mathbf A_k\mathcal M(z)$ gives $L_k=D_*^kR_0=\mathbf A_k\cdot\mathbf f$. By Shidlovskii's lemma (effective via Bertrand–Chirskii–Yebbou 2004), $\det\mathcal A(z)=\det(\mathbf A_0;\ldots;\mathbf A_{M-1})\not\equiv0$ for large $n$ with $\operatorname{ord}_0\det\mathcal A\ge K$ and $\deg\det\mathcal A\le Mn+\binom{M}{2}$, so $s:=\operatorname{ord}_{z=1}\det\mathcal A\le\varepsilon n+\binom{M}{2}$. **Ordinary-point Wronskian lemma:** because $z=1$ is ordinary (with analytic fundamental matrix $\Phi(z)$, $\Phi(1)=I_M$) and $D_*^k=z^{2k}\frac{d^k}{dz^k}+\sum_{j<k}p_{k,j}(z)\frac{d^j}{dz^j}$ is triangularly equivalent to ordinary derivative jets at $z=1$ with leading coefficient $1$, we have $\operatorname{rank}\{\mathbf A_0(1),\ldots,\mathbf A_{M-1+s}(1)\}=M$ (otherwise some nonzero $\mathbf c$ makes $g=\mathbf A_0\Phi\mathbf c$ satisfy $(D_*^kg)(1)=0$ for $0\le k\le M-1+s$, i.e. $\operatorname{ord}_{z=1}g\ge M+s$, forcing every entry of $\mathcal A\Phi\mathbf c$ to vanish to order $\ge s+1$ and $\operatorname{ord}_{z=1}\det(\mathcal A\Phi)\ge s+1$, contradiction).
4. **Product-formula balance and Mertens complement:** From $\|\mathbf A_{k+1}\|_1\le(n+k+3d)\|\mathbf A_k\|_1$, replacing one row among $M$ independent rows $\mathbf A_{k_j}(1)$ ($k_j\le\varepsilon n+O_d(1)$) by the cleared integer vector of $P$ produces a nonzero integer determinant $\Delta$ with $\log|\Delta|\le(M-1)(1+\varepsilon+o(1))n\log n$. For every $r\ge K$, $v_p([z^r]R_0)\ge v_p(r!)-(2d+1)\lfloor\log_p r\rfloor$, preserved under $D_*^k$; $\phi_p(r):=v_p(r!)-(2d+1)\lfloor\log_p r\rfloor$ drops only at $r=p^\ell$ ($1\le\ell\le 2d$), total drop $\le d(2d+1)$ independent of $p$ and $K$ (valid for all primes including $p=2,3$ and $p\le2d+1$). Set $Z_P(x):=\sum_{p\le x,\,P(U_p(1),V_p(1))=0}\frac{\log p}{p-1}$. By $\operatorname{adj}(\mathcal B')$ and $f_1(1)_p=1$, whenever $P(U_p(1),V_p(1))=0$ and $p\le K$, $v_p(\Delta)\ge\frac{K}{p-1}-O_d(\log_p K)-O_d(1)$. Summing $v_p(\Delta)\log p\le\log|\Delta|$ over $p\le K$ gives $KZ_P(K)\le(M-1)(1+\varepsilon+o(1))n\log n+O_d(K)$, hence $\limsup_{x\to\infty}\frac{Z_P(x)}{\log x}\le\frac{M-1}{M}$ as $\varepsilon\to0^+$. Subtracting from Mertens' $\sum_{p\le x}\frac{\log p}{p-1}=\log x+O(1)$ yields
   $$
   \liminf_{x\to\infty}\frac{1}{\log x}\sum_{\substack{p\le x\\P(U_p(1),V_p(1))\ne0}}\frac{\log p}{p-1}
   =\liminf_{x\to\infty}\left(1-\frac{Z_P(x)}{\log x}\right)
   \ge 1-\frac{M-1}{M}=\frac{1}{M}. \qquad\square
   $$

### 25C.4 Novelty audit (Article 36) and cross-place product-formula obstruction

- **Literature positioning [Proved Theorem]:** Bertrand–Chirskii–Yebbou (*Ann. Fac. Sci. Toulouse* 13, 2004, 241–260) establish the general effective $F$-series global-relation machinery; Matala-aho–Zudilin (*J. Number Theory* 186, 2018) treat $F_1$ and $U_p(1)$; Väänänen (*Int. J. Number Theory* 14, 2018, `arXiv:1705.04183`) treats ${}_2F_0(\alpha_j,1\mid z)$ at distinct rational parameters $\alpha_j$, not the coalescent parameter derivative $\left.\partial_a(a)_n\right|_{a=1}=n!H_n$. Theorem 25C.2 is therefore classified as a **new application/specialization of BCY's $F$-series machinery to the coalescent harmonic Euler pair $(F_1,F_2)$**, equipped with a new purely algebraic independence proof and full $L_n$-denominator audit.
- **Cross-place obstruction [Counterexample / Obstruction]:** $(U_p(1))_p,(V_p(1))_p\in\prod_p\mathbb Z_p$ are non-principal adèles obeying no single product formula $|x|_\infty\prod_p|x|_p=1$. Theorem 25C.2 uses only rational truncations and $p$-adic valuations and never constrains the archimedean connection constant $e(\gamma-r)$.

---

## 25D. Mixed $E$-function / $D$-series intersection and two-scale saddle obstruction

### 25D.1 Direct elementary re-derivation of Fischler–Rivoal Theorem 2 at $(a,s)=(1,1)$ [Conditional Theorem — known-theorem special case]

In [Fischler–Rivoal (`arXiv:2301.13518`, *J. Number Theory* 261, 2024, 36–54)](https://arxiv.org/abs/2301.13518) (noting `arXiv:2006.10373` is an unrelated control-engineering paper removed by our audit), let $\mathbf E,\mathbf G,\mathbf D$ be the rings of values at algebraic points of $E$-functions (Gevrey order $-1$), analytic continuations of $G$-functions (order $0$), and $1$-summed divergent arithmetic Gevrey-1 series (order $1$; their Remark 1 explicitly notes $\delta\in\mathbf D$). From $\operatorname{Ein}(y)-E_1(y)=\gamma+\log y$ at $y=1$, $e\operatorname{Ein}(1)-\delta=e\gamma$ ($\operatorname{Ein}(z)=zE_{1,2}(-z)$), so for every $r\in\overline{\mathbb Q}$:
$$
H_r(t=0)=e\operatorname{Ein}(1)-r(e-1)\in\mathbf E,\qquad
F_r(t=0)=r+\delta\in\mathbf D,\qquad
H_r(t=0)=F_r(t=0)\iff\gamma=r.
$$

> **Proposition 25D.1 (Elementary intersection re-derivation of Fischler–Rivoal 2024 Theorem 2 at $(a,s)=(1,1)$ [Conditional Theorem — known-theorem special case]).**
> Combining **Conjecture 1** ($\mathbf E\cap\mathbf D=\overline{\mathbb Q}$) of Fischler–Rivoal (2024) with unconditional Siegel–Shidlovskii / Beukers (2006) on $(1,e^z,e^z\operatorname{Ein}(z))$ yields $\gamma\notin\overline{\mathbb Q}$, without requiring Conjecture 2 (which is independent of Conjecture 1), Conjecture 3 (which implies both), or transcendence of $\delta$.

*Proof.* By Siegel–Shidlovskii and Beukers (2006) applied to $(1,e^z,e^{-z},\operatorname{Ein}(z))$ at the regular point $z=1$, $\operatorname{tr.deg}_{\overline{\mathbb Q}}\overline{\mathbb Q}(e,\operatorname{Ein}(1))=2$ unconditionally, so $1,e,e\operatorname{Ein}(1)$ are $\overline{\mathbb Q}$-linearly independent and $H_r(t=0)=e\operatorname{Ein}(1)-r(e-1)\in\mathbf E\setminus\overline{\mathbb Q}$ for every $r\in\overline{\mathbb Q}$. Meanwhile $\delta\in\mathbf D$ gives $F_r(t=0)=r+\delta\in\mathbf D$. If $\gamma=r\in\overline{\mathbb Q}$, then $H_r(t=0)=F_r(t=0)\in(\mathbf E\cap\mathbf D)\setminus\overline{\mathbb Q}$, contradicting Conjecture 1. $\square$

*(Article 36 literature audit & `25R-1`/`25R-2` correction: Checking the primary full text of `arXiv:2301.13518` confirms that Fischler–Rivoal's Theorem 2, under Conjecture 1 alone, already covers transcendence of $\Gamma^{(s)}(a)$ for rational $a>0,s\ge0$ except $\Gamma(n)$, giving $\Gamma'(1)=-\gamma\notin\overline{\mathbb Q}$ at $(a,s)=(1,1)$; their Proposition 1 separately requires Conjecture 2 to deduce the stronger $\gamma\notin\mathbf E$ (Conjectures 1 and 2 are independent, while Conjecture 3 implies both). Proposition 25D.1 is therefore classified strictly as a **direct elementary re-derivation of a known conditional result**, with **no claim of novelty or logical sharpening**. Unconditionally, neither André (2000), Rivoal (2012, $\operatorname{tr.deg}_{\mathbb Q}\mathbb Q(e,\gamma,\delta)\ge2$), nor Fischler–Rivoal (2021, 2024) constrains a linear relation between $e\operatorname{Ein}(1)\in\mathbf E$ and $\delta\in\mathbf D$.)*

### 25D.2 Mixed Hermite–Padé two-scale saddle separation [Proved Theorem / Obstruction]

For the mixed vector $(1,e^z,e^zE_{1,2}(-z),\mathfrak f(1/z))$ ($\mathfrak f(w)=\sum_{N\ge0}(-1)^NN!w^N$), matching Laurent coefficients $k=-1,\ldots,-n$ and $k=0,\ldots,3n+O(1)$ separates into two incompatible asymptotic scales (re-verified and sharpened after `25R-2`'s exponent audit):
- **$E$-side (saddle $R\sim3n$):** $F_E=P_0+P_1e^z+P_2e^zE_{1,2}(-z)$ has a zero of order $\sim3n$ at $0$, so Cauchy optimization on $|z|=R\sim3n$ gives $\log|F_E(1)|\le -3n\log n+\log H_n+O(n)$.
- **$D$-side (saddle $t\sim\sqrt n$):** Negative Laurent matching involves only $P_3$ and enters the Laguerre–Stieltjes family. Benchmarking explicitly on $Q_n(1)=L_n(-1)$ (verified in [check25.py](../check25.py)), the uncleared residual is $|I_n(1)|=|Q_n(1)\delta-P_n(1)|\sim\sqrt\pi e^{1/2}n^{-1/4}e^{-2\sqrt n}$ ($|\delta-P_n/Q_n|\sim2\pi e\cdot e^{-4\sqrt n}$); after multiplying by $n!$ to clear denominators, the integer coefficient height is $H_n=n!Q_n(1)\sim\frac{e^{-1/2}}{2\sqrt\pi}n^{-1/4}n!e^{+2\sqrt n}$, the cleared integer linear form itself explodes as
  $$
  |n!I_n|=\big|H_n\delta-n!P_n(1)\big|
  \sim\sqrt\pi e^{1/2}n^{-1/4}n!e^{-2\sqrt n}
  =\exp\big(n\log n-n-2\sqrt n+O(\log n)\big)\longrightarrow+\infty
  $$
  (already factorially exceeding the irrationality threshold $1$), and the product is $H_n|n!I_n|\sim\frac{1}{2\sqrt n}(n!)^2=\exp(2n\log n-2n+O(\log n))$ (exact cancellation of $e^{\pm2\sqrt n}$).

Thus the cleared $D$-side factorial tail overwhelms the $E$-side decay and fails to tend to $0$, matching Aptekarev's explicit four-term recurrence (`arXiv:0902.1768`) and verified numerically in [check25.py](../check25.py).

---

## 25E. Strictly history-isolated clean-room exploration: fixed irregular equation and gauge obstruction

Given only $\gamma=-\Gamma'(1)$ and $\gamma\notin\mathbb Q$ with zero Rounds 1–24 context, Mistral 5 Flash (`high`) independently rediscovered $E_1=\operatorname{Ein}-\log z-\gamma$ and the rank-3 system $Y_c'=AY_c$ with $F_c(z)=c+\log z+E_1(z)=c-\gamma+\operatorname{Ein}(z)$, proving:
1. **Local/Tannakian blindness [Counterexample / Obstruction]:** Because $Y_c=Y_0(I+cE_{31})$ solves the *same* fixed $\mathbb Q(z)$-system $A$ for every $c\in\{\gamma,\frac12,\sqrt2,2^{1/3}\}$, all coefficient-field, local-exponent, formal-normal-form, monodromy ($M=I-2\pi iE_{32}$), Stokes, $p$-curvature, and differential Galois data are completely independent of $c$.
2. **Rational gauge shift [Proved Theorem + leader refinement]:** The rational gauge $P_a=I+\frac{az}{1+z}E_{13}$ ($a\in\mathbb Q$) shifts $\gamma\mapsto\gamma+a$ while preserving $F(0)=0$, logarithmic coefficient $1$, residue at $0$, monodromy $M$, and leading irregular part at $\infty$. Leader refinement: $p_a$ achieves this shift only by introducing a new finite pole at $z=-1$; forbidding extra singularities on $\mathbb C^*$ forces $p_a\equiv0$ by Liouville's theorem, yet Theorem 1 above still leaves $c$ completely unrestricted inside $Y_c=Y_0(I+cE_{31})$.

---

## Mandatory four-target control table (Article 26) & five-tier classification (Article 23)

| Criterion / structure | $\gamma$ | $\frac12$ | $\sqrt2$ | $2^{1/3}$ | Non-circular separation? |
|---|---|---|---|---|---|
| 25A/25B BVP functional $M(\log y+r)=r-s=0$ | $r=\gamma$ (tautological) | Solvable at $r=\frac12$ | No rational $r$ (by def.) | Same | **No** ($s=\gamma$ built in) |
| 25B looped-sheet $-2\pi ime^y$ & rank-3 gauge | Identical | Identical | Identical | Identical | **No** (target-independent) |
| 25C prime set $P(U_p(1),V_p(1))\ne0$ ($\ge1/M$) | Target-free | Identical | Identical | Identical | **No** (place-local only) |
| 25D conditional intersection $\mathbf E\cap\mathbf D=\overline{\mathbb Q}$ | Implies $\gamma\notin\overline{\mathbb Q}$ | Excludes $s=\frac12$ in $H_s(0)=F_s(0)$ | Excludes $s=\sqrt2$ | Excludes $s=2^{1/3}$ | **Only conditionally on Conjecture 1** |
| 25E local / Stokes / $p$-curvature / Galois group | Identical | Identical | Identical | Identical | **No** (same fixed $A$) |

**Five-tier classification:**
- **Proved Theorems:** 25A errata repairs, downstream trace, and `24B` $L_N^3$/normal-form re-audit; 25B generalized BVP classification (Theorem 25B.1) and looped-sheet explosion (Theorem 25B.2); 25C coupled $(F_1,F_2)$ system, purely algebraic independence proof (Theorem 25C.1), and quantitative joint $p$-adic nonvanishing $\ge1/\binom{d+2}{2}$ / $\ge1/3$ for $S_p(B_r)\ne a$ (Theorem 25C.2); 25D two-scale mixed Padé saddle obstruction; 25E fixed-equation and rational-gauge results.
- **Conditional Theorems:** Proposition 25D.1 (direct elementary intersection re-derivation of Fischler–Rivoal 2024 Theorem 2 at $(a,s)=(1,1)$: Conjecture 1 $\mathbf E\cap\mathbf D=\overline{\mathbb Q}$ + unconditional Siegel–Shidlovskii $\implies\gamma\notin\overline{\mathbb Q}$, with no novelty claim); 25B ($\gamma\notin\mathbb Q\iff$ BVP-solvable subspace of $\mathcal V$ is $\mathcal E_0$).
- **Research Conjectures:** $\gamma\notin\mathbb Q$, $\gamma\notin\overline{\mathbb Q}$, $\delta\notin\overline{\mathbb Q}$, $\mathbf E\cap\mathbf D=\overline{\mathbb Q}$, irrationality of individual $U_p(1),V_p(1)$, and whether general multiple-orthogonal Padé systems remain $e^{-c\sqrt n}$-limited.
- **Numerical Evidence:** [check25.py](../check25.py) verification that $S_p(B_{1/2})$ over $p\le500$ has only four mod-$p$ zeros $\{2,3,7,11\}$, all nonzero mod $p^2$ (100% nonzero in $\mathbb Z_p$); negligible cancellation in $\gamma_n$ through $n=25$; 55-digit quadrature checks.
- **Counterexamples / Obstructions:** Round `24D` $+m\lambda$ yielding $2\lambda\ne0$; refutation of `25C`'s Borel Lemma (1.6) log-degree claim via $\mathcal B(Y_1^2)(s)\sim2\pi i\log(s+2)$; rank-3 rational gauge equivalence and four-function Hermite–Padé endpoint degeneracy (25B); non-principal adèle product-formula barrier (25C); $R\sim n$ vs. $t\sim\sqrt n$ saddle separation (25D); full local/Stokes/$p$-curvature/Galois blindness (25E).

---

## Cross-model adversarial review (25R) & Round 26 open lemmas

Wave 1 completed 5/5 Open Math OS sessions (`25A` Kimi K3.1 Pro `high`; `25B`, `25C` DeepSeek V4.1 Flash `max`; `25D` DeepSeek V4.1 Flash `high`; `25E` Mistral 5 Flash `high` clean-room), followed by Wave 2 cross-model adversarial audits (`25R-1` Kimi K3.1 Pro `high`; `25R-2` Mistral 5 Flash `high`), with **7/7** sessions returning full reports and `turn_complete` events. No private session IDs or platform credentials are stored in this repository.

**Independent adversarial audit verdicts (`25R-1` / `25R-2`) and adopted revisions:**

| Audited item | Referee | Verdict | Key revisions & interceptions adopted |
|---|---|---|---|
| **25B generalized BVP & looped sheet** | `25R-1` (Kimi) | Accept w/ revisions | Specified evaluation at $t=0$ ($y=1$, not $y=0$ where $F_R(y=0)=0$); clarified $F_R^{\mathrm{loop}}$ as analytic continuation of original $F_R$. |
| **25B two-origin Padé & gauge** | `25R-2` (Mistral) | Accept w/ revisions | Verified constant $2\pi e^y$ and $D_n\mid n!L_n$; corrected `25B` draft's denominator direction (irrationality needs an *upper* bound $\log q_n<4\sqrt n$); qualified Stokes preservation up to $G$-conjugation and rationality to $s-r\in\mathbb Q$. |
| **25C.1 purely algebraic proof** | `25R-1` (Kimi) | **Full accept** | Verified Steps 1–6 line-by-line; no substantive gap found. |
| **25C Borel-convolution draft** | Local + `25R-2` | **Rejected / intercepted** | Refuted Lemma (1.6): dominant singularity lies at endpoint collision $s=-1$ ($2(1+s)\log(1+s)$) and continuation to $s=-2$ gives $2\pi i\log(s+2)$ (log degree $1$, not $2$); replaced entirely by 25C.1. |
| **25C.2 quantitative $p$-adic bound** | `25R-1` (Kimi) | Accept w/ revisions | All four adversarial attacks passed (Siegel's lemma, $D_*$ ordinary-point rank, $(n+k)^k$ growth, small primes $p=2,3,\le2d+1$ + adjugate); added explicit ordinary-point Wronskian lemma and Mertens complement derivation via $Z_P(x)$. |
| **25D.1 Conjecture 1 intersection** | `25R-1` + `25R-2` | Accept w/ revisions (novelty withdrawn) | Primary `arXiv:2301.13518` audit confirmed Theorem 2 already yields $\Gamma'(1)=-\gamma\notin\overline{\mathbb Q}$ from Conjecture 1 alone and Conjectures 1, 2 are independent; withdrew all novelty/sharpening claims per Article 36. |
| **25D.2 two-scale mixed Padé** | `25R-2` (Mistral) | Rejected draft exponent & rewritten | Intercepted mismatched $H_n$ vs. $3n\log n$ benchmark and $2n\log n-2\sqrt n$ exponent in `25D` draft; rewritten cleanly using verified Laguerre–Stieltjes $|n!I_n|\sim\exp(n\log n-n-2\sqrt n)$ and $H_n|n!I_n|\sim\exp(2n\log n-2n)$. |

**Round 26 strategic focus:** Round 25 narrows the bottleneck to a single structural wall — **cross-ring comparison between $\mathbf E$ and $\mathbf D$**. Local monodromy, Stokes multipliers, $p$-curvatures, rational gauge groups, finite-place $F$-series densities ($U_p,V_p$), and classical two-scale mixed Padé are now proved insufficient on their own. Recommended Round 26 targets: (1) attack restricted special cases of $\mathbf E\cap\mathbf D=\overline{\mathbb Q}$ on the minimal rank-3 mixed module of $e\operatorname{Ein}(1)-r(e-1)=r+\delta$; (2) test whether multiple-orthogonal (Angelesco/Nikishin) or Mellin–Barnes mixed Padé can bypass or prove an impossibility theorem for the $R\sim n$ vs. $t\sim\sqrt n$ scale separation; (3) preserve one clean-room isolated track focused on Morita's $-\Gamma_p'(1)$ (Coleman integration) or Arakelov/Bost slope constructions.
