# 第37轮 · 共同矩核、阶乘降阶与固定参数

[English](en/gamma37.md) · **欧拉常数无理性未解决。** 沿用 [36A、36E](gamma36.md) 的定义与子式方向。

## 37A/E　矩格与行列式【已证】

记 $J(P)=e\iint_{[0,1]^2}P e^{-xy}=A(e\gamma+\delta)+Be+C$。三元组按下列展开选定，不假定常数线性无关。令 $u_i=i!\sum_{k=0}^i1/k!$，$E_i=i!-u_i/e$。分别积分 $x,y$ 的全导数，得到

$$
K_{ij}=J(x^iy^j)/e,\quad
(i+1)K_{ij}-K_{i+1,j+1}=E_j,\quad
(j+1)K_{ij}-K_{i+1,j+1}=E_i.
$$

故 $i<j,d=j-i$ 时三元组为 $(0,(i!-j!)/d,(u_j-u_i)/d)$，交换指标不变。因 $u_i=iu_{i-1}+1$，从 $u_d\equiv u_0\bmod d$ 归纳知第三项为整数。对角从 $(1,0,0)$ 出发，下一项为 $(i+1)$ 倍当前项减 $(0,i!,-u_i)$。故 $A=\sum_i i!c_{ii}$。

各变量次数均不超过 $m\ge1$ 的整系数核的像格恰为 $\mathbb Z\times L_m^{-1}\mathbb Z\times\mathbb Z$，$L_m=\operatorname{lcm}(1,\ldots,m)$。因为 $1,x,xy$ 给出标准整格，而 $x^j$ 第二坐标为 $1/j-(j-1)!$。由 Bézout 即得。仅乘 $m$ 不够，如 $m=3,P=x^2$。

取两行 $(bA,aA+bB,bC)$ 和固定第三行 $(B_N,0,-U_N)$。让前两核任意变化，行列式所生成的加法群为

$$
\frac b{L_m}\gcd(bU_N,aL_m B_N,bB_N)\mathbb Z.
$$

这是把格基两两代入再用双线性。该式未要求 $\gamma=a/b$，也不保证给定正核的本原高度。

## 37P　增长重数的构造【主控推导，待独立复审】

令 $Q_n=[x(1-x)y(1-y)]^n$。固定权 $(x-y)^2$ 只获得 $1/(4n)$ 的渐近相对因子（二维鞍点负 Hessian 为 $8I$，差的方差为 $1/(4n)$）。改取

$$
P_{n,h}=Q_n(xy)^{2h}(x-y)^{2h},\qquad n=64h,\quad h\ge1.
$$

支撑坐标在 $[n+2h,2n+4h]$，故每个非零指标差同时整除两个阶乘，三系数均整。令 $x=re^{it},y=re^{-it}$ 后取角平均只保留对角项。被积多项式符号为 $(-1)^h$，因 $(1-x)(1-y)=|1-x|^2$ 且 $(x-y)^2=-4r^2\sin^2t$。再取 $r=\sqrt s$ 并对 $e^{-s}ds$ 在正轴积分，得 $(-1)^h A>0$。

由 $1-z\le e^{-z}$，有 $Q_n\le16^{-n}\exp(-2n(x-y)^2)$。对 $u=(x-y)^2$ 最大化 $u^h e^{-2nu}$，结合 [33B](gamma33.md) 的 $J(Q_k)\asymp16^{-k}/k$，同单变量次数下

$$
0<\frac{J(P_{n,h})}{J(Q_{n+2h})}\ll n\left(\frac{256h}{2en}\right)^h=n(2/e)^h.
$$

新核再除自身内容只会更小。此处基准是未约分的整数形式。尚未比较双方本原余项或系数高度，也未消去 $e,\delta$。

## 37B　额外因子与精确二进律【已证】

令 $K_n=C_n/(n!)^3$，$\eta=L_{n+1}/L_n$，$F_n=(n+1)/\eta$。对每素数取 $V=\sum_{j\ge0}(-1)^jj!$。由 [33A、33D](gamma33.md) 和 [35E](gamma35.md)，下列量局部整

$$
a_i=q_i/i!,\quad b_i=L_ip_i/i!,\quad
e_i=(s_i-q_iV)/(i!)^2,\quad f=(U_n-B_nV)/(n!)^2,\quad \rho=L_nR_n.
$$

代入 $C_n=L_n(D_nU_n-B_nP_n+R_nS_n)$ 并消去 $V$ 得

$$
\frac{K_n}{F_n}=n!(\eta b_na_{n+1}-b_{n+1}a_n)f
+\eta(n+1)(\rho a_n-B_nb_n)e_{n+1}
+(B_nb_{n+1}-\eta\rho a_{n+1})e_n.
$$

故 $F_n\mid K_n$。在 2 处，$a_i$ 奇（求和中 $k=1$ 项为 $i^2(i+1)$，更高项含连续两整数），$i\ge2$ 时 $b_i$ 奇，因为 $p_i/i!-3H_i a_i$ 整且 $L_iH_i$ 奇。由 $s_n$ 的显式和，除以阶乘平方后的尾项为

$$
e_n=-\sum_{k=0}^n\binom nk\binom{n+k}k\sum_{t\ge0}(-1)^{n-k+t}(n-k+1)_t\equiv n\pmod2.
$$

因 $k>0$ 的权含中央二项式偶因子，$k=0$ 只需前两项。偶数 $n\ge2$ 时 $B_n$ 奇、$\rho$ 偶（$k=1$ 权偶，其余 $k\ge2$ 含阶乘偶因子），$\eta$ 奇，故商奇。奇数 $n\ge5$ 时 $B_n\equiv2\bmod4$，因为 $k=2,3$ 的贡献合计模 4 为 $2\binom{n+1}3\equiv0$。$\rho$ 中 $k\ge4$ 权被 4 整除，$k=2,3$ 的调和括号乘 $L_n$ 为偶，$k=0,1$ 各贡献 $2\bmod4$（$n,n-1$ 具有同一最高二次幂）。故 $\rho\equiv0\bmod4$，商为 $2\bmod4$。

