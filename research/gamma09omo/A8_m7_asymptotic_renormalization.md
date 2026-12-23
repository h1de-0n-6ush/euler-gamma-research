# A8 (member m7): Asymptotic renormalization and the lambda-torsor

**Status labels:** The asymptotic expansion and its consequences for rational coefficient normalization are PROVEN. The height statement is PROVEN (elementary denominator estimate). Statements about odd zeta irrationality beyond ζ(3) are labeled OPEN/CONDITIONAL.

## 1. Main theorem (exact expansion)

Let $N\ge 2$, $L=N^3$, $S_t=\sum_{j=1}^N j^t$, and
$$A_N=\sum_{j=1}^N\frac{N}{1+jN}-\sum_{k=1}^{N^2}\frac1k\Bigl(\frac{N}{N+1}\Bigr)^k,\qquad
Z_N=\frac{S_L/S_{2L}-1}{L}.$$
Then
$$\boxed{\;Z_N=-\frac1{N^3}+\varepsilon_N,\qquad 0\le \varepsilon_N\le 2N^{-N^3-3},\;}$$
and
$$\boxed{\;A_N=\gamma+\frac{a_1}{N}+\frac{a_2}{N^2}+\frac{a_3}{N^3}+\frac{a_4}{N^4}+O(N^{-5}),\;}$$
with
$$a_1=-\Bigl(\zeta(2)+\frac12\Bigr),\quad
a_2=\frac{17}{12}+\zeta(3),\quad
a_3=-\Bigl(\frac56+\zeta(4)\Bigr),\quad
a_4=\zeta(5)-\frac{3}{40}.$$
Consequently, for every fixed rational (indeed bounded real) $\lambda$,
$$\boxed{\;Q_{N,\lambda}=A_N+\lambda Z_N
=\gamma+\frac{a_1}{N}+\frac{a_2}{N^2}+\frac{a_3-\lambda}{N^3}+\frac{a_4}{N^4}+O(N^{-5}).\;}$$
The exponentially small $\varepsilon_N$ is absorbed into $O(N^{-5})$.

### Proof of the $Z_N$ estimate

Put $T_t=\sum_{j=1}^N (j/N)^t$. Then $S_t=N^tT_t$ and
$$\frac{S_L}{S_{2L}}=N^{-L}\frac{T_L}{T_{2L}}.$$
The $j=N$ term gives $T_t\ge1$; for $j<N$, $(j/N)^L\le(1-1/N)^{N^3}\le e^{-N^2}$. Hence
$1\le T_L/T_{2L}\le 1+Ne^{-N^2}\le2$ for $N\ge2$. Therefore
$$Z_N=\frac{N^{-L}T_L/T_{2L}-1}{L}
=-\frac1{N^3}+\frac{N^{-L}}{L}\frac{T_L}{T_{2L}},$$
which gives the claimed bound. (Numerically $N^3Z_N+1=N^{-L}T_L/T_{2L}$; e.g. at $N=5$ it is $4.2535\times10^{-88}$.)

### Proof of the $A_N$ expansion

Write $A_N=X_N-Y_N$ with
$$X_N=\sum_{j=1}^N\frac{N}{1+jN},\qquad
Y_N=\sum_{k=1}^{N^2}\frac1k\Bigl(\frac{N}{N+1}\Bigr)^k.$$
Expanding $N/(1+jN)=\sum_{r\ge0}(-1)^rN^{-r}j^{-r-1}$ and truncating at $r=4$ gives
$$X_N=H_N-N^{-1}H_N^{(2)}+N^{-2}H_N^{(3)}-N^{-3}H_N^{(4)}+N^{-4}H_N^{(5)}+O(N^{-5}),$$
where $H_N^{(s)}=\sum_{j=1}^Nj^{-s}$. Euler--Maclaurin yields
$$\begin{aligned}
H_N&=\log N+\gamma+\frac1{2N}-\frac1{12N^2}+\frac1{120N^4}+O(N^{-5}),\\
H_N^{(2)}&=\zeta(2)-\frac1N+\frac1{2N^2}-\frac1{6N^3}+O(N^{-4}),\\
H_N^{(3)}&=\zeta(3)-\frac1{2N^2}+\frac1{2N^3}-\frac1{4N^4}+O(N^{-5}),\\
H_N^{(4)}&=\zeta(4)-\frac1{3N^3}+\frac1{2N^4}+O(N^{-5}),\\
H_N^{(5)}&=\zeta(5)+O(N^{-4}).
\end{aligned}$$
Substitution gives
$$X_N=\log N+\gamma
+\Bigl(\frac12-\zeta(2)\Bigr)\frac1N
+\Bigl(\frac{11}{12}+\zeta(3)\Bigr)\frac1{N^2}
-\Bigl(\frac12+\zeta(4)\Bigr)\frac1{N^3}
+\Bigl(\zeta(5)-\frac{13}{40}\Bigr)\frac1{N^4}+O(N^{-5}).$$
For $Y_N$, with $x=N/(N+1)$,
$$-\log(1-x)=\log(N+1)=\log N+\frac1N-\frac1{2N^2}+\frac1{3N^3}-\frac1{4N^4}+O(N^{-5}),$$
while the tail $\sum_{k>N^2}x^k/k$ is $O((N+1)x^{N^2+1}/(N^2+1))=O(e^{-N})$ and hence $O(N^{-5})$. Subtracting gives the stated coefficients. ∎

