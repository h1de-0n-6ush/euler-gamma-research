> 中文 | [English](en/audit16.md)

# 16E　复核分歧、无效反例否证与检验边界

本轮围绕第十五轮留下的三条缺口，调用 Open Math OS Platform 的 **Kimi K3.1 Pro** 运行了 12 个直接并行会话（A 至 H 为独立研究组，I 至 L 为针对 16A–16D 成品的独立对抗审查组），全部 12/12 均获得模型调用记录、完整正文与 `turn_complete` 事件。另启动了 1 个 8 成员 Ultramath 群组会话（U 组）探索 $j_0\asymp N$ 的全整向量正核障碍；因 20 分钟研究时限到期，已按规范以 `chat_stop`（`stop_ultramath=true`）提前中止，不计为完成报告，也不采用其未完结输出。

下述各项均为逐行代数核算与本地独立计算的结果，不以平台赞成票数代替数学证明。

## 1　16A（正 Binet 核与无对数格）复核

* **否证 A 组的无效反例。** A 组声称取 $N=3,P_M(z)=(1-Mz)^2$ 并选 $M\equiv29\pmod{60}$ 可使全部 $c_j\in\mathbb Z$ 且 $I(c^{(M)})=O(M^{-3})\to0$，从而否定 $j_0=1$ 的下界。独立核对发现两处致命错误：
  1. $M=29$ 时 $c_1=30^2/24=75/2\notin\mathbb Z$、$c_2=-117^2/15=-4563/5\notin\mathbb Z$；实际整性同余为 $M\equiv11\pmod{60}$。
  2. A 组将 $[1/M,\infty)$ 段的积分误估为 $O(e^{-\pi/M})$，实际上 $\int_{1/M}^\infty\frac{2t^5\,dt}{(e^{2\pi t}-1)(t^2+1)(t^2+4)(t^2+9)}$ 趋向正极限 $\approx4.8557\times10^{-5}$，乘以 $M^2$ 后满足 $I(c^{(M)})\sim4.8557\times10^{-5}M^2\to+\infty$（见 [binet16.py](binet16.py) 在 $M=11,71,491,5951$ 的复算）。这反过来验证了 [16A](binet16.md) 的 Lukács–Chebyshev 下界。
* **采纳 B 组关于 $T_k(n)$ 峰值的更正。** 初始草算将 $a_r=\binom{2n}{r}(n-r)^{2n}$ 的峰值粗估在 $0.27n$；B 组严格指出其准确位置为 $\rho\approx0.1663$（满足 $\log\frac{2-\rho}{\rho}=\frac{2}{1-\rho}$），且指出 $T_k(n)\ne0$ 受 $\log|T_k|\sim2n\log n$ 限制不能直接改进 15A 的单点下界，同时给出 $a\ge3$ 高次幂节点的无条件劣势分析。
* **I 组独立审查 16A。** 逐项复核了无对数格整基、抽屉界、Lukács–Chebyshev 常数 $(m+1)^2/(R-j^2)$、$\exp(2m\sqrt{2\delta})$、前因子 $c_0(jN)^{-1/2}$ 与 $\delta_0=0.008$（对应指数 $0.99892N<0.9991N$），未发现实质性错误；按其意见补注 $a_r$ 至多在相邻两项并列取最大。

## 2　16B（隐状态与高维奇异递推）复核

