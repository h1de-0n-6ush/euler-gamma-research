> [中文](../gamma34.md) | English

# Round 34 — Primitive Arithmetic Saturation & Gamma Interpolation

**The irrationality of Euler's constant remains open here.** The project initiator proposed the projection, local decomposition and contour. A and B use [30D, 30F](gamma30.md) and [33A, 33B, 33D](gamma33.md). C is independent, D uses 33C. Density means natural density. No priority claim is made.

## 34A. Projected content (proved)

For coprime $a,b$ with $b>0$ put $r=a/b$. Write $D=p_iq_j-p_jq_i\ne0$, $P=p_is_j-p_js_i$, $S=q_is_j-q_js_i$, $g=\gcd(D,P,S)$, $A=bD$, $B=bP-aS$, $d=\gcd(A,B)$. Primes on letters indicate division by $g$. Then
$$
v_\ell(d/g)=\min(v_\ell(bD'),v_\ell(bP'-aS')).
$$
Thus at $\ell\nmid b$ dividing $D'$ each extra level up to $v_\ell(D')$ requires a unique residue $r=P'/S'$ when $S'$ is a unit. Otherwise $P'$ is a unit and no gain occurs. Moreover
$$
t=\gcd(D',bP'-aS'),\quad t\mid d/g\mid bt,\qquad
t\mid\gcd(bp_i-aq_i,bp_j-aq_j).
$$
Indeed the cross product of the primitive normal $(S',-P',D')$ with $(b,-a,0)$ vanishes modulo $t$. A Bézout combination of the normal coordinates equal to one shows the latter vector is a multiple of the normal modulo $t$. Dot with both rows. For two distinct reduced parameters this also gives $\gcd(t_1,t_2)\mid a_1b_2-a_2b_1$.

Take $i=n,j=n+1$. By [Fischler–Rivoal, Theorem 1](https://arxiv.org/abs/2312.12043) and the transcendence check in 30F, $\eta_r=F_r(1)-r=\delta+e(\gamma-r)$ has irrationality exponent two. By 33B,
$$
|A|\asymp_b16^n(n!)^4,\quad A\eta_r-B=(bp_n-aq_n)I_{n+1}-(bp_{n+1}-aq_{n+1})I_n.
$$
Using $I_n\le e16^{-n}$, the growth of $q_n$ and $p_n/q_n\to\gamma$ bounds the absolute remainder by $(n!)^2 4^{-n}\exp(O_r(\sqrt n+\log n))$. Applying the exponent to denominator $|A|/d$ gives
$$
c_{r,\epsilon}d^{2+\epsilon}|A|^{-1-\epsilon}\le |A\eta_r-B|,\quad
2\le\liminf\frac{\log d}{n\log n}\le\limsup\frac{\log d}{n\log n}\le3.
$$
Use $(n!)^2\mid g$ below and let $\epsilon\downarrow0$ in $(6+4\epsilon)/(2+\epsilon)$ above. No uniform effective constant is claimed. At leading coefficient three the reduced denominator and absolute approximation error have logarithms asymptotic to $n\log n$ and $-2n\log n$ by squeezing. Attainment is open. Assuming $\gamma=r$ identifies $\eta_r$ with $\delta$ without supplying further congruences.

## 34B. Local cancellation and common divisors (proved)

Fix reduced $P_*/Q_*$. Use raw Euler rows $(U_N,B_N)$ of 30E with $B_N=\sum_i i!\binom Ni^2$, $V_\ell=\sum_{j\ge0}(-1)^j j!$ in $\mathbb Z_\ell$, $T_m=\sum_{j<m}(-1)^j j!$. Write $Z_N=Q_*U_N-B_NP_*=x+y\ne0$, $x=Q_*(U_N-B_NV_\ell)$, $y=B_N(Q_*V_\ell-P_*)$. Unequal valuations give zero bonus. At equal valuation $h$ the bonus is at least $k$ iff $x/\ell^h\equiv-y/\ell^h\bmod\ell^k$, testable using $T_m$ for $v_\ell(m!)\ge h+k$. Removing row content shifts all valuations equally. Summing gives $\mathcal C=\log|Z_N|-\sum_\ell\min(v_\ell x,v_\ell y)\log\ell$. Factoring the output alone supplies no independent estimate.

For $N\ge1$,
$$
\gcd(Z_N,Z_{N+1})=\gcd((N!)^2,Q_*T_{2N}-P_*).
$$
The adjacent determinant and primitivity bound the gcd by divisibility into $(N!)^2$. Modulo this integer both rows satisfy $U_j\equiv B_jT_{2N}$ by 30E and $(N!)^2\mid(2N)!$. Also $\gcd(B_N,B_{N+1})=1$ by 31V periodicity and backward recurrence to $B_0=1$. This proves equality. At every prime both raw lower bounds reach at least the common valuation, so at least one nonzero row has zero bonus if both are nonzero. The total bonus of a single row remains open. For distinct orders $j<k$ with coprime denominators and nonzero determinant replace the modulus by $|B_jU_k-B_kU_j|$ and the truncation by $uU_j+vU_k$ where $uB_j+vB_k=1$, by the same congruence. Generally factor the matrix of rows $(U_i,-B_i)$ as $X\operatorname{diag}(s_1,s_2)Y$ with unimodular outer factors. The gcd is $\gcd(s_1w_1,s_2w_2)$ for $w=Y(Q_*,P_*)^t$.

Let $C$ have rows $(p_i,q_i,s_i)$ for $n\le i\le n+2$. The six raw integers $bD_{ik}U_j-B_j(bP_{ik}-aS_{ik})$ for three pairs and $j=N,N+1$ are up to signed permutation the coordinates of $\operatorname{adj}(C)^t(aB_j,bB_j,bU_j)^t$. The two input columns together have content one. Multiplying by $C^t$ gives
$$
H\mid|\det C|=(n!)^2((n+1)!)^2(16n+17)
$$
for every common positive divisor. In fact put $M=\operatorname{adj}(C)^t$, $v=(a,b,0)^t$, $w=(0,0,b)^t$. The exact common content equals the gcd of the six coordinates of $M(v+T_{2N}w)$ and $(N!)^2Mw$. Indeed the two coefficient rows $(B_j,U_j)$ generate the lattice with basis $(1,T_{2N}),(0,(N!)^2)$ by inclusion and equal absolute determinant. This also gives the local formula by reducing $T_{2N}$ separately at each prime.

Under $\gamma=r$, 33B sign agreement and the Euler integral give
$$
\log|Z_{n,n+1,N}|-\log H\ge n\log16+\log N!-2\sqrt N-O(\log(n+2)+\log(N+2)).
$$
Indeed restricting the Rodrigues integral $N!\int_0^\infty e^{-x}x^N/(1+x)^{N+1}\,dx$ to $[\sqrt N,\sqrt N+1]$ gives $|U_N-B_N\delta|\ge N!\exp(-2\sqrt N-O(\log(N+2)))$. This rules out uniform extraction across all six even with extra difference or Stirling rows. Individual divisors or selected combinations remain possible.

## 34C. Reciprocal Gamma interpolation (proved on a density-one set)

The Gamma recurrence reduces the integrand including its prefactor to
$$
\frac{(n!)^3}{\Gamma(1+n+z)\prod_{i=0}^n(z+i)^2}.
$$
Removing the double pole at $-k$ gives value $w_{nk}=k!\binom nk^3$ and logarithmic derivative $\gamma-H_{n-k}-2(H_{n-k}-H_k)$. Thus the positive contour gives
$$
J_n=W_n\gamma-R_n,\qquad W_n=\sum_{k=0}^nw_{nk},\qquad
R_n=\sum_{k=0}^nw_{nk}(3H_{n-k}-2H_k).
$$
This matches [Hessami Pilehrood and Hessami Pilehrood, Corollary 2 and Example 1](https://arxiv.org/pdf/1011.3833) term by term. Their $|\gamma-R_n/W_n|\ll\exp(-9n^{2/3}/2+3n^{1/3}/2)$ supplies only an upper bound. We use their Example 1 recurrence to derive density estimates.

For $y_n=W_n/n!$ or $J_n/n!$ the state $(y_n,y_{n-1},y_{n-2})^t$ advances for $n\ge2$ by $T(n)$ with lower rows $(1,0,0),(0,1,0)$ and top row
$$
\frac{(24x^3+13x^2-32x-18,-24x^3+75x^2-52x+5,(x-1)^2(8x-1))}
{(x+1)^2(8x-9)}.
$$
Both states stay nonzero by invertibility and initial terms $1,\gamma>0$. The limiting top row $(3,-3,1)$ gives a triple root one. For each $\epsilon>0$ scale a Jordan basis to make the nilpotent part so small that both the limit and its inverse have norm below $e^\epsilon$. Eventually the same holds for each step. Iteration in both directions and equivalence of fixed norms give log state norm $o(n)$.

Let $O_{h,k}(s)$ read out $y_s,y_{s+h},y_{s+k}$ from the state at $s$ by taking the first rows of products of length $0,h,k$. For fixed $0<h<k$ the limiting absolute determinant is $hk(k-h)/2$ by quadratic interpolation on $0,h,k$ versus $0,-1,-2$. Thus in any fixed window length the inverse norms are eventually uniformly bounded. At most two entries in each sufficiently late window can satisfy $|y_j|<e^{-\epsilon j}$ by the state lower bound. Arbitrary window length gives exceptional density zero. For thresholds $1/t$ choose increasing cutoffs $X_t$ beyond which the bad proportion is at most $1/t$. Use each threshold on $[X_t,X_{t+1})$, since earlier bad sets lie in the current one. Hence on a density-one set $J_n\ne0$ and $\log|J_n|=\log n!+o(n)$. Every consecutive triple contains a term of this size. Individual nonvanishing for all indices is open.

Write $D_n=\operatorname{den}R_n\mid L_n=\operatorname{lcm}(1,\ldots,n)$. For primes $p>\max(3,\sqrt n)$ write $n=mp+s$, $0\le s<p$. Then
$$
pR_n\equiv3H_mW_s\pmod p.
$$
Indeed $pH_j$ is integral locally for $j\le n$, factorials kill $k\ge p$ and binomials kill $s<k<p$. For remaining indices use $\binom nk\equiv\binom sk$ and $\lfloor(n-k)/p\rfloor=m$.

There are $O(p^{3/4})$ zeros of $W_s$ modulo $p$ in this residue range. For large primes let $8t\equiv9\bmod p$, $3\le t\le p-2$. The only problematic steps in $2\le x\le p-2$ are $t-1,t$. The pole of $T(x)T(x-1)$ at $9/8$ is removable because the first row of $T(1/8)$ is $(58/27,1/27,0)$ and the top numerator $(-27/8,29/4,1/8)$ at $9/8$ annihilates that matrix. The determinant has cancelling simple zero and pole with nonzero limit. Combine the steps over the rationals before reduction. The map from $t-1$ to $t+1$ is invertible, so all states from 2 except possibly $t$ are nonzero.

Split into intervals omitting $0,1,t$. Three zeros $s,s+h,s+k$ in an interval force $\det O_{h,k}(s)=0\bmod p$ since $s!$ and all other factorials below $p$ are units. Multiplying by the squared product of all $k$ step denominators gives an integer polynomial of degree at most $6k$ with leading coefficient $\pm8^{2k}hk(k-h)/2$ by the limiting determinant, nonzero modulo $p$. Group ordered zeros in disjoint triples, leaving at most two per interval. Spans $k\le H$ account for at most $\sum_{k\le H}6k(k-1)=O(H^3)$ triples, longer ones at most $p/H$. Take $H=\lfloor p^{1/4}\rfloor$.

For $X\le n<2X$, primes up to $X^{2/3}$ cost $O(X^{2/3})$ log weight per index. For larger primes up to $n$, exceptions from numerators of $H_m$ cost the same since $m\le2X^{1/3}$ and $\log\operatorname{num}H_m=O(m)$ by the lcm bound. Exceptions from $W_s$ cost in aggregate
$$
O\left(\sum_{p\le2X}(1+X/p)p^{3/4}\log p\right)=O(X^{7/4})
$$
by dyadic Chebyshev bounds. Only $O(X^{7/8})$ indices lose more than $X^{7/8}$. Summing dyadic blocks and applying the prime number theorem gives on a density-one set
$$
\log D_n=n+o(n),\qquad \log|D_nJ_n|=\log n!+n+o(n).
$$
The denominator of $R_n/W_n$ is at least $D_n$. Since $D_nR_n$ is coprime to $D_n$, primitive extraction divides by at most $W_n$, whose log is $\log n!+o(n)$ by the last positive term and the state bound. **Even the primitive absolute remainder is at least $\exp(n+o(n))$** on this set. Sparse exceptions remain. Inserting an integer polynomial $w(z)$ multiplies each residue by $w(-k)$ and adds $w_{nk}w'(-k)$. The lcm still clears denominators, but the recurrence and density analysis need new justification.

## 34D. Parameter elimination (identity and obstruction)

Put $E_j(z)=\sum_{\nu\ge0}(-z)^\nu/(\nu!(\nu+1)^{j+1})$. On $|u|<1$ expand $e\int_0^1e^{-t}t^u\,dt=e\sum_{j\ge0}(-u)^jE_j(1)$ by domination on compact subdiscs. Adding the upper integral from 33C gives
$$
\mathcal G_{j-1}=eE_j(1)+(-1)^{j-1}e\Gamma^{(j)}(1)/j!,\quad j\ge1.
$$
Set $X=E_1(1)-\delta/e$, $Y=E_2(1)-\mathcal G_1/e$. Then $X=\gamma$ and the quadratic coefficient of $\Gamma(1+u)\Gamma(1-u)=\pi u/\sin\pi u$ gives $2Y-X^2=\pi^2/6$. Substitution $X=r$ adds no independent constraint. At $k+u$ the upper part is $\sum_{j=0}^k(k+u)^{\underline j}+u(1+u)_k(\delta-u\mathcal G_1+O(u^2))$ with rising factorial $(1+u)_k$. The lower part subtracts this from $e(1+u)_k\Gamma(1+u)$. Rational differences through order two recombine the same coefficients without giving local integrality of the lower part.

## 34E. History-isolated exploration and controls (obstruction)

For fixed rational $\theta$, $\log\operatorname{den}(H_n-\theta)\sim n$. Use $L_n\operatorname{den}\theta$ above. For fixed $K$ and $n/(K+1)<p\le n$, eventually $p(H_n-\theta)\equiv H_{\lfloor n/p\rfloor}\not\equiv0$ since only finitely many nonzero rationals occur. Apply the prime number theorem then let $K\to\infty$. An entire multiplier taking nonzero integer values at all late integers and clearing these denominators must have exponential type at least one. Finite sums $\sum c_k/\Gamma(z-k)$ tend to zero there. This covers $1/2$, while the two integrality conditions already exclude $\sqrt2,\sqrt[3]2$ by rationality. All three nonzero controls replace $\gamma$ in the state argument of C. A and B require rational parameters, while reflection alone in D excludes no substitution.

## 34R. Verification and decision

The [exact script](../check34.py) and [expected output](../check34.txt) check finite instances of projected divisibility, adjacent and six-entry content, residues, recurrence and prime bands. The two-step determinant at $9/8$ equals $-49/23409$. Finite tests do not establish density limits.

**Round 35 proposal (open).** Focus on individual rows. For a fixed primitive projection use $|Z_N|/\gcd(Z_N,Z_{N+1})$ to locate unshared factors, accounting first for Euler content $\gcd(B_N,U_N)$. Count only divisors independently guaranteed by digit laws or congruences before estimating the output. Stop if extraction relies on post hoc factorization or uniform divisibility across the six entries. Revisit C only with an independent sparse selection rule or weights changing the modular or real estimates.

**Open Math OS audit.** Kimi completed A and D, Mistral the isolated E. Two DeepSeek tasks stopped after delivery without results. The GLM multi-row task stopped without a final report. Of three targeted reviews Mistral completed the real recurrence review, Kimi the adjacent gcd and singularity review, and GLM modular counting stopped without a final report. Five deliveries and four stops. Interrupted outputs were excluded. The lead supplied the lattice basis, density argument and primitive bound. Kimi flagged the skipped intermediate state, which is omitted from the count. No closed-source subagents, Lean formalization or external peer review.