Numerical check of $N^4(A_N-\gamma-a_1/N-a_2/N^2-a_3/N^3)\to a_4=0.9619277551433699\ldots$:

| $N$ | value | difference from $a_4$ |
|---|---|---|
| 10 | 0.9008834902506658 | $-0.0610442649$ |
| 20 | 0.9289154315992846 | $-0.0330123235$ |
| 40 | 0.9447321104763098 | $-0.0171956447$ |
| 80 | 0.9531485709834595 | $-0.0087791842$ |
| 160 | 0.9574916581086200 | $-0.0044360970$ |

## 2. Obstruction: the first lambda-sensitive coefficient is a transcendental torsor

The coefficients $a_1,a_2,a_3,a_4$ do not depend on $\lambda$. The first coefficient that $\lambda$ can change is the $N^{-3}$ coefficient $a_3-\lambda$. Now
$$a_1=-\Bigl(\frac{\pi^2}{6}+\frac12\Bigr),\qquad
a_2=\frac{17}{12}+\zeta(3),\qquad
a_3=-\Bigl(\frac56+\frac{\pi^4}{90}\Bigr).$$
By Lindemann--Weierstrass, $a_1$ and $a_3$ are transcendental; by Apéry's theorem, $\zeta(3)\notin\mathbb Q$, so $a_2\notin\mathbb Q$. Therefore:

**Corollary (PROVEN).** For every $\lambda\in\mathbb Q$:
1. The $N^{-1}$ and $N^{-2}$ coefficients of $Q_{N,\lambda}$ are irrational (indeed transcendental at $N^{-1}$) and independent of $\lambda$. No rational $\lambda$ can cancel them or make them rational.
2. The $N^{-3}$ coefficient satisfies $a_3-\lambda\notin\overline{\mathbb Q}$ for every $\lambda\in\mathbb Q$. Hence no rational $\lambda$ can make the first $\lambda$-sensitive coefficient zero, rational, or algebraic.
3. More generally, for any prescribed algebraic number $r$, the condition $a_3-\lambda=r$ forces $\lambda=a_3-r\notin\mathbb Q$. The achievable coefficients form the coset $a_3+\mathbb Q$, a $\mathbb Q$-torsor containing no algebraic point. Any selection of one point of this torsor is extra data equivalent to selecting $\lambda$.

Thus no asymptotic normalization rule that prescribes a rational/algebraic value for the first $\lambda$-sensitive coefficient can remove $\lambda$: the required $\lambda$ is necessarily transcendental. The rule "set the $N^{-3}$ coefficient to zero" has the unique solution $\lambda=a_3=-(5/6+\pi^4/90)\notin\mathbb Q$, so it lies outside the allowed rational parameter family.

**Remark (finite-N interpolation).** For fixed $N\ne M$, the rational number
$$\lambda_{N,M}=\frac{A_M-A_N}{Z_N-Z_M}$$
makes $Q_{N,\lambda_{N,M}}=Q_{M,\lambda_{N,M}}$. But as $N,M\to\infty$ with $M\sim N$, using $A_N-A_M\sim a_1(1/N-1/M)$ and $Z_N-Z_M\sim-(1/N^3-1/M^3)$,
$$\lambda_{N,M}\sim a_1\frac{N^2M^2}{N^2+NM+M^2}\sim \frac{a_1}{3}N^2\to\infty,$$
so this rational interpolation diverges and does not define a fixed parameter.

## 3. Height canonically selects lambda = 0, but kills the finite-place constants

