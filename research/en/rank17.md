> [中文](../rank17.md) | English

# 17C: Rank-1 Reset Principle and Superexponential Height for Non-Triangularizable 3D Rational Matrix Recurrences

[16B](hidden16.md) showed that in dimensions $d\ge3$, the universal $1/(p-1)$ lower drift of [15C](../rank15.md) fails (cyclic-shift matrices $1\oplus B_k(X)$ achieve exact rate $\frac{1}{k(p-1)}$), and restored superexponential height bounds only in the simultaneously triangularizable case. Here we prove a **rank-1 reset principle** on the projective line $\mathbb P^1(\mathbb F_q)$ that completely resolves the non-triangularizable $d=3$ case whenever the common eigenvalue $a(X)$ has $r_p(a)=0$ (in particular whenever $a(X)$ is constant).

## 1. Rank-1 Reset Principle and Universal $1/(2p)$ Drift

Let $T(X)\in M_3(\mathbb Q(X))$ (cleared to polynomial entries) define a projective orbit $P_{n+1}=T(n)P_n\in\mathbb P^2(\mathbb Q)$ (allowing singular layers at every prime) that converges exponentially at each $p\in\mathcal P$ to $L_p\in\mathbb P^2(\mathbb Q_p)$: $d_p(P_n,L_p)\le C_p p^{-\varepsilon_p n}$ ($\varepsilon_p>0$).

By 16B Theorem 2, all candidate common eigenvalues $a(X)$, maximal common eigenspaces $W$, quotient matrices $\overline T(X)$ on $K^3/W$, and determinants $D(X)=\det\overline T(X)$ come from a fixed finite list over a finite Galois extension $K/\mathbb Q$ independent of $p$. For each good prime $p\in\mathcal P$ (avoiding coefficient denominators, $K/\mathbb Q$-ramified primes, leading-coefficient and square-free discriminant primes, and determinant factors of the fixed basis changes), choose $\mathfrak p\mid p$ and work in the unramified completion $K_{\mathfrak p}/\mathbb Q_p$ with ring of integers $\mathcal O_{\mathfrak p}$, maximal ideal $\mathfrak p=p\mathcal O_{\mathfrak p}$, residue field $\mathbb F_q\supseteq\mathbb F_p$, and normalized valuation $v_p(p)=1$ (setting $v_p(z):=\min_i v_p(z_i)$ for vectors). At every good prime, the fixed change-of-basis matrix lies in $\mathrm{GL}_3(\mathcal O_{\mathfrak p})$, and quotient coordinates satisfy $z_{n+1}=\overline T(n)z_n/(a(n)+b(n)^Tz_n)$. If $\dim W=2$, the quotient is 1-dimensional and reduces to 15C; we treat the genuinely 3D case $\dim W=1$, where $\overline T(X)\in M_2(\mathcal O_{\mathfrak p}[X])$.

**Theorem 1 (3D Rank-1 Reset & Universal $1/(2p)$ Drift).** At a good prime $p\in\mathcal P$, assume the orbit is not trapped in $W$, $D(X)=\det\overline T(X)\not\equiv0$, and $a(X)\not\equiv0$ has no $\mathbb F_p$-root ($r_p(a)=0$, e.g., $a(X)$ constant). Then for all sufficiently large $n$, every interval $[n,n+2p)$ of length $2p$ increases $v_p(z_m)$ by at least $1$. Consequently,
$$
\boxed{\liminf_{n\to\infty}\frac{v_p(z_n)}{n}\ge\frac{1}{2p}.}
$$
**Neither triangularizability of $\overline T(X)$ nor splitting of $K$ at $p$ is required.**

**Proof.** Because $p$ is good and $r_p(a)=0$, $a(m)\in\mathcal O_{\mathfrak p}^\times$ for all $m\in\mathbb Z$. Since $z_m\to0$, there exists $N_p$ such that $v_p(z_m)\ge1$ and $b(m)^Tz_m\in\mathfrak p$ for all $m\ge N_p$. Hence $u_m:=a(m)+b(m)^Tz_m\in\mathcal O_{\mathfrak p}^\times$ and $v_p(z_{m+1})=v_p(\overline T(m)z_m)\ge v_p(z_m)$ for all $m\ge N_p$. Set $\tilde z_m:=p^{-v_p(z_m)}z_m\in\mathcal O_{\mathfrak p}^2\setminus\mathfrak p\mathcal O_{\mathfrak p}^2$ and $\bar z_m:=[\tilde z_m\bmod\mathfrak p]\in\mathbb P^1(\mathbb F_q)$. Whenever $v_p(z_{m+1})=v_p(z_m)$, dividing by the unit $u_m$ leaves the projective direction unchanged, so $\bar z_{m+1}=[\overline T(m)\bmod\mathfrak p]\bar z_m\in\mathbb P^1(\mathbb F_q)$. Since $m\in\mathbb Z$ depends modulo $\mathfrak p$ only on $m\bmod p$, $\overline T(m)\bmod\mathfrak p\in M_2(\mathbb F_q)$ is periodic of period $p$.

