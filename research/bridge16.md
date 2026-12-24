> 中文 | [English](en/bridge16.md)

# 16D　对数共同表的超越数缺口、跨层消去坍缩与平移边界

第十五轮的 [15D](dict15.md) 已能在不读取 $\gamma$ 与总误差的条件下产出联合最简整数表，使 $0<|A_N\gamma-L_N|\to0$，其中 $L_N=\sum_{\ell\le B_N}C_{\ell,N}\log\ell$（$C_{\ell,N}\in\mathbb Z$）。本篇严格刻画为什么不能从这类纯对数共同表经由超越数下界、跨层消去或单侧实端识别推出 $\gamma$ 无理。

## 1　单对数超越数下界的双指数缺口

假定 $\gamma=u/v\in\mathbb Q$（最简），记
$$
\alpha_N=\prod_{\ell\le B_N}\ell^{C_{\ell,N}}\in\mathbb Q_{>0},\qquad
E_N:=A_N\gamma-L_N=\frac{u}{v}A_N-\log\alpha_N .
$$
令 $P_N=\sum_{C_{\ell,N}>0}C_{\ell,N}\log\ell$、$Q_N=\sum_{C_{\ell,N}<0}(-C_{\ell,N})\log\ell$，则 $\alpha_N$ 的精确绝对对数 Weil 高度为 $h(\alpha_N)=\max(P_N,Q_N)$。在 15D 中 $|A_N|=\exp((\mu+o(1))N)$，各整数系数绝对值和亦为 $\exp(O(N))$，从而 $h(\alpha_N)=\exp(O(N))$，同时有理数 $(u/v)A_N$ 自身的高度为 $(\mu+o(1))N$。

对非零单对数线性型 $|\log\alpha_N - r|$（$r=(u/v)A_N$），由于目前对 15D 仅掌握上界 $h(\alpha_N)\le\exp(O(N))$（未证明其精确双边阶），标准的 Mahler 与 Baker–Waldschmidt 型结果仅能给出示意量级为
$$
\left|\log\alpha_N-\frac{u}{v}A_N\right|\ge\exp\!\big(-C\,h(\alpha_N)\max(N,\log h(\alpha_N),1)\big)
$$
的下界，代入现有高度上界后至多到双指数小 $\exp(-\exp(O(N)))$。而 15D（即使换用 [16C](kernel16.md) 逼近势论极限的加速核）提供的上界仅为单指数级 $|E_N|=\exp(-(\tau-\mu+o(1))N)$。现有超越数下界远远弱于所需尺度，故不能由此导出与 $\gamma\in\mathbb Q$ 的矛盾。

## 2　纯对数表跨层消去的结构性坍缩

自然尝试是取 $K$ 个不同层的表 $N_1,\ldots,N_K$，以整系数 $x=(x_1,\ldots,x_K)\in\mathbb Z^K\setminus\{0\}$ 消去所有素数对数：
$$
\sum_{i=1}^K x_i C_{\ell,N_i}=0\qquad(\forall \ell).
$$
设联合支撑有 $s\le\pi(\max B_{N_i})$ 个素数，则满秩时需 $K>s$（线性版本约 $N/\log N$ 层）。更关键的是观察消去后的结果：由于 15D 的每层都是**纯对数线性型**（不含非零有理常数项），一旦 $\sum x_i L_{N_i}=0$，直接求和即得
$$
\boxed{Q\gamma=\sum_{i=1}^K x_i E_{N_i},\qquad Q:=\sum_{i=1}^K x_i A_{N_i}\in\mathbb Z .}
$$
**这里没有常数项 $-B$。** 因此对**整系数**消去向量 $x\in\mathbb Z^K$，甚至不需要假设 $\gamma\in\mathbb Q$：只要满足**严格不等式** $\sum_{i=1}^K |x_i|\,|E_{N_i}|<\gamma$（$\gamma\approx0.5772$），由 $|Q|\gamma<\gamma$ 与 $Q\in\mathbb Z$ 立即无条件迫使
$$
Q=\sum_{i=1}^K x_i A_{N_i}=0 .
$$
若取有理系数 $x_i$，则须先清分母再比较严格阈值；系数过大导致误差和 $\ge\gamma$ 时本判据不适用。但在任何满足严格小误差条件的纯对数整系数消去方案中，结果必然坍缩为平凡关系 $0=0$，无法产生非平凡整数线性型 $Q\gamma-B$。要得到 $B\ne0$，必须把对数表与含有独立有理常数项的对象（例如调和数 $h_j$ 或 Sondow 积分）联立。

## 3　平移识别与无理性的逻辑隔离及 Sondow 阈值

对真实芽 $G_\infty(s)$ 与其任意平移 $G_\delta(s)=e^{\delta s}G_\infty(s)$，记 $\log G_\infty(s)=\sum_{n\ge1}c_n s^n/n!$：

* 对一切 $n\ge2$ 有 $c_n(G_\delta)=c_n(G_\infty)$，而 $c_1(G_\delta)=\gamma+\delta$。因此任何只依赖二阶及以上对数导数的判据均无法检测 $\delta$。
* $\zeta(1+s)$ 与 $\Gamma(1+s)$ 的反射公式、Borel–Laplace 变换的支集平移（整体平移 $\delta$）及精确分布/范数相容性（如 [14D](source14.md) 的固定频率 Vandermonde 识别）确实可以通过固定一阶矩或支集原点排斥一切 $\delta\ne0$。
* **然而排斥一切 $\delta\ne0$ 对 $\gamma$ 是否无理不施加任何约束：** 若 $\gamma=r\in\mathbb Q$，真芽自身仍以 $\delta=0$ 满足全部归一化与识别条件。只有独立证明“若 $\gamma\in\mathbb Q$ 则某套固定归一化构造被迫落到 $\delta\ne0$”，平移障碍才会转化为无理性证明。

另一方面，在含常数项的纯整数形式路线（如带无对数约束的 Sondow 二重积分 $\iint_{[0,1]^2}\frac{P_n(x,y)}{(1-xy)(-\log(xy))}\,dx\,dy$；注意经典核 $x^n(1-x)^ny^n(1-y)^n$ 实际含素数对数，详见 [17B 更正](sondow17.md)）中，配合非零性，误差衰减率 $\kappa$ 与调和公分母 $\operatorname{lcm}(1,\ldots,cn)$ 算术代价 $C$ 满足 $\mathcal R=\kappa/C>1$ 是清分母方法导出无理性的**充分条件**（而非一般必要条件）。本轮及前十五轮考察的显式无对数积分与插值族均未跨越 $\mathcal R=1$；将 [16A](binet16.md) 的光滑数无对数格与正核/Padé 非零性结合仍面临同样的算术高度障碍。
