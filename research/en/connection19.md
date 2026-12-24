> [中文](../connection19.md) | English

# 19A: Cross-Place Height Comparison for $C_{0\to\infty}(\gamma)$ and the $1/2$-Litmus Audit

This note addresses Round 19 Priority 1, building directly on [18A](tensor18.md) and [18C](stokes18.md). We systematically examine whether the **central connection matrix $C_{0\to\infty}(\gamma)$** linking the regular singularity $z=0$ and irregular singularity $z=\infty$ of the rank-3 Euler $E$-function system can be coupled with finite-place $p$-curvature, Arakelov heights, or overconvergent Frobenius structures to structurally exclude the rational parameter $r=1/2$. **This note does NOT prove that $\gamma$ is irrational or transcendental.** Every statement is strictly classified as **PROVED**, **CONDITIONAL**, or **OPEN**, and audited against the mandatory $1/2$-litmus test (excluding $r=1/2$ without smuggling in the definition or numerical value of $\gamma$).

---

## 1. Exact Matrix Families, Unconditional Basis-Shear Controls, and the Normalized Additive No-Go Theorem

Recall from [18C](stokes18.md) the rank-3 Euler system
$$Y'(z)=A_0(z)Y(z),\qquad A_0(z)=\begin{pmatrix}0&0&0\\0&-1&0\\1/z&-1/z&0\end{pmatrix}\in M_3(\mathbb Q(z)),$$
with canonical fundamental solutions at $0$ and $\infty$,
$$\Phi_0=\begin{pmatrix}1&1&0\\0&e^{-z}&0\\0&\operatorname{Ein}(z)&1\end{pmatrix},\qquad \Phi_\infty=\begin{pmatrix}1&0&0\\0&e^{-z}&0\\-\log z&E_1(z)&1\end{pmatrix},$$
satisfying $\Phi_0=\Phi_\infty C(\gamma)$, where for any $r,\delta\in\mathbb C$,
$$C(r)=\begin{pmatrix}1&r&0\\0&1&0\\0&1&1\end{pmatrix},\qquad U(\delta)=I+\delta E_{12}=\begin{pmatrix}1&\delta&0\\0&1&0\\0&0&1\end{pmatrix}.$$
The local monodromy $M_0=I+2\pi i E_{13}$, formal infinity monodromy $\widehat M_\infty=I+2\pi i E_{13}$, and Stokes multiplier $\operatorname{St}_\pi=I-2\pi i E_{12}$ satisfy $C(r)M_0C(r)^{-1}=\widehat M_\infty\operatorname{St}_\pi=M_0\operatorname{St}_\pi$ identically for all $r\in\mathbb C$.

### Proposition 19A.1 (Unconditional Basis-Shear Control)

For every $q\in\mathbb Q$ (in particular $q=1/2$ or $q=0$), define the basis-sheared fundamental solution
$$\Phi_0^{(q)}:=\Phi_0 U(q-\gamma)=\begin{pmatrix}1&1&0\\0&e^{-z}&0\\0&\operatorname{Ein}(z)+q-\gamma&1\end{pmatrix}.$$
Then $\Phi_0^{(q)}$ solves the **same** $\mathbb Q(z)$-ODE $Y'=A_0Y$ and satisfies $\Phi_0^{(q)}=\Phi_\infty C(q)$. Because $U(q-\gamma)$ centralizes both $M_0$ and $\operatorname{St}_\pi$, $\Phi_0^{(q)}$ shares **identical** singularity types, formal differential module, $M_0$, $\operatorname{St}_\pi$, global differential Galois group $\mathbb G_a^2\rtimes\mathbb G_m$, $p$-curvatures at all primes, and entire order/type with $\Phi_0$.

* **Litmus implication:** Any invariant insensitive to the right basis shear $\Phi_0\mapsto\Phi_0 U(\delta)$ is provably blind to $\gamma\ne q$. The only datum broken by $\Phi_0^{(q)}$ is the canonical zero-end normalization $F(0)=0$, since $(\operatorname{Ein}+q-\gamma)(0)=q-\gamma$.

