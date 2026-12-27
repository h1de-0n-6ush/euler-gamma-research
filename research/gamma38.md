# 第38轮　移位积分核、本原高度与消元边界

> 38Z 三项补审已交付。全轮 Open Math OS 共 24 份交付。以下为项目内部数学审查后的研究稿，未经同行评审。

[English](en/gamma38.md) · [完整证明附录](lead38.md) · [精确核验](check38.py)

**没有证明欧拉常数无理。** 同次数下，三常数形式的本原高度与本原余项在密度一指标上同时改善。直接消去两个常数后，原同步区域被排除。以下把 38Z 的新增结论与先前审查分开。

## 38A–C　已证定理与依赖

沿用 [37A](gamma37.md) 的 $J=e\int_{[0,1]^2}Pe^{-xy}=A(e\gamma+\delta)+Be+C$。记 $g$ 为三坐标内容，$\mathcal H$ 为最大坐标除以 g。用户提出双方向核、投影格与 W 消元。主控推导最优比例 $n:h:k=30:2:1$，固定最高单变量次数 $2s$ 时最优积分为 $\Theta(18^{-s}/s)$（沿整数比例）。支撑 $[s,2s]^2$ 的像为 $s!\mathbb Z\times(s!/L_s)\mathbb Z\times\mathbb Z$，$L_s=\mathrm{lcm}(1,\dots,s)$。两种进一步的零点因子改善解析率，未证明它们的本原优势。

