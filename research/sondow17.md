> 中文 | [English](en/sondow17.md)

# 17B　Sondow 二重积分的对数结构、无对数子空间与正 Binet 核高指标窗口

本篇完成两项严格工作：第一，给出一般多项式权下 Sondow 二重积分的精确公式，更正 [16D](bridge16.md) 初稿中“Sondow 积分自动无对数”的宽松表述，并刻画其无对数子空间与正性下界；第二，收紧 [16A](binet16.md) 正 Binet 核的无条件发散窗口至 \(\delta_0=0.015\)，并证明高指标区间内光滑数零约束不产生正比例次数缩减。

## 1　Sondow 二重积分的精确对数分解与更正

对任意次数至多为 \(N\)（关于每个变量）的多项式 \(P(x,y)=\sum_{0\le a,b\le N}c_{a,b}x^ay^b\in\mathbb Q[x,y]\)，若 \(P(1,1)=0\)，则在 \((1,1)\) 附近令 \(u=1-x,v=1-y\) 有 \(P=O(u+v)\)、\((1-xy)(-\log(xy))\asymp(u+v)^2\)，故被积函数 \(O((u+v)^{-1})\) 在二维区域 \([0,1]^2\) 上绝对可积。

**命题 1（精确展开与恒等式）。** 设 \(P(1,1)=0\)，则
$$
\boxed{
J(P):=\iint_{[0,1]^2}\frac{P(x,y)}{(1-xy)(-\log(xy))}\,dx\,dy
=A(P)\gamma-\sum_{a=0}^N c_{a,a}H_a-\sum_{m=1}^N \lambda_m(P)\log m,
}
$$
其中 \(H_0=0\)，
$$
A(P)=\sum_{a=0}^N c_{a,a},\qquad
\lambda_m(P)=\sum_{0\le a<m\le b\le N}\frac{c_{a,b}+c_{b,a}}{b-a},
$$
且恒成立结构恒等式 \(\sum_{m=1}^N\lambda_m(P)=-A(P)\)。

**证明。** 将 \(((1-xy)(-\log(xy)))^{-1}=\sum_{r\ge0}\int_0^\infty (xy)^{r+t}\,dt\) 截断至 \(0\le r\le R\) 并逐项积分：当 \(a=b\) 时 \(\sum_{r=0}^R(r+a+1)^{-1}=\log R+\gamma-H_a+o(1)\)；当 \(a\ne b\) 时
$$
\sum_{r=0}^R\int_0^\infty\frac{dt}{(r+a+1+t)(r+b+1+t)}
=\sum_{r=0}^R\frac{\log(r+b+1)-\log(r+a+1)}{b-a}
=\log R-\frac{\log(b!)-\log(a!)}{b-a}+o(1).
$$
因 \(P(1,1)=\sum c_{a,b}=0\)，发散项 \(\log R\) 精确抵消；再将 \(\frac{\log(b!)-\log(a!)}{b-a}=\frac{1}{b-a}\sum_{m=\min(a,b)+1}^{\max(a,b)}\log m\) 按 \(m\) 合并，并对 \(m=1,\ldots,N\) 求和即得 \(\sum_{m=1}^N\lambda_m(P)=\sum_{a\ne b}c_{a,b}=-A(P)\)。

**经典 Sondow 核并不自动无对数（对 16D 表述的更正）。** 取 Sondow 经典核 \(P(x,y)=x(1-x)y(1-y)\)（\(n=1,N=2\)），直接代入得 \(A(P)=2\)、\(\sum c_{a,a}H_a=5/2\)、\(\lambda_2(P)=-2\)，即
$$
\iint_{[0,1]^2}\frac{x(1-x)y(1-y)}{(1-xy)(-\log(xy))}\,dx\,dy
=2\gamma-\frac52+2\log2
$$
（[sondow17.py](sondow17.py) 已与 40 位二重数值积分核对至 \(10^{-35}\) 以下）。一般地，\(x^n(1-x)^ny^n(1-y)^n\) 含大量素数对数，并不自动给出纯整数线性型 \(A_n\gamma-B_n\)。

## 2　无对数子空间的精确维数、对角族与正性边界

由素数对数的 \(\mathbb Q\)-线性无关性，\(J(P)\) 无对数当且仅当
$$
\sum_{m=1}^N\lambda_m(P)v_p(m)=0\qquad(\forall \text{素数 }p\le N).
$$
在此子空间上，若 \(P\in\mathbb Z[x,y]\)，则 \(D_N J(P)\in\mathbb Z\gamma+\mathbb Z\)（\(D_N=\operatorname{lcm}(1,\ldots,N)\)，无额外阶乘分母）。

