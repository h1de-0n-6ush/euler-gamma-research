> [中文](../gevrey18.md) | English

# 18B: Multi-Prime vs. Global Adelic Gevrey-1 Relation Lifting: Pure-Integer $\operatorname{Sym}^d$ Counterexamples, Rational Reduction, and Confluence Obstructions

This paper addresses **Gevrey-1 arithmetic relation lifting**, drawing a sharp boundary between simultaneous counterexamples over any finite set of primes $S$ and the global positive-radius $G$-function/adelic regime, and pinpointing how confluence breaks Siegel–Shidlovskii and André $E$-operator relation lifting. All exact rational arithmetic, $p$-adic valuations, and high-precision quadrature checks are archived in [gevrey18.py](../gevrey18.py) and [gevrey18.txt](../gevrey18.txt).

## 1. Simultaneous Multi-Prime Kernel $Z_S(t)$ for Any Finite Set of Primes $S$

[06B Section 3](../stokes06.md) constructed a single-prime counterexample depending on $p$. We prove that for **any** nonempty finite set of primes $S=\{p_1,\ldots,p_r\}$ with $M=\prod_{p\in S}p$, a **single $q$-independent integer sequence** breaks real-to-$q$-adic transfer simultaneously at every $q\in S$.

Taking the positive real branch on $[0,\infty)$, define
$$
h_p(t):=\left(\frac{1+p^{p+1}t}{1+pt}\right)^{1/p},\qquad
h_S(t):=\prod_{p\in S}h_p(t),\qquad
G_S(t):=e^t h_S(t)=\sum_{n=0}^\infty a_n^{(S)}\frac{t^n}{n!},
$$
$$
Z_S(t):=(M-1)-e^t h_S'(t)=(M-1)+G_S(t)-G_S'(t)=\sum_{n=0}^\infty z_n^{(S)}\frac{t^n}{n!}.
$$

**Theorem 18B.1 (Simultaneous multi-prime Gevrey-1 kernel).** For every nonempty finite set of primes $S$:
1. **Exact integrality:** $a_n^{(S)},z_n^{(S)}\in\mathbb Z$ for all $n\ge 0$, with $a_0^{(S)}=1$, $a_1^{(S)}=1+\sum_{p\in S}(p^p-1)$, $z_0^{(S)}=M-a_1^{(S)}$, and $z_n^{(S)}=a_n^{(S)}-a_{n+1}^{(S)}$ ($n\ge 1$).
2. **Vanishing archimedean Borel–Laplace sum:**
   $$
   \mathcal S_\infty(Z_S):=\int_0^\infty e^{-t}Z_S(t)\,dt=0.
   $$
3. **Simultaneous nonzero $q$-adic convergence for all $q\in S$:** For every $q\in S$ and $n\ge 0$,
   $$
   v_q\bigl(a_n^{(S)}\bigr)\ge\min_{0\le m\le n}\!\left(\left\lceil\frac m2\right\rceil+v_q\bigl((n-m)!\bigr)\right)
   \ge\min\!\left(\frac12,\frac1{q-1}\right)n-O_q(\log(n+2))\longrightarrow+\infty.
   $$
   Since the partial sums telescope exactly as $\sum_{n=0}^{N-1}z_n^{(S)}=M-a_N^{(S)}$, we have **simultaneously at every $q\in S$**:
   $$
   \boxed{\mathcal S_q(Z_S):=\sum_{n=0}^\infty z_n^{(S)}=M\ne 0\quad\text{in }\mathbb Q_q.}
   $$

