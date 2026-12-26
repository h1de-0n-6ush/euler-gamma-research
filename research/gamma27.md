> 中文 | [English](en/gamma27.md)

# Round 27 — Global Arithmetic Structures & Cross-Theoretical Synthesis

**未证明 $\gamma$ 无理或超越。** 优先级 A/B/C/D/R 为 25/20/20/25/10，非计费比例。主结果是 B–C 共用的有理多项式及比较失效的精确位置。A 用到 [21A](gamma21.md)、[24B](gamma24.md)、[26B](gamma26.md)，B–C 和两条隔离路线独立。

## 27B–C　同一个单位乘积的两个极限【已证，已知公式的应用】

对奇素数 $p$，$N=p^h$，定义
$$
T_N(X)=\prod_{1\le a<N,\ p\nmid a}(1+X/a)\in\mathbb Q[X].
$$
对固定有理 $x>-1$ 且 $x\in p\mathbb Z_p$，这是可合法使用乘积公式的共同对象。每个有限 $N$ 有 $|T_N(x)|_\infty\prod_\ell |T_N(x)|_\ell=1$。

**实端。** 从全乘积除去 $p$ 的倍数得
$$
T_N(x)=\frac{\Gamma(N+x)\Gamma(N/p)\Gamma(1+x/p)}
{\Gamma(N)\Gamma(N/p+x/p)\Gamma(1+x)}.
$$
故 $N^{-(1-1/p)x}T_N(x)\to p^{x/p}\Gamma(1+x/p)/\Gamma(1+x)$。在零点直接求导，$T_N'(0)=H_{N-1}-H_{N/p-1}/p$，减去 $(1-1/p)\log N$ 后趋向 $(1-1/p)\gamma+(\log p)/p$。

**有限处。** 用 Morita 约定 $\Gamma_p(n)=(-1)^n\prod_{1\le a<n,p\nmid a}a$，$\Gamma_p(0)=1$。对正整数 $x\in p\mathbb Z$ 约分，再由连续性推广，得
$$
T_N(x)=\frac{\Gamma_p(N+x)}{\Gamma_p(N)\Gamma_p(x)},\qquad
\lim_{h\to\infty}\frac{T_N(x)-1}{N}=\psi_p(x)-\psi_p(0)
$$
其中 $\psi_p=\Gamma_p'/\Gamma_p$，由局部解析性在 $N=0$ 展开。特别 $T_N'(0)\to0$ 于 $\mathbb Q_p$（配对 $a,N-a$ 即知属于 $N\mathbb Z_p$）。正整数 $x=pk$ 时（把有限乘积的上标范围扩至任意正的 $p$ 倍数）$T_N(x)=T_x(N)$，右侧只含固定多个因子，斜率就是 $\sum_{a<x,p\nmid a}1/a$。

**失效机制。** 将 $\Gamma_p(z)$ 在 $p\mathbb Z_p$ 上乘 $\exp_p(cz)$，$c\in\mathbb Z_p$，上述全部比值不变，$\psi_p(0)$ 却移动 $c$。故仅凭这些比值不能恢复局部绝对常数。这不是对 Morita 原插值归一化的反例。另有 $T_N(p)=\prod_{a=1}^{p-1}(1+N/a)$，实端趋于无穷而 $p$ 端趋于 1，其他素数的乘积趋于零，不能丢弃。尚未找到跨地方同一归一化的高度界。

## 27B–C 续研　相邻层消去与任意深度的分母障碍【项目内证明】

**两层有理逼近。** 用上文 $S_N=T_N'(0)$，固定奇素数 $p$，$h\ge1,\ N=p^h$，设 $b=h+1/(p-1)$。令
$$
R_{h,1}=\frac p{p-1}\big((1+b)S_N-bS_{pN}\big).
$$
这是纯有理数，权重不使用目标值。由 $H_{N-1}=\log N+\gamma-1/(2N)-1/(12N^2)+O(N^{-4})$，$S_N$ 的 $1/N$ 项抵消，其常数和对数部分为 $(1-1/p)(\gamma+b\log p)$。因此
$$
R_{h,1}-\gamma=\frac p{12N^2}\big(1+b(1-p^{-2})\big)+O_p(hN^{-4}),\quad
v_p(R_{h,1})\ge h+1 .
$$
赋值界由配对得到。实端收敛于 $\gamma$，有限处沿此固定 $p$ 收敛于 0。对任何固定非零有理 $r$，最终 $v_p(R_{h,1}-r)=v_p(r)$，所以第二个极限不能视为对同一个 $r$ 的高精度局部逼近。

