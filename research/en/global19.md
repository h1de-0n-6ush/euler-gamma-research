> [中文](../global19.md) | English

# 19B: Global Positive-Radius Integer $G$-Functions & Gevrey-1 Arithmetic Constraints: Exact $e^t$-Defect Duality, Automatic Integrality, and All-Primes Non-Holonomic Counterexamples

This note addresses Round 19 Priority 2, directly answering the open problem posed in [18B](gevrey18.md): once we forbid the accumulating-pole finite-$S$ counterexamples of [18B.2](gevrey18.md) and insist on **integer coefficients $B(t)\in\mathbb Z[[t]]$ + strictly positive convergence radius $R>0$ + subexponential analytic continuation along $[0,\infty)$ + Gevrey-1**, does a genuine global arithmetic obstruction emerge, and can it pass the $1/2$-litmus test? **This note does NOT prove that $\gamma$ or $\delta=eE_1(1)$ is irrational or transcendental.**

---

## 1. Exact Archimedean vs. $p$-Adic $e^t$-Defect Duality & $G$-Function Criterion

For $B(t)=\sum_{n=0}^\infty b_n t^n\in\mathbb Z[[t]]$, define $A_m:=\sum_{n=0}^m n!b_n$ ($A_{-1}=0$) and for each prime $p$ the $p$-adic factorial sum
$$\mathcal S_p(B):=\sum_{n=0}^\infty n!b_n=\lim_{m\to\infty}A_m\in\mathbb Z_p.$$
The equation $(1-\partial_t)g=B$ has a unique formal primitive vanishing at $0$, namely
$$g_0(t)=-\sum_{k=1}^\infty\frac{A_{k-1}}{k!}\,t^k\in t\mathbb Q[[t]].$$
When $R(B)>0$ and $B$ continues subexponentially along $[0,\infty)$, write $\mathcal S_\infty(B):=\int_0^\infty e^{-t}B(t)\,dt$.

### Theorem 19B.1 (Exact $e^t$-Defect Decomposition, Finite Valuation Certificates & Local Radii)

For every $B\in\mathbb Z[[t]]$ and every prime $p$:

1. **Exact $e^t$-defect decomposition (without double-series rearrangement):** In $\mathbb Q_p[[t]]$,
   $$g_0(t)=-\mathcal S_p(B)(e^t-1)+g_p^{\mathrm{int}}(t),\qquad g_p^{\mathrm{int}}(t):=\sum_{k=1}^\infty\Bigl(\sum_{n=k}^\infty\frac{n!}{k!}b_n\Bigr)t^k\in t\mathbb Z_p[[t]].$$
2. **Exact finite valuation certificate:** For every $N\ge 1$, $v_p(\mathcal S_p(B)-A_{N-1})\ge v_p(N!)$. Hence
   $$\mathcal S_p(B)\ne 0\iff \exists N\ge 1,\ v_p(A_{N-1})<v_p(N!),$$
   with $v_p(\mathcal S_p(B))=v_p(A_{N-1})$. In particular, $\mathcal S_p(B)\equiv A_{p-1}\pmod p$.
3. **Local exactness and exact $p$-adic radius:** Writing $c_k=[t^k]g_0=-A_{k-1}/k!$, the following are equivalent:
   - $\mathcal S_p(B)=0$;
   - $B=(1-\partial_t)h$ for some $h\in t\mathbb Z_p[[t]]$;
   - $R_p(g_0)\ge 1$ (every $c_k\in\mathbb Z_p$).

   Conversely, if $\mathcal S_p(B)\ne 0$ ($r=v_p(\mathcal S_p(B))$), then $v_p(c_k)=r-v_p(k!)$ whenever $v_p(k!)>r$, giving the exact radius $R_p(g_0)=p^{-1/(p-1)}$.
4. **Purely arithmetic characterization of global non-exactness:** Let $\mathcal P(B):=\{p:\mathcal S_p(B)\ne 0\}$. Then
   $$B\notin(1-\partial_t)(t\mathbb Z[[t]])\iff \mathcal P(B)\ne\varnothing.$$
