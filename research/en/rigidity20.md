> [中文](../rigidity20.md) | English

# 20C: Canonical Rigidification of $C_{0\to\infty}(\gamma)$ and Cross-Place Height Comparison

This paper addresses Round 20 Track 3 (20C), extending [18C](stokes18.md) and [19A](connection19.md) to the core theoretical question: **without relying on arbitrary basis shears, does there exist a canonical global arithmetic invariant—via Fresán–Jossen exponential motives, Bost–Charles arithmetic holonomicity, Arakelov heights, André $E/G$-functions, or overconvergent $F$-isocrystals—capable of excluding the mandatory control set $\{1/2,\ \sqrt2,\ 2^{1/3}\}$?**

**Core verdict: this paper does NOT prove that $\gamma$ is irrational or transcendental.** It establishes three unconditional structural theorems and two sharply isolated conditional bridges:
1. Inside Fresán–Jossen's category $\mathbf M^{\exp}(\mathbb Q)$, $\gamma$ is an intrinsic extension coordinate of the canonical comparison isomorphism rather than an arbitrary gauge parameter, yet the period torsor $T_\gamma=\operatorname{Isom}^\otimes(\omega_{\mathrm{dR}},\omega_B)$ itself excludes no algebraic point;
2. We construct an explicit family of rank-3 $\mathbb Q(z)$-defined irregular differential modules on $\mathbb P^1\setminus\{0,\infty\}$ with rational Frobenius expansions at $0$ and **genuinely non-split Stokes jumps at $\infty$** realizing **all three algebraic controls $\{1/2,\ \sqrt2,\ 2^{1/3}\}$** as exact canonical rapid-decay central connection ratios (specifically using $a=1/2,\ \lambda=1,\ \mu=4$ for $1/2$ to avoid the rationally-split $a=1$ trap);
3. On the Robba ring $\mathcal R_\infty$ at the irregular singularity $z=\infty$ ($w=1/z$), the exponential quotient $y'=-y$ of the fixed Euler connection $A_a$ has generic radius of convergence $R(\rho)=p^{-1/(p-1)}\rho^2\to p^{-1/(p-1)}<1$, hence is **neither solvable nor quasi-unipotent at any prime $p$**, ruling out an overconvergent $F$-isocrystal Frobenius structure on $A_a$ at every prime; we also construct zero-Arakelov-degree Hermitian decoupling models and isolate the exact missing bridges ($BL_*$ and the single-motive Fresán–Jossen period conjecture).

---

## 1. Fresán–Jossen Canonical $\mathbb Q$-Structures and the Period-Torsor Barrier

For a smooth $\mathbb Q$-variety $X$ with potential $f\in\mathbb Q[X]$, twisted de Rham cohomology $H^i_{\mathrm{dR}}(X,f)=\mathbb H^i(X,(\Omega^\bullet_X,d+df))$ and rapid-decay homology $H_i^{\mathrm{rd}}(X(\mathbb C),f;\mathbb Q)$ carry canonical $\mathbb Q$-structures. Fresán–Jossen's Nori category $\mathbf M^{\exp}(\mathbb Q)$ extends these to tensor fiber functors $\omega_{\mathrm{dR}},\omega_B:\mathbf M^{\exp}(\mathbb Q)\to\mathrm{Vec}_{\mathbb Q}$ with comparison pairing $(\omega,\sigma)\mapsto\int_\sigma e^{-f}\omega$.

### Proposition 20C.1 (Intrinsic Comparison Coordinate & Period-Torsor Barrier) [PROVED THEOREM]

For the rank-3 Euler system $Y'=A_0Y$ ($A_0=z^{-1}(E_{31}-E_{32})-E_{22}$), the four solutions $F=(1,e^{-z},\operatorname{Ein}(z))$, $L=(1,0,\log z)$, $R=(0,e^{-z},E_1(z))$, $K=(0,0,1)$ are uniquely pinned by holomorphicity & $F_3(0)=0$ at $0$, normalized logarithmic Frobenius form, rapid decay at $+\infty$, and flatness, giving $F=L+R+\gamma K$ and $C_{0\to\infty}(\gamma)=I+\gamma E_{12}+E_{32}$. The basis shear $\Phi_0\mapsto\Phi_0 U(q-\gamma)$ of [19A](connection19.md) is therefore a symmetry of un-normalized analytic bases only, not of the canonical comparison.