**定理 1（精确维数、对角退化与 Cauchy–Schwarz 下界）。**
1. 在 \(P(1,1)=0\) 确定的 \((N^2+2N)\) 维空间内，\(\pi(N)\) 个无对数方程线性无关，故无对数 Sondow 子空间维数恰为 \(N^2+2N-\pi(N)\)。事实上对每个素数 \(p\le N\)，取 \(P_p(x,y)=x^{p-1}y^p-1\)，有 \(P_p(1,1)=0\) 且 \(\lambda_m(P_p)=\mathbf1_{m=p}\)。
2. 任意纯对角多项式 \(P(x,y)=Q(xy)\)（满足 \(Q(1)=0\)）自动无对数，但同时 \(A(P)=Q(1)=0\)，彻底消去了 \(\gamma\)。例如 \(Q(z)=z^r(1-z)^s\)（\(s\ge2\) 为偶）给出 \(J(P)=1/\bigl(s\binom{r+s}s\bigr)\)，从而 \(D_{r+s}J(P)\to+\infty\)。同样地，非对角非负无对数例 \(P(x,y)=(1-x)^2(1-y)^2+3(x-y)^2\)（\(N=2\)）亦满足 \(A(P)=0,J(P)=1/2\)。
3. 对任意在 \([0,1]^2\) 上非负的 \(P(x,y)\ge0\)，由 \(1-xy\le1\) 及 \(\iint_{[0,1]^2}(-\log(xy))\,dx\,dy=2\)，Cauchy–Schwarz 立即给出
$$
\boxed{J(P)\ge\frac12\left(\iint_{[0,1]^2}\sqrt{P(x,y)}\,dx\,dy\right)^2.}
$$

**边界说明：** 若允许**实系数** \(c_{a,b}\in\mathbb R\) 归一化 \(A(P)=1\)，线性规划在 \(N=6\) 时可将 \(J(P)/A(P)\) 压至 \(8.4\times10^{-6}\)，但这只是用实权逼近目标 \(\gamma\)，不是整数多项式结果。对**非零整系数**非负无对数多项式 \(P\in\mathbb Z[x,y]\)，二维整数 Chebyshev 下界只给出 \(c N^{-O(1)}16^{-N}\)（仍低于 \(e^{-N}\)），故 \(D_N J(P)\) 能否在非负无对数整多项式锥上趋零仍是开放问题。

## 3　正 Binet 核高指标窗口的收紧与光滑数零约束分析

回到 [16A](binet16.md) 的正 Binet 核问题：设 \(c\in\mathbb Z^N\setminus\{0\}\) 满足 \(K(t^2)=\sum_{k=j_0}^N c_k/(t^2+k^2)\ge0\)（\(\forall t>0\)），其中 \(j_0=\min\{j:c_j\ne0\}=uN+O(1)\)。

**定理 2（收紧的无条件发散窗口 \(\delta_0=0.015\)）。** 利用实际约化次数 \(\deg P\le N-j_0\)（故 \(m\le(N-j_0)/2\)）并在区间 \([1,bN^2]\)（\(b>0\)）上截断积分（其上 \(z\ge1\Rightarrow U^2+zV^2\ge j_0^{-2}(U^2+j_0^2V^2)\)，仅损失多项式因子 \(j_0^2\le N^2\)），可得对任意固定 \(b>0\)，
$$
\log I(c)\ge -N\bigl(F_{\mathrm{red}}(u,b)+o(1)\bigr),
$$
其中
$$
F_{\mathrm{red}}(u,b)=2\pi\sqrt b+\int_u^1\log\frac{v^2+b}{v^2-u^2}\,dv
+(1-u)\operatorname{arccosh}\!\left(1+\frac{2u^2}{b}\right).
$$
这里对数积与和的渐近替换直接将 \(\sum_{k=j_0+1}^N\log(k^2-j_0^2)=\log\frac{(N-j_0)!(N+j_0)!}{(2j_0)!}\) 以 Stirling 公式处理，避开端点的对数奇点；在紧区间 \(u\in[0.008,0.015]\) 与分段显式有理常数 \(b_i\ge b_{\min}>0\) 上，Stirling 与单调函数 \(\log(v^2+b_i)\) 的梯形余项一致为 \(O(\log N/N)\)。[sondow17.py](sondow17.py) 将 \([0.008,0.015]\) 等分为 70 个宽 \(10^{-4}\) 的子区间，用 Arb 严格区间算术直接认证全体子区间上一致满足 \(\sup_{u\in[0.008,0.015]}\inf_{b>0}F_{\mathrm{red}}(u,b)\le0.99802<1\)（单点 \(F_{\mathrm{red}}(0.015)\approx0.99676\)，而在 \(0.016\) 处升至 \(1.02773>1\)），配合 16A 对 \(u\le0.008\) 的闭式界，将无条件发散窗口 \(L_N I(c)\to+\infty\) 从 16A 的 \(0.008\) 严格收紧至 **\(\delta_0=0.015\)**。

**定理 3（高指标光滑数零约束不产生指数级次数缩减）。** 若进一步施加无对数条件 \(\sum_{j=j_0}^N c_j\log j=0\)，则对每个素数 \(p>r:=N-j_0\)，区间 \([j_0,N]\) 长度不超过 \(r<p\)，故至多含一个 \(p\) 的倍数，于是所有含大于 \(r\) 素因子的下标 \(j\in[j_0,N]\) 必满足 \(c_j=0\)。然而对任意固定 \(u\in(0,1)\)：每个此类下标形如 \(kp\)（\(p>(1-u)N\)），故整数倍数 \(k\le\frac{1}{1-u}=O_u(1)\) 仅有有限个取值；对每个固定 \(k\)，满足 \(kp\in[uN,N]\) 的素数个数至多 \(\pi(N/k)=O(N/\log N)\)。求和得被约束强制消去的下标总数仅为 **\(O_u(N/\log N)=o(N)\)**，故无对数约束本身不造成主阶次数 \((1-u)N\) 的正比例缩减，也不改进前述指数下界（这不断言每个可行向量都取满全部剩余支撑）。因此 \(j_0\in(0.015N,N)\) 的全整向量正核问题仍真正开放。
