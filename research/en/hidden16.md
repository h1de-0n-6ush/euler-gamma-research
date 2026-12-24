> [中文](../hidden16.md) | English

# 16B: Arbitrary-Dimensional Constant Hidden States and High-Dimensional Singular Projective Recurrences

This note extends Round 15's recurrence obstructions on both the archimedean and $p$-adic sides. First, we upgrade [15B](../projective15.md) from three-coordinate first-order projective updates to **arbitrary-dimensional constant-coefficient hidden-state recurrences** (allowing singular matrices, Jordan blocks, multiple dominant eigenvalues, and arbitrary projective rescaling). Second, we determine which parts of [15C](../rank15.md) survive in $M_d(\mathbb Q(X))$ ($d\ge3$) and where universal $1/(p-1)$ drift breaks down.

## 1. Arbitrary-Dimensional Constant Hidden States and Poincaré Expansions

As in 15B, set $x=-\log2$, $y=-\log3$, $\ell=(x,y)$, $\theta=x/y$. Assume $v_n=(A_n/Q_n,B_n/Q_n)^t\in\mathbb R^2$ satisfies:

* $|\ell v_n|\le C$ for all sufficiently large $n$;
* there exist $b>0$ and consecutive high segments $[N_m,N_m+L_m)$ with $N_m\to\infty$ and $L_m\to\infty$ on which $\|v_n\|\ge e^{bn}$.

(By [14A](../det14.md) and its minimal-denominator version [14C](../rate14.md), both hypotheses hold unconditionally for both $\gamma$ and the $1/2$ control.)

**Theorem 1.** There do not exist a dimension $d\ge1$, a constant matrix $T\in M_d(\overline{\mathbb Q})$, an initial vector $z_0\in\overline{\mathbb Q}^d$, a linear projection $\pi:\overline{\mathbb Q}^d\to\overline{\mathbb Q}^2$, and arbitrary nonzero scalars $\lambda_n\in\mathbb C^\times$ such that $z_{n+1}=Tz_n$ and eventually
$$
w_n:=(\lambda_n A_n,\lambda_n B_n)^t=\pi(z_n).
$$
Neither invertibility of $T$ nor a recurrence for $Q_n$ is required; arbitrary Jordan blocks and multiple equal-modulus dominant eigenvalues are permitted.

**Proof.** Since $\|v_n\|\ge e^{bn}$, $w_n$ is not eventually zero. As $w_n=\pi(T^n z_0)$ is a nonzero exponential polynomial over $\overline{\mathbb Q}$, collecting the top-modulus, top-degree terms gives
$$
w_n=\rho^n n^k\left(\sum_{j=1}^s c_j\omega_j^n+O(n^{-1})\right),
$$
with $\rho>0$, $k\in\mathbb Z_{\ge0}$, distinct unit-modulus $\omega_1,\ldots,\omega_s\in\mathbb C$, and $c_j\in\overline{\mathbb Q}^2$ not all zero. In particular $\|w_n\|=O(\rho^n n^k)$ for all large $n$.

Set $q_n=\lambda_n Q_n\ne0$, so $v_n=w_n/q_n$. On every high layer $n$,
$$
|\ell w_n|=|q_n|\,|\ell v_n|\le C|q_n|=C\frac{\|w_n\|}{\|v_n\|}
\le C e^{-bn}\|w_n\|=O\!\left(e^{-bn}\rho^n n^k\right).
$$
Dividing by $\rho^n n^k$ yields $\left|\sum_{j=1}^s(\ell c_j)\omega_j^n\right|=O(n^{-1})$ uniformly across $[N_m,N_m+L_m)$. For $m$ large enough that $L_m\ge s$, setting $n=N_m+h$ ($0\le h<s$) gives
$$
\sum_{j=1}^s\big((\ell c_j)\omega_j^{N_m}\big)\omega_j^h=O(N_m^{-1})\qquad(0\le h<s).
$$
Inverting the fixed $s\times s$ Vandermonde matrix $(\omega_j^h)$ and using $|\omega_j|=1$ forces $|\ell c_j|=O(N_m^{-1})\to0$, hence $\ell c_j=0$ for every $j$. Choosing any $c_j=(c_{j,1},c_{j,2})^t\ne0$ gives $\theta=x/y=-c_{j,2}/c_{j,1}\in\overline{\mathbb Q}$, contradicting the Gelfond–Schneider theorem. $\square$

**Poincaré & $P$-Recursive Extension.** The proof uses only a finite dominant-mode expansion $w_n=\rho^n n^\kappa(\sum_{j=1}^s c_j\omega_j^n+o(1))$ with algebraic $c_j\in\overline{\mathbb Q}^2$ not all zero, hence extends immediately to any Poincaré-type ($T(n)=T_0+O(1/n)$) or higher-order $P$-recursive solution possessing such an expansion (e.g., non-resonant dominant eigenvalues with algebraic eigenvectors).

**Sharp Variable-Coefficient Counterexample.** Taking $t=0$, $Q_j=1$, and $A_j=q_j, B_j=-p_j$ from the continued-fraction convergents $p_j/q_j$ to $\theta=\log2/\log3$ gives $0<|xA_j+yB_j|\le|y|/q_j$ and $\|v_j\|\ge q_j$ exponentially, realized by a 4-dimensional first-order matrix recurrence whose entries $a_{j+1}$ are not rational functions of $j$.

## 2. High-Dimensional $M_d(\mathbb Q(X))$ Recurrences: Frobenius–Smith Obstruction and Failure of $1/(p-1)$ Drift

