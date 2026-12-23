# m8 — Kronecker limit formula / CM periods: can they isolate Euler's constant?

**Verdict.** No unconditional irrationality/transcendence of $\gamma$ follows. What is proved below is an exact reduction: every archimedean Kronecker limit constant is $\gamma$ plus logarithms of CM periods; inside one imaginary quadratic field all such constants differ only by logarithms of algebraic numbers, so the whole $\gamma$-direction is mixed with one CM period constant per field. Cross-field comparison requires relations among non-isogenous CM periods that are not known. This is a structural no-go for this route, not a proof about $\gamma$.

## 1. Rigorous identities

Let $z=x+iy\in\mathbb H$, $\eta(z)=e^{\pi iz/12}\prod_{n\ge1}(1-e^{2\pi inz})$, and
$$E(z,s)=\sum_{(m,n)\ne(0,0)}\frac{y^s}{|mz+n|^{2s}},\qquad \Re s>1.$$
Kronecker's limit formula (Poisson summation in $n$ and the Fourier expansion of $\log|\eta|$; equivalently Chowla–Selberg) is
$$E(z,s)=\frac{\pi}{s-1}+2\pi\Bigl(\gamma-\log 2-\log\bigl(\sqrt y\,|\eta(z)|^2\bigr)\Bigr)+O(s-1). \tag{1}$$
The pole comes from the $k=0$ Poisson term $2\sqrt\pi\,\Gamma(s-\tfrac12)\Gamma(s)^{-1}y^{1-s}\zeta(2s-1)$; the remaining $k\ne0$ terms plus $2y^s\zeta(2s)$ at $s=1$ are $-2\pi\log|\eta(z)|^2$.