**Proof.**
We prove (1) and (3) together via local-to-global integrality (noting $G_S=e^t\prod_{p\in S}h_p\ne\prod_{p\in S}(e^t h_p)$; Group C conflated these and falsely claimed $v_q(a_n^{(S)})\ge\lceil n/2\rceil$, refuted in [18E](audit18.md)).
* **For any $q\in S$:** Factor $G_S(t)=G_q(t)\cdot R_{S,q}(t)$, where $G_q(t)=e^t h_q(t)=\sum a_{m,q}t^m/m!$ and $R_{S,q}(t)=\prod_{p\in S\setminus\{q\}}h_p(t)=\sum b_k t^k$. By [06B §3](../stokes06.md), $a_{m,q}\in\mathbb Z$ with $v_q(a_{m,q})\ge\lceil m/2\rceil$. For every $p\in S\setminus\{q\}$, $1/p\in\mathbb Z_q$ implies $\binom{\pm 1/p}{k}\in\mathbb Z_q$, hence $R_{S,q}(t)\in\mathbb Z_q[[t]]$, so $v_q(k!b_k)\ge v_q(k!)$. Exponential convolution
  $$
  a_n^{(S)}=\sum_{m=0}^n\binom nm a_{m,q}\cdot\bigl((n-m)!\,b_{n-m}\bigr)
  $$
  immediately yields $a_n^{(S)}\in\mathbb Z_q$ and the exact valuation lower bound in (3). Legendre's formula $v_q(k!)=\frac{k-s_q(k)}{q-1}$ gives the linear rate $\min(\frac12,\frac1{q-1})n-O_q(\log(n+2))$.
* **For any $\ell\notin S$:** Each $1/p\in\mathbb Z_\ell$ gives $h_S(t)\in\mathbb Z_\ell[[t]]$, so $a_n^{(S)}=\sum_{k=0}^n\frac{n!}{(n-k)!}[t^k]h_S(t)\in\mathbb Z_\ell$.
* Hence $a_n^{(S)}\in\mathbb Q\cap\bigcap_p\mathbb Z_p=\mathbb Z$. Since $G_S'=G_S+e^t h_S'$, we have $Z_S=(M-1)+G_S-G_S'$, giving $z_0^{(S)}=M-a_1^{(S)}$, $z_n^{(S)}=a_n^{(S)}-a_{n+1}^{(S)}\in\mathbb Z$ ($n\ge 1$), and exact telescoping $\sum_{n<N}z_n^{(S)}=M-a_N^{(S)}\to M$.

(2) Along $[0,\infty)$, $h_S(0)=1$, $h_S(+\infty)=M$, and $h_S'(t)=O(t^{-2})$, so $\int_0^\infty e^{-t}Z_S(t)\,dt=(M-1)-\int_0^\infty h_S'(t)\,dt=0$. $\square$

[gevrey18.py](../gevrey18.py) verifies all integrality, telescoping, 30-digit real integrals, and valuation bounds for $S=\{2,3\},\{3,5\},\{2,3,5\}$, explicitly refuting the $\lceil n/2\rceil$ claim at $S=\{3,5\}$ ($v_3(a_1)=0<1$, $v_5(a_{44})=10<22$).

## 2. Single Pure-Integer Sequence $\operatorname{Sym}^d$ Counterexamples for Arbitrary Finite $S$

Combining [18A](tensor18.md) and Theorem 18B.1, we show that **a single purely integral sequence containing no irrational numbers in its definition, fed into one unified matrix formula at every place**, reproduces the full $\operatorname{Sym}^d$ rank discrepancy simultaneously across all $q\in S$.

**Theorem 18B.2 (Pure-integer multi-prime $\operatorname{Sym}^d$ counterexamples).** Let $S$ be any nonempty finite set of primes ($M=\prod_{p\in S}p$), and let $\alpha$ be either a positive rational $a/b$ ($a,b\in\mathbb Z_{>0}$, $\gcd(a,b)=1$, minimal polynomial $P(X)=bX-a$, $d=1$) or a positive radical $D^{1/d}$ ($D\ge 2$ integer with $P(X)=X^d-D$ irreducible over $\mathbb Q$, $d\ge 2$). Define $u(t)\in\mathbb Z[[t]]$:
* For any positive rational $a/b$ (in particular $r=1/2\mapsto\frac{1+t}{1+2t}$): $u(t)=\frac{1+at}{1+bt}\in\mathbb Z[[t]]$, with $u(0)=1$ and $u(+\infty)=a/b$;
* For $\alpha=D^{1/d}$: put $C_d:=d\prod_{p\mid d}p$ (so $C_2=4,C_3=9$) and $u(t)=\left(\frac{1+DC_d t}{1+C_d t}\right)^{1/d}$. For every prime power $p^e\parallel d$, $v_p(k!\,d^k)<k(e+1)=v_p(C_d^k)$, so $\binom{\pm 1/d}{k}C_d^k\in\mathbb Z$, giving $u(t)\in\mathbb Z[[t]]$ with $u(0)=1$ and $u(+\infty)=D^{1/d}$.