### Theorem 19A.2 (Constant-Gauge Family & Normalized Additive No-Go Theorem)

For any $c\in\mathbb C$, set $T_c=I+cE_{32}$ and
$$A_c(z):=T_c A_0(z)T_c^{-1}=A_0(z)-cE_{32}=\begin{pmatrix}0&0&0\\0&-1&0\\1/z&-1/z-c&0\end{pmatrix},$$
with $F_c(z)=\operatorname{Ein}(z)+c(e^{-z}-1)$ and $G_c(z)=E_1(z)+ce^{-z}$. Then:

1. **Preserved normalization & shifted connection:** $F_c(0)=0$, $\Phi_0^{(c)}=T_c\Phi_0$ and $\Phi_\infty^{(c)}=T_c\Phi_\infty$ solve $Y'=A_cY$ with $\Phi_0^{(c)}=\Phi_\infty^{(c)}C(\gamma-c)$, preserving the residue at $0$, slope $1$ at $\infty$, $M_0$, and $\operatorname{St}_\pi$.
2. **Coefficient-field circularity:**
   $$A_c(z)\in M_3(\mathbb Q(z))\iff c\in\mathbb Q,\qquad F_c(z)\text{ is an }E\text{-function}\iff c\in\overline{\mathbb Q}.$$
   Hence achieving a rational central entry $\gamma-c=q\in\mathbb Q$ while keeping $A_c\in M_3(\mathbb Q(z))$ is possible **if and only if $\gamma\in\mathbb Q$** (and keeping $F_c$ an $E$-function iff $\gamma\in\overline{\mathbb Q}$).
3. **General normalized additive no-go:** Let $F=\operatorname{Ein}+H$ with $H$ entire, $H(0)=0$, solving $y_3'=z^{-1}y_1+b(z)y_2$ ($b\in\mathbb Q(z)$, $y_1=1,y_2=e^{-z}$) with a formal exponential amplitude at $\infty$. Then $s(z):=H'(z)e^z=b(z)+z^{-1}$ is both entire and rational, hence a polynomial $s\in\mathbb Q[z]$. Consequently
   $$H_\infty:=\int_0^\infty s(t)e^{-t}\,dt\in\mathbb Q,$$
   and asymptotic matching at $\infty$ forces central parameter $r=\gamma+H_\infty\in\gamma+\mathbb Q$. Thus within the entire normalized additive $\mathbb Q(z)$-framework, $r\in\mathbb Q\iff\gamma\in\mathbb Q$.

**Proof sketch:** Parts (1)–(2) follow directly from matrix conjugation and $[z^n]F_c=(-1)^{n-1}(\frac1n-c)/n!$. For (3), $s(z)=H'(z)e^z\in\mathcal O(\mathbb C)\cap\mathbb Q(z)=\mathbb Q[z]$; integrating by parts gives $H(z)=H_\infty-e^{-z}P(z)$ ($P\in\mathbb Q[z]$), so $F(z)=(\gamma+H_\infty)+\log z+E_1(z)-e^{-z}P(z)$ with central parameter $r=\gamma+H_\infty$. $\square$

> **Scope note:** Theorem 19A.2 rules out normalized additive $\mathbb Q(z)$-controls on the fixed base $(1,e^{-z})$; it does not exclude non-additive rational ODEs.

### Corollary 19A.3 (Common Rational Scalar ODE & Non-Additive Rank-3 Rational Control)