* **修正 C 组关于 $d\ge3$ 漂移下界的错误。** C 组正确指出 Frobenius 条件须附加 $\det\overline T\not\equiv0$（并给出 $B=\bigl(\begin{smallmatrix}0&1\\0&X\end{smallmatrix}\bigr)$ 反例），但其在第 3 节无证明地声称 $d\ge3$ 非捕获轨道仍恒有 $\liminf v_p(z_n)/n\ge1/(p-1)$。本地构造的循环移位矩阵 $T(X)=1\oplus B_k(X)\in M_{k+1}(\mathbb Z[X])$ 直接否证了该断言：它在每个 $p\nmid k$ 处精确达到 $\frac{1}{k(p-1)}<\frac{1}{p-1}$（[binet16.py](binet16.py) 已核验 $d=3,4$）。[16B](hidden16.md) 仅在同时可三角化情形恢复 $1/(p-1)$ 漂移与高度下界。
* **采纳并强化 D 组结果。** D 组给出任意维常系数隐状态障碍及 4 维连分数变系数反例。16B 结合 14A 的连续高层段与 $s\times s$ Vandermonde 矩阵，把证明推广到允许任意非零射影缩放 $\lambda_n\in\mathbb C^\times$。
* **J 组独立审查 16B。** 指出两处需补严的前提：定理 1 须明示 $z_0\in\overline{\mathbb Q}^d$ 与 $N_m\to\infty$；定理 2 须说明为何局部特征值 $a(X)\in\mathbb Q_p[X]$ 属于与 $p$ 无关的固定数域 $K$。16B 已补入特征多项式 $\chi_T(X,Y)=\det(YI-T(X))\in\mathbb Q[X,Y]$ 的有限根论据，将 $a(X),W,\overline T(X),D(X)$ 严格锁定在固定 Galois 扩张 $K/\mathbb Q$ 上，并区分了商坐标 $z_1$ 与完整射影向量 $P_{2m+1}$。

## 3　16C（势论极限与八次加速核）复核

* **修正 E 组两处错误。**
  1. E 组以带符号测度 $\frac{N}{N-k}\mu_E-\frac{k}{N-k}\delta_1$ 写出 $|V(z)|\le\|V\|_{[0,1]}|\phi(z)|^N|1-z|^{-k}$，推出下界 $r_*(1/2)\approx0.2495$。该不等式不成立（带负质量点不能直接套用无权 Bernstein–Walsh）；[kernel16.py](kernel16.py) 用显式 62 次 Jacobi 多项式给出 $\|V\|_{[0,1]}^{1/62}\approx0.245472<0.2495$ 直接否证之。正确的 Saff–Varga 精确极限为 $r_*(1/2;\zeta_3)\approx0.2303114919$，已在 [16C](kernel16.md) 用初等次调和极大值原理自包含证明。
  2. E 组构造的 20 次核 $P(t)=((1-t)^3(80t^2-t-1))^4$ 在 $\zeta_3$ 处取值为 $3^{22}\zeta_3^2$，除以 $3^{22}\zeta_3^2$ 后系数落入非实复数而非 $\mathbb Z[1/3][t]$（消去相位须再立方至 60 次）。16C 改用本地发现的八次对 $V_2=-t^3(1-t)^5/32$ 与 $V_3=t^2(1-t)^4(8t^2-t-1)/81$，纯实整有理系数且基数 $0.341565<0.3581<1/(1+\sqrt3)$。
* **K 组独立审查 16C。** 核验了定理 1 次调和证明、定理 2 导数恒等式与八次核的全部代数/局部/符号性质，并指出两项补充：须明确将实多项式可达性归于经典 Saff–Varga / Saff–Totik 结果，同时证明 $\mathbb Z[1/3]$ 稠密性对奇偶 $b$ 均成立；另外 K 组按 $\sum_p\frac{\log p}{p^2-1}\approx0.570$ 算得字典净指数 $0.0885$，而 15D 原文定义为 $\mu=\sum_p\frac{\log p}{p^2}\approx0.4931$（净指数约 $0.165$），16C 已显式注明所用 $\mu$ 定义以消除歧义。

## 4　16D（超越数缺口、跨层坍缩与平移边界）复核

* **修正 F 组关于跨层消去的表述。** F 组将 15D 跨层消去得到的 $Q\gamma=\sum x_i E_{N_i}$ 置于 $\gamma=u/v$ 下讨论；实际因纯对数表不含常数项，无须假设 $\gamma\in\mathbb Q$，只要整系数满足严格小误差 $\sum|x_i||E_{N_i}|<\gamma$ 便直接迫使 $Q=0$。
* **采纳 G、H 组及 L 组审查意见。** 按 L 组核查修订了 [16D](bridge16.md)：将 $h(\alpha_N)\le\exp(O(N))$ 明确标为上界（现有下界过弱而非证明了实际双指数差距）；限定坍缩结论针对整系数与严格不等式 $<\gamma$；将 Sondow 路线的 $\mathcal R=\kappa/C>1$ 标为清分母充分条件而非一般必要条件，避免无文献依据的全称断言。
