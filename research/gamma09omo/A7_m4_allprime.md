# A7 (member m4): all-prime asymptotics and why product formula does not remove lambda

Status: main valuation bounds and the global obstruction are **PROVEN** (modulo the standard Morita-Gamma facts recalled in bridge08/precision08); numerical checks are **VERIFIED computationally** only for the small cases listed at the end.

## 1. Setup and conventions

Let $N=n!$, $m=v_p(N)$ for a fixed prime $p$, $L=N^3$, $U_p(N)=N(1-1/p)$,
$$T_p(N)=\sum_{1\le j\le N,\ p\nmid j}\log_p j=\log_p\Gamma_p(N),\qquad
C_p(N)=-\frac{T_p(N)}{U_p(N)}.$$
Let $c_p=B_p/(p-1)=-p\Gamma_p'(0)/(p-1)$. Then $C_p(N)\to c_p$ as $N\to pN\to p^2N\to\cdots$ (bridge08), and
$$Z_N=C_p(N)+O_p(p^{\,2m+2})\quad(p\ge5),\qquad
Z_N=C_p(N)+O_2(2^{\,3m}),\quad Z_N=C_3(N)+O_3(3^{\,3m}).$$

### Lemma 1 (valuation of the Morita constant)
For every prime $p$, $v_p(c_p)\ge1$. (For almost all $p$, $v_p(c_p)=1$.)

**Proof.** For integer $k\ge0$, $\Gamma_p(pk)\equiv1\pmod p$: the units in each block of length $p$ multiply to $(p-1)!\equiv-1\pmod p$ (Wilson), and the sign $(-1)^{pk}$ cancels the number of blocks ($p$ odd; for $p=2$ the congruence is immediate). By density, $\Gamma_p(x)\equiv1\pmod p$ for all $x\in p\mathbb Z_p$. Expanding the analytic function on $p\mathbb Z_p$ shows $\Gamma_p'(0)\in\mathbb Z_p$. Hence $B_p=-p\Gamma_p'(0)\in p\mathbb Z_p$, while $p-1$ is a $p$-adic unit. ∎

### Lemma 2 (exact $p=2,3$ rate; audit)
For $p\in\{2,3\}$ and $m=v_p(N)\ge2$,
$$v_p\!\left(Z_N-c_p\right)=2m-1.$$
This is precision08, whose proof we checked: the pairing $j\leftrightarrow N-j$ and
$v_p\!\left(\sum_{a=1}^{p-1}a^2\right)=0$ for $p=2,3$ give
$v_p(T_p(pN)-pT_p(N))=3m-1$, hence $v_p(C_p(pN)-C_p(N))=2m-1$; successive $p$-multiplications increase the valuation by 2, the power-sum error is at least $3m$, and the $S_{2L}\mapsto U_p(N)$ replacement error is at least $3m$. Thus the first step determines the total valuation.

### Theorem 1 (uniform odd-prime bound)
For every prime $p\ge5$ and every $N$ divisible by $p^m$ (in particular $N=n!$, $n\ge p$),
$$v_p\!\left(Z_N-c_p\right)\ge 2m+1.$$
Moreover, equality is common (for example $p=7,11$ and $m=1,2$ in the tests below), so the bound is of the right order.

**Proof.** Put $A_i=\sum_{r=1}^{p-1}r^i$ and $R_i=\sum_{1\le b\le N,\ p\nmid b}b^{-i}$. Expanding $\log(1+rN/b)$ and using $2R_1=-\sum_{k\ge1}N^kR_{k+1}$ (the substitution $b\mapsto N-b$) gives
$$T_p(pN)-pT_p(N)=\sum_{i\ge2} c_iN^iR_i,\qquad
c_2=-\frac{p(p^2-1)}6,\quad
c_3=\frac{p(p-1)(p^2-p-3)}{12},\quad
c_i=-\frac{A_1}{2}+(-1)^{i-1}\frac{A_i}{i}.$$
For $p\ge5$, $v_p(c_2)=v_p(c_3)=1$, and for $i\ge4$, $v_p(c_i)\ge-v_p(i)$.

We need $v_p(R_2)\ge m$. Decompose $1\le b\le N=qp^m$ into $q$ blocks modulo $p^m$. Since $b^{-2}\equiv a^{-2}\pmod{p^m}$,
$$R_2\equiv q\sum_{\substack{1\le a\le p^m\\p\nmid a}}a^{-2}
\equiv q\sum_{a\in(\mathbb Z/p^m)^\times}a^2\equiv0\pmod{p^m}.$$
Here inversion is a permutation of the units, and the last congruence follows by induction on $m$: lifting $a=u+tp^{m-1}$ gives
$\sum_t(a)^2\equiv p u^2+O(p^m)\pmod{p^m}$ for $p\ge5$, while the base sum $\sum_{a=1}^{p-1}a^2=p(p-1)(2p-1)/6$ is divisible by $p$.

Now inspect the terms:
* $i=2$: $v_p(c_2N^2R_2)\ge1+2m+m=3m+1$.
* $i=3$: $v_p(c_3N^3R_3)\ge1+3m+0=3m+1$.
* $i\ge4$: $v_p(c_iN^iR_i)\ge im-v_p(i)$. For $i=4$ this is $4m\ge3m+1$; for $i\ge5$, elementary estimates $v_p(i)\le i-4$ and $im-v_p(i)\ge3m+1$ (the only equality case outside $i=4$ is $p=i=5,m=1$, and it also equals $4$).