At the motivic level, the rank-2 Euler–Mascheroni motive $M(\gamma)$ sits in a non-split extension $0\to\mathbb Q(1)\to M(\gamma)\to\mathbb Q\to 0$ with exponential motivic Galois group $G_{M(\gamma)}\simeq\mathbb G_m\ltimes\mathbb G_a$ (distinct from the rank-3 differential Picard–Vessiot group $G_{E_\gamma}^{\mathrm{diff}}\simeq\mathbb G_m\ltimes\mathbb G_a^2$) and period torsor
$$T_\gamma=\operatorname{Isom}^\otimes\bigl(\omega_{\mathrm{dR}}|_{\langle M(\gamma)\rangle},\omega_B|_{\langle M(\gamma)\rangle}\bigr)\simeq\left\{\begin{pmatrix}1&X\\0&Y\end{pmatrix}:Y\ne 0\right\}\simeq\mathbb A^1_X\times\mathbb G_{m,Y},$$
with marked comparison point $p_\gamma=(\gamma,2\pi i)\in T_\gamma(\mathbb C)$.
- **Torsor barrier:** the torsor formalism unconditionally proves only $\operatorname{trdeg}_{\mathbb Q}\mathbb Q(\gamma,2\pi i)\le 2$; the points $(1/2,2\pi i),(\sqrt2,2\pi i),(2^{1/3},2\pi i)$ all lie in $T_\gamma(\mathbb C)$, so torsor structure alone excludes no algebraic value.

---

## 2. Explicit Non-Split $\mathbb Q(z)$-Defined Irregular Motives Realizing $\{1/2,\ \sqrt2,\ 2^{1/3}\}$

### Theorem 20C.2 (Canonical Rapid-Decay Realization of All Three Algebraic Controls) [PROVED THEOREM]

For $a,\lambda,\mu\in\mathbb Q_{>0}$ ($\lambda\ne\mu$), consider the $\mathbb Q(z)$-defined rank-3 irregular system on $\mathbb P^1\setminus\{0,\infty\}$:
$$Y'=A_{a;\lambda,\mu}(z)Y,\qquad A_{a;\lambda,\mu}(z)=\begin{pmatrix}a/z-\lambda&0&0\\0&a/z-\mu&0\\1/z&1/z&0\end{pmatrix}\in M_3(\mathbb Q(z)).$$
Set $L_{a,\nu}(z)=\int_0^z t^{a-1}e^{-\nu t}\,dt=z^a\sum_{n\ge 0}\frac{(-\nu)^n z^n}{n!(n+a)}$ and $U_{a,\nu}(z)=\int_z^\infty t^{a-1}e^{-\nu t}\,dt$. Then:

