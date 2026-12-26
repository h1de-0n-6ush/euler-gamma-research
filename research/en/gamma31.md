> [中文](../gamma31.md) | English

# Round 31 — Mixed truncations and the rank of Stirling tower relations

**Irrationality remains open.** The project initiator proposed the radius test and the falling-factorial congruence now in [30D](gamma30.md). A–B use 30F, C uses the explicit sums in 30D, and D proves a rank version of the 30E bounds independently. No priority claim.

## 31A–B. Ordinary convergence and mixed rational truncations [proved obstruction]

Fix $r\in\mathbb Q$. For $F_r(z)=\sum_{i\ge1}(H_i-r)z^i/i!$ and $v_p(p)=1$ we have $v_p(H_i)\ge-\lfloor\log_p i\rfloor$ with equality at $i=p^k$ by a unique minimal term, unchanged by subtracting $r$ for large $k$. Legendre's formula gives radius $\rho_p=p^{-1/(p-1)}$ over $\mathbb C_p$. At $|z|_p=\rho_p$ the indicated terms have valuation $1/(p-1)-k$. The inverted series $\sum(-1)^i i!z^{-i}$ converges only for $|z|_p>\rho_p$, with boundary valuations $-s_p(i)/(p-1)$ for base-$p$ digit sum $s_p$. This concerns the original series only.

Put $E_n(r)=\sum_{i=1}^n(H_i-r)/i!$, $A_n=n!\sum_{i=0}^n1/i!$, $B_N(z)=\sum_{i=0}^N i!\binom Ni^2z^i$, $B_N=B_N(1)$, $U_N=[B_N(z)\sum(-1)^i i!z^i]_{<N}(1)$. Set
$$
X_{n,N}=E_n(r)-r-U_N/B_N,\qquad x=e(\gamma-r).
$$
Except for at most one index in each sufficiently large block $2^k\le n<2^{k+1}$, simultaneously for all $N\ge1$,
$$
v_2(X_{n,N})=-v_2(n!)+\min(0,v_2(A_n)-k).
$$

**Proof.** Let $C_n=A_n H_n-n!E_n(0)$. Then $C_0=0,C_n=nC_{n-1}+A_{n-1}$, so $C_n$ has the parity of $n$ and $A_n=nA_{n-1}+1$ the opposite parity. We have
$$
n!(E_n(r)-r)=A_n(H_n-r)-C_n .
$$
On the block $v_2(H_n-r)=-k$. If $v_2(A_n)<k$ the first term dominates. If larger then $n$ is odd and the second dominates. Equality is possible only once. Indeed $A_n\bmod 2^k$ is represented by $\sum_{j=0}^{2^k-1}t^{\underline j}$ at $n$. These polynomials are compatible as functions. Modulo 2 the only root is odd. At odd arguments for truncation length at least four the terms $j=1,2,3$ each have odd derivative and later terms contain two even factors before differentiation. Taylor expansion of the next polynomial at $n,n+2^k$ gives a unique lift. Finally $B_N$ is odd for even $N$ and 2 modulo 4 for odd $N$ (keep $i\le3$ and use equal parity of $\binom N2,\binom N3$ for odd $N$). Thus $v_2(U_N/B_N)\ge-1$ as needed.

