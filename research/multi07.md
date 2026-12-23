# 07D　用同一列有理导数连接全部素数，以及规范化的非唯一性

[07C](factorial07.md) 限制固定有限表。本篇允许表随阶段增长。以下证明是一种极限构造，不是有效的无理性逼近。特别地，所给充分次数巨大，算例只检查构造的组成部分。

## 1. 固定平方自由模数

令 $M>1$ 平方自由，$J=\{1\le j<M:\gcd(j,M)=1\}$，$d=|J|$。取正有理数 $u_j$，对 $p\mid M$ 均有 $u_j/j\in 1+p\mathbb Z_p$。分别以
$$f_j(k)=\frac{u_j^k}{\prod_{h=0}^{k-1}(j+Mh)}$$
为样本作 [07A](interpolation07.md) 的 Newton 插值 $P_{j,N}$。这是 $b=j/M,\ t=u_j/M$ 的情形。记
$$Q_{M,N}=\frac1d\left(\prod_{j\in J}P_{j,N}\right)'(0)=\frac1d\sum_{j\in J}P_{j,N}'(0),\qquad
W=\left(\prod_j u_j\right)\prod_{p\mid M}p^{d/(p-1)}.$$
对固定数据，有
$$Q_{M,N}\longrightarrow\gamma+\frac{\log W}d\quad(\mathbb R),\qquad
Q_{M,N}\longrightarrow\frac{B_p}{p-1}+\frac{\log_p W}d\quad(\mathbb Q_p,\ p\mid M).$$

证明。差分 $d_{j,n}=\Delta^nf_j(0)$ 满足
$$(j+Mn)d_{j,n+1}=(u_j-j-2Mn)d_{j,n}-Mn\,d_{j,n-1}.$$
因此 $v_p(d_{j,n})\ge\lceil n/2\rceil$。如 07A 所述，取充分小同余盘可逐项求导。具体地半径 $p^{-2}$ 时，扣除 $n!$ 的损失后，线性余量至少 $n(1/2-1/(p^2(p-1)))-O(1)$。在实端，乘法公式及 Möbius 反演给出
$$\prod_{j\in J}\frac{\Gamma(j/M)(u_j/M)^s}{\Gamma(s+j/M)}
=W^s\prod_{b\mid M}\Gamma(1+(M/b)s)^{-\mu(b)}.$$
逐个取所有分母 $M/b$ 的完整余数类作乘法公式，再按 $\mu(b)$ 组合即可。其 $D=\sum_{b\mid M}\mu(b)M/b=d$。两端分别用 07A 和 07C 结论。这里先分因子做插值，并没有断言乘积样本的单个 Newton 展开在实端也有相同性质。

## 2. 有效的对角取法

取前 $s\ge3$ 个素数的乘积 $M$，先置 $u_j=j$，所得 $W$ 记为 $W_0$。固定每个素数处任选 $g_p\in1+p\mathbb Z_p$，例如全取 1，或 $g_2=5,\ g_p=1+p$（奇素数）。写
$$e_p=d/(p-1),\quad m_p=p^{s+1+v_p(d)},\quad H=\prod_{p\mid M}m_p.$$
取 $0<c\le H$ 同时满足
$$W_0+c\equiv(W_0/p^{e_p})g_p^{-d}\pmod{m_p}\qquad(p\mid M).$$
由中国剩余定理可取。右侧模 $p$ 为 1：$J$ 投到 $\mathbb F_p^\times$ 的每个剩余类恰好 $e_p$ 次，奇 $p$ 时 $e_p$ 偶；其他素数 $q$ 的指数 $e_q$ 是 $p-1$ 的倍数。此处 $s\ge3$ 保证有两个奇素数。由 $p\mid W_0$，有 $c\equiv1\bmod p$。

只将 $u_1$ 改为 $1/(W_0+c)$。此时 $W=W_0/(W_0+c)$，
$$|\log W|\le H/W_0,\quad
v_p\left(\frac{\log_p W}{d}-\log_p g_p\right)\ge s+1.$$
第一项趋零，因为 $W_0\ge d!$，$d\ge 2^{s-1}$，$\log M=O(\log d)$，$\log H\le(s+1)\log M+\log d$。

取 $N_s=[M^2(W_0+H)]^8$。以下核对这一充分取法。07A 的估计对 $0<b\le1$、$0<t\le1$ 可统一为
$$\left|\sum_{n=0}^N c_n(t)\right|\ll (bt)^{-1}(N+1)^{3/4}.$$
因为在其 ODE 证明中，$x=1$ 处的初值和一阶导数由幂级数及 $(b)_j\ge b(j-1)!$（$j\ge1$）控制为 $O(1/b)$，势函数系数有界，故 $|\Phi_b(u)|\ll(1+u)^{1/4}/b$。对 $n\ge1$ 用方差估计，零项单独计算。分部求和给出零点导数实误差 $O((bt)^{-1}N^{-1/4})$。所有 $(bt)^{-1}\le M^2(W_0+H)$，故平均误差趋零。局部尾项 $d_{j,n}/n$ 赋值至少 $\lceil n/2\rceil-\log_2 n$，除以 $d$ 后仍一致趋于无穷。

由此 $q_s=Q_{M,N_s}\in\mathbb Q$ 同时满足
$$\boxed{q_s\to\gamma\quad(\mathbb R),\qquad q_s\to B_p/(p-1)+\log_p g_p\quad(\mathbb Q_p)\text{ 对每个固定素数 }p.}$$
选择 $g_p=1$ 即得到上轮全部局部特征线斜率。选择另一组 $g_p$ 则实极限不变，所有局部极限都改变。这是逐处收敛，不是受限直积拓扑下自动成立的收敛。

## 3. 解释

该构造统一了有理插值导数，但有限素数处有可选择的校正，且 $N_s$ 很大。例如 $M=30$ 时 $W_0$ 已有 15 位。没有证明任一对角列的分母增长足够慢，也不能把这些可调局部值当作同一个有理数的像。对于全取 1 的情形，若既约非零 $q_s=a_s/b_s$ 在全部所选素数上落入 $p\mathbb Z_p$，则 $M\mid a_s$。由实端有界还会强制 $b_s\gg M$。因此若要用代数张量的跨位置比较，仍缺少不依赖人为归一化的结构和可用的高度控制。
