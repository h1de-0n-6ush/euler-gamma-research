> 中文 | [English](en/rank17.md)

# 17C　非三角化三维有理矩阵递推的秩一重置原理与超指数高度定理

[16B](hidden16.md) 证明了在三维及以上（\(d\ge3\)）有理函数矩阵递推中，[15C](rank15.md) 的普遍 \(1/(p-1)\) 漂移下界失效（循环移位矩阵 \(1\oplus B_k(X)\) 给出精确速率 \(\frac{1}{k(p-1)}\)），但仅在同时可三角化情形恢复了超指数高度下界。本篇利用模 \(p\) 射影直线 \(\mathbb P^1(\mathbb F_p)\) 上的**秩一重置原理**，在无需任何可三角化假设的前提下，彻底解决 \(d=3\) 且公共特征值无模 \(p\) 根（特别是常特征值）情形的普遍漂移与高度定理。

## 1　秩一重置原理与普遍 \(1/(2p)\) 漂移下界

沿用 [16B](hidden16.md) 第二节设定：设 \(T(X)\in M_3(\mathbb Q(X))\)，清分母视作多项式矩阵，非零有理射影轨道 \(P_{n+1}=T(n)P_n\in\mathbb P^2(\mathbb Q)\) 从某层起有定义，允许每个素数均有奇异层。设在素数集合 \(\mathcal P\) 的每一处 \(p\)，\(P_n\) 以正指数速率收敛到 \(L_p\in\mathbb P^2(\mathbb Q_p)\)：\(d_p(P_n,L_p)\le C_p p^{-\varepsilon_p n}\)（\(\varepsilon_p>0\)）。

由 16B 定理 2，所有候选公共特征多项式 \(a(X)\)、最大公共特征子空间 \(W\)、商空间 \(K^3/W\) 上的诱导矩阵 \(\overline T(X)\) 及 \(D(X)=\det\overline T(X)\) 均落入某个与 \(p\) 无关的固定有限 Galois 扩张 \(K/\mathbb Q\) 上的有限列表。对每个好素数 \(p\in\mathcal P\)（避开系数分母、\(K/\mathbb Q\) 分歧素数、首项与去重根判别式因子，以及固定换基矩阵的行列式因子），选定对应素理想 \(\mathfrak p\mid p\)，在不分歧完备化 \(K_{\mathfrak p}/\mathbb Q_p\) 中工作：记其整数环为 \(\mathcal O_{\mathfrak p}\)、极大理想为 \(\mathfrak p=p\mathcal O_{\mathfrak p}\)、剩余域为 \(\mathbb F_q\)（含 \(\mathbb F_p\)），并采用规范化赋值 \(v_p(p)=1\)（对向量记 \(v_p(z):=\min_i v_p(z_i)\)）。在该好素数处固定换基矩阵及其逆均属于 \(\mathrm{GL}_3(\mathcal O_{\mathfrak p})\)，商坐标 \(z_n\) 满足
$$
z_{n+1}=\frac{\overline T(n)z_n}{a(n)+b(n)^T z_n}.
$$
当 \(\dim W=2\) 时商维数为 1，自动退化回 15C 的标量情形（漂移 \(\ge1/(p-1)\)）。以下处理真正非平凡的三维商情形 \(\dim W=1\)，此时 \(\overline T(X)\in M_2(\mathcal O_{\mathfrak p}[X])\) 为 \(2\times2\) 矩阵。

**定理 1（三维秩一重置与普遍 \(1/(2p)\) 漂移）。** 在上述好素数 \(p\in\mathcal P\) 处，假设轨道不被 \(W\) 捕获，\(D(X)=\det\overline T(X)\not\equiv0\)，且 \(a(X)\not\equiv0\) 在该处无 \(\mathbb F_p\)-根（即 \(r_p(a)=0\)，例如 \(a(X)\) 为非零常数）。则对所有充分大的 \(n\)，任意长度为 \(2p\) 的连续整数区间 \([n,n+2p)\) 内，\(v_p(z_m)\) 至少增加 \(1\)。因而无条件成立
$$
\boxed{\liminf_{n\to\infty}\frac{v_p(z_n)}{n}\ge\frac{1}{2p}.}
$$
**不要求 \(\overline T(X)\) 可对角化或可三角化，也不要求 \(K\) 在 \(p\) 处分裂。**