5. **Complex radius and real tail:** If $R_\infty(B)>0$, then $R_\infty(g_0)=R_\infty(B)$; if additionally $\mathcal S_\infty(B)=0$ and $B$ is subexponential on $[0,\infty)$, then $g_0(x)=\int_0^\infty e^{-u}B(x+u)\,du$ is also subexponential on $[0,\infty)$.

### Theorem 19B.2 (Exact $G$-Function Criterion for $g_0$ & Absence of Radius-Product Contradiction)

Let $d_n$ be the least common denominator of $c_1,\dots,c_n$ and set
$$C_{\mathcal P}:=\sum_{p\in\mathcal P(B)}\frac{\log p}{p-1}\in[0,\infty].$$
Then $\lim_{n\to\infty}\frac{\log d_n}{n}=C_{\mathcal P}$. In particular, if $B\in\mathbb Z[[t]]$ is a $G$-function (D-finite with $R_\infty(B)>0$), then $g_0$ is automatically D-finite with $R_\infty(g_0)=R_\infty(B)>0$, and **$g_0$ is itself a $G$-function if and only if $C_{\mathcal P}<\infty$**.

* **Global obstruction audit:** This closes off any Bombieri–André or Chudnovsky product-of-radii contradiction:
  - if $C_{\mathcal P}=\infty$, $g_0$ violates the exponential $G$-denominator condition, so those theorems do not apply;
  - if $C_{\mathcal P}<\infty$, the product of small radii equals $\prod_{p\in\mathcal P}p^{-1/(p-1)}=e^{-C_{\mathcal P}}>0$, giving no contradiction.

---

## 2. Divisibility Lemma & Automatic Integrality of Rational and Algebraic Primitives

Because every $B\in\mathbb Z[[t]]$ has the formal primitive $g_0\in t\mathbb Q[[t]]$, "rational-exact" must mean $g\in\mathbb Q(t)$ (not merely $g\in\mathbb Q[[t]]$).

### Lemma 19B.3 ($p$-Adic Divisibility Lemma)

If $h\in t\mathbb Z_p[[t]]$ satisfies $(1-\partial_t)h\in p^a\mathbb Z_p[[t]]$ ($a\ge 1$), then $h\in p^a\mathbb Z_p[[t]]$.

**Proof:** Coefficient comparison yields $h_n\equiv(n+1)h_{n+1}\equiv\frac{(n+m)!}{n!}h_{n+m}\pmod{p^a}$, and $v_p((n+m)!/n!)\to\infty$. $\square$

### Theorem 19B.4 (Rational-Exact $\implies$ Integer-Exact; Algebraic Primitives Almost-Everywhere Integral)

1. **Rational primitives:** If $B\in\mathbb Q(t)\cap\mathbb Z[[t]]$ and $B=(1-\partial_t)g$ with $g\in\mathbb Q(t)$, $g(0)=0$, then necessarily $g\in\mathbb Z[[t]]$ and $\mathcal S_p(B)=0$ for **every prime $p$**. (Every pole $\alpha$ of $g$ of order $m$ produces a pole of $B$ of order $m+1$, forcing $|\alpha|_p\ge 1$ for all $p$, hence bounded $p$-adic denominators for $g$; Lemma 19B.3 applied to $p^A g$ then forces $g\in\mathbb Z_p[[t]]$ for every $p$.)
2. **One-binomial algebraic primitives:** If $g(t)=\lambda((1+at)^r-1)$ ($\lambda,a,r\in\mathbb Q$) satisfies $(1-\partial_t)g\in\mathbb Z[[t]]$, then $g\in\mathbb Z[[t]]$.
3. **General algebraic primitives:** If $g\in t\mathbb Q[[t]]$ is algebraic and $(1-\partial_t)g\in\mathbb Z[[t]]$, Eisenstein's theorem gives bounded $p$-adic denominators for all but finitely many primes $p$, so Lemma 19B.3 forces $g\in\mathbb Z_p[[t]]$ and $\mathcal S_p(B)=0$ for almost all primes (hence $C_{\mathcal P}<\infty$).

---

## 3. Unconditional Global Positive-Radius Non-Holonomic All-Primes Counterexample

