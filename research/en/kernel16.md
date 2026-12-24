> [中文](../kernel16.md) | English

# 16C: Saff–Varga Potential-Theoretic Speed Limit and an Explicit Degree-8 Acceleration Kernel

Section 5 of [14F](../kernel14.md) optimized only the two-endpoint power family $t^a(1-t)^b$, finding the infimum base $1/(1+\sqrt3)\approx0.366025$. Here we establish an elementary subharmonic proof of the exact weighted potential-theoretic speed limit for **all** polynomial kernels with prescribed vanishing fraction at $t=1$, prove density achievability in $\mathbb Z[1/q][t]$, and construct an explicit degree-8 pair strictly beating $1/(1+\sqrt3)$ while preserving all finite-place congruences.

## 1. Elementary Subharmonic Potential-Theoretic Speed Limit

As in 14F, if $\deg V_q=N$ and $\operatorname{ord}_{t=1}V_q\ge\theta N$, then 2-adic difference precision $\lfloor\theta N/2\rfloor\ge\lfloor N/4\rfloor=m_2$ forces $\theta\ge1/2$.

For $\theta\in(0,1)$, set $a=\theta^2$ and $w_0=-\frac{1+\theta}{1-\theta}<-1$. Let
$$
\psi_\theta(u)=\frac{2u-(1+a)+2\sqrt{(u-a)(u-1)}}{1-a}
$$
be the conformal map from $\mathbb C\setminus[a,1]$ onto $\{|w|>1\}$ chosen with $|\psi_\theta|>1$ (so $\psi_\theta(u)\sim4u/(1-a)$ at $\infty$ and $\psi_\theta(0)=w_0$). Define
$$
H_\theta(u)=\psi_\theta(u)\left(\frac{\psi_\theta(u)-w_0}{1-w_0\psi_\theta(u)}\right)^\theta.
$$

**Theorem 1 (Exact Potential-Theoretic Lower Bound).** Let $V(t)\in\mathbb C[t]$ have degree $\le N$, vanish to order $\ge\lceil\theta N\rceil$ at $t=1$, and satisfy $V(z_0)=1$ at $z_0\in\mathbb C\setminus[0,1]$. Then
$$
\boxed{
\left(\max_{t\in[0,1]}|V(t)|\right)^{1/N}\ge\frac{1}{|H_\theta(1-z_0)|}=:r_*(\theta;z_0).
}
$$
In particular, at the 2-adically forced threshold $\theta=1/2$ ($a=1/4, w_0=-3$),
$$
r_*(1/2;\zeta_3)\approx0.2303114919,\qquad r_*(1/2;-1)\approx0.2068810701.
$$

**Proof.** Put $u=1-t$ and consider $F(u)=\log|V(1-u)|-N\log|H_\theta(u)|$ on $\Omega=\mathbb C\setminus[a,1]$. Since $|\psi_\theta|>1$ and $1/w_0\in(-1,0)$, the Blaschke factor has only a simple zero at $u=0$ and no poles in $\Omega$, so $\log|H_\theta|$ is harmonic on $\Omega\setminus\{0\}$. Near $u=0$, $V(1-u)$ vanishes to order $\ge\lceil\theta N\rceil\ge\theta N$ while $|H_\theta(u)|\asymp|u|^\theta$, so $F$ is bounded above near $0$ and extends subharmonically across $0$. Near $\infty$, $|V(1-u)|=O(|u|^N)$ while $|H_\theta(u)|\asymp|u|$, so $F$ extends subharmonically across $\infty$ to $\widehat{\mathbb C}\setminus[a,1]$.

On $[a,1]$, $|\psi_\theta|=1$ and $w_0\in\mathbb R$ give $\left|\frac{\psi_\theta-w_0}{1-w_0\psi_\theta}\right|=\left|\frac{\psi_\theta-w_0}{\overline{\psi_\theta}-w_0}\right|=1$, hence $|H_\theta|=1$. By the maximum principle for subharmonic functions,
$$
F(u)\le\max_{u\in[a,1]}\log|V(1-u)|\le\max_{t\in[0,1]}\log|V(t)|\qquad(\forall u\in\Omega).
$$
Evaluating at $u=1-z_0$ with $V(z_0)=1$ proves the theorem. $\square$

