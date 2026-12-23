# 11D　固定几何实现的两项限制

## 1　短表的素数支持依然无界

把 [11B](short11.md) 的 $Z_N$ 写成 $\sum_\ell e_{\ell,N}\log\ell$。下证对充分大 $N$，区间 $[0.69N,0.70N]$ 中**每个素数** $\ell$ 都有 $|e_{\ell,N}|\ge \exp(0.04N)$。这是实绝对值下的系数估计，不是线性型本身的下界。

先对这个区间的任意整数 $j$ 估计 $b_{3j}$。令 $i=j-1$，$z=e^{2\pi i/3}$，$r=(1-z)^{-1}=e^{i\pi/6}/\sqrt3$。由 11B，
$$j b_{3j}=2(-1)^{i+1}\binom Ni
\Re\left(r^{N+1}\sum_{h=0}^{N-i}
\frac{\binom{N-h}i}{\binom Ni}r^{-h}\right).$$
记 $x=i/N$。括号内的和一致等于
$$\frac1{1-(1-x)/r}+o(1)=\frac1{x+(1-x)z}+o(1).$$
理由是固定 $h$ 的二项式比为 $\prod_{k<h}(1-i/(N-k))=(1-x)^h+O_h(1/N)$，而模长由 $((1-x)\sqrt3)^h$ 控制。充分大时 $0.68\le x\le0.70$，故可用一个收敛的几何级数控制全部尾项。

在这个闭区间，$x+(1-x)z$ 的辐角严格介于 $0$ 与 $\pi/6$ 之间（左端 $x>2/3$）。与 $(N+1)\pi/6$ 相减后，余弦的绝对值有与 $N$ 无关的正下界，因为只需考虑模 12 的有限种情况。于是
$$|j b_{3j}|\gg\binom Ni3^{-(N+1)/2}.$$
由 Stirling 公式，$\log\binom Ni=N[-x\log x-(1-x)\log(1-x)]+O(\log N)$。区间内括号至少为 $0.6108$，而 $\log\sqrt3<0.5494$。另一方面 $|jb_{2j}|\le\sum_{k=i}^{\infty}\binom ki/2^{k+1}=1$。取整误差指数衰减，故 $|(a_{2j}+a_{3j})/D|$ 至少为 $\exp(0.05N)$，对充分大 $N$ 成立。

若 $j=\ell$ 为素数，则 $2\ell>N+1$ 且 $\ell>3$，没有其他 $j$ 能贡献 $\log\ell$。因此 $e_{\ell,N}=-(a_{2\ell}+a_{3\ell})/A$，由 $A/D\to-2\log18$ 得所述界。

由素数定理，此区间贡献的不同素因子数为 $(0.01+o(1))N/\log N$。因此没有固定有限组代数数，其对数的代数系数线性张成空间包含所有充分大的实端 $Z_N$。证明时避开固定代数数的所有非单位素数，若存在关系，用 [Baker 线性无关定理](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/LIL.pdf) 把有理对数关系的赋值映射延拓到代数系数；在 $\ell$ 上方取赋值便矛盾。该论证也可以允许固定的 $i\pi$ 分支。选择无穷多个逐次翻倍的 $N$，新素数在此前各表中不出现，给出一列代数系数线性无关的有限值。

这个结论排除把**整列截断值**装入同一个有限维普通对数空间。它没有排除极限单独落在这种空间，也没有排除固定曲线上的变化路径、不同的重求和或更大的几何类别。

## 2　权重导数的 Hodge–Tate 障碍

令 $\chi_p$ 为局部圆分特征，$B$ 是非零幂零矩阵。用圆分特征的无穷小变化表示权重导数时，得到
$$J(g)=\exp(\log_p\chi_p(g)\,B).$$
例如 $B^2=0$ 时即为 $I+\log_p\chi_p(g)B$。这是 11A 中连续权重参数的一种自然表示。并未断言它等于 Euler 指数动机的实际实现。

由于作用通过圆分商分解，取足够靠近一的生成元，Sen 算子为 $\log J(g)/\log_p\chi_p(g)=B$，采用相反权重约定只差符号。由 [Sen 判据及标准例子](https://www.math.u-bordeaux.fr/~dbenoua/Documents/p-adic-Hodge-final.pdf#page=75)，Hodge–Tate 表示的 Sen 算子必须半单且特征值为整数。故 $J$ 不是 Hodge–Tate，在任何有限扩域上仍然如此，作 Tate 扭转也不能消去非零幂零部分。这个障碍同样适用于二进素数。

更一般地，对 Hodge–Tate 基表示 $V$ 与若干这类权重表示及其对偶作张量积，记总生成元为 $B_{\rm tot}$（对偶取负转置）。Sen 算子是基表示的半单部分加上 $1\otimes B_{\rm tot}$，两者交换。按 Sen 理论对子商的函子性，在延拓到 $\mathbb C_p$ 后，每个稳定子空间也稳定于该算子的 Jordan 分解两部分，因为两部分都是算子的多项式。若子商为 Hodge–Tate，则诱导的幂零部分为零。因此总权重方向在此类子商上消失。用到的几何背景是[代数簇的 de Rham 比较](https://arxiv.org/abs/1102.1294)及 de Rham 表示的子商封闭性。这排除了直接把这个权重表示放入[普通周期轨道预印本](https://github.com/openai/math/tree/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026)要求的几何实现中。

**独立张量作用的例外。** 取 $B=E_{12}$，在 $J\otimes J^\vee=\operatorname{End}(J)$ 上，总生成元是 $[B,-]$。子空间 $U=\langle I,B\rangle$ 是平凡表示。但仅在左因子乘 $I+c_p B$，就有 $I\mapsto I+c_pB$，$B\mapsto B$，斜率仍留在矩阵里。因此不能断言所有张量操作都丢掉了 $c_p$。难处是该左乘算子的系数已使用 $c_p$，没有独立构造出共同的代数比较映射。在这套固定有理基下若要求所有 $c_p$ 均为同一代数数的局部像，则 $c_p\in p\mathbb Z_p$ 对几乎所有 $p$ 强制该数为零，又与 $c_2\equiv 2\bmod4$ 矛盾。要求所有地方的周期本身相同远强于目标中的有理关系传播。
