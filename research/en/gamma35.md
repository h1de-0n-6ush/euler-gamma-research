> [中文](../gamma35.md) | English

# Round 35 — Asymmetric Arithmetic Cancellation, Critical Saturation & Structural Breakthrough

**Euler's constant is not proved irrational here.** Density is natural density. A and C use [30E](gamma30.md), [31V](gamma31.md) and [34B](gamma34.md). B uses [33A, 33D](gamma33.md) and 34A. D uses 34C. E combines these objects. Write $v=v_\ell$ at a prime $\ell$ and $v(0)=+\infty$. Logs are natural.

## 35A. Unbounded prime powers in a single row (proved)

Use $B_j=\sum_i i!\binom ji^2$ and $U_j$ of 30E, with initial pairs $(1,0),(2,1)$. Both columns satisfy
$$
Z_{j+2}=2(j+2)Z_{j+1}-(j+1)^2Z_j.
$$
Put $F_j=(j!)^2$, $T_m=\sum_{i<m}(-1)^ii!$. The adjacent absolute determinant is $F_j$, and $U_j\equiv B_jT_{2j}\pmod{F_j}$. Thus $c_j=\gcd(U_j,B_j)=\gcd(B_j,F_j)$. For reduced $P/Q$, $Q>0$, put $Z_j=QU_j-PB_j$, $\widehat Z_j=Z_j/c_j$ and $(u,b)=(U_j,B_j)/c_j$. If $v(Q)\ne v(b)$ then $v(\widehat Z_j)=\min(v(Q),v(b))$ by primitivity. If both equal $h$, another $a$ levels occur iff $(Q/\ell^h)u\equiv P(b/\ell^h)\pmod{\ell^a}$.

For nonzero entries define $K_j=|Z_j|/\gcd(Z_j,Z_{j+1})$ and its analogue $\widehat K_j$ with hats. Exclusivity is relative to the right neighbor. By 34B the raw gcd equals $\gcd(F_j,QT_{2j}-P)$. The primitive valuation is $[v(Z_j)-v(Z_{j+1})-v(c_j)+v(c_{j+1})]_+$, so $\widehat K_j\mid K_j c_{j+1}$. Both quotients equal one for a zero right neighbor.

**Gap lemma.** For any integral solution and nonzero entries,
$$
\gcd(K_j,K_{j+h})\mid A_h(j),\quad A_0=0,\quad A_1=1,\quad
A_{h+1}=2(j+h+1)A_h-(j+h)^2 A_{h-1}.
$$
Here $A_h$ is the coefficient of $Z_{j+1}$ in $Z_{j+h}$. If both quotients are divisible by $\ell^a$ with $a>0$, put $t=v(Z_{j+1})$. Then $v(Z_j)\ge t+a$, subsequent valuations are at least $t$, and $v(Z_{j+h})\ge t+a$. Substitution proves the claim. By induction $A_{h+1}\ge(j+h+1)A_h>0$ and $\log A_h\ll h\log X$ for $X\le j<j+h\le2X$.

**All powers.** Allow a different fixed projection in each block, with $\log\max(2,|P|,Q)=O(X\log X)$. For $[m]_{\le Y}=\prod_{\ell\le Y}\ell^{v_\ell(m)}$ and $2\le Y\le X$,
$$
\sum_{X\le j<2X,\ Z_j\ne0}\log[\widehat K_j]_{\le Y}
\ll X^2+\pi(Y)X\log^2 X.
$$
For the raw quotients all logs are $O(X\log X)$ by the recurrence. Indices where $v_\ell(K_j)\log\ell\ge t>0$ have spacing at least $t/(C\log X)$. Integrate the count bounded by $\min(X+1,1+CX\log X/t)$ up to $CX\log X$, obtaining $O(X\log^2 X)$ per prime. By 31V there are $O(\ell^{2/3})$ zeros of $B_j$ per block of length $\ell$ and $v_\ell(c_j)\le2j/(\ell-1)$. Thus $\sum_{j\le2X}\log c_j\ll X^2\sum_\ell\ell^{-4/3}\log\ell=O(X^2)$. Use the divisibility above. For $Y=o(X)$ this contribution is subfactorial on a density-one set by Chebyshev and Markov. For $Y=X^\beta$, $0<\beta<1$, the raw mean is $o(X)$. This leaves large primes, shared divisors, sparse choices and changing projections within blocks open.