Dropping the holonomic ($G$-operator) condition destroys global constraints across **every prime simultaneously**:

### Theorem 19B.5 ($R=1/2$ All-Primes Unit Non-Holonomic Counterexample)

There exists an explicit recursively constructed $B(t)=\sum_{k=0}^\infty c_k\phi(t)^k\in\mathbb Z[[t]]$ (with $\phi(t)=\frac{t}{1+t}$ and $c_k\in\{-3,\dots,3\}$) such that:

1. **Exact radius & natural boundary:** $R(B)=1/2$ with natural boundary $\operatorname{Re}t=-1/2$, hence $B(t)$ is **strictly non-holonomic**;
2. **Analytic continuation & linear growth:** $B(t)$ is holomorphic on the entire half-plane $\operatorname{Re}t>-1/2$ (containing $[0,\infty)$) with $|B(t)|\le 3(1+t)$ for all $t\ge 0$;
3. **Zero real Laplace integral:** $\mathcal S_\infty(B)=\int_0^\infty e^{-t}B(t)\,dt=0$;
4. **$p$-Adic unit at every prime:** $\mathcal S_p(B)\in\mathbb Z_p^\times$ (in particular nonzero, $C_{\mathcal P}=\infty$, and non-integer-exact) for **EVERY prime $p\ge 2$ simultaneously**.

The same mechanism produces a target-$1/2$ variant with $\mathcal S_\infty(B)=1/2$ and $\mathcal S_p(B)\not\equiv 1/2\pmod p$ for all odd primes $p$ (and odd unit at $p=2$).

**Proof:** Set $\mu_k:=\int_0^\infty e^{-t}\phi(t)^k\,dt>0$, so $\mu_0=1$, $\mu_1=1-\delta$, $\mu_2=2-3\delta$. By Arb ball arithmetic ([global19.py](../global19.py)), $\delta<\frac35$, giving $\mu_1/\mu_2=(1-\delta)/(2-3\delta)<2$; Cauchy–Schwarz makes $\mu_{k-1}/\mu_k$ monotonically decreasing, so $\mu_{k-1}/\mu_k<2$ for all $k\ge 2$. By Wilson's theorem, $W_{p-1}^{(p)}:=\mathcal S_p(\phi^{p-1})\equiv(p-1)!\equiv -1\pmod p$. Starting from $c_0=1,c_1=-2$ ($|r_1|=2\delta-1<2\mu_1$, $\mathcal S_2\equiv 1\pmod 2$), inductively maintain $|r_k|\le 2\mu_k$: since $|r_{k-1}/\mu_k|<4$, the set $\{v\in\{-3,\dots,3\}:|r_{k-1}/\mu_k+v|\le 2\}$ always contains **at least two** integers.
- When $k+1=p$ is prime, avoid the unique residue making $\mathcal S_p\equiv 0\pmod p$ (later terms have $p\mid n!$ and preserve $\mathcal S_p\bmod p$).
- When $k+1$ is composite, pop the earliest pending pair $(s_0,P)\in\mathbb Z_{\ge 0}\times\mathbb Z_{\ge 1}$ with $s_0+P\le k$ and force $c_k\ne c_{k-P}$.

Thus $\mathcal S_\infty(B)=\lim r_k=0$, $|B(t)|\le 3(1+t)$ on $[0,\infty)$, and the bounded integer sequence $(c_k)$ is **not eventually periodic**. By Fatou's lemma, $H(w)=\sum c_k w^k$ is non-rational; by the Pólya–Carlson theorem, $|w|=1$ is a natural boundary of $H(w)$; pulling back via $w=\phi(t)$ yields the natural boundary $\operatorname{Re}t=-1/2$, $R(B)=1/2$, and non-holonomicity. $\square$