$$
v_2(K_n)=\begin{cases}
0 & n=1\text{ or even } n\ge2,\\
3 & n=3,\\
v_2(n+1)+1-\mathbf1_{\{n+1=2^j\}} & n\ge5\text{ odd}.
\end{cases}
$$

小项 $K_1=-5,K_3=-13544$ 由定义计算。因此整除 $K_n$ 的因子不能包含完整的 $n!$（充分大时），但这只损失 $O(n)$ 对数，未排除其他素数补偿。

## 37C　消去强迫项后的非零性与分母【依赖上游渐近】

置 $Y_n=C_n/(L_nD_n)=-M_n+\varepsilon_n$，$y_n=D_n/(n!)^2$，只取分母非零的指标。

$$
\mathcal LX_n=X_{n+2}-2(n+2)X_{n+1}+(n+1)^2X_n,\quad
\mathcal TX_n=n(n+3)\mathcal LX_{n+1}-(n+1)(n+2)\mathcal LX_n.
$$

由 36A 的 $\mathcal LM_n=en/(n+2)$，$\tau_n=\mathcal TY_n=\mathcal T\varepsilon_n$。令 $\alpha_i=p_i/q_i-\gamma$，$r_n=R_n/B_n-\gamma$。所用输入为 [33B](gamma33.md)、[36A](gamma36.md) 及 [Hessami Pilehrood 等定理 1](https://arxiv.org/pdf/1010.1420) 的渐近

$$
D_n\sim c_D16^n(n!)^4,\quad I_n\sim c_I16^{-n}/n,\quad
q_n\sim c_q(2n)!n^{-1/4}e^{\sqrt{2n}},\quad
\alpha_n\sim2\pi e^{-\sqrt{8n}},\quad r_n\sim2\pi e^{-4\sqrt n}
$$

其中常数均正。$D_0=-2,D_1=7$，初值不能决定最终符号。首轮把 $\alpha_{n+1}/\alpha_n\to1$ 误用为差与原项等价。直接用 36E，两项都用同一 $B_n,r_n$，得到

$$
\varepsilon_n=\frac{B_n}{D_n}
[q_{n+1}(r_n-\alpha_{n+1})I_n-q_n(r_n-\alpha_n)I_{n+1}]
\sim-\frac{B_nq_{n+1}\alpha_{n+1}I_n}{D_n}.
$$

因为 $r_n=o(\alpha_{n+1})$，第二项与第一项之比为 $O(n^{-2})$。由 $B_n/n!=\sum_j\binom nj/j!$ 与 Pascal 公式，$B_{n+1}/B_n\le2(n+1)$。故 $\varepsilon_{n+1}/\varepsilon_n=O(1/n)$。$\mathcal T$ 展开后四项系数次数依次为 $4,4,3,2$，第一项系数为 $-(n+1)^3(n+2)$。于是

$$
\boxed{\tau_n\sim(n+1)^3(n+2)B_nq_{n+1}\alpha_{n+1}I_n/D_n>0.}
$$

用 $\sum n^j/(j!)^2\le e^{2\sqrt n}$ 作上界，下界取 $j=\lfloor\sqrt n\rfloor$（下降阶乘与 $n^j$ 之比有正常数下界），得 $\log(B_n/n!)=2\sqrt n+O(\log n)$。代入 Stirling 公式得

$$
\log \tau_n=-n\log n+(1-6\log2)n+(2-\sqrt2)\sqrt n+O(\log n).
$$

由 $L_n\mid n!$，令 $d_n=\operatorname{den}Y_n=|y_n|/\gcd(|y_n|,(n!/L_n)K_n)$。既约分子非零给出

$$
-\log\tau_n\le\log\operatorname{den}\tau_n\le
\log\operatorname{lcm}_{0\le j\le3} d_{n+j}\le8n\log n+O(n).
$$

若 $c_j$ 为四项权，则 $v_p(d_{n+j})-v_p(c_j)$ 的最大值为正且唯一时，恰为最终分母的 $p$ 阶。并列时须合并单位部分。尚未证明上界最优。此下界来自非零有理数，不能直接用于证明无理性。

## 37D/F/G　边界与审查记录

固定既约参数 $a/b$，令 $g=\gcd(D,P,S)$。由行与叉积正交，$D/g$ 整除 $(P/g)q_i-(S/g)p_i$（两行均成立）。故 $t=\gcd(D/g,(bP-aS)/g)$ 整除 $(bp_i-aq_i)S/g$。因 $b$ 与 $t$ 互素时 $S/g$ 在模 $t$ 下可逆，得到两连零。此条件对所有参数相同，尚未从 $\gamma=a/b$ 得到新增同余。

36C 的三次核重数仍开放。仅有尺度同阶允许整块映到同一点。隔离探索的 Binet 多项式缺少所需衰减下界或构造；二进外推 $(m+1)H_{2^m}-mH_{2^{m+1}}$ 属旧调和路线，分母含最高二次幂贡献（有偶系数时须扣除赋值），没有得到趋零的本原形式。上述消元不检验常数是否等于 $1/2,\sqrt2,\sqrt[3]2$。

Open Math OS 三阶段 12+5+5 份交付。验算运行 `python research/check37.py`。有限验算不替代证明。文献对照覆盖经典逼近，包括 [Gamma 商构造](https://www.sciencedirect.com/science/article/pii/S001935770980027X)，不主张优先权。