## 35B. Common saturation and parameter separation (proved)

With 34A notation let $D_n=p_nq_{n+1}-p_{n+1}q_n$, $P_n,S_n$ the other minors and $g_n=\gcd(D_n,P_n,S_n)$. Then $y_n=D_n/(n!)^2$ is integral and
$$
\sum_{n\le X}\log(g_n/(n!)^2)=O(X^2).
$$

**Local state.** Take rows $(p_i,q_i,s_i)$ for $i=j-1,j,j+1$. Subtract $3H_{j-1}$ times column two from column one and $V_\ell=\sum_{k\ge0}(-1)^kk!$ times column two from column three. Divide each row by $i!$ and column three further by $(j-1)!$. By 33A and 33D this is locally integral for $\ell\nmid j(j+1)$ and its determinant is $\pm(16j+1)/(j+1)$. Away from its zeros the first two columns have rank two. Their adjacent minors are $y_{j-1}/j,y_j/(j+1)$. If both vanish modulo $\ell$, the outer minor is a unit. Expanding $D_{j+1}$ via the recurrence $v_{i+1}=a_i v_i+b_i v_{i-1}+c_i^* v_{i-2}$ in [30D](gamma30.md), $c_i^*=i^2(i-1)^2(16i+1)/(16i-15)$, makes $y_{j+1}$ a unit outside zeros and poles of $c_{j+1}^*$ and nonunit factorial ratios. Only boundedly many residue classes must be omitted.

**Exterior recurrence.** Taking minors yields
$$
y_{j+2}=A_j y_{j+1}+B_j^*y_j+C_jy_{j-1},\qquad
(A_j,B_j^*,C_j)=\left(\frac{-b_{j+2}}{(j+2)^2},
\frac{-c_{j+2}^*a_{j+1}}{((j+1)(j+2))^2},
\frac{c_{j+2}^*c_{j+1}^*}{(j(j+1)(j+2))^2}\right).
$$
Leading terms are $j^2(16,-8,1)$. Omit poles of the forward and backward steps too, with a fixed margin for shifted steps. For three zeros $s,s+h,s+k$ in one remaining interval, $0<h<k<\ell$, the determinant observing them from $(y_{m-1},y_m,y_{m+1})$, $m=s+h$, vanishes modulo $\ell$. As a rational function of $s$, the backward step has first row $(8,-16,0)+O(1/s)$, with last entry $O(s^{-2})$. Thus in $y_s$ the first coefficient tends to $h4^{h-1}$ by the double root recurrence, the last is $O(s^{-2})$. In $y_{s+k}$ the last coefficient has leading term $(16s^2)^{k-h-1}$ and the first has no higher degree. The determinant therefore leads with $\pm h4^{h-1}(16s^2)^{k-h-1}$. Clearing fixed polynomial denominators at each step costs degree $O(k)$ and multiplies this coefficient by powers of fixed nonzero integers. Outside finitely many small primes it remains nonzero. Group consecutive zeros in disjoint triples within each interval, discarding at most two points per interval. Spans up to $H$ give $O(H^3)$ triples by root counting, longer ones $O(\ell/H)$. With $H=\lfloor\ell^{1/4}\rfloor$ this gives $O(\ell^{3/4})$ zeros in any block of length $\ell$.

**Summation.** By 33D the extra factor divides both $y_n$ and $((n+1)!)^2(16n+17)$. The linear factor costs $O(X\log X)$ in total. The factorial part costs
$$
O\left(\sum_{\ell\le X+1}(1+X/\ell)\ell^{3/4}
\frac{X\log\ell}{\ell-1}\right)=O(X^2).
$$
The common exponent therefore tends to two on a density-one set by Markov with threshold $1/\sqrt{\log X}$ on dyadic blocks.

