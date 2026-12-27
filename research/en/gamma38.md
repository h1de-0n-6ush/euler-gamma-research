# Round 38 — Shifted moments, primitive height and the elimination window

> All three 38Z reviews have returned, bringing the total to 24 Open Math OS deliveries. This is an internally reviewed research note, without external peer review.

[中文](../gamma38.md) · [Detailed derivations in Chinese](../lead38.md) · [Exact checks](../check38.py)

**The irrationality of Euler's constant remains open.** A shifted kernel improves both primitive height and primitive remainder for a three-constant form on a density-one set. Eliminating two constants loses the benefit in the synchronized range.

## Moment arithmetic and the shifted kernel

Write $F=e\gamma+\delta$, with $\delta$ the Euler–Gompertz constant. By [37A](gamma37.md),
$J(P)=e\int_{[0,1]^2}Pe^{-xy}=AF+Be+C$.
For $x^iy^j$, $i<j$, the triple is $(0,(i!-j!)/(j-i),(u_j-u_i)/(j-i))$, where $u_i=i!\sum_{k=0}^i1/k!$. On the diagonal it is $(i!,-i!H_i,c_i)$ with $c_0=0,c_{i+1}=(i+1)c_i+u_i$. The image of integer polynomials supported on $[s,2s]^2$ is
$s!\mathbb Z\times(s!/L_s)\mathbb Z\times\mathbb Z$, $L_s=\mathrm{lcm}(1,\ldots,s)$. Indeed the divided difference is integral in the last coordinate by the falling factorial expansion of u. For the second coordinate cancel denominators above s against $i!/s!$ on the diagonal. Integration by parts with adjacent indices gives $(0,j!,-u_j)$ for $j=s,s+1$ if $s\ge2$. Subtraction after multiplying the first row by $s+1$ gives the third unit. Use gaps equal to each maximal prime power at most s from index s to attain the second-coordinate minimum valuation, then use Bézout and the diagonal at s. For $s=1$ the three distinct rows have determinant of absolute value one.

For any integer multiple of $(1-x)^n(1-y)^n$ in the polynomial ring,
$$C+AV_\ell\in(n!)^2\mathbb Z_\ell,\qquad V_\ell=\sum_{k\ge0}(-1)^kk!.$$
Indeed $u(z)=\sum_{k\ge0}z^{\underline k}=1+zu(z-1)$ has termwise derivatives converging on $\mathbb Z_\ell$ since deleting one factor still leaves valuation at least $\lfloor k/\ell\rfloor-1$. Thus $u'(i)=c_i+i!V_\ell$. The divided difference of each partial sum, with derivatives on the diagonal, is an integer polynomial in both indices. Its double nth difference contains $(n!)^2$. Pass to the limit at finitely many indices.

The user proposed the two directions, projection lattice and elimination. Write $Q_n=[xy(1-x)(1-y)]^n$, $H=h+k$, $s=n+2H$. For $P=Q_n(xy)^{2H}(x-y)^{2h}(x+y-1)^{2k}$ the lead found the unique optimal exponential ratio $n:h:k=30:2:1$. At $(2/3,1/2)$ the s-th root is always $1/18$. Stationarity gives the ratio. The logarithm is strictly concave on each triangle, reflection across $x+y=1$ favors the upper half, and exchange gives two equal leading saddles. Laplace's method gives order $18^{-s}/s$ at the optimum. The angular average at conjugate arguments of modulus $\sqrt t$, integrated against $e^{-t}dt$, gives $(-1)^h A>0$. The highest diagonal index is $2s-H$ and restricting to angles between $2\pi/3$ and $3\pi/4$ and t within one above that index gives $\log|A|=\log((2s-H)!)+O(s)$. For fixed positive $H/s$, the real integral below over $2s<t<2s+1$, $2<y<3$ gives $I\ge(2s)!e^{-O(s)}$, hence $C=eI(1+o(1))$. The coefficient sum bound $4^{n+h}9^k$ gives the matching upper scale. Multiplying by $(xy)^{2l}D^{2l}$ with $D=3xy-1$ or $(2x-1)(2y-1)$ improves the rate at equal degree for small fixed positive $l/s$ since both peaks are zeros and the complement of their neighborhoods has an exponential gap. No primitive advantage is inferred for these variants.

