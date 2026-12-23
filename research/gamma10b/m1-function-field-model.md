# m1 — Function-field comparative model for Euler–Mascheroni compatibility

Direction: test the exponential-motive/Kummer comparison picture against the characteristic-$p$ Carlitz–Goss gamma correspondence. All statements below are either proved from elementary algebra/analysis or quoted from Thakur's paper (read locally from the published PDF).

## (a) Rigorously proved / verified statements

### 1. The naive zeta Laurent-constant analogue of $\gamma$ collapses

Let $A=\mathbb F_q[T]$, $q=p^r$, and
$$\zeta_A(s)=\sum_{\substack{f\in A\\ f\text{ monic}}}|f|^{-s}
 =\sum_{d\ge0}q^dq^{-ds}=\frac1{1-q^{1-s}}.$$
Put $s=1+h$. Since $q^{-h}=\exp(-h\log q)$,
$$\zeta_A(1+h)=\frac1{1-e^{-h\log q}}
 =\frac1{h\log q}+\frac12+O(h)\qquad(h\to0).$$
Thus the exact analogue of the Laurent constant term $\gamma=\lim_{s\to1}(\zeta(s)-1/(s-1))$ is the rational number $1/2$, not a deep arithmetic period. Consequently the classical zeta-Laurent mechanism cannot even produce a nontrivial analogue of $\gamma$ in the function-field model; any transcendence theorem about a function-field Euler constant concerns a different regularisation (e.g. an Artin product or gamma/factorial value).

### 2. Characteristic-$p$ degeneration of the local Frobenius matrix

The candidate local matrix is $F_p=\begin{pmatrix}1&B_p\\0&p\end{pmatrix}$. In characteristic $p$ its reduction is
$$\bar F_p=\begin{pmatrix}1&\bar B_p\\0&0\end{pmatrix},\qquad \det\bar F_p=0.$$
A Frobenius on a finite-dimensional representation over a field of characteristic $p$ is invertible (it is a field automorphism), so $\bar F_p$ cannot be a Frobenius matrix of any 2-dimensional characteristic-$p$ Galois/Drinfeld representation. Equivalently, the true characteristic-$p$ replacement is the additive Frobenius $\tau(f)=f^q$ in the Carlitz module
$$C_T(X)=TX+X^q,$$
not a $2\times2$ semilinear matrix with eigenvalue $p=0$.

For the unipotent shear $U(t)=I+tN$, $N^2=0$, one has $U(t)^n=I+ntN$; hence in characteristic $p$
$$U(t)^p=I,$$
so every translation orbit has size dividing $p$. An infinite translation-orbit argument in characteristic zero therefore has no characteristic-$p$ counterpart.

For completeness, on $k(a)$, $\operatorname{char}k=p$, with the connection $\nabla=\partial_a+a^{-1}N$ ($N^2=0$), its $p$-curvature is
$$\psi_p(\partial_a)=\nabla_{\partial_a}^{\,p}-\partial_a^{\,p}
 =-a^{-p}N .$$
(For $p=2$: $\nabla^2f=f''+(\partial_a a^{-1})Nf=f''-a^{-2}Nf$; the general case is the same calculation using $(p-1)!\equiv-1\pmod p$.) Both solutions $Y_c(a)=I-(c+\log a)N$ for arbitrary constant $c$ define flat sections of the same connection and have exactly the same curvature, independent of $c$. Thus characteristic-$p$ Frobenius/curvature data cannot single out the constant $\gamma$.

### 3. What *is* proved in the function-field gamma theory

Thakur, *Transcendence of gamma values for $\mathbb F_q[T]$*, Ann. of Math. **144** (1996), 181–188, proves (abstract and Theorem 2) that many values at proper fractions of the Carlitz–Goss gamma function are transcendental over $K=\mathbb F_q(T)$; in particular
$$(n-1/b)!\quad(n\in\mathbb Z,\ b>1,\ p\nmid b)$$
is transcendental over $K$. His proof does **not** use a $2\times2$ period matrix or cross-prime compatibility. It applies Christol's criterion: a power series
$$P(t)=\sum_{n\ge0}a_nt^n\in K_\infty\qquad(a_n\in\mathbb F_q)$$
is transcendental over $K$ iff the sequence $(a_n)$ has infinitely many distinct $q$-kernel subsequences $a_{q^kn+s}$ ($0\le s<q^k$). Thakur produces such a power series from the digit expansion of the Carlitz factorial and shows its coefficients violate automaticity.