**Projection budget.** For distinct fixed reduced rationals $r_i=a_i/b_i$, 34A gives $t_i\mid D_n/g_n$, $\gcd(t_i,t_j)\mid a_ib_j-a_jb_i$, and $d_n(r_i)/g_n\mid b_it_i$. Taking the lcm gives
$$
\prod_i\frac{d_n(r_i)}{g_n}
\ \le\frac{|D_n|}{g_n}\prod_i b_i\prod_{i<j}|a_ib_j-a_jb_i|.
$$
Thus on this density-one set $\sum_i(\kappa_n(r_i)-2)\le2+o(1)$ for each fixed finite family. Three cannot approach three together there. If two do, every other fixed parameter tends to two along that subsequence. Single-parameter attainment and any extra congruences from rationality remain open.

## 35AB. Analytic interpolation removes the exponential scale in the mean (proved)

In fact
$$
\sum_{n\le X}\left(\log c_n+\log\frac{g_n}{(n!)^2}\right)=o(X^2).
$$
Thus $c_n=\exp(o(n))$ and $g_n=(n!)^2\exp(o(n))$ on a density-one set. The $X^2$ term in A becomes $o(X^2)$.

First $B_{n+\ell^a}\equiv B_n\pmod{\ell^a}$ since a difference of squared falling factorials divided by $k!$ is the falling-factorial difference times a sum of binomials. Hence $\ell^a\mid c_n$ iff $2v_\ell(n!)\ge a$ and $B_{n\bmod\ell^a}\equiv0\bmod\ell^a$.

Fix $\ell$. On each disc $z=b+\ell^2x$ use the minimum coefficient valuation. A product of $k$ consecutive factors $z+j$ has valuation at least $M_k=\lfloor k/\ell\rfloor+\lfloor k/\ell^2\rfloor$, losing at most two from this bound on deleting one factor. The Euler terms $(z^{\underline k})^2/k!$ have valuation at least $2M_k-v_\ell(k!)$. For the single-row quantities of 33D write
$$
Q(z)=\sum_{k\ge0}T_k(z),\qquad
R(z)=\sum_{k\ge0}T_k(z)\left[\sum_{i=1}^k\frac1{z+i}-2\sum_{i=0}^{k-1}\frac1{z-i}-2H_k\right],
\quad T_k(z)=\frac{(z^{\underline k})^2(z+1)_k}{(k!)^2}.
$$
Cancel moving factors first. The valuation is at least $3M_k-2v_\ell(k!)-2-O(\log(k+1))$. Both lower bounds tend linearly to infinity since $(1/\ell+1/\ell^2)(\ell-1)\ge3/4$. At integers $n<k$ one falling-factorial zero survives cancellation. These restricted series therefore interpolate the finite sums, and
$$
y(z)=(z+1)(R(z)Q(z+1)-R(z+1)Q(z))-3Q(z)Q(z+1)
$$
interpolates B's $y_n$. Neither $B$ nor $y$ vanishes identically on any disc by positivity at late integers. Strassmann's theorem gives finitely many zeros per disc. Vanishing modulo $\ell^a$ defines a clopen set, a finite union of residue classes whose integer density equals its normalized Haar measure, decreasing to zero as $a\to\infty$.

For each fixed prime truncation at $a$ costs $O(aX)$ and excess valuations are $O_\ell(X)$ each on the indicated residue sets. Letting $X$ then $a$ tend to infinity gives $o_\ell(X^2)$. Control the tail uniformly by $O(X^2\sum_{\ell>L}\ell^{-5/4}\log\ell)$ from A and B, plus $O(X\log X)$ for the linear factor. Let $L$ tend to infinity. Dyadic Markov bounds with slowly decreasing thresholds give the density assertion without an effective rate.

## 35B+. Effective bounds and moving parameters (proved)

