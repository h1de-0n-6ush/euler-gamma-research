# Round 37 · Common moments, factorial descent and fixed parameters

[中文](../gamma37.md) · **Irrationality of Euler's constant remains open.** Definitions and minor orientations follow [36A and 36E](gamma36.md).

## 37A/E · Moment lattice and determinants (proved)

Set $J(P)=e\iint_{[0,1]^2}P e^{-xy}=A(e\gamma+\delta)+Be+C$. Use the following formal triples without assuming independence of constants. Put $u_i=i!\sum_{k=0}^i1/k!$, $E_i=i!-u_i/e$. Integrating total derivatives in each variable gives

$$
K_{ij}=J(x^iy^j)/e,\quad
(i+1)K_{ij}-K_{i+1,j+1}=E_j,\quad
(j+1)K_{ij}-K_{i+1,j+1}=E_i.
$$

Thus for $i<j,d=j-i$ the triple is $(0,(i!-j!)/d,(u_j-u_i)/d)$, symmetric in the indices. Since $u_i=iu_{i-1}+1$, induction from $u_d\equiv u_0\bmod d$ gives integral last coordinate. On the diagonal start at $(1,0,0)$ and multiply by $i+1$ then subtract $(0,i!,-u_i)$. Thus $A=\sum_i i!c_{ii}$.

For integral kernels of degree at most $m\ge1$ in each variable the image is exactly $\mathbb Z\times L_m^{-1}\mathbb Z\times\mathbb Z$, $L_m=\operatorname{lcm}(1,\ldots,m)$. Indeed $1,x,xy$ generate the ordinary integer lattice and the second coordinate for $x^j$ is $1/j-(j-1)!$. Apply Bézout. Scaling by $m$ alone fails for $m=3,P=x^2$.

Take two rows $(bA,aA+bB,bC)$ and the fixed third row $(B_N,0,-U_N)$. As both kernels vary freely the determinants generate

$$
\frac b{L_m}\gcd(bU_N,aL_m B_N,bB_N)\mathbb Z.
$$

This follows by evaluating the three pairs of basis vectors and using bilinearity. It requires no hypothesis $\gamma=a/b$ and gives no primitive height guarantee for a specific positive kernel.

## 37P · Growing multiplicities (lead derivation pending independent review)

Put $Q_n=[x(1-x)y(1-y)]^n$. The fixed multiplier $(x-y)^2$ gives only an asymptotic relative factor $1/(4n)$ by Laplace's method (negative log-phase Hessian $8I$, difference variance $1/(4n)$). Instead take

$$
P_{n,h}=Q_n(xy)^{2h}(x-y)^{2h},\qquad n=64h,\quad h\ge1.
$$

The support lies in $[n+2h,2n+4h]^2$, so every nonzero index difference divides both factorials. All three coordinates are integral. Angular averaging at $x=re^{it},y=re^{-it}$ selects the diagonal. The sign is $(-1)^h$ since $(1-x)(1-y)=|1-x|^2$ and $(x-y)^2=-4r^2\sin^2t$. Integrate at $r=\sqrt s$ against $e^{-s}ds$ on the positive axis to obtain $(-1)^h A>0$.

By $1-z\le e^{-z}$ we have $Q_n\le16^{-n}\exp(-2n(x-y)^2)$. Maximize $u^h e^{-2nu}$ for $u=(x-y)^2$. With $J(Q_k)\asymp16^{-k}/k$ from [33B](gamma33.md), at equal degree in each variable

$$
0<\frac{J(P_{n,h})}{J(Q_{n+2h})}\ll n\left(\frac{256h}{2en}\right)^h=n(2/e)^h.
$$

Dividing the new triple by its content can only improve this bound. The benchmark is the unreduced integral form. Comparison after reducing both triples, coefficient heights and elimination of $e,\delta$ remain open.

## 37B · Extra factor and exact 2-adic law (proved)

Let $K_n=C_n/(n!)^3$, $\eta=L_{n+1}/L_n$, $F_n=(n+1)/\eta$. At each prime take $V=\sum_{j\ge0}(-1)^jj!$. By [33A and 33D](gamma33.md) and [35E](gamma35.md) these quantities are locally integral

$$
a_i=q_i/i!,\quad b_i=L_ip_i/i!,\quad
e_i=(s_i-q_iV)/(i!)^2,\quad f=(U_n-B_nV)/(n!)^2,\quad \rho=L_nR_n.
$$

Substitute into $C_n=L_n(D_nU_n-B_nP_n+R_nS_n)$ and cancel $V$ to obtain

$$
\frac{K_n}{F_n}=n!(\eta b_na_{n+1}-b_{n+1}a_n)f
+\eta(n+1)(\rho a_n-B_nb_n)e_{n+1}
+(B_nb_{n+1}-\eta\rho a_{n+1})e_n.
$$

Thus $F_n\mid K_n$. At 2, $a_i$ is odd (the $k=1$ term is $i^2(i+1)$ and higher terms contain consecutive factors). For $i\ge2$, $b_i$ is odd since $p_i/i!-3H_i a_i$ is integral and $L_iH_i$ is odd. The explicit sum for $s_n$ gives

$$
e_n=-\sum_{k=0}^n\binom nk\binom{n+k}k\sum_{t\ge0}(-1)^{n-k+t}(n-k+1)_t\equiv n\pmod2.
$$

