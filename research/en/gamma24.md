> [中文](../gamma24.md) | English

# Round 24 — Monodromy Propagation & Missing Exponential Periods

**No irrationality proof.** The user proposed the incomplete Gamma reduction and opposite-loop encoding. Both identities hold. A is independent. B uses A and [21A](gamma21.md), [22A](gamma22.md). C reviews [Round 23](gamma23.md), whose one-point test feeds D. The priority split 35/25/15/15/10 was a plan, not a billing measurement.

## 24A. Opposite loops (proved)

Put $y=1+t$, $\ell=\log y$ real at the origin. Solve $(1-D)g=B$, $g(0)=0$. Let $c_k=\lim_{x\to\infty}e^{-x}g_k(x)$ after $k$ counterclockwise turns about $-1$, with negative integers denoting clockwise turns. In $y$ go from 1 to $\epsilon$, wind around zero and exit along the positive ray. The arc costs $O_k(\epsilon(1+|\log\epsilon|^2))$. For $B_r=\ell^2+2r\ell$, $f(u)=u^2+2ru$,
$$
c_k-c_0=-e\int_0^\infty e^{-y}[f(\log y+2\pi ik)-f(\log y)]dy
=4\pi^2 e k^2+4\pi i e k(\gamma-r)
$$
by $\Gamma'(1)=-\gamma$. Thus
$$
c_1-c_{-1}=8\pi i e(\gamma-r),\qquad c_1+c_{-1}-2c_0=8\pi^2e.
$$
For real $r$ the real parts always agree. Full equality encodes the target. Even then $c_{\pm1}=c_0+4\pi^2e$.