Here is a strengthening independent of the fixed-prime limit. For $X\le i<2X$ put $m_i=(v_i\times v_{i+1})/(i!)^2$ where $v_i=(p_i,q_i,s_i)$. Its last coordinate is $y_i$. Then
$$
\sum_{X\le i<2X}\log c_i\ll X^{7/4}\log X,\qquad
\sum_{X\le i<2X}\log(g_i/(i!)^2)\ll X^{9/5}\log X.
$$
For **arbitrary row-dependent** reduced parameters $r_i=a_i/b_i$ with $1\le b_i\le X^C$,
$$
\sum_{X\le i<2X}\log[d_i(r_i)/(i!)^2]_{\le Y}\ll_C X\log X+\pi(Y)X\log^2 X.
$$
Brackets extract the indicated prime part before taking logs. Thus primes up to $Y=o(X)$ cannot supply additional factorial-scale projection gains on a positive-density set even for moving parameters.

**Any three observations.** Let $C_i=\det(v_i,v_{i+1},v_{i+2})$. It has constant sign since the last recurrence coefficient is positive. By
$(v_i\times v_{i+1})\times(v_{i+1}\times v_{i+2})=C_i v_{i+1}$,
the adjacent minors of columns three and one of the $m$ rows have constant strict sign since $q_{i+1}>0$. Consecutive triple determinants have the sign of $C_iC_{i+1}$. Eventually $y_i>0$. Divide by it and order columns three, one, two to get $(1,x_i,z_i)$. Then $x_i$ is strictly monotone and consecutive secant slopes are strictly monotone. Every longer secant slope is a positive weighted average of the intervening slopes. Thus any three late rows are independent.

**Local bound for neighboring states.** Put $t=\min_{r=i,i+1,i+2}v_\ell(y_r)$. For the outer minor in columns one and two,
$D_{i+2}=-b_{i+2}D_{i+1}-c_{i+2}^*D_{i,i+2}$.
Since these coefficients and the required inverse have polynomial height, all first-two-column minors of the three rows have valuation at least $2v_\ell(i!)+t-O(\log X/\log\ell)$. Expanding $C_i$ along $s-qV_\ell$ supplies another $2v_\ell(i!)$ by 33A. Comparing with $|C_i|=(i!)^2((i+1)!)^2(16i+17)$ gives $t\log\ell\ll\log X$ without excluded residues.

**Arbitrary gaps.** All three columns of $m_i$ satisfy B's exterior recurrence. The rational matrix reading rows $i,j,k$ from rows $i,i+1,i+2$ is invertible by the preceding independence. Each step has polynomially bounded numerators and common denominator. Clearing at each step and taking cofactors bounds the heights of entries in the product and inverse by $\exp(O((k-i)\log X))$. Pull the third column back to obtain
$$
\min(v_\ell(y_i),v_\ell(y_j),v_\ell(y_k))\log\ell\ll(k-i)\log X.
$$
Every three consecutive hits at height $t>0$ span at least $t/(C\log X)$. Integrate the count $\ll\min(X+1,1+X\log X/t)$ up to $O(X\log X)$ by 33B. The total per prime is $O(X\log^2 X)$. Use $d_i(r_i)/(i!)^2\mid b_i y_i$ for the moving claim.

For common extra content take $Y=X^{4/5}$, using B for larger primes at cost $O(X^2Y^{-1/4}+X\log X)$ by dyadic Chebyshev bounds. For Euler content apply A to $Z_j=B_j$ since adjacent $B$ are coprime. Use $Y=X^{3/4}$ with tail $O(X^2Y^{-1/3})$ by 31V. This proves both estimates. AB remains an independent explanation for fixed primes.

## 35C. Asymmetric local lattices (proved)

Fix the raw projection as in A, $G_j=\gcd(Z_j,Z_{j+1})$, $z_j=(Z_j,Z_{j+1})^t/G_j$. Independently choose integers $1\le x_j\le X^C$, $0\le y_j\le X^C$, and put $W_j=(x_j,y_j)z_j$, omitting zeros. The coefficient lattice for $M_j\mid W_j$ has index exactly $M_j$ because a primitive vector defines a surjection modulo $M_j$. Moduli may vary and prime-specific slopes may be prescribed provided a single bounded pair realizes them.

