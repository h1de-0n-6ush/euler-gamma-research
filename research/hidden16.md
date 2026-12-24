> 中文 | [English](en/hidden16.md)

# 16B　任意维常系数隐状态与高维奇异射影递推的障碍

本篇从实端和有限处两个方向推广第十五轮的递推障碍：[15B](projective15.md) 仅排除三坐标一阶射影递推，本篇第一步将其推广到**任意维隐状态常系数递推**（允许奇异矩阵、任意重特征值与任意射影缩放）；第二步分析 [15C](rank15.md) 推广到一般维数 $M_d(\mathbb Q(X))$（$d\ge3$）时哪些结论保留、哪些结论失效。

## 1　任意维常系数隐状态与 Poincaré 展开障碍

沿用 15B 记号：$x=-\log2,y=-\log3,\ell=(x,y),\theta=x/y$。设 $v_n=(A_n/Q_n,B_n/Q_n)^t\in\mathbb R^2$ 满足：

* $|\ell v_n|\le C$ 对所有充分大的 $n$ 成立；
* 存在 $b>0$ 以及连续高层段 $[N_m,N_m+L_m)$（满足 $N_m\to\infty$ 且 $L_m\to\infty$），其上 $\|v_n\|\ge e^{bn}$。

（在 [14A](det14.md) 的连续高层定理及 [14C](rate14.md) 的最小分母版中，这两个条件对 $\gamma$ 与 $1/2$ 两组目标均无条件成立。）

**定理 1。** 不存在任意维数 $d\ge1$、常系数矩阵 $T\in M_d(\overline{\mathbb Q})$、初值 $z_0\in\overline{\mathbb Q}^d$、线性投影 $\pi:\overline{\mathbb Q}^d\to\overline{\mathbb Q}^2$ 及任意非零标量列 $\lambda_n\in\mathbb C^\times$，使得 $z_{n+1}=Tz_n$ 且最终有
$$
w_n:=(\lambda_n A_n,\lambda_n B_n)^t=\pi(z_n).
$$
这里**不要求** $T$ 可逆，**不要求** $Q_n$ 服从同一递推，也允许任意 Jordan 块和任意多个同模主导特征值。

**证明。** 由 $\|v_n\|\ge e^{bn}$ 知 $w_n$ 不最终为零。因为 $w_n=\pi(T^n z_0)$ 是 $\overline{\mathbb Q}$ 上的非零指数多项式，可将所有非零主导模的项整理为
$$
w_n=\rho^n n^k\left(\sum_{j=1}^s c_j\omega_j^n+O(n^{-1})\right),
$$
其中 $\rho>0$，$k\in\mathbb Z_{\ge0}$，$\omega_1,\ldots,\omega_s$ 为互异单位模复数（$|\omega_j|=1$），系数向量 $c_j\in\overline{\mathbb Q}^2$ 不全为零。于是对所有充分大的 $n$ 有 $\|w_n\|=O(\rho^n n^k)$。

记 $q_n=\lambda_n Q_n\ne0$，则 $v_n=w_n/q_n$。在每个高层 $n$ 上，
$$
|\ell w_n|=|q_n|\,|\ell v_n|\le C|q_n|=C\frac{\|w_n\|}{\|v_n\|}
\le C e^{-bn}\|w_n\|=O\!\left(e^{-bn}\rho^n n^k\right).
$$
除以 $\rho^n n^k$ 得
$$
\left|\sum_{j=1}^s(\ell c_j)\omega_j^n\right|=O(n^{-1})
$$
在整个连续高层段 $[N_m,N_m+L_m)$ 上一致成立。取 $m$ 充分大使 $L_m\ge s$，令 $n=N_m+h$（$h=0,1,\ldots,s-1$），得到线性方程组
$$
\sum_{j=1}^s \big((\ell c_j)\omega_j^{N_m}\big)\omega_j^h=O(N_m^{-1})
\qquad(0\le h<s).
$$
系数矩阵 $(\omega_j^h)$ 为固定可逆的 $s\times s$ Vandermonde 矩阵，与 $m$ 无关。左乘其逆并取模，由 $|\omega_j|=1$ 得 $|\ell c_j|=O(N_m^{-1})\to0$，故 $\ell c_j=0$ 对一切 $j$ 成立。

