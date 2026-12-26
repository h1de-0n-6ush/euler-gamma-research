> 中文 | [English](en/gamma34.md)

# 第 34 轮　本原算术饱和、Gamma 插值与跨地方消元

**未证明 $\gamma$ 无理。** 本轮采用项目发起人的投影、局部同阶分解和倒 Gamma 围道。A、B 依赖 [30D、30F](gamma30.md) 与 [33A、33B、33D](gamma33.md)，C 独立，D 依赖 33C。下文 $\log$ 为自然对数。密度一指自然密度一。优先权未确认。

## 34A　投影公因子【已证】

取互素 $a,b$，$b>0$，$r=a/b$。用第 33 轮的 $D=p_iq_j-p_jq_i,\ P=p_is_j-p_js_i,\ S=q_is_j-q_js_i$，$g=\gcd(D,P,S)$，$A=bD,\ B=bP-aS,\ d=\gcd(A,B)$。对 $D\ne0$，以撇号表示除以 $g$。有精确公式
$$
v_\ell(d)=v_\ell(g)+\min(v_\ell(bD'),v_\ell(bP'-aS')).
$$
后项至少为 $h$ 当且仅当 $\ell^h\mid bD'$ 且 $aS'\equiv bP'\pmod{\ell^h}$。若 $\ell\nmid b$ 且 $\ell\mid D'$，额外收益只可能发生于 $S'$ 为单位时，此时每一级只允许一个 $r$ 剩余类。事实上若 $\ell\mid S'$ 则 $P'$ 必为单位。更有
$$
t=\gcd(D',bP'-aS'),\quad t\mid d/g\mid bt,\qquad
t\mid\gcd(bp_i-aq_i,bp_j-aq_j).
$$
为证末式，注意 $t$ 是本原法向量 $(S',-P',D')$ 与 $(b,-a,0)$ 的叉积各坐标的公因子。因法向量本原，对其取一个整系数线性组合等于 1，故 $(b,-a,0)$ 模 $t$ 是法向量的倍数。与两原行点乘即证。对两个不同既约参数，对应 $t_1,t_2$ 的公因子整除 $a_1b_2-a_2b_1$，由同一比例性得到。此结论分离了普遍因子与目标专属收益。

**临界界。** 以下 $i=n,j=n+1$。$\eta_r=F_r(1)-r$，故由 [Fischler–Rivoal 定理 1](https://arxiv.org/abs/2312.12043) 与 30F 的超越性核验，$\mu(\eta_r)=2$。按 33B，
$$
|A|\asymp_b16^n(n!)^4,\qquad
A\eta_r-B=(bp_n-aq_n)I_{n+1}-(bp_{n+1}-aq_{n+1})I_n.
$$
由 $I_n\le e16^{-n}$、33A 的 $q_n$ 渐近和 $p_n/q_n\to\gamma$，右边绝对值至多 $(n!)^2 4^{-n}\exp(O_r(\sqrt n+\log n))$。对既约分母 $|A|/d$ 用无理指数定义（有限例外并入常数）得到
$$
c_{r,\varepsilon} d^{2+\varepsilon}|A|^{-1-\varepsilon}\le |A\eta_r-B|,
\qquad
2\le\liminf\frac{\log d}{n\log n}\le\limsup\frac{\log d}{n\log n}\le3 .
$$
下界用 $(n!)^2\mid g$，上界先固定 $\varepsilon$ 得 $(6+4\varepsilon)/(2+\varepsilon)$ 再取极限。不声称有效的统一常数。若三重阶乘主阶沿子列达到，则既约分母对数为 $(1+o(1))n\log n$，逼近误差对数为 $-(2+o(1))n\log n$（上下界夹逼）。这与指数 2 相容。假设 $\gamma=r$ 时只把 $\eta_r$ 变成 $\delta$，没有自动增加上述同余。

## 34B　同阶抵消与多行公共除子【已证】

固定既约 $P_*/Q_*$，Euler 原始行记为 $(U_N,B_N)$，$B_N=\sum i!\binom Ni^2$，$V_\ell=\sum_{j\ge0}(-1)^j j!\in\mathbb Z_\ell$。设 $Z_N=Q_*U_N-B_NP_*$。对 $Z_N\ne0$ 写 $x=Q_*(U_N-B_NV_\ell),y=B_N(Q_*V_\ell-P_*)$。赋值不等则增益为零，同为 $h$ 时增益至少 $k$ 等价于 $x/\ell^h\equiv-y/\ell^h\bmod\ell^k$。可用 $T_m=\sum_{j<m}(-1)^j j!$ 且 $v_\ell(m!)\ge h+k$ 精确检验。除以 Euler 行内容时两项及总和的赋值同降，增益不变。全局 $\mathcal C=\log|Z_N|-\sum_\ell\min(v_\ell x,v_\ell y)\log\ell$，故事后枚举所有素因子不能提供独立下界。

**相邻行的精确饱和。** 对所有 $N\ge1$，
$$
\gcd(Z_N,Z_{N+1})=\gcd((N!)^2,Q_*T_{2N}-P_*).
$$
由 30E 相邻行列式及本原性，左侧整除 $(N!)^2$。两行模此数均满足 $U_j\equiv B_jT_{2N}$，因 $(N!)^2\mid(2N)!$ 且 30E 给出局部余项。又 $\gcd(B_N,B_{N+1})=1$，由 31V 的模周期及递推反推至 $B_0=1$。故等式成立。在每个素数处，两行原始保证量的较小值至少为右侧赋值，因此至少有一行无额外增益（两行非零时）。没有统一控制单行在不同素数上的总增益。对任意两个不同阶数 $j<k$，若 $\gcd(B_j,B_k)=1$，同理可将模数换为 $M=|B_jU_k-B_kU_j|\ne0$，将 $T$ 换为 $uU_j+vU_k$，其中 $uB_j+vB_k=1$。一般情形直接对两行做 Smith 化，若 $L=\left(\begin{smallmatrix}U_j&-B_j\\U_k&-B_k\end{smallmatrix}\right)=X\operatorname{diag}(s_1,s_2)Y$，$X,Y$ 单模，$w=Y(Q_*,P_*)^t$，则公因子为 $\gcd(s_1w_1,s_2w_2)$。

**六个整数的公共上限。** 取第 33 轮三个连续行 $C=(p_i,q_i,s_i)_{i=n}^{n+2}$，三组指标对各与 $j=N,N+1$ 构成原始 $Z_{ik,j}$。六数就是 $\operatorname{adj}(C)^t$ 作用于两列 $(aB_j,bB_j,bU_j)^t$ 的坐标（差行序和符号）。两列全部坐标的公因子为 1。乘回 $C^t$ 得任意公共正除子
$$
H\mid |\det C|=(n!)^2((n+1)!)^2(16n+17).
$$
更精确地，置 $M=\operatorname{adj}(C)^t$，$v=(a,b,0)^t$，$w=(0,0,b)^t$。六数公因子恰等于 $M(v+T_{2N}w)$ 和 $(N!)^2Mw$ 全部坐标的最大公因子。因为两行 $(B_j,U_j)$ 生成的格包含于以 $(1,T_{2N}),(0,(N!)^2)$ 为基的格，行列式绝对值相同，故两格相等。逐素数化简截断即可在当地计算。

在 $\gamma=r$ 下，33B 同号性与 Euler 正积分给出对首对的净高度下界
$$
\log|Z_{n,n+1,N}|-\log H
\ge n\log16+\log N!-2\sqrt N-O(\log(n+2)+\log(N+2)).
$$
确实 $|U_N-B_N\delta|\ge N!\exp(-2\sqrt N-O(\log(N+2)))$，只需把 Rodrigues 积分 $N!\int_0^\infty e^{-x}x^N/(1+x)^{N+1}\,dx$ 限于 $[\sqrt N,\sqrt N+1]$。该界排除整组六数统一提取的策略，不排除逐行不同除子、特选线性组合或新格。增加 Stirling 行或差分行而仍要求整除这六数不能改善公共上限。即使 $r$ 取其他有理数，上述纯整数恒等式仍成立。

## 34C　倒 Gamma 插值【已证，密度一结论】

利用 Gamma 递推，含 $(n!)^3$ 的被积函数化成
$$
\frac{(n!)^3}{\Gamma(1+n+z)\prod_{i=0}^n(z+i)^2}.
$$
在 $-k$ 去掉二阶极点后，值为 $w_{nk}=k!\binom nk^3$，对数导数为 $\gamma-H_{n-k}-2(H_{n-k}-H_k)$。故正向围道确给出
$$
J_n=W_n\gamma-R_n,\quad W_n=\sum_{k=0}^nw_{nk},\quad
R_n=\sum_{k=0}^nw_{nk}(3H_{n-k}-2H_k).
$$
**文献去重。** 逐项就是 [Hessami Pilehrood 与 Hessami Pilehrood，推论 2、例 1](https://arxiv.org/pdf/1011.3833) 的逼近。该文相对目标的绝对误差上界为 $|\gamma-R_n/W_n|\ll\exp(-9n^{2/3}/2+3n^{1/3}/2)$，不能倒作下界。以下从其例 1 的递推另证原始余项和实际分母的密度结论，不主张首创。

取 $y_n=W_n/n!$ 或 $J_n/n!$，状态 $(y_n,y_{n-1},y_{n-2})^t$ 在 $n\ge2$ 乘伴随矩阵 $T(n)$ 前进一步。下两行为 $(1,0,0),(0,1,0)$，首行为
$$
\frac{(24x^3+13x^2-32x-18,-24x^3+75x^2-52x+5,(x-1)^2(8x-1))}
{(x+1)^2(8x-9)}.
$$

**实端。** 两状态均非零，因为初项分别为 1 和 $\gamma>0$ 且各步可逆。极限首行 $(3,-3,1)$ 给出三重根 1。对任意 $\epsilon>0$，固定缩放 Jordan 基使极限矩阵及其逆的范数均小于 $e^\epsilon$（幂零部分可任意小），故尾段也成立。双向迭代和固定范数等价性给出状态范数的对数为 $o(n)$。

由状态读出 $y_s,y_{s+h},y_{s+k}$ 的矩阵记为 $O_{h,k}(s)$，各行是从 $s$ 开始分别走 $0,h,k$ 步的乘积首行。固定 $0<h<k$，极限行列式绝对值为 $hk(k-h)/2$，因为极限递推的解是二次以下多项式，取节点 $0,h,k$ 与 $0,-1,-2$ 的 Vandermonde 比。故任意固定长度窗口内所有这样的逆矩阵最终一致有界。于是对每个 $\epsilon>0$，充分靠后的每个这样的窗口至多有两项 $|y_j|<e^{-\epsilon j}$，否则状态下界矛盾。令窗口长度任意大，坏集密度为零。取阈值 $1/t$，选严格递增 $X_t$ 使所有 $X\ge X_t$ 的坏集比例不超过 $1/t$，在各段 $[X_t,X_{t+1})$ 用相应阈值（此前坏集包含于当前阈值的坏集）。从而密度一上
$$
J_n\ne0,\qquad \log|J_n|=\log n!+o(n).
$$
不保证逐项非零。每连续三项至少一项有此量级。

**分母。** 记 $L_n=\operatorname{lcm}(1,\ldots,n)$，$D_n=\operatorname{den}R_n\mid L_n$。对素数 $p>\max(3,\sqrt n)$，写 $n=mp+s,\ 0\le s<p$，有
$$
pR_n\equiv 3H_m W_s\pmod p.
$$
确实 $pH_j$ 对 $j\le n$ 整，$k\ge p$ 的阶乘消失，$s<k<p$ 的二项式消失，余项用 $\binom nk\equiv\binom sk$ 和 $\lfloor(n-k)/p\rfloor=m$。

证明 $0\le s<p$ 中 $W_s\equiv0$ 仅 $O(p^{3/4})$ 个。取充分大素数，令 $8t\equiv9\bmod p,\ 3\le t\le p-2$。在 $2\le x\le p-2$ 仅 $t-1,t$ 两步可能不可逆。乘积 $T(x)T(x-1)$ 在 $9/8$ 可去，因为 $T(1/8)$ 首行 $(58/27,1/27,0)$，而 $9/8$ 处首行分子 $(-27/8,29/4,1/8)$ 左乘该矩阵为零。行列式中一阶零极相消，极限非零。先在有理数上合并两步再模 $p$，从 $t-1$ 到 $t+1$ 可逆。因此除了 $t$，从 2 起所有状态非零。

分段避开前两项和 $t$。同段三个零点 $s,s+h,s+k$ 迫使 $\det O_{h,k}(s)=0\bmod p$。乘以前 $k$ 步分母之积的平方得次数至多 $6k$ 的整多项式，按上述极限，其 $6k$ 次系数为 $\pm8^{2k}hk(k-h)/2$，模 $p$ 非零。每段按序将零点分成不交三元组，余至多两点。跨度 $k\le H$ 的组至多 $\sum_{k\le H}6k(k-1)=O(H^3)$ 个，长组至多 $p/H$ 个。取 $H=\lfloor p^{1/4}\rfloor$ 即证。

在 $X\le n<2X$，考察 $p\le n$。忽略 $p\le X^{2/3}$ 每项仅损失 $O(X^{2/3})$ 对数权重。较大素数中，$H_m$ 分子例外每项也仅损失 $O(X^{2/3})$，因为 $m\le2X^{1/3}$ 且 $\log\operatorname{num}H_m=O(m)$（用 $L_m$ 和 Chebyshev 界）。$W_s$ 例外总损失至多
$$
O\left(\sum_{p\le2X}(1+X/p)p^{3/4}\log p\right)=O(X^{7/4})
$$
（分段用 Chebyshev 界）。故损失超过 $X^{7/8}$ 的指标仅 $O(X^{7/8})$ 个。按二进区间合并，用素数定理夹逼得密度一上
$$
\log D_n=n+o(n),\qquad \log|D_nJ_n|=\log n!+n+o(n).
$$
$W_n$ 为整数，故 $\operatorname{den}(R_n/W_n)\ge D_n$。但本原余项还须除以 $\gcd(D_nW_n,D_nR_n)$。在上述集合上要使本原余项趋零，必须有 $\log\gcd(W_n,D_nR_n)\ge\log n!+n+o(n)$，而 $\log W_n=\log n!+o(n)$（正项 $k=n$ 与状态上界）。由于 $\gcd(D_n,D_nR_n)=1$，这不可能。故**本原余项也至少为 $\exp(n+o(n))$**，仍保留零密度例外。插入整数多项式 $w(z)$ 时各留数变成原留数乘 $w(-k)$ 再加 $w_{nk}w'(-k)$，仍由 $L_n$ 清分母。变化权重不自动继承递推与密度结论。

## 34D　参数消元【已证恒等式与障碍】

记 $E_j(z)=\sum_{\nu\ge0}(-z)^\nu/(\nu!(\nu+1)^{j+1})$。在 $|u|<1$ 展开 $e\int_0^1e^{-t}t^u\,dt=e\sum_{j\ge0}(-u)^jE_j(1)$，紧子圆盘用 $et^{-|u|}$ 控制。与 33C 上半积分相加得
$$
\mathcal G_{j-1}=eE_j(1)+(-1)^{j-1}e\Gamma^{(j)}(1)/j!,\quad j\ge1.
$$
令 $X=E_1(1)-\delta/e,\ Y=E_2(1)-\mathcal G_1/e$。于是 $X=\gamma$，而 $\Gamma(1+u)\Gamma(1-u)=\pi u/\sin\pi u$ 的二阶系数给出 $2Y-X^2=\pi^2/6$。代入 $X=r$ 只是原交点的代数后果。具体地，整数节点 $k+u$ 的上半积分是
$\sum_{j=0}^k(k+u)^{\underline j}+u(1+u)_k(\delta-u\mathcal G_1+O(u^2))$，
下半是 $e(1+u)_k\Gamma(1+u)$ 减去上半。故二阶以内任意固定有理线性差分只重组这些系数，没有给下半积分提供有限地方整性。这里 $(1+u)_k$ 为上升阶乘。

## 34E　隔离探索与对照【障碍】

对固定有理 $\theta$，$\log\operatorname{den}(H_n-\theta)\sim n$。上界来自 $L_n\operatorname{den}\theta$。固定 $K$，对 $n/(K+1)<p\le n$，充分大时 $p(H_n-\theta)\equiv H_{\lfloor n/p\rfloor}\not\equiv0$，因只有有限个非零有理数。用素数定理再令 $K\to\infty$。因此若整函数 $E$ 在充分大整数上取非零整数且 $E(n)(H_n-\theta)$ 为整数，则其指数型至少为 1。有限和 $\sum c_k/\Gamma(z-k)$ 在正整数上趋零，亦不能满足。该障碍覆盖 $1/2$，对 $\sqrt2,\sqrt[3]2$ 两个整性条件已直接迫使参数有理。34C 以任一上述非零常数替代 $\gamma$ 仍满足状态证明，故不能据此判断无理性。34A、B 的整数投影只对有理参数定义，34D 反射消元本身没有排除任何代入值。

## 34R　复核与决策

[精确脚本](check34.py)与[预期输出](check34.txt)检验有限范围内的投影整除链、相邻与六数公因子、留数、递推和素数区间。两步矩阵在 $9/8$ 的行列式精确为 $-49/23409$。脚本不证明密度极限。

**第 35 轮建议（开放）。** 集中研究单行。令 $c_N=\gcd(B_N,U_N)$，对固定本原投影，用
$$
\frac{|Z_N|}{\gcd(Z_N,Z_{N+1})}
$$
定位相邻行未共享的因子，并先扣除 Euler 行内容带来的贡献。只计入能在估计 $|Z_N|$ 前由数位或同余独立保证的除子。若依赖事后分解 $Z_N$ 或要求六数统一整除，则停止该方案。34C 如要重启，应给出零密度子列的独立选择法，或证明新权重改变了模零点或实端状态估计。

**Open Math OS 执行记录。** 首波六组中 Kimi 完成 A、D，Mistral 完成隔离 E。DeepSeek 两组只到送达即停，GLM 多行组长时间未提交终稿后停止。定向复审三组中 Mistral 完成实端递推审查，Kimi 完成相邻公因子与奇点审查，GLM 模计数组未交终稿后停止。共五组交付，四组停止。未采用中断组结论。主控完成六数格基、密度论证和本原下界。Kimi 提醒合并步骤不保证中间状态非零，故证明跳过该点。未使用闭源子代理，未进行 Lean 形式化或外部同行评审。