For every such choice,
$$
\sum_{X\le j<2X,\ W_j\ne0}\log[|W_j|]_{\le Y}
\ll_C \pi(Y)X\log^2 X.
$$
For $i=j+h$ express $x_iZ_i+y_iZ_{i+1}$ in the basis $(Z_j,Z_{j+1})$ with coefficients $(-u,v)$, $u\ge0,v>0$. Indeed the coefficients of $Z_{j+h}$ are $(-(j+1)^2 A_{h-1}(j+1),A_h(j))$. Hence $L=x_jv+y_ju>0$ and $\log L\ll_C h\log X$. If $\ell^a$ divides both $W_j,W_i$, since $G_j\mid G_i$ both coefficient rows kill $z_j$ modulo $\ell^a$, so $\ell^a\mid L$. Apply A's layer integration. Signed coefficients work if all relevant transferred determinants are nonzero. Repeating the same raw entry can violate this. Removing each Euler content first may introduce cross multipliers $c_j,c_{j+1}$ exceeding the polynomial height budget. The subfactorial conclusion still requires fixed projection, $Y=o(X)$ and averaging.

**Constructive local step.** For $z_j=(u,v)^t$ and prescribed $M$ put $d=\gcd(u,M)$. The congruence forces $y=dt$ because $\gcd(d,v)=1$. It then becomes $x\equiv-v(u/d)^{-1}t\bmod M/d$ (no restriction for modulus one). Taking the positive representative at $t=1$ gives $1\le x\le M/d,\ y=d$. Two independent solutions of sup norm at most $R$ require $2R^2\ge M$ by their determinant. The construction does not guarantee polynomial height for factorial $M$.

**Primitive rows (restricted corollary of the spacing proof).** Put $\widehat G_j=\gcd(\widehat Z_j,\widehat Z_{j+1})$ and $V_j=(x_j\widehat Z_j+y_j\widehat Z_{j+1})/\widehat G_j$ with the same nonnegative coefficient bounds. For $2\le Y\le X^{1/4}$,
$$
\sum_{X\le j<2X,\ V_j\ne0}\log[|V_j|]_{\le Y}\ll_C X^2.
$$
Indeed $G_j\mid c_jc_{j+1}\widehat G_j$ by taking the gcd of the two cross-multiplied entries. Thus $V_j$ divides the raw normalized combination with coefficients $(x_jc_{j+1},y_jc_j)$. Put $h_j=\log(c_jc_{j+1})$. The same positive determinant now costs at most $C'(i-j)\log X+h_i+h_j$ in log height. For a fixed prime set $s_j=v_\ell(V_j)\log\ell$. If both endpoints satisfy $s_j-2h_j\ge t$ and $s_i-2h_i\ge t$, one cannot directly subtract both costs from the smaller valuation. Instead restrict first to $h_j\le t/4$ among the hits $s_j\ge t$. These hits have spacing at least $t/(2C'\log X)$. Integrating all other hits costs at most $4\sum_j h_j$ per prime. Hence the total is
$$
O_C\big(\pi(Y)(X\log^2 X+X^{7/4}\log X)\big)
$$
by 35B+, proving the claim. This leaves larger primes open. The input rows and their common gcd have both been removed. The conclusion concerns the remaining integer, excluding zero.

## 35D. A modified kernel and quantitative exceptional set (proved)

Multiply the integrand of 34C by $1-z^2/n^2$. Cancelling $z^2$ and translating $z'=z+1$ gives $J_n^*=J_n-nJ_{n-1}$, $W_n^*=W_n-nW_{n-1}$ and $R_n^*=R_n-nR_{n-1}$ with the notation of 34C, since the prefactor ratio is $n!^3/(n^2(n-1)!^3)=n$. For either kernel, writing $D_n=\operatorname{den}R_n$, outside $O_\epsilon(X^{3/4})$ indices of $[X,2X)$ we have for $0<\epsilon<1$
$$
J_n\ne0,\qquad
\frac{|D_nJ_n|}{\gcd(D_nW_n,D_nR_n)}\ge\exp((1-\epsilon)n).
$$
Thus a subsequence with unbounded dyadic counts relative to $X^{3/4}$ cannot give small forms throughout. Sparser selections remain open.

