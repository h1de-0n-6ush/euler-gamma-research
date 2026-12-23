# Coordinator audit — gamma11c fixed model

Scope: independent audit of the proposed cyclotomic Coleman/Amice model and its Sen/Hodge–Tate interpretation. The 8-member `deepseek/deepseek-v4.1-flash` swarm `audit` ran for 6 min (110 steps/member) and produced no report file under `gamma11c/` before its deadline; the checks below are the coordinator's own, with numerical checks run independently. No file outside `gamma11c/*.md` was left changed.

Notation: fix a prime $p\ge 5$ and $q\in\{2,3\}$ (more generally $q>1$, $p\nmid q$). Put
$u_p=1-1/p$, $c_p=-\Gamma_p'(0)/u_p=B_p/(p-1)$ with the Morita normalization of `trace10.md`/`jets09.md`. In the Amice variable $X=1+T$, let $D=X\frac{d}{dX}=(1+T)\frac{d}{dT}$ and $f_q(X)=\Phi_q(X)=(X^q-1)/(X-1)$.

## 1. Local p-adic model: survives, with one terminological correction

1. **Coleman coherence.** For $p\nmid q$, the roots of $f_q$ are the nontrivial $q$-th roots of unity. Under the Coleman norm operator
   \[
   (\mathcal N f)(X)=\prod_{\zeta^p=1}f(\zeta X^{1/p}),
   \]
   the product over $\zeta$ replaces each root $\eta$ by $\eta^p$ up to sign. Since $p$ is coprime to $q$, the map $\eta\mapsto \eta^p$ permutes the nontrivial $q$-th roots (and the sign is $+$ for odd $p$ and even $q-1$). Thus
   \[
   \mathcal N(f_q)=f_q.
   \]
   So $f_q$ is indeed a Coleman-norm-fixed cyclotomic polynomial; this is not a separate infinite family.