For $k>0$ the weight contains an even central binomial factor. For $k=0$ only two terms matter. For even $n\ge2$, $B_n$ is odd, $\rho$ even (even weights for $k\ge1$), and $\eta$ odd, giving odd quotient. For odd $n\ge5$, $B_n\equiv2\bmod4$ since terms 2 and 3 together contribute $2\binom{n+1}3\equiv0\bmod4$. In $\rho$ the weights for $k\ge4$ are multiples of four, the harmonic brackets times $L_n$ for $k=2,3$ are even and terms 0 and 1 each give $2\bmod4$ (same largest power of two up to $n$ and $n-1$). Thus $\rho\equiv0\bmod4$ and the quotient is $2\bmod4$.

$$
v_2(K_n)=\begin{cases}
0 & n=1\text{ or even } n\ge2,\\
3 & n=3,\\
v_2(n+1)+1-\mathbf1_{\{n+1=2^j\}} & n\ge5\text{ odd}.
\end{cases}
$$

Direct evaluation gives $K_1=-5,K_3=-13544$. Thus no divisor of $K_n$ can contain the full $n!$ for large $n$. The missing power of two costs only $O(n)$ logarithmically, leaving compensation by other primes open.

## 37C · Nonvanishing and denominators after elimination (using upstream asymptotics)

Set $Y_n=C_n/(L_nD_n)=-M_n+\varepsilon_n$, $y_n=D_n/(n!)^2$ where defined.

$$
\mathcal LX_n=X_{n+2}-2(n+2)X_{n+1}+(n+1)^2X_n,\quad
\mathcal TX_n=n(n+3)\mathcal LX_{n+1}-(n+1)(n+2)\mathcal LX_n.
$$

By 36A, $\mathcal LM_n=en/(n+2)$, so $\tau_n=\mathcal TY_n=\mathcal T\varepsilon_n$. Write $\alpha_i=p_i/q_i-\gamma$, $r_n=R_n/B_n-\gamma$. Inputs from [33B](gamma33.md), [36A](gamma36.md) and [Hessami Pilehrood et al., Theorem 1](https://arxiv.org/pdf/1010.1420) are

$$
D_n\sim c_D16^n(n!)^4,\quad I_n\sim c_I16^{-n}/n,\quad
q_n\sim c_q(2n)!n^{-1/4}e^{\sqrt{2n}},\quad
\alpha_n\sim2\pi e^{-\sqrt{8n}},\quad r_n\sim2\pi e^{-4\sqrt n}
$$

All constants are positive. $D_0=-2,D_1=7$ do not determine the eventual sign. The first draft incorrectly inferred a difference equivalent to $\alpha_n$ from a ratio tending to one. Instead use 36E with the same $B_n,r_n$ in both terms,

$$
\varepsilon_n=\frac{B_n}{D_n}
[q_{n+1}(r_n-\alpha_{n+1})I_n-q_n(r_n-\alpha_n)I_{n+1}]
\sim-\frac{B_nq_{n+1}\alpha_{n+1}I_n}{D_n}.
$$

Indeed $r_n=o(\alpha_{n+1})$ and the second term divided by the first is $O(n^{-2})$. Pascal's identity applied to $B_n/n!=\sum_j\binom nj/j!$ gives $B_{n+1}/B_n\le2(n+1)$. Thus $\varepsilon_{n+1}/\varepsilon_n=O(1/n)$. The four coefficients of $\mathcal T$ have degrees $4,4,3,2$ in order, with first coefficient $-(n+1)^3(n+2)$. Therefore

$$
\boxed{\tau_n\sim(n+1)^3(n+2)B_nq_{n+1}\alpha_{n+1}I_n/D_n>0.}
$$

Bound above by $\sum n^j/(j!)^2\le e^{2\sqrt n}$ and below by the term $j=\lfloor\sqrt n\rfloor$ (the falling factorial divided by $n^j$ stays bounded below). Then $\log(B_n/n!)=2\sqrt n+O(\log n)$. Stirling gives

$$
\log \tau_n=-n\log n+(1-6\log2)n+(2-\sqrt2)\sqrt n+O(\log n).
$$

As $L_n\mid n!$, put $d_n=\operatorname{den}Y_n=|y_n|/\gcd(|y_n|,(n!/L_n)K_n)$. Nonzero reduced numerator gives

$$
-\log\tau_n\le\log\operatorname{den}\tau_n\le
\log\operatorname{lcm}_{0\le j\le3} d_{n+j}\le8n\log n+O(n).
$$

If the maximum of $v_p(d_{n+j})-v_p(c_j)$ for the four weights $c_j$ is positive and unique it equals the final denominator valuation. Ties require adding unit parts. Optimality remains open. This lower bound comes from a nonzero rational and does not establish irrationality.

## 37D/F/G · Limits and audit

For reduced $a/b$ let $g=\gcd(D,P,S)$. Orthogonality to the cross product implies $D/g$ divides $(P/g)q_i-(S/g)p_i$ on each row. Thus $t=\gcd(D/g,(bP-aS)/g)$ divides $(bp_i-aq_i)S/g$. When $b$ is coprime to $t$, $S/g$ is invertible modulo $t$, yielding two consecutive zeros. This works for any such parameter. No extra congruence follows here from $\gamma=a/b$.

The cubic multiplicity problem of 36C remains open. Scale alone allows a whole block to map to one point. The isolated Binet polynomial approach lacks a general bound or construction. The dyadic extrapolation $(m+1)H_{2^m}-mH_{2^{m+1}}$ returns to the harmonic approach with powers of two in the denominator subject to coefficient cancellation. Neither produced a vanishing primitive form. The elimination above does not test equality with $1/2,\sqrt2,\sqrt[3]2$.

Open Math OS delivered 12+5+5 reports. Run `python research/check37.py` from the repository root. Finite regression only. The comparison covers classical approximants including [Gamma quotient approximations](https://www.sciencedirect.com/science/article/pii/S001935770980027X). No priority claim.
