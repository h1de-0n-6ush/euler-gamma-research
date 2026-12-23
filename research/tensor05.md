# 05B　有限阶张量收缩的分母与不变性

接续 [05A](beta05.md)。固定 $N=2^{m+1}$。写 $A=A_{m,0},B=A_{m,1},L=B-A,R=A-\mu L,T=R+L$，$U=L-\log2$。取两个一阶数据
$$X=A-\mu\log2=R+\mu U,\qquad Y=B-(\mu+1)\log2=R+(\mu+1)U.$$
二者都趋于 $\gamma$。所有 $\log$ 为自然对数。本篇给出的是这个特定输入模型的限制，不是对算术张量几何的普遍否定。

## 1. 真实分母的精确主阶

对 $Z=R,L,T$ 都有
$$\boxed{\log \operatorname{den} Z=N+o(N).}$$

上界。写 $Z=\sum_{j=0}^{m+1} c_jh_j$。由 $D_jD_{m-j}\mid D_m^2$，$\mu$ 的分母整除 $D_m$，可取系数公分母 $D_m^3$，其对数为 $O(m^2)$。$h_j$ 的分母整除 $2\operatorname{lcm}(1,\ldots,N)$。由素数定理得上界。

下界。取 $N/\sqrt m<p\le N$，$p$ 为奇素数，记 $r=\lfloor N/p\rfloor$，$J=m+1$。删去整除 $D_m$ 的素数，则 $p^2>N$ 时
$$pZ\equiv S_r:=\sum_{k=0}^{\lfloor\log_2 r\rfloor}c_{J-k} H_{\lfloor r/2^k\rfloor}\pmod p.$$
因为 $\lfloor 2^{J-k}/p\rfloor=\lfloor r/2^k\rfloor$，且修正项分母是 2 的幂。必须证明右端作为有理数不为零。注意不能把有理非零直接当作模 $p$ 非零。

由 $v_2(H_s)=-\lfloor\log_2 s\rfloor$（调和和中最高 2 次幂分母唯一），取 $l=\lfloor\log_2 r\rfloor$，第 $k$ 项调和因子的赋值为 $-l+k$。这里权重下标按 05A 的 $j$ 排列，所以最高层系数 $w_m$ 含有很多 2，不能将其当作单位。改用普通实数下的大小判别如下。

写 $a_r=\sum_{h=0}^{m}w_{m-h} H_{\lfloor r/2^{h+1}\rfloor}$，$b_r=\sum_{h=0}^{m}w_{m-h}H_{\lfloor r/2^h\rfloor}$。对于 $1\le r\le\sqrt m$，$S_r$ 分别为 $(1+\mu)a_r-\mu b_r,\ b_r-a_r,\ \mu a_r+(1-\mu)b_r$。令 $\delta_s=H_s-H_{\lfloor s/2\rfloor}$，有 $1/2\le\delta_s\le1$ 对 $s\ge1$，$\delta_0=0$。而 $w_m>0$ 且
$$\frac{|w_{m-h}|}{w_m}=\prod_{i=0}^{h-1}\frac{1-4^{-(m-i)}}{4^{i+1}-1}\le\prod_{i=1}^h(4^i-1)^{-1}.$$
右端对 $h\ge1$ 的和不超过 $(1/3)/(1-1/15)=5/14<1/2$。因此 $b_r-a_r\ge w_m/7$，且 $|a_r|\le (19/14)w_m(1+\log r)$。因为 $\mu\ge m$，对充分大 $m$，$a_r-\mu(b_r-a_r)$ 和 $a_r-(\mu-1)(b_r-a_r)$ 均严格负，$b_r-a_r$ 严格正。这同时给出三种情形的非零性。

每个 $S_r$ 乘 $D_m^3r!$ 后为非零整数，其绝对值对数为 $O(m^2+\sqrt m\log m)$，用上式和 $w_m=\prod_{k=1}^m(1-4^{-k})^{-1}=O(1)$ 即可。对至多 $\sqrt m$ 个 $r$ 删去整除这些整数的素数，连同 $D_m$ 的损失，总对数权重 $O(m^{5/2})=o(N)$。其余素数均在 $Z$ 的最简分母中。素数定理给出下界。

