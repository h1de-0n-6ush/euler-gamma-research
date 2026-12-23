# CMF 研究笔记 02　素数周期与二阶子式的精确公因子

本篇解决笔记 01 的猜想 A、B，沿用 [Kalisch 等，第 16、20 页](https://arxiv.org/pdf/2610.13919) 的微分方程和轨迹。下文直接证明所需恒等式，不依赖论文的渐近结论。未作原创性认定。

令 $V_0=(1,-1,0)$，$V_{n+1}=V_n M(n)$，其中
$$
M(n)=\begin{pmatrix}
1&n^3&3(n^2-1)(n^2+n+1)\\
2&1-3n^2&-(n+1)(8n^2+n+5)\\
1&3n+2&6n(n+1)
\end{pmatrix}.
$$
**定理** 对所有素数 $p$ 和所有 $n\ge0$，有 $V_{n+p}\equiv V_n\pmod p$。每个 $V_n$ 都是本原整数向量。

## 1　从微分算子恢复递推

令 $\theta=z\,d/dz$，$R_n(X)=\prod_{j=1}^n(X+j)$，$f_n=z^nR_n(\theta)^2 e^{-z}$。由 $\theta z^n=z^n(\theta+n)$ 得
$$f_{n+1}=z(\theta+1)^2 f_n.$$
又 $f_n=\sum_{k\ge0}a_k z^{n+k}$，其中
$a_k=(-1)^k ((n+k)!/k!)^2/k!$。对 $k\ge1$ 有 $k^3a_k=-(n+k)^2 a_{k-1}$，故
$$(\theta-n)^3 f_n=-z(\theta+1)^2 f_n.$$
令 $J_n=(f_n,\theta f_n,\theta^2 f_n)$。上式给出 $\theta J_n=J_n A$，其中
$$A=\begin{pmatrix}0&0&n^3-z\\1&0&-3n^2-2z\\0&1&3n-z\end{pmatrix}.$$
对列向量定义 $L v=\theta v+A v$，取 $v=z(1,2,1)^T$。由乘积法则，
$J_{n+1}=J_n[v,Lv,L^2v]$。逐列展开后在 $z=1$ 代入恰得 $M(n)$，可用 check_jet.py 符号核验。又 $eJ_0(1)=V_0$，故 $eJ_n(1)=V_n$。

## 2　整数多项式上的素数周期

令 $D=\theta-z$，$h_n=e^z f_n=z^nR_n(D)^2 1\in\mathbb Z[z]$。于是 $V_n=(h_n,Dh_n,D^2h_n)|_{z=1}$。以下只对整数多项式取模。

在 $\mathbb F_p[X]$ 中，$R_p(X)=X^p-X=\prod_{j=0}^{p-1}(X-j)$。在特征零中先用降阶乘算子恒等式
$$\prod_{j=0}^{p-1}(D-j)h=e^z z^p (d/dz)^p(e^{-z}h)=z^p(\partial_z-1)^p h.$$
第一步来自 $D=e^z\theta e^{-z}$ 和 $\prod(\theta-j)=z^p\partial_z^p$，后者作用于单项式即得。右端已经消去指数。模 $p$ 后，中间二项式系数全为零，$\partial_z^p$ 在多项式环上也为零。因此 $R_p(D)h\equiv-z^p h$，包括 $p=2$。
因 $R_{n+p}\equiv R_pR_n$，得
$$h_{n+p}\equiv z^{n+p}z^{2p}R_n(D)^2 1=z^{3p}h_n.$$
$D$ 模 $p$ 与乘法 $z^{3p}$ 交换。取至二阶并令 $z=1$ 得所述周期。

## 3　两条猜想及其推论

因 $M(p-1)\equiv (1,2,1)^TV_0$，有 $V_p\equiv\lambda_p V_0$。比较第一分量即 $\lambda_p\equiv1$。写 $n=kp+r$，$0\le r<p$，则 $V_n\equiv V_r$。从 $V_0$ 到 $V_r$ 的每一步行列式为 $(j+1)^6$，均非零模 $p$。故 $V_n$ 不会模任何素数成为零向量，本原性得证。

设 $B(n)=(n+1)^4 M(n)^{-T}$，$P_0=(1,1,0),Q_0=(1,1,1)$，两行逐步右乘 $B(n)$。由于 $\det B(n)=(n+1)^6$，叉积变换公式给出
$$P_n\times Q_n=(n!)^2V_n,\qquad \gcd(P_n\times Q_n)=(n!)^2.$$
若两行组成的矩阵的 Smith 不变量为 $s_1\mid s_2$，则 $s_1s_2=(n!)^2$，故 $s_1\mid n!$。还可取任意两个整数列 $u,v$，记 $g(u)=\gcd(P_nu,Q_nu)$，$g(v)$ 同理。只要投影行列式非零，就有
$$g(u)g(v)\mid(n!)^2 V_n\cdot(u\times v).$$
这是对两个投影的联合限制。单列约分量仍需独立估计，不能据此断言 γ 无理。