任取 $c_j=(c_{j,1},c_{j,2})^t\ne0$。因 $c_j\in\overline{\mathbb Q}^2$ 且 $x c_{j,1}+y c_{j,2}=0$，立即推出 $\theta=x/y=-c_{j,2}/c_{j,1}\in\overline{\mathbb Q}$，与 Gelfond–Schneider 定理矛盾。证毕。

**Poincaré 与 $P$-递归推广。** 上述论证仅用到存在有限主导展开 $w_n=\rho^n n^\kappa(\sum_{j=1}^s c_j\omega_j^n+o(1))$（$c_j\in\overline{\mathbb Q}^2$ 不全为零）。因此对任意 Poincaré 型有理递推 $z_{n+1}=T(n)z_n$（$T(n)=T_0+O(1/n)$）或高阶 $P$-递归标量递推，只要实际解具备该类主导展开（例如主导特征值非共振且有代数特征向量），同样被排除。共振或退化初值若缺乏渐近展开则不在覆盖范围内。

**锐利边界（变系数反例）。** 若允许矩阵元素为非常数、非有理函数，则 4 维隐状态存在反例：取 $t=0,Q_j=1$，令 $p_j/q_j$ 为 $\theta=\log2/\log3$ 的连分数渐近分数（部分商为 $a_j$），置 $A_j=q_j,B_j=-p_j$，则 $0<|xA_j+yB_j|\le|y|/q_j$、$\|v_j\|\ge q_j$ 均指数成立，且 $(q_{j+1},q_j,p_{j+1},p_j)^t$ 满足 4 维一阶矩阵递推。其系数 $a_{j+1}$ 不是 $j$ 的有理函数，恰好刻画了定理的边界。

## 2　高维有理矩阵递推的 Frobenius 障碍与 $d\ge3$ 漂移反例

现在考察 [15C](rank15.md) 的高维推广：设 $T(X)\in M_d(\mathbb Q(X))$（$d\ge2$），射影轨道 $P_{n+1}=T(n)P_n\in\mathbb P^{d-1}(\mathbb Q)$ 从某层起有定义，允许每个素数都有奇异层。设在素数集 $\mathcal P$ 的每一处 $p$，$P_n$ 以正指数速率收敛到 $L_p\in\mathbb P^{d-1}(\mathbb Q_p)$：$d_p(P_n,L_p)\le C_p p^{-\varepsilon_p n}$（$\varepsilon_p>0$）。

**定理 2（公共特征线与 Frobenius–Smith 障碍）。** 将 $T(X)$ 清分母视为多项式矩阵，固定 $p\in\mathcal P$：