1. **Common scalar ODE hiding Cauchy data:** Setting $a=-c$, every $F_a(z)=\operatorname{Ein}(z)+a(1-e^{-z})$ satisfies the **same** rational scalar ODE
   $$zF'''+2(z+1)F''+(z+2)F'=1,$$
   with fixed rational Taylor recurrence $n(n+1)^2a_{n+1}+2n^2a_n+(n-1)a_{n-1}=0$ ($n\ge 2$), hiding $a$ inside the initial value $a_1=F_a'(0)=1+a$.
2. **Explicit rank-3 rational control outside the additive ansatz:** Allowing both $e^z$ and $e^{-z}$, let $H(z):=\frac12(1-e^{-z})+\frac12(\operatorname{Ein}(z)-\operatorname{Ein}(-z))$. Then $H(0)=0$ and $Y=(e^z,e^{-z},H(z))^T$ solves the rational system $Y'=B(z)Y$ on $\mathbb P^1\setminus\{0,\infty\}$ with
   $$B(z)=\begin{pmatrix}1&0&0\\0&-1&0\\\frac{1}{2z}&\frac12-\frac{1}{2z}&0\end{pmatrix}\in M_3(\mathbb Q(z)),$$
   exhibiting regular singularity at $0$, slope $1$ and nontrivial Stokes jump at $\infty$, and exact real connection part $1/2$ ($\gamma+\log x$ cancels identically between $\operatorname{Ein}(x)$ and $\operatorname{Re}\operatorname{Ein}(-x)$).

---

## 2. Exact Closed-Form $p$-Curvature, Kurepa's $\delta_p$, and Differential Galois Group

### Theorem 19A.4 (Exact Closed-Form $p$-Curvature)

For any prime $p$ and any $p$-integral parameter $c$, the $p$-curvature $\psi_p(A_c)=(\frac{d}{dz}-A_c)^p\bmod p\in M_3(\mathbb F_p(z))$ equals
$$\psi_p(A_c)\equiv\begin{pmatrix}0&0&0\\0&1&0\\z^{-p}&S_p(z)+c&0\end{pmatrix}\pmod p,\qquad S_p(z):=\sum_{j=0}^{p-1}(-1)^j j!\,z^{-j-1}\in\mathbb F_p(z).$$
Moreover:
1. $\psi_p(A_c)=T_c\psi_p(A_0)T_c^{-1}\pmod p$;
2. For all $c,z$, the characteristic polynomial is $\lambda^2(\lambda-1)$ and the Jordan form is $J_2(0)\oplus J_1(1)$ (constant rank $2$);
3. At the nonsingular point $z=1$, the $(3,2)$ entry of the Euler system equals Kurepa's $p$-adic left factorial (the mod-$p$ reduction of the $p$-adic Euler–Gompertz constant $\delta_p=\sum_{j\ge 0}(-1)^j j!$):
   $$\psi_p(A_0)_{32}(1)=S_p(1)\equiv\delta_p\pmod p.$$

Verified symbolically in [connection19.py](../connection19.py) for $p\in\{2,3,5,7,11,13\}$; scanning all $25$ primes $p\le 97$ gives $1-2\delta_p\equiv 0\pmod p$ precisely at $p\in\{3,7,17\}$.

### Proposition 19A.5 (Explicit Differential Galois Group)

In the Euler basis $\Phi_0$, the global differential Galois group is the 3-dimensional semidirect product $\mathbb G_a^2\rtimes\mathbb G_m$:
$$\mathcal G_{\mathrm{diff}}(A_0)=\left\{\begin{pmatrix}1&\nu&\lambda\\0&\chi&0\\0&1-\chi&1\end{pmatrix}:\chi\in\mathbb G_m,\ \lambda,\nu\in\mathbb G_a\right\}.$$
Conjugation $A_c=T_cA_0T_c^{-1}$ keeps the group isomorphic of dimension $3$ for every $c\in\mathbb C$.

---

## 3. Framework-by-Framework Audit

| Framework | Verdict | Excludes $1/2$? | Exact Obstruction or Missing Input |
|---|---|---|---|
| **Bost algebraic-leaf theorem** | **Fails unconditionally** | No | Already on the quotient $y_2'=-y_2$, $D=\frac{d}{dz}+1$ satisfies $D^p(1)=1\not\equiv 0\pmod p$ at **every prime $p\ge 2$**, directly violating Bost's almost-everywhere vanishing hypothesis |
| **Arakelov heights / slopes** | **Free in archimedean metric** | No | Equipping the trivial bundle $\mathbb Z$ with $\|1\|_\infty=e^{-\rho}$ encodes any real $\rho\in\{0,1/2,\gamma\}$ with identical finite-place data; no common global section couples both |
| **Dwork $F_p$ / overconvergent $F$-isocrystals** | **Locally valid, cross-place independent** | Conditional only | See Proposition 19A.6: $F_p=U(c_p)\operatorname{diag}(1,p)U(-c_p)$ has Smith exponents $(0,1)$ and limiting idempotent $\lim F_p^n=\bigl(\begin{smallmatrix}1&-c_p\\0&0\end{smallmatrix}\bigr)$; absent one global $N\in M_2(\mathbb Q)$, an abstract countermodel realizes both $r=1/2$ rank drop and all-primes full rank |
| **Refined Siegel–Shidlovskii / Exponential motives** | **Disjunction / conditional only** | Conditional only | Beukers (2006) proves $\overline{\mathbb Q}$-linear independence of $1,e^{-\xi},\operatorname{Ein}(\xi)$ at algebraic $\xi\ne 0$, giving only that **$\gamma$ and $\delta=eE_1(1)$ cannot both be algebraic**; non-splitting of $E_\gamma$ does not prove period-torsor genericity without the full exponential period conjecture |

### Proposition 19A.6 (Conditional Cross-Place Comparison & Abstract Independence Countermodel)

For $P(X)=2X-1$, [18A](tensor18.md) proves $\det\mathcal O_1(\widetilde P;F_p)=2(p-1)(2c_p-1)$, yielding Smith exponents $(0,0)$ at odd $p$ and $(0,1)$ at $p=2$, while the real orbit drops rank at $r=1/2$.

1. **Conditional exclusion (strict):** If one common rational matrix $N\in M_2(\mathbb Q)$ has both the archimedean orbit matrix and a finite-place orbit matrix as base changes, their ranks must agree; full rank at a single prime excludes $r=1/2$ (and matching all primes forces $\det N=\pm 2$). Likewise, assuming $c_p=\iota_p(\rho)$ for one $\rho\in\mathbb Q$ and all $p$, combined with $c_p\in p\mathbb Z_p$, forces $\rho\in\bigcap_p p\mathbb Z_p=\{0\}$.
2. **Unconditional independence countermodel:** Taking $N_p=\operatorname{diag}(1,2)$ (for all primes $p$) and $N_{\mathbb R}(r)=\operatorname{diag}(1,2r-1)$ realizes every local Smith exponent simultaneously alongside the real rank drop at $r=1/2$ with zero contradiction.

---

## 4. Strict $1/2$-Litmus Summary & Verification

| Criterion | Uses $\gamma$'s definition/value? | Excludes $r=1/2$? | Extends to all $q\in\mathbb Q$? | Status |
|---|---|---|---|---|
| Rapid decay $u_r(x)=O(\log x)$ | **Yes** ($\iff r=\gamma$) | Only via $\gamma\ne 1/2$ | Equivalent to $\gamma\notin\mathbb Q$ | Restates problem |
| Stirling exponential type $-1+(r-\gamma)$ | **Yes** ($\iff r=\gamma$) | Only via $\gamma\ne 1/2$ | Equivalent to $\gamma\notin\mathbb Q$ | Restates problem |
| $M_0,\operatorname{St}_\pi$, Galois group, $p$-curvature | No | **No** (shear-blind / conjugate) | **No** | Proved ineffective |
| Requiring $A_c\in M_3(\mathbb Q(z))$ in additive ansatz | Implicit ($c=q-\gamma\in\mathbb Q\iff\gamma\in\mathbb Q$) | **Circular** | Circular | Proved circular (19A.2) |
| Local Dwork full rank (unlinked) | No | **No** (abstract countermodel) | **No** | Missing cross-place link |
| Common global $N\in M_2(\mathbb Q)$ + Dwork full rank | No | **Yes** (conditional) | Needs uniformity for all $bX-a$ | Conditional (19A.6) |

All symbolic and numerical checks are archived in [connection19.py](../connection19.py) and [connection19.txt](../connection19.txt) (`python replay.py connection`). The precise missing mathematical object is a global arithmetic extension simultaneously carrying the normalized archimedean class $r$ and the overconvergent Frobenius family $F_p$, paired with a global rank/height comparison uniform across all linear forms $bX-a$.