2. **Amice transform.** Set
   \[
   A_q(T)=-D\log f_q(1+T)
   =-(1+T)\frac{f_q'(1+T)}{f_q(1+T)}
   \in \mathbb Q_p[[T]].
   \]
   This is the Amice transform of a **locally analytic distribution** $\mu_q$ on $\mathbb Z_p$. It is not, in general, a bounded $p$-adic measure. For example, at $p=5,q=2$,
   \[
   A_2(T)=-\frac{1+T}{2+T}
   =-\frac12-\sum_{n\ge1}\frac14\left(-\frac12\right)^{n-1}T^n,
   \]
   whose coefficients have $5$-adic absolute value $1$ and do not tend to $0$; hence $\mu_2$ is not a measure in the Amice bounded-coefficient sense. It still pairs with every locally analytic function on $\mathbb Z_p$ (and on each residue class mod $p$). This correction does not affect any exponential integral below.

3. **Restriction and division by $x$.** Restrict $\mu_q$ to $\mathbb Z_p^\times$, obtaining the distribution $\mu_q^\times$. Since multiplication by $x$ is invertible on $\mathbb Z_p^\times$ (with locally analytic inverse $x^{-1}$), the equation
   \[
   x\,\nu_q=\mu_q^\times
   \]
   has a unique distributional solution $\nu_q=x^{-1}\mu_q^\times$ on $\mathbb Z_p^\times$. No integration constant or integrality condition is needed; $x$ is a unit on the support. (If one instead divides the Amice series before restriction, one must solve $D B_q=A_q^\times$ and keep the support restriction; doing it after restriction is unambiguous.)

4. **The normalized exponential integral.** For $s$ in a small $p$-adic disk define
   \[
   I_q(s)=\int_{\mathbb Z_p^\times}
   \exp_p\!\left(s\left(\frac{\log_p q}{2}-\log_p x\right)\right)\,d\nu_q(x).
   \]
   Equivalently,
   \[
   I_q(s)=q^{s/2}\int_{\mathbb Z_p^\times}x^{-s-1}\,d\mu_q(x),
   \]
   where $q^{s/2}=\exp_p((s/2)\log_p q)$. The factor $1/2$ in front of $\log_p q$ is essential: it is exactly what cancels the linear-in-$s$ term from the $q$-dependence of the exponential. With the opposite sign or without this factor, the slope changes by an explicit additive multiple of $\log_p q/2$ and cannot equal $c_p$.

   The coefficient $I_q(0)$ is nonzero in the checked cases, and the normalized series is $J_q(s)=I_q(s)/I_q(0)$. Its logarithmic derivative at zero is
   \[
   \left.\frac{d}{ds}\log J_q(s)\right|_{s=0}
   =\left.\frac{I_q'(s)}{I_q(s)}\right|_{s=0}.
   \]
   Direct Mahler-coefficient evaluation of the distribution pairing gives, modulo $p$-powers:
   - $p=5$: for both $q=2$ and $q=3$, the slope is $475\pmod{5^5}$ (and the same value persists modulo $5^6$, where the independently computed Morita value is $c_5\equiv475\pmod{5^6}$);
   - $p=7$: for both $q=2$ and $q=3$, the slope is $651\pmod{7^4}$, equal to $c_7\equiv651\pmod{7^4}$ computed from $\Gamma_7'(0)=\lim_{h\to\infty}\log_p\Gamma_p(p^h)/p^h$.

   Thus the identity
   \[
   \boxed{\ \left.\frac{d}{ds}\log J_q(s)\right|_{s=0}=c_p\ }
   \]
   is confirmed independently for $q=2,3$ at $p=5,7$, and is independent of $q$. The local statement is therefore sound after replacing “measure” by “locally analytic distribution”; a proof for all $p$ should record the distribution pairing and the Morita product limit, but no algebraic contradiction was found.

## 2. Sen and Hodge–Tate assertions

Let $V$ be a finite-dimensional $\mathbb Q_p$-space with a nonzero nilpotent $N$, and put
\[
J(g)=\exp(N\log\chi_p(g)),\qquad \chi_p:G_{\mathbb Q_p}\to\mathbb Z_p^\times .
\]
(For a rank-2 example $N=cE_{12}$; if $N$ is nilpotent, the exponential is a finite polynomial in $\log\chi_p(g)$ and is continuous.)

1. **$J$ is not Hodge–Tate.** The Sen operator of $J$ is $N$ (up to the conventional sign). A $p$-adic Hodge–Tate representation has semisimple Sen operator with integer eigenvalues. Since $N$ is nilpotent, it is semisimple only when $N=0$. Thus $J$ is not Hodge–Tate, and the Sen-operator argument is correct.

2. **Hodge–Tate subquotients kill the total nilpotent.** If $W\subseteq V$ is $G_{\mathbb Q_p}$-stable, then the Zariski closure of the image contains $\exp(tN)$ and hence its Lie algebra contains $N$; therefore $W$ is $N$-stable and its Sen operator is the induced $N|_W$. On any Hodge–Tate subquotient the Sen operator must be semisimple with integer eigenvalues; a nilpotent induced operator can be semisimple only if it is zero. Hence every Hodge–Tate subquotient of $J$ kills $N$. The same statement holds in any tensor construction with a Hodge–Tate base: the total Sen operator is the derivation sum of the $N$-actions plus the semisimple base Sen operator, and a Hodge–Tate subquotient on which the nilpotent part survives would have a nonzero nilpotent component. Thus item (4) is correct as a formal Sen statement.

3. **What happens in $J\otimes J^\ast$?** Identify $J\otimes J^\ast\simeq\operatorname{End}(V)$. The Galois action is conjugation:
   \[
   g\cdot M=J(g)MJ(g)^{-1}=e^{(\log\chi_p(g))\,\operatorname{ad}N}M,
   \]
   so the total Sen operator is $\operatorname{ad}N$. Its kernel is the centralizer
   \[
   \mathcal C(N)=\{M:[N,M]=0\},
   \]
   which is a trivial (Sen-zero) subrepresentation. The quotient/image carries a unipotent self-extension; every Hodge–Tate subquotient of it again has $\operatorname{ad}N=0$. In rank $2$ with $N=E_{12}$, $\mathcal C(N)=\operatorname{span}\{I,E_{12}\}$ and $\operatorname{ad}N$ has a size-2 Jordan block on the off-centralizer direction; no nonzero Sen nilpotent survives on a Hodge–Tate subquotient.

4. **Does left multiplication retain $c_p$?** Left multiplication $L_A:M\mapsto AM$ commutes with conjugation by $J(g)$ whenever $A\in\mathcal C(N)$ (in particular for $A=N$). So there is a $G_{\mathbb Q_p}$-equivariant operator $L_N$ on $\operatorname{End}(V)$; this is the precise sense in which the centralizer can retain the nilpotent action. But it does **not** retain $c_p$ as an intrinsic scalar:
   - If $N=cE_{12}$ with $c\ne0$, conjugating by $\operatorname{diag}(a,1)$ replaces $c$ by $ac$ (or $c/a$ depending on convention); over $\mathbb Q_p$, every nonzero nilpotent is conjugate to $E_{12}$. Thus the abstract representation $J(g)$ contains only the line $\mathbb Q_p N$, not a preferred normalization $c$.
   - Equivalently, $L_N$ is a $G$-equivariant endomorphism whose matrix depends on a chosen basis/vector; changing basis scales $c$, while the isomorphism class, rank, Jordan form, trace and all intrinsic invariants of $L_N$ are unchanged. Reading $c_p$ from $L_N$ requires external framing (a chosen vector/cycle/covector), exactly the data a geometric comparison map would have to supply.
   - The Sen-zero centralizer $\mathcal C(N)$, or any Hodge–Tate subquotient extracted from it, therefore cannot force a numerical value of $c_p$; it can only preserve a chosen framed shear. The phrase “independent actions on $J\otimes J^\ast$ retain $c_p$ via left multiplication” is true only in this framed/formal sense, not as an intrinsic arithmetic invariant.

Thus items (1)–(3) survive with the distribution correction, item (4) survives as formal Sen algebra, but item (5) is only a framed endomorphism statement and does not by itself produce a canonical $c_p$ or a comparison with $\gamma$.

## 3. Geometric/comparison gap and sharpest next step

The local computation now gives a clean fixed-$p$ construction of $c_p$ from the norm-fixed cyclotomic polynomial $\Phi_q$. It does not give a global geometric object. The obstruction is structural:

- Any $p$-adic cohomology of a smooth variety (or a de Rham/Hodge–Tate motivic object) has semisimple Sen operator, so a nonzero nilpotent $N$ as in $J(g)$ cannot occur as a Hodge–Tate subquotient of ordinary geometric cohomology. Passing to $J\otimes J^\ast$ or tensoring with Hodge–Tate characters only produces a Sen-zero centralizer plus a non-split self-extension; it does not turn the nilpotent into a Hodge–Tate class.
- A genuine route would need a global object (e.g. a Coleman/Iwasawa module, cyclotomic-unit complex, or an exponential-motive/irregular-connection realization) together with a comparison map whose $p$-adic period is the framed scalar $c_p$ and whose archimedean period is the Euler–Mascheroni constant $\gamma$. The present model supplies the local distribution identity but neither a global cycle nor a compatible archimedean comparison.
- A useful candidate extension is to realize the framed distribution $\nu_q$ as a cohomology class/regulator in a global cyclotomic complex and compute its Frobenius/Sen evaluations; the local slope $c_p$ would then be the $p$-adic period of that class. Without that construction, the Sen computation above is an obstruction to the naive $J$ model, not a proof of irrationality of $\gamma$.

**Conclusion.** The proposed p-adic Coleman/Amice identity for $c_p$ is valid (with “distribution” rather than “measure”) and numerically checked at $p=5,7$ for both $q=2,3$. The Sen assertion that $J$ is not Hodge–Tate and that Hodge–Tate subquotients kill the total $N$ is correct. The claim that $J\otimes J^\ast$ retains $c_p$ on the centralizer via left multiplication is only a framed formal statement; it does not supply an intrinsic scalar or a geometric comparison. No proof of irrationality of $\gamma$ is obtained.
