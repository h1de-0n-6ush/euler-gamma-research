# Aptekarev 逼近的三个任意指标与例外集

本笔记对应本地预稿第 6.1、7 节。使用 [Hessami Pilehrood 与 Hessami Pilehrood 的论文](https://arxiv.org/pdf/1010.0429) 中的递推、显式和与误差渐近。以下统一用自然对数。论证不需要对模素数零点作平均估计。

## 结论

令
$$q_n=\sum_{k=0}^n\binom nk^2(n+k)!,\quad
p_n=\sum_{k=0}^n\binom nk^2(n+k)!(H_{n+k}+2H_{n-k}-2H_k),\qquad
b_n=\operatorname{den}(p_n/q_n)>0.$$
对充分大 $n$ 及任意 $1\le a<b\le n/\log n$，
$$\boxed{\log(b_n b_{n+a}b_{n+b})\ \ge\ n-11 b\log n-o(n).} \tag{1}$$
余项对这些偏移一致。故对每个固定 $0<c<1/3$，
$$\#\{n\le X:\log b_n\le cn\}=O_c((\log(2X))^2). \tag{2}$$
这也给出 $|b_n\gamma-b_np_n/q_n|\le1$ 的同一数量级上界。最后一步依赖双边渐近，前两步只用算术和递推。它仍允许无限稀疏的成功子列。

## 1. 实数域中三个任意指标的行列式非零

写递推为
$$D_s y_{s+1}=U_s y_s-K_s y_{s-1}+W_s y_{s-2},$$
$$D_s=16s-15,\quad U_s=128s^3+40s^2-82s-45,$$
$$K_s=s^2(256s^3-240s^2+64s-7),\qquad W_s=s^2(s-1)^2(16s+1).$$
$q$ 是正解。比较相同 $k\le s-1$ 的项，权重比为 $(s/(s-k))^2(s+k)$。新末项与上一层末项之比为 $2s(2s-1)$。从而
$$1\le q_s/q_{s-1}\le 2s^3+4s^2.$$

对任一解 $y$ 定义 $t_s(y)=q_s y_{s+1}-q_{s+1}y_s$。消元得
$$t_s=\alpha_s t_{s-1}-\beta_s t_{s-2},\quad
\alpha_s=(K_s-W_s q_{s-2}/q_{s-1})/D_s,\quad
\beta_s=W_s q_s/(D_s q_{s-1}).$$
对充分大 $s$，$\alpha_s\ge 14s^4$，$0<\beta_s=O(s^7)$。于是 $\alpha_s-\beta_s/(s-1)^4\ge s^4$。取充分大的起点 $N$，令 $t_N=1,t_{N+1}=(N+1)^4$。归纳得 $t_s>0$ 且 $t_s/t_{s-1}\ge s^4$。此序列可由解 $y$ 实现，因为给定 $y_N$ 后可依次由两项 $t$ 解出 $y_{N+1},y_{N+2}$，再递推。

另取解 $z$，使 $t(z)$ 与 $t(y)$ 独立。两个二阶解的相邻行列式每步乘正数 $\beta_s$，故 $t_s(z)/t_s(y)$ 严格单调。设 $Y_s=y_s/q_s,Z_s=z_s/q_s$，则 $Y_s$ 严格增加，且
$$\frac{Z_{s+1}-Z_s}{Y_{s+1}-Y_s}=\frac{t_s(z)}{t_s(y)}.$$
任意 $i<j<k$（均在尾部），区间 $[i,j]$ 和 $[j,k]$ 的割线斜率分别是两组相邻斜率的正权平均，故严格不同。于是解 $q,y,z$ 在三个指标处的取值矩阵非奇异。特别地，从任意连续三项出发取出这三个位置的线性映射非奇异。这里不需要偏移固定，也没有用多项式首项代替变动指标下的非零性。

## 2. 大素数对分母的贡献

设 $A_s=q_s/s!$。有
$$A_s=\sum_{k=0}^s k!\binom sk^2\binom{s+k}k,\qquad p_s/s!-3H_sA_s\in\mathbb Z.$$
后式逐项成立。拆成 $H_{s+k}-H_s$、$2(H_{s-k}-H_s)$ 和 $-2H_k$ 后，前两组的分母由对应的升阶乘、降阶乘消去，第三组由 $k!$ 消去。$A_s\equiv A_{s\bmod\ell}\pmod\ell$ 对任意素数成立，可对上式逐个替换二项式因子，用 $k!$ 与差配对，并补零至同一上限。

取 $n/\sqrt{\log n}<\ell\le n$ 的素数。对 $s=n,n+a,n+b$ 有 $\ell^2>s$ 且 $1\le m=\lfloor s/\ell\rfloor\le 2\sqrt{\log n}$，故 $\ell(3H_s)\equiv 3H_m\not\equiv0\pmod\ell$。这里 $3m!H_m$ 为正整数且小于 $\ell$，因为其对数为 $O(\sqrt{\log n}\log\log n)=o(\log n)$。因此若 $\ell\nmid b_s$，必有 $\ell\mid A_s$。

删去整除 $(16n+17)\prod_{j=1}^b(n+j)$ 的素数，至多损失 $b\log n+O(b+\log n)$ 的对数权重。于是 $r=n\bmod\ell$ 满足 $r+b<\ell$。此时 $A_n,A_{n+1},A_{n+2}$ 模 $\ell$ 不全为零。证明如下。

若全零，则 $q_r,q_{r+1},q_{r+2}$ 也全零模 $\ell$。令 $s_0$ 是 $16s+1=0$ 的模 $\ell$ 代表。对充分大 $\ell$ 它位于 $[2,\ell-2]$。若 $r+1<s_0$，从 $s=r+1$ 逐项向左用 $W_s$ 推得 $q_0=0$，矛盾（$r=0$ 已矛盾）。若 $r\ge s_0$，从 $s=r+2$ 向右用 $D_s$ 推得 $q_{\ell-1}=0$，但其显式和模 $\ell$ 为 $(\ell-1)!$。若已含末项则直接矛盾。余下 $r=s_0-1$ 已由 $16n+17$ 排除。

## 3. 把同一批素数压入一个非零整数

设 $T_s$ 为从 $(y_{s-2},y_{s-1},y_s)^T$ 到下一状态的转移矩阵乘以 $D_s$，其三行为 $(0,D_s,0),(0,0,D_s),(W_s,-K_s,U_s)$。令
$$R_j=e_1^T T_{n+j+1}\cdots T_{n+2},\qquad R_0=e_1^T.$$
于是 $R_j$ 对初始三项求值得到 $(\prod_{s=n+2}^{n+j+1}D_s)y_{n+j}$。为统一写法末端允许多前进两步。第 1 节保证整数 $\Delta=\det(R_0,R_a,R_b)$（按行）非零。矩阵范数给出
$$\log|\Delta|\le (a+b)(5\log n+O(1))+O(1)\le 10b\log n+O(b).$$

若保留的素数不整除 $b_n b_{n+a} b_{n+b}$，第 2 节说明三个目标 $A$ 全零模 $\ell$。将初始向量取为 $(q_n,q_{n+1},q_{n+2})^T/n!$，各项为整数，且模 $\ell$ 非零向量，因为 $n+1,n+2$ 是单位。三个输出均为零，因为 $q_{n+j}/n!=A_{n+j}(n+j)!/n!$。全程没有在模 $\ell$ 下除以 $D_s$。故 $\ell\mid\Delta$。

因此保留的不同素数之积整除 $|\Delta| b_n b_{n+a} b_{n+b}$。素数定理给出初始权重 $n-o(n)$，扣除第 2 节的损失及行列式上界得到 (1)。

## 4. 计数与意义

固定 $\kappa=(1-3c)/44$，在 $[Y,2Y]$ 按长度 $\lfloor\kappa Y/\log(2Y)\rfloor$ 分段。若一段有三个例外，取首个为 $n$，末个为 $n+b$，则 (1) 给出至少 $(1-11\kappa-o(1))n$，而阈值给出至多 $3cn+o(n)$，矛盾。每段至多两个，每个倍增区间 $O_c(\log Y)$ 个，求和得 (2)。

原文渐近 $|p_n/q_n-\gamma|=2\pi e^{-2\sqrt{2n}}(1+O(n^{-1/2}))$ 表明线性形式绝对值至多 1 时 $\log b_n\le2\sqrt{2n}+O(1)$，故也满足 (2) 的界。若一个递增子列使最简线性形式趋于零，则必有 $\log n_j\gg\sqrt j$。此结论只限制这套逼近的成功指标，不给出 γ 的有理性或无理性。