The same introduction records the two genuine structural replacements:
* the Carlitz period $\widetilde\pi$ (kernel generator of the Carlitz exponential, the analogue of $2\pi i$), known transcendental by Wade;
* Gross–Koblitz/Chowla–Selberg formulas relating special gamma values to $\widetilde\pi$ and Gauss sums, not to independent constants at infinitely many primes.

### 4. Structural consequence

The function-field transcendence proof is therefore a **single-characteristic automaticity/Frobenius theorem**. It has no place where a rational real period $\gamma\in\mathbb R$ is compared with matrices $F_p$ at varying primes $p$. Passing to characteristic $p$ kills the eigenvalue $p$, collapses shear orbits to order $p$, and replaces a Galois Frobenius by an additive polynomial. Hence one cannot transport the function-field gamma argument to Euler's constant, nor use it as a test of whether $C=\begin{pmatrix}1&\gamma\\0&2\pi i\end{pmatrix}$ admits compatible Betti/de Rham/$2$-adic data.

## (b) Conditional implications

* If a putative rank-2 integral object existed whose good-prime Frobenius reductions were the matrices $\begin{pmatrix}1&B_p\\0&p\end{pmatrix}\bmod p$ in their respective prime fields, then its prime-to-$p$ characteristic-$p$ reductions would be required to be invertible. The reductions are rank one, so such an object cannot exist. This is an obstruction to reducing the *given local matrices* into one characteristic-$p$ family; it says nothing about $\gamma$ itself.
* If one could prove that $\gamma$ satisfies a Christol-type automaticity criterion in some characteristic $p$ (via a $p$-adic or formal expansion with coefficients in $\mathbb F_p$), then $\gamma$ would be transcendental over the corresponding function field in the variable $T$; this is not a statement about $\gamma\in\mathbb R$ and no such expansion is known.
* Conditional on a characteristic-zero lift of the Carlitz module where a derivative at $s=0$ exists and is independent of choices, its derivative would be a candidate analogue of $-\gamma$; establishing such a lift and identifying its value is an open construction, not a consequence of Thakur's theorem.

## (c) Gaps, failed and circular attempts

* The zeta Laurent constant route fails immediately: it gives $1/2$.
* Direct reduction of $F_p$ modulo $p$ fails because the determinant vanishes; the matrix cannot be a Frobenius operator in characteristic $p$.
* Replacing $2\pi i$ by $\widetilde\pi$ and $\gamma$ by a Carlitz–Goss factorial value produces a transcendental function-field value, but the two live in different characteristic/archimedean worlds. Equating them would be a new conjecture, not a comparison theorem.
* The Carlitz–Goss interpolation lives on $\mathbb Z_p$ with values in a characteristic-$p$ local field; there is no canonical complex-analytic parameter $s$ and hence no canonical analogue of $\Gamma'(1)=-\gamma$ in that theory. Treating a finite difference of factorial values as this derivative would be circular.
* The $p$-curvature computation shows that curvature alone cannot distinguish the constant $c=\gamma$ from any other $c$; using nonzero curvature to infer non-constancy of the orbit would be a gap already exposed in the local scale model.

## (d) Concrete next constructions

1. **Witt-vector lift:** Lift the Carlitz module $C_T(X)=TX+X^q$ to a characteristic-zero formal group over $W(\mathbb F_q)[[T]]$, and ask whether the Mahler/digit interpolation of the Carlitz factorial has a derivative at $0$ over a ramified $p$-adic coefficient ring. This would give a genuine characteristic-zero analogue of $-\Gamma'(1)$; compare it with the Morita $B_p$ only after proving the lift exists and independence of choices.
2. **Test automaticity of candidate $p$-adic expansions:** For a candidate expansion of $\gamma$ in a $p$-adic field, apply Christol's criterion only if it can be written as $\sum a_n t^n$ over a finite field. Otherwise the criterion is inapplicable. This could rule out a claimed transfer of Thakur's method.
3. **Orbit-order invariant:** In any finite-characteristic reduction, record the upper bound $p$ on the order of every unipotent shear orbit. Compare with the integer orbit sizes in the characteristic-zero period-orbit theorem; this gives a sharp quantitative obstruction to naive reduction modulo $p$.