**证明。** 因 \(p\) 为好素数且 \(r_p(a)=0\)，对一切整数 \(m\in\mathbb Z\) 均有 \(a(m)\in\mathcal O_{\mathfrak p}^\times\)。由 \(z_m\to0\) 指数收敛，存在 \(N_p\) 使对一切 \(m\ge N_p\) 有 \(v_p(z_m)\ge1\) 且 \(b(m)^T z_m\in\mathfrak p\)。于是对一切 \(m\ge N_p\)，分母 \(u_m:=a(m)+b(m)^T z_m\in\mathcal O_{\mathfrak p}^\times\) 恒为单位，且由 \(\overline T(m)\in M_2(\mathcal O_{\mathfrak p})\) 得
$$
v_p(z_{m+1})=v_p(\overline T(m)z_m)\ge v_p(z_m)\qquad(\forall m\ge N_p).
$$
对每个 \(m\ge N_p\)，定义单位代表 \(\tilde z_m:=p^{-v_p(z_m)}z_m\in\mathcal O_{\mathfrak p}^2\setminus\mathfrak p\mathcal O_{\mathfrak p}^2\) 及其模 \(\mathfrak p\) 射影方向 \(\bar z_m:=[\tilde z_m\bmod\mathfrak p]\in\mathbb P^1(\mathbb F_q)\)。只要某一步无赋值增长（即 \(v_p(z_{m+1})=v_p(z_m)\)），就有 \(\overline T(m)\tilde z_m\not\equiv0\pmod{\mathfrak p}\)；又因除以单位 \(u_m\in\mathcal O_{\mathfrak p}^\times\) 不改变射影方向，精确成立
$$
\bar z_{m+1}=[\overline T(m)\bmod\mathfrak p]\,\bar z_m\in\mathbb P^1(\mathbb F_q).
$$
注意 \(m\in\mathbb Z\) 模 \(\mathfrak p\) 仅依赖 \(m\bmod p\)，故矩阵列 \(\overline T(m)\bmod\mathfrak p\in M_2(\mathbb F_q)\) 仍以 \(p\) 为周期。

由 16B 定理 2 与 \(r_p(a)=0\)，\(D(X)\) 至少有一个落在 \(\mathbb F_p\) 中的根 \(r\)。反设存在某个 \(N\ge N_p\) 使 \(v_p(z_{m+1})=v_p(z_m)\) 对全部 \(m\in[N,N+2p)\) 成立。区间 \([N,N+p)\) 中恰有一个整数 \(n_1\equiv r\pmod p\)，且 \(n_2:=n_1+p\in[N+p,N+2p)\)。

* 在 \(m=n_1\) 处，由 \(v_p(z_{n_1+1})=v_p(z_{n_1})\) 可知 \(\overline T(r)\not\equiv0\pmod{\mathfrak p}\)（否则该步必增至少 1），而 \(\det\overline T(r)\equiv D(r)\equiv0\pmod{\mathfrak p}\)，故矩阵 \(\overline T(r)\bmod\mathfrak p\in M_2(\mathbb F_q)\) **秩恰为 1**。由于 \(\overline T(n_1)\tilde z_{n_1}\not\equiv0\pmod{\mathfrak p}\)，其像必落在该秩一矩阵唯一的 1 维 \(\mathbb F_q\)-像直线上：
$$
\bar z_{n_1+1}=L_{\mathrm{im}}:=\operatorname{im}(\overline T(r)\bmod\mathfrak p)\in\mathbb P^1(\mathbb F_q).
$$
* 沿 \(m=n_1+1,\ldots,n_2-1\)，因全程无赋值增长，射影方向由周期为 \(p\) 的确定性映射 \(\overline T(m)\bmod\mathfrak p\) 推进。到 \(m=n_2=n_1+p\equiv r\pmod p\) 处仍无赋值增长，故 \(\bar z_{n_2}\notin\ker(\overline T(r)\bmod\mathfrak p)\)，且再次被秩一矩阵重置回同一条直线：
$$
\bar z_{n_2+1}=L_{\mathrm{im}}=\bar z_{n_1+1}.
$$
* 由于 \(\overline T(m)\bmod\mathfrak p\) 关于 \(m\) 以 \(p\) 为周期，对 \(k\ge0\) 归纳立得：对一切 \(m\ge n_1+1\)，\(\bar z_{m+p}=\bar z_m\)、全程不落入任何 \(\ker(\overline T(m)\bmod\mathfrak p)\)，从而对所有 \(m\ge n_1\) 均有 \(v_p(z_m)=v_p(z_{n_1})\) 为常数。这与 \(v_p(z_m)\to+\infty\) 矛盾！

因此每个长度 \(2p\) 的区间 \([N,N+2p)\)（\(N\ge N_p\)）内至少增长 1。把 \([N_p,n)\) 划为 \(\lfloor(n-N_p)/(2p)\rfloor\) 个不相交的长 \(2p\) 区间即得 \(v_p(z_n)\ge(n-N_p)/(2p)-1\)，取下极限即证。

**常数的渐近锐利性：** 16B 的循环移位例 \(T(X)=1\oplus\bigl(\begin{smallmatrix}0&1\\X&0\end{smallmatrix}\bigr)\)（以及 [confluent17.py](confluent17.py) 中验证的 \(1\oplus\bigl(\begin{smallmatrix}0&-1\\X&0\end{smallmatrix}\bigr)\)）满足本定理全部假设，其精确漂移为 \(\frac{1}{2(p-1)}\)，表明当 \(p\to\infty\) 时渐近主系数 \(1/2\) 已不可再改进（固定 \(p\) 下未排除介于 \(\frac1{2p}\) 与 \(\frac1{2(p-1)}\) 之间的精细改进）。

