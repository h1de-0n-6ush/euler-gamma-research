> [中文](../gamma26.md) | English

# Round 26 — Restricted Mixed Specialization, Stirling Factorial Tower & Independent Arithmetic Exploration

**No irrationality or transcendence proof for $\gamma$.** Following the [37-Article Collaboration Rules](../../COLLABORATION_RULES_EN.md) and the strategic resource allocation, Round 26 executes four tracks plus two independent cross-model adversarial audits: 26A (25%) investigates divisibility and exact differential operators for the restricted mixed function $\Psi_r(z)=e^zE_{1,2}(-z)-re^z-f(1/z)$, intercepts a fatal divisibility error in the initial draft, proves an **unconditional non-mixedness theorem** for Euler's tail across *every* $E$-function, and establishes an exact Borel-transform dictionary identifying Fischler–Rivoal Conjecture 2 with Rounds 20–25's Reverse Transfer (Missing Lemma X); 26B (20%) consolidates and extends Round 25C as a standalone arithmetic asset—conducting a 10-source literature priority audit, generalizing to the arbitrary-order unsigned-Stirling factorial tower $(G_0,\dots,G_m)$, proving a pure-monomial Shidlovskii determinant with zero roots in $\mathbb C^*$ and polynomial-in-$d$ effective BCY constants, and proving archimedean $e\Gamma(-u,1)$ and Morita $\Gamma_p$ bridge obstructions; 26C (10%) stress-tests Round 25C and produces a consolidated Rounds 20–25 dependency ledger and symbol standard; 26D (45%) executes four strictly history-isolated clean-room explorations (`26D-1`–`26D-4`, covering the digamma difference field and Borel resurgence, exponential-integral modules and Mahler's conditional relation gate, and Morita's $p$-adic $\Gamma_p'(1)$ Wilson congruences and CRT shadows). All reproducible checks are in [check26.py](../check26.py) with saved output [check26.txt](../check26.txt).

**Unified notation (adopting `26C` and `26R-2` recommendations).** Throughout we distinguish: $\Lambda_N:=\operatorname{lcm}(1,\dots,N)$ (separate from Laguerre polynomials $L_n$); $\gamma$ for Euler's constant versus $\gamma_{\mathrm{inc}}(a,x):=\int_0^x t^{a-1}e^{-t}\,dt$ for the lower incomplete gamma function; formal series $G_k(z)=\sum_{n\ge0}(-1)^nc(n+1,k+1)z^n$, their $p$-adic sums $V_{p,k}:=G_k(1)_p\in\mathbb Z_p$, and their archimedean Borel–Laplace sums $\mathcal G_k:=\int_0^\infty e^{-t}\mathcal B(G_k)(t)\,dt$; and cyclic differential-module rank $M_P$ versus tower height $m$.

**Dependency graph (Articles 32 & 35).** 26A relies on Fischler–Rivoal (2024, `arXiv:2301.13518`) Definition 1 and Lemma 1, the Chudnovsky–André–Katz regularity theorem, and Rounds 20D/25C $G$-function primitive theory; 26B relies on Round 25C and Bertrand–Chirskii–Yebbou (2004, `DOI:10.5802/afst.1069`) §1 and §3; 26C audits Rounds 20–25 and supplies the continuous-$x$ transfer used in 26B; `26D-1`–`26D-4` are completely isolated from Rounds 1–25 and from one another.

---

## 26A. Restricted mixed divisibility, exact operators & the Reverse-Transfer Borel dictionary

### 26A.1 Interception of the 26A draft divisibility error & unconditional non-mixedness [Proved Theorem]

First we record this round's most consequential cross-verification interception: the Wave-1 draft `26A` (DeepSeek V4.1 Flash `max`) claimed for $f(w)=\sum_{n\ge0}(-1)^nn!w^n$ and any $E$-function $F(z)$ that "$(F(z)-f(1/z))/(z-1)$ is mixed $\iff F(1)=0$," arguing in §1.2–1.3 that since $r!\mid(n-1)!$, the partial sum $S_{n-1}:=\sum_{r=0}^{n-1}(-1)^rr!$ could be written $(n-1)!s_n$ with $s_n\in\mathbb Z$ so that $h_0(w)=-wf(w)/(1-w)$ would have Borel denominators dividing $\Lambda_N$. Both local assertions in [check26.py](../check26.py) and independent adversarial referee `26R-2` (Mistral 5 Flash) **independently refuted this step**: $r!\mid(n-1)!$ goes the wrong way; already at $n=4$, $S_3=-4$ gives $S_3/3!=-2/3\notin\mathbb Z$, at $n=6$, $-S_5/6!=5/36$ with $36\nmid\Lambda_6=60$, and by $n=20$ the reduced denominator already satisfies $\frac{1}{20}\log d_{20}>1.83$ [Counterexample / Obstruction].

Tracing that refutation yields a far sharper, zero-gap structural theorem unifying Fischler–Rivoal's Conjecture 2 with Rounds 20–25:

> **Theorem 26A.1 (Borel-primitive equivalence for mixed quotients & unconditional non-mixedness for Euler's tail [Proved Theorem]).**
> Let $F(z)=\sum_{n\ge0}f_nz^n$ be any $E$-function, let $\mathfrak f(w)=\sum_{m\ge0}b_m m!w^m$ be any Э-function (so its formal Borel transform $B(t):=\mathcal B(\mathfrak f)(t)=\sum_{m\ge0}b_mt^m$ is a $G$-function), and put $\Psi(z):=F(z)-\mathfrak f(1/z)$ (a mixed function in the sense of Fischler–Rivoal 2024, Definition 1).
> 1. **General equivalence:** The quotient $\frac{\Psi(z)}{z-1}$ is a mixed function (i.e., $(z-1)\Psi_1=\Psi$ for some mixed function $\Psi_1=A(z)+\mathfrak h(1/z)$ as formal Laurent series, or equivalently as $1$-sums on a joint non-anti-Stokes sector $\theta\in(-\pi/2,\pi/2)$) **if and only if**
>    $$
>    c:=F(1)\in\overline{\mathbb Q}
>    \qquad\text{and}\qquad
>    G_c(t):=e^t\int_0^t e^{-u}\bigl(c-B(u)\bigr)\,du
>    =\sum_{n=1}^{\infty}\frac{c-\sum_{k=0}^{n-1}b_k k!}{n!}\,t^n
>    \text{ is a }G\text{-function.}
>    $$
> 2. **Exact Borel dictionary (Conjecture 2 $\equiv$ Missing Lemma X):** Setting $F\equiv0$, Fischler–Rivoal's **Conjecture 2** (`\label{conjantie}`: $\mathfrak f_\theta(1)=0\implies\frac{\mathfrak f(1/z)}{z-1}=\frac{w\mathfrak f(w)}{1-w}$ is an Э-function) translates via $B=\mathcal B(\mathfrak f)$ **identically term-by-term** into the Rounds 20–25 Reverse Transfer Conjecture (Missing Lemma X):
>    $$
>    \mathcal S_{\infty,\theta}(B)=\int_0^{\infty e^{i\theta}}e^{-u}B(u)\,du=0
>    \quad\Longrightarrow\quad
>    g_0(t)=-e^t\int_0^t e^{-u}B(u)\,du\text{ is a }G\text{-function}
>    \quad(\Longleftrightarrow\ \mathcal S_p(B)=0\ \forall p\text{ and all-branch Fuchsianity}).
>    $$
> 3. **Monodromy-residue obstruction & Euler's tail:** Suppose $B(t)=\mathcal B(\mathfrak f)(t)$ admits a closed loop $\gamma$ on its Riemann surface with nonzero Laplace-twisted period $\oint_\gamma e^{-u}B(u)\,du\ne0$ (or a nonzero iterated monodromy difference of $e^t$-coefficients, such as $8\pi^2(e^{t+1}-1)$ for Round 24B's $B_r=\log^2(1+t)+2r\log(1+t)$). Then for **every** $c\in\mathbb C$, $G_c(t)$ has an irregular singularity of Poincaré rank $1$ at $t=\infty$ ($e^t$ enters its monodromy span) and is never a $G$-function. In particular, for Euler's tail $f(w)=\sum_{n\ge0}(-1)^nn!w^n$ ($B(t)=\frac{1}{1+t}$, $\operatorname{Res}_{u=-1}\frac{e^{-u}}{1+u}=e\ne0$) and **every $E$-function $F(z)$ (including $F\equiv0$ or $F(1)=0$)**,
>    $$
>    \boxed{\;\frac{F(z)-f(1/z)}{z-1}\ \text{is NEVER a mixed function.}\;}
>    $$

*Proof.* **(Part 1)** Suppose $(z-1)(A(z)+\mathfrak h_\theta(1/z))=F(z)-\mathfrak f_\theta(1/z)$ on a joint large non-anti-Stokes sector (normalizing $\mathfrak h(0)=0$ by absorbing constants into $A$). By Fischler–Rivoal Lemma 1 (equivalently, applying the order-strict Phragmén–Lindelöf principle on the complementary sector of opening $\pi-\eta<\pi$ and Liouville's theorem to the entire order-$\le1$ function $W(z)=(z-1)A(z)-F(z)$, verified by `26R-1`), the equality holds as formal Laurent series. Writing $A(z)=\sum_{n\ge0}\alpha_nz^n$ and $\mathfrak h(w)=\sum_{m\ge1}\beta_mw^m$, matching $z^n$ ($n\ge1$) gives $\alpha_{n-1}-\alpha_n=f_n$; summing $n=1,\dots,N$ and letting $N\to\infty$ ($\alpha_N\to0$ since $A$ is entire) yields $\alpha_0=F(1)-f_0$, hence $c:=F(1)=f_0+\alpha_0\in\overline{\mathbb Q}$. Matching $z^0$ and $z^{-m}$ ($m\ge1$) yields $\beta_1=c-b_00!$ and $\beta_{m+1}-\beta_m=-b_mm!$, so by induction $\beta_m=c-\sum_{k=0}^{m-1}b_kk!$, i.e. $\mathfrak h(w)=\frac{w(c-\mathfrak f(w))}{1-w}$. Termwise differentiation of its Borel transform $G_c(t)=\sum_{m\ge1}\frac{\beta_m}{m!}t^m$ gives $G_c'(t)-G_c(t)=c-B(t)$ with $G_c(0)=0$, so $G_c(t)=e^t\int_0^t e^{-u}(c-B(u))\,du$. Conversely, if $c=F(1)\in\overline{\mathbb Q}$ and $G_c$ is a $G$-function, André–Beukers (Beukers 2006, Corollary 2.2) makes $A(z)=(F(z)-c)/(z-1)$ an $E$-function while $\mathfrak h(w)=\frac{w(c-\mathfrak f(w))}{1-w}$ is an Э-function, satisfying $(z-1)(A+\mathfrak h(1/z))=F-\mathfrak f(1/z)$.

**(Part 2)** Take $F\equiv0$ ($c=0$) and reverse signs: $\frac{w\mathfrak f(w)}{1-w}$ is an Э-function $\iff g_0(t)=-e^t\int_0^t e^{-u}B(u)\,du$ is a $G$-function, while $\mathfrak f_\theta(1)=\int_0^{\infty e^{i\theta}}e^{-u}B(u)\,du=\mathcal S_{\infty,\theta}(B)$. Combine with [Theorem 20D.3](gamma20.md) and [Round 21](gamma21.md).

**(Part 3 — two independent proofs)** *Complex-analytic proof (valid for all $c\in\mathbb C$):* Because $e^{-u}$ is entire, $\oint_\gamma e^{-u}c\,du=0$, so analytic continuation around $\gamma$ adds $-\left(\oint_\gamma e^{-u}B(u)\,du\right)e^t\ne0$ to $G_c(t)$. For $B(t)=\frac{1}{1+t}$, one positive loop around $u=-1$ adds $-2\pi ie\cdot e^t\ne0$; explicitly, the minimal ODE of $G_c(t)$ is $(1+t)y''-ty'-y=0$ for $c=0$ and $(1+t)y'''+(1-t)y''-2y'=0$ for $c\ne0$, both annihilating $e^t$ (verified in [check26.py](../check26.py)) and having an irregular singularity of Poincaré rank $1$ at $t=\infty$. By the Chudnovsky–André–Katz regularity theorem (every $G$-function has a Fuchsian minimal ODE on $\mathbb P^1(\mathbb C)$), $G_c(t)$ is never a $G$-function. *Purely $p$-adic proof (valid for all $c\in\overline{\mathbb Q}$):* If $c\in\overline{\mathbb Q}$ has degree $d$ and minimal polynomial $P_c\in\mathbb Z[X]$, then $B_c(t)=\frac{1}{1+t}-c$ has $p$-adic defect $U_p(1)-c$; by BCY (2004) / [Round 25C](gamma25.md) (and Theorem 26B.1 below), $P_c(U_p(1))\ne0$ on a set of primes of Mertens density $\ge\frac{1}{d+1}$ (in particular $\ge\frac12$ at $c=0$), so $C_{\mathcal P}(B_c)=\infty$ and by [Round 20D](gamma20.md) $G_c$ has super-exponential denominators and is never a $G$-function. $\square$

> **Corollary 26A.2 (Consequence of restricted Conjecture 3 [Conditional Theorem]).**
> Assuming Fischler–Rivoal's **Conjecture 3** (`\label{conj1}`: $\Psi_\theta(1)=0\implies\Psi(z)/(z-1)$ mixed) restricted solely to Euler's tail $f(w)=\sum_{n\ge0}(-1)^nn!w^n$ immediately forces $F(1)\ne f_0(1)=\delta$ for **every** $E$-function $F$, i.e. $\delta=eE_1(1)\notin\mathbf E$; specializing to $F_r(z)=e^zE_{1,2}(-z)-re^z$ (which is an $E$-function with $F_\gamma(1)=\delta$ if $\gamma\in\overline{\mathbb Q}$) gives $\gamma\notin\overline{\mathbb Q}$ without even invoking Beukers's theorem on $F_r(1)$. *(Unconditionally, Beukers 2006 still proves $F_r(1)=e(\operatorname{Ein}(1)-r)\notin\overline{\mathbb Q}$ for all $r\in\overline{\mathbb Q}$.)*

### 26A.2 Exact differential operators and local singularities for $\Psi_r$ and $\widetilde\Psi_r$ [Proved Theorem]

Put $D=\frac{d}{dz}$, $\psi_1(z)=e^zE_{1,1}(-z)=\frac{e^z-1}{z}$, $\psi_2(z)=e^zE_{1,2}(-z)=\frac{e^z\operatorname{Ein}(z)}{z}$ (using Fischler–Rivoal's $E$-function convention $E_{a,s}(z)=\sum_{n\ge0}\frac{z^n}{n!(n+a)^s}$), $F_r=\psi_2-re^z=-r-rz\psi_1+\psi_2$, and $g(z)=f(1/z)$ (whose $1$-sum is $ze^zE_1(z)$, so $\Psi_{r,0}(1)=e(\gamma-r)$). The vector $(1,\psi_1,\psi_2,g)^T$ spans a closed rank-4 $\mathbb Q(z)$-module. Audited by both [check26.py](../check26.py) and `26R-2`:
1. **Minimal annihilator of $F_r$ (order 3):** $M_{F,r}=z^2Q_rD^3-z(2rz^2-2rz-5r-2z+5)D^2+(rz^3-5rz^2-6rz+4r-z^2+7z-4)D+(2rz^2+rz-4r-2z+3)$ with $Q_r(z)=rz+r-1$.
2. **Minimal annihilator of $g(z)=f(1/z)$ (order 2):** $M_g=z^2D^2-(z^2+z)D+1$ (kernel $\operatorname{span}\{ze^z,g\}$).
3. **Minimal annihilator of $\Psi_r=F_r-g$ (exact order 4 for every $r\in\mathbb C$):** In the basis $(1,\psi_1,\psi_2,g)$, the exact $4\times4$ determinant is
   $$
   \det(\Psi_r,\Psi_r',\Psi_r'',\Psi_r''')=\frac{2\bigl(rz^4-4rz^3+rz^2-2rz-2r-2z^3+10z^2-6z+2\bigr)}{z^6}\not\equiv0
   $$
   for every fixed $r\in\mathbb C$ (linear in $r$ with non-proportional coefficient polynomials). Adopting `26R-2`'s exact wording: the **monic** order-4 annihilator sends both $F_r$ and $g$ to the same nonzero rational function $h_r(z)=\frac{2\Delta_r(z)}{z^3(rz^4-4rz^3+rz^2-2rz-2r-2z^3+10z^2-6z+2)}$ ($\Delta_r=rz^4+rz^3-4rz^2-10rz+4r-2z^3+2z^2+10z-4$); dividing by $h_r(z)$ gives $\mathcal A_r/(2\Delta_r)$ sending both to the constant $1$.
4. **Minimal common annihilator killing $F_r$ and $g$ separately (exact order 5):** $\mathcal L_r^{\mathrm{sep}}=\operatorname{LCLM}(M_{F,r},M_g)$ (leading coefficient $z^3\Delta_r(z)$), order $3+2=5$ since $\ker M_{F,r}\cap\ker M_g=\{0\}$.
5. **All-$z>0$ compatible version $\widetilde\Psi_r(z)=e^z(\operatorname{Ein}(z)-r)-\frac1zf(1/z)$:** Its $1$-sum equals $e^z(\log z+\gamma-r)$ for all $z>0$, and the rank-2 operator $L_{\mathrm{mix}}:=zD^2+(1-2z)D+(z-1)$ satisfies $L_{\mathrm{mix}}(e^z(\operatorname{Ein}(z)-r))=L_{\mathrm{mix}}(e^zE_1(z))=1$ and $L_{\mathrm{mix}}(\widetilde\Psi_{r,0})=0$.
6. **Local singularity / Beukers desingularization obstruction [Counterexample / Obstruction]:** The first-order rank-4 system has poles only at $\{0,\infty\}$; $z=1$ is strictly regular for all $r$, with scalar operators exhibiting only isolated apparent singularities at $r=\frac12$ ($M_{F,r}$, exponents $0,1,3$), $r=\frac23$ ($\mathcal A_r$), and $r=\frac34$ ($\mathcal L_r^{\mathrm{sep}}$). Failure of mixed division is a global Borel irregularity/height obstruction, not removable by Beukers desingularization.

---

## 26B. Unsigned-Stirling factorial tower, pure-monomial Shidlovskii determinant & effective BCY constants

### 26B.1 Literature priority audit (Article 36) and $F_3$ sign correction [Proved Theorem]

Checking arXiv and Crossref/DOI records across 10 primary sources—Bertrand–Chirskii–Yebbou (2004, `DOI:10.5802/afst.1069`), Matala-aho–Zudilin (2018, `arXiv:1703.02633`), Väänänen (2018, `arXiv:1705.04183`, which **explicitly excludes $\alpha_i-\alpha_j\in\mathbb Z$**), Seppälä (2018, `arXiv:1809.10997`), Ernvall-Hytönen–Matala-aho–Seppälä (2018, 2021), Palojärvi (2022), Chirskii (2014, 2015, 2019), and Sorokin (1986, 1988)—found **no prior occurrence** of the coalescent derivative $F_2(z)=\left.\partial_\alpha{}_2F_0(\alpha,1\mid-z)\right|_{\alpha=1}=\sum_{n\ge0}n!H_n(-z)^n$, $V_p(1)$, or the unsigned-Stirling tower $(G_k)$ below. *(zbMATH was gated behind a human check and general differential-Galois results can implicitly imply independence of triangular towers, so per Article 36 we classify this as a new specialization/extension of the BCY framework without claiming exhaustive priority.)*

**Sign correction for $F_3$ [Proved Theorem]:** With unsigned Stirling numbers $c(n,k)=|s(n,k)|$ satisfying $c(n+1,k+1)=n!\,e_k(1,\frac12,\dots,\frac1n)$ ($c(n+1,3)=\frac{n!}{2}(H_n^2-H_n^{(2)})$), define unambiguously (adopting `26R-2`'s signed/unsigned clarification):
$$
G_k(z):=\sum_{n\ge0}(-1)^nc(n+1,k+1)z^n,\qquad
Y_k(z):=zG_k(z)=\sum_{n\ge0}(-1)^nc(n+1,k+1)z^{n+1}=(-1)^k\sum_{N\ge k+1}s(N,k+1)z^N\qquad(k\ge0),
$$
so $G_0=F_1$ and $G_1=F_2$. Exact Borel transforms and the closed $\mathbb Q(z)$-system $D_m$ ($L:=z^2\frac{d}{dz}+(z+1)$) are
$$
\mathcal B(Y_k)(s)=\frac{(-1)^k}{(k+1)!}\log^{k+1}(1+s),\qquad
\mathcal B(G_k)(s)=\frac{(-1)^k}{k!}\frac{\log^k(1+s)}{1+s},\qquad
LG_0=1,\qquad LG_k=-zG_{k-1}\ (k\ge1).
$$
By contrast, the plus-sign variant $\widetilde F_3(z)=\sum_{n\ge0}\frac{n!}{2}(H_n^2+H_n^{(2)})(-z)^n$ has Borel transform $\frac{2\operatorname{Li}_2(-s)+\log^2(1+s)}{2(1+s)}$, introducing $\operatorname{Li}_2(-s)$ and leaving the pure-logarithm tower (verified by [check26.py](../check26.py) and `26R-2`).

### 26B.2 All-order algebraic independence & self-contained quantitative $p$-adic nonvanishing [Proved Theorem]

Put $V_{p,k}:=G_k(1)_p=\sum_{n\ge0}(-1)^nc(n+1,k+1)\in\mathbb Z_p$ (convergent since $v_p(c(n+1,k+1))\ge v_p(n!)-k\lfloor\log_p n\rfloor\to\infty$; $V_{p,0}=U_p(1),V_{p,1}=V_p(1)$).

> **Theorem 26B.1 (All-order Stirling-tower algebraic independence & joint $p$-adic nonvanishing [Proved Theorem]).**
> 1. **(Algebraic independence, fully accepted by `26R-1`)** For every $m\ge0$, $G_0,\dots,G_m$ are algebraically independent over $\mathbb C(z,e^{1/z},\log z)$ (hence over $\mathbb C(z)$).
> 2. **(Quantitative joint $p$-adic nonvanishing)** For any nonzero $P\in\mathbb Q[X_0,\dots,X_m]$ of total degree $d\ge1$, let $M_P:=\dim_{\mathbb C(z)}\operatorname{span}_{\mathbb C(z)}\{(z^2\frac{d}{dz})^jP(G_0,\dots,G_m):j\ge0\}\le M:=\binom{d+m+1}{m+1}$. Then
>    $$
>    \liminf_{x\to\infty}\frac{1}{\log x}\sum_{\substack{p\le x\\P(V_{p,0},\dots,V_{p,m})\ne0}}\frac{\log p}{p-1}
>    \ge\frac{1}{M_P}\ge\frac{1}{\binom{d+m+1}{m+1}}.
>    $$
>    In particular, for any nonzero $Q\in\mathbb Q[T]$ of degree $m+1$ with $Q(0)=0$ and any $a\in\mathbb Q$, the weighted Mertens density of primes with $S_p(Q(\log(1+t)))\ne a$ has $\liminf\ge\frac{1}{m+2}$.

*Proof.* **(Part 1: Kolchin–Ostrowski proof, replacing `26B` §2.4(ii)'s incomplete Galois draft)** Put $x=1/z$ and $u_k(x):=e^{-x}Y_k(1/x)$, satisfying $u_0'=-e^{-x}/x$ and $u_k'=u_{k-1}/x$ ($k\ge1$). Over $L_0:=\mathbb C(x,e^x,\log x)$, introduce primitives $w_j'=e^{-x}(\log x)^j/x$ ($0\le j\le m$). The explicit lower-triangular relation
$$
u_k(x)=\sum_{j=0}^k(-1)^{j+1}\frac{(\log x)^{k-j}}{(k-j)!\,j!}\,w_j(x)\qquad(0\le k\le m)
$$
has nonzero constant diagonal $(-1)^{k+1}/k!$ (verified through $k=6$ in [check26.py](../check26.py)), so $L_0(w_0,\dots,w_m)=L_0(u_0,\dots,u_m)=L_0(G_0,\dots,G_m)$. By the Kolchin–Ostrowski theorem, algebraic dependence of $w_0,\dots,w_m$ over $L_0$ forces $g'=e^{-x}P(\log x)/x$ for some nonzero $P(T)=\sum_{j=0}^d c_jT^j\in\mathbb C[T]$ ($c_d\ne0$) and $g\in L_0$. Expanding $g\in\mathbb C(x,\log x)(E)$ ($E:=e^x$) at $E=0$ and extracting the $E^{-1}$-coefficient $h\in\mathbb C(x,\log x)$ yields $h'-h=P(\log x)/x$. Write $h=A/B$ in lowest terms in $\mathbb C(x)[L]$ ($L:=\log x$). Any monic irreducible $q\mid B$ ($\deg_Lq=e\ge1$) satisfies $q\mid D(q)$ ($D=\partial_x+x^{-1}\partial_L$); since $\deg_LD(q)<\deg_Lq$, $D(q)=0$, forcing $c_{e-1}'=-e/x$, impossible in $\mathbb C(x)$. Thus $h\in\mathbb C(x)[L]$, and the top $L$-degree gives $h_d'-h_d=c_d/x$ in $\mathbb C(x)$, impossible since a pole at $0$ gives order $\ge2$ on the left while regularity at $0$ gives residue $0\ne c_d$. Hence $G_0,\dots,G_m$ are algebraically independent over $L_0$.

**(Part 2: complete self-contained Mertens-density proof addressing `26R-1` Item 3)** Clear denominators to $\widetilde P=D_PP\in\mathbb Z[X_0,\dots,X_m]$ (zero set unchanged by 26C(a)) and work on the $M_P$-dimensional cyclic module $\mathcal M_P\subseteq\operatorname{Sym}^dD_m$ (basis $\mathbf f=(1,f_1,\dots,f_{M_P-1})^T$ satisfying $z^2\mathbf f'=B(z)\mathbf f$, $B\in M_{M_P}(\mathbb Z[z])$, $\deg B\le1$, ordinary at $z=1$).
1. *Kummer multinomial denominator bound:* For every monomial $\prod_{k=0}^m G_k^{a_k}$ ($\sum a_k\le d$), dividing the $z^n$ coefficient by $n!$ gives $\sum\binom{n}{n_1,\dots}^{-1}\prod(-1)^{n_i}e_{k_i}(1,\dots,1/n_i)$, whose $p$-adic valuation is $\ge-(d(m+1)-1)\lfloor\log_p n\rfloor$ for $p\le n$ and $\ge0$ for $p>n$, so the common denominator divides $\Lambda_N^{d(m+1)-1}=e^{O_{d,m}(N)}$ (verified in [check26.py](../check26.py)).
2. *Weighted Siegel's lemma & Shidlovskii non-degeneracy:* Fix $\varepsilon\in(0,\frac12)$ and $K_n:=\lfloor(M_P-\varepsilon)n\rfloor$. Using the $n!$-scaled Type-I basis of BCY §2 Lemma 2.1 / [Round 25C](gamma25.md) (clearing $\Lambda_{K_n}^{d(m+1)-1}$), Siegel's lemma yields a nonzero integer polynomial row $\mathbf P^{(0)}\in\mathbb Z[z]^{M_P}$ ($\deg P_i^{(0)}\le n$) with $\operatorname{ord}_0(\mathbf P^{(0)}\cdot\mathbf f)\ge K_n$ and height $\log H(\mathbf P^{(0)})\le n\log n+O_\varepsilon(n\sqrt{\log n})$. Iterating $D_*=z^2\frac{d}{dz}$ yields $\mathcal A(z)$ with finite Shidlovskii shift $s\le n_0(\operatorname{Sym}^dD_m)$ (explicitly bounded below), so at the ordinary point $z=1$ some $M_P-1$ rows together with the target form $\mathbf c_{\widetilde P}$ form a nonzero integer determinant $\Delta_n\in\mathbb Z\setminus\{0\}$ with $\log|\Delta_n|\le(M_P-1)n\log n+O_\varepsilon(n\sqrt{\log n})$.
3. *Adjugate valuation bound & Mertens transfer:* Put $Z_P(x):=\{p\le x:\widetilde P(V_{p,0},\dots,V_{p,m})=0\}$. For every $p\in Z_P(K_n)$, adjugate expansion in $\mathbb Q_p$ combined with Step 1's per-prime valuation bound $(d(m+1)-1)\lfloor\log_p K_n\rfloor$ gives $v_p(\Delta_n)\ge\min_{j\ge2}v_p(R_j(1)_p)\ge v_p(K_n!)-O_{d,m}(\log_p K_n)$ (Round 29 `29H-1` erratum: the original draft wrote $O_{d,m}(\log K_n)$ without base $p$; multiplying by $\log p$ yields $O_{d,m}(\log K_n)$ per prime, summing over at most $\pi(K_n)$ primes to $O_{d,m}(K_n)$). Summing over $p\in Z_P(K_n)$ via $\sum_{p\in Z_P(K_n)}v_p(\Delta_n)\log p\le\log|\Delta_n|$ and $v_p(K_n!)=\frac{K_n}{p-1}+O(\log_p K_n)$ gives
   $$
   K_n\sum_{p\in Z_P(K_n)}\frac{\log p}{p-1}\le(M_P-1)n\log n+O_\varepsilon(n\sqrt{\log n}).
   $$
   Dividing by $K_n\log K_n=(M_P-\varepsilon)n\log n+O(n)$, applying Mertens's theorem $\sum_{p\le K_n}\frac{\log p}{p-1}=\log K_n+O(1)$ to pass to the complement, invoking 26C(c)'s exact continuous-$x$ transfer ($O_{M_P}(\log x/x)$ gap on $(K_n,x]$), and letting $\varepsilon\to0^+$ yields $\liminf\ge\frac{1}{M_P}$. Finally, $S_p(\log^{k+1}(1+t))=(-1)^k(k+1)!V_{p,k}$ makes $S_p(Q(\log(1+t)))-a$ linear ($d=1$) in $(V_{p,0},\dots,V_{p,m})$, so $M_P\le m+2$ gives $\ge\frac{1}{m+2}$. $\square$

### 26B.3 Pure-monomial Shidlovskii determinant & effective BCY constants [Proved Theorem]

> **Theorem 26B.2 (Pure-monomial Shidlovskii determinant & polynomial effective BCY constants [Proved Theorem]).**
> 1. **(Pure-monomial determinant, accepted by `26R-1`)** For $d=1,M=m+2$, $\mathbf F=(1,G_0,\dots,G_m)^T$, and any nonzero $\mathbf P^{(0)}\in\mathbb Q[z]^M$ ($\deg P_i^{(0)}\le n$) with $\operatorname{ord}_0(\mathbf P^{(0)}\cdot\mathbf F)\ge Mn+M-1-\sigma$ ($\sigma\ge0$), the $D_*$-iterated matrix $\mathcal A(z)$ satisfies
>    $$
>    \det\mathcal A(z)=z^{Mn+\binom{M}{2}-\sigma}Q(z),\qquad \deg Q\le\sigma.
>    $$
>    In particular, at maximal Padé order $\sigma=0$ ($K=Mn+M-1$), $\det\mathcal A(z)=C_{m,n}z^{Mn+\binom{M}{2}}$ ($C_{m,n}\in\mathbb Q$); whenever $(n,\dots,n)$ is normal ($C_{m,n}\ne0$, certified in [check26.py](../check26.py) for $M=3,n=1,\dots,5$ and $M=4,n=1,2,3$), $\det\mathcal A(z)$ has **zero roots in $\mathbb C^*$** (exact Shidlovskii shift $s=0$ at every $\alpha\in\mathbb Q^\times$).
> 2. **(Exact local generalized orders & effective BCY constant, verified verbatim against BCY 2004 §3 pp. 251–252)** The system $\operatorname{Sym}^dD_m$ (rank $M=\binom{d+m+1}{m+1}$) has singularities only at $\{0,\infty\}$, degree $q=2$, exact height $H(\operatorname{Sym}^dD_m)=d$, and Bertrand–Beukers generalized orders
>    $$
>    r_0(\operatorname{Sym}^dD_m)=-d,\qquad r_\infty(\operatorname{Sym}^dD_m)=0.
>    $$
>    By Bertrand–Chirskii–Yebbou (2004, §3 pp. 251–252, invoking Bertrand–Beukers 1985 Theorem 1 and Lemma 2bis: $r_0=C_1M+C_2M^2$, $n_0\le2r_0$, $C_1=-\sum r_a$, $C_2\le q$),
>    $$
>    \boxed{\;n_0(\operatorname{Sym}^dD_m)\le 2(dM+2M^2)=2dM+4M^2.\;}
>    $$
>    Together with the verified $F$-class parameters $c_1=d(m+1),c_2=1,c_3=d(m+1),D_0=1$ and $H(\operatorname{Sym}^dD_m)=d$ in BCY Theorem 1.1 (pp. 243–244, $K=\mathbb Q,\xi=1,h(1)=\ln2$), for every nonzero $P\in\mathbb Z[X_0,\dots,X_m]$ of degree $\le d$ and height $H$ ($H^*=\max\{H,H_0\}$), there exists an explicit prime $p\in[P_{\mathrm{lower}}(\ln H^*),P_{\mathrm{upper}}(\ln H^*)]$ satisfying
>    $$
>    \bigl|P(V_{p,0},\dots,V_{p,m})\bigr|_p\ge(H^*)^{-M-\frac{M+3+2MC_5}{\sqrt{\ln\ln H^*}}}.
>    $$

*Proof.* **(Part 1)** Each step $D_*+(\cdot)A_0$ increases degrees by at most $1$, giving $\deg\det\mathcal A\le\sum_{k=0}^{M-1}(n+k)=Mn+\binom{M}{2}$. Denoting the tail vector (columns $1,\dots,M-1$) of row $k$ by $\mathbf a_k$, the lower-bidiagonal block of $A_0$ yields $\mathbf a_{k+1}+\mathbf a_k=z\mathcal L(\mathbf a_k)$, where $\mathcal L(\mathbf a)_j:=za_j'-a_j-a_{j+1}$ ($a_{m+1}:=0$) preserves $\operatorname{ord}_0$. Hence $\mathbf a_k=(z\mathcal L-I)^k\mathbf a_0=\sum_{r=0}^k(-1)^{k-r}\binom{k}{r}\mathbf b_r$ with $\mathbf b_r:=(z\mathcal L)^r\mathbf a_0$ satisfying $\operatorname{ord}_0\mathbf b_r\ge r$. By multilinearity, every $(M-1)\times(M-1)$ tail minor (omitting column $0$ and any single row) is an integer combination of $\mathbf b$-minors; any nonzero term must select $M-1$ distinct indices $r_1<\dots<r_{M-1}$ (repeated rows vanish), giving $\operatorname{ord}_0\ge 0+1+\dots+(M-2)=\binom{M-1}{2}$. Replacing column $0$ by $\mathcal A\mathbf F=(R^{(0)},\dots,R^{(M-1)})^T$ ($F_0=1$ preserves $\det\mathcal A$) with $\operatorname{ord}_0R^{(k)}\ge K=Mn+M-1-\sigma$, Laplace expansion along column $0$ gives $\operatorname{ord}_0\det\mathcal A\ge K+\binom{M-1}{2}=Mn+\binom{M}{2}-\sigma$, matching the degree bound.

**(Part 2, supplying `26R-1`'s required local generalized-order proof)** At $z=0$, the particular solution $U=(1,G_0,\dots,G_m)^T\in\mathbb Q[[z]]^{m+2}$ has order $0$, while the homogeneous $(m+1)\times(m+1)$ block $z^2v'+(z+1)v=-zNv$ ($N$ lower-shift nilpotent) transforms under $v=e^{1/z}z^{-1}w$ to $zw'=-Nw$, with fundamental solutions $e^{1/z}z^{-1}\sum_{j=0}^m\frac{(-\log z)^j}{j!}N^j\mathbf c$ of generalized order $-1$; thus $r_0(D_m)=-1$ and $r_0(\operatorname{Sym}^dD_m)=-d$. At $z=\infty$ ($w=1/z$), $Y'(w)=-w^{-2}A_m(1/w)Y(w)$ has a simple pole at $w=0$ whose residue matrix has eigenvalues $0$ and $+1$ (one Jordan block of size $m+1$), giving residue eigenvalues $0,1,\dots,d$ on $\operatorname{Sym}^dD_m$ and hence $r_\infty(\operatorname{Sym}^dD_m)=0$. In the monomial basis $e_{\mathbf a}=G_0^{a_0}\cdots G_m^{a_m}$ ($\sum a_k\le d$), $z^2e_{\mathbf a}'=a_0e_{\mathbf a-\mathbf e_0}-(z+1)(\sum a_k)e_{\mathbf a}-z\sum_{k\ge1}a_ke_{\mathbf a-\mathbf e_k+\mathbf e_{k-1}}$ has integer coefficients bounded in modulus by $d$, giving $T(z)=z^2$, $q=2$, and exact height $H(\operatorname{Sym}^dD_m)=d$ (BCY Remark 1.5, p. 246). Applying BCY §3 pp. 251–252 and Theorem 1.1 yields the stated bounds (noting per `26R-2` that the polynomial bound $2dM+4M^2$ comes from BCY §3, not the generic double-exponential Theorem 1.2). $\square$

### 26B.4 Archimedean $e\Gamma(-u,1)$ identity & Morita $\Gamma_p$ obstructions [Proved Theorem / Obstruction]

1. **Archimedean Borel–Laplace generating identity [Proved Theorem, verified to 80 digits by `26R-2`]:** Setting $\mathcal G_k:=\int_0^\infty e^{-t}\mathcal B(G_k)(t)\,dt=\frac{(-1)^k}{k!}\int_0^\infty e^{-t}\frac{\log^k(1+t)}{1+t}\,dt$,
   $$
   \sum_{k\ge0}\mathcal G_ku^k=\int_0^\infty e^{-t}(1+t)^{-1-u}\,dt=e\,\Gamma(-u,1)=e\bigl(\Gamma(-u)-\gamma_{\mathrm{inc}}(-u,1)\bigr).
   $$
   Expanding $\Gamma(1-u)=1+\gamma u+\sum_{r\ge1}A_ru^{r+1}$ ($A_1=\frac{\gamma^2}{2}+\frac{\pi^2}{12}$, $A_2=\frac{\gamma^3}{6}+\frac{\gamma\pi^2}{12}+\frac{\zeta(3)}{3}$) and $\gamma_{\mathrm{inc}}(-u,1)=-\frac1u+\sum_{r\ge0}S_{r+1}u^r$ ($S_r:=\sum_{n\ge1}\frac{(-1)^n}{n!\,n^r}$) yields $\mathcal G_0=e(-\gamma-S_1)=\delta$ and $\mathcal G_r=-e(A_r+S_{r+1})$ for $r\ge1$ (certified to 42 digits in [check26.py](../check26.py)).
   - **Obstruction [Counterexample / Obstruction]:** The generating function is the *upper incomplete gamma* $e\Gamma(-u,1)$, not $\Gamma(1+u)$; $\gamma$ is inseparably mixed with $\pi^2,\zeta(3)$ and the non-polynomial lower incomplete-gamma tails $S_{r+1}$, so no finite combination isolates $\gamma$ or $\Gamma^{(k)}(1)$.
2. **$p$-adic analytic generating function vs. Morita $\Gamma_p$ [Counterexample / Obstruction]:** The uniformly convergent $p$-adic function $U_p(u):=\sum_{n\ge0}(-1)^n(1+u)_n$ on $\mathbb Z_p$ satisfies $V_{p,k}=\frac{1}{k!}U_p^{(k)}(0)$. Its convergence relies on repeated $p$-factors in $n!$, whereas Morita's $\Gamma_p(n)=(-1)^n\prod_{1\le j<n,p\nmid j}j$ discards $p$-multiples to keep the unit part; their functional equations are structurally incompatible, obstructing any finite polynomial identity relating $V_{p,k}$ to $\Gamma_p^{(j)}(1)$.

---

## 26C. Round 25C stress-test & Rounds 20–25 consolidated theorem ledger

Track `26C` (Kimi K3.1 Pro `high`) audited three edge cases of Round 25C and the compatibility of all six pillars across Rounds 20–25:

### 26C.1 Three Round 25C refinements [Proved Theorem / Obstruction]

1. **Zero exceptional primes from denominator clearing [Proved Theorem]:** For $\widetilde P=D_PP\in\mathbb Z[X,Y]$ ($D_P\in\mathbb Z_{>0}$), $D_P\in\mathbb Q_p^\times$ implies $P(U_p,V_p)=0\iff\widetilde P(U_p,V_p)=0$ for *every* prime $p$ (including $p\mid D_P$), adding only $O_{P,M}(1)$ to archimedean determinant heights.
2. **Minimal cyclic-module ranks [Proved Theorem]:** From $D(F_1-a)=-(z+1)(F_1-a)+1-(z+1)a$ and $D(F_2-a)=-(z+1)(F_2-a)-z(F_1-a)-(2z+1)a$, the exact cyclic ranks are $M_{X-a}=2$ and $M_{Y-a}=3$ for every $a\in\mathbb Q$, yielding sharp determinant-method exponents $\ge\frac12$ for $U_p(1)\ne a$ and $\ge\frac13$ for $V_p(1)\ne a$.
3. **Continuous-$x$ transfer & value-measure boundaries [Proved Theorem / Obstruction]:** Since $K_n=\lfloor(M_P-\varepsilon)n\rfloor$ has $K_{n+1}-K_n=O_{M_P}(1)$, the gap $(K_n,x]$ contributes $O_{M_P}(\log x/x)$ without any prime-gap hypothesis, giving $\liminf_{x\to\infty}R_P(x)=\liminf_{n\to\infty}R_P(K_n)$ identically. The adjugate valuation bound $v_p(\Delta_n)\ge\min\{v_p(q_p),n-C_P\}$ yields a weak max-bound $\max_{p\le K_n}|P(U_p,V_p)|_p\ge\exp(-\frac{1+o(1)}{M_P-\varepsilon}K_n\log K_n)$ (noting that effective lower bounds at nonzero places are **already established by BCY 2004 Theorem 1.1**, so no priority is claimed), but yields **no product bound** $\prod_{p\le x}|q_p|_p$ (zeros kill the product and valuations above $n-C_P$ are uncontrolled).

### 26C.2 Consolidated Rounds 20–25 theorem ledger [Proved Theorem]

All six pillars are logically compatible (in particular, Pillar 4's $\Lambda_N^3$ denominators do not violate Pillar 1's integer-only dichotomy; they enter via Pillar 2's arithmetic $G$-function primitive theory because $v_p(\Lambda_N^3)=O(\log N)\ll v_p(N!)$ and $\log\Lambda_N\sim N$):

| Pillar & core result | Tier | Dependencies & attribution | Four-target behavior |
|---|---|---|---|
| **Pillar 1 (20D):** Zero-or-Infinite Dichotomy $C_{\mathcal P}(B)\in\{0,\infty\}$ for holonomic integer $G$-functions | Proved Theorem | Holonomicity + ACK regularity; background: Bombieri (1981), André (2000) | Target-independent |
| **Pillar 1 boundary (20D):** $R\ge1$ non-holonomic $C_{\mathcal P}=\log2$ counterexample | Counterexample / Obstruction | Explicit series; proves holonomicity is indispensable | Target-independent |
| **Pillar 2 (21A–22A):** Forward finite-weight transfer (including $\Lambda_N^{O(1)}$ class) | Proved Theorem | Pillar 1 + $G$-function primitive denominator theory | Target-independent |
| **Pillar 3 (23B–23C):** All-branch finite reverse criterion | Proved Theorem | Essential hypothesis: $c_w=0$ on *all* required branches (no single-ray shortcut) | Sees only imposed exponential coefficient |
| **Pillars 4–5 (24B/25A/25B):** Opposite winding $c_1-c_{-1}=8\pi ie(\gamma-r)$, two-point BVP & reverse transfer on log family $\Leftrightarrow\gamma\notin\mathbb Q$ | Proved Theorem (equiv.) / Conditional Theorem (irrationality) | Fully verified post-`25A` errata; uses Pillar 2 $\Lambda_N^3$ extension | Numerically separates $r=\gamma$ from $\frac12,\sqrt2,2^{1/3}$, but a hypothetical rational $\gamma=q$ vanishes identically at $r=q$ |
| **Pillar 6 (25C/26B):** Stirling tower $(G_0,\dots,G_m)$ algebraic independence, quantitative $p$-adic density $\ge1/M_P$, pure-monomial $\det\mathcal A$ & effective BCY constants | Proved Theorem | Kolchin–Ostrowski + Kummer bound + BCY (2004) §1, §3; independent of Pillars 1–5 | No target parameter; identical across all four controls |

---

## 26D. Strictly history-isolated clean-room explorations (45%, 4 sessions)

Given ONLY $\gamma=\lim_{n\to\infty}(H_n-\log n)=-\Gamma'(1)$ and the goal $\gamma\notin\mathbb Q$ / $\gamma\notin\overline{\mathbb Q}$ with zero Rounds 1–25 context and no restrictions on mathematical methods (`26D-4` was dynamically added under Article 16 to ensure an orthogonal non-$E_1$/non-$\operatorname{Ein}$ direction):

1. **`26D-1` (DeepSeek V4.1 Flash `max`) — Digamma difference equation, Borel zero-mode blindness & abstract difference-field rigidity [Proved Theorem / Obstruction]:**
   - Frames $\gamma$ as the asymptotic constant of $F(z+1)-F(z)=1/z$, $F(1)=0$: $F(x)=\psi(x)+\gamma\sim\log x+\gamma+S(1/x)$ with $S(u)=-\frac u2-\sum_{n\ge1}\frac{B_{2n}}{2n}u^{2n}$.
   - **Exact Borel transform & zero-mode blindness (verified to 57 digits by `26R-2`):** $\mathcal BS(t)=\frac1t-\frac{1}{1-e^{-t}}$ is *removable* at $t=0$ (value $-\frac12$) with simple poles exclusively at $t_k=2\pi ik$ ($k\in\mathbb Z\setminus\{0\}$), all of residue $-1$; Laplace integration yields $\int_0^\infty e^{-zt}\mathcal BS(t)\,dt=\psi(z)-\log z$ and Binet's integral $\gamma=\int_0^\infty e^{-t}(\frac{1}{1-e^{-t}}-\frac1t)\,dt$ (verified to 48 digits in [check26.py](../check26.py)). Adopting `26R-2`'s precision: lateral Borel resummation, alien derivatives, and Stokes jumps at $t_k\ne0$ see all nonconstant periodic Fourier modes $e^{-2\pi ikz}$, while shifting $F_c=\psi+c$ alters only the $k=0$ constant mode (origin $\delta$-support), making all nonzero Borel/resurgence invariants identical across $\{\gamma,\frac12,\sqrt2,2^{1/3}\}$.
   - **Abstract difference-field isomorphism (accepted by `26R-2` with embedded-field caveat):** Because $\psi$ has infinitely many finite poles $0,-1,-2,\dots$, $F_c$ is transcendental over $\mathbb C(z)$, so $K_c:=\overline{\mathbb Q}(z,F_c)$ with shift $\sigma(F_c)=F_c+1/z$ is isomorphic as an *abstract* $\overline{\mathbb Q}(z)$-difference field to $K_{c'}$ for all $c,c'\in\mathbb C$ (note: not necessarily fixing $\mathbb C$ as embedded subfields). The evaluation $\operatorname{ev}_1(F_c)=c-\gamma$ is external to the abstract difference field.

2. **`26D-2` (Kimi K3.1 Pro `high`) & `26D-3` (Mistral 5 Flash `high`) — Independent convergence to $E_1/\operatorname{Ein}$ module blindness & Mahler's conditional relation gate [Proved Theorem / Conditional Theorem / Obstruction]:**
   - Both independent clean-room sessions again converged onto $E_1(z)=\operatorname{Ein}(z)-\log z-\gamma$ and its fixed rational operators $\mathcal L=zD^3+(z+2)D^2+D$ (`26D-2`) and $L=zD^2+(z+1)D$ (`26D-3`), independently re-proving complete blindness of exponents, monodromy, Stokes matrices, $p$-curvatures, and differential Galois groups across $c\in\{\gamma,\frac12,\sqrt2,2^{1/3}\}$ (corroborating [Round 25E](gamma25.md)).
   - `26D-3` additionally assembled $G(z)=e^z\operatorname{Ein}(z)=\sum_{n\ge1}\frac{H_n}{n!}z^n$ and the primary literature chain from Mahler (1968, `DOI:10.1098/rspa.1968.0111`) via Aptekarev (2009, `arXiv:0902.1768`, Remark 1) and Rivoal (2012) to Wolfs–Van Assche (2025, `arXiv:2404.09799`): $\operatorname{tr.deg}_{\overline{\mathbb Q}}\overline{\mathbb Q}(e,\operatorname{Ein}(1))=2$ unconditionally. For $\Delta_r:=e(\operatorname{Ein}(1)-r)$, $\operatorname{tr.deg}_{\overline{\mathbb Q}}\overline{\mathbb Q}(e,\Delta_r)=2$ for all $r\in\overline{\mathbb Q}$, giving the sharp **conditional relation gate [Conditional Theorem]**: existence of a nonzero $P\in\overline{\mathbb Q}[X,Y]$ with $P(e,\delta)=0$ implies $\gamma\notin\overline{\mathbb Q}$. *(Honesty note: logically airtight, yet $e$ and $\delta$ are themselves expected to be algebraically independent under standard transcendence heuristics, so the hypothesis $P(e,\delta)=0$ is expected to be false.)*

3. **`26D-4` (Kimi K3.1 Pro `high`, dynamically added orthogonal non-$E_1$/non-$\operatorname{Ein}$ track) — Morita $p$-adic $\Gamma_p'(1)$ Wilson congruences & CRT obstruction [Proved Theorem / Obstruction]:**
   - **Round 27 correction.** With $\gamma_p=-\Gamma_p'(1)$ and $W_p=((p-1)!+1)/p$, one has $\gamma_p\equiv-W_p\bmod p$ only for the stated range $p\ge5$. At 3 the Bernoulli correction survives. See [27C](gamma27.md) for the proof.
   - **Exact low-prime specializations:** The true values $\gamma_p\bmod p$ are $0,0,2,10,0$ for $p=3,5,7,11,13$ (matching $-W_p\bmod p$ for all $p\ge5$); moreover $\gamma_3\equiv3\pmod9$ ($v_3(\gamma_3)=1$) and $\Gamma_5(26)+1=41363226782215962625\equiv125\pmod{625}$ gives exact $\gamma_5\equiv20\pmod{25}$ and $v_5(\gamma_5)=1$ ($-W_p\bmod p$ and $p=5$ stability at $h=125$ verified in [check26.py](../check26.py)).
   - **CRT finite-shadow obstruction & arithmetic fixes [Counterexample / Obstruction]:** For any finite set $S$ of odd primes, CRT produces an integer $A\in\mathbb Z$ matching all mod-$p$ residues and prescribed finite valuations. *Correction log:* `26D-4`'s witness $A=65$ (and Round 26's mod-25 witness $A=30095$) match $-W_p\bmod p$ for $p\ge5$; incorporating the exact $p=3$ repair, the smallest positive integer matching all five true residues ($p\in\{3,5,7,11,13\}$) **and** both $\gamma_3\equiv3\pmod9$ and $\gamma_5\equiv20\pmod{25}$ is $A=5070=2\cdot3\cdot5\cdot13^2$. Combined with the absence of a continuous field embedding $\mathbb R\leftrightarrow\mathbb C_p$, $v_5(\gamma_5)=1$ separates $\gamma_5$ from $1/2,\sqrt2,2^{1/3}$ (all having $v_5=0$) without constraining archimedean $\gamma$.

---

## Mandatory four-target control table (Article 26) & five-tier classification (Article 23)

| Criterion / structure | $\gamma$ | $\frac12$ | $\sqrt2$ | $2^{1/3}$ | Non-circular separation? |
|---|---|---|---|---|---|
| 26A.1 mixedness of $(F(z)-f(1/z))/(z-1)$ | Never mixed (all $E$-functions $F$) | Never mixed | Never mixed | Never mixed | **No** (uniformly false; excludes $\delta\in\mathbf E$ only under Conj. 3) |
| 26A.2 operator orders (4 / LCLM 5) & local $z=1$ | 4 / 5, ordinary | 4 / 5 ($r=\frac12$ apparent) | 4 / 5, ordinary | 4 / 5, ordinary | **No** ($\det(\Psi_r,\dots,\Psi_r''')\not\equiv0$ for every $r$) |
| 26B.1–26B.2 Stirling-tower density $\ge1/M_P$, pure-monomial $\det$ & effective BCY | Outside $\overline{\mathbb Q}$-domain (target-free) | $L_{1/2}$ density $\ge\frac13$ | Norm ($d=2$) $\ge\frac16$ | Norm ($d=3$) $\ge\frac1{10}$ | **No** (depends solely on algebraic degree; no archimedean bridge) |
| 26D-1 digamma Borel poles $2\pi ik$ & abstract $K_c$ | Identical poles & abstract field | Identical | Identical | Identical | **No** (only external evaluation $\operatorname{ev}_1(F_c)=c-\gamma$ differs) |
| 26D-2 / 26D-3 fixed $E_1/\operatorname{Ein}$ module invariants | Identical | Identical | Identical | Identical | **No** (26D-3 gate $P(e,\delta)=0$ expected false) |
| 26D-4 Morita $v_5(\gamma_5)=1$ & Wilson congruences | **Undetermined** (no $\mathbb R\leftrightarrow\mathbb Q_5$ map) | $v_5=0$ (excludes $=\gamma_5$) | $v_5=0$ (same) | $v_5=0$ (same) | **No** (separates $\gamma_5$ only; integer $A=30095$ matches finite shadow) |

**Five-tier classification:**
- **Proved Theorems:** Theorem 26A.1 (Borel-primitive equivalence for mixed quotients, Conjecture 2 $\equiv$ Missing Lemma X dictionary, monodromy-residue obstruction, and unconditional non-mixedness for Euler's tail); 26A.2 exact order-3/2/4/5 operators and $L_{\mathrm{mix}}$; 26B.1 $F_3$ sign correction and Stirling-tower Borel identities; Theorem 26B.1 (all-order Kolchin–Ostrowski algebraic independence and self-contained Mertens density $\ge1/M_P$); Theorem 26B.2 (pure-monomial Shidlovskii determinant $\det\mathcal A=z^{Mn+\binom{M}{2}-\sigma}Q(z)$ and polynomial effective BCY constant $n_0\le2dM+4M^2$ with exact $H(\operatorname{Sym}^dD_m)=d$); 26B.4 archimedean generating identity $\sum\mathcal G_ku^k=e\Gamma(-u,1)$; 26C Round 25C zero exceptional primes, minimal ranks $M_{X-a}=2,M_{Y-a}=3$, continuous-$x$ transfer, and Rounds 20–25 ledger; 26D-1 digamma Borel transform and abstract difference-field isomorphism; 26D-4 Wilson congruence and $\gamma_5\equiv20\pmod{25}$.
- **Conditional Theorems:** Corollary 26A.2 (restricted Conjecture 3 on Euler's tail $\implies\delta\notin\mathbf E$ and $\gamma\notin\overline{\mathbb Q}$); 26D-3 conditional relation gate ($P(e,\delta)=0\implies\gamma\notin\overline{\mathbb Q}$, hypothesis expected false).
- **Research Conjectures:** $\gamma\notin\mathbb Q$, $\gamma\notin\overline{\mathbb Q}$, $\delta\notin\mathbf E$, Fischler–Rivoal Conjectures 1–3 (equivalently Missing Lemma X), and all-$(m,n)$ Padé normality $C_{m,n}\ne0$ of $(1,G_0,\dots,G_m)$.
- **Numerical Evidence:** [check26.py](../check26.py) scans over $p\le300$ showing $U_p(1)$ has mod-$p$ zeros $\{2,5,13,37\}$ ($v_2(U_2(1))=2$, all others nonzero mod $p^2$) and $V_{p,2}$ has single mod-$p$ zero $\{19\}$ (nonzero mod $19^2$, 100% nonzero in $\mathbb Z_p$); $C_{m,n}\ne0$ certified for $M=3,n\le5$ and $M=4,n\le3$; 42–80 digit quadrature checks.
- **Counterexamples / Obstructions:** **Interception & refutation of `26A` §1.2–1.3's $S_{n-1}=(n-1)!s_n$ claim** ($-2/3\notin\mathbb Z$ at $n=4$, $5/36$ with $36\nmid60$ at $n=6$); failure of local Beukers desingularization and unconditional non-mixedness for Euler's tail (26A); mixing with lower incomplete-gamma tails $S_{r+1}$ and unit-part vs. $p$-scaled-factorial conflict against Morita $\Gamma_p$ (26B); absence of a product lower bound (26C); Borel zero-mode blindness and abstract difference-field rigidity (26D-1); fixed $E_1/\operatorname{Ein}$ module blindness (26D-2/26D-3); CRT rational shadows ($A=65$ and corrected $A=30095$) and missing $\mathbb R\leftrightarrow\mathbb Q_p$ comparison (26D-4).

---

## Cross-model adversarial review (26R) & Round 27 strategic roadmap

Wave 1 completed 7/7 Open Math OS sessions (`26A`, `26B`, `26D-1` on DeepSeek V4.1 Flash `max`; `26C`, `26D-2`, `26D-4` on Kimi K3.1 Pro `high`; `26D-3` on Mistral 5 Flash `high`), followed by Wave 2 cross-model adversarial audits (`26R-1` on Kimi K3.1 Pro `high`; `26R-2` on Mistral 5 Flash `high`), with **9/9** returning complete reports and `turn_complete` events and cleanly stopped. No private session IDs or credentials are stored in this repository.

| Audited item | Referee | Verdict | Key revisions & interceptions adopted |
|---|---|---|---|
| **26A draft $F(1)=0$ criterion & $S_{n-1}=(n-1)!s_n$** | Local [check26.py](../check26.py) + `26R-2` (Mistral) | **Rejected & rewritten** | Dual interception at $n=4$ ($-2/3\notin\mathbb Z$) and $n=6$ ($5/36,36\nmid60$)—`26R-1` missed this by not checking small $n$, demonstrating the value of cross-model + executable assertions; rewritten completely as zero-gap Theorem 26A.1 (unconditional non-mixedness + Conjecture 2 $\equiv$ Missing Lemma X). |
| **26A order-4 / order-5 operators** | `26R-2` (Mistral) | Accept w/ revisions | Independently verified $\det(\Psi_r,\dots,\Psi_r''')\not\equiv0$ for every fixed $r$; clarified that the monic order-4 operator sends both $F_r,g$ to the same rational function $h_r(z)$, and dividing by $h_r(z)$ sends both to $1$. |
| **26B.1(a) Kolchin–Ostrowski proof** | `26R-1` (Kimi) | **Full accept** | Verified line-by-line with zero gaps; simultaneously confirmed and discarded `26B` §2.4(ii)'s incomplete Galois draft. |
| **26B.1(b) all-order Mertens density** | `26R-1` (Kimi) | Accepted after full proof added | Verified exponents $\binom{d+m+1}{m+1}$ and $1/(m+2)$; added complete self-contained weighted-Siegel + Kummer + adjugate + continuous-$x$ transfer proof above. |
| **26B.2(a) pure-monomial Shidlovskii det** | `26R-1` (Kimi) | **Full accept** | Degree, order, $(z\mathcal L-I)^k$, and Laplace bookkeeping all verified; tightened row/column wording and stated general $\sigma\ge0$ form plus normality $C_{m,n}\ne0$. |
| **26B.2(b) effective BCY $n_0\le2dM+4M^2$** | `26R-1` + `26R-2` + local BCY primary check | Accepted after attribution & local proof fix | Direct NUMDAM check confirmed the polynomial bound comes from **BCY 2004 §3 pp. 251–252** (not `26B`'s misattributed Theorem 1.1/1.2; `26R-2`'s OCR misread p. 244's exponent); added full local generalized-order proof $r_0=-d,r_\infty=0,H(D)=d$. |
| **26B $F_3$ fix & archimedean $e\Gamma(-u,1)$** | `26R-2` (Mistral) | **Accept (notation fix)** | Verified all signs and coefficients to 80 digits; defined $Y_k=zG_k$ explicitly and separated $\gamma$ from $\gamma_{\mathrm{inc}}(-u,1)$. |
| **26D-1 digamma Borel & difference field** | `26R-2` (Mistral) | Accept w/ revisions | Verified Laplace identity to 57 digits; incorporated the *abstract* $\overline{\mathbb Q}(z)$-isomorphism caveat and lateral-resummation / alien-derivative wording. |
| **26D-4 Morita $\Gamma_5'(1)$ & CRT** | Local [check26.py](../check26.py) | Fixed & accepted | Confirmed $\gamma_5\equiv20\pmod{25},v_5(\gamma_5)=1$; corrected `26D-4` §3's $A=65\equiv15\not\equiv20\pmod{25}$ slip and supplied exact mod-25 witness $A=30095$. |

**Round 27 strategic roadmap.** Theorem 26A.1 unifies two previously separate obstructions into one identity: **under the Borel transform, Fischler–Rivoal Conjecture 2 (Э-quotient closure) is literally Rounds 20–25's Reverse Transfer (Missing Lemma X)**, while any tail with nonzero Laplace-twisted monodromy residue (including Euler's $f(w)$) unconditionally blocks mixed quotients for *every* $E$-function. Meanwhile, all four clean-room explorations confirm that single-equation local, difference-field, resurgence, or pure $p$-adic congruence invariants without a cross-place bridge are exhausted. Recommended Round 27 priorities:
1. **Polish 26B (Stirling factorial tower + pure-monomial Shidlovskii determinant + polynomial BCY constants) into a standalone publishable-grade manuscript**, attacking all-$(m,n)$ Padé normality $C_{m,n}\ne0$ (eliminating generic $n_0$ completely) and optimizing simultaneous $p$-adic linear-independence measures for $V_{p,0},\dots,V_{p,m}$;
2. **Characterize the zero-Laplace-monodromy Borel subspace** (the constructive complement of Theorem 26A.1): classify which holonomic $G$-functions $B(t)$ have $\oint_\gamma e^{-u}B(u)\,du=0$ on all closed loops together with $\mathcal S_\infty(B)=0$, pinpointing the exact restricted class where nontrivial mixed divisibility (Fischler–Rivoal Conjectures 2–3) can live;
3. **Shift clean-room exploration toward genuinely global arithmetic-geometric height / period frameworks** not yet probed (such as Bost–Charles arithmetic slopes for exponential periods, Fresán–Jossen mixed Hodge comparison on exponential motives, or simultaneous Diophantine constraints coupling $\gamma$ with Stieltjes constants $\gamma_k$).