1. **Rational Frobenius basis & canonical central ratios:** $F_\lambda=(z^a e^{-\lambda z},0,L_{a,\lambda})$, $F_\mu=(0,z^a e^{-\mu z},L_{a,\mu})$, $K=(0,0,1)$ have rational Frobenius series at $0$, while rapid-decay solutions $R_\nu$ at $+\infty$ satisfy $F_\nu=R_\nu+c_{a,\nu}K$ with $c_{a,\nu}=\Gamma(a)\nu^{-a}$, yielding canonical connection ratios $c_{a,\lambda}/c_{a,\mu}=(\mu/\lambda)^a$ and $c_{a,\mu}/c_{a,\lambda}=(\lambda/\mu)^a$.
2. **Genuine non-splitting & exact split locus $a\in\mathbb Z_{>0}$:** a rank-2 subblock splits rationally iff $\int z^{a-1}e^{-\nu z}\,dz$ is elementary (equivalently $r_\nu'+(a/z-\nu)r_\nu=-1/z$ admits a rational solution); the recursion $c_j=\frac{a-j}{\nu}c_{j-1}$ terminates **if and only if $a\in\mathbb Z_{>0}$** (giving $\Gamma(a)\nu^{-a}\in\mathbb Q$ and trivial Stokes jump, e.g. at $a=1$). Conversely, for every $a\in\mathbb Q_{>0}\setminus\mathbb Z_{>0}$, both subblocks are **genuinely non-split with nontrivial unipotent Stokes matrices at $\infty$**.
3. **Realizing all three algebraic controls:**
   - **$1/2$:** $a=\frac12,\ \lambda=1,\ \mu=4\implies c_{1/2,4}/c_{1/2,1}=4^{-1/2}=\frac12$ (non-split!);
   - **$\sqrt2$:** $a=\frac12,\ \lambda=1,\ \mu=2\implies c_{1/2,1}/c_{1/2,2}=2^{1/2}=\sqrt2$;
   - **$2^{1/3}$:** $a=\frac13,\ \lambda=1,\ \mu=2\implies c_{1/3,1}/c_{1/3,2}=2^{1/3}$. To obtain a full $\mathbb Q$-Betti object, form the induced rank-6 direct sum $M_{1/3}\oplus M_{2/3}$ (exponents $\{\frac13,\frac13,0\}\oplus\{\frac23,\frac23,0\}$), corresponding via $t=u^3$ to relative cohomology of $(\mathbb A^1_u,\nu u^3)$ ($\dim H^1_{\mathrm{dR}}(\mathbb A^1_u,e^{-\nu u^3})=2$, rank $3$ relative to $\{0\}$), preserving the real eigencomponent ratio $2^{1/3}$.
   * **Rational basis-scaling caveat:** independently rescaling the two Frobenius solutions by $\alpha,\beta\in\mathbb Q^\times$ multiplies the ratio by $\alpha/\beta\in\mathbb Q^\times$. Hence for $\sqrt2$ and $2^{1/3}$ the algebraic irrational coset $(\mu/\lambda)^a\mathbb Q^\times$ is completely invariant under all $\mathbb Q$-basis changes; for $1/2$, the coset is $\mathbb Q^\times$ itself, with the exact value $1/2$ pinned by the canonical monic normalization $y_1,y_2=z^a(1+O(z))$ matching the bottom row $(1/z,1/z,0)$ and geometric form $d\,du$.
4. **Structural contrast with $E_\gamma$:** because $\mu/\lambda\in\mathbb Q_{>0}$ forces $e^{-\mu z}=(e^{-\lambda z})^{\mu/\lambda}$, the torus of $A_{a;\lambda,\mu}$ is 1-dimensional ($\mathbb G_m$, NOT $\mathbb G_m^2$), giving Picard–Vessiot identity component $\mathbb G_a^2\rtimes\mathbb G_m$ with translation weights $(1,\mu/\lambda)$ and finite Kummer component $\boldsymbol\mu_d$ (dimension $3$, vs. Fresán–Jossen's 2-dimensional motivic Galois group $\mathbb G_m\ltimes\mathbb G_a$ of $M(\gamma)$). At $0$, $E_\gamma$ arises from a weight-zero unipotent logarithmic extension, whereas the Kummer systems have finite local monodromy $\boldsymbol\mu_d$ and algebraic ratios from geometric scaling $t\mapsto(\mu/\lambda)t$. Thus "$\mathbb Q(z)$-irregular module + rational Frobenius + non-split Stokes" cannot exclude algebraic connection ratios.

---

## 3. Cross-Place Arithmetic Audit: Robba-Ring Obstruction, Arakelov Decoupling, and Bridge Lemma $BL_*$

### Theorem 20C.3 (Non-Nilpotent $p$-Curvature & Robba-Ring Non-Solvability of $A_a$) [PROVED THEOREM]

For the origin-normalized family $A_a=z^{-1}(E_{31}-E_{32})-E_{22}+aE_{32}$ ($a=r-\gamma$, algebraic iff $\gamma\in\overline{\mathbb Q}$):

1. **Non-nilpotent $p$-curvature (Jordan type $J_2(0)\oplus J_1(1)$) & failure of Bost / Bost–Charles (for the Euler family $A_a=A_0+aE_{32}$):** for $a\in\mathbb Q$ and every prime $p\nmid\operatorname{den}(a)$, modulo $p$, $D=d/dz-A_a$ has
   $$\psi_p(A_a)=\begin{pmatrix}0&0&0\\0&1&0\\z^{-p}&-a+\sum_{k=0}^{p-1}(-1)^k k!\,z^{-k-1}&0\end{pmatrix},$$
   of Jordan type $J_2(0)\oplus J_1(1)$, satisfying $\psi_p^3=\psi_p^2\ne 0$ (where $\psi_p^2$ is the nonzero idempotent with image $\langle e_2+\psi_{32}e_3\rangle$ and kernel $\langle e_1,e_3\rangle$, while $\psi_p e_1=z^{-p}e_3\ne 0,\ \psi_p^2 e_1=0$; note the Kummer family $A_{a;\lambda,\mu}$ has diagonal $(\lambda,\mu,0)\bmod p$, also non-nilpotent at all good primes). Bost's algebraic-leaf criterion and $G$-operator theory fail immediately; Bost–Charles arithmetic holonomicity (arXiv:2206.14242, Thm. 8.3.4) also fails its $\mathbb Z[[T]]$ integrality input due to the factorial denominators of $F_a(z)=\sum_{n\ge 1}(-1)^{n+1}(a+\frac1n)\frac{z^n}{n!}$.
2. **Robba-ring non-solvability & direct rank-1 Frobenius obstruction at $z=\infty$:** on the **Robba ring $\mathcal R_\infty$ at $z=\infty$** ($w=1/z$, annulus $1-\varepsilon<|w|_p<1$), $y'=-y$ becomes $\frac{dy}{dw}=w^{-2}y$:
   - *Direct rank-1 proof:* any Frobenius structure requires $h\in\mathcal R_\infty^\times$ with $h'/h=\sigma(f)\sigma'-f$, i.e. $h=\exp(w^{-1}-w^{-p})=\exp(z-z^p)$ (or its $p^f$-analogue), which diverges on EVERY annulus $1-\varepsilon<|w|_p<1$ at every prime $p$;
   - *Radius & Kedlaya:* the exact convergence radius of $e^{-1/w}$ at $|w|_p=\rho$ is $R(\rho)=p^{-1/(p-1)}\rho^2\to p^{-1/(p-1)}<1$ ($\rho\to 1^-$), failing boundary solvability and quasi-unipotence. By Dwork's trick and Kedlaya's $p$-adic local monodromy theorem (*p-adic Differential Equations*, Thms. 17.2.1 & 18.1.8), **the fixed connection $A_a$ admits NO overconvergent $F$-isocrystal Frobenius structure at ANY prime $p$** (nor a Frobenius-compatible Berthelot–Caro arithmetic $D$-module).
   - **Contrast with Dwork's $L_\pi$:** Dwork's overconvergent exponential module uses the *different* connection $y'=-\pi y$ ($\pi^{p-1}=-p$), whose Frobenius intertwiner $\theta_\pi(z)=\exp(\pi(z-z^p))$ overconverges on $|z|_p<p^{(p-1)/p^2}>1$ (around the closed unit disk at $0$); changing $y'=-y$ to $y'=-\pi y$ alters the archimedean system as well.
3. **André $E/G$-functions & $p$-adic constant decoupling:** $F_a$ is an $E$-function iff $a\in\overline{\mathbb Q}$ (with Fuchsian $G$-companion $G_a(z)=\frac{az}{1+z}+\log(1+z)$); Beukers' refined Siegel–Shidlovskii theorem gives $\overline{\mathbb Q}$-linear independence of $1,e^{-1},F_a(1)$, which at $a=0$ yields only the known disjunction that $\gamma$ and $\delta=eE_1(1)$ cannot both be algebraic. Even granting abstract Frobenius matrices $F_p=U(c_p)\operatorname{diag}(1,p)U(-c_p)=\begin{pmatrix}1&(p-1)c_p\\0&p\end{pmatrix}$, their trace, determinant, characteristic polynomial $(X-1)(X-p)$, and Newton slopes are blind to $c_p$, and Kurepa's $\xi_p=\sum k!\in\mathbb Z_p$ and Morita/Diamond $p$-adic Euler constants remain decoupled from archimedean $\gamma$.

### Theorem 20C.4 (Zero-Arakelov-Degree Decoupling & Sharp Conditional Bridges) [PROVED / CONDITIONAL]

1. **Zero-Arakelov-degree Hermitian decoupling [PROVED THEOREM]:** for every real $r\in\{\gamma,\frac12,\sqrt2,2^{1/3}\}$, $H_r:=C(r)^{\mathsf T}C(r)$ is positive definite with $\det C(r)=\det H_r=1$; paired with standard $\mathbb Z_p^3$ norms and $c_p=0$ on the sheared fixed-$A_0$ bundle, it yields a legitimate adelic vector bundle of Arakelov degree $0$, completely blind to $r$.
2. **Two elementary global arithmetic facts [PROVED THEOREM]:** for $r\in\overline{\mathbb Q}$:
   - *Local rationality (Chebotarev):* $\iota_p(r)\in\mathbb Q_p$ for a.e. $p\implies r\in\mathbb Q$ (excludes $\sqrt2,2^{1/3}$; permits $1/2$).
   - *Norm obstruction:* $v_p(\iota_p(r))>0$ for a.e. $p\implies r=0$ (since for integer $D>0$ with $\beta=Dr$ an algebraic integer, $p\nmid D$ forces $p\mid N_{\mathbb Q(\beta)/\mathbb Q}(\beta)$).
3. **Two sharply isolated conditional bridges [CONDITIONAL THEOREM]:**
   - **Bridge A (Fresán–Jossen single-motive period conjecture):** $\operatorname{trdeg}_{\mathbb Q}\mathbb Q(\gamma,2\pi i)=2$ directly implies $\gamma\notin\overline{\mathbb Q}$ (since $\operatorname{trdeg}\mathbb Q(2\pi i)=1$ by Hermite–Lindemann), hence excludes $1/2,\sqrt2,2^{1/3}$ (with $\gamma\ne 1/2$ already unconditional via $\gamma>1/2$).
   - **Bridge B (Normalized global extension lemma $BL_*$):** explicitly requires three clauses: (a) a normalized global extension class $\rho$ (constructed independently of $\gamma$) whose archimedean component is $\gamma$; (b) **relation lifting:** if $\gamma=\alpha\in\overline{\mathbb Q}$, then $c_p=\iota_p(\alpha)$ for a.e. $p$; and (c) **$v_p(c_p)>0$ for a.e. $p$** (strictly stronger than $c_p\in\mathbb Z_p$, which $1/2,\sqrt2,2^{1/3}$ all satisfy). The norm obstruction then forces $\alpha=0$, contradicting $\gamma>1/2>0$, hence $\gamma\notin\overline{\mathbb Q}$.

---

## 4. Mandatory Four-Target Control Test $\{\gamma,\ 1/2,\ \sqrt2,\ 2^{1/3}\}$

| Criterion | Layer | $\gamma$ | $1/2$ | $\sqrt2$ | $2^{1/3}$ | Verdict |
|---|---|---|---|---|---|---|
| Non-nilpotent $\psi_p$, $\mathcal R_\infty$ non-solvability, Kurepa $\xi_p$ | Finite place | Same obstruction | Same | Same | Same | Zero discriminating power |
| $\mathbb Q(z)$-irregular module + rational Frobenius + non-split Stokes | Analytic + algebraic ODE | Realized ($E_\gamma$) | Realized ($a=\frac12,\mu=4$) | Realized ($a=\frac12,\mu=2$) | Realized ($a=\frac13,\mu=2$) | **All 4 pass**; rules out criterion |
| Zero-Arakelov-degree $H_r=C(r)^{\mathsf T}C(r)$ & torsor point $(r,2\pi i)$ | Decoupled adelic / torsor | Permitted | Permitted | Permitted | Permitted | Completely blind |
| Refined Siegel–Shidlovskii ($1,e^{-1},F_a(1)$ linearly independent) | **Global arithmetic** | Only $\gamma,\delta$ not both alg. | Consistent ($\delta$ transc.) | Consistent | Consistent | Excludes none |
| Conditional: $c_p=\iota_p(r)\in\mathbb Q_p$ (a.e. $p$) | **Global (conditional)** | Alg. $\Rightarrow$ rational | Permitted | **Excluded** | **Excluded** | Excludes alg. irrationals, not $1/2$ |
| Conditional: $BL_*$ ($v_p(c_p)>0$) or Fresán–Jossen $\operatorname{trdeg}=2$ | **Global (conditional)** | **$\gamma\notin\overline{\mathbb Q}$** | **Excluded** | **Excluded** | **Excluded** | Sharpest missing global bridge |

---

## 5. Status Classification and Strategic Verdict

- **[PROVED THEOREM]** Proposition 20C.1 (canonical comparison & torsor barrier), Theorem 20C.2 (non-split $\mathbb Q(z)$-motives for $\{1/2,\sqrt2,2^{1/3}\}$ avoiding the $a=1$ split trap), Theorem 20C.3 (non-nilpotent $\psi_p^3=\psi_p^2\ne 0$ & $\mathcal R_\infty$ non-solvability), Theorem 20C.4 parts 1–2 (zero-Arakelov-degree decoupling, Chebotarev local rationality, and norm obstruction).
- **[CONDITIONAL THEOREM]** Either Fresán–Jossen's single-motive conjecture $\operatorname{trdeg}_{\mathbb Q}\mathbb Q(\gamma,2\pi i)=2$ OR the normalized cross-place lemma $BL_*$ excludes $\{1/2,\sqrt2,2^{1/3}\}$ and proves $\gamma\notin\overline{\mathbb Q}$.
- **[OPEN / CONJECTURE]** Constructing a normalized global arithmetic comparison bypassing $\mathcal R_\infty$ non-solvability, and proving either $\operatorname{trdeg}_{\mathbb Q}\mathbb Q(\gamma,2\pi i)=2$ or $BL_*$.

In the 20-Round Route Elimination Conference [20T](triage20.md), purely local/decoupled invariants belong in **Group 1 (Eliminated)**, whereas **exponential-motive period torsors & canonical cross-place comparison** sit in **Group 2 (Valuable / Single Missing Key Lemma)**.

Verification script: [bridge20.py](../bridge20.py) (42-digit verification of all three non-split $\mathbb Q(z)$-motives, $a=1$ splitting check, symbolic $\psi_p^3=\psi_p^2\ne 0$, and positive-definite $\det H_r=1$).