## 2　非三角化三维情形的超指数与 \(n\log n\) 高度定理

**定理 2（非三角化 \(d=3\) 高度下界）。** 设 \(T(X)\in M_3(\mathbb Q(X))\) 非捕获地指数收敛于素数集 \(\mathcal P\)，且 \(D(X)\not\equiv0\)。记 \(\mathcal P_0=\{p\in\mathcal P:r_p(a)=0\}\)（当 \(a(X)\) 为非零常数时，\(\mathcal P_0\) 包含 \(\mathcal P\) 中所有好素数）。

1. 若 \(\sum_{p\in\mathcal P_0}\frac{\log p}{p}=\infty\)，则本原整数坐标高度 \(H_n\) 必满足
$$
\lim_{n\to\infty}\frac{\log H_n}{n}=+\infty .
$$
2. 进一步，若 \(a(X)\) 为非零常数，且除有限例外素数外，所有素数在 \(n\ge p^2\) 处满足统一局部精度 \(-\log_p d_p(P_n,L_p)\ge\lfloor n/p^2\rfloor-Cp^\beta\)（\(\beta\ge0\)），则对固定消失整齐次式 \(F\)（在所有候选公共特征子空间 \(W\) 上消失，次数为 \(D_F\)），有
$$
\boxed{\liminf_{n\to\infty}\frac{\log H_n}{n\log n}\ge\frac{1}{2D_F(2+\beta)}.}
$$

**证明。** 所有候选公共特征子空间 \(W\) 仅有有限个且定义在固定数域 \(K\) 上，取固定的非零整系数齐次多项式 \(F\) 在所有这些 \(W\) 上同时消失（例如对每个 \(W\) 取其线性定义式的乘积再取范数至 \(\mathbb Q\)）；非捕获性保证最终 \(F(u_n)\ne0\)（对任意 \(n\) 仅需丢弃有限前缀；若 \(F(u_n)=0\) 无穷多次则某个固定 \(W\) 被重复命中，按 \(T\)-不变性即被捕获）。在每个好素数 \(p\in\mathcal P_0\) 处，\(v_p(F(u_n))\ge v_p(z_n)-O_p(1)\)。由 \(|F(u_n)|\ll H_n^{D_F}\) 及定理 1，对任意有限好素数集 \(S\subseteq\mathcal P_0\)，
$$
D_F\liminf_{n\to\infty}\frac{\log H_n}{n}\ge\sum_{p\in S}\frac{\log p}{2p}.
$$
扩大 \(S\) 即证 (1)。对于 (2)，因为 \(a(X)\) 为非零常数，所有好素数自动属于 \(\mathcal P_0\)。在每个好素数处，所选固定有限换基矩阵及其逆均属于 \(\mathrm{GL}_3(\mathcal O_{\mathfrak p})\)，故射影距离 \(-\log_p d_p(P_m,L_p)\) 等于 \(v_p(z_m)\)（无依赖 \(p\) 的额外转换常数），且由 \(F\) 整系数并在 \(W\) 上消失直接有 \(v_p(F(u_n))\ge v_p(z_n)\)。取充分大的固定常数 \(C_2\ge1\)，令 \(X:=n^{1/(2+\beta)}/(\log n)^2\)，对好素数 \(p\le X\)，在 \(m_0=\lceil C_2 p^2(p^\beta+1)\rceil\ge p^2\) 处已有 \(v_p(z_{m_0})\ge1\)（因 \(a(m)\in\mathcal O_{\mathfrak p}^\times\) 无需对数项），此后由定理 1 得 \(v_p(F(u_n))\ge\lfloor(n-m_0)/(2p)\rfloor\)。乘 \(\log p\) 对好素数 \(p\le X\) 求和，起点与常数损失为 \(O(X^{2+\beta}\log X+X\log X)=o(n\log n)\)，由 \(\sum_{p\le X}\frac{\log p}{2p}\sim\frac12\log X\sim\frac{1}{2(2+\beta)}\log n\) 即得 (2)。

## 3　精确边界：为何需要 \(r_p(a)=0\) 与 \(d=3\)

* **当 \(r_p(a)>0\) 时**：在 \(a(m)\equiv0\pmod p\) 的步标处，\(v_p(z_m)\) 允许下降，单调性 \(v_p(z_{m+1})\ge v_p(z_m)\) 失效，无增长周期论证不再直接适用。
* **当 \(d\ge4\) 时**：商矩阵 \(\overline T(r)\bmod p\) 属于 \(M_{d-1}(\mathbb F_p)\)（\(d-1\ge3\)），其退化像 \(\operatorname{im}(\overline T(r)\bmod p)\) 维数可为 \(d-2\ge2\)，未命中核时射影点不再被重置到唯一一条直线，因而 \(d\ge4\) 非三角化情形的普遍高度下界仍为开放问题。

本定理亦不区分 \(\gamma\) 与 \(1/2\) 对照，不构成无理性证明。