主控新选 $T_m=(xy)^{2m}[(1-x)(1-y)]^m$，$Q_j=[xy(1-x)(1-y)]^j$。令 $S=\log m!$。双差分给 $C+AV_\ell\in(m!)^2\mathbb Z_\ell$，$V_\ell=\sum(-1)^i i!$。结合三行 $T_m,xT_m,xyT_m$ 的非零整数行列式，
$$\log g(T_m)=2S+O(m),\quad\log\mathcal H(T_m)=S+O(m),\quad\log(J(T_m)/g(T_m))=-2S+O(m).$$
由 [35B+](gamma35.md) 的相邻子式均值，$Q_{3l}$ 相对 $T_{2l}$ 的两项对数（本原高度、本原余项）均多 $l\log l+o(l\log l)$，限自然密度一。证明见附录 M1–M6。应用 [Fischler–Rivoal 定理 1](https://arxiv.org/pdf/2301.01158) 只用于比较允许指数，三行证书不依赖它。

## 38Z-1　从整数比较重建窗口

[36轮](gamma36.md) 的 Euler 行为 $(D,U)=(B_N,U_N)$，$\xi_N=\gamma+(\delta-U/D)/e$。38Y 对任意一致有界的 $p/q$ 给出
$$qD(1+16^j(2j)!|\xi_N-p/q|)\ge4^j\gcd(j!,(N!)^2)L_{j+1}^{-1}\exp(-O(\sqrt j)).$$
证明见附录 38X、38Y。辅助行从 $Q_j,xQ_j,xyQ_j$ 任取使行列式非零的两行，所有上界对三行一致。移位核的 $\Delta$ 下界只用于构造输入分数，和辅助行的选择无关。对下文分数 $r_m$，$|\xi_N-r_m|\le(4/27)^{2m}e^{O(\sqrt m)}/(3m)!$。对 $1\le N=O(m)$，反三角不等式给
$$|r_m-\gamma|\ge |\xi_N-\gamma|-|\xi_N-r_m|\ge\tfrac12|\xi_N-\gamma|$$
于充分大 m 成立。这里用 Euler 误差的**双侧**估计，回答 Y2 的两项质疑。

取最大整数 j 和 $N_*$ 依次满足
$$16^j(2j)!4^{2m}\le(3m)!27^{2m},\qquad N_*! L_{j+1}\le j!4^j.$$
写 $t=\log m,\ h=3/2,\ a=\log(32/27),\ b=\log4-1,\ c=\log h,\ f=\log12$。令 $x=j/m-h,\ y=N_*/m-h$。两次取整在对数上各损失 $O(t)$，由 Stirling 主阶先得 $x,y=o(1)$，再用平均值定理得 $x,y=O(1/t)$。用[带余项素数定理](https://people.math.harvard.edu/~elkies/M229.18/pnt.pdf) 给 $\log L_{j+1}=j+o(m/t^k)$（任意固定 k）。两式分别除以 $2m,m$ 得
$$a+(t+f)x+x^2/3=O(t^{-3}),\qquad
(t+c)(y-x)+(y^2-x^2)/3=b(h+x)+O(t^{-3}).$$
逐阶比较，剩余项除以斜率 $\asymp t$，得到
$$x=-a/t+af/t^2+w/t^3+O(t^{-4}),\quad w=-af^2-a^2/3,$$
$$y=\kappa/t+\nu/t^2+\omega/t^3+O(t^{-4}),$$
$$\kappa=hb-a=0.4095425049\ldots,\quad
\nu=af-ab-c(\kappa+a)=0.1216088791\ldots,$$
$$\omega=w+afb-c(\nu-af)-(\kappa^2-a^2)/3=-0.8200348849\ldots.$$
候选 $0.1904970104\ldots$ 等于 $\nu+ac$，遗漏 $c(y-x)$ 中来自 j 的项就会得到这个值。

**边界含义。** 分数 $r_m=r_{m,N}$ 和既约分母 $q=q_{m,N}$ 均依赖两个指标。固定 $C>3/2$，以下只在 $1\le N\le Cm$ 讨论窗口，隐常数可依赖 C。 $N\ge j$ 时公因子恰为 $j!$。$N<j\le2N$ 时损失因子整除 $\binom j{j-N}$，$N/j\to1$ 时仅损失 $e^{o(m)}$。$j>2N$ 时公因子为 $(N!)^2$，小 N 改用附录的伴随矩阵界。故 $N\ge j,\ N=O(m)$ 时
$$\log(q|r_m-\gamma|)\ge\log(N_*!/N!)-O(\sqrt m).$$
若 $(N_*-N)\log m/\sqrt m\to+\infty$，则 $q|r_m-\gamma|\to+\infty$，排除有界余项。较小指标由附录覆盖。整数边界不等于实际可行边界，有限指标不能忽略隐常数。若 $N=hm+c' m/t+O(1)$ 且 $c'>\kappa$，右端主项为 $(\kappa-c')m$，不再充分。

## 38Z-3　一般辅助分数的精确判据

以下先将 T 和 xT 各自按三个坐标本原化，记为下标 0,1。令 $u/d\to\delta$ 既约，$d>0$，$E=\delta-u/d$。置
$$\Delta=A_0C_1-A_1C_0,\quad R=B_0A_1-B_1A_0,\quad Z=B_0C_1-B_1C_0.$$
由附录正性和三行界，$\Delta>eR>0$ 且 $\log R,\log\Delta=2S+O(m)$。实际消元权重 $W_i=dC_i+uA_i$，记 $w_0=\gcd(W_0,W_1)$，$h_0=\gcd(d,R)$。两权重最大值的对数为 $\log d+S+O(m)$，因为 $A_0W_1-A_1W_0=d\Delta$ 给下界。未约分系数为 $(d\Delta,dZ+uR)$，除去内容
$$G=h_0\gcd(\Delta,(dZ+uR)/h_0)$$
即为本原对，因为 $d/h_0$ 与第二个 gcd 中的第二项互素。预定因子 $\mathrm{lcm}(w_0,h_0)\mid G$，$G\mid h_0\Delta$，且 $G\mid h_0 w_0|\det V|$（附录三行本原矩阵）。原始两行的内容乘积在此前已精确除去。$r_m=-(dZ+uR)/(d\Delta)$，本原高度最终为 $q=d\Delta/G$，因 $r_m\to\gamma\in(0,1)$。

**符号和误差。** 定义
$$\theta_m=\frac{\gamma\Delta+Z+\delta R}{R}
=\frac{I_1J_0-I_0J_1}{R},\qquad I_i=-B_i-\gamma A_i.$$
第二式直接展开。用未本原化行计算同一比值，由 38Y 正性、$J_1/J_0<1$ 及 Beta 积分界，
$$\theta_m>0,\quad \log\theta_m=-\log(3m)!+2m\log(4/27)+O(\sqrt m).$$
实际**带符号**形式为
$$q(\gamma-r_m)=dR(\theta_m-E)/G.$$
故非零趋零当且仅当最终 $E\ne\theta_m$ 且 $G/(dR|\theta_m-E|)\to\infty$。这给出无需知道 $\gamma$ 小数的算术部分与独立的分析条件。

沿预先指定的指标序列（允许子列）令 $D_0=\log d$，$T=-\log\theta_m$。若 $d>1,\ E\ne0,\ E\ne\theta_m$，定义
$$\mu_m=-\log|E|/D_0,\qquad \rho_m=\log\frac{|E-\theta_m|}{\max(|E|,\theta_m)}.$$
于这些指标有精确等式
$$\log|q(\gamma-r_m)|=D_0+\log R-\log G-\min(\mu_m D_0,T)+\rho_m.$$
若 $E=0$，以 T 替代最小值并取 $\rho_m=0$。若 $E=\theta_m$，形式为零，该指标不可用。称无指数级共振须明确假定最终非零且 $\rho_m=o(S)$。在此条件、$D_0/S\to\lambda\in(0,\infty)$、$\log G/S\to g_0$、$\mu_m\to\mu\in[0,\infty]$ 下，净对数除以 S 的极限为
$$\lambda+2-g_0-\min(\mu\lambda,3).$$
严格负则趋零，严格正则发散。等号时须检验精确右端是否趋于 $-\infty$，仅有负的常数上界不足。极限不存在时按子列或直接使用精确式。由伴随矩阵及 $h_0$ 界得 $\log q\ge\max(0,S-D_0,D_0-2S)-O(m)$。

| 辅助精度 | 趋零必要的主阶条件（非共振） |
|---|---|
| $\mu\to0$ | $1\le\lambda\le2$ 且 $g_0=\lambda+2$，还须次阶收益 |
| $\mu\to1$ | $g_0\ge\max(2,\lambda-1)$ |
| $\mu\to2$ | $g_0\ge\max(2-\lambda,\lambda-1)$ |
| $\mu>2+\epsilon$ | 用实际 $\mu$ 须 $g_0\ge\lambda+2-\min(\mu\lambda,3)$。更高精度在 $\mu\lambda>3$ 时饱和 |

例如 $\mu\to2,\lambda=1$ 仍需至少一阶阶乘约分。
**条件性推论及 Z3 更正。** 若 $0<\lambda<1$ 且 $\liminf\mu_m>1+2/\lambda$，沿该子列有
$$|q(\gamma-r_m)|\le dR(\theta_m+|E|)\to0,$$
因为 $dR=\exp((\lambda+2+o(1))S)$，两项的衰减指数均严格超过 $\lambda+2$。此前声称 $E=o(\theta_m)$ 过强，保证该比较可用 $\liminf\mu_m>3/\lambda$。实际非零性由 $\log q\ge(1-\lambda+o(1))S$ 得到。若无限次 $r_m=\gamma$，则 $\gamma$ 为有理数，这些既约分母均等于同一固定值，矛盾。此修复不要求无共振。

这只是充分条件，未构造辅助子列。尤其不能要求上述超二次精度在全部连续 m 上成立：若 $D_0/S\to\lambda>0$，相邻对数分母比趋于 1，两个不同既约分数的间距至少 $1/(d_md_{m+1})$，与两误差之和为 $o(1/(d_md_{m+1}))$ 矛盾。最终恒定又违反分母增长。若 $\mu=2$，最低必要增益 $\max(2-\lambda,\lambda-1)$ 在 $\lambda=3/2$ 为 $1/2$。该平衡点恰有 $\mu\lambda=3$，需要核查非零性及次阶，不能把门槛当作存在定理。

## 38Z-2　Euler 剩余区域

取 $d=D/c_N,\ u=U/c_N,\ c_N=\gcd(D,U)$。固定任意 $C>0$，在 $1\le N\le Cm^2$ 中 $E>0$ 且 $\log(\theta_m/E)\le-3m\log m+O_C(m)$，故由 $dR/G>0$ 知形式最终一致严格负。原 Euler 行还预先除去 $c_N$。各尺度的权重、保证因子、本原高度和净对数统一为上一节的精确式，特别是
$$\log q=D_0+\log\Delta-\log G,\quad
\log|q(\gamma-r_m)|=\log q-4\sqrt N+O(1).$$
下表给自然密度一（对 m）的估计，前三行区间仅为上下界，未把未知 G 设为 1。前三行用 [35AB](gamma35.md)，固定 $c>\kappa$、$t=\log m$ 的取整映射最终严格递增。

| N | $-\log E$（差 $O(1)$） | $D_0/S$ | $\log q/S$ 及净对数除以 S（差 $o(1)$） |
|---|---|---|---|
| $1.5m+c m/t+O(1),c>\kappa$ | $4\sqrt N$ | $1.5+o(1)$ | $[0,3.5]$ |
| $2m$ | $4\sqrt{2m}$ | $2+o(1)$ | $[0,4]$ |
| $3m$ | $4\sqrt{3m}$ | $3+o(1)$ | $[1,5]$ |
| $\lfloor m^{3/2}\rfloor$ | $4m^{3/4}$ | 趋于无穷 | 两者均为 $(1+o(1))D_0/S$ |
| $m^2$ | $4m$ | 趋于无穷 | 两者均为 $(1+o(1))D_0/S$ |

**稀疏传递证明。** 对 $M\le m<2M$ 记 $X=M^\alpha$，$N\asymp X$。由 [35A、35B+](gamma35.md)，每个素数在全部 $N\asymp X$ 上的内容对数和至多 $O(X\log^2 X)$，且 $c_N\mid(N!)^2$。对 $\alpha=3/2$ 取 $Y=M^{1-\epsilon}$，小素数贡献合计 $o(M X\log X)$。其余逐行至多
$$2N\sum_{Y<p\le N}\log p/(p-1)\le 2N(\log N-\log Y+O(1)).$$
这里用 Mertens 估计。Markov 及令 $\epsilon\downarrow0$，得密度一上 $D_0\ge(1/3-o(1))N\log N$。

对平方行取 $Y=M^{3/2-\epsilon}$。每个奇素数 p，由 [31V](gamma31.md) 的 $B_N\bmod p$ 周期和零点界，平方映射每个剩余类至多两个原像，命中至多 $O((1+M/p)p^{2/3})$ 次。对 $P_0<p\le Y$ 用 $v_p(c_N)\le2N/(p-1)$，总贡献至多
$$O\left(X\sum_{p\le Y}p^{-1/3}\log p+MX\sum_{p>P_0}p^{-4/3}\log p\right)=o(MX\log X)$$
（固定 $P_0\ge2$，其下按每素数总量处理）。同上得 $D_0\ge(1/2-o(1))N\log N$。密度一的同时极限可由逐个固定误差阈值的零密度例外集作分块对角选取得到。

**裁决。** 后三种尺度密度一失败，未排除异常子列。前两种仍需 $\log G=D_0+\log\Delta- O(\sqrt N)$ 才可能小，确切条件为 $\log q-4\sqrt N\to-\infty$。没有证据说明这些条件可实现。未确定全指标的实际 G 渐近。

## 审查、分级与复现

第一阶段 10 份、复审 6 份、补审 5 份和 Z 组 3 份均正式交付，平台自动验算均 SKIP。A1 的多项式衰减极值方向错误，A 复审修正。T1/T2 的正性、L 的 C 抵消、BASE 的有限域根数、W 的约分条件、X1/X2 的小指标范围、Y1/Y2 的选行与误差转移均在正文或附录补明。Z1 核查第三项与取整，Z2 复核稀疏估计并要求区分界与等价式，Z3 指出精度条件未保证相对误差趋势。主控据此补入既约分母非零论证及连续指标限制。U 确认的唯一性弱于同步排除。38D 没有得到全序列精确分母；E 的普遍同余不区分有理参数；F 的插值自由度不提供目标专属关系。$1/2,\sqrt2,\sqrt[3]2$ 替代对照不被一般代数消元排除。所有非逼近结论只限制指定构造。数值证据见 python research/check38.py。未作 Lean 认证。国际优先权未确认，相关背景见 [Fischler–Rivoal](https://arxiv.org/abs/2301.01158) 与 [同时 Padé 逼近](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.914/)。下一候选问题是 $N=2m$ 时 $\gcd(d,R)$ 与 $\gcd(\Delta,(dZ+uR)/h_0)$ 的联合上界。

与 Euler 指标无关的 $g_b=\gcd(\Delta,R,Z)$ 同时整除消元两项和 $\det V$，故其对数为 $O(m)$。下表为 $m=32$ 的实际整数计算，对数仅作显示。共检验 15 个内容实例，不能据样本推断 G 的渐近上界。

| N | log d | log G | log q |
|---:|---:|---:|---:|
|57|188.109|15.307|570.676|
|64|218.441|15.307|601.009|
|96|358.055|15.307|740.623|
|181|786.643|15.307|1169.210|
|1024|6130.055|15.307|6512.623|