The lead's alternative is $T_m=(xy)^{2m}[(1-x)(1-y)]^m$. Put $S=\log m!$. For the three rows obtained by multiplying $(xy)^r[(1-x)(1-y)]^n$ by $1,x,xy$, take $r=n$ or $2n$, $d'=r+n$. Write $b_i=J_i/J_0$ for $i=1,2$. The diagonal formula gives $A_1<0$, $A_2\ge(r+1)A_0$, $A_0\ge d'!$. Termwise integration gives
$$I=-B-\gamma A=\int_0^\infty e^{-t}\log t\int_0^1P(t^v,t^{1-v})\,dv\,dt.$$
For the three multipliers $1,x-b_1,xy-b_2$, the part below one costs at most one and the remainder is nonnegative. Restricting to $d'<t<d'+1$, $|v-1/2|\le1/\log d'$ gives each integral at least $d'!\exp(-O(\sqrt{d'}))$. Subtract $b_i$ times row zero in coordinates $(A,I,J)$. The remaining A entries have opposite signs and the I entries are positive, proving independence. All coordinates are bounded by $d'!\exp(O(\sqrt{d'}))$ by $A_0\le d'!\sum n^k/(k!)^2$, angular Cauchy–Schwarz and $|I_i|\le1+(d'+2)!$.

For T the three rows are integral and each content is a multiple of $\gcd((2m)!/L_{2m},(m!)^2)\ge(m!)^2/L_{2m}$. The determinant is at most $((3m)!)^2e^{O(m)}$ by replacing the last column by J. Hence each content has log $2S+O(m)$. For T, log primitive height is $S+O(m)$ and log primitive remainder is $-2S+O(m)$ by the squared beta integral. This matches the limiting exponent permitted by [Fischler–Rivoal, Theorem 1](https://arxiv.org/pdf/2301.01158) for $1,e^z,e^z\operatorname{Ein}(z)$ at 1. If $f_j$ is the content of $Q_j$, then $j!/L_j\mid f_j$ and $f_jf_{j+1}$ divides the common minor divisor of [35B+](gamma35.md) by [30D](gamma30.md). Its mean bound yields $\sum_{j\le X}|\log(f_j/j!)|=O(X^2)$. In the upstream counting step a nonzero observation polynomial has at most $O(k)$ roots per pair $0<h<k$, giving $O(H^3)$ short triples. Restricting to multiples of three preserves density one. Both log primitive height and log primitive remainder of $Q_{3l}$ exceed those of $T_{2l}$ by $l\log l+o(l\log l)$ on that set.

## Exact elimination and auxiliary precision (38Z-3)

Use the primitive T and xT rows indexed by 0 and 1. Write $\Delta=A_0C_1-A_1C_0$, $R=B_0A_1-B_1A_0$, $Z=B_0C_1-B_1C_0$. Positivity gives $\Delta>eR>0$, both logs $2S+O(m)$. For any reduced $u/d\to\delta$ set $E=\delta-u/d$, $W_i=dC_i+uA_i$. Their maximum absolute value has log $\log d+S+O(m)$ by $A_0W_1-A_1W_0=d\Delta$. The eliminated pair is $(d\Delta,dZ+uR)$. Its exact content is
$$G=h_0\gcd(\Delta,(dZ+uR)/h_0),\qquad h_0=\gcd(d,R).$$
Indeed $d/h_0$ is coprime to the second entry divided by $h_0$. With $w_0=\gcd(W_0,W_1)$, $\mathrm{lcm}(w_0,h_0)\mid G$. Also $G\mid h_0 w_0|\det V|$, where V consists of the three primitive rows. Multiply $(W_1,-W_0,0)/w_0$ by V and its adjugate. The triple content divides the determinant, and the first two entries can gain at most a factor d because $dC=-uA$. Finally $G/w_0$ divides $dZ+uR$, giving the claim. Thus the primitive denominator $q=d\Delta/G$ has $\log q\ge\max(0,S-\log d,\log d-2S)-O(m)$.

Set $r_m=-(dZ+uR)/(d\Delta)$. Exactly
$$q(\gamma-r_m)=dR(\theta_m-E)/G,\qquad
\theta_m=(I_1J_0-I_0J_1)/R>0.$$
Using the unscaled rows, positivity above and $J_0$ between $\mathrm{Beta}(2m+1,m+1)^2$ and e times that quantity give $\log\theta_m=-\log(3m)!+2m\log(4/27)+O(\sqrt m)$. The form is nonzero and tends to zero precisely if eventually $E\ne\theta_m$ and $G/(dR|\theta_m-E|)\to\infty$. Along a specified subsequence put $D_0=\log d$, $T=-\log\theta_m$. For $d>1$, $E\ne0,\theta_m$, set $\mu_m=-\log|E|/D_0$ and $\rho_m=\log(|E-\theta_m|/\max(|E|,\theta_m))$. Exactly
$$\log|q(\gamma-r_m)|=D_0+\log R-\log G-\min(\mu_m D_0,T)+\rho_m.$$
For $E=0$ use T and zero correction. Exact equality $E=\theta_m$ gives a zero form. Assume eventual nonvanishing, $\rho_m=o(S)$, $D_0/S\to\lambda\in(0,\infty)$, $\log G/S\to g_0$ and $\mu_m\to\mu\in[0,\infty]$. Then the net log divided by S tends to $\lambda+2-g_0-\min(\lambda\mu,3)$. A negative limit suffices, a positive limit excludes small forms. At zero the exact expression must tend to negative infinity, a fixed negative upper bound does not suffice. Use the exact expression or subsequences if limits fail. For precision 0, 1 or 2 one needs respectively $g_0\ge\lambda+2,\max(2,\lambda-1),\max(2-\lambda,\lambda-1)$. Saturation occurs at $\mu\lambda=3$. For precision 2 the minimum necessary gain is $1/2$ at $\lambda=3/2$, precisely where cancellation needs checking.

**Conditional implication and Z3 correction.** If $0<\lambda<1$ and $\liminf\mu_m>1+2/\lambda$, then $dR(\theta_m+|E|)\to0$ since both decay exponents exceed $\lambda+2$. This upper bound works even with $G=1$. It does not imply $E=o(\theta_m)$, for which $\liminf\mu_m>3/\lambda$ would suffice. Instead $\log q\ge(1-\lambda+o(1))S$ excludes infinitely many equalities $r_m=\gamma$: any such equality would make the target rational and every equality would have the same reduced denominator. No nonresonance assumption is needed here.

No such auxiliary subsequence is known. The superquadratic hypothesis cannot hold for all consecutive m with this growth: neighboring log denominators have ratio tending to one, so the sum of errors is $o(1/(d_md_{m+1}))$, incompatible with distinct reduced fractions. Eventual equality contradicts denominator growth.

## Mixed determinant and integer threshold (38X, 38Y, 38Z-1)

Let $(D,U)$ be the unreduced Euler row from [36](gamma36.md), $\xi_N=\gamma+(\delta-U/D)/e$. For any bounded $p/q$, append $(qD,-pD,-qU)$ to two of $Q_j,xQ_j,xyQ_j$ giving a nonzero determinant. Independence suffices since all three satisfy the same estimates. Multiply the second column by $L_{j+1}$, necessary since even $xQ_1$ has $B=1/2$. Both auxiliary rows now have the first two entries divisible by $j!$. At each prime add $V_\ell$ times the first column to the third. The auxiliary entries contain $(j!)^2$ by double differences. The Euler entry contains $(N!)^2$ by expanding the factorial tails in the formula of Round 36:
$$D V_\ell-U=N!\sum_{a\ge0}(-1)^a a!\sum_{b=0}^N(-1)^b\binom Nb\binom{a+b}a
=N!\sum_{a\ge N}(-1)^{a+N}a!\binom aN.$$
The integer determinant therefore contains $(j!)^2\gcd(j!,(N!)^2)$. At infinity replace the original third column by the linear forms. Each auxiliary remainder is at most $e16^{-j}$, and the last entry is $eqD(\xi_N-p/q)$. Expanding and using $\binom{2j}j\le4^j$ yields
$$qD(1+16^j(2j)!|\xi_N-p/q|)\ge4^j\gcd(j!,(N!)^2)e^{-O(\sqrt j)}/L_{j+1}.$$
This strengthens the three-consecutive-row version 38X. The separate T pair gives $|\xi_N-r_m|\le (4/27)^{2m}e^{O(\sqrt m)}/(3m)!$ by expanding $(W_1J_0-W_0J_1)/(ed\Delta)$ in the original rows. For $1\le N=O(m^2)$ the reverse triangle inequality gives $|r_m-\gamma|\ge|\xi_N-\gamma|/2$ eventually since $\delta-U/D=\exp(-4\sqrt N+O(1))$. The sign of the form is negative.

Choose successively the largest integers j and $N_*$ satisfying
$$16^j(2j)!4^{2m}\le(3m)!27^{2m},\qquad N_*!L_{j+1}\le j!4^j.$$
Both $r_m=r_{m,N}$ and $q=q_{m,N}$ depend on N. Uniformly for $j\le N\le Cm$ with fixed $C>3/2$ the gcd is $j!$ and $\log(q|r_m-\gamma|)\ge\log(N_*!/N!)-O(\sqrt m)$. For $N<j\le2N$ the loss from $j!$ divides $\binom j{j-N}$, subexponential for $N/j\to1$. For fixed ratios below one, the loss is at most $4^N$ and the factorial gap dominates. For $j>2N$ the gcd is $(N!)^2$ and the adjugate bound covers small N. Thus a gap $N_*-N$ growing faster than $\sqrt m/\log m$ excludes small forms. This is a sufficient exclusion, not a feasibility threshold.

Put $t=\log m,h=3/2,a=\log(32/27),b=\log4-1,c=\log h,f=\log12$. With $x=j/m-h,y=N_*/m-h$, rounding costs $O(t)$ in each logarithm. Stirling and the [prime number theorem with remainder](https://people.math.harvard.edu/~elkies/M229.18/pnt.pdf) first give $x,y=O(1/t)$ and then
$$a+(t+f)x+x^2/3=O(t^{-3}),\qquad(t+c)(y-x)+(y^2-x^2)/3=b(h+x)+O(t^{-3}).$$
Matching coefficients yields
$$x=-a/t+af/t^2+w/t^3+O(t^{-4}),\quad w=-af^2-a^2/3,$$
$$y=\kappa/t+\nu/t^2+\omega/t^3+O(t^{-4}),$$
where $\kappa=hb-a=0.4095425049\ldots$, $\nu=af-ab-c(\kappa+a)=0.1216088791\ldots$, $\omega=w+afb-c(\nu-af)-(\kappa^2-a^2)/3=-0.8200348849\ldots$. The proposed 0.1904970104 equals $\nu+ac$.

## Beyond the window (38Z-2)

For fixed $C>0$ and $1\le N\le Cm^2$, $E>0$ and $\log(\theta_m/E)\le-3m\log m+O_C(m)$, giving a strictly negative form eventually since $dR/G>0$. For every requested scale, $d=D/c_N$ with $c_N=\gcd(D,U)$, and the exact net log is $\log d+\log\Delta-\log G-4\sqrt N+O(1)$. On a natural-density-one set of m, [35AB](gamma35.md) gives $\log d/S\to1.5,2,3$ for $N=\lfloor1.5m+c' m/t\rfloor$ with fixed $c'>\kappa$, $2m,3m$ respectively. The maps eventually have bounded multiplicity. The respective intervals for the net log and log primitive height divided by S up to $o(1)$ are $[0,3.5],[0,4],[1,5]$. Only the third implies divergence. In the first two, small forms require $\log q-4\sqrt N\to-\infty$.

For $M\le m<2M$, $N=\lfloor m^\alpha\rfloor\asymp X=M^\alpha$, each prime contributes $O(X\log^2 X)$ in aggregate by 35A and $c_N\mid(N!)^2$. For $\alpha=3/2$ sum to $Y=M^{1-\epsilon}$ at cost $o(MX\log X)$. The rest costs at most $2N(\log N-\log Y+O(1))$ per row by Mertens. For squares take $Y=M^{3/2-\epsilon}$. By [31V](gamma31.md), the residue zeros of D modulo odd p number $O(p^{2/3})$ and each has at most two square roots. Hence primes up to Y contribute at most
$$O\left(X\sum_{p\le Y}p^{-1/3}\log p+MX\sum_{p\le Y}p^{-4/3}\log p\right)=o(MX\log X)$$
with 2 handled separately. Apply the same tail bound, Markov's inequality and a diagonal choice of vanishing errors on dyadic blocks. On density one, $\log d/(N\log N)$ is at least $1/3-o(1)$ and $1/2-o(1)$ respectively. Both log primitive height and net log are then asymptotic to $\log d$. Exceptional subsequences remain open.

## Audit and scope

The lead derived the shifted family, determinant bounds and window. Open Math OS delivered 10 explorations, 6 reviews and 5 supplemental reviews before 38Z. Three additional reviews covered the expansion (Z1), sparse estimates and eventual sign (Z2), and the content and precision criterion (Z3). The lead repaired the nonvanishing argument and added the restriction on consecutive indices. A corrected A1's reversed optimization. T1, T2 and L led to explicit positivity and noncancellation checks. BASE clarified root counting, W checked content and U examined uniqueness. X1/X2 and Y1/Y2 prompted explicit small-index estimates, column clearing, separate row choices and the reverse triangle bound. D did not settle the reduced denominator, E supplied no target-specific lifting and F did not exclude shifted controls. General elimination identities alone do not distinguish $1/2,\sqrt2,\sqrt[3]2$. Finite checks in check38.py are evidence only. No Lean certification, priority claim or irrationality proof is made. Related work includes [simultaneous Padé approximation](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.914/).

The Euler-independent divisor $g_b=\gcd(\Delta,R,Z)$ divides both eliminated coefficients and $\det V$. Its log is $O(m)$. The table uses $m=32$, with natural logs rounded for display. The 15 exact content checks give no asymptotic upper bound on G.

| N | log d | log G | log q |
|---:|---:|---:|---:|
|57|188.109|15.307|570.676|
|64|218.441|15.307|601.009|
|96|358.055|15.307|740.623|
|181|786.643|15.307|1169.210|
|1024|6130.055|15.307|6512.623|
