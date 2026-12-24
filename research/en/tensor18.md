> [中文](../tensor18.md) | English

# 18A: Dwork Frobenius Orbits on $\operatorname{Sym}^d(E_\gamma^\vee)$, Exact Smith Invariants, and a Transcendence Framework

This paper upgrades the two-dimensional Dwork Frobenius orbit analysis of [06A](../local06.md) and [06C](../tensor06.md) from rationality ($d=1$) to **arbitrary algebraic degree $d\ge 1$** on the dual symmetric powers $\operatorname{Sym}^d(H_{\mathrm{dR}}^\vee)$, proves an exact closed-form combinatorial formula for all $p$-adic Smith invariants of $\mathcal O_d(\widetilde P;F_p)$ at every good prime (including Wilson primes), and sharply delineates the global comparison hypothesis required to lift this rank discrepancy into a transcendence proof for $\gamma$. All finite verifications are executed in [tensor18.py](../tensor18.py) with output archived in [tensor18.txt](../tensor18.txt).

## 1. Setup and Dual Symmetric-Power Action

Following [06A](../local06.md) and [06C](../tensor06.md), for each prime $p$ let
$$
F_{\infty,p}=\begin{pmatrix}1&(p-1)\gamma\\0&p\end{pmatrix},\qquad
F_p=\begin{pmatrix}1&B_p\\0&p\end{pmatrix},
$$
where $B_p=-p\Gamma_p'(0)=p\,C_p(0)\in p\mathbb Z_p$. Set the fixed Frobenius slopes
$$
c_\infty=\gamma,\qquad c_p=\frac{B_p}{p-1}\in p\mathbb Z_p,\qquad w_p:=v_p(c_p)=v_p(B_p).
$$
By [06A](../local06.md), every non-Wilson prime $p\ge 5$ has $w_p=1$; moreover, [local06.csv](../local06.csv) certifies $w_2=1$ and $w_p=2$ at $p=3$ and at the Wilson primes $p=5,13$ (in particular $c_p\ne 0$).

For any nonzero integer polynomial of degree $d\ge 1$,
$$
P(X)=\sum_{m=0}^d a_m X^m\in\mathbb Z[X]\qquad(a_0 a_d\ne 0),
$$
let $\widetilde P(X,Y)=\sum_{m=0}^d a_m X^m Y^{d-m}\in\operatorname{Sym}^d(H_{\mathrm{dR}}^\vee)$ be its homogenization. Under the dual pullback
$$
F_v^*(X)=X+(p-1)c_v Y,\qquad F_v^*(Y)=pY\qquad(v\in\{\infty,p\}),
$$
define the $(d+1)\times(d+1)$ dual orbit matrix
$$
\mathcal O_d(\widetilde P;F_v)
=\bigl[\widetilde P,\ F_v^*\widetilde P,\ \ldots,\ (F_v^*)^d\widetilde P\bigr]
$$
with columns expressed in the standard integral monomial basis $(X^m Y^{d-m})_{0\le m\le d}$.

## 2. Archimedean Rank Drop and $p$-Adic Full-Rank Smith Theorem

Introduce the eigenbasis $u=X-c_v Y$, $y=Y$, on which $F_v^*(u)=u$ and $F_v^*(y)=py$. Taylor expansion gives
$$
\widetilde P(u+c_v y,y)
=\sum_{m=0}^d \beta_{d-m}(v)\,u^m y^{d-m},\qquad
\beta_{d-m}(v):=\frac{P^{(m)}(c_v)}{m!}=\sum_{r=m}^d\binom rm a_r c_v^{r-m},
$$
so $(F_v^*)^j\widetilde P=\sum_{m=0}^d \beta_{d-m}(v)p^{j(d-m)}u^m y^{d-m}$ for $0\le j\le d$. At $v=p$, since $c_p\in p\mathbb Z_p\subset\mathbb Z_p$, the basis change $X=u+c_p y,\ Y=y$ lies in $\mathrm{SL}_2(\mathbb Z_p)$, and its $d$-th symmetric power $\operatorname{Sym}^d\bigl(\begin{smallmatrix}1&c_p\\0&1\end{smallmatrix}\bigr)$ is upper-triangular over $\mathbb Z_p$ with all diagonal entries equal to $1$, hence lies in $\mathrm{SL}_{d+1}(\mathbb Z_p)$. **Consequently, the $p$-adic Smith invariants and determinant valuation of $\mathcal O_d(\widetilde P;F_p)$ in the original integral basis $(X^m Y^{d-m})$ are identical to those in the eigenbasis $(u^m y^{d-m})$.**

