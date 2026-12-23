# m6 report — p-adic Γ/Volkenborn jets, local gauge normal form, and the 2-adic Kummer obstruction

Status: no proof of irrationality of γ is claimed. This report separates proved local statements from conditional global statements and identifies the remaining circularities.

## (a) Rigorously proved statements

### 1. First and second parameter jets of the Volkenborn family

Put $u_p=1-p^{-1}$ (and $u_\infty=1$), let
\[
H_p(s,x)=\int_{\mathbb Z_p}\mathbf 1_{x+t\in\mathbb Z_p^\times}\exp_p(s\log_p(x+t))\,dt,\qquad
H_\infty(s,x)=-s\zeta(1-s,x),
\]
and write
\[
D_v(x)=\partial_s H_v(0,x),\qquad E_v(x)=\tfrac12\,\partial_s^2H_v(0,x).
\]
The identities in `gamma09.zip:jets09.md`, expanded to order $s^2$, give for $p\nmid d$
\[
\sum_{j=0}^{d-1}D_p\!\left(\frac{x+j}{d}\right)=dD_p(x)-d u_p\log_p d,
\]
\[
\sum_{j=0}^{d-1}E_p\!\left(\frac{x+j}{d}\right)
 =dE_p(x)-d\log_p d\,D_p(x)+\frac d2u_p(\log_p d)^2,
\]
and, for $x\in\mathbb Z_p^\times$,
\[
D_p(x+1)-D_p(x)=\frac1x,\qquad
E_p(x+1)-E_p(x)=\frac{\log_p x}{x};
\]
both differences are $0$ when $x\in p\mathbb Z_p$. The real formulas are the same with $u_\infty=1$ and usual $\log$. Moreover $D_p(1)=\Gamma_p'(0)$ and $B_p=-p\Gamma_p'(0)$ as recalled in `local06.md`.

### 2. Exact 2-adic size of the Morita constant and elimination of the second jet

From `local06.md` and `audit09.md`, $B_p\in p\mathbb Z_p$ for every $p$, and at $p=2$ more precisely
\[
B_2\equiv 2\pmod 4,\qquad D_2(1)=-\frac{B_2}{2}\in\mathbb Z_2^\times .
\]
(A direct check uses the limit $C_2(-1/2)=\lim_h(1-\prod_{1\le j<2^h,\ j\ {\rm odd}}j)/2^h$; the $h=3$ term is $(1-105)/8=-13\equiv1\pmod2$, and the lifting congruence $U_{h+1}\equiv U_h^2\pmod{2^{h+2}}$ from `local06.md` keeps the parity.)

Let $J=\begin{pmatrix}0&1&0\\0&0&1\\0&0&0\end{pmatrix}$ be the $3\times3$ Jordan block and
\[
M_p(x)=u_pI+D_p(x)J+E_p(x)J^2
\]
the second-jet matrix. For $\lambda\in\mathbb Q_2^\times$, $\mu\in\mathbb Q_2$, put
\[
g=\begin{pmatrix}\lambda^2&\mu&0\\0&\lambda&0\\0&0&1\end{pmatrix}.
\]
One checks directly that $gJg^{-1}=\lambda J+\mu J^2$, hence
\[
gM_p(x)g^{-1}=u_pI+\lambda D_p(x)J+
 \bigl(\mu D_p(x)+\lambda^2E_p(x)\bigr)J^2. \tag{1}
\]
The matrix $g$ is upper triangular, so this is even a flag-preserving change of basis. At $p=2,x=1$, $D_2(1)\ne0$; taking $\lambda=1$ and $\mu=-E_2(1)/D_2(1)$ kills the $J^2$ coefficient. (Taking $\lambda=D_2(1)^{-1}$ also normalizes the $J$ coefficient to $1$.) Thus the 2-adic second-jet fiber has **no invariant beyond $u_2$ and the nonzero class of $D_2$ up to a scalar**. In particular, $E_2(1)$ cannot by itself encode a new arithmetic obstruction. Over $\mathbb R$ the same argument applies because $D_\infty(1)=-\gamma\ne0$ since $\gamma>0$; over $\mathbb Q_p$ for odd $p$ it applies whenever $D_p(1)\ne0$ (not proved here).

This is a fiberwise gauge statement. It does not say that one $x$-independent $g$ preserves the translation/distribution equations of part 1; that extra family structure was not tested. Independently, if two families have the same $u$ and $D$, their difference is $s^2c(x)$; the translation equation forces $c(x+1)=c(x)$ and the distribution equation forces $c$ to be $d$-multiplicatively invariant, so in the finite-place case density makes $c$ a single arbitrary constant. Thus part 1 determines $D$ but leaves $E$ subject to an additive constant even before the gauge (1).

### 3. The 2-adic Kummer logarithm range

For the usual Iwasawa $2$-adic logarithm (normalized by $\log_2 2=0$ and killing torsion),
\[
\mathbb Q_2^\times=2^{\mathbb Z}\times\{\pm1\}\times(1+4\mathbb Z_2),
\qquad
\log_2(\mathbb Q_2^\times)=4\mathbb Z_2,
\]
because $\log_2$ maps $1+4\mathbb Z_2$ isomorphically onto $4\mathbb Z_2$ while killing $2$ and $\pm1$. Therefore
\[
B_2\in 2+4\mathbb Z_2\quad\Longrightarrow\quad B_2\notin\log_2(\mathbb Q_2^\times). \tag{2}
\]
Consequently, a rank-2 Kummer comparison matrix over $\mathbb Q_2$ whose off-diagonal entry is $\log_2(a)$ (or $c\log_2(a)$ with $c\in\mathbb Z_2$, in particular a unit scalar) cannot equal the Morita matrix with off-diagonal $B_2$. Roots of unity have zero $2$-adic logarithm and cannot produce a nonzero $B_2$ at all.