Let $\operatorname{den}$ be the reduced positive denominator. From $LZ_N=S_L/S_{2L}-1$ and $S_{2L}/S_L=N^LT_{2L}/T_L\ge N^L/2$ one gets $\operatorname{den}(Z_N)\ge S_{2L}/S_L\ge N^{L-1}$ (this is the bound of bridge08). On the other hand, $A_N$ has denominator dividing
$$D_N=\Bigl(\prod_{j=1}^N(1+jN)\Bigr)\,(N+1)^{N^2}\,(N^2)!,$$
so $\log\operatorname{den}(A_N)\le\log D_N=O(N^2\log N)$.

For fixed nonzero $\lambda=u/v\in\mathbb Q^\times$, the identity $Z_N=(v/u)(Q_{N,\lambda}-A_N)$ gives
$$\operatorname{den}(Q_{N,\lambda})\ge \frac{\operatorname{den}(Z_N)}{|u|\operatorname{den}(A_N)},$$
hence
$$\log\operatorname{den}(Q_{N,\lambda})\ge (N^3-1)\log N-O(N^2\log N)-\log|u|.$$
For all sufficiently large $N$ this exceeds $\log\operatorname{den}(A_N)=O(N^2\log N)$.

**Corollary (PROVEN).** Among the fixed rational parameters $\lambda\in\mathbb Q$:
- $\lambda=0$ is the unique choice for which $\log\operatorname{den}(Q_{N,\lambda})=O(N^2\log N)$; it gives $Q_{N,0}=A_N$, with real limit $\gamma$ and all $p$-adic limits $0$.
- Every $\lambda\ne0$ has $\log\operatorname{den}(Q_{N,\lambda})\ge N^3\log N-O(N^2\log N)$ (super-polynomial cost) and produces the nonzero $p$-adic limits $\lambda B_p/(p-1)$.

So minimal denominator height canonically selects the point $\lambda=0$, but precisely this point discards the Morita constants $B_p$. The two desiderata — retaining nonzero finite-place constants and having a canonical rational selection — point to different ends of the affine family.

## 4. Varying the exponent $L=N^b$

The same proof gives, for fixed $b\ge1$,
$$Z_N^{(b)}:=\frac{S_{N^b}/S_{2N^b}-1}{N^b}=-N^{-b}+O(N^{-N^b-b}),$$
so
$$Q^{(b)}_{N,\lambda}=\gamma+\frac{a_1}{N}+\cdots+\frac{a_{b-1}}{N^{b-1}}+\frac{a_b-\lambda}{N^b}+O(N^{-(b+1)}).$$
Canceling the first $\lambda$-sensitive coefficient requires $\lambda=a_b$:
- $b=1$: $a_1=-(\pi^2/6+1/2)$ transcendental; no rational $\lambda$.
- $b=2$: $a_2=17/12+\zeta(3)$ irrational by Apéry; no rational $\lambda$.
- $b=3$: $a_3=-(5/6+\pi^4/90)$ transcendental; no rational $\lambda$.
- $b=4$: $a_4=\zeta(5)-3/40$; irrationality of $\zeta(5)$ is OPEN, so this case is CONDITIONAL on $\zeta(5)\notin\mathbb Q$.
- $b\ge5$: analogous irrationality of the corresponding odd zeta value is generally OPEN.

Thus changing $b$ does not remove the free parameter; it only shifts the first $\lambda$-sensitive order later, and the required rational cancellation becomes conditional/open rather than automatically available.

## 5. Scope and gaps

- PROVEN: the displays for $Z_N$, $A_N$, $Q_{N,\lambda}$, the irrationality/transcendence statements for $a_1,a_2,a_3$, the height comparison, and the $b=1,2,3$ cases of §4.
- CONDITIONAL/OPEN: irrationality of $a_4=\zeta(5)-3/40$ (equiv. $\zeta(5)\notin\mathbb Q$), and the analogous coefficients for $b\ge4$.
- NOT CLAIMED: nonexistence of an entirely different (non-asymptotic, non-height) construction that selects a rational $\lambda$; the theorem rules out coefficient-rationality renormalization and shows any nonzero $\lambda$ pays super-polynomial denominator height. It also does not determine whether $B_p$ itself is rational (a separate $p$-adic question).
- The strongest structural conclusion is the torsor statement: among asymptotic coefficients, $\lambda$ appears only as a translation of the transcendental number $a_3$, so the family has no algebraically distinguished rational point at the first order where $\lambda$ is visible.