By 16B Theorem 2 and $r_p(a)=0$, $D(X)$ has a root $r\in\mathbb F_p$. Suppose for contradiction that $v_p(z_{m+1})=v_p(z_m)$ for every $m\in[N,N+2p)$ ($N\ge N_p$). Pick the unique $n_1\in[N,N+p)$ with $n_1\equiv r\pmod p$, and set $n_2:=n_1+p\in[N+p,N+2p)$.

* At $m=n_1$, zero valuation gain forces $\overline T(r)\not\equiv0\pmod{\mathfrak p}$, while $\det\overline T(r)\equiv D(r)\equiv0\pmod{\mathfrak p}$, so $\overline T(r)\bmod\mathfrak p\in M_2(\mathbb F_q)$ has **rank exactly $1$**. Hence $\bar z_{n_1+1}$ is reset to the unique 1-dimensional $\mathbb F_q$-line $L_{\mathrm{im}}:=\operatorname{im}(\overline T(r)\bmod\mathfrak p)\in\mathbb P^1(\mathbb F_q)$.
* Across $m=n_1+1,\ldots,n_2-1$, $\bar z_m$ evolves deterministically by the period-$p$ maps $\overline T(m)\bmod\mathfrak p$. At $m=n_2=n_1+p\equiv r\pmod p$, zero gain again resets $\bar z_{n_2+1}=L_{\mathrm{im}}=\bar z_{n_1+1}$.
* By $p$-periodicity of $\overline T(m)\bmod\mathfrak p$, induction gives $\bar z_{m+p}=\bar z_m$ and zero valuation gain for all $m\ge n_1$, so $v_p(z_m)=v_p(z_{n_1})$ is constant forever, contradicting $v_p(z_m)\to+\infty$.

Partitioning $[N_p,n)$ into $\lfloor(n-N_p)/(2p)\rfloor$ disjoint blocks of length $2p$ proves $\liminf v_p(z_n)/n\ge1/(2p)$. $\square$

**Asymptotic Sharpness:** The cyclic-shift examples $1\oplus\bigl(\begin{smallmatrix}0&\pm1\\X&0\end{smallmatrix}\bigr)$ (verified in [confluent17.py](../confluent17.py)) achieve exact drift $\frac{1}{2(p-1)}$, showing the asymptotic leading constant $1/2$ as $p\to\infty$ is optimal (without excluding refinements between $\frac{1}{2p}$ and $\frac{1}{2(p-1)}$ at fixed $p$).

## 2. Superexponential and $n\log n$ Height Bounds

**Theorem 2.** Under the hypotheses of Theorem 1 with $\mathcal P_0=\{p\in\mathcal P:r_p(a)=0\}$:

1. If $\sum_{p\in\mathcal P_0}\frac{\log p}{p}=\infty$, then $\lim_{n\to\infty}\frac{\log H_n}{n}=+\infty$.
2. Moreover, if $a(X)$ is a nonzero constant (so every good prime lies in $\mathcal P_0$) and all primes outside a finite exceptional set satisfy $-\log_p d_p(P_n,L_p)\ge\lfloor n/p^2\rfloor-Cp^\beta$ ($\beta\ge0$, $n\ge p^2$), then for a fixed integer homogeneous form $F$ of degree $D_F$ vanishing on all candidate $W$,
$$
\boxed{\liminf_{n\to\infty}\frac{\log H_n}{n\log n}\ge\frac{1}{2D_F(2+\beta)}.}
$$

**Proof.** Take a fixed nonzero integer homogeneous polynomial $F$ of degree $D_F$ vanishing on all finitely many candidate subspaces $W$; non-trapping ensures $F(u_n)\ne0$ eventually. At every good prime, the fixed basis change lies in $\mathrm{GL}_3(\mathcal O_{\mathfrak p})$, so $-\log_p d_p(P_m,L_p)=v_p(z_m)$ with zero $p$-dependent conversion loss, and integrality of $F$ gives $v_p(F(u_n))\ge v_p(z_n)$. Part (1) follows from $|F(u_n)|\ll H_n^{D_F}$ and Theorem 1 over finite $S\subseteq\mathcal P_0$. For (2), set $X=n^{1/(2+\beta)}/(\log n)^2$ and $m_0=\lceil C_2 p^2(p^\beta+1)\rceil\ge p^2$ with sufficiently large fixed $C_2$; for good $p\le X$, $v_p(z_{m_0})\ge1$ uniformly, whence Theorem 1 yields $v_p(F(u_n))\ge\lfloor(n-m_0)/(2p)\rfloor$. Summing against $\log p$ over good $p\le X$ loses $O(X^{2+\beta}\log X+X\log X)=o(n\log n)$, and $\sum_{p\le X}\frac{\log p}{2p}\sim\frac12\log X\sim\frac{1}{2(2+\beta)}\log n$ yields (2). $\square$

## 3. Exact Boundaries

* When $r_p(a)>0$, valuations can decrease at roots of $a(m)\equiv0\pmod p$, breaking monotonicity.
* When $d\ge4$, $\operatorname{im}(\overline T(r)\bmod\mathfrak p)$ can have dimension $d-2\ge2$, no longer resetting to a single projective line; general non-triangularizable $d\ge4$ height bounds remain open. These obstructions do not separate $\gamma$ from $1/2$.