Choose $\xi\in\mathbb Z$ with $P^{(m)}(\xi)\ne 0$ for all $0\le m\le d$ (e.g. $\xi=0$ for $bX-a$, $\xi=1$ for $X^d-D$). Set
$$
U_S(t):=e^t u(t)h_S(t)=\sum_{n=0}^\infty d_n^{(S)}\frac{t^n}{n!},\qquad
K_S(t):=\bigl(1+U_S'(t)-U_S(t)\bigr)+\xi Z_S(t)=\sum_{n=0}^\infty k_n^{(S)}\frac{t^n}{n!}.
$$
Then:
1. Every $k_n^{(S)}\in\mathbb Z$ (a single pure-integer sequence with no irrational parameters), and
   $$
   \frac{1}{M}\mathcal S_\infty(K_S)=\alpha,\qquad
   \frac{1}{M}\mathcal S_q(K_S)=\xi\quad\text{simultaneously in }\mathbb Q_q\text{ for all }q\in S.
   $$
2. Plugging $\frac{1}{M}\mathcal S_v(K_S)$ into the **same unified matrix formula** at every place $v\in\{\infty\}\cup S$,
   $$
   F_{v,q}^*:=\begin{pmatrix}1&(q-1)\frac{1}{M}\mathcal S_v(K_S)\\0&q\end{pmatrix},
   $$
   gives $\operatorname{rank}\mathcal O_d(\widetilde P;F_{\infty,q}^*)\le d$ at $v=\infty$ while simultaneously attaining **full rank $d+1$** at every $q\in S$.

**Proof.** Since $u(t)\in\mathbb Z[[t]]$, absorbing $u$ into $R_{S,q}$ preserves $uR_{S,q}\in\mathbb Z_q[[t]]$ for every $q\in S$ and $uh_S\in\mathbb Z_\ell[[t]]$ for every $\ell\notin S$. Thus $d_n^{(S)}\in\mathbb Z$ and $v_q(d_n^{(S)})\to+\infty$ for all $q\in S$. For $W_S=1+U_S'-U_S$, $w_0=d_1^{(S)}$, $w_n=d_{n+1}^{(S)}-d_n^{(S)}$, $\sum_{n<N}w_n=d_N^{(S)}\to 0$ in $\mathbb Q_q$, and $\int_0^\infty e^{-t}W_S(t)\,dt=1+\int_0^\infty(uh_S)'=M\alpha$. Adding $\xi Z_S$ proves (1), and the eigenbasis formula of [18A](tensor18.md) gives (2). $\square$

[gevrey18.py](../gevrey18.py) verifies all integrality, simultaneous $3,5$-adic convergence, 28-digit direct Laplace quadrature, and exact $\operatorname{Sym}^d$ ranks for $S=\{3,5\}$ and $\alpha\in\{1/2,\sqrt2,2^{1/3}\}$.

## 3. Global Rational Borel Reduction and Adelic Radius Collapse

The branch points of $h_S(t)$ lie at $t=-1/p$ ($p\in S$), giving convergence radius $\min_{p\in S}1/p\to 0$ as $S$ expands over all primes. Thus $h_S$ cannot produce a positive-radius global $G$-function kernel. For rational Borel transforms, exact reduction modulo derivatives characterizes the quotient completely:

**Theorem 18B.3 (Unique rational Borel reduction modulo exact derivatives).** Let $\mathcal R_+=\{B\in\mathbb Q(t):B\text{ regular on }[0,\infty)\}$ and $\mathcal R_+^0=\{g\in\mathcal R_+:g(0)=0\}$. Then:
1. For every $g\in\mathcal R_+^0$, $R=(1-\partial_t)g$ satisfies $\int_0^\infty e^{-t}R(t)\,dt=g(0)=0$, and for every prime $p$ such that all poles $\alpha_j$ of $g$ satisfy $v_p(\alpha_j)\le 0$ (all but finitely many primes, and **all primes** when every $\alpha_j=-1/m_j$), $\sum_{n\ge 0}n![t^n]R(t)$ telescopes to $g(0)=0$ in $\mathbb Q_p$.
2. Every $B\in\mathcal R_+$ has a **unique** reduced representative modulo $(1-\partial_t)\mathcal R_+^0$:
   $$
   B(t)\equiv c_0+\sum_j\frac{c_j}{t-\alpha_j}\pmod{(1-\partial_t)\mathcal R_+^0}\qquad(\text{distinct }\alpha_j\in\mathbb C\setminus[0,\infty)).
   $$

**Proof.** (1) Integration by parts gives $\int_0^\infty e^{-t}(g-g')dt=-[e^{-t}g]_0^\infty=g(0)=0$; formally $n![t^n](g-g')=n!g_n-(n+1)!g_{n+1}$ telescopes to $-N!g_N$, which tends to $0$ in $\mathbb Q_p$ precisely when every pole $\alpha_j$ has $v_p(\alpha_j)\le 0$ (verified in [gevrey18.py](../gevrey18.py) where $\alpha=-2$ converges at $p=3,5,7$ and diverges at $p=2$). (2) Polynomials reduce via $\widetilde Q=\sum_{k\ge 0}P^{(k)}-Q(0)\in\mathcal R_+^0$, and higher poles $(t-\alpha)^{-k}$ ($k\ge 2$) via $g=\frac{1}{k-1}((t-\alpha)^{-(k-1)}-(-\alpha)^{-(k-1)})\in\mathcal R_+^0$. For uniqueness, if $c_0+\sum c_j/(t-\alpha_j)=(1-\partial_t)g$ with $g\in\mathcal R_+^0$, any pole of $g$ would produce a pole of order $\ge 2$ in $(1-\partial_t)g$, so $g$ is a polynomial; hence all $c_j=0$, $(1-\partial_t)g=c_0$ forces $g\equiv c_0$, and $g(0)=0$ forces $c_0=0,g\equiv 0$. $\square$

## 4. Confluence and the André $E$-Operator / $G$-Function Lifting Barrier

Summarizing the arithmetic Gevrey hierarchy (André 2000/2004, Beukers 2006, Fischler–Rivoal 2014/2023):

| Gevrey order | Prototype | Known relation lifting | Why it breaks at $\gamma$ and $e^zE_1(z)$ |
|---|---|---|---|
| Gevrey $-1$ ($E$-functions) | $1,e^{-z},\operatorname{Ein}(z)$ | Siegel–Shidlovskii / André–Beukers lifts **all** algebraic relations at ordinary algebraic points | $e^zE_1(z)\sim\sum(-1)^n n!w^{n+1}$ has factorial coefficients; not entire / not an $E$-function |
| Gevrey $0$ ($G$-functions) | $\sum b_n t^n$ (positive radius) | Chudnovsky / André / Galochkin gives weak global bounds at small points; no full lifting at $z=1$ | Confluence collides singularities into an irregular slope-$1$ singularity; no longer a $G$-operator |
| Gevrey $+1$ (divergent irregular) | $e^zE_1(z)$ (Laplace of $G$-function) | Sectorial Borel–Laplace multisummability & isolated Padé results; **no general lifting theorem** | Different sectors differ by exponentially flat terms; formal modules miss zero-end normalization |

**Exclusion boundary & open global test problem:** Under the Dwork parameter normalization of [06A](../local06.md) ($a=b-1/p$, $b\in\mathbb Z_p$), the genuine Dwork kernel $\Theta_a(x)=e^{x-ax^p}$ is an entire function of order $p$ with Artin–Hasse coefficient control, sharply distinguishing it from the accumulating algebraic branch points of $Z_S(t)$; yet regularity and coefficient control alone still do not produce an unconditional cross-place comparison. Whether there exists **any non-exact global positive-radius integer $G$-function $B(t)=\sum b_n t^n\in\mathbb Z[[t]]$ extending analytically along $[0,\infty)$ with $\int_0^\infty e^{-t}B(t)\,dt=0$ yet $\sum_{n\ge 0}n!b_n\ne 0\in\mathbb Q_p$ for infinitely many primes $p$** remains an open test problem.
