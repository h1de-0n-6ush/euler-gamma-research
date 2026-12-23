# Coordinator check: p-adic error valuations for all primes

Status: PROVEN sketch extending precision08 from $p=2,3$ to all primes. Notation follows bridge08/precision08. Let $N=n!$, $m=v_p(N)$ and $B_p=-p\Gamma_p'(0)$.

Claim (proved lower bound):
$$v_p\!\left(Z_N-\frac{B_p}{p-1}\right)\ge
\begin{cases}
2m-1,&p=2,3,\\
2m+1,&p\ge5,
\end{cases}
\qquad (n\ \text{sufficiently large}).$$
For $p=2,3$ equality holds by precision08. For $p\ge5$ equality is not uniform in the unit part of $N$: the $i=2$ and $i\ge4$ terms in $T(pN)-pT(N)$ can have the same valuation and cancel (finite checks at $p=5$ show higher values), so only the lower bound is asserted here.

## Ingredients

Write $U=N(1-1/p)$, $v_p(U)=m-1$, and
$T(N)=\sum_{1\le j\le N,\ p\nmid j}\log_p j$.
As in precision08,
$$S_{aL}=U+aL\,T(N)+O(p^{6m+1})\quad(a=1,2),\qquad C_N=-\frac{T(N)}{U},$$
with $v_p(Z_N-C_N)\ge2m+1$ (and even stronger cancellation is harmless).
Set
$$R_i=\sum_{1\le j\le N,\ p\nmid j}j^{-i}.$$
Then
$$T(pN)-pT(N)
=\sum_{i\ge1}\frac{(-1)^{i-1}}i A_iN^iR_i,
\qquad A_i=\sum_{b=0}^{p-1}b^i.$$
Using $2R_1=-NR_2-N^2R_3-\cdots$ and $R_3\equiv0\pmod p$,
$$T(pN)-pT(N)=-\frac{p(p^2-1)}6N^2R_2+O(p^{3m+1})$$
for $p\ge5$; for $p=2,3$ the displayed coefficient is a $p$-adic unit and the estimate is the one in precision08.

## Valuation of R_2

Periodicity modulo $p^m$ and inversion of units give
$$R_2\equiv \frac{N}{p^m}\sum_{1\le j\le p^m,\ p\nmid j}j^2
\pmod{p^m}.$$
For $p=2,3$, the unit sum has valuation $m-1$; for $p\ge5$,
$$\sum_{1\le j\le p^m,\ p\nmid j}j^2
=\sum_{1\le j\le p^m}j^2-p^2\sum_{1\le j\le p^{m-1}}j^2
=\frac{p^m(p^m+1)(2p^m+1)}6+O(p^{m+1})$$
has valuation exactly $m$ because $6$ is a $p$-adic unit. Hence
$$v_p(R_2)=\begin{cases}m-1,&p=2,3,\\ m,&p\ge5.\end{cases}$$

Therefore
$$v_p\!\left(C_{pN}-C_N\right)
=v_p\!\left(\frac{T(pN)-pT(N)}{pU}\right)
=\begin{cases}
(2m+m-1)-(1+m-1)=2m-1,&p=2,3,\\
(1+2m+m)-(1+m-1)=2m+1,&p\ge5.
\end{cases}$$
Since $v_p(C_{p^{k+1}N}-C_{p^kN})$ strictly increases with $k$, the first difference dominates the geometric limit and determines the valuation of $C_N-B_p/(p-1)$. Combining with $v_p(Z_N-C_N)\ge2m+1$ gives the claim (for $p=2,3$ this reproduces precision08).
