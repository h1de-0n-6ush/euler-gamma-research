# 06C　局部张量轨道、整格指数和跨素数的代价

沿用 [06A](local06.md)。设 $r\in\mathbb Q^\times$，$v=(r,1)^t$，$F=\left(\begin{smallmatrix}1&B\\0&p\end{smallmatrix}\right)$，$\Delta=(p-1)r-B$。本地取 $B=B_p$。当 $r$ 是 $p$ 进单位时，$\Delta$ 也是单位。实端取 $B=(p-1)\gamma$，若 $r=\gamma$，则 $\Delta=0$。

## 1. 对角作用与独立作用差别很大

独立使用 $v,Fv$，所有长度 $d$ 的二进制字给出矩阵 $[v,Fv]^{\otimes d}$。在上述好素数处它是整幺模矩阵，在实端若 $r=\gamma$ 则秩为一。但让各腿独立变换比让同一个群元素作用在全部因子上更强，不能擅自替换。

对角作用取 $v_j=F^jv,\ 0\le j\le d$。用不带二项式因子的坐标
$$\nu_d(x,y)=(x^d,x^{d-1}y,\ldots,y^d)^t,\qquad M_d=[\nu_d(v_0),\ldots,\nu_d(v_d)].$$
这等于在对称不变张量的按字轨道求和基下取坐标。改变为带二项式系数的格会改变小素数的指数。Vandermonde 公式给出
$$\det M_d=\prod_{i<j}\det[v_i,v_j]=
\Delta^{\binom{d+1}{2}}p^{\binom{d+1}{3}}
\prod_{h=1}^d\left(\frac{p^h-1}{p-1}\right)^{d+1-h}.$$
因为 $\det[v_i,v_j]=p^i\Delta(1+\cdots+p^{j-i-1})$。好素数上整个轨道虽满秩，行列式的赋值为 $\binom{d+1}{3}$。

## 2. 精确 Smith 不变量

令 $c=B_p/(p-1)$，则 $F^jv=(r-c+cp^j,p^j)^t$。变换 $(x,y)\mapsto ((x-cy)/(r-c),y)$ 在 $\mathbb Z_p$ 上可逆，将各列的底向量变成 $(1,p^j)$。诱导的次数 $d$ 变换也整可逆。现在将幂基改用首一 Newton 基 $N_k(t)=\prod_{i=0}^{k-1}(t-p^i)$。第 $k$ 行在 $j<k$ 时为零，在 $j\ge k$ 时为 $p^{k(k-1)/2}$ 乘单位。提取各行公因子后留下整可逆的上三角矩阵，故
$$\boxed{s_k=p^{k(k-1)/2},\qquad k=0,\ldots,d.}$$
全部非负迭代列也不改变此格，因为同样的整除性覆盖 $j>d$。特别地不能从二维的一次横截直接推断对角高次轨道的整格没有损失。这只论所写的半群和格，不代表完整的 Galois 轨道。

## 3. 把各地数据强行换成同一个有理斜率的代价

令 $c_p=B_p/(p-1)\in p\mathbb Z_p$。若非零既约分数 $u=A/D$ 同时满足 $u-c_p\in p\mathbb Z_p$ 对一组有限素数 $S$，则 $\prod_{p\in S}p\mid A$。因此
$$h(u):=\log\max(|A|,D)\ge\sum_{p\in S}\log p.$$
当 $S$ 包含至 $X$ 的所有素数时，右端为 $X+o(X)$。纯张量 $(D,A)^{\otimes d}$ 的坐标最大值对数精确为 $d h(u)$。这排除了一个特定的低高度有理替换，未排除更一般的非纯张量和分布式构造。

## 4. 为什么仍未产生矛盾

[Adelic comparison for tensors and Hodge filtrations，原稿](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex) 的 “Adelic comparison theorem for tensors” 对数域上同一个非零张量施加各地估值规则。[Monodromy and algebraic relations among periods](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex) 的 “Period orbit bound” 使用相容系统。这里 $\Delta$ 的实值与各 $p$ 进值分别通过不同求和得到，未证是一个代数数的各处像。也未证 $F_p$ 是同一个全局比较对象的算术作用。因此无法将实端的秩一与有限端的满秩相减得到矛盾。即使只取 $d=1$ 而没有指数损失，该缺口也仍然存在。

## 4. 同型矩阵的反例

令 $Z_p$ 是 [06B 第 3 节](stokes06.md) 的核。令 $\mathcal S_v$ 在实端取正实轴 Laplace 积分，在 $p$ 端取指数生成系数的局部和。定义
$$F^*_{v,p}=\begin{pmatrix}1&(p-1)+\mathcal S_v(Z_p)\\0&p\end{pmatrix}.$$
同一列整数输入在实端给出右上角 $p-1$，在 $p$ 端给出 $p$。所以固定有理向量 $(1,1)^t$ 对每个实端矩阵均为特征向量，而在每个 $p$ 端的 $\Delta=-1$，轨道满秩，Smith 指数同第 2 节。这是一族由同一公式给出的反例。对每个 $p$，两处的输入相同；换素数时核也随之改变。原来 06A 的幂代换同样随 $p$ 改变。

它说明“同一有理系数列在实端可 Borel 求和、有限端有线性赋值增长、实端有同一条有理特征线、每个局部轨道全秩”这四点能同时成立。不能只看这些性质进行算术张量比较。反例核含有限代数分支，不满足原始幂代换整函数结构，也没有给出一个相容动机系统。它不反驳原手稿的定理。
