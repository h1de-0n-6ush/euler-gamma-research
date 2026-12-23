# 05C　指数积分的尺度联络、张量方向与周期轨道缺口

## 1. 两种不同的矩阵

Fresán 与 Jossen 在 [Exponential motives，§12.8，命题 12.8.7 及推论 12.8.8](https://javier.fresan.perso.math.cnrs.fr/expmot.pdf#page=283) 构造 Euler–Mascheroni 指数动机，得到 $\mathbb Q(-1)$ 被 $\mathbb Q(0)$ 扩张的非分裂对象。按其[导论中的基](https://www.jossenpeter.ch/PdfDvi/ExpMot.pdf#page=17)，周期矩阵为
$$C=\begin{pmatrix}1&\gamma\\0&2\pi i\end{pmatrix}.$$
指数周期猜想可推出更强的代数独立性。非分裂本身并不自动证明数值周期满足该猜想。

记 $N=\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)$。对 $a>0$ 的归一化 Mellin–Laplace 变换及其一阶参数矩阵为
$$J(a,s)=a\int_0^\infty e^{-ax}x^s\,dx=a^{-s}\Gamma(1+s),\qquad
Y_\gamma(a)=J(a,0)I+\partial_sJ(a,0)N=I-(\gamma+\log a)N.$$
这里 $Y_\gamma(1)$ 表示一阶导数，和上面的周期矩阵满足
$$C=\operatorname{diag}(1,2\pi i)\,Y_\gamma(1)^{-1}.$$
该等式仅在数值矩阵层面，左边的 Tate 周期不能当作有理换基删掉。

## 2. 保留所有尺度微分方程仍有一个常数自由度

把 $\gamma$ 换为任意常数 $c$ 定义 $Y_c(a)$。全部满足
$$\nabla_{\partial_a}Y_c=(\partial_a+N/a)Y_c=0.$$
沿原点逆时针一周，$Y_c$ 右乘 $I-2\pi iN$。在特征 $p$ 下，$\partial_a^p$ 作为 $\mathbb F_p(a)$ 上的导子为零。Leibniz 公式与 $N^2=0$ 给出
$$\psi_p(\partial_a)=(\partial_a+N/a)^p-\nabla_{\partial_a^{[p]}}=-a^{-p}N.$$
具体地，一次 $N$ 的各项合并为 $\sum_{j=0}^{p-1}\binom{p}{j+1}(1/a)^{(j)}N\partial_a^{p-1-j}$，仅 $j=p-1$ 留下，系数由 Wilson 定理得到。$p=2$ 亦成立。

故尺度联络、解析单值化的绕圈作用、全部上述曲率在 $c=0$ 与 $c=\gamma$ 时完全一样。前者是 $a^{-s}$ 的一阶矩阵，在 $a=1$ 取单位阵。这个例子排除了“仅凭基底上的联络或非零曲率就强制特殊点轨道非退化”的推理。这里的曲率是特征 $p$ 的量，不是一个 2 进 Galois 表示。

## 3. 张量积中的径向作用及真正的有理核

在 $r$ 份张量中设 $N_i$ 只作用于第 $i$ 个因子。共同尺度的生成元 $D=\sum_i N_i$ 是对数方向的和。因各 $N_i$ 交换且平方为零，特征 $p$ 下 $D^p=0$。由张量联络的曲率加法（各因子的导数作用于各自的张量因子，取 $p$ 次幂时混合项为零），共同尺度的曲率是 $-a^{-p}D$。单独改变第 $i$ 个因子的尺度则只得到 $N_i$。

考虑有理多项式 $P,Q_i$ 以及
$$f(x)=P(x)+\sum_i Q_i(x)\log x_i,\quad
\Lambda(f)=\int_{(0,\infty)^r}e^{-\sum x_i}f(x)\,dx.$$
记 $L(x^\nu)=\prod_i\nu_i!$ 并线性延拓。由 $\Gamma'(k+1)=k!(H_k-\gamma)$，
$$\Lambda(f)=A-\gamma B,\quad B=\sum_iL(Q_i),\quad
A=L(P)+\sum_{i,\nu}(Q_i)_\nu L(x^\nu) H_{\nu_i}\in\mathbb Q.$$
同时 $\Lambda(Df)=B$，此处 $D$ 将每个形式对数替换为 1 并按导数规则作用。存在有理核元素且单独 $N_i$ 不保核，例如 $f=\log x_1-\log x_2$，积分为零，但单个方向给出 1。径向和在这例中为零。

对这一阶空间，$\ker_{\mathbb Q}\Lambda$ 在径向 $D$ 下稳定，**当且仅当** $\gamma$ 无理。正向用候选 $f=\log x_1+c$，反向由 $A-\gamma B=0$ 得 $A=B=0$。仅凭该等价改写没有缩短证明。若允许任意多个不同变量的对数乘积但每个变量只出现一次，则每个积分为 $P_*(-\gamma)$，$P_*\in\mathbb Q[t]$，且径向导数的积分为 $P_*'(-\gamma)$。任意多项式均可用前 $k$ 个变量的对数乘积实现。故在所有张量次数要求此核稳定，等价于超越性（使用最小多项式的可分性）。这是比原题更强的要求，无需首先追求。

## 4. 算术张量几何究竟缺哪一步

[Monodromy and algebraic relations among periods，源稿](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex) 中 “Period orbit bound” 对满足其定义的系统，给出比较矩阵上代数多项式关系向算术群轨道的传播。见同稿 “Systems and compatible maps” 以及 “Comparison of transverse filtrations”。其出发对象来自普通光滑拟射影簇、指定相对上同调及 Tate 对象，配有相容的 Betti、代数 de Rham 和算术 2 进资料。只验一个数值矩阵或一条正则奇点方程，未提供这些资料。

