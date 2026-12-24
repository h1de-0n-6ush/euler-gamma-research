> [中文](../binet16.md) | English

# 16A: Lukács–Chebyshev Barrier for Positive Binet Kernels and the Log-Free Harmonic Lattice

This note analyzes all log-free integer harmonic linear combinations $\sum_{j=1}^N c_j h_j$ ($c_j\in\mathbb Z$, $h_j=H_j-1/(2j)$). We first determine the exact rank of the log-free lattice and isolate its pigeonhole nonvanishing gap, then prove an unconditional subexponential lower bound for nonnegative Binet kernels with low-index support, and finally delimit the unshifted point $u=0$ of [15A](../grid15.md) and higher-power log-free nodes.

## 1. The Log-Free Harmonic Lattice and the Pigeonhole Gap

For an integer vector $c=(c_1,\ldots,c_N)\in\mathbb Z^N$, linear independence of prime logarithms over $\mathbb Q$ gives
$$
\sum_{j=1}^N c_j\log j=0
\iff
\sum_{j=1}^N c_j v_p(j)=0\quad(\forall p\le N).
$$
The prime columns form a $\pi(N)\times\pi(N)$ identity matrix, so the solution lattice $\Lambda_N\subset\mathbb Z^N$ has exact rank $d_N=N-\pi(N)$ and explicit $\mathbb Z$-basis
$$
\mathbf b_j=e_j-\sum_{p\mid j}v_p(j)e_p\qquad(1\le j\le N,\ j\notin\mathbb P).
$$
Let $L_N=2\operatorname{lcm}(1,\ldots,N)=\exp((1+o(1))N)$. For every $c=\sum_{j\notin\mathbb P}x_j\mathbf b_j\in\Lambda_N$,
$$
I(c):=\sum_{j=1}^N c_j E_j=\left(\sum_{j=1}^N c_j\right)\gamma-\sum_{j=1}^N c_j h_j,
$$
so $L_N I(c)\in\mathbb Z\gamma+\mathbb Z$ is a genuine log-free integer linear form.

The box $x\in[-1,1]^{d_N}$ contains $3^{d_N}$ lattice points, each satisfying $|I(c)|=O(N\log N)$. By Dirichlet's pigeonhole principle, there always exists a nonzero $x\in[-2,2]^{d_N}$ with
$$
|I(c)|=O\!\left(N\log N\cdot 3^{-N+\pi(N)}\right),
$$
whence $L_N|I(c)|=O(N\log N\cdot (e/3)^N 3^{\pi(N)})\to0$. If $\gamma=u/v\in\mathbb Q$, then $v L_N I(c)\in\mathbb Z$ forces $I(c)=0$ for all large $N$. Thus lattice rank and small-height existence alone give no irrationality obstruction; the entire gap lies in certifying $I(c)\ne0$.

## 2. Lukács–Chebyshev Barrier for Positive Binet Kernels

The standard analytic way to force $I(c)>0$ is to require the Binet kernel
$$
K(z)=\sum_{k=1}^N\frac{c_k}{z+k^2}=\frac{P(z)}{\prod_{k=1}^N(z+k^2)},\qquad \deg P\le N-1
$$
to be nonnegative on $[0,\infty)$. The following theorem does **not** even require $\sum c_k\log k=0$.

**Theorem.** Let $c\in\mathbb Z^N\setminus\{0\}$ satisfy $K(t^2)\ge0$ for all $t>0$. Then for every index $j\in\{1,\ldots,N\}$ with $c_j\ne0$,
$$
\boxed{
I(c)=2\int_0^\infty\frac{tK(t^2)}{e^{2\pi t}-1}\,dt
\ge c_0\,(jN)^{-1/2}\exp\!\left(-3\pi j-2\sqrt{6\sqrt2\,\pi}\sqrt{jN}\right),
}
$$
where $c_0=\pi(2\sqrt2/(3\pi))^{3/2}$ is an absolute positive constant.

**Proof.** Since $P(z)\ge0$ for all $z\ge0$, Lukács's theorem yields $P(z)=U(z)^2+zV(z)^2$ with $U,V\in\mathbb R[z]$ and $\deg U,\deg V\le m:=\lfloor(N-1)/2\rfloor$. Taking the residue at $z=-j^2$,
$$
|P(-j^2)|=|c_j|\frac{(N-j)!(N+j)!}{2j^2}\ge\frac{(N!)^2}{2j^2},
$$
using $(N-j)!(N+j)!/(N!)^2=\prod_{r=1}^j(N+r)/(N-r+1)\ge1$. Because $P(-j^2)=U(-j^2)^2-j^2V(-j^2)^2$, we obtain
$$
\frac{(N!)^2}{2j^2}\le U(-j^2)^2+j^2V(-j^2)^2.
$$

Substitute $z=t^2$ and restrict the integral to $[j^2,R]$ for $R>j^2$ to be chosen. On $[j^2,R]$ we have $z\ge j^2$, $e^{2\pi\sqrt z}-1<e^{2\pi\sqrt R}$, and
$$
\prod_{k=1}^N(z+k^2)<(N!)^2\prod_{k=1}^\infty\left(1+\frac R{k^2}\right)
=(N!)^2\frac{\sinh(\pi\sqrt R)}{\pi\sqrt R}
<(N!)^2\frac{e^{\pi\sqrt R}}{2\pi\sqrt R}.
$$
Hence
$$
I(c)\ge\frac{2\pi\sqrt R}{(N!)^2}e^{-3\pi\sqrt R}
\left(\int_{j^2}^R U(z)^2\,dz+j^2\int_{j^2}^R V(z)^2\,dz\right).
$$

