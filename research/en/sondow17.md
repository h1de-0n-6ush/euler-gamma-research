> [中文](../sondow17.md) | English

# 17B: Exact Logarithmic Decomposition of Sondow Double Integrals and the Tightened Positive-Binet-Kernel Window

This note completes two tasks: first, we prove the exact logarithmic formula for general polynomial-weighted Sondow double integrals, correcting 16D's loose phrasing that Sondow integrals are automatically log-free, and characterize their log-free subspace and positivity bounds; second, we rigorously tighten 16A's unconditional positive-Binet-kernel divergence threshold to $\delta_0=0.015$ via an Arb interval certificate and prove that smooth-support prime constraints remove only $o(N)$ indices.

## 1. Exact Sondow Decomposition and Correction of 16D

Let $P(x,y)=\sum_{0\le a,b\le N}c_{a,b}x^ay^b\in\mathbb Q[x,y]$ satisfy $P(1,1)=0$. Writing $u=1-x, v=1-y$ near $(1,1)$ gives $P=O(u+v)$ and $(1-xy)(-\log(xy))\asymp(u+v)^2$, so the integrand is $O((u+v)^{-1})$, absolutely integrable on $[0,1]^2$.

**Proposition 1.** For every $P$ with $P(1,1)=0$,
$$
\boxed{
J(P):=\iint_{[0,1]^2}\frac{P(x,y)}{(1-xy)(-\log(xy))}\,dx\,dy
=A(P)\gamma-\sum_{a=0}^N c_{a,a}H_a-\sum_{m=1}^N \lambda_m(P)\log m,
}
$$
where $H_0=0$,
$$
A(P)=\sum_{a=0}^N c_{a,a},\qquad
\lambda_m(P)=\sum_{0\le a<m\le b\le N}\frac{c_{a,b}+c_{b,a}}{b-a},
$$
and identically $\sum_{m=1}^N\lambda_m(P)=-A(P)$.

**Proof.** Expand $((1-xy)(-\log(xy)))^{-1}=\sum_{r\ge0}\int_0^\infty(xy)^{r+t}\,dt$ truncated to $0\le r\le R$: diagonal terms ($a=b$) yield $\log R+\gamma-H_a+o(1)$, while off-diagonal terms ($a\ne b$) yield $\log R-(\log(b!)-\log(a!))/(b-a)+o(1)$. Since $P(1,1)=0$, $\log R$ cancels identically; rewriting $\log(b!)-\log(a!)=\sum_{m=\min(a,b)+1}^{\max(a,b)}\log m$ gives $\lambda_m(P)$ and $\sum_{m=1}^N\lambda_m(P)=\sum_{a\ne b}c_{a,b}=-A(P)$. $\square$

**Erratum to 16D (Classical Sondow Kernels Are Not Log-Free).** Already at $n=1$ ($N=2$), Sondow's classical kernel $P(x,y)=x(1-x)y(1-y)$ has $A(P)=2$, $\sum c_{a,a}H_a=5/2$, and $\lambda_2(P)=-2$, giving
$$
\iint_{[0,1]^2}\frac{x(1-x)y(1-y)}{(1-xy)(-\log(xy))}\,dx\,dy=2\gamma-\frac52+2\log2
$$
(verified to 40 digits in [sondow17.py](../sondow17.py)). In general, $x^n(1-x)^ny^n(1-y)^n$ retains prime logarithms and does not automatically yield a log-free form $A_n\gamma-B_n$.

## 2. Exact Log-Free Subspace Dimension, Diagonal Family, and Positivity Bound

By $\mathbb Q$-linear independence of prime logarithms, $J(P)$ is log-free iff $\sum_{m=1}^N\lambda_m(P)v_p(m)=0$ for every prime $p\le N$. For any log-free $P\in\mathbb Z[x,y]$, $D_N J(P)\in\mathbb Z\gamma+\mathbb Z$ with $D_N=\operatorname{lcm}(1,\ldots,N)$ (no extra factorial denominator).

