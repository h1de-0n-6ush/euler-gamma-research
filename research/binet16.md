> 中文 | [English](en/binet16.md)

# 16A　正 Binet 核的 Lukács–Chebyshev 障碍与无对数格

本篇系统分析所有无对数调和线性组合 $\sum_{j=1}^N c_j h_j$（$c_j\in\mathbb Z$，$h_j=H_j-1/(2j)$）。先刻画无对数格上的抽屉原理与非零缺口，再证明正 Binet 核在低阶指标非零时的无条件次指数下界，并界定 [15A](grid15.md) 原始单点与高次幂节点的分母边界。

## 1　无对数调和格与抽屉原理的精确缺口

对整数向量 $c=(c_1,\ldots,c_N)\in\mathbb Z^N$，由素数对数的 $\mathbb Q$-线性无关性，
$$
\sum_{j=1}^N c_j\log j=0
\iff
\sum_{j=1}^N c_j v_p(j)=0\quad(\forall p\le N).
$$
素数列构成 $\pi(N)\times\pi(N)$ 单位阵，故满足该方程的整数格 $\Lambda_N$ 具有精确秩 $d_N=N-\pi(N)$ 与显式整基
$$
\mathbf b_j=e_j-\sum_{p\mid j}v_p(j)e_p\qquad(1\le j\le N,\ j\notin\mathbb P).
$$
令 $L_N=2\operatorname{lcm}(1,\ldots,N)=\exp((1+o(1))N)$。对任意 $c=\sum_{j\notin\mathbb P}x_j\mathbf b_j\in\Lambda_N$，
$$
I(c):=\sum_{j=1}^N c_j E_j
=\left(\sum_{j=1}^N c_j\right)\gamma-\sum_{j=1}^N c_j h_j,
$$
从而 $L_N I(c)\in\mathbb Z\gamma+\mathbb Z$ 是真正的无对数整数线性型。

在盒 $x\in[-1,1]^{d_N}$ 中共有 $3^{d_N}$ 个格点，每个满足 $|I(c)|=O(N\log N)$。由抽屉原理，总存在非零 $x\in[-2,2]^{d_N}$ 使
$$
|I(c)|=O\!\left(N\log N\cdot 3^{-N+\pi(N)}\right),
$$
于是 $L_N|I(c)|=O(N\log N\cdot (e/3)^N 3^{\pi(N)})\to0$。若 $\gamma=u/v\in\mathbb Q$，则 $v L_N I(c)\in\mathbb Z$ 迫使充分大时必有 $I(c)=0$。因此单纯秩计数与小高度存在性不构成无理性障碍，核心缺口恰在于保证所选非零向量满足 $I(c)\ne0$。

## 2　正 Binet 核的 Lukács–Chebyshev 障碍

强制 $I(c)>0$ 的标准解析途径是令 Binet 核
$$
K(z)=\sum_{k=1}^N\frac{c_k}{z+k^2}=\frac{P(z)}{\prod_{k=1}^N(z+k^2)},\qquad \deg P\le N-1
$$
在正半轴 $[0,\infty)$ 上非负。以下定理甚至**不需要** $\sum c_k\log k=0$。

**定理。** 设 $c\in\mathbb Z^N\setminus\{0\}$ 满足 $K(t^2)\ge0$（$\forall t>0$）。对任意使 $c_j\ne0$ 的下标 $j\in\{1,\ldots,N\}$，
$$
\boxed{
I(c)=2\int_0^\infty\frac{tK(t^2)}{e^{2\pi t}-1}\,dt
\ge c_0\,(jN)^{-1/2}\exp\!\left(-3\pi j-2\sqrt{6\sqrt2\,\pi}\sqrt{jN}\right),
}
$$
其中 $c_0=\pi(2\sqrt2/(3\pi))^{3/2}$ 为绝对正常数。

**证明。** 因 $P(z)\ge0$（$\forall z\ge0$），由 Lukács 定理可写 $P(z)=U(z)^2+zV(z)^2$，其中 $U,V\in\mathbb R[z]$ 且 $\deg U,\deg V\le m:=\lfloor(N-1)/2\rfloor$。在极点 $z=-j^2$ 处取留数，
$$
|P(-j^2)|=|c_j|\frac{(N-j)!(N+j)!}{2j^2}\ge\frac{(N!)^2}{2j^2},
$$
这里用了 $(N-j)!(N+j)!/(N!)^2=\prod_{r=1}^j(N+r)/(N-r+1)\ge1$。又 $P(-j^2)=U(-j^2)^2-j^2V(-j^2)^2$，故
$$
\frac{(N!)^2}{2j^2}\le U(-j^2)^2+j^2V(-j^2)^2 .
$$

作换元 $z=t^2$ 并限制积分到 $[j^2,R]$（$R>j^2$ 待定）。在该区间上 $z\ge j^2$，且
$$
e^{2\pi\sqrt z}-1<e^{2\pi\sqrt R},\qquad
\prod_{k=1}^N(z+k^2)<(N!)^2\prod_{k=1}^\infty\left(1+\frac R{k^2}\right)
=(N!)^2\frac{\sinh(\pi\sqrt R)}{\pi\sqrt R}
<(N!)^2\frac{e^{\pi\sqrt R}}{2\pi\sqrt R}.
$$
因而
$$
I(c)\ge\frac{2\pi\sqrt R}{(N!)^2}e^{-3\pi\sqrt R}
\left(\int_{j^2}^R U(z)^2\,dz+j^2\int_{j^2}^R V(z)^2\,dz\right).
$$

