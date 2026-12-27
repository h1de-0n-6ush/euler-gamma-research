# 第 36 轮 · 同步逼近、例外指标与算术刚性

[English](en/gamma36.md) · **未证明欧拉常数无理。** 下列结论限于指定核与预定除子。

## 36A　正积分与全阶抵消【已证】

令 $H_0=T_0=0$，$H_j$ 为调和数，$T_j=\sum_{i=0}^{j-1}(-1)^ii!$，$\delta=\int_0^\infty e^{-t}/(1+t)\,dt$。定义

$$
(B_n,U_n,R_n)=\sum_{k=0}^n k!\binom nk^2(1,T_{n-k},2H_{n-k}-H_k),\qquad
M_n=B_n(e\gamma+\delta)-eR_n-U_n.
$$

[Hessami Pilehrood 两位作者的论文](https://arxiv.org/pdf/1010.1420)定理 1、2 已处理这对逼近及其共同递推。这里给出初等积分证明，不主张优先权。记 $\mathcal LX_n=X_{n+2}-2(n+2)X_{n+1}+(n+1)^2X_n$。沿用 [33B](gamma33.md) 的 $\mathcal LB=\mathcal LU=0$。

$$
F(n,t)=\frac{(n!)^2}{\Gamma(t+1)\Gamma(n-t+1)^2},\qquad
G(n,t)=\frac{F(n+2,t)}{(n+2)^2}t[t^2-(2n+3)t+n(n+2)].
$$

由 Gamma 递推展开得 $\mathcal LF(n,t)=G(n,t+1)-G(n,t)$。对 $t$ 求导后在整数 $0,\ldots,n+2$ 求和。超出各行末端处有双零点，故左边为 $\mathcal L(R-\gamma B)_n$，右边为 $-G_t(n,0)=-n/(n+2)$。所以 $\mathcal LM_n=en/(n+2)$。

令 $I_{a,b}=\int_{[0,1]^2}e^{-xy}(1-x)^a(1-y)^b\,dx\,dy$，$J_n=I_{n,n}$。对 $x$ 分部积分，$a\ge1$ 时

$$
I_{a,b+1}=I_{a,b}-1/(b+1)+aI_{a-1,b}.
$$

两次应用并利用对称性，代入 $I_{n-1,n}=J_n+1/n-nJ_{n-1}$，得 $J_{n+1}=(2n+2)J_n-n^2J_{n-1}+(n-1)/(n+1)$，$n\ge1$。又 $J_0=\int_0^1(1-e^{-x})dx/x=\gamma+\delta/e$（分拆 $\Gamma'(1)$ 并分部积分），由 $\int_0^1(1-e^{-y})dy=e^{-1}$ 得  $I_{0,1}=J_0-e^{-1}$，故 $J_1=2J_0-1-e^{-1}$。这与 $M_0/e,M_1/e$ 一致。

展开指数并逐项作 Beta 积分（一致绝对收敛），得到

$$
\boxed{M_n=eJ_n=\frac e{(n+1)^2}\sum_{j\ge0}\frac{(-1)^j j!}{(n+2)_j^2}>0}.
$$

升阶乘记为 $(x)_j$。相邻绝对项比为 $(j+1)/(n+2+j)^2<1$，截到 $j=h$ 的括号内误差不超过 $(h+1)!/(n+2)_{h+1}^2$。故 $M_n\sim e/n^2$，可展开到任意固定阶。$M_n/B_n$ 除以 $e^{-4\sqrt n}$ 后比任意负幂都小，因为 $B_n\ge n!$。

## 36E　同步整数的真实尺度【已证】

沿用 [33A–D](gamma33.md) 的整数行 $(p_i,q_i,s_i)$。取相邻 $n,n+1$ 行按 $pq,ps,qs$ 列序的子式 $D,P,S$，$L_n=\operatorname{lcm}(1,\ldots,n)$，$L_0=1$。

$$
C_n=L_n(DU_n-B_nP+R_nS),\qquad (n!)^3\mid C_n.
$$

证明。固定素数 $\ell$，令 $V=\sum_{j\ge0}(-1)^jj!\in\mathbb Z_\ell$。由 $k!\binom nk^2(n-k)!=n!\binom nk$ 有 $n!\mid U_n-B_nV$。由 33A、33D 有 $(i!)^2\mid s_i-q_iV$，$i!\mid q_i,L_ip_i$，$(n!)^2\mid D$。又 $L_{n+1}/L_n\mid n+1$，故 $n!\mid L_np_{n+1}$。展开得 $(n!)^3\mid L_n(P-DV),S$。结合 $L_nR_n\in\mathbb Z$ 即证。

令 $A=e\gamma+\delta$，$I_i=Aq_i-ep_i-s_i=O(16^{-i})$。由 33B 有 $D\sim c16^n(n!)^4$，$c=4/(\pi e^{3/4})$。展开得

$$
\frac{C_n}{L_nD}=-M_n+
\frac{(R_nq_{n+1}-B_np_{n+1})I_n-(R_nq_n-B_np_n)I_{n+1}}D.
$$

因 $B_n\le n!e^{2\sqrt n}$，$|R_n|\le3H_nB_n$，$|p_i|+|q_i|\le(i!)^2e^{O(i)}$，分式为 $e^{O(n)}/n!$ 量级的上界。因此

$$
\boxed{\frac{C_n}{(n!)^3}\sim-\frac{4e^{1/4}}{\pi}\frac{L_n16^n n!}{n^2}}.
$$

故最终严格为负。由素数定理和 Stirling 公式，绝对值对数为 $n\log n+n\log16+o(n)$。这没有排除额外整除。

具体地，设 $Y_n=C_n/(L_nD_n)$，则 $n(n+3)\mathcal LY_{n+1}-(n+1)(n+2)\mathcal LY_n$ 中两项强迫系数均为 $-en(n+1)$，完全抵消。代价是涉及四个不同的 $L_iD_i$。取其绝对值的乘积清分母，代价的对数为 $16n\log n+O(n)$。尚不能据此估计最小公分母或断言组合非零。

## 36B　唯一指标与临界窗口【已证】

取既约 $a/b=R_n/B_n$，$b>0$，$x=(bP-aS)/(bD)$，$u_N=U_N/B_N$。36E 给出

$$
x-u_n=-C_n/(L_nDB_n)\sim e/(n^2B_n).
$$

由 [35E](gamma35.md)，$w_N=u_{N+1}-u_N=(N!)^2/(B_NB_{N+1})$ 正且递减。故 $(x-u_n)/w_n\sim eB_{n+1}/(n^2(n!)^2)\to0$。开区间 $(u_N-w_N/2,u_N+w_N/2)$ 两两不交，最终只有 $N=n$ 入选。对任意固定 $K>0$，更窄的条件

$$
|x-u_N|\le K(n!)^3/(b|D|B_N).
$$

右端除以 $w_N$ 至多为 $O_K((N+1)e^{2\sqrt{N+1}}/(16^n n!N!))$，一致趋零。但在 $N=n$，实际距离与右端之比渐近 $ecb16^n n!/(Kn^2)\to\infty$。故最终所有指标均失败。有限范围可以用 $u_N$ 二分查找，只验插入点及前驱的普通窗口；此算法不要求判断 $x=\delta$。

## 36C/D/F　适用范围

**均值与条件传递。** 对 $c_i=\gcd(B_i,U_i)$，[35B+](gamma35.md) 的小素数逐素界和大素数分块给出

$$
\sum_{X\le i<2X}\log c_i\ll\pi(Y)X\log^2 X+X^2Y^{-1/3}
\ll X^{7/4}(\log X)^{1/4}
$$

其中 $Y=(X/\log X)^{3/4}$，用 $\pi(Y)\ll Y/\log Y$。超过 $\epsilon X\log X$ 的指标仅 $O_\epsilon((X/\log X)^{3/4})$ 个。因此 $T\le n<2T$ 上任意部分映射 $N(n)\asymp T^{4/3}$，若最大重数为 $m_T$，覆盖有界个二进区间即得坏原像数 $O_\epsilon(m_T T/(\log T)^{3/4})$。有界重数足以相对全部行得零密度；若仅以稀疏候选为分母，还须控制候选数。仅同阶可把整块压到同一点。三次核的重数未证。

**大素数。** 固定既约 $a/b$，$\ell>n+1$ 且 $\ell\nmid b(16n+17)$。由 [30D](gamma30.md) 三行行列式绝对值 $((n+1)!n!)^2(16n+17)$，三列在模 $\ell^j$ 下构成基。前两行投影后的 $q,s$ 两列至少在目标两子式消失时可逆，因 $bp-aq$ 与它们的两个子式为 $bD,bP-aS$，三列整体可逆，故必有剩下的 $S$ 为单位。于是

$$
\ell^j\mid\gcd(bD,bP-aS)\iff bp_i-aq_i\equiv0\bmod\ell^j\quad(i=n,n+1).
$$

第三行不能同时为零。此论证不覆盖阶乘中的素数，也不控制全部大素数的总权重。独立探索再次遇到调和分母障碍。对整数 $c_j$ 和素数 $m/2<\ell\le m$，$\ell\sum_{j=0}^m c_jH_j\equiv\sum_{j=\ell}^m c_j\bmod\ell$，因只有 $1/\ell$ 贡献。尚无同时满足尾和消元及小误差的新族。

## 审查与下一步

Open Math OS 首批七组交付，复审 A/C/D 交付，E 供应商超时，独立补审覆盖三重整除和余项。补审附加提示部分乱码，按实际论证复核。固定参数投影密度一和最简公因子仍开放。变参数构造未使用固定有理性假设，不能区分 $1/2,\sqrt2,\sqrt[3]2$ 等替代假设。下一步应检验消强迫组合的实际分母，尤其是不同 $D$ 之间的约分。

从仓库根目录运行 `python research/check36.py`。有限回归不替代证明。 在所验区间 $2\le n\le48$ 内，$N=n$ 在 $n=2,3$ 时未进入普通窗口，在其余指标进入。