> **Elementary $R=1/3$ Fredholm-gap variant & Radius Ceiling (`U2 m1`):** Avoiding Pólya–Carlson altogether, $F(t)=f(t/(1+2t))$ ($f(z)=\sum z^{2^j}$, natural boundary directly from $f(z)=z+f(z^2)$ at dyadic roots of unity) calibrated by $H_m(t)=t^m/(1+t)^{m+1}$ yields an elementary non-holonomic example with $R=1/3$, $O((1+t)^3)$ growth, $\mathcal S_\infty=0$, and $\mathcal S_{p_k}\equiv 1\pmod{p_k}$ for infinitely many primes. Furthermore, Pólya–Carlson enforces a **radius ceiling**: any non-holonomic $B\in\mathbb Z[[t]]$ continuing past $t=1$ necessarily satisfies $0<R<1$.

---

## 4. One-Pole Circularity, $1/2$-Litmus Audit, and Transcendence Disjunction for $(\delta^{(1)},\delta^{(2)},\delta^{(4)})$

### Proposition 19B.6 (One-Pole Circularity & $B_{1/2}$ Litmus)

For integers $c,m$ ($m\ne 0$), $B_{c,m}(t)=c+\frac{m}{1+t}\in\mathbb Z[[t]]$ ($R=1$, bounded on $[0,\infty)$) has a simple pole and is therefore unconditionally non-rational-exact and non-integer-exact, with $\mathcal S_\infty(B_{c,m})=c+m\delta$ and $\mathcal S_p(B_{c,m})=c+m\delta_p$. Thus a zero-Laplace member exists in this minimal one-pole family **if and only if $\delta=eE_1(1)\in\mathbb Q$ (OPEN)**.

For $B_{1/2}=1-\frac{2}{1+t}$: elementary $e^t>1+t$ gives $\delta>\frac12$, so $\mathcal S_\infty(B_{1/2})=1-2\delta<0$; sharply at $p=2$, $\delta_2\equiv 4\pmod 8$ ($v_2(\delta_2)=2$) and $\mathcal S_2(B_{1/2})=1-2\delta_2\equiv 1\pmod 8$. Counterfactually, $\delta=1/2$ would refute "$\mathcal S_\infty=0\implies\forall p,\ \mathcal S_p=0$" (though not almost-all-primes or $C_{\mathcal P}<\infty$ rules).

### Proposition 19B.7 (Unconditional Transcendence Disjunction for $(\delta^{(1)},\delta^{(2)},\delta^{(4)})$)

Writing $\delta^{(m)}:=e^{1/m}E_1(1/m)$, the seven $E$-functions $(1,e^{-z},e^{-z/2},e^{-z/4},\operatorname{Ein}(z),\operatorname{Ein}(z/2),\operatorname{Ein}(z/4))$ are linearly independent over $\mathbb C(z)$ and solve a first-order system. By refined Siegel–Shidlovskii (Beukers 2006), their values at $z=1$ are $\overline{\mathbb Q}$-linearly independent. Since $\log 1-2\log\frac12+\log\frac14=0$, both $\gamma$ and $\log 2$ cancel in
$$\operatorname{Ein}(1)-2\operatorname{Ein}(1/2)+\operatorname{Ein}(1/4)=\delta^{(1)}e^{-1}-2\delta^{(2)}e^{-1/2}+\delta^{(4)}e^{-1/4},$$
proving unconditionally that **at least one of $\delta^{(1)},\delta^{(2)},\delta^{(4)}$ is transcendental**.

### Boundary for $\gamma-1/2$

The kernel $H(t)=\frac{1}{1-e^{-t}}-\frac1t-\frac12=\frac12\coth\frac t2-\frac1t$ satisfies $R=2\pi$, boundedness and positivity on $[0,\infty)$, and $\mathcal S_\infty(H)=\gamma-\frac12>0$, yet is non-integral ($[t]H=1/12$) and non-holonomic (poles $2\pi i\mathbb Z\setminus\{0\}$). **Core open question:** Does there exist ANY non-integer-exact positive-radius **holonomic integer $G$-function** $B\in\mathbb Z[[t]]$ with subexponential continuation on $[0,\infty)$ satisfying $\mathcal S_\infty(B)=0$ (or $\mathcal S_\infty(B)=\gamma-1/2$)?

All certificates are verified in [global19.py](../global19.py) and [global19.txt](../global19.txt) (`python replay.py connection`), including $N=100$ construction certifying all $25$ primes $p\le 97$ and $74$ composite-step period diagonalizations.