**Theorem 2 (Boundary Behavior & $\mathbb Z[1/q][t]$ Density).** For all $u\in[0,a)$, $|H_\theta(u)|<1$. Indeed, setting $x=-\psi_\theta(u)\in(1,c)$ ($c=-w_0=(1+\theta)/(1-\theta)$) gives $|H_\theta(u)|=x((c-x)/(cx-1))^\theta$ and the exact derivative identity
$$
\frac{d}{dx}\log|H_\theta(u)|=\frac{-c(x-1)^2}{x(c-x)(cx-1)}<0,
$$
so $|H_\theta(u)|<|H_\theta(a)|=1$ on $[0,a)$. Combined with classical Saff–Varga / Saff–Totik extremal approximation for incomplete polynomials (e.g., weighted Jacobi polynomials $(1-t)^{m+1}P_m^{(2m+1,0)}(2t-1)$; [kernel16.py](../kernel16.py) achieves $0.245472<0.2495$ at $m=30, N=62$, directly refuting Group E's invalid signed-measure lower bound $0.2495$), the infimum over real polynomials equals $r_*(\theta;z_0)$.

Furthermore, any real polynomial $V(t)=(1-t)^b(A+Bt-(t^2+t+1)R(t))$ satisfying $V(\zeta_3)=1$ has $A+B\zeta_3=(1-\zeta_3)^{-b}\in\mathbb Z[1/3]+\mathbb Z[1/3]\zeta_3$ for both even and odd $b$ (using $(1-\zeta_3)^{-1}=(1-\zeta_3^2)/3$), with $A,B\in\mathbb Z[1/3]$ since $V(\overline{\zeta_3})=1$. Because $\mathbb Z[1/3]$ is dense in $\mathbb R$, approximating the real coefficients of $R(t)$ in $\mathbb Z[1/3]$ preserves $V(\zeta_3)=1$, degree, and vanishing order at $t=1$ while perturbing $\|V\|_{[0,1]}$ arbitrarily little (and analogously for $q=2$ via $(1+t)R(t)$ in $\mathbb Z[1/2]$). Thus, given Saff–Varga real achievability, the infimum over admissible $\mathbb Z[1/q][t]$ kernels equals $r_*(\theta;z_q)$.

## 2. Explicit Degree-8 Pair Strictly Beating $1/(1+\sqrt3)$

Define
$$
\boxed{
V_2(t)=-\frac{t^3(1-t)^5}{32}\in\mathbb Z[1/2][t],\qquad
V_3(t)=\frac{t^2(1-t)^4(8t^2-t-1)}{81}\in\mathbb Z[1/3][t].
}
$$

1. **Exact Pole Normalization & Polynomial Integrality:** $V_2(-1)=1$; at $\zeta_3$, $(1-\zeta_3)^4=9\zeta_3^2$ and $8\zeta_3^2-\zeta_3-1=9\zeta_3^2$, giving $V_3(\zeta_3)=81\zeta_3^6/81=1$. Hence $B_{q,n}=R_q(1-V_q^n)\in\mathbb Z[1/q][t]$ has degree $\le N-1$ ($N=8n$).
2. **All Finite-Place Congruences Preserved:** $\operatorname{ord}_{t=1}V_2^n=5n$ and $\operatorname{ord}_{t=1}V_3^n=4n=N/2$. For every prime $p\ge2$, $\lfloor4n/p\rfloor=\lfloor N/(2p)\rfloor\ge\lfloor N/p^2\rfloor=m_p$, so 14F's difference lemma preserves all finite-place moments through modulo $p^{m_p}$ (with the $2^k$ factor at $p=2$).
3. **Unique Strict Dominant Peak & Exact Laplace Asymptotic:** Differentiating yields
$$
V_3'(t)=-\frac{t(1-t)^3(64t^3-39t^2-3t+2)}{81}.
$$
Its two interior roots are $t_1\approx0.2323757309$ ($V_3(t_1)<0$) and $t_2\approx0.60083$ ($V_3(t_2)>0$), with
$$
|V_3(t_1)|^{1/8}\approx0.341565483<\frac{1}{1+\sqrt3}\approx0.366025404,
$$
strictly dominating both the secondary peak $|V_3(t_2)|^{1/8}\approx0.331443566$ and $|V_2(3/8)|^{1/8}\approx0.334613138$. Since $H_3(t_1)=\tfrac12\log3+\log(-\log t_1)>0$, the Mellin–Laplace argument of 14F §3 yields
$$
Z_0-\gamma\sim(-1)^{n+1}C_*\,n^{-1/2}|V_3(t_1)|^n,\qquad
C_*=\frac{2(-R_3(t_1))H_3(t_1)}{\log18}\sqrt{\frac{2\pi}{-\phi''(t_1)}},\quad \phi=\log(-V_3).
$$

## 3. Equal-Row Benchmark & Unchanged Height Barrier

[kernel16.py](../kernel16.py) and [kernel16.txt](../kernel16.txt) verify exact agreement of all order 0–5 local $p$-adic congruences with 14F at $N=72,144$ and compare unrounded archimedean errors at 1400-bit Arb precision:

| $N$ (total rows $2N$) | 14F Abs. Error | 16C Abs. Error | Ratio to Laplace Leading Term |
|---:|---:|---:|---:|
| 72 (144) | $3.07\times10^{-33}$ | $1.87\times10^{-35}$ | $1.03441$ |
| 144 (288) | $9.75\times10^{-65}$ | $3.27\times10^{-69}$ | $0.995834$ |
| 288 (576) | $1.36\times10^{-127}$ | $1.53\times10^{-136}$ | $0.995007$ |
| 432 (864) | $2.18\times10^{-190}$ | $8.27\times10^{-204}$ | $0.996404$ |

At 576 rows this improves upon 14F by 9 decimal digits (65 digits over 11B), and at 864 rows by 13.4 digits.

**Height Barrier Unchanged.** No matter how closely $\tau=-\tfrac1N\log\|V_3\|_{[0,1]}$ approaches $-\log r_*(1/2;\zeta_3)\approx1.46832$:

* Under direct 14F CRT rounding, keeping rounding error below $e^{-\tau N}$ forces $D\ge M e^{(\tau+o(1))N}$, so $|A(Z_\infty-\gamma)|\asymp M\approx e^{\mu N}\to+\infty$ always diverges by at least $\mu N$.
* Under [15D](../dict15.md)'s precomputed binary dictionary (using 15D's $\mu=\sum_p\frac{\log p}{p^2}\approx0.4931$), the linear-input net decay exponent $\tau-\mu-0.60\log2$ increases from $\approx0.094$ (14F) to $\approx0.165$ (16C, with $\tau_{16C}\approx1.07422$; potential ceiling $\approx0.559$), yet $A\gamma-L$ still retains ordinary real logarithms and yields no irrationality proof.