**两层最简分母。** 写 $M=pN$。分母至多为固定常数乘 $\operatorname{lcm}(1,\ldots,M)$。固定 $0<\epsilon<1$，对 $\epsilon M<\ell<M$ 的素数，令 $K=\lfloor(M-1)/\ell\rfloor,\ J=\lfloor K/p\rfloor$，$U(k)=\sum_{1\le j\le k,p\nmid j}1/j$。充分大时 $\ell^2>M$，只有 $\ell$ 的倍数对下式有贡献：
$$
\ell R_{h,1}\equiv\frac p{p-1}\big[U(J)+b(U(J)-U(K))\big]\pmod\ell.
$$
$K$ 取有限多个值且 $U(K)>U(J)$（$J=0$ 时取 1，否则区间含相邻整数）。括号为非恒定的一次式，清固定分母后最终非零且大小 $O_{\epsilon,p}(h)<\ell$。故这些素数均在最简分母中。由素数定理再令 $\epsilon\downarrow0$，得 $\log\operatorname{den}R_{h,1}\sim M$。这是对调和数分母常用大素数方法的应用，参见 [Wu–Chen 相关研究](https://www.sciencedirect.com/science/article/pii/S1631073X18300207)。

**提高深度是否有用？** 对任意 $d\ge1$，甚至允许 $d=d(h)$ 无界，令 $u=p^{-2}$ 并取
$$
L(z)=\prod_{i=1}^{d-1}\frac{z-u^i}{1-u^i},\quad c=b+L'(1),\qquad
W(z)=L(z)(1+c(1-z))=\sum_{j=0}^d w_jz^j,\qquad
R_{h,d}=\frac p{p-1}\sum_{j=0}^d w_j S_{Np^j}.
$$
这组权重由 $W(1)=1,W'(1)=-b,W(u^i)=0$（$1\le i<d$）唯一确定，消去对数和前 $d-1$ 个偶次误差项。由 $L$ 的因子写成 $(p^{2i}z-1)/(p^{2i}-1)$，知所有 $w_j$ 都是 $p$ 整数，故 $v_p(R_{h,d})\ge h+1$。

**严格余项。** 应用 [Binet 微分公式](https://dlmf.nist.gov/5.9#E15) 到 $H_{n-1}=\psi(n)+\gamma$，在 $n/p$ 项作变量代换，得
$$
R_{h,d}-\gamma=\frac{2p}{p-1}\int_0^\infty E(t^2/N^2)
\left(\frac1{p(e^{2\pi t/p}-1)}-\frac1{e^{2\pi t}-1}\right)\frac{dt}t,
$$
$$
E(a)=\sum_{j=0}^d w_j\frac{au^j}{1+au^j}
=\frac{a^d(A+aB)}{\prod_{j=0}^d(1+au^j)},\quad
A=u^{d(d-1)/2}(1+c(1-u^d)),\quad B=u^{d(d+1)/2}.
$$
通分后低阶消失，$d$ 次系数为 $(-1)^{d-1}W(u^d)=A$，最高次由 $\sum w_j=1$ 给出。括号由严格凸性为正。限于 $1\le t\le2$，分母至多 $\exp(4/(1-u))$，故
$$
R_{h,d}-\gamma\gg_p N^{-2d}u^{d(d-1)/2}>0.
$$
上界可舍去分母，用 $c=O_p(h+d)$ 及括号在零点有界、无穷远指数衰减，得余项至多 $O_p((1+h+d)N^{-2d}u^{d(d-1)/2}K_p^{2d+2}(2d+1)!)$，这里 $K_p$ 仅为估计常数。由 Stirling，当 $h+d\to\infty$ 时趋零。

**高度下界。** 现在令 $M=Np^d$。以 $(p-1)^2\prod_{i=1}^{d-1}(p^{2i}-1)^2$ 清除含外因子的所有权重分母，由 $L'(1)=\sum_{i=1}^{d-1}p^{2i}/(p^{2i}-1)$ 可知足够。清除后末权重为非零整数，对数大小 $O_p(d^2+\log(h+1))$。对 $M/p<\ell<M$ 的素数，前面各层均无 $\ell$ 分母，末层乘 $\ell$ 后模 $\ell$ 为 $H_K$，$1\le K\le p-1$。设清分母后的末权重为 $a_d$。若 $\ell$ 不整除 $a_d\prod_{k=1}^{p-1}\operatorname{num}(H_k)$，则清分母后的和在 $\ell$ 处赋值恰为 $-1$，原和赋值只会更低。故区间中可能消失的素数的 $\log\ell$ 总和至多是该非零整数的绝对值对数，即 $O_p(d^2+\log(h+1))=o(M)$，无需逐个控制其他权重。记 $q_{h,d}=\operatorname{den}R_{h,d}$，由素数定理
$$
(1-1/p-o(1))M\le\log q_{h,d}\le(1+o(1))M.
$$
上界仍用最小公倍数。于是 $\log(q_{h,d}|R_{h,d}-\gamma|)\ge(1-1/p-o(1))M$，因为 $d(h+d)=o(M)$。**任意加深这组消项，都不能由直接清分母得到趋零的非零整数线性形式。** 此结论限于上述指定权重和直接清分母，不排除跨不同近似另作消元。

## 27C　ζ 有限部分、勘误与反例

取单位群 Volkenborn 积分 $I(f)=\lim_h N^{-1}\sum_{a<N,p\nmid a}f(a)$（正整数代表）。在平凡支取 $\zeta_p(s)=I(\langle x\rangle^{1-s})/(s-1)$，尖括号去掉 Teichmüller 因子。该约定在 $n>0$ 为 $p-1$ 倍数时给 $\zeta_p(1-n)=-(1-p^{n-1})B_n/n$，由 Bernoulli 幂和公式。留数 $1-1/p$，常数项
$$
C_p=-I(\log_p x)=-\Gamma_p'(0)=\Gamma_p'(1).
$$
第二等号来自 $I(\log_p x)=\lim \log_p\Gamma_p(N)/N$，末式来自 $\Gamma_p(1+z)=-\Gamma_p(z)$ 于 $p\mathbb Z_p$。在 $a+p\mathbb Z_p$ 展开对数，$I_{\mathbb Z_p}(x^j)=B_j$，$B_1=-1/2$，得
$$
C_p=-\log_p((p-1)!)/p+\sum_{j\ge1}\frac{(-1)^jB_jp^{j-1}}j\sum_{a=1}^{p-1}a^{-j}.
$$
von Staudt–Clausen 给 $v_p(B_j)\ge-1$，故项赋值至少 $j-2-v_p(j)$。有限幂和平均的赋值一致不低于 $-1$（按模 $p^h$ 分块归纳，幂和被 $p^{h-1}$ 整除），足以逐项积分及在 $s=1$ 附近求导。这里固定符号约定，参见 [Morita](https://cir.nii.ac.jp/crid/1390853649532240000) 及 [Diamond](https://doi.org/10.1090/S0002-9947-1977-0498503-9)。

**第 26 轮更正。** 旧记号 $\gamma_p=-C_p$。$p\ge5$ 时 $j=1$ 的倒数和模 $p$ 消失，$j=2$ 用 $B_2=1/6$，其余由上界及奇 Bernoulli 数消失，故 $\gamma_p\equiv-W_p\bmod p$，$W_p=((p-1)!+1)/p$。$p=3$ 时 $j=2$ 贡献 $5/16$。按上式保留 $j\le3$（对 3、5，余项模 $p^2$ 消失），得 $\gamma_3\equiv3\bmod9,\ \gamma_5\equiv20\bmod25$。连同模 $7,11,13$ 的 $2,10,0$，CRT 最小正解是 5070。旧 65、30095 仅检验 Wilson 数据。复审否决了另一个未收敛的双重级数及其刚性上同调推论，本证明不用它。

**同时保留函数方程与插值的障碍。** 记 $\Lambda(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s)$。加上 $c\sin(\pi s)/[\pi s(1-s)]$。该整函数关于 $1/2$ 对称，端点取 $c$，其余整数为零。除回完成因子，得到保留原函数方程、极点留数、所有非正整数及大于一整数处值的亚纯函数（零点处由倒 Gamma 的零点保证），但实端有限部分变为 $\gamma+c$。故即使固定全部 Bernoulli 插值及该对称性仍不能锁定常数。扰动不保留 Euler 乘积或通常竖带增长条件，不能据此否定包含这些条件的唯一性。展开原函数方程还给 $\zeta''(0)=\gamma_1+\gamma^2/2-\log^2(2\pi)/2-\pi^2/24$，其中 $\zeta(1+u)=1/u+\gamma-\gamma_1u+\cdots$，仍含另一未知量。

## 27A　混合函数与周期【已证归约／开放】

$\widetilde\Psi_r=e^z(\log z+\gamma-r)$ 的绕行增量为 $2\pi i e^z$，平移 $r$ 不改变它。指数周期表示和局部系统本身没有给出指定连接系数非零的算术定理。以下只讨论 [Fischler–Rivoal 猜想 2](https://arxiv.org/abs/2301.13518) 在正方向可求和核上的除法，不能与混合猜想 3 混同。

对零点正则且正射线无极点的代数系数有理核，逐极点消最高阶主部并对多项式求有限导数和，得 $B=(1-D)R+\sum_a\rho_a/(t-a)$，$\rho_a=e^a\operatorname{Res}_a(e^{-t}B)$。实和为 $R(0)+\sum_a\rho_a e^{-a}E_1(-a)$（正射线积分支）。零初值原函数为 G 当且仅当所有 $\rho_a$ 与 $R(0)$ 均零，因非零留数绕行产生指数解。故零留数子类上实零值推出除法，整个固定极点族上的逆向则等价于 1 与这些特殊值的代数系数线性无关。按 $f(w)=\sum n!b_n w^n$，$wf(w)/(1-w)$ 的 Borel 核是零初值原函数的负值；去掉 $w$ 对应求导，故此判据确实检测除法。

对 $\mathbb Q[1+t,\log(1+t)]$ 的对数次数至 $m$ 的核，按 24B 递推降幂得 $(1-D)h+\sum_{j=1}^m a_j\log^j(1+t)$。最高非零 $j$ 的绕数多项式首项为 $-ea_j(2\pi i k)^j$，故实零值下可除当且仅当所有 $a_j=0$。由分部积分，对数矩为 $j!(-1)^{j-1}[u^{j-1}]e\Gamma(-u,1)$。于是全族逆向等价于 1 与前 $m$ 个系数的有理线性无关，26B 的有限处非消失不能替代此条件。

## 27B　乘积公式的高度门槛【障碍】

设 $F=\sum(-1)^jj!z^j$，$Q_n=\sum_{j=0}^n\binom nj n!z^j/(n-j)!$，$P_n$ 截取 $Q_nF$ 的次数小于 $n$ 部分。用 $n$ 阶有限差分作用于 $(m-j)!/(n-j)!$（$m\ge n$ 时视为 $m-n$ 次上升阶乘），得到
$$
Q_nF-P_n=\sum_{m\ge2n}(-1)^m(m-n)!^2z^m/(m-2n)! .
$$
每项被 $(n!)^2$ 整除。故整数 $\Delta=aQ_n(1)-bP_n(1)$ 在有限处同余于 $Q_n(1)(a-bU_p)$ 模 $(n!)^2\mathbb Z_p$。实端即使 $\delta=a/b$，余项也为 $bn!\int_0^\infty e^{-t}t^n/(1+t)^{n+1}dt$（展开 $Q_n$，利用 Rodrigues 公式分部积分 $n$ 次）。限于 $[\sqrt n,\sqrt n+1]$ 给绝对值下界 $|b|n!e^{-2\sqrt n-O(\log n)}$。故实端不能单独压至 1 以下，局部非零也不提供整除下界。对 26B 的 Stirling 系数 $c(n+1,k+1)$，由 $n!$ 乘倒数的初等对称式得赋值至少 $v_p(n!)-k\lfloor\log_p n\rfloor$；向后尾项最多再损失 $k(k-1)/2$（只计 $p^r,r<k$）。该界控制截断误差，不能控制局部值离有理目标的距离。

## 27D　两条隔离路线【障碍】

D1：正阶矩看不见原点原子。对 $\lambda dx$ 于 $[0,1]$，给定正阶矩后 Hankel 正半定所需最小零阶矩为 $\lambda(1-(n+2)^{-2})$（矩阵指标 $0,\ldots,n+1$）。因常数项为 1 的多项式最小平方范数为再生核倒数，移位 Legendre 基在零的平方和为 $\sum_{j=0}^{n+1}(2j+1)/\lambda$。加任意正原子不改变此界。若预先排除原子，这一反例不再适用。

D2：取模 4 奇特征的 Dirichlet $\beta$。由 $(4/\pi)^{(s+1)/2}\Gamma((s+1)/2)\beta(s)$ 关于 $1/2$ 对称、$\beta(s)=4^{-s}(\zeta(s,1/4)-\zeta(s,3/4))$ 及 [Hurwitz 特殊值](https://dlmf.nist.gov/25.11)，得
$$
\beta'(1)/\beta(1)=\gamma+\log(2\pi)-2\log(\Gamma(1/4)/\Gamma(3/4)).
$$
仍需对 CM 周期对数与导数比的独立性定理。单个 CM 点不能产生计数法所需的无限族。

## 27R　复核记录

六个研究组与一组异构审查均有结果。审查纠正了无条件推广及发散级数，单位乘积、两层逼近和变深度余项均另作追审。审查提出的大素数抵消问题由末权重与固定调和数分子的乘积界处理，该补证未再送审。取 $c=s-\gamma$，$s=\gamma,1/2,\sqrt2,\sqrt[3]2$ 均通过上述插值对照；这不把 $s$ 当成原 ζ 的有限部分。无首创声明，无 Lean 证明。[脚本](check27.py) 与[输出](check27.txt) 仅为有限验证。