因此清分母的线性形式满足
$$\log|\operatorname{den}(R)(\gamma-R)|=N+o(N).$$
这里没有采用可能错误的“形式公分母等于最简分母”的替换。

## 2. 只在该点要求输出有理，也能推出多项式恒等式

设整数系数多项式 $P_m(x,y)$ 的总次数为 $d\ge1$，$h=\log\max(2,\|P_m\|_1)$，其中范数为各系数绝对值之和。假定
$$h+d m^2=o(N).$$
这涵盖以 $1,X,Y$ 为输入，经整数线性组合、张量积、整数线性收缩产生的标量，前提是展开多项式满足上述界。允许系数随 $m$ 变化。

**命题。** 对充分大的 $m$，如果 $P_m(X,Y)$ 为有理数，则存在整数多项式 $p_m$ 使
$$P_m(x,y)=p_m\big((1+\mu)x-\mu y\big),\qquad p_m(z)=P_m(z,z).$$
特别地 $P_m(X,Y)=p_m(R)$，且 $p_m$ 的次数恰为 $d$。

证明。展开 $P_m(z+\mu t,z+(\mu+1)t)=\sum_i C_i(z)t^i$。因 $\log2$ 超越，$U=L-\log2$ 超越，故有理输出迫使 $C_i(R)=0$ 对全部 $i>0$ 成立。$D_m^d C_i$ 是整数多项式，系数绝对值对数至多 $h+O(dm^2)$（用二项式展开及 $\mu=O(m)$）。若它非零而有有理根 $R$，则由有理根定理，$\operatorname{den}R$ 整除其首项系数，与第 1 节矛盾。故这些多项式恒零。代回 $z=(1+\mu)x-\mu y,t=y-x$，结论成立。注意只知道在单点消去对数，通常不能直接断言整个多项式不变，首项系数与真实高度比较补上了这一步。

## 3. 张量幂的高度代价

设 $p_m(z)=c_d z^d+\cdots+c_0$。若 $R=a/b$ 既约，$p_m(R)$ 的形式分母为 $b^d$。对 $p\mid b$，若 $p\nmid c_d$ 则局部约分为零。其余素数引起的损失必须另外计入，不能只用 $\gcd(c_d,b)$。第 1 节保留下来的大素数对 $b$ 赋值为一，删去其中整除 $c_d$ 的素数仅损失至多 $h$ 的对数权重。因此
$$\log\operatorname{den}(p_m(R))=d(N+o(N)).$$

在较强限制 $h+d=o(m^2)$ 下，若假设 $\gamma=a_0/b_0$ 为固定有理数且 $p_m(\gamma)=0$，取其根的重数 $k$。Taylor 展开第一个非零系数绝对值至少 $b_0^{-d}$，所有系数绝对值之和至多 $\exp(h+O_\gamma(d))$。因 $|\gamma-R|=\exp(-(\log2+o(1))m^2)$，其余项相对首项为 $o(1)$，故
$$\log|p_m(R)|=k\log|\gamma-R|+O_\gamma(h+d),$$
$$\log|\operatorname{den}(p_m(R))p_m(R)|=d(N+o(N)).$$
给定候选有理根时，这说明该构造的实数小量远不足以抵消高度。它并未排除使用独立的模误差、其他位置、额外输入、除法、跨层混合或非标量网络。

## 4. 与两误差定理的精确关系

[Arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex) 的 “Planar spectral functionals and the two-error bound” 对共享指标目标 $Y_*$ 的分解 $Y_*=Z+G+L_*$ 要求 $Z$ 的条目在 $2^{-b}\mathbb Z$ 中、$G$ 在 $2^q\mathbb Z$ 中，并控制相对 Frobenius 误差及 $b/(b+q)$。05A 的 $v_2(R_m)=-1$ 并不意味着 $R_m\in2^{-1}\mathbb Z$。它的奇分母对数仍为 $N+o(N)$。直接清掉这些奇分母会放大当前标量误差。分配到网络的其他位置能否避开该损失，是不同的问题。本篇未构造满足全部假设且代价严格下降的共享指标网络。
