# 09A　从整数幂和到归一化的两阶参数导数

## 1　固定阶数，恢复唯一的多项式

本文用 $\mathcal B_k(X)$ 表示伯努利多项式，$\mathcal B_1(X)=X-1/2$，$B_p=-p\Gamma'_p(0)$ 仍表示第六轮的 Morita 常数。对 $k\ge1$ 有
$$S_k(X)=\frac{\mathcal B_{k+1}(X+1)-\mathcal B_{k+1}(1)}{k+1},\qquad S'_k(X)=\mathcal B_k(X+1).$$
这是把幂和视作上限的多项式，撇号不是对 $k$ 求导。

把 [08A](rigidity08.md) 用于固定 $k$ 的上限序列。如果候选 $P_k$ 属于其中有限个三角块之和，对几乎所有素数在全体整数样本上连续延拓，则它是多项式。要恢复正确多项式，可要求
$$P_k(x+1)-P_k(x)=k x^{k-1},\qquad
\sum_{j=0}^{d-1}P_k((x+j)/d)=d^{1-k}P_k(x),\quad d\ge2.$$
两解之差为周期多项式即常数，第二式令常数为零。伯努利多项式由生成函数 $te^{xt}/(e^t-1)$ 满足两式。这里分布公式只需一个 $d$。若已假定多项式性，不必借助 08A。若只在非负整数上要求平移式，它已将该序列确定到一个常数，刚性的用途是排除从整数样本到其他点时在所选类别内的非多项式自由度。08A 不能对阶数也随上限增长的对角序列直接使用。

## 2　实端和有限处的解析族