For $y_n=J_n/n!$ or $W_n/n!$ from [Hessami Pilehrood and Hessami Pilehrood, Example 1](https://arxiv.org/pdf/1011.3833), let the companion top row be $(a_n,b_n,c_n)$ as in 34C. Then $v_n=y_n-y_{n-1}$ satisfies
$$
v_{n+1}=\lambda_n y_n-(b_n+c_n)v_n-c_nv_{n-1},\quad
\lambda_n=a_n+b_n+c_n-1=\frac{64n^2-64n-5}{(n+1)^2(8n-9)}.
$$
Eliminating $y_{n-1}=y_n-v_n$ via the previous step gives top row
$$
(\lambda_n-b_n-c_n+\rho_n,-c_n+\rho_n(b_{n-1}+c_{n-1}),\rho_n c_{n-1}),\qquad \rho_n=\lambda_n/\lambda_{n-1}.
$$
It tends to $(3,-3,1)$ with error $O(1/n)$. The state change to $(v_{n+1},v_n,v_{n-1})$ has absolute determinant $|\lambda_n|$. The nonzero real and modular states of 34C transfer outside boundedly many additional residues. For the new $W$ the limiting three-point determinant is again $\pm hk(k-h)/2$. Clearing each step denominator twice gives degree $O(k)$ and multiplies the leading coefficient only by powers of a fixed integer. The same triple count as 34C yields $O(\ell^{3/4})$ modular zeros.

For either kernel the two-sided norm argument of 34C gives $\log\|\mathrm{state}_n\|=o(n)$. Split the interval into blocks of length about $c X^{1/3}$, merging a short final block. For any normalized solution $u$ put $M=\max|u_j|$ in a block of length $L$. Third forward differences within it are bounded by $CM/X$. If three values are smaller in magnitude than $e^{-\delta X}$, the quadratic interpolant is bounded by $3L^2e^{-\delta X}$ throughout. Its error is at most $L^3CM/(6X)$ since every third divided difference on integer nodes is a convex combination of consecutive ones. Insert a missing interior integer and use the two divided differences obtained by dropping either endpoint, weighted by the distance of the inserted point to the opposite endpoint divided by the span. Iterate on shorter spans. Choose $c$ small to absorb the error, contradicting the state lower bound. Thus only $O_\delta(X^{2/3})$ real exceptions occur.

For $\ell>\max(3,\sqrt n)$, $n=m\ell+s$, the original congruence $\ell R_n\equiv3H_mW_s$ transfers by subtraction, setting $W_0^*=1$ since $\ell\mid n$ kills the second term at $s=0$. Both kernels have denominators dividing the lcm through $n$. As in 34C, ignoring $\ell\le X^{2/3}$ and numerator exceptions of $H_m$ costs $O(X^{2/3})$ per index. Modular zeros cost $O(X^{7/4})$ in aggregate, hence only $O_\delta(X^{3/4})$ indices lose more than $\delta X$. Apply the prime number theorem, $|W_n|\le n!\exp(o(n))$ and $\gcd(D_nW_n,D_nR_n)\le |W_n|$ for $W_n\ne0$, taking $\delta$ small. Zeros of $W_n$ were already counted as real exceptions.

## 35E. One integer for reciprocal Gamma interpolation and the factorial tower (proved scale restriction)

On a dyadic block rescale a fixed Jordan basis by $1,\tau,\tau^2$, $\tau=X^{-1/3}$. The nilpotent part becomes $O(\tau)$ and the perturbation $O(X^{-1}\tau^{-2})=O(\tau)$. Both step norms and inverse norms are bounded by $1+C\tau$. Returning to the original basis costs polynomial factors per block. Summing log costs gives $O(\sum_{2^j\le n}(2^{2j/3}+j+1))=O(n^{2/3})$ in either direction. Thus D's interpolation proof works with threshold $e^{-C'X^{2/3}}$ for sufficiently large $C'$, still with $O(X^{2/3})$ real exceptions.