Map $[j^2,R]$ affinely onto $[-1,1]$ by $x=(2z-R-j^2)/(R-j^2)$. Expanding any real polynomial $Q$ of degree $\le m$ in Legendre polynomials $P_r(x)$ ($|P_r|\le1$, $\int_{-1}^1 P_r^2=2/(2r+1)$) and applying Cauchy–Schwarz gives
$$
\max_{z\in[j^2,R]}Q(z)^2\le\frac{(m+1)^2}{R-j^2}\int_{j^2}^R Q(z)^2\,dz.
$$
The point $z=-j^2$ maps to $x_0=-(1+\delta)$ with $\delta=4j^2/(R-j^2)$. By Chebyshev's extremal inequality and $\cosh\alpha=1+\delta\Rightarrow\alpha\le\sqrt{2\delta}$,
$$
Q(-j^2)^2\le T_m(1+\delta)^2\max_{[j^2,R]}Q^2
\le\exp\!\left(2m\sqrt{2\delta}\right)\frac{(m+1)^2}{R-j^2}\int_{j^2}^R Q(z)^2\,dz.
$$
Applying this to $U$ and to $V$ (multiplied by $j^2$), summing, cancelling $(N!)^2$, using $m<N/2$, $m+1\le N$, $\sqrt R\le j+\sqrt{R-j^2}$, and optimizing with $R=j^2+\frac{2\sqrt2}{3\pi}jN$ completes the proof.

**Corollary.** Put $\delta_0=0.008$ (for which $3\pi\delta_0+2\sqrt{6\sqrt2\,\pi}\sqrt{\delta_0}<0.9991<1$). Any nonzero $c\in\mathbb Z^N$ with nonnegative Binet kernel and any nonzero entry $c_j\ne0$ at $j\le\delta_0 N$ satisfies $L_N I(c)\to+\infty$ unconditionally. In particular, if $c_j\ne0$ for some $j=o(N)$ (e.g., $c_1\ne0$), then $I(c)\ge\exp(-o(N))$ cannot even decay singly exponentially.

**Open Regime.** When $c_1=\cdots=c_{j_0-1}=0$ with $j_0\asymp N$, this single-point argument no longer forces $I(c)>e^{-N}$. Exact computations in [binet16.py](../binet16.py) give single-point Christoffel lower bounds at $j_0=N/2$ of roughly $e^{-2.54N},e^{-2.63N},e^{-2.67N}$ for $N=10,14,18$. Whether full-vector integrality ($c_j\in\mathbb Z$ for all $j$) lifts the infimum above $e^{-N}$ remains open.

## 3. Unshifted Square Node $u=0$ and Higher-Power Nodes

At the unshifted point $u=0$ of [15A](../grid15.md), an upper-half prime $p\in(n^2/2,n^2]$ ($p>2n$) cancels from the reduced denominator $A_n(0)$ iff $p\mid T_k(n)$, where $k=n-\lceil\sqrt p\rceil+1$ and
$$
T_k(n)=\sum_{r=0}^{k-1}(-1)^r a_r,\qquad a_r=\binom{2n}{r}(n-r)^{2n}.
$$
The ratio $a_{r+1}/a_r=\frac{2n-r}{r+1}(1-\frac1{n-r})^{2n}$ is strictly decreasing in $r$, so $a_r$ is unimodal (with at most two tied adjacent maxima) peaking at $r/n=\rho+o(1)$, where $\rho\approx0.1663$ is the unique root of $\log\frac{2-\rho}{\rho}=\frac{2}{1-\rho}$. On the strictly increasing pre-peak range, alternating partial sums satisfy
$$
T_k(n)\ne0\qquad(1\le k\le(\rho-o(1))n;\ \text{uniformly }k\le n/8\text{ for large }n).
$$
However, $T_k(n)\ne0$ alone does **not** strengthen 15A's unconditional $\limsup\log A_n(0)/n\ge2$: since $\log|T_k(n)|=2n\log n+O(n)$ exceeds the prime log-mass $\sim2n$ of a single shell $((n-k)^2,(n-k+1)^2]$, size alone cannot rule out divisibility.

For fixed $a\ge3$, the analogous log-free interpolation $w_j=j^{a(n-1)}/\prod_{i\ne j}(j^a-i^a)$ and $R_n^{(a)}=\sum_{j=1}^n w_j(ah_j-h_{j^a})$ gives superexponential error $|(a-1)\gamma-R_n^{(a)}|=\exp(-(a-1)n\log n+O_a(n))$. Yet last-shell primes $(n-1)^a<p\le n^a$ ($p>an^{a-1}$) always survive via the single term $j=n$, forcing $\limsup\log A_n^{(a)}/n^{a-1}\ge a$. Because $n^{a-1}\gg n\log n$ for $a\ge3$, higher-power nodes perform strictly worse than square nodes.

See [binet16.py](../binet16.py) and [binet16.txt](../binet16.txt) for exact verification of lattice ranks, pre-peak nonvanishing of $T_k(n)$, cubic-node denominators, and refutation of Group A's invalid counterexample $P_M(z)=(1-Mz)^2$.