**Real comparison.** If $N=N(n)\to\infty$ and $\limsup 4\sqrt N/n<\log 2$, then on those nonexceptional indices
$$
\operatorname{den}(X_{n,N})\,|X_{n,N}-x|\to\infty.
$$
The [Euler Padé remainder](https://arxiv.org/abs/1703.02633) (also Round 27 by Rodrigues integration by parts) gives
$$
\delta-U_N/B_N=\frac{N!}{B_N}\int_0^\infty e^{-t}\frac{t^N}{(1+t)^{N+1}}\,dt.
$$
Restrict to $[\sqrt N,\sqrt N+1]$ and use $\log(1+1/t)\le1/t$ to bound the integral below by $e^{-2\sqrt N-O(\log N)}$. Also $B_N/N!=\sum_j\binom Nj/j!\le e^{2\sqrt N}$ by multiplying two exponential series. The remainder tends to zero by dominated convergence. Since $F_r(1)-E_n(r)=O_r(\log(n+2)/(n+1)!)$, the error is eventually positive and at least $e^{-4\sqrt N-O(\log N)}/2$. Now use $v_2(n!)=n-O(\log n)$. In particular for $\gamma=r$ this fails to give small nonzero integers.

**Primitive normalization.** For the direct approximant $Y=(E_n(0)-U_N/B_N)/(A_n/n!)$, the valuation becomes $-\max(k,v_2(A_n))$ off the exceptional index. The factorial loss cancels. The previous exponential lower bound does not transfer. The numerator of $Y-\gamma$ before dividing by $A_n/n!$ is the Padé remainder minus $\sum_{i>n}(H_i-\gamma)/i!$, still eventually positive in this range. Section 31V treats other primes for linearly bounded orders of bounded multiplicity. Replacing the target by $1/2,\sqrt2,\sqrt[3]2$ leaves denominators unchanged and errors bounded away from zero since $1/2<\gamma<1$ by integral bounds at 10. The implication $\mu(\delta)>2\Rightarrow\gamma\notin\mathbb Q$ follows by rational translation from [30F](gamma30.md). Its premise remains open.

### 31T. All sufficiently large indices via 3 [proved]

The exceptional dyadic class need not be resolved. For every fixed rational $r$, all sufficiently large $n$ and **all** $N\ge1$,
$$
v_3(X_{n,N})=v_3(H_n)-v_3(n!),\qquad v_3(Y)=v_3(H_n).
$$
Indeed $A_n$ modulo 3 cycles through $1,2,2$ and $B_N\equiv1+N^2+2\binom N2^2$ cycles through $1,2,1$ starting at zero. Both are units. For completeness, the [known harmonic numerator result](https://iris.unito.it/bitstream/2318/1622121/1/padicharm.pdf) $J_3=\{2,7,22\}$ follows from $H_{3a+b}=H_a/3+u$, $u\in\mathbb Z_3$, $0\le b<3$. From any nonpositive finite valuation the next valuation drops by exactly one. For parents $0,2,7,22$ the child residues modulo 3 are respectively $(0,1,0),(2,0,2),(2,0,2),(1,2,1)$. Ignoring leading zeros, every ternary path reaches a unit within four digits, hence $v_3(H_n)=-\lfloor\log_3 n\rfloor+O(1)$. In the identity for $n!(E_n(r)-r)$ the first term now dominates uniformly. The Padé fraction is 3-integral, proving both formulas.

Consequently the cleared error for $X$ diverges on the **whole** sequence when $N\to\infty$ and $\limsup 4\sqrt N/n<(\log3)/2$. Away from the possible dyadic exceptions the threshold increases to $\log2+(\log3)/2$ by multiplication of the two coprime denominator factors. In contrast, $Y$ has only order $n$ in its 3-part of the denominator. Combining both exact valuations gives $\operatorname{den}(Y)\gg n^2$ off the dyadic exception. This polynomial floor alone cannot beat a root-exponential error when $N=n$. The argument would work with any 3-integral rational substitute for the Padé fraction on the local side. Its real estimate specifically uses the Padé remainder.

## 31V. Reduced denominators after normalization [proved obstruction]

Suppose $N=N(n)\ge1$ grows to infinity, $N(n)=O(n)$ and the number of preimages of each value is uniformly bounded (in particular $N=n$). On a set of indices of natural density one,
$$
\log\operatorname{den}Y\ge(1-o(1))n,\qquad
\operatorname{den}(Y)|Y-\gamma|\ge\exp((1-o(1))n).
$$
For each fixed $\varepsilon>0$, at most $O_\varepsilon(X^{2/3})$ indices in $[X,2X)$ have $\log\operatorname{den}Y<(1-\varepsilon)n$. This does not rule out sparse subsequences.

**Proof.** For any odd prime $p$, both $A_n$ and $B_n$ are periodic modulo $p$ with period dividing $p$. Use the falling factorial sum and truncate the binomial sum before index $p$. Each has $O(p^{2/3})$ zeros in one period. For $A$, given a zero at $s$, iteration to $s+h$ leaves a monic polynomial in $s$ of degree $h-1$. For $B$,
$$
B_{s+1}=2(s+1)B_s-s^2B_{s-1},\quad B_0=1,\quad B_1=2.
$$
Indeed $B_s/s!=\sum_j\binom sj/j!$ has generating function $(1-z)^{-1}\exp(z/(1-z))$, giving the recurrence by differentiation. For a zero $1\le s<p$, the next value is nonzero by backward induction. Dividing $B_{s+h}$ modulo $p$ by this next value gives polynomials $D_1=1,D_2=2(s+2)$ and
$D_{h+1}=2(s+h+1)D_h-(s+h)^2D_{h-1}$.
Their leading coefficients are **$h$**, by the recurrence $b_{h+1}=2b_h-b_{h-1}$. Hence for $1\le h<p$ the degree is $h-1$. For either sequence, at most $h-1$ consecutive zero pairs within a period have gap $h$. Sum for $h\le p^{1/3}$ and count larger gaps by total length at most $p$.

Now $Y=H_n-(C_n+n!U_N/B_N)/A_n$. For $\sqrt n<p\le n$ the valuation is $-1$ unless $p$ divides $A_n B_N\operatorname{num}(H_{\lfloor n/p\rfloor})$, by extracting multiples of $p$. On $X\le n<2X$ sum the log weights of exceptions. For the first two factors periodicity and bounded multiplicity give
$$
\ll \sum_{p\le2X}(1+X/p)p^{2/3}\log p=O(X^{5/3})
$$
by Chebyshev and partial summation. Discard $p\le X^{2/3}$ at total cost $O(X^{5/3})$. For larger primes the harmonic index is at most $2X^{1/3}$. The log of the product of all possible numerators is $O(X^{2/3})$ by $\log\operatorname{lcm}(1,\ldots,k)=O(k)$. Even charging this to each index fits the same budget. Hence at most $O(X^{5/6})$ indices lose more than $X^{5/6}$ weight. Sum over dyadic blocks and apply the prime number theorem. For the fixed-$\varepsilon$ count use loss threshold $\varepsilon X/2$ instead. The real lower bound in A–B, divided by $A_n/n!\le e$, gives the second assertion. This controls the primitive form itself. The denominator proof even applies uniformly to $H_n-Z_n/(A_n B_N)$ for arbitrary integers $Z_n$. It uses no real estimate until the last step.

## 31C. Single-index Aptekarev gcd [proved]

For $p_n,q_n$ of 30D write $g_n=\gcd(p_n,q_n)$. If a prime $\ell\mid n$, then $q_n/n!\equiv1\bmod\ell$. For $0<i<\ell$, $\ell\mid\binom ni$, and for $i\ge\ell$ the factorial quotient supplies a multiple. For $n=\ell^a$, $a\ge1$,
$$
v_\ell(g_n)=v_\ell(n!)-a+\mathbf1_{\ell=3}.
$$
In $p_n/n!$ the term $i=0$ is $3H_n$ of valuation $-a+\mathbf1_{\ell=3}$. For $0<i<n$ the squared binomial contributes at least two powers by Frobenius, and all harmonic indices are below $2n$, hence valuations at least $-a$. For $i=n$ the factorial quotient contributes at least $\ell^{a-1}$ powers, and harmonic valuations are at least $-a-\mathbf1_{\ell=2}$. This gives strict dominance except possibly $n=2,3$, checked from $(p_n,q_n)=(31,50),(1209,2022)$ respectively. This isolates exactly one extra factor at 3 over the $n!/\operatorname{lcm}(1,\ldots,n)$ baseline in the base prime. It does not bound other primes.

## 31D. Rank bound for a fixed relation space [proved]

With $G_r,V_{p,r}$ as in 30E put $d=m+2$, $L=\operatorname{lcm}(1,\ldots,N)$. Fix an integer $c\times d$ matrix $M$ of rank $1\le c<d$. Let $S$ consist of primes satisfying $M(1,V_{p,0},\ldots,V_{p,m})^t=0$. Then
$$
d L_S(N!)\le(d-c)\log N!+O_{M,m}(N),\qquad
L_S(N!)=\sum_{p\in S}v_p(N!)\log p.
$$
No real relation is needed. For $c=d-1$ this gives $1/d$ for a fixed rational tuple and for $c=1$ recovers the hyperplane bound. The matrix cannot vary with the prime. Evaluation at 1 in this proof is purely local in the convergent $p$-adic series.

**Proof.** For $j=0,\dots,d-1$ use the unscaled 30E-I row with $F_{N,m,i}(\varepsilon)$ at node $i$ multiplied by $(i+\varepsilon)^j$. Recompute the first column by negative truncation below $N$. Write $P(z)$ for this matrix. For $k\ge N$ the coefficient of the row remainder $P_j(z)(1,G_0,\dots,G_m)^t$ is $(-1)^k$ times the sum of finite residues of
$$
\frac{s^j(N!)^d(N+1-s)_{k-N}}{\prod_{i=0}^N(s-i)^{d-1}}.
$$
This is the local expansion in 30E §5.4 with extra factor $s^j$. Expansion at infinity gives order $dN+m-j$ with leading coefficient $(-1)^N(N!)^d$ and all subsequent coefficients divisible by $(N!)^d$. The determinant has degree at most $dN-1$. Replace its first column by the remainders. Only the last row can contribute at degree $dN-1$. At zero the other rows give an anti-triangular minor with entries $\pm1$ on the anti-diagonal by extracting $[\varepsilon^{m-r}]\varepsilon^j F_{N,m,0}$. Hence
$$
\det P(z)=\pm(N!)^d z^{dN-1}.
$$
The integer matrix $L^mP(1)$ has entries bounded by $N!\exp(O_m(N))$. Fixed-order expansions have polynomially many products with denominators dividing $L^m$, binomials are at most $2^N$, and in the truncated convolution use $i!(k-i)!\le N!$ and Stirling numbers bounded by the corresponding factorial. Complete $M$ to a nonzero determinant with $d-c$ scaled rows. At each prime in $S$, replace the first column by row products with the tower vector. This preserves the determinant and makes the column divisible by $(N!)^d$ in $\mathbb Z_p$. Comparison with the real height proves the result. The density is weighted as in 30E §5.4. No such set $S$ has been deduced from rationality of $\gamma$.


## 31H. Independent exploration and checks

The isolated Mistral group used Vacca's series with the full LCM. We can eliminate that overestimate. For the sum $S_m$ through $2^m-1$ of $(-1)^j\lfloor\log_2 j\rfloor/j$, pairing $2i,2i+1$ shows that block $k$ contributes $k\sum_{2^{k-1}\le i<2^k}1/(2i(2i+1))\asymp k2^{-k}$. In fact $S_m=H_{2^{m-1}-1}-(m-1)(H_{2^m-1}-H_{2^{m-1}-1})$. The sum through block $m-1$ tends to $\gamma$ by expanding $\lfloor\log_2 j\rfloor=\sum_{k\ge1}1_{j\ge2^k}$ and using $H_{2^k-1}-H_{2^{k-1}-1}\to\log2$ (the endpoint correction is $O(m2^{-m})$). Every prime $2^{m-1}<\ell<2^m$ appears only once with coefficient $-(m-1)$, so the reduced log denominator is at least $(1-o(1))2^{m-1}$ by the prime number theorem. The positive tail is of order $m2^{-m}$. Direct clearing fails.

**Review.** DeepSeek's preliminary height comparison used an unreduced denominator. We replaced it by the valuation test. Kimi confirmed the Padé denominator check but its proposed removal of the exception fails when $v_2(A_n)=k$. Then both terms in $A_n(H_n-r)-C_n$ are odd units, so their difference is even. For example $A_7=13700$ and $v_2(7!E_7(0))=3$. Keep the exception. DeepSeek's extra factor at three was sharpened locally to the equality in C. [Code](../check31.py) and [output](../check31.txt) are finite checks only.

**Priority screen.** [BCY, Theorem 1.1](https://www.numdam.org/item/AFST_2004_6_13_2_241_0.pdf) addresses global relations for differential systems of F-series. [Matala-aho–Zudilin](https://arxiv.org/abs/1703.02633) provides the scalar Padé model. [Seppälä](https://arxiv.org/abs/1809.10997) considers values at several algebraic integer points, and [Ernvall-Hytönen et al.](https://arxiv.org/abs/2111.13649) study evaluation at signed prime powers. Here the coordinates are parameter derivatives at the same point. The rank argument is an application of determinant completion. Priority for these explicit rows, the 30E integrals and the rank bound remains unverified.

Open Math OS review record. Kimi checked the rank completion in D. Mistral checked the ternary valuation and the modular zero count in V. Two attempts without usable answers were stopped and replaced. The first review prompt for the gap argument proposed an incorrect leading coefficient $2^{h-1}$. The recurrence gives $h$ as used in the proof. These are internal reviews, not external peer review.