Take the reduced $a/b=R_n^*/W_n^*$, $b>0$. Since $W_n/n!=\sum_{j=0}^n\binom nj^2/j!$, the difference $W_n^*/n!\ge(W_n/n!-1)/n$ by $1-(1-j/n)^2\ge1/n$ for $j\ge1$. Apply the [original upper estimate](https://arxiv.org/pdf/1011.3833) to neighbors and the new lower bound to get outside these exceptions
$$
e^{-C n^{2/3}}\le|\gamma-a/b|\le\exp(-9n^{2/3}/2+O(n^{1/3}+\log n)).
$$

Use this moving projection with the minors of B, the Stirling parameter value $V_\ell=\mathscr A_\ell(-1)$ of 33A and the Euler row. Set
$$
\mathcal Z_{n,N}=bD_nU_N-B_N(bP_n-aS_n),\qquad
\mathcal H_{n,N}=\gcd((n!)^2(N!)^2,(n!)^3/L_{n+1}'),
\quad L_{n+1}'=\gcd(n!,\operatorname{lcm}(1,\ldots,n+1)).
$$
By the single-row formula $p_i=i!(3H_iQ_i+R_i)$ and $H_{n+1}=H_n+1/(n+1)$, $p_n,p_{n+1},q_n,q_{n+1}$ are multiples of $n!/L_{n+1}'$. By $q_iV_\ell-s_i\in(i!)^2\mathbb Z_\ell$, both $P_n-D_nV_\ell,S_n$ lie in $((n!)^3/L_{n+1}')\mathbb Z_\ell$. Together with $U_N-B_NV_\ell\in(N!)^2\mathbb Z_\ell$ and $(n!)^2\mid D_n$, this gives $\mathcal H_{n,N}\mid\mathcal Z_{n,N}$ in advance.

At the real place the same integer satisfies
$$
\frac{\mathcal Z_{n,N}}{bD_nB_N}
=-\left(\delta-\frac{U_N}{B_N}\right)-e(\gamma-a/b)+O(\exp(-2n\log n+O(n))).
$$
Divide the 34A integral identity by $bD_n$ and use boundedness of $a/b$ for uniformity. The Euler error is $\exp(-4\sqrt N+O(\log(N+2)))$ by the positive integral of 33B and $B_N/N!=\sum_j\binom Nj/j!$ (upper bound $e^{2\sqrt N}$, lower bound by Stirling at $j=\lfloor\sqrt N\rfloor$). Thus comparable magnitudes outside the exceptional set require $N\asymp n^{4/3}$. For $\sqrt N\le(9/8-\epsilon)n^{2/3}$ the Euler term dominates. For $\sqrt N\ge C_1 n^{2/3}$ with $C_1$ sufficiently large the modified kernel term dominates. Both regions give strict nonvanishing and
$$
\log|\mathcal Z_{n,N}|-\log\mathcal H_{n,N}\ge\log n!+\log N!-O(n)\to+\infty
$$
by $|D_n|\asymp16^n(n!)^4$, $B_N\ge N!$, $b\ge1$, and $\mathcal H\le(n!)^3$. The prescribed divisor is insufficient. Cancellation in the intermediate region also requires $a/b>\gamma$. No index was chosen using the target error. Fixed-parameter E-function constants need not be uniform here. This construction uses order zero of the tower and assigns it no extra divisibility from higher derivatives.

**Uniform isolation of one Euler index (proved, no density exception).** For fixed sufficiently large $n$ and any fixed reduced $a/b$ at that $n$, put $x=(bP_n-aS_n)/(bD_n)$. The points $u_N=U_N/B_N$ increase by $w_N=(N!)^2/(B_NB_{N+1})$. These gaps decrease because $B_j/j!=\sum_i\binom ji/i!$ increases, so $w_{N+1}/w_N=(N+1)^2B_N/B_{N+2}<1$. Thus the intervals $|x-u_N|<w_N/2$ are disjoint. For **all but at most one** $N\ge1$,
$$
\frac{|\mathcal Z_{n,N}|}{\mathcal H_{n,N}}
\ge \frac{b|D_n|}{2\mathcal H_{n,N}}\frac{(N!)^2}{B_{N+1}}
\gg b\,16^n n!\,\frac{N!}{(N+1)e^{2\sqrt{N+1}}}.
$$
This is uniform in the projection. The possible exceptional index is identifiable by rational comparisons alone. The intervals impose a necessary condition, not a construction of a small nonzero integer. For the modified kernel outside the real exceptional set, a cancellation giving bounded net size must also pass the scale and sign tests above.

## 35F. History-isolated exploration (proved obstruction)

For coprime positive $a,b$ take $P(t)=b^nn!L_n(at/b)$ with ordinary Laguerre polynomials. Write $A=\int_0^\infty e^{-t}P(t)\,dt$, $B-\gamma A=\int_0^\infty e^{-t}P(t)\log t\,dt$. Both coefficients are integers by $P\in\mathbb Z[t]$ and integrality of $k!H_k$. For $d=b-a$, integrating the generating function $(1-z)^{-1}\exp(-atz/(b(1-z)))$ gives $(1-dz/b)^{-1}$ and $(-\gamma-\log((1-dz/b)/(1-z)))/(1-dz/b)$ by exponential domination near zero. Hence $A=n!d^n$ and for $d\ne0$
$$
B/A=H_n-\sum_{j=1}^n(b/d)^j/j .
$$
For fixed parameters a ratio $q=b/d$ of modulus at most one must be negative, giving a bounded sum. Otherwise reversing the sum gives $\sum q^j/j\sim q^{n+1}/((q-1)n)$ by discarding the exponentially smaller first half and using geometric domination. Neither approximates a finite limit. At $d=0$ the target coefficient vanishes. Varying parameters remain open.

**Controls.** A and C work for integral inputs including $P/Q=1/2$. B requires rational projections, excluding direct substitution of $\sqrt2,\sqrt[3]2$. D's nonzero state and denominator arguments also work for all three nonzero substitutes. E's upper bound uses the true limit and does not transfer to these substitutes. Fixed Laguerre ratios fail for all finite targets.

## Literature and reproducibility

- [Aptekarev, 2009, Theorem 1 and equations (8), (10)–(11)](https://arxiv.org/pdf/0902.1768) already uses adjacent minors divided by $(n!)^2$ and their exterior recurrence. His third solution starts at $(0,1,24)$ as does $s$ here. We use modular triple counting and arbitrary-gap determinants to bound total valuations.
- Related precedents include [Hessami Pilehrood et al. on explicit sums and denominators](https://arxiv.org/abs/1004.0578), [the original reciprocal Gamma approximants](https://arxiv.org/pdf/1011.3833) and [Matala-aho–Zudilin on Euler's factorial series](https://arxiv.org/abs/1703.02633). We use standard Strassmann, Chebyshev and prime number theorems. No priority claim is made.
- The [script](../check35.py) and [expected output](../check35.txt) check finite instances of exterior recurrences, nonconsecutive triples, content, lattice transfers, the modified kernel, mixed divisor and spacing. No external peer review or Lean certificate.

## Review and decision

Fifteen of seventeen Open Math OS tracks delivered final answers. C hit the provider deadline. R11 had no confirmed delivery and was not resubmitted. Neither is counted as a review. A, B, D, E and R10 passed the same finite regression suite. Other tracks had no attached check. The primitive-row corollary is a lead synthesis of the reviewed R6 argument and B+; it has not had a separate model review.

- R2 correctly notes that a rescaled nonzero wedge need not survive undoing the scale. We only use the first two columns. Explicitly $D_{j+1}=-b_{j+1}D_j-c^*_{j+1}D_{j-1,j+1}$, so the missing outer minor is detected at good residues. B+ separately treats bad residues with bounded valuation loss.
- R7 requires domination across primes. The determinant cap in B, rather than unknown local analytic constants, gives for $\ell\le X+1$ a factorial contribution $\ll X^2\ell^{-5/4}\log\ell$ per prime. The linear factor is charged separately. R10 verifies the gap argument for each single prime beyond eventual positivity. No common prime across different levels is assumed.
- R8's exceptional-set objection stands. E gives necessary tests only. The next target is the possible single Euler index isolated in E. Test its existence by rational comparison and seek an independently predicted divisor outside the small-prime range. No conclusion on irrationality follows.