**Parameter check.** For $y^q$, $c_k(q)-c_0(q)=-e(e^{2\pi ikq}-1)\Gamma(1+q)$. On $|q|\le1/2$ derivatives through order two are dominated by a constant times $e^{-y}(y^{-1/2}+y^{1/2})(1+|\log y|^2)$ and the arc vanishes uniformly. The first two derivatives of the opposite difference are $-4\pi i e$ and $8\pi i e\gamma$ at zero. Also $S(q)-J(q)=e\Gamma(1+q)$ gives $\gamma=(J'(0)-S'(0))/e$. Compare the branch jump in [DLMF 5.9](https://dlmf.nist.gov/5.9#E2), whose Hankel formula represents reciprocal Gamma with a different normalization. No priority claim.

## 24B. Arithmetic of logarithmic kernels (proved)

The coefficient $[t^n]\ell^2=2(-1)^nH_{n-1}/n$ for $n\ge1$. After fixed clearing, common denominators through $n$ divide $L_n^2$ with $L_n=\operatorname{lcm}(1,\ldots,n)$, also for
$$
B=P(y)\ell^2+Q(y)\ell+R(y),\qquad P,Q,R\in\mathbb Q[y].
$$
Write $S_p(B)=\sum n![t^n]B$. Clear fixed denominators in $B-a$ for rational $a$, obtaining coefficients $b_n$. Write $S_p=\sum n!b_n$, $A_n=\sum_{j<n}j!b_j$. For $j\ge n\ge1$,
$$
v_p(j!)-2\lfloor\log_p j\rfloor\ge v_p(n!)-2\lfloor\log_p n\rfloor-1
$$
since at powers $p^k$ the increment is $k-2$, negative only for $k=1$. This gives convergence. Moreover $n!b_n$ is integral since exponential generating coefficients of the logarithm are integral and products use binomial convolution. Thus $-A_n/n!$ is integral for $p>n$. When $S_p=0$ and $p\le n$, its valuation is at least $-3\lfloor\log_p n\rfloor$ by the tail bound. The zero-initial primitive therefore has common denominators through $N$ dividing
$$
L_N^3\prod_{S_p\ne0}p^{v_p(N!)}.
$$
Summability of the exceptional weights gives exponential growth. Analyticity and D-finiteness now make the primitive a G-function. Adding $S_pe^t$ gives coefficient valuations at least $-O_p(\log n)$ at each fixed prime by the tail bound. The minimal operator comparison of 22A forces every $S_p=0$. This direction starts from arithmetic information.

**Normal form.** There is a unique remainder
$$
B=(1-D)h+A\ell^2+C\ell,\qquad
A=\sum_j j!P_j,\quad C=\sum_j j!(Q_j+2H_jP_j)
$$
where subscripts denote coefficients of $y^j$, $H_0=0$, and $h$ is polynomial in $y,\ell$ with rational coefficients and logarithmic terms divisible by $y$. For $j\ge1$ reduce $y^j\ell^s$ to $j y^{j-1}\ell^s+s y^{j-1}\ell^{s-1}$ modulo exact terms. Remove pure polynomials by a finite sum of derivatives. Induction gives both coefficients and the leading degree gives uniqueness. The exact term has primitive $h-h(0)e^t$ with all branch coefficients $-h(0)$ and all local values $h(0)$ by telescoping with vanishing factorial tails. Consequently
$$
c_k-c_0=4\pi^2 eAk^2+2\pi i e(2A\gamma-C)k.
$$

**Classification.** There exists a rational $a$ with $\sum_{S_p(B)\ne a}\log p/(p-1)<\infty$ iff $A=C=0$. Indeed the denominator argument makes the primitive of $B-a$ a G-function, so all branches have moderate growth and the winding polynomial is constant. Conversely choose $a=h(0)$. In particular for every rational $r,a$,
$$
\sum_{p:S_p(B_r)\ne a}\frac{\log p}{p-1}=\infty.
$$

**Logical strength.** On this entire rational polynomial family, the assertion that opposite equality implies a common rational local value up to summable exceptions is equivalent to irrationality of $\gamma$. Irrationality forces $A=C=0$ from $2A\gamma=C$. Conversely $B_r$ violates the assertion if $\gamma=r$ is rational. Demanding the common value be zero fails already for the constant kernel 1.

## 24B supplement. A transcendental initial value (obstruction)

Put $H=(g_1-g_{-1})/(8\pi i)$ (Round 25 erratum: originally printed $4\pi i$, whereas $B_r^{(+)}-B_r^{(-)}=8\pi i(\ell+r)$; with $8\pi i$ all downstream identities below hold consistently) after return to the base point. Direct integration gives
$$
(1-D)H=\ell+r,\qquad H=-e^y\int_0^y e^{-v}(\log v+r)dv,\qquad
H(0)=e\,\mathrm{Ein}(1)-r(e-1),
$$
where $\mathrm{Ein}(x)=\int_0^x(1-e^{-v})dv/v$. By the algebraic independence of $\mathcal E(-1)=-\mathrm{Ein}(1)$ and $e^{-1}$ in [Rivoal](https://rivoal.perso.math.cnrs.fr/articles/gammater.pdf), $H(0)$ is transcendental for algebraic $r$. Subtracting $H(0)e^t$ to enforce zero initial value changes the exponential coefficient. Also $H(0)=r+\delta$ is precisely $\gamma=r$ for $\delta=\int_0^\infty e^{-t}dt/(1+t)$. Transcendence of the initial value presents no contradiction. It excludes direct use of this branch difference as a rational Taylor primitive.

**What the local equation selects.** Write $U_p=\sum_{j\ge0}(-1)^j j!$. For rational $r$, the unique local initial value giving at most logarithmic denominator losses in the Taylor solution of $(1-D)H_p=\ell+r$ is $H_p(0)=r+U_p$. Indeed the factorial series of $\ell$ is $U_p$ by reindexing. The tail bound above gives sufficiency, and changing the initial value adds a nonzero multiple of $e^t$. Thus both real and local distinguished initial values are explicit. They live in different fields and no equality between them is automatic. In particular [22B](gamma22.md) excludes a common rational shift up to summable exceptions. Directly for the original kernel,
$$
S_p(B_r)=2\sum_{j\ge0}(-1)^j j!(r-H_j).
$$

## 24C. Review of 23B–C (retained)

Regular singularity of the minimal operator of the original kernel gives moderate growth on fixed exterior sectors. Continue each right exterior branch back to the positive ray. Its assumed zero exponential coefficient yields the horizontal tail integral without entering the disk. Use constant-radius arcs with decreasing real part on the left. Radial integration at finite punctures in sectors of finite opening preserves moderate growth. The Wronskian determinants have the same scalar monodromy. A common local power on each punctured disk removes it. Bounds on a sector covering one full turn then give polynomial bounds on the disk, so the twisted determinants are meromorphic and their ratios rational on the sphere. Rational linear descent and 21A finish the argument. The logarithmic kernel requires the separate denominator argument above.

## 24D. Incomplete Gamma reduction (proved equivalence)

For rational $m>0$, rational nonintegral $q>-1$, assume $W=(1+mt)^q$ has integral Taylor coefficients. Put $b=-1/m$, $P(b+v)=\sum p_jv^j$. By the reduction in Round 23,
$$
S_\infty(WP)=A L_{q,m}+R,\quad A=\sum_jp_j(q+1)_j,\quad
L_{q,m}=e^{1/m}m^q\Gamma(q+1,1/m)
$$
with rational initial value $R$. If $L_{q,m}$ is irrational a real zero forces $A=R=0$, giving local vanishing. Conversely if $L_{q,m}=\lambda$ is rational, take
$$
P(t)=1-m\lambda((t-b)-(q+1)).
$$
Since $S_\infty((t-b)W)=(q+1)L_{q,m}-b=(q+1)\lambda+1/m$, we have $S_\infty(W((t-b)-(q+1)))=1/m$, so the minus sign yields a real zero $S_\infty(WP)=0$ with $A=1$ (Round 25 erratum: originally printed $+m\lambda$, which yields $2\lambda$). Now $S_\infty-J=e^{-b}m^q\Gamma(q+1)$ forces $J\ne0$, excluding universal local vanishing by 23B–C. Fixed clearing preserves zeros. Thus reverse transfer throughout the family is equivalent to irrationality of this special value. When $m=1$ the nonintegral parameter does not give an integral kernel. The parameter differentiation above is independent.

**Literature boundary.** In [Rivoal, Theorems 1(i), 2(i) and Proposition 1](https://rivoal.perso.math.cnrs.fr/articles/gammater.pdf) take $\alpha=q+1,z=1/m$. Then $L=z\mathcal G_\alpha(z)$. The joint approximation bound includes $\Gamma(\alpha)/z^\alpha$ and $\mathcal G_\alpha(z)$. The transcendence degree bound also includes $e^z$. Algebraicity of $L$ would force independence of the other two, without contradiction. Likewise Theorem 2(ii) at 1 permits algebraic $\gamma$ with independent $e,\delta$.

## 24E. Controls and open problem

At $r=1/2,\sqrt2,\sqrt[3]2$ the normalized opposite difference has signs positive, negative, negative. It vanishes for $r=\gamma$. All four have the same second difference. Substituting a test parameter does not replace the target by another constant. No independent argument forces the even part to vanish when the odd part does.

## Review and checks

Six Open Math OS groups and two follow-ups completed. DeepSeek and Kimi independently recovered the sign and constant. The arithmetic reviewers requested a denominator proof and challenged the equivalence. Section B supplies the tail estimate and uses the rational counterexample under the assumption of rationality, without identifying the common value with Euler’s constant. C uses vanishing on all branches as a hypothesis derived from the finite tests. D gives the missing affine witness. The independent search supplied no proof. These responses have not been independently re-reviewed. [Checks](../check24.py) and [output](../check24.txt) cover exact coefficients, normal forms, numerical unit-circle continuation and incomplete Gamma moments. Finite tests do not prove irrationality.