**Theorem 1.**
1. Inside the $(N^2+2N)$-dimensional space $\{P:P(1,1)=0\}$, the $\pi(N)$ log-free constraints are linearly independent, so the log-free Sondow subspace has exact dimension $N^2+2N-\pi(N)$. Indeed, for each prime $p\le N$, $P_p(x,y)=x^{p-1}y^p-1$ satisfies $P_p(1,1)=0$ and $\lambda_m(P_p)=\mathbf1_{m=p}$.
2. Every purely diagonal polynomial $P(x,y)=Q(xy)$ with $Q(1)=0$ is automatically log-free but satisfies $A(P)=Q(1)=0$, eliminating $\gamma$ completely (e.g., $Q(z)=z^r(1-z)^s$ for even $s\ge2$ yields $J(P)=1/(s\binom{r+s}s)$ and $D_{r+s}J(P)\to+\infty$; likewise the off-diagonal nonnegative log-free example $P=(1-x)^2(1-y)^2+3(x-y)^2$ gives $A=0, J=1/2$).
3. For every $P(x,y)\ge0$ on $[0,1]^2$, using $1-xy\le1$ and $\iint_{[0,1]^2}(-\log(xy))\,dx\,dy=2$, Cauchy–Schwarz gives
$$
\boxed{J(P)\ge\frac12\left(\iint_{[0,1]^2}\sqrt{P(x,y)}\,dx\,dy\right)^2.}
$$

**Open Boundary:** With *real* coefficients normalized by $A(P)=1$, linear programming drives $J(P)/A(P)$ down to $8.4\times10^{-6}$ at $N=6$ merely by fitting $\gamma$ with real weights. Over nonzero *integer* nonnegative log-free $P\in\mathbb Z[x,y]$, elementary 2D Chebyshev lower bounds give only $c N^{-O(1)}16^{-N}<e^{-N}$, leaving the asymptotic behavior of $\inf D_N J(P)$ open.

## 3. Tightened Positive-Binet-Kernel Window ($\delta_0=0.015$) and Smooth-Support Non-Gain

Returning to [16A](binet16.md), let $c\in\mathbb Z^N\setminus\{0\}$ satisfy $K(t^2)=\sum_{k=j_0}^N c_k/(t^2+k^2)\ge0$ ($\forall t>0$) with $j_0=\min\{j:c_j\ne0\}=uN+O(1)$.

**Theorem 2 (Unconditional Threshold $\delta_0=0.015$).** Using the reduced degree $\deg P\le N-j_0$ ($m\le(N-j_0)/2$) and restricting the integral to $[1,bN^2]$ ($b>0$, where $z\ge1\Rightarrow U^2+zV^2\ge j_0^{-2}(U^2+j_0^2V^2)$, losing only the polynomial factor $j_0^2\le N^2$), we obtain
$$
\log I(c)\ge -N\bigl(F_{\mathrm{red}}(u,b)+o(1)\bigr),\qquad
F_{\mathrm{red}}(u,b)=2\pi\sqrt b+\int_u^1\log\frac{v^2+b}{v^2-u^2}\,dv
+(1-u)\operatorname{arccosh}\!\left(1+\frac{2u^2}{b}\right).
$$
Here $\sum_{k=j_0+1}^N\log(k^2-j_0^2)=\log\frac{(N-j_0)!(N+j_0)!}{(2j_0)!}$ is evaluated via Stirling's formula, avoiding endpoint singularities, and on the compact set $u\in[0.008,0.015]$ with piecewise explicit rational $b_i\ge b_{\min}>0$, all Stirling and monotone trapezoidal remainders are uniformly $O(\log N/N)$. [sondow17.py](../sondow17.py) partitions $[0.008,0.015]$ into 70 subintervals of width $10^{-4}$ and rigorously certifies via Arb ball arithmetic that $\sup_{u\in[0.008,0.015]}\inf_{b>0}F_{\mathrm{red}}(u,b)\le0.99802<1$ (pointwise $F_{\mathrm{red}}(0.015)\approx0.99676$, $F_{\mathrm{red}}(0.016)\approx1.02773$). Combined with 16A's closed-form bound on $(0,0.008]$, this unconditionally pushes $L_N I(c)\to+\infty$ to **$\delta_0=0.015$**.

**Theorem 3 (Smooth-Support Zero-Forcing Removes Only $o(N)$ Indices).** Adding $\sum_{j=j_0}^N c_j\log j=0$ forces $c_j=0$ whenever $j\in[j_0,N]$ is divisible by a prime $p>r:=N-j_0$ (since $[j_0,N]$ contains at most one multiple of $p$). For fixed $u\in(0,1)$, every such index has the form $kp$ with $k\le1/(1-u)=O_u(1)$; for each fixed $k$, at most $\pi(N/k)=O(N/\log N)$ primes occur, so the log-free constraint forces at most **$O_u(N/\log N)=o(N)$** zero coordinates and yields no exponential degree reduction (this does not assert that every feasible vector uses the full remaining support). Thus the full-integer positive-kernel regime $j_0\in(0.015N,N)$ remains genuinely open.
