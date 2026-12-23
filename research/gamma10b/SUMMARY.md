# gamma10b — Euler gamma, ATG period-orbit conditions, Kummer/Frobenius obstructions

## Outcome

No proof that Euler's constant $\gamma$ is irrational was obtained. The run produced four checks: exact local/Kummer obstructions at $p=2$, fiberwise elimination of the second jet, a rational-split no-go for formal tensor/Massey invariants, and a Kronecker/CM-period no-go. The main structural gap remains the same one isolated in gamma09: no compatibly presented ordinary cohomological system in the category of the 11 Dec 2026 period-orbit preprint has been constructed with comparison matrix containing $\gamma$ and dyadic image containing a nontrivial shear.

## Rigorously checked reductions

1. **ATG hypotheses (verified against the source).** In `Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex`, "Systems and compatible maps" requires a subquotient of a finite sum of tensor products of Tate objects and cohomology of smooth quasi-projective varieties/pairs, with compatible rational Betti, algebraic de Rham and arithmetic $\mathbb Q_2$ realizations and defining maps. `thm:period-orbit` then says every polynomial over $\overline{\mathbb Q}$ vanishing at $c_U^{-1}$ vanishes on $G(\mathbb C)c_U^{-1}$ and $\operatorname{trdeg}_{\overline{\mathbb Q}}\overline{\mathbb Q}(c_U)\ge\dim G$. Neither Fresan–Jossen's exponential motive nor the local matrices $F_p=\begin{pmatrix}1&B_p\\0&p\end{pmatrix}$ supply this presentation or the required dyadic shear. The complex monodromy of the scale connection, non-splitness of the exponential motive, characteristic-$p$ $p$-curvature and the dyadic Galois image are four different objects.

2. **Exact 2-adic Kummer obstruction.** $B_p\in p\mathbb Z_p$ for every $p$, and $B_2\equiv 2\pmod 4$, so $D_2(1)=-B_2/2\in\mathbb Z_2^\times$. For the usual $2$-adic logarithm normalized by $\log_2 2=0$ and killing torsion,
   $$\log_2(\mathbb Q_2^\times)=4\mathbb Z_2.$$
   Hence $B_2\notin \log_2(\mathbb Q_2^\times)$; roots of unity cannot produce it, and a Kummer matrix with unit/integral scalar $c\log_2(a)$ cannot equal the Morita matrix at $p=2$. If an arbitrary rational scalar $c$ is allowed, $v_2(c)\le -1$ is needed and the question reduces to simultaneous odd-prime congruences $c\log_p(a)\equiv B_p\pmod{p^{?}}$ (Fermat/Wilson quotient conditions). No global impossibility is proved. Also, the family $B_p$ cannot be the reductions of one constant rational $B\ne0$, since $v_p(B_p)\ge1$ for all $p$.

3. **Second jet carries no fiber invariant.** For $g=\begin{pmatrix}\lambda^2&\mu&0\\0&\lambda&0\\0&0&1\end{pmatrix}$ and $J=E_{12}+E_{23}$,
   $$gJg^{-1}=\lambda J+\mu J^2.$$
   Thus the $3\times3$ second-jet fiber $u_pI+D_p(x)J+E_p(x)J^2$ can be conjugated, whenever $D_p\ne0$, to kill the $J^2$ coefficient (at $p=2,x=1$ this uses $D_2(1)\ne0$). The $x$-dependent translation/distribution identities still couple $D_p$ and $E_p$, so a family-level covariant invariant is not excluded, but the single-fiber coefficient $E_2(1)$ is a gauge artifact.

4. **Formal tensor/Massey no-go.** In the second-log quotient $\mathcal V_2/T(x\mathcal V_2)$ one has $\Gamma''(1)=\gamma^2+\zeta(2)$, and the period table reduces rationally to
   $$C_0=\begin{pmatrix}1&-\gamma&\gamma^2-\omega^2/24\\0&\omega&-2\gamma\omega+\omega^2\\0&0&2\omega^2\end{pmatrix},\qquad \omega=2\pi i.$$
   For $r\in\mathbb Q$, an explicit rational upper-unitriangular gauge sends $C_0|_{\gamma=r}$ to $\operatorname{diag}(1,\omega,2\omega^2)$; conversely rational splitting forces $\gamma\in\mathbb Q$. Hence rational $\gamma$ is exactly the split formal model, and every finite tensor power, dual, subquotient and Massey triple product built functorially from $C_\gamma$ alone splits when $\gamma\in\mathbb Q$. No formal invariant of these tensor constructions can contradict rational $\gamma$; an independent arithmetic realization is indispensable. A single local $F_p$ is likewise $\mathbb Q_p$-conjugate to $\operatorname{diag}(1,p)$.

5. **Kronecker/CM route cannot isolate $\gamma$.** Kronecker's limit formula gives
   $$\kappa(z):=\frac{1}{2\pi}\lim_{s\to1}\Bigl(E(z,s)-\frac{\pi}{s-1}\Bigr)=\gamma-\log2-\log(\sqrt y\,|\eta(z)|^2).$$
   At $z=i$ this yields $\gamma=4\beta'(1)/\pi-2\log2-3\log\pi+4\log\Gamma(1/4)$; at $z=2i$, $\kappa(i)-\kappa(2i)=-\frac14\log2$. For CM points in one imaginary quadratic field $K$, Chowla–Selberg gives $\kappa(z)=\gamma+A_K+\log\alpha_z$ with $\alpha_z$ algebraic, so only the single sum $\gamma+A_K$ appears; zero-residue combinations cancel $\gamma$ and yield logarithms of algebraic numbers. Cross-field comparison requires uncontrolled periods of non-isogenous CM elliptic curves. No contradiction with rational $\gamma$ follows.

6. **Function-field comparison gives no transfer.** For $A=\mathbb F_q[T]$, $\zeta_A(s)=1/(1-q^{1-s})$ has Laurent constant $1/2$. In characteristic $p$, $\begin{pmatrix}1&B_p\\0&p\end{pmatrix}$ reduces to a singular matrix and unipotent shears have order dividing $p$; the connection $\partial_a+a^{-1}N$ has $p$-curvature $-a^{-p}N$ independent of the constant. Thakur's transcendence of Carlitz–Goss gamma values uses Christol automaticity in one characteristic, not a cross-prime comparison matrix.

## Remaining gaps and circularity warnings

- No ordinary smooth quasi-projective pair/variety in the ATG category has been constructed whose period matrix contains $\gamma$ and whose dyadic Galois image is independently shown to contain a shear $I+tN$, $t\ne0$. Assuming such a shear or assuming $\gamma\leftrightarrow B_p/(p-1)$ is circular.
- The global Kummer congruence problem (rational $c,a$ matching $B_p$ at all primes, or even infinitely many good primes) is open.
- The $x$-family translation/distribution constraints on second jets have not been converted into a compatible arithmetic map.
- Ext$^2$/Massey spectral-sequence constructions in exponential motives require source-level definitions and an arithmetic realization; matrix algebra alone cannot supply them.

## Reports

- [m1-function-field-model.md](m1-function-field-model.md) — function-field/Carlitz comparison and no-transfer obstructions.
- [m4-massey-iterated.md](m4-massey-iterated.md) — second-log jet, Massey/tensor rational-split criterion.
- [m6-padic-jets-kummer.md](m6-padic-jets-kummer.md) — Volkenborn/Morita second jets and $2$-adic Kummer logarithm obstruction.
- [m8-kronecker-limit.md](m8-kronecker-limit.md) — Kronecker limit formula and CM-period no-go.