### 4. No literal rational matrix reducing to all $F_p$

If some $B\in\mathbb Q$ satisfied $B=B_p$ in $\mathbb Q_p$ for every $p$, then $v_p(B)=v_p(B_p)\ge1$ for every $p$. But a nonzero rational has $v_p(B)=0$ for almost all $p$; hence $B=0$, contradicting $B_2\ne0$. Thus the family $F_p=\begin{pmatrix}1&B_p\\0&p\end{pmatrix}$ is not the family of reductions of one constant rational upper-triangular matrix. The diagonal $p$ already varies in the cyclotomic character, and $B_p$ is genuinely local. Likewise, for the rank-2 matrix $M_p(B_p)=\begin{pmatrix}1&B_p\\0&p\end{pmatrix}$, $\operatorname{diag}(a,1)M_p(B_p)\operatorname{diag}(a,1)^{-1}=M_p(aB_p)$ for every $a\in\mathbb Q_p^\times$. Hence traces, determinants, exterior and tensor-character invariants of a matrix with no distinguished vector/covector are independent of $B_p$; extracting $B_p$ requires external basis/cycle data (the same torus obstruction as in `coordinator_shears_tensors.md`, now with the local proof of $B_2\ne0$).

## (b) Conditional global statements

1. **ATG period-orbit condition.** I checked the current source `Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex`. Its “Systems and compatible maps” paragraph defines a compatibly presented system as a subquotient of a finite sum of tensor products of Tate objects and cohomology of smooth quasi-projective varieties/pairs, with a presentation in rational Betti, algebraic de Rham and arithmetic $\mathbb Q_2$ realizations, and requires defining subobjects to correspond under comparison. Theorem `thm:period-orbit` assumes such a system $U$ at a number-field point, writes $G$ for the identity component of the dyadic geometric monodromy in the Betti marking, and concludes that every polynomial over $\overline{\mathbb Q}$ vanishing at $c_U^{-1}$ vanishes on $G(\mathbb C)c_U^{-1}$.

   Therefore, **if** the Euler–Mascheroni exponential motive (or a finite tensor/subquotient with period containing $\gamma$) were separately equipped with such a presentation, **and if** its dyadic geometric monodromy were proved to contain the shear $t\mapsto I+tN$, then a rational relation $\gamma-r=0$ would propagate along the orbit to $\gamma-r+2\pi i\,t=0$ for all $t$, a contradiction. These are two genuine extra hypotheses, neither supplied by Fresán–Jossen's exponential-motive construction nor by the preprint. In particular, the trdeg bound alone would be weaker because $2\pi i$ already contributes one transcendence degree.

2. **Kummer scalar freedom.** If the off-diagonal coefficient in a global Kummer comparison is allowed to be an arbitrary $c\in\mathbb Q^\times$, not an integral/unit scalar, then (2) alone does not rule it out: to have $v_2(c\log_2 a)=1$ one needs $v_2(c)\le-1$ (an even denominator in $c$). In that case a global comparison would additionally have to satisfy at every odd prime
   \[
   c\log_p(a)\equiv B_p\pmod{p^{?}}
   \]
   (at first order modulo $p^2$, a relation between Fermat quotients of $a$ and the Wilson quotient). No such global $a,c$ is known or proved impossible; this is the exact remaining Kummer congruence problem, not a completed contradiction.

## (c) Gaps, failed and circular attempts

* **Second jet.** Formula (1) shows that the third diagonal/Jordan coefficient is pure shear at the $p=2$ fiber. Any claimed scalar invariant extracted from $E_2(1)$ without fixing a splitting/flag/vector is therefore a basis artifact. The distribution/translation covariance of the whole family could still yield invariants, but none has been constructed here.
* **Kummer at $p=2$.** With unit/integral normalization, (2) is a real obstruction. Treating $B_2/\log_2(a)$ as a rational scalar for some chosen $a$ would be circular or an unproved rationality assertion.
* **Global $\gamma$–$B_p$ identification.** Assuming $\gamma=B_p/(p-1)$ in one common field, or that all $B_p$ are reductions of one rational, fails for the valuation reason in (a)4. Any statement that “$\gamma$ is rational forces all local matrices to split” must first construct the common rational/arithmetic object carrying those reductions.
* **Period-orbit circularity.** Complex analytic monodromy of the exponential integral, non-splitness of the exponential motive, characteristic-$p$ scale curvature, and the dyadic Galois image are four different groups. The source theorem needs the dyadic image; assuming it already contains the shear is already essentially the desired comparison.
* **Source availability.** The symposium source URL was fetched successfully; the Fresán–Jossen construction was used only as quoted in the repository context, not re-verified from its full PDF in this run.

## (d) Concrete next constructions

1. Keep the **family over $x$** rather than the single $x=1$ fiber: the inhomogeneous terms $D_p(x+1)-D_p(x)=1/x$ and $E_p(x+1)-E_p(x)=\log_p x/x$ break $x$-dependent conjugation (1). Search for a covariant combination of $D_p,E_p$ and $\log_p x$ that is invariant under flag-preserving changes and test whether it produces a legitimate global map.
2. Test the global Kummer congruence $c\log_p(a)\leftrightarrow B_p$ numerically at a finite set of odd primes with small rational $a,c$, while remembering that a match at finitely many primes proves nothing globally.
3. To use `thm:period-orbit`, one must independently realize the gamma period inside the ordinary cohomological category of its “Systems and compatible maps” paragraph and prove nonvanishing of the dyadic unipotent image. No such realization is supplied by the local Volkenborn or second-jet models.
