# 12A　清除系数分母后仍趋零的有符号误差

## 命题

沿用 [11B](short11.md) 的 $M,D=1+2^N M,a_{qj}, A=\sum a_{qj}$。设 $u_{qj}=\log(\sqrt q/j)$，$L=\sum a_{qj}u_{qj}$，此处 **不除以** $D$。在有限处使用 $\frac12\log_p q-\log_p j$。原表在 [11C](bounds11.md) 中满足 $|A\gamma-L|\to\infty$。

任取固定整数 $b\ge1$ 和符号 $\sigma=\pm1$。对充分大的 $N$，只修改 $q=2$ 一组，允许补零到 $j=(b+1)N$，可得整数表 $a'$，保持 $A$、模 $M$ 的每个系数、所有固定阶导数的各处极限，且

$$
0.48 M H_{b,N}<\sigma(A\gamma-L')<1.52 M H_{b,N},
\qquad H_{b,t}=-\sum_{k=0}^t(-1)^k\binom tk\log(bt+k).
$$

这里 $L'=\sum a'_{qj}u_{qj}$。令 $\rho_b=b^b/(b+1)^{b+1}$，则
$$
|L'/A-\gamma|\asymp_b N^{-1/2}(\rho_b/2)^N,\qquad
|A\gamma-L'|\asymp_b MN^{-1/2}\rho_b^N\to0.
$$
特别地 $b=1$ 给出 $8^{-N}/\sqrt N$ 量级。选择较大但固定的 $b$ 可使指数衰减率任意大，代价是支撑长度的常数随之增大。这里没有控制按每个输入所付成本的最优效率。

## 1　正的差分块

从 $\log y=\int_0^\infty(e^{-v}-e^{-yv})\,dv/v$ 得
$$
H_{b,t}=\int_0^1\frac{x^{bt-1}(1-x)^t}{-\log x}\,dx
=\int_0^1 B(bt+u,t)\,du .
$$
由 $x/(1-x)\le1/(-\log x)\le1/(1-x)$ 得
$$
\frac b{b+1}B(bt,t)\le H_{b,t}\le B(bt,t)
=\frac1{t\binom{(b+1)t-1}t}.
$$
Stirling 公式给出 $H_{b,t}\asymp_b\rho_b^t/\sqrt t$。所以相邻比 $H_{b,t-1}/H_{b,t}$ 有界。对 $b=1,t\ge2$，在第二个积分中逐点比较相邻 Beta 函数，得到比值至多
$(2t-2+u)(2t-1+u)/((t-1+u)(t-1))\le8$。
又 $\rho_b\le1/4$，且
$\log M/N\le\sum_{n\ge2}\log(n)/n^2\le\log(2)/4+(1+\log2)/2<\log4$。
这证明了所需的衰减。

## 2　不以欧拉常数为输入

截取 11B 的单独 $q=2$ 分量至阶 $K$，不取整，令
$$
T_K=\frac{\sum b_{2j}u_{2j}}{\sum b_{2j}}.
$$
零阶分母为 $-\sum_{k=0}^K 2^{-k-1}/(k+1)$，绝对值至少 $1/2$。11C 的 $J_K$ 余项单独去掉权重 2 得 $|T_K-\gamma|\le 6\cdot 2^{-K}$。程序用
$j b_{2j}=(-1)^j2^{-K-1}\sum_{i=j}^{K+1}\binom{K+1}i$，
由二项式递推或按最后一次成功的位置求和可证。

取 $K=(2+b+\operatorname{bitlength}(b+1))N+16$。原表满足 $|A|<16M2^N$ 对充分大 $N$ 成立，在程序中另逐例检查。由第一节的粗界 $H_{b,N}\ge 1/(2N\,2^{(b+1)N})$ 得
$$
|A|\cdot|T_K-\gamma|/M<0.01H_{b,N}.
$$

## 3　逐步修正

初值 $E_0=(AT_K-L)/M$。依次选整数 $d_t$ 使
$|E_{t-1}/H_{b,t}-d_t|<0.51$，置 $E_t=E_{t-1}-d_tH_{b,t}$。开区间留出舍入余量，任意精度区间算法可枚举并验证，平局也能终止。最后把 $d_N$ 改为 $d_N-\sigma$。在位置 $(2,bt+k)$ 加上
$$M d_t(-1)^k\binom tk.$$
每块系数和为零，$L$ 增加 $M d_tH_{b,t}$。最后的偏移保证带符号余项在 $0.49H_{b,N}$ 与 $1.51H_{b,N}$ 之间，加入代理误差即得命题。符号来自主动偏移，不代表原序列自带单调性。

## 4　高度、导数和支撑

11C 给出 $d_1=O((2/\sqrt3)^N+1)$，其余数字由相邻比得 $O_b(1)$。总改动的绝对值之和为 $O_b(M2^N)=O_b(D)$，所以对数高度仍为 $O_b(N)$。任一 $p\mid M$ 处各阶矩改动都在 $p^{m_p}\mathbb Z_p$ 内，因为局部对数输入是整的，且 $D$ 是单位。

实端须利用抵消。块函数
$$
P_t(s)=2^{s/2}\sum_{k=0}^t(-1)^k\binom tk(bt+k)^{-s}
=\frac{2^{s/2}}{\Gamma(s)}\int_0^1 x^{bt-1}(1-x)^t(-\log x)^{s-1}\,dx
$$
先在 $\Re s>0$ 成立，后延拓到 $\Re s>-t$。任一固定圆盘 $|s|\le R$ 上取整数 $t_0>R+1$，把 $t-t_0$ 个因子 $x^b(1-x)$ 以 $\rho_b$ 控制，其余积分一致可积。因此对 $t\ge t_0$ 有 $\sup |P_t|\ll_{b,R}\rho_b^{t-t_0}$。有限个小指标用原有限和。除以 $D$ 后总改动为 $O_{b,R}(3^{-N/2})$。Cauchy 估计传给各固定阶，零阶极限非零使对数导数也相容。

对任一素数 $\ell$，改动给 $L'/A$ 的 $\log\ell$ 系数带来的变化为 $O_b(\log N)$，因为每个输入的素因子重数至多 $O_b(\log N)$。因而 [11D](obstruction11.md) 的区间中原有指数级系数依然存在。这里的高精度依赖越来越多的对数。

## 5　为何没有推出无理性

若 $\gamma=u/v$，则 $2v(A\gamma-L')=2Au-\log R$，其中 $R=\prod(q/j^2)^{v a'_{qj}}$ 是正有理数。左侧可以非零且很小，右侧没有整数离散性。若直接将第二节的代理换成 $1/2$，只需允许 $d_1=O(2^N)$，所有有限处、零阶、长度、高度和双边误差仍成立。此简单版本会改动高阶实导数。[12B](translate12.md) 处理更强的对照。

对数的交错二项式组合有经典背景，可参阅 [Sondow 的乘积表示](https://arxiv.org/abs/math/0306008) 与 [Guillera–Sondow 的积分公式](https://arxiv.org/abs/math/0506319)。本篇推导只使用上列恒等式，未主张优先权。