**Theorem 18A.1 (Archimedean rank drop and higher-power corank).** If $P(\gamma)=0$, then $\beta_d(\infty)=P(\gamma)=0$, so row $m=0$ vanishes identically in the eigenbasis and
$$
\operatorname{rank}\mathcal O_d(\widetilde P;F_{\infty,p})\le d.
$$
More generally, for every integer $k\ge 1$, $u^k\mid\widetilde P^k$ kills at least $k$ rows, yielding $\operatorname{corank}\mathcal O_{kd}(\widetilde P^k;F_{\infty,p})\ge k$.

**Theorem 18A.2 ($p$-Adic full rank and exact Smith invariants).** Let $p$ be a prime with $c_p\ne 0$ (set $w=v_p(c_p)\ge 1$) such that
$$
p>d,\qquad p>|a_r|\quad(0\le r\le d).
$$
For each $0\le m\le d$, put $r_*(m):=\min\{r\ge m:a_r\ne 0\}$ and $\varepsilon_{d-m}:=w\bigl(r_*(m)-m\bigr)$. Then:
1. Every coefficient $\beta_{d-m}(p)$ is strictly nonzero with exact $p$-adic valuation
   $$
   v_p\bigl(\beta_{d-m}(p)\bigr)=\varepsilon_{d-m}=w\bigl(r_*(m)-m\bigr).
   $$
2. The orbit matrix $\mathcal O_d(\widetilde P;F_p)$ has **full rank $d+1$** over $\mathbb Q_p$, and
   $$
   v_p\bigl(\det\mathcal O_d(\widetilde P;F_p)\bigr)
   =\binom{d+1}{3}+w\sum_{m=0}^d\bigl(r_*(m)-m\bigr).
   $$
3. Let $p^{s_0}\mid p^{s_1}\mid\cdots\mid p^{s_d}$ be the $p$-adic Smith invariants of $\mathcal O_d(\widetilde P;F_p)$ in the original integral basis $(X^m Y^{d-m})$. Setting $M_0=0$ and
   $$
   M_t:=\min_{\substack{K=\{k_0<\cdots<k_{t-1}\}\subseteq\{0,\ldots,d\}}}
   \left[\sum_{k\in K}\varepsilon_k+\sum_{i=0}^{t-2}(t-1-i)k_i\right]\qquad(1\le t\le d+1),
   $$
   we have the exact identity
   $$
   \boxed{s_{t-1}=M_t-M_{t-1}\qquad(1\le t\le d+1).}
   $$
   In particular, when all coefficients $a_m\ne 0$ ($\varepsilon_k\equiv 0$), $M_t=\binom t3$ and $s_k=\binom k2$, recovering and generalizing [06C](../tensor06.md).

**Proof.**
(1) Since $p>d$ and $p>|a_r|$, every nonzero $\binom rm a_r$ ($m\le r\le d$) is a $p$-adic unit. The terms in $\beta_{d-m}(p)=\sum_{r\ge m,\,a_r\ne 0}\binom rm a_r c_p^{r-m}$ have strictly increasing valuations $w(r-m)$, so the strong ultrametric inequality yields $v_p(\beta_{d-m}(p))=w(r_*(m)-m)$ and $\beta_{d-m}(p)\ne 0$.

(2) Re-indexing rows by $k=d-m\in\{0,\ldots,d\}$, the eigenbasis entries are $\beta_k(p)\,p^{jk}$. Factoring out $\beta_k(p)$ leaves the Vandermonde matrix $(p^{jk})$, whose determinant $\prod_{0\le i<j\le d}(p^j-p^i)$ has valuation $\sum_{0\le i<j\le d}i=\binom{d+1}{3}$. By $\mathrm{SL}_{d+1}(\mathbb Z_p)$-invariance, (2) follows.

(3) For any $t$-element row set $K=\{k_0<\cdots<k_{t-1}\}$ and column set $J=\{j_0<\cdots<j_{t-1}\}$, the Leibniz expansion of the $(K,J)$ minor is
$$
\Bigl(\prod_{k\in K}\beta_k(p)\Bigr)\sum_{\sigma\in S_t}\operatorname{sgn}(\sigma)\,p^{\sum_{i=0}^{t-1}k_i j_{\sigma(i)}}.
$$
Because both $k_i$ and $j_r$ are strictly increasing, the strict rearrangement inequality ensures that the reversing permutation $\sigma_0(i)=t-1-i$ attains the **unique strict minimum** exponent $\sum_{i=0}^{t-1}k_i j_{t-1-i}$. Hence the exact valuation of the $(K,J)$ minor is $\sum_{k\in K}\varepsilon_k+\sum_{i=0}^{t-1}k_i j_{t-1-i}$. For fixed $K$, since $k_i\ge 0$ and $j_r\ge r$, the minimum over $J$ is attained at $J=\{0,1,\ldots,t-1\}$ with value $\sum_{k\in K}\varepsilon_k+\sum_{i=0}^{t-2}(t-1-i)k_i$ (when $k_0=0$ other column sets containing $0$ also achieve this minimum, without affecting the minimum value $M_t$). By the determinantal-divisor characterization of Smith normal form over $\mathbb Z_p$, $\sum_{i=0}^{t-1}s_i=M_t$, whence $s_{t-1}=M_t-M_{t-1}$. $\square$