Therefore $v_p(T_p(pN)-pT_p(N))\ge3m+1$. Since $v_p(pU_p(N))=m$,
$$v_p(C_p(pN)-C_p(N))\ge 2m+1.$$
At $N_r=p^rN$ the valuation $m$ is replaced by $m+r$, so successive differences have valuations at least $2(m+r)+1$; they increase strictly and their sum gives
$v_p(c_p-C_p(N))\ge2m+1$. Finally, the power-sum error contributes at least $2m+2$, and replacing $S_{2L}$ by $U_p(N)$ contributes
$v_p(T_p)+v_p(2LT_p+O(p^{6m+1}))-2v_p(U_p)\ge m+4m-2(m-1)=3m+2$ (using $v_p(T_p)\ge m$ for $p\ge5$). Hence $v_p(Z_N-c_p)\ge2m+1$. ∎

## 2. Consequences for $Q_{N,\lambda}$ and all-prime constraints

Recall $A_N\to\gamma$ in $\mathbb R$ and $v_p(A_N)\ge m$ for every fixed $p$ (bridge08). For $\lambda=u/v\in\mathbb Q$,
$$Q_{N,\lambda}=A_N+\lambda Z_N\longrightarrow\gamma\ (\mathbb R),\qquad
Q_{N,\lambda}\longrightarrow \lambda c_p\ (\mathbb Q_p),$$
and
$$v_p\!\left(Q_{N,\lambda}-\lambda c_p\right)\ge
\min\!\bigl(v_p(A_N),\ v_p(\lambda)+v_p(Z_N-c_p)\bigr).$$
Thus the finite-prime limit is known at every prime for every rational $\lambda$; mere simultaneous convergence at all places cannot distinguish the members of the family.

The following global obstruction shows that the usual product-formula route also cannot select a rational $\lambda$.

### Theorem 2 (no global rational normalization)
Assume $\gamma\ne0$ (known; e.g. $\gamma>0$). There is no $\lambda\in\mathbb Q$ and no $r\in\mathbb Q$ such that
$$r=\gamma\ \text{in }\mathbb R,\qquad r=\lambda c_p\ \text{in }\mathbb Q_p\ \text{for every prime }p.$$
Consequently the family cannot be normalized by requiring its real and all $p$-adic limits to come from one global rational number; the product formula has nothing to annihilate.

**Proof.** For $\lambda=0$, the finite limits are $0$ for every $p$, so $r=0\ne\gamma$ in $\mathbb R$. Let $\lambda\in\mathbb Q^\times$. For all sufficiently large $p$, $v_p(\lambda)=0$ because $|\lambda|_p=1$. Lemma 1 then gives
$v_p(r)=v_p(\lambda c_p)=v_p(c_p)\ge1$ for all sufficiently large $p$ (and if $c_p=0$ in $\mathbb Q_p$, then $r=0$ immediately). A nonzero rational has $v_p(r)=0$ for almost all $p$, so $r=0$, contradicting $r=\gamma\ne0$. ∎

### Why fixing one prime or asking for integrality is not a canonical substitute
* Requiring $\lambda c_p\in\mathbb Z_p$ for all $p$ holds for every $\lambda\in\mathbb Z$ (Lemma 1), so it does not determine $\lambda$.
* Requiring $v_p(\lambda c_p)=0$ for almost all $p$ is impossible for any rational $\lambda$: for large $p$, $v_p(\lambda)=0$ and $v_p(c_p)\ge1$.
* Fixing $p=p_0$ by $\lambda c_{p_0}=1$ would require $\lambda=1/c_{p_0}\in\mathbb Q$; this is not a rational formula and is not known (and cannot be assumed) for the $p$-adic number $c_{p_0}$. It is also not invariant under the other primes.
* The elementary product formula for each rational $Q_N$ is an identity and therefore imposes no condition on $\lambda$. Taking limits termwise is invalid: the p-adic limits are $\lambda c_p$, which have $v_p\ge1$ at almost all primes, so any would-be global rational value must vanish by the argument above.

### $p=2$ role
The $2$-adic error exponent $2m-1$ is two smaller than the odd-prime $p\ge5$ exponent $2m+1$ (and coincides with $p=3$). Thus $p=2$ is the dominant finite place in any height/product estimate, but dominance does not produce a global rational normalization: the $2$-adic limit is still $\lambda c_2$, and the obstruction of Theorem 2 applies at the tail of all large primes.

## 3. Numerical checks (finite only)

Using modular $p$-adic arithmetic for $T_p(pN)-pT_p(N)$ (enough precision to locate the valuation):
* $p=3$: $v_3=2$ for $m=1$, $5$ for $m=2$ ($=3m-1$).
* $p=5$: for $m=1$, values $4,4,5,6$ occur as $q=N/5$ varies (e.g. $q=1\mapsto6$, $q=2,3\mapsto4$); for $m=2$ (unit $q$) the value is $7$ ($=3m+1$). All are $\ge3m+1$.
* $p=7,11$: $v_p=4$ for $m=1$ and $7$ for $m=2$ ($=3m+1$).
These checks support the inequalities; they are not used as proofs.

## 4. Exact gaps / next step

The inequalities above are proved under the standard analyticity and reflection facts for Morita Gamma already cited in bridge08. The only unproved assertion in the requested direction is an arithmetic statement about the individual constants $c_p$ themselves (for example whether $c_p\in\mathbb Q$ for special $p$); nothing in the present data establishes such rationality. To remove $\lambda$ canonically one would need an additional normalization that is invariant under all places and does not amount to choosing a prime or assuming a rational relation among $\gamma$ and the $c_p$; Theorem 2 shows that the natural global-rational version is impossible, not merely unproved.