Let $T(X)\in M_d(\mathbb Q(X))$ ($d\ge2$) define a projective orbit $P_{n+1}=T(n)P_n\in\mathbb P^{d-1}(\mathbb Q)$ (allowing singular layers at every prime). Suppose that on a prime set $\mathcal P$, $P_n$ converges exponentially in $\mathbb Q_p$ to $L_p\in\mathbb P^{d-1}(\mathbb Q_p)$: $d_p(P_n,L_p)\le C_p p^{-\varepsilon_p n}$ ($\varepsilon_p>0$).

**Theorem 2 (Common Eigenline & Frobenius–Smith Obstruction).** Clear denominators so $T(X)\in M_d(\mathbb Q[X])$, and fix $p\in\mathcal P$:

1. Taking limits along $n=a+p^k$ ($k\to\infty$) yields $T(a)L_p\subseteq L_p$ for all $a\in\mathbb Z$ (allowing $T(a)L_p=0$), so $T(X)\ell=a(X)\ell$ for some $a(X)\in\mathbb Q_p[X]$. Because $a(X)$ must be a polynomial root of the fixed monic characteristic polynomial $\chi_T(X,Y)=\det(YI-T(X))\in\mathbb Q[X,Y]$, which has at most $d$ roots over $\overline{\mathbb Q}(X)$, every possible $a(X)$ belongs to a fixed finite set of polynomials over a single finite Galois extension $K/\mathbb Q$ independent of $p$. For each such $a(X)\in K[X]$, the maximal common eigenspace $W=\{v\in K^d:T(X)v=a(X)v\}$, the induced quotient matrix $\overline T(X)\in M_{d'}(K[X])$ on $K^d/W$, and $D(X)=\det\overline T(X)\in K[X]$ come from a fixed finite list independent of $p$; only the embedding $K\hookrightarrow\mathbb Q_p$ varies with $p$.
2. Suppose the orbit is not trapped in $W$, and $a(X)\not\equiv0$, $D(X)\not\equiv0$. Then for every good prime $p\in\mathcal P$ (avoiding the finite set of coefficient denominators, $K/\mathbb Q$-ramified primes, leading-coefficient primes, and square-free discriminant primes), under the place induced by $K\hookrightarrow\mathbb Q_p$,
$$
\boxed{\,r_p(D)>r_p(a)\,}
$$
(counting only roots in $\mathbb F_p$, with original multiplicity). In particular, $D(X)$ must have an $\mathbb F_p$-root. Hence if every relevant nonzero $D(X)\in K[X]$ lacks $\mathbb F_p$-roots for a positive density of primes (e.g., $K=\mathbb Q$ and $D$ irreducible of degree $\ge2$), exponential convergence at all sufficiently large primes is **impossible with zero height assumption**.

**Proof.** In a $\mathbb Z_p$-unimodular basis adapted to $W$, quotient coordinates satisfy $z_{n+1}=\overline T(n)z_n/(a(n)+b(n)^Tz_n)$. Once $v_p(z_n)>v_p(a(n))=O_p(\log n)$, adjugate/Smith normal form gives $v_p(\overline T(n)z_n)-v_p(z_n)\le v_p(D(n))$. Summing over $n<N$ and applying 15C's root-counting formula yields
$$
\varepsilon_p N-O_p(1)\le v_p(z_N)\le\frac{r_p(D)-r_p(a)}{p-1}N+O_p(\log N),
$$
forcing $r_p(D)>r_p(a)$. $\square$

**Two Sharp Counterexamples.**

1. **$\det\overline T\not\equiv0$ is essential:** For $d=3$, $a(X)=1$, $\overline T(X)=\bigl(\begin{smallmatrix}0&1\\0&X\end{smallmatrix}\bigr)$, and $z_1=(0,1)^t$, we get $z_n=((n-2)!,(n-1)!)^t\to0$ at every prime while $D\equiv0$.
2. **Failure of universal $1/(p-1)$ lower drift in $d\ge3$:** For any $k\ge2$ and $d=k+1$, let $T(X)=1\oplus B_k(X)\in M_d(\mathbb Z[X])$, where $B_k(X)$ maps $(v_0,\ldots,v_{k-1})^t\mapsto(v_1,\ldots,v_{k-1},Xv_0)^t$ ($\det B_k=(-1)^{k-1}X\not\equiv0$). Starting from quotient coordinate $z_1=(1,0,\ldots,0)^t$, the single nonzero entry is multiplied by $n$ only when $n\equiv1\pmod k$. For every prime $p\nmid k$,
$$
\lim_{n\to\infty}\frac{v_p(z_n)}{n}=\frac{1}{k(p-1)}=\frac{1}{(d-1)(p-1)}<\frac{1}{p-1}.
$$
For $d=3$, $z_1=(1,0)^t$ corresponds to the full projective vector $P_{2m+1}=[1:(2m-1)!!:0]$, verified in [binet16.py](../binet16.py) to achieve exact rate $\frac{1}{2(p-1)}$ at every odd prime.

**Triangularizable Restoration.** If all $\overline T(a)$ are simultaneously upper-triangularizable over $K$ with diagonal polynomials $d_1,\ldots,d_{d'}$, the last non-eventually-zero quotient coordinate $z_{n,r}$ obeys the scalar recurrence $z_{n+1,r}=d_r(n)z_{n,r}/(a(n)+b(n)^Tz_n)$, restoring $\lim v_p(z_{n,r})/n\ge1/(p-1)$, $\log H_n/n\to+\infty$ when $\sum_{p\in\mathcal P}\frac{\log p}{p-1}=\infty$, and $\liminf\log H_n/(n\log n)\ge\frac{1}{D(2+\beta)}$ under uniform precision. None of these obstructions distinguishes $\gamma$ from the $1/2$ control.