*Specialization $z=i$.* Here $E(i,s)=\sum' (m^2+n^2)^{-s}=4\zeta(s)\beta(s)$, where $\beta(s)=\sum_{k\ge0}(-1)^k/(2k+1)^s$ is Dirichlet beta. Expanding $4\zeta(s)\beta(s)$ at $s=1$ gives constant $\pi\gamma+4\beta'(1)$. Using the classical singular value $\eta(i)=\Gamma(1/4)/(2\pi^{3/4})$ in (1):
$$\frac{4\beta'(1)}{\pi}=\gamma-2\log2-2\log\eta(i)^2
   =\gamma+2\log2+3\log\pi-4\log\Gamma(1/4), \tag{2}$$
equivalently
$$\gamma=\frac{4\beta'(1)}{\pi}-2\log2-3\log\pi+4\log\Gamma(1/4). \tag{3}$$

*Second point $z=2i$.* The classical Landen/theta singular value is $\eta(2i)/\eta(i)=2^{-3/8}$. Writing
$$\kappa(z):=\lim_{s\to1}\Bigl(E(z,s)-\frac{\pi}{s-1}\Bigr)\Big/(2\pi)
 =\gamma-\log2-\log\bigl(\sqrt y|\eta(z)|^2\bigr), \tag{4}$$
one gets, independently of $\gamma$,
$$\kappa(i)-\kappa(2i)=\log\frac{\sqrt2\,\eta(2i)^2}{\eta(i)^2}
 =\log\bigl(\sqrt2\cdot 2^{-3/4}\bigr)=-\frac14\log2, \tag{5}$$
so $C(i)-C(2i)=-(\pi/2)\log2$ for $C(z):=2\pi\kappa(z)$. Both (2) and (5) were checked numerically at 60-digit precision (difference $<10^{-50}$).

## 2. Structural no-go: why Kronecker limits do not isolate $\gamma$

For a CM point $z$ with $K=\mathbb Q(z)$ imaginary quadratic, the Chowla–Selberg formula expresses $\sqrt y\,|\eta(z)|^2$ as an algebraic number times a product of powers of $2\pi$ and $\Gamma(a/D)$ depending only on $K$ (more precisely on its discriminant/order). If $z_1,z_2$ are CM points in the same $K$ (possibly different orders), the associated elliptic curves are isogenous over $\overline{\mathbb Q}$, hence their periods differ by algebraic factors; consequently
$$\frac{\sqrt{y_1}\,|\eta(z_1)|^2}{\sqrt{y_2}\,|\eta(z_2)|^2}\in\overline{\mathbb Q}^{\,\times}. \tag{6}$$
The explicit cases $\eta(2i)/\eta(i)=2^{-3/8}$ and $\eta(3i)/\eta(i)=\bigl((2\sqrt3-3)/243\bigr)^{1/12}$ illustrate (6). Thus for one fixed $K$ there is a constant $A_K$ (a rational combination of $\log\pi$ and $\log\Gamma(a/D)$) such that
$$\kappa(z)=\gamma+A_K+\log\alpha_z,\qquad \alpha_z\in\overline{\mathbb Q}_{>0}^{\,\times}, \tag{7}$$
for every CM point $z$ of $K$.

Consequences, all proved from (1), (6), Chowla–Selberg and Baker/Lindemann:

1. Any algebraic linear combination with total coefficient $0$,
   $\sum_i c_i\kappa(z_i)=\sum_i c_i\log\alpha_{z_i}$,
   is a logarithm of an algebraic number (or $0$); it contains no information about $\gamma$. By Baker's theorem it is either $0$ or transcendental. This explains (5).
2. Any combination with nonzero total coefficient keeps $\gamma$ multiplied by the same coefficient as $A_K$. Within one field, $\gamma$ and $A_K$ appear only through the single sum $\gamma+A_K$; no internal linear relation can separate them.
3. Comparing two different imaginary quadratic fields $K_1,K_2$ gives $\gamma+A_{K_1}$ and $\gamma+A_{K_2}$, hence only $A_{K_1}-A_{K_2}$ after cancellation. This ratio involves periods of non-isogenous CM elliptic curves (different $\Gamma(a/D)$ products) and is not known to be algebraic or logarithmically independent.

## 3. Conditional implications and what is *not* proved

If one assumed a Schanuel-type linear-independence statement for the numbers $\log\pi$, $\{\log\Gamma(a/D)\}$ and $1,\gamma$ (or merely that $\gamma+A_K\notin\overline{\mathbb Q}$ for one CM field $K$), then (3)/(7) would imply $\gamma\notin\overline{\mathbb Q}$. This hypothesis is far beyond current theorems.

Conversely, assuming $\gamma\in\overline{\mathbb Q}$ merely turns (3) into a relation between $\beta'(1)/\pi$ and logarithms of $\Gamma(1/4),\pi,2$. Baker's theorem cannot be applied, because $\Gamma(1/4)$ and $\pi$ are transcendental; even Nesterenko's algebraic independence of $\pi,e^\pi,\Gamma(1/4)$ controls multiplicative/algebraic relations, not additive logarithms. No known result contradicts (3) with rational $\gamma$; indeed (3) is an identity.

Also, the preprint's period-orbit theorem (fetched source `main.tex`, `thm:period-orbit` around lines 3209–3225 and “Systems and compatible maps” around 3365–3390) applies only to a single compatibly presented system built from Tate objects and cohomology of smooth quasi-projective varieties/pairs. The constant term in (1) is a regularized limit of Eisenstein series at $s=1$ (a Green's-function/height value), not an algebraic de Rham period of a fixed variety, and no compatible Betti/de Rham/$\mathbb Q_2$ presentation with a dyadic shear is supplied. Thus the theorem cannot be invoked for $\kappa(z)$ either.

## 4. Gaps, failed/circular attempts

- **Eliminate $\gamma$ by weights:** combinations with zero total residue cancel $\gamma$ and only reproduce logarithms of algebraic numbers; they do not constrain $\gamma$.
- **Cancel $\Gamma$-factors across discriminants:** reflection/multiplication formulas (e.g. $\Gamma(1/4)\Gamma(3/4)=\pi\sqrt2$) do not make individual CM periods algebraic; cross-field ratios remain unknown transcendental periods.
- **p-adic Kronecker limit / Katz:** the $p$-adic analogue produces $p$-adic logarithms of CM periods and $p$-adic $L$-values, not the Morita $B_p=-p\Gamma_p'(0)$ directly; no global comparison between its $2$-adic realization and the archimedean constant term is known (the same missing compatibility as in the ATG/Morita audit). Assuming $B_p/(p-1)\leftrightarrow\gamma$ here would be circular.
- **Treat $\kappa(z)$ as a period-orbit matrix entry:** would require an ordinary geometric presentation plus dyadic shear; neither the de Rham class of the regularized constant term nor its dyadic monodromy is constructed.

## 5. Concrete next constructions

1. **Eisenstein/Kuga–Sugino presentation test:** try to realize the regularized Kronecker class as an extension/regulator in a compatibly presented motivic system (e.g. via modular units or the Eisenstein symbol on a modular curve) and check whether the dyadic realization contains a unipotent shear moving $\gamma$. This would be a genuinely different candidate object from the exponential motive, but requires an algebraic de Rham realization of the $s=1$ constant term, which the classical formula does not provide.
2. **Cross-field CM period comparison:** express $A_{K_1}-A_{K_2}$ explicitly as products of $\Gamma(a/D)$ via Chowla–Selberg and test known algebraic independence/multiplication theorems; current results do not determine whether these differences are algebraic.
3. **p-adic comparison map:** formulate Katz's $p$-adic Kronecker limit formula explicitly and compare its $p$-adic CM logarithm with $B_p$; even if a local identity exists, proving it is the global comparison is the open step.

**Status:** (1), (2), (5), (6), (7) and the structural consequences in §2 are proved from classical theorems; all claims about isolating $\gamma$ are conditional/gaps. No irrationality or transcendence of $\gamma$ is proved.