令 $e=(1,0)$，$v_r=(-r,1)^T$。对候选 $r\in\mathbb Q$，
$$e C v_r=\gamma-r,\qquad e(I+tN)Cv_r=\gamma-r+2\pi i t.$$
若能在这个指数对象上独立建立所需的行关系传播，并给出一个非零平移，便能排除 $r$。只需这一个行关系，毋须全体多项式关系。**缺口**是将指数积分的快速衰减边界条件纳入算术比较，并证明其特殊点算术作用确实提供该平移。目前不能把 $a$ 平面绕圈、动机群非分裂、特征 $p$ 曲率和特殊点的算术群视为同一件事。05A 的零对照正说明逐层作普通 Kummer 逼近后直接取极限不够。

## 5. 高阶参数导数的核查

在 $s=0$ 附近
$$\log \Gamma(1+s)=-\gamma s+\sum_{k\ge2}(-1)^k\zeta(k)s^k/k.$$
在模 $s^{d+1}$ 的常数项为 1 的幂级数中，用对数系数作坐标是有理多项式双射。乘 $e^{ts}$ 只平移一次系数。故对所有此类平移不变的多项式恰为二次至 $d$ 次对数系数的多项式。即便输入[奇 ζ 值代数独立性手稿](https://github.com/openai/math/blob/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex) 中的结论，也不能只从这些不变量读出一次项。例如 $\Gamma''(1)-\Gamma'(1)^2=\zeta(2)$，平移后仍然一样。

可检验的下一问题是为快速衰减积分给出独立的算术比较估计。任何候选估计都要说明它在哪一项使用了 $e^{-x}$ 在无穷端的规范化，并在 $Y_0$ 或 05A 的 $U_m$ 上不产生假矛盾。

## 6. 把快速衰减端点保留下来的最小模型

在有理空间 $\mathcal V=\mathbb Q[x]+\mathbb Q[x]\log x$ 上，令 $\mathcal T=d/dx-1$。边界允许的有理原函数取自 $x\mathcal V$，这样两端的 $e^{-x}$ 加权边界项都消失。对 $k\ge1$，
$$\mathcal T(x^k)=kx^{k-1}-x^k,\quad
\mathcal T(x^k\log x)=kx^{k-1}\log x+x^{k-1}-x^k\log x.$$
逐次降低次数，得到
$$x^k\equiv k!,\qquad x^k\log x\equiv k!(\log x+H_k)\quad\bmod\mathcal T(x\mathcal V).$$
比较最高次项可知任何非零 $g\in x\mathcal V$ 的 $\mathcal T g$ 仍有正次数。因此商空间恰好二维，基为 $1,\log x$。这些降阶只用整数运算。对 $A+B\log x$，正实轴给出 $A-B\gamma$，绕原点正向一圈后再积分的差为 $2\pi i B$（小圆周的贡献为 $O(\epsilon|\log\epsilon|)$）。取列基 $1,-\log x$ 并反转差的方向，正好给出开头的 $C$。这在解析层面实现了两条行，但尚未证明两行间的算术关系传播。

给定候选有理数 $r$，考虑
$$u_r'-u_r=\log x+r,\qquad u_r(0^+)=0,\quad x>0.$$
唯一解为
$$u_r(x)=e^x\int_0^x e^{-t}(\log t+r)\,dt
=(e^x-1)(\log x+r)-\sum_{n\ge1}H_n x^n/n!.$$
后式可直接代回，因 $H_{n+1}-H_n=1/(n+1)$。分部积分还给出
$$u_r(x)=(r-\gamma)e^x-\log x-r-e^x E_1(x),\qquad
E_1(x)=\int_x^\infty e^{-t}dt/t.$$
因 $0<e^x E_1(x)<1/x$，若且唯若 $r=\gamma$，这个零端规范化的解在正实无穷端为 $O(\log x)$。其绕圈跳跃恒为 $2\pi i(e^x-1)$，与 $r$ 无关。这条方程把零端的有理系数、无穷端的增长约束以及绕圈跳跃放在同一个模型中。相比单独考察尺度联络，它没有把待求系数隐藏到任意换基中。

**待证的最小非消失命题**：对每个有理 $r$，上述零端解都具有非零的指数增长系数。这与原问题等价。下一步需要来自两端的独立估计，不能把此命题当成现成的定理。一个检错例是右端换成 $\mathcal T(x\log x)$ 时，零端解正好是 $x\log x$，有非平凡跳跃却没有指数增长。因此估计还须区分商空间中的非零类和恰当导数。

## 7. 与已知混合函数猜想的交叉检验

令 $\operatorname{Ein}(z)=\sum_{k\ge1}(-1)^{k-1}z^k/(k\,k!)$。由二项式展开或微分得 $\sum H_n z^n/n!=e^z\operatorname{Ein}(z)$。端点公式在 $x=1$ 给出
$$E_1(1)=\operatorname{Ein}(1)-\gamma,\qquad
\delta=eE_1(1)=\sum_{n\ge1}H_n/n!-e\gamma.$$
其中 $\delta$ 是 Euler–Gompertz 常数。$\operatorname{Ein}$ 为 E 函数（系数的公分母由最小公倍数控制，且 $z\operatorname{Ein}'(z)=1-e^{-z}$）。若 $\gamma$ 代数，则上述 $E_1(1)$ 和 $\delta$ 都属于 E 函数值环。故独立证明任一者不属于该环足以推出更强的结论。只证明 $\delta$ 超越并不够。可参考 [Fischler–Rivoal 关于算术 Gevrey 级数的工作](https://arxiv.org/abs/2301.13518)，其中相关排除涉及附加猜想，本稿没有调用这些猜想作为定理。