1. 沿子列 $n=a+p^k$（$k\to\infty$）取极限得 $T(a)L_p\subseteq L_p$（$\forall a\in\mathbb Z$，允许 $T(a)L_p=0$），故存在多项式 $a(X)\in\mathbb Q_p[X]$ 使 $T(X)\ell=a(X)\ell$（$\ell$ 为 $L_p$ 代表）。由于 $a(X)$ 必是固定首一特征多项式 $\chi_T(X,Y)=\det(YI-T(X))\in\mathbb Q[X,Y]$ 在 $\mathbb Q_p[X]$ 中的根，而 $\chi_T$ 在 $\overline{\mathbb Q}(X)$ 上至多有 $d$ 个根，因此一切可能出现的 $a(X)$ 均落入某个与 $p$ 无关的固定有限 Galois 扩张 $K/\mathbb Q$ 上的有限多项式集合。对每个这样的 $a(X)\in K[X]$，最大公共特征子空间 $W=\{v\in K^d:T(X)v=a(X)v\}$、商空间 $K^d/W$ 上的诱导多项式矩阵 $\overline T(X)\in M_{d'}(K[X])$ 及其行列式 $D(X)=\det\overline T(X)\in K[X]$ 均取自与 $p$ 无关的有限列表，随 $p$ 变化的仅为嵌入 $K\hookrightarrow\mathbb Q_p$。
2. 设轨道不被 $W$ 捕获，且 $a(X)\not\equiv0$、$D(X):=\det\overline T(X)\not\equiv0$。则对每个避开有限坏素数集（系数分母、$K/\mathbb Q$ 分歧素数、首项与去重根判别式因子）的好素数 $p\in\mathcal P$，在相应嵌入 $K\hookrightarrow\mathbb Q_p$ 决定的素位下必然有
$$
\boxed{\,r_p(D)>r_p(a)\,}
$$
（仅统计落在 $\mathbb F_p$ 中且按原重数计算的根）。特别地，$D(X)$ 必有 $\mathbb F_p$-根。因此若上述有限列表中每个（或所落入的）非零 $D(X)\in K[X]$ 均对正密度素数无 $\mathbb F_p$-一次根（例如 $K=\mathbb Q$ 且每个相应 $D$ 均不可约且次数 $\ge2$），则不可能在所有充分大素数处指数收敛，**完全不需要任何高度假设**。

**证明。** 在好素数处选取与 $W$ 适配的 $\mathbb Z_p$-幺模基，商坐标 $z_n$ 满足 $z_{n+1}=\overline T(n)z_n/(a(n)+b(n)^Tz_n)$。由 $v_p(z_n)\ge\varepsilon_p n-O_p(1)$ 而 $v_p(a(n))=O_p(\log n)$，充分大时 $v_p(z_{n+1})-v_p(z_n)=v_p(\overline T(n)z_n)-v_p(z_n)-v_p(a(n))$。利用伴随矩阵 $\operatorname{adj}(\overline T(n))\overline T(n)=D(n)I$（或 $\mathbb Z_p$ 上 Smith 标准型），必有 $v_p(\overline T(n)z_n)-v_p(z_n)\le v_p(D(n))$。对 $n<N$ 求和并代入 15C 第二节的根计数公式得
$$
\varepsilon_p N-O_p(1)\le v_p(z_N)
\le\frac{r_p(D)-r_p(a)}{p-1}N+O_p(\log N).
$$
令 $N\to\infty$ 即得 $r_p(D)>r_p(a)$。

**两个锐利反例。**

1. **$\det\overline T\equiv0$ 不可省略：** 取 $d=3,a(X)=1$，$\overline T(X)=\bigl(\begin{smallmatrix}0&1\\0&X\end{smallmatrix}\bigr)$，初值 $z_1=(0,1)^t$，则 $z_n=((n-2)!,(n-1)!)^t$ 在一切素数处指数趋零，此时 $D\equiv0$，Frobenius 条件无适用对象。
2. **$d\ge3$ 时 15C 的普遍 $1/(p-1)$ 下界失效：** 对任意 $k\ge2$、$d=k+1$，取 $T(X)=1\oplus B_k(X)\in M_d(\mathbb Z[X])$，其中 $B_k(X)$ 为 $k\times k$ 循环移位矩阵，将 $(v_0,\ldots,v_{k-1})^t$ 映到 $(v_1,\ldots,v_{k-1},Xv_0)^t$，有 $\det B_k(X)=(-1)^{k-1}X\not\equiv0$。从 $z_1=(1,0,\ldots,0)^t$ 出发，非零坐标只在步标 $n\equiv1\pmod k$ 时乘以 $n$。对每个不整除 $k$ 的素数 $p$，精确有
$$
\lim_{n\to\infty}\frac{v_p(z_n)}{n}=\frac{1}{k(p-1)}=\frac{1}{(d-1)(p-1)}<\frac{1}{p-1}.
$$
例如 $d=3$ 时商坐标初值 $z_1=(1,0)^t$ 对应完整射影向量 $P_{2m+1}=[1:(2m-1)!!:0]$，在一切奇素数处恰具速率 $\frac{1}{2(p-1)}$（已在 [binet16.py](binet16.py) 核验）。因此不能像 15C 那样在一般 $d\ge3$ 中断言 $v_p(z_n)/n$ 的下极限必至少为 $1/(p-1)$。

**可三角化情形的高度恢复。** 若在固定数域 $K$ 上所有 $\overline T(a)$ 可同时化为上三角矩阵（记对角多项式为 $d_1(X),\ldots,d_{d'}(X)$），则对未落入 $W$ 的轨道，取最后一个不最终为零的商坐标 $z_{n,r}$，它独立服从标量递推 $z_{n+1,r}=d_r(n)z_{n,r}/(a(n)+b(n)^Tz_n)$。于是 15C 第二至四节逐字适用，恢复 $\lim v_p(z_{n,r})/n=(r_p(d_r)-r_p(a))/(p-1)\ge1/(p-1)$；从而在 $\sum_{p\in\mathcal P}\frac{\log p}{p-1}=\infty$ 时必有 $\log H_n/n\to+\infty$，且在统一局部精度下恢复 $\liminf\log H_n/(n\log n)\ge\frac{1}{D(2+\beta)}$（$D$ 为固定消失齐次式的次数）。

上述障碍均不区分 $\gamma$ 与 $1/2$ 对照，不构成无理性证明。