实端取 $x>0$，
$$F_\infty(s,x)=-s\zeta(1-s,x),\quad F_\infty(0,x)=1,\quad
\partial_s F_\infty(0,x)=\psi(x).$$
特别地 $\psi(1)=-\gamma$。由 [DLMF 25.11](https://dlmf.nist.gov/25.11) 的 Hurwitz zeta 特值和 Laurent 展开，$F_\infty(k,x)=\mathcal B_k(x)$。平移式和分布式中的 $k$ 可以换成 $s$。

在 $\mathbb Z_p$ 上定义
$$F_p(s,x)=\int_{\mathbb Z_p}\mathbf1_{x+t\in\mathbb Z_p^\times}
\exp_p(s\log_p(x+t))\,dt.$$
非单位处被积函数定义为零，单位根对数取零。积分为 Volkenborn 极限 $p^{-h}\sum_{t=0}^{p^h-1}$。二进单位对数在 $4\mathbb Z_2$，故 $s\in\mathbb Z_p$ 可用。记 $u_\infty=1$，$u_p=1-1/p$，两处均有 $F_v(0,x)=u_v$。

下面说明所需的积分操作。把 $t$ 分到模 $p^2$ 的小盘，单位支上可在归一化盘坐标展开，被积函数的系数按几何速度衰减，对 $s$ 的闭单位盘系数范数同样成立。这由 $\log(1+z)$ 和 $\exp$ 的收敛半径直接得到。单项式 $t^j$ 的平均极限是 $\mathcal B_j(0)$，可由幂和多项式取零点导数。平均的赋值对所有 $j,h$ 均至少为 $-1$，因为 $\sum_{t<p^h}t^j$ 被 $p^{h-1}$ 整除。逐层提升，每一层之和模 $p^{h-1}$ 为上一层的 $p$ 倍。故可逐项取极限、求参数导数，并得到关于 $x$ 的局部解析性。同一论证允许把长度 $p^h$ 换成 $d p^h$，对固定正整数 $d$ 单项式极限不变，平均一致有界。

对 $k>0$，奇素数要求 $p-1\mid k$，二进要求 $2\mid k$。删除唯一非单位剩余类得
$$F_p(k,x)=\mathcal B_k(x)-p^{k-1}\mathcal B_k((x+a)/p),
\qquad 0\le a<p,\quad x+a\equiv0\bmod p.$$
在 $x=1$，右边是 $(1-p^{k-1})\mathcal B_k(1)$。这正解释了为何不能把整数阶的未经修正样本说成处处相同的解析插值。$k$ 是权重，$p^{k-1}$ 在 $k\to0$ 的 $p$ 进邻域内不能按通常指数延拓。

令 $D_v(x)=\partial_s F_v(0,x)$。由于 $\Gamma_p(p^h)=(-1)^{p^h}\prod_{1\le j<p^h,\ p\nmid j}j$，有
$$D_p(1)=\lim_{h\to\infty}\frac{\log_p\Gamma_p(p^h)}{p^h}=\Gamma_p'(0).$$
这里只需要 Morita 函数在零的可微性。关于 $p$ 进对数 Gamma 的相关分布式，参看 [Finat 的论文](https://arxiv.org/abs/1702.04200)。

## 3　两阶恒等式固定一阶常数

对 $p\nmid d$，将长度 $dp^h$ 的平均按 $d$ 分组，得
$$\sum_{j=0}^{d-1} F_p(s,(x+j)/d)=d\exp_p(-s\log_p d) F_p(s,x).$$
平移平均只剩两个端点，取极限给出
$$F_p(s,x+1)-F_p(s,x)=
\begin{cases}s\exp_p(s\log_p x)/x & x\in\mathbb Z_p^\times,\\0&x\in p\mathbb Z_p.\end{cases}$$
实端相同，所有 $x>0$ 使用第一支。取 $d=2$，二进取 $d=3$，总有 $\ell=\log_v d\ne0$。

**唯一性命题。** 固定零阶值 $u_v$，要求在 $s^3=0$ 下满足以上两式。实端系数连续，有限处系数在 $\mathbb Z_p$ 连续。则一阶系数唯一。

写 $F=u+sD+s^2E$。两解之差记为 $s f+s^2g$。平移式给出 $f,g$ 都以一为周期。令
$$Tf(x)=\frac1d\sum_{j=0}^{d-1}f((x+j)/d).$$
有 $Tf=f$，$Tg=g-\ell f$。有限处因整数稠密，$f,g$ 都为常数，故 $f=0$。实端 $T^a f$ 是长度 $d^a$ 的平移 Riemann 平均，趋于周期均值，故 $f$ 为常数。再对第二式在一个周期上积分，$T$ 保持均值，得 $\ell f=0$。反过来，只保留模 $s^2$ 的条件时，$D$ 加任意常数仍是解。因而这个模型确实需要二阶信息。

矩阵形式为 $J(F)=uI+DJ+EJ^2$，$J$ 是三阶单 Jordan 幂零块。分布作用是乘 $I-\ell J+\ell^2J^2/2$。在两个因子上取张量积时，一阶生成元变为 $J\otimes I+I\otimes J$。上述约束来自分布与非齐次平移同时成立，单独保留张量乘法没有这种结论。此矩阵模型不自带几何上所需的伽罗瓦比较。

## 4　同一个解析表达式，两个局部取值

定义可去奇点
$$R_v(s)=\frac{F_v(s,1)/F_v(2s,1)-1}{s}.$$
于是
$$R_\infty(0)=\gamma,\qquad R_p(0)=-\Gamma_p'(0)/u_p=B_p/(p-1).$$
在正偶数 $k$，实端值为 $r_k=(\mathcal B_k(1)/\mathcal B_{2k}(1)-1)/k$。有限端需要前述 Euler 因子。在 $k=(n!)^3$ 时，$r_k$ 与 $R_p(k)$ 之差趋零，因为两项修正因子与一之差赋值至少为 $k-1$，而 $F_p(k,1)$ 与 $F_p(2k,1)$ 趋向非零 $u_p$。实端的 $r_k$ 当 $k\to+\infty$ 趋于零，由偶伯努利数的阶乘公式可见。这不是 $s\to0$ 的实极限。

以此模型为归一化条件，08C 中 $A_N+\lambda Z_N$ 若要求所有有限处极限等于 $R_p(0)$ 就必须有 $\lambda=1$。只需用 $p=2$，由 [08D](precision08.md) 在 $N=4$ 取模 $4$ 得 $B_2\equiv2\bmod4$。这排除了此族里的缩放自由，但不能排除其他同极限的有理逼近。更重要的是，实端等式本身没有强迫选用这套有限处归一化。