**Remarks (edge cases and the $1/2$ control).**
* Theorem 18A.2 applies unconditionally to every non-Wilson prime $p>\max(d,|a_r|)$ (where $w=1$) and to any prime with certified $c_p\ne 0$ (e.g., Wilson primes $p=5,13$ where $w=2$). If a hypothetical prime had $c_p=0$ and some intermediate $a_m=0$, then $\beta_{d-m}=a_m=0$ would drop the rank (correcting a minor remark in Group A; see [18E](audit18.md)).
* For the $1/2$-control polynomial $P(X)=2X-1$ ($d=1$), at **every odd prime $p\ge 3$** (including $p=3$ and all Wilson primes, even without needing $c_p\ne 0$), $c_p\in p\mathbb Z_p$ gives $\beta_1(p)=2c_p-1\equiv -1\pmod p$ and $\beta_0(p)=2\in\mathbb Z_p^\times$, so the Smith exponents are $(0,0)$. At $p=2$, $\beta_1(2)=2c_2-1\equiv 1\pmod 2$ and $v_2(\beta_0(2))=1$, giving Smith exponents $(0,1)$. Thus $\mathcal O_1(\widetilde{2X-1};F_p)$ has **full rank $2$ at every single prime $p\ge 2$ without exception**.

## 3. Finite Verification Summary

[tensor18.py](../tensor18.py) loads [local06.csv](../local06.csv), lifts precision via [local06.py](../local06.py), computes exact $p$-adic Smith normal forms directly in the **original integral basis $(X^m Y^{d-m})$**, and confirms full rank for $2X-1$ across all 15 primes $2\le p\le 47$ as well as exact Smith tuples for five quadratic and cubic polynomials at non-Wilson ($w=1$) and Wilson ($w=2$) primes:

| Polynomial $P(X)$ | Missing terms | Non-Wilson ($p\in\{7,11,17,19\}$, $w=1$) | Wilson ($p\in\{5,13\}$, $w=2$) |
|---|---|---|---|
| $2X-1$ | none | $(0,0)$ ($p=2\to(0,1)$) | $(0,0)$ (all odd primes) |
| $X^2-X-1$ | none | $(0,0,1)$ | $(0,0,1)$ |
| $X^2-2$ | $a_1=0$ | $(0,0,2)$ | $(0,0,3)$ |
| $X^3+X^2-X+1$ | none | $(0,0,1,3)$ | $(0,0,1,3)$ |
| $X^3-X-1$ | $a_2=0$ | $(0,0,2,3)$ | $(0,0,2,4)$ |
| $X^3-2$ | $a_1=a_2=0$ | $(0,0,2,5)$ | $(0,0,3,7)$ |

Symbolic checks also verify $\det\mathcal O_d(\widetilde P;F_{\infty,p})=0$ when $P(\alpha)=0$ and $\operatorname{corank}\mathcal O_2(\widetilde{(X-\alpha Y)^2};F_{\infty,p})=2$.

## 4. Conditional Transcendence Corollary and Logical Boundary

**Conditional Proposition 18A.3 (Global equivariant comparison implies transcendence of $\gamma$).** Suppose that for any candidate nonzero polynomial $P\in\mathbb Z[X]$ with $P(\gamma)=0$ and some prime $p$ satisfying Theorem 18A.2, there exist a finite-dimensional $\mathbb Q$-vector space $V$, a $\mathbb Q$-linear operator $T$ (or semigroup action), and rank-preserving real and $p$-adic comparison isomorphisms realizing $\mathcal O_d(\widetilde P;F_{\infty,p})$ and $\mathcal O_d(\widetilde P;F_p)$ as the scalar extensions to $\mathbb R$ and $\mathbb Q_p$ of one common global orbit in $V$. Then the global orbit would simultaneously have rank $\le d$ (Theorem 18A.1) and rank $d+1$ (Theorem 18A.2), a contradiction; hence $\gamma$ must be transcendental.

**Strict logical boundary:** Theorems 18A.1–18A.2 are unconditional local theorems, but they do **not** by themselves prove irrationality or transcendence of $\gamma$. As proved in [18B](gevrey18.md) via a single pure-integer sequence working simultaneously across any finite set of primes $S$ and arbitrary degree $d$, archimedean rank drop coexisting with $p$-adic full rank produces no contradiction without an independently constructed cross-place comparison object.
