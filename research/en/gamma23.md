> [中文](../gamma23.md) | English

# Round 23 — Finite branch tests and weighted nonvanishing

**Euler's constant remains unresolved.** On the vectors of [22B](gamma22.md), reverse transfer for every nonzero polynomial is equivalent to algebraic independence of the real values. Independence makes the premise vacuous. Already $m=1$ would give transcendence of the Euler–Gompertz constant. A is independent of B–C. D–E assume no converse.

## 23A. Review and quantitative consequence of an existing lemma (proved)

In 22A one must shrink indices to total degree $n$ before bounding carries. In 22B the convolution recursion requires length at least two. Choose the smallest parameter among nonsingletons. Rational singleton terms vanish under branch differences. Deleting the same parameter is injective, so coincident subset sums cause no merging. Small arc integrals are $O(\epsilon|\log\epsilon|)$, fixing the integration constants. Use conjugated paths from a common base point, detouring around isolated singularities. The last difference is taken on the primitive, yielding a nonzero exponential, impossible at a regular singular infinity. We retain the proof.

**[Matala-aho and Zudilin, Theorems 1 and 2](https://arxiv.org/pdf/1703.02633#page=2).** Theorem 1 excludes a common rational value on prime sets satisfying (4). Take the primes with $U_p(m)=r$ for fixed rational $r$. If the complement has finite weight, the sequence in (4) is at most $e^{O(n)}/n!$ by the product formula, a contradiction. Indeed failure of (4) and Stirling imply a limsup of at least $1/2$ for the complementary weight through $n$ divided by $\log n$. Theorem 2 provides the single-point Padé identities. This substitution does not handle general polynomials.

**[Bertrand, Chirskii and Yebbou (2004), Theorems 1.1 and 1.2, Remark 1.4, Lemma 2.1](https://www.numdam.org/item/AFST_2004_6_13_2_241_0.pdf#page=9).** Theorem 1.1 locates local nonvanishing in effective intervals. Theorem 1.2 bounds the Shidlovsky constant. Remark 1.4 uses symmetric powers for polynomials. Hitting disjoint intervals alone does not establish weighted divergence. Retaining the simultaneous estimates of Lemma 2.1 gives more.

For $r$ distinct positive integers $m_i$, a nonzero polynomial $P$ of degree $d\ge1$, $M=\binom{r+d}{d}$ and $E=\{p:P(U_p(m_i):i)\ne0\}$, one has
$$
\liminf_{x\to\infty}\frac1{\log x}\sum_{p\le x,\ p\in E}\frac{\log p}{p-1}\ge\frac1M .
$$

**Formal independence.** Set $F_i=\sum n!(-m_i z)^n$, $Y_i=zF_i$, $a_i=-1/m_i$. Coefficient comparison gives $Y_i'=a_iY_i/z^2-a_i/z$. Choose a nonzero relation $R$ over $\mathbb C(z)$ with smallest leading monomial in graded lexicographic order, normalized at $Y^\alpha$. Its total derivative less $(\alpha\cdot a)R/z^2$ must be identically zero by minimality. Each nonzero top-degree coefficient satisfies $c_\beta'/c_\beta=(\alpha-\beta)\cdot a/z^2$. A rational logarithmic derivative has no double pole, so weights coincide and coefficients are constant. For $\alpha_i>0$ consider the coefficient $u$ at $Y^{\alpha-e_i}$. Distinct weights $a_j$ allow only the leading term to contribute from above. Thus
$$
u'-a_i u/z^2=\alpha_i a_i/z.
$$
A rational solution cannot have a pole at a nonzero finite point or positive polynomial degree at infinity by leading-order comparison. The left side is then $O(z^{-2})$, impossible.

**Application.** All monomials in $F_i$ through degree $d$, including 1, are independent, closed under differentiation over the rational function field and ordinary at 1 as a system. Normalized coefficients $(-m_i)^n$ meet the F-class bounds. Products satisfy them by Remark 1.4 or the LCM and exponential bounds in 22A. With fixed system, for every sufficiently large $N$, Lemma 2.1 supplies $M$ independent integral rows of size at most $\exp((1+o(1))N\log N)$ whose evaluations at $p_0<p\le u=u(N)\sim MN$ have valuations at least
$$
v_p(u!)-O(\log_p u+u/p^2).
$$
Complete the fixed cleared row of $P$ with $M-1$ such rows to obtain a nonzero integer determinant $\Delta$. Replace the first column by local evaluations, preserving the determinant since the first coordinate is 1. Outside $E$ the first entry vanishes and the cofactors are integral. Errors weighted by $\log p$ total $O(u)$ by $\pi(u)=O(u/\log u)$ and convergence of $\sum_p\log p/p^2$. Finitely many small primes cost the same order. Hence
$$
\log(u!)-u\sum_{p\le u,p\in E}\frac{\log p}{p-1}-O(u)
\le\log|\Delta|\le(M-1+o(1))N\log N.
$$
Only $M-1$ rows grow. Thus $u\sum_{p\le u,p\in E}\log p/(p-1)\ge (M-(M-1)+o(1))N\log N$. Apply Stirling and choose $N=\lfloor x/(2M)\rfloor$ to cover all large $x$. Thus 22B follows from an earlier lemma. Its monodromy proof is an alternative. No priority claim for the bound or assertion of natural density is made.

## 23B–C. Finite branch test (proved)

Use a nonzero integral Taylor D-finite kernel of positive radius analytic along the nonnegative ray as in [21A](gamma21.md). Let $L$ be its minimal operator of order $m$. Let $g-g'=B$, $g(0)=0$. Remove the finite singularities of $L(1-D)$ and choose a large positive base point with a finite generating set of loops and inverses. After a word $w$ return to the base point and follow the positive ray. Put
$$
c_w=\lim_{x\to+\infty}e^{-x}g_w(x).
$$
Existence follows from moderate growth of $B_w$ by regular singularity. The empty word gives $-S_\infty(B)$. The following are equivalent.

1. All $S_p(B)=0$.
2. $g$ is a G-function.
3. $c_w=0$ for words of length at most $m$, including the empty word.

The first two implications follow by 21A and regular singularity. For the converse let $V_j$ span branches through length $j$ inside the order $m+1$ solution space. Its initial dimension is one. Equality of consecutive spaces gives invariance under all generators. Otherwise $m$ strict increases exhaust the ambient space. Thus $V_m$ spans every branch and the linear limit vanishes throughout. A branch basis suffices. This is no algorithm for exact zero testing.

**Growth.** On the right half-plane outside a large disk every chosen branch satisfies
$$
g(z)=\int_0^\infty e^{-s}B(z+s)\,ds
$$
by continuation of the positive tail integral. Regular singularity gives a uniform polynomial bound there. In the left half-plane use arcs of constant radius from either imaginary semiaxis toward the negative axis. Real parts decrease, hence $|e^{z-u}|\le1$ in variation of constants, with arc length at most $\pi|z|$. Any branch can first be continued back to the positive ray. At finite singularities radial integration on fixed sectors gives moderate growth. Derivatives are controlled by the equation and derivatives of $B$.

**Excluding the exponential.** Form the monic Wronskian operator with a branch basis as full solution space. Its denominator is not identically zero. Numerator and denominator determinants acquire the same scalar determinant under each loop. At each puncture including infinity a common local power removes that scalar monodromy. The resulting single-valued functions are polynomially bounded and hence meromorphic there. Ratios are meromorphic on the sphere, thus rational. This operator cannot kill $e^t$ by positive-ray growth. After clearing polynomial denominators, annihilating the rational series $g$ at fixed degree and order imposes rational linear equations with finite-dimensional row span. Killing $e^t$ imposes further rational linear conditions. A complex solution avoiding those conditions gives a rational one by basis expansion. Apply the local valuation argument of 21A. Integral coefficients of $B$ are essential to this deduction.

**Boundary.** The empty word alone does not verify the test. Without arithmetic restrictions $B=\delta-1/(1+t)$ has zero real value but a loop about $-1$ adds $2\pi i e\,e^t$ to $g$. For rational kernels the extra tests are exactly weighted residues. Counting only branches of $B$ misses loops fixing $B$ and shifting $g$ by an exponential.

**One branch point, explicit missing period.** For $B=(1+mt)^qP(t)$ in the class above, $m>0$, $q>-1$ rational nonintegral, $P$ polynomial, put $b=-1/m$, $\rho=e^{2\pi iq}$ and $J=\int_0^b e^{-u}B(u)du$ on the original real segment. A positive loop around $b$ gives
$$
g_{\rm loop}=\rho g-(1-\rho)J e^t.
$$
Indeed the small circle contributes $O(\epsilon^{1+q})$ and the returning segment is multiplied by $\rho$. Since this loop generates all continuation, the local values vanish exactly when $S_\infty=J=0$. In particular a nonzero $P$ of constant sign on $(b,0)$ excludes local vanishing. This detects the missing period on a bounded interval. It does not exclude a real zero alone.

**Target-independent test.** For rational $m,P$ write $P(b+v)=\sum p_jv^j$. Substitution gives
$$
S_\infty-J=e^{-b}m^q\Gamma(q+1)\sum_j p_j(q+1)_j
$$
with rising factorials. The finite rational sum being zero is sufficient for reverse transfer, since then $S_\infty=J$. This is precisely twisted polynomial exactness in this family. In $v=t-b$, $(1-D)v^{q+k+1}=v^{q+k+1}-(q+k+1)v^{q+k}$ eliminates leading terms down to the same scalar remainder times $v^q$. Thus the test restates a tractable part of 21B and does not handle nonzero remainder.

## 23D–E. Narrow class and encoding obstruction

Let $y=1+4t$, $B=\sqrt y\,P(y)$ with integral polynomial $P$. The Catalan expansion gives integral Taylor coefficients. Since
$$
(1-D)y^{k+1/2}=y^{k+1/2}-(4k+2)y^{k-1/2},
$$
descending triangular reduction uniquely gives $B=(1-D)h+c\sqrt y$, $h=\sqrt y\,Q(y)$ with $Q(0)=0$, $Q$ integral and $c$ an integer. When $Q(1)=0$ is verified in advance, real vanishing forces $c=0$ by positivity and all local values vanish by telescoping. For example take $Q=y^2-y$. Positivity alone is insufficient for $Q(1)c<0$.

For $a>0$, $E_1(a)=\int_a^\infty e^{-t}dt/t$, cutoff integration by parts gives
$$
\gamma=\int_0^a(1-e^{-t})dt/t-E_1(a)-\log a.
$$
Eliminating tails solely by collecting identical endpoints in a finite linear combination forces coefficient sums at each endpoint to vanish, eliminating $\gamma$ as well. The scale term must be retained. Deeper relations between different endpoints remain possible. For $1/2,\sqrt2,\sqrt[3]2$, 22B still excludes only universal local relations on the designated vectors. The branch test does not automatically exclude real controls.

## Review and replication

Five Open Math OS groups completed, with follow-ups in C and D. The 20/30/20/20/10 split guided priorities only. A (Kimi) found no fatal flaw in 22B. Its simplification of the square example had a sign slip: $-2\pi i\cdot4\pi i=+8\pi^2$. The archived unsimplified product is correct. B (DeepSeek) proposed $\sin t-\cos t$ as a counterexample, which violates integral Taylor coefficients. C and D (DeepSeek) challenged stabilization, continuation and determinant normalization, addressed above. E (Inkling) obtained no direct encoding. Responses have not received a second independent sign-off. [Tests](../check23.py) and [output](../check23.txt) cover the corrected negative ODE parameter, an abstract word-span example, factorial weights and 625 half-power reductions against rising factorial moments. These are finite checks only, without formal verification.
