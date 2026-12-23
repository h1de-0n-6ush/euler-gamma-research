# 08B　固定 Newton 插值的分母临界值

以下是本轮的独立推导。讨论的高度是前缀样本的最小公分母的自然对数，不是单项 Weil 高度。

设 $f(k)\in\mathbb Q$，$d_n=\Delta^nf(0)$，$P_N(z)=\sum_{n=0}^N d_n\binom zn$。令 $D_N$ 为 $f(0),\dots,f(N)$ 的最小正公分母。二项反演为整系数双向变换，因此 $D_N$ 也是 $d_0,\dots,d_N$ 的最小正公分母。

## 一、下界和唯一性

固定 $a>0$ 和每个素数处的 $\beta_p>0$。要求
$$\liminf_n -\frac{\log |d_n|}{n}\ge a,\qquad
\liminf_n\frac{v_p(d_n)}n\ge\beta_p.$$
零项两边均按正无穷解释。记 $B=\sum_p\beta_p\log p$。若 $d_n$ 无限多次非零，则
$$\liminf_{n\to\infty,\ d_n\ne0}\frac{\log D_n}{n}\ge a+B.$$
事实上对于每个固定有限素数集 $S$，非零整数 $D_n d_n$ 的绝对值至少为 $\prod_{p\in S}p^{v_p(d_n)}$。取极限后放大 $S$ 即可，不必交换无限和与极限。

故 $\limsup\log D_n/n<a+B$ 强制 Newton 级数为多项式，各处同一有理多项式的导数当然一致。若 $\sum_p\beta_p\log p$ 发散，则任何至多指数增长的公分母都强制此结论。特别地若每处在整个闭单位盘上由一条限制幂级数表示，则 $v_p(d_n)\ge v_p(n!)-O_p(1)$。因 $\Delta^nx^k|_0=n!\,{k\brace n}$ 且第二类 Stirling 数为整数，此估计可逐项得到。

## 二、等号时可任意指定所有导数

当 $B<\infty$ 时，对任何 $\alpha\in\mathbb R$ 与任意一族 $s_p\in\mathbb Z_p$，存在一条固定的有理样本序列，满足上述速率和
$$\limsup_n\frac{\log D_n}{n}\le a+B,\qquad
P_N'(0)\longrightarrow
\begin{cases}\alpha&\text{实处},\\s_p&\text{每个有限处}.\end{cases}$$
这里是同一个 Newton 级数。它在复平面整，在每个 $\mathbb Z_p$ 上局部解析。

**构造。** 记 $p_j$ 为第 $j$ 个素数，$c=a+B$。取 $Q_n$ 为不超过 $e^{cn}$ 的最大连续初始素数乘积，允许空积。于是 $Q_n\mid Q_{n+1}$，$v_p(Q_n)\le1$，且 $\log Q_n=cn-o(n)$。最后一点只需相邻乘积的对数差为 $o(n)$。由 Bertrand 不等式 $p_{j+1}<2p_j$ 得 $\log p_{j+1}=O(j)$，而 $\log\prod_{i\le j}p_i\ge\log(j!)$。

令 $L_n=\prod_p p^{\lfloor n\beta_p\rfloor}$。它是有限乘积且 $\log L_n\le Bn$。按中国剩余定理取
$$u_n\equiv Q_n s_p\bmod p^{\lfloor n\beta_p\rfloor}\quad(p\mid L_n),\qquad
|u_n-Q_n\alpha|\le L_n/2.$$
若等距取较小者。置 $q_0=0$，对 $n\ge1$ 置 $q_n=u_n/Q_n$，并定义
$$d_0=0,\quad d_n=(-1)^{n-1}n(q_n-q_{n-1}),\quad f(k)=\sum_{n=0}^k d_n\binom kn.$$
于是 $D_n\mid Q_n$，$|q_n-\alpha|\le e^{-an+o(n)}$，$v_p(q_n-s_p)\ge\lfloor n\beta_p\rfloor-1$。两项相减立即给出所需 $d_n$ 速率。由 $\left.\frac{d}{dz}\binom zn\right|_{z=0}=(-1)^{n-1}/n$（即对整个二项多项式求导），$P_N'(0)=q_N$。

**解析验证。** 对 $|z|\le T$，$\left|\binom zn\right|\le\prod_{j=1}^n(1+T/j)$ 至多多项式增长。在每个盘 $z=b+p^h w$，$b\in\mathbb Z_p$，$|w|_p\le1$，分子 $\prod_{i<n}(b-i+p^hw)$ 的系数赋值至少为 $\sum_{j=1}^h\lfloor n/p^j\rfloor$，逐层数同余类即可。除以 $n!$ 后损失至多 $n/(p^h(p-1))$，选 $h$ 使此数小于 $n\beta_p/2$ 即得系数范数收敛，可逐项求导。

取 $\alpha=0$，全部 $s_p=1$，得到实导数为零而所有有限处导数为一的固定例子。它不可能是多项式，故公分母增长上极限恰为 $a+B$。这证明严格不等式在给定速率这一层意义下不能减弱成非严格不等式。可取 $\beta_{p_j}=2^{-j}/\log p_j$ 使 $B=1$。也可指定 $\alpha=\gamma$ 和各处的 $B_p/(p-1)$，但这只是预先编码已给定的数，无从证明其算术性质。

## 三、更短的反例与张量

不限制分母时，在上式直接取 $q_n=1/(1+(n!)^2)$，$n\ge1$。则实极限为零，各有限处极限为一，且 $v_p(d_n)\ge 2v_p((n-1)!)+v_p(n)$ 对每个固定 $p$ 在 $n\ge p+1$ 时成立，此时相邻两项分母都是单位。不能扩展到全部小下标，例如 $v_5(d_2)=-1$。以上范围已按平台复核修正，估计扣除 $v_p(n!)$ 仍趋于无穷，所以每处甚至在整个闭单位盘解析。这里 $q_1=1/2$，$q_2=1/5$，$d_2=3/5$。

将插值嵌入 $U(z)=I+P(z)E_{12}$，行列式恒一，逆为 $I-P(z)E_{12}$。复端 $U'(0)=0$ 与有限端 $U'(0)=E_{12}$ 在任意张量运算下仍各自满足链式法则。这给出了仅靠张量运算相容和有理样本不足的具体模型。没有把此模型实现成几何比较系统，因而它不反驳几何周期定理。