将 $[j^2,R]$ 仿射映到 $[-1,1]$：$x=(2z-R-j^2)/(R-j^2)$。对任意次数至多 $m$ 的实多项式 $Q$，将其在 Legendre 多项式 $P_r(x)$ 下展开，由 $|P_r(x)|\le1$、$\int_{-1}^1 P_r^2=2/(2r+1)$ 与 Cauchy–Schwarz 得
$$
\max_{z\in[j^2,R]}Q(z)^2
\le\frac{(m+1)^2}{R-j^2}\int_{j^2}^R Q(z)^2\,dz .
$$
点 $z=-j^2$ 映到 $x_0=-(1+\delta)$，其中 $\delta=4j^2/(R-j^2)$。由 Chebyshev 多项式的极值性及 $\cosh\alpha=1+\delta\Rightarrow\alpha\le\sqrt{2\delta}$，
$$
Q(-j^2)^2\le T_m(1+\delta)^2\max_{[j^2,R]}Q^2
\le\exp\!\left(2m\sqrt{2\delta}\right)\frac{(m+1)^2}{R-j^2}\int_{j^2}^R Q(z)^2\,dz .
$$
分别对 $U$ 和 $V$ 应用上式（后者乘 $j^2$）并相加，消去两端的 $(N!)^2$，利用 $m<N/2$、$m+1\le N$ 与 $\sqrt R\le j+\sqrt{R-j^2}$，取 $R=j^2+\frac{2\sqrt2}{3\pi}jN$ 优化指数和即得证。

**推论。** 记 $\delta_0=0.008$（满足 $3\pi\delta_0+2\sqrt{6\sqrt2\,\pi}\sqrt{\delta_0}<0.9991<1$）。若正 Binet 核整数向量 $c\in\mathbb Z^N$ 在任意 $j\le\delta_0 N$ 处非零，则无条件地
$$
L_N I(c)\longrightarrow+\infty .
$$
特别地，只要存在 $j=o(N)$ 使 $c_j\ne0$（例如 $c_1\ne0$），就有 $I(c)\ge\exp(-o(N))$，不可能呈单指数衰减。

**未决区间。** 若强制 $c_1=\cdots=c_{j_0-1}=0$ 且 $j_0\asymp N$，上述单点论证不再给出高于 $e^{-N}$ 的下界。[复算](binet16.py) 精确计算了 $j_0=N/2$ 处仅要求 $|c_{j_0}|\ge1$ 的 Christoffel 下界，在 $N=10,14,18$ 处分别约为 $e^{-2.54N},e^{-2.63N},e^{-2.67N}$。全坐标同时取整（$c_j\in\mathbb Z$）能否把该区间的最小积分抬升到 $e^{-N}$ 以上，仍是公开问题。

## 3　连续平方单点 $u=0$ 与高次幂节点的边界

在 [15A](grid15.md) 的原始单点 $u=0$ 上，上半区素数 $p\in(n^2/2,n^2]$（$p>2n$）从最简分母 $A_n(0)$ 消失当且仅当 $p\mid T_k(n)$，其中 $k=n-\lceil\sqrt p\rceil+1$，
$$
T_k(n)=\sum_{r=0}^{k-1}(-1)^r a_r,\qquad a_r=\binom{2n}{r}(n-r)^{2n}.
$$
相邻项比 $a_{r+1}/a_r=\frac{2n-r}{r+1}(1-\frac1{n-r})^{2n}$ 关于 $r$ 严格递减，故 $a_r$ 单峰（至多在相邻两项并列取最大），峰值位于 $r/n=\rho+o(1)$，其中 $\rho\approx0.1663$ 为 $\log\frac{2-\rho}{\rho}=\frac{2}{1-\rho}$ 的唯一根。峰前严格递增区间内，交错部分和满足
$$
T_k(n)\ne0\qquad(1\le k\le(\rho-o(1))n;\ \text{具体地对充分大 }n\text{ 有 }k\le n/8).
$$
但 $T_k(n)\ne0$ **不足以**改进 15A 的无条件分母下界 $\limsup\log A_n(0)/n\ge2$：每个 $T_k(n)$ 的对数大小已达 $2n\log n+O(n)$，远大于单个壳层 $((n-k)^2,(n-k+1)^2]$ 内全部素数的对数质量 $\sim2n$，单凭大小无法排除整除性。

对固定整数 $a\ge3$，类似地以 $w_j=j^{a(n-1)}/\prod_{i\ne j}(j^a-i^a)$ 构造无对数近似 $R_n^{(a)}=\sum_{j=1}^n w_j(ah_j-h_{j^a})$。Binet 积分给出超指数误差 $|(a-1)\gamma-R_n^{(a)}|=\exp(-(a-1)n\log n+O_a(n))$；然而最后壳层 $(n-1)^a<p\le n^a$ 的素数（$p>an^{a-1}$）尾和仅有 $j=n$ 一项且非零，对层数求和得 $\limsup\log A_n^{(a)}/n^{a-1}\ge a$。由于 $n^{a-1}\gg n\log n$（$a\ge3$），高次幂节点的分母与误差之比反而严格劣于平方节点。

[程序](binet16.py) 与[记录](binet16.txt) 验证了无对数格秩、$T_k(n)$ 峰前非零性、三次节点最简分母与误差，以及对 Open Math OS A 组无效反例 $P_M(z)=(1-Mz)^2$ 的精确否证。
