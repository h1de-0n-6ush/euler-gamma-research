> 中文 | [English](en/gamma33.md)

# 第 33 轮　递推混合线性形式与跨地方算术传递

**本轮未证明欧拉–马歇罗尼常数 $\gamma$ 的无理性或超越性。** 本轮承接第 30–32 轮，实施战略路线调整：不再继续修补高度受阻的平衡双点联合 Padé，而是围绕 Aptekarev 三阶递推序列 $(p_n,q_n,s_n)$、Euler 阶乘级数 $U_p=\sum_{j\ge 0}(-1)^j j!$ 与 Stirling 阶乘塔，系统建立跨地方算术桥梁与全局整数线性形式。全部并行探索与独立对抗审查均严格在 **Open Math OS 平台** 上使用异构模型执行（`DeepSeek V4.1 Flash`、`Kimi K3.1 Pro`、`GLM 5.4`、`Mistral 5 Flash`，默认 `standard / high`，未使用任何闭源子代理或 Ultramath 群组）。以下所有结论均严格按五类标准分级，不主张未经外部同行评审确认的国际优先权。

## 成果总览与五类分级

| 编号 | 核心结论 | 五类分级 | 内部/外部依赖 |
|---|---|---|---|
| **33A.1** | 全素数 Aptekarev–Euler 阶乘平方桥接 $q_nU_p-s_n=(-1)^n(n!)^2\sum_{k=0}^n(-1)^k\binom nk\binom{n+k}{k}\mathscr A_p(k-n-1)\in(n!)^2\mathbb Z_p$（双路独立初等证明 + 纯有限整数式 $s_n=\sum\binom nk^2(n+k)!T_{n-k}$） | **已证定理** | [30D](gamma30.md) 显式和 |
| **33A.2** | 自包含二维正积分证出 $p_n/q_n\to\gamma$ 与 $s_n/q_n\to\delta$；$p$-进归一化数位律 $R_{n,p}\equiv R_{n\bmod p,p}\pmod p$（$p=3$ 精确 $v_3=2v_3(n!)$、$p=2$ 奇偶律）及 $(3,4)$ 单位条件必要性反例 | **已证定理 / 反例或障碍** | 33A.1, [32E](gamma32.md) |
| **33B.1** | 消去 $e$ 恒等式、$3\times 3$ 行列式表示 $Z_{ij,N}=\det[v_i;v_j;(aB_N,bB_N,bU_N)]$ 及三连指标对 $\{(n,n+1),(n,n+2),(n+1,n+2)\}$ 无条件严格非零定理 | **已证定理** | [30D](gamma30.md) Casorati 行列式 |
| **33B.2** | Casorati–积分精确恒等式与三类相邻子式无条件精确渐近（$D_{n,n+1}\sim\frac{4}{\pi e^{3/4}}16^n(n!)^4$ 等）；$\gamma=a/b$ 下纯子式形式指数衰减 $|E_n|\le\exp(-2n\log 2-\sqrt{2n}+O(\log n))\to 0$ | **已证定理 / 条件性定理** | 33B.1, 33D.1, [30D](gamma30.md) |
| **33B.3–33B.4** | 同号无抵消（$T_1<0,T_2<0$）、保证 33A+33D 除子净高度账本（最优配比 $N\approx j/2$ 处净差 $+\frac32 j\log j+O(i+j)$；对 $(n,n+1)$ 为 $+\frac32 n\log n+O(n)$）、$\min(V_1,V_2)\le V_2$ 条件性上界及一般融合门槛 $|\delta-U/B|\ll 4^{-n}B^{-2}$ | **反例或障碍 / 条件性定理** | 33A.1, 33B.1–33B.2, [30F](gamma30.md) |
| **33C.1** | 实端 $\mathscr A_\infty(x)=e\Gamma(x+1,1)$ 与 $p$-进端 $\mathscr A_p(x)=\sum x^{\underline j}$ 的全阶 Stirling 塔精确镜像、全阶 $p$-进导数整性 $\mathscr A_p^{(m)}(x)/m!\in\mathbb Z_p$ 及共同一步递推 $\mathscr A(x)-B_n(x)=x^{\underline{n+1}}\mathscr A(x-n-1)$ | **已证定理** | 自包含 |
| **33C.2** | 全阶生成函数精确消去 $u(1+u)_k\cdot\frac{(-1)^kn!}{\prod(k+u-r)}=\frac{n!}{(n-k)!\prod(1-u/a)}$：构造任意阶 $m\ge 0$ 下三角满秩镜像形式 $L_n^{(m)}$（分母整除 $L_n^{\max(m-1,0)}$，$m=0,1$ **纯整数**；实端 Legendre 对数积分，$p$-进端 $(n!)^2\mathbb Z_p$） | **已证定理** | 33C.1 |
| **33C.3** | $(m+2)$ 重 $\Delta^N$ 作用 $\mathscr A[r_0,\dots,r_{m+1}]$ 与 **[30E-I](gamma30.md)** 逐项恒等（给出 $(N!)^{m+2}\mathbb Z_p$ 的纯初等望远镜证明），及 $m=1$ 纯整数 Double-$\Delta$（$(n!)^3\mathbb Z_p$、零 $L_n$ 分母）与 [32B](gamma32.md) 秩界对比 | **已证定理** | 33C.1, [30E](gamma30.md), [32B](gamma32.md) |
| **33D.1–33D.2** | $R_n=P_n-3H_nQ_n\in\mathbb Z$、全指标对 $(n!)^2\mid g_{n,m}$ 与 $m!(n!)^2\mid S_{n,m}$、相邻素数精确律（$\ell\mid n+1,\ell\ne 3\Rightarrow v_\ell(g)=2v_\ell(n!)$；$3\mid n+1\Rightarrow 3(n!)^2\mid g$）、周期 4 奇偶律 $R_n\equiv\binom{n+1}{2}\pmod 2$（一切偶 $n\ge 4$ 有 $2(n!)^2\mid g$，$n=0,2$ 为唯一偶数例外）、Smith 规范型 Casorati 整除上界与非平衡 32A 本原检验 | **已证定理 / 数值证据** | 33A.1, [30D](gamma30.md), [32E](gamma32.md) |
| **33E** | 零历史干净室：错排–Newton 级数（$D_k=!k$、形式导数部分和 $S_N$ 最简高度 $N\log N+O(N)$ 发散、精确 Borel 和 $=\gamma$）及周期歧义反例 $F_\tau(x)=\Gamma(1+x)+\frac{\gamma-\tau}{2\pi}\sin(2\pi x)$（$\tau\in\{\frac12,\sqrt2,2^{1/3}\}$） | **已证定理 / 反例或障碍** | 自包含（零历史） |

---

## 33A　Aptekarev–Euler 全素数跨地方桥接

沿用 [30D](gamma30.md) 记号：对 $n\ge 0$，Aptekarev 递推的三组整数解满足
$$
q_n=\sum_{k=0}^n\binom nk^2(n+k)!,\qquad
p_n=\sum_{k=0}^n\binom nk^2(n+k)!(H_{n+k}+2H_{n-k}-2H_k),
$$
$$
s_n=-n!\sum_{k=0}^n p_{n,k}\sum_{r=0}^n(-1)^r\binom nr\widetilde J_{r,k},\qquad
I_n:=\int_0^1\!\!\int_0^1 e^{1-xy}\bigl(x(1-x)y(1-y)\bigr)^n\,dx\,dy=(e\gamma+\delta)q_n-ep_n-s_n,
$$
其中 $p_{n,k}=(-1)^k\binom nk\binom{n+k}{k}=\binom nk\binom{-n-1}{k}$，$A_m=\sum_{j=0}^m m^{\underline j}$，$D_k=\sum_{\ell=1}^k\frac{k!A_{\ell-1}}{\ell!}$，$\widetilde J_{r,k}=\frac{A_r-A_k}{r-k}\ (r\ne k)$，$\widetilde J_{k,k}=D_k$。对任意素数 $p\ge 2$，令 $U_p:=\sum_{\ell=0}^\infty(-1)^\ell\ell!\in\mathbb Z_p$ 及 $\mathscr A_p(x):=\sum_{j=0}^\infty x^{\underline j}\ (x\in\mathbb Z_p)$。

### 定理 33A.1（全素数阶乘平方桥接与纯有限整数公式）【已证定理】

对**一切素数 $p\ge 2$** 与**一切整数 $n\ge 0$**，成立
$$
q_nU_p-s_n=(-1)^n(n!)^2\sum_{k=0}^n(-1)^k\binom nk\binom{n+k}{k}\mathscr A_p(k-n-1)\in(n!)^2\mathbb Z_p.
$$
此外，记截断交错阶乘和 $T_m:=\sum_{\ell=0}^{m-1}(-1)^\ell\ell!$（$T_0=0$），则 $s_n$ 满足纯有限整数恒等式
$$
s_n=\sum_{k=0}^n\binom nk^2(n+k)!\,T_{n-k}\qquad(\forall n\ge 0).
$$

**证明（路一：$p$-进差商核）。** 对 $j\ge 1$ 有多项式望远镜恒等式
$$
x^{\underline j}-y^{\underline j}=(x-y)\sum_{\substack{a,b\ge 0\\a+b=j-1}}x^{\underline a}(y-a-1)^{\underline b}.
$$
因连续 $m$ 个整数之积必被 $m!$ 整除，对一切 $x,y\in\mathbb Z_p$ 有 $a!b!\mid x^{\underline a}(y-a-1)^{\underline b}$ 且 $\max(a,b)\ge\lfloor(j-1)/2\rfloor$，故双级数 $\mathscr K_p(x,y):=\sum_{a,b\ge 0}x^{\underline a}(y-a-1)^{\underline b}$ 在 $\mathbb Z_p^2$ 上一致收敛且连续，满足 $\mathscr A_p(x)-\mathscr A_p(y)=(x-y)\mathscr K_p(x,y)$（从而 $\mathscr A_p'(x)=\mathscr K_p(x,x)$）。在整数 $k\ge 0$ 处，对角值仅保留 $0\le a\le k$：$a<k$ 给出 $\sum_{a=0}^{k-1}k^{\underline a}A_{k-a-1}=D_k$，$a=k$ 给出 $k!\sum_{b\ge 0}(-1)^{\underline b}=k!U_p$，即 $\mathscr K_p(r,k)=\widetilde J_{r,k}+\mathbf 1_{r=k}\,k!U_p$（$0\le r,k\le n$）。应用有限差分恒等式
$$
\sum_{r=0}^n(-1)^r\binom nr r^{\underline a}=
\begin{cases}
0,&a<n\ (\text{次数}<n),\\
(-1)^n n!,&a=n\ (\text{仅 }r=n\text{ 贡献}),\\
0,&a>n\ (\text{逐项为零}),
\end{cases}
$$
由一致收敛性逐项求和得 $\sum_{r=0}^n(-1)^r\binom nr\mathscr K_p(r,k)=(-1)^n n!\mathscr A_p(k-n-1)$。代入 $s_n=-n!\sum_{k=0}^n p_{n,k}\sum_{r=0}^n(-1)^r\binom nr\widetilde J_{r,k}$ 并注意到 $n!p_{n,k}(-1)^k\binom nk k!=\binom nk^2(n+k)!$ 即得第一式（含 $n=0$：$U_p=\mathscr A_p(-1)$）。

**证明（路二：纯有限多项式）。** 置 $B_n(x):=\sum_{j=0}^n x^{\underline j}$ 与 $L_n(x,y):=\frac{B_n(x)-B_n(y)}{x-y}=\sum_{a+b\le n-1}x^{\underline a}(y-a-1)^{\underline b}$。对 $0\le r,k\le n$，因 $B_n(r)=A_r$ 且对角 $a=k$ 截断至 $0\le b\le n-k-1$，立得 $L_n(r,k)=\widetilde J_{r,k}+\mathbf 1_{r=k}\,k!T_{n-k}$。由于 $\deg_x L_n\le n-1$，其 $n$ 阶差分恒为零，故 $\sum_{r=0}^n(-1)^r\binom nr\widetilde J_{r,k}=-(-1)^k\binom nk k!T_{n-k}$，乘以 $-n!p_{n,k}$ 求和即得第二式 $s_n=\sum_{k=0}^n\binom nk^2(n+k)!T_{n-k}$。再由 $U_p-T_m=\sum_{\ell=m}^\infty(-1)^\ell\ell!=(-1)^m m!\mathscr A_p(-m-1)$（取 $m=n-k$）立得第一式。$\square$

### 推论 33A.2（双端极限、归一化数位律与 $(3,4)$ 反例）【已证定理 / 反例或障碍】

1. **实端自包含正积分与极限：** 由下文定理 33C.2（$m=0$）配合 shifted-Legendre Rodrigues 公式 $n!P_n^*(1+t)=\frac{d^n}{dt^n}(t^n(1+t)^n)$ 分部积分 $n$ 次，再以 Gamma 积分展开 $(n+j)!$，得严格正二重积分
   $$
   q_n\delta-s_n=\sum_{j=0}^n\binom nj(n+j)!\int_0^\infty\frac{e^{-t}t^n}{(1+t)^{j+1}}\,dt
   =\int_0^\infty\!\!\int_0^\infty e^{-(s+t)}\frac{s^nt^n(1+s+t)^n}{(1+t)^{n+1}}\,ds\,dt>0.
   $$
   对 $n\ge 2$，仅保留 $j=0$ 项已得 $q_n\delta-s_n>\frac{n!(n-1)!}{4}>e\cdot 16^{-n}\ge I_n$，从而 $p_n-\gamma q_n=e^{-1}((q_n\delta-s_n)-I_n)>0$ 对**全部 $n\ge 1$** 成立（$n=1$ 处 $2-3\gamma>0$）。鞍点位于 $(s_*,t_*)\approx(2n,\sqrt{2n})$（初等分解 $s\ge\frac32 n$ 与 $s<\frac32 n$ 亦立得 $q_n\delta-s_n\le C(2n)!e^{-c\sqrt n}$），而 $q_n\sim e^{-3/8}\frac{(2n)!e^{\sqrt{2n}}}{\sqrt{2\pi}(2n)^{1/4}}$（`33R-1` 补全精确前因子 $e^{-3/8}$），故不依赖外部渐近文献即自包含推出
   $$
   \frac{s_n}{q_n}\longrightarrow\delta,\qquad \frac{p_n}{q_n}\longrightarrow\gamma\qquad(\text{于 }\mathbb R,\ \text{精确误差 }\exp(-2\sqrt{2n}+O(\log n))).
   $$
2. **$p$-进归一化数位律：** 记 $R_{n,p}:=(q_nU_p-s_n)/(n!)^2=(-1)^n\sum_{k=0}^n p_{n,k}\mathscr A_p(k-n-1)\in\mathbb Z_p$。写 $n=n_0+pn'$、$k=k_0+pk'$（$0\le n_0,k_0<p$）。由广义 Lucas 同余得 $p_{n,k}=\binom nk\binom{-n-1}{k}\equiv p_{n_0,k_0}p_{n',k'}\pmod p$，而 $\mathscr A_p(x)\bmod p$ 仅依赖 $x\bmod p$，且 $\sum_{k'=0}^{n'}p_{n',k'}=(-1)^{n'}$，于是对**全部素数 $p\ge 2$ 与全部 $n\ge 0$** 成立
   $$
   R_{n,p}\equiv R_{n\bmod p,p}\pmod p.
   $$
   * **$p=3$ 精确估值：** 直接算得 $(R_{0,3},R_{1,3},R_{2,3})\equiv(2,2,1)\pmod 3$ 全非零，故对**一切 $n\ge 0$** 精确成立 $v_3(q_nU_3-s_n)=2v_3(n!)$。
   * **$p=2$ 奇偶律：** $R_{0,2}=U_2\equiv 0$、$R_{1,2}=3U_2-1\equiv 1\pmod 2$，故 $R_{n,2}\equiv n\pmod 2$。
3. **跨地方有理比值与 $(3,4)$ 反例：** 记 $Q_n=q_n/n!\in\mathbb Z$，则 $v_p(U_p-s_n/q_n)=v_p(n!)+v_p(R_{n,p})-v_p(Q_n)\ge v_p(n!)-v_p(Q_n)$。由 [32E](gamma32.md) 知 $Q_n\equiv Q_{n\bmod p}\pmod p$ 且 $Q_0=1$，故凡 $p\mid n$ 或 $p\nmid Q_{n\bmod p}$ 均有 $v_p(U_p-s_n/q_n)\ge v_p(n!)$，从而沿 $p\mid n$ 同一有理序列同时满足 $s_n/q_n\to\delta\ (\mathbb R)$ 与 $s_n/q_n\to U_p\ (\mathbb Q_p)$。**反例（不可去掉单位条件）：** 在 $(p,n)=(3,4)$ 处，$Q_4=6201$ 满足 $v_3(Q_4)=2$、$v_3(R_{4,3})=0$，故 $v_3(U_3-s_4/q_4)=1+0-2=-1<1=v_3(4!)$。$\square$

---

## 33D　递推子式最大公因数、周期 4 奇偶律与非平衡 32A 诊断

对 $0\le n<m$，定义三个整数 $2\times 2$ 子式
$$
D_{n,m}:=p_nq_m-p_mq_n,\qquad P_{n,m}:=p_ns_m-p_ms_n,\qquad S_{n,m}:=q_ns_m-q_ms_n,\qquad g_{n,m}:=\gcd(D_{n,m},P_{n,m},S_{n,m}).
$$
沿用 $Q_n=q_n/n!\in\mathbb Z$、$P_n=p_n/n!\in\mathbb Q$、$T_{n,k}=\binom nk^2(n+k)!/n!\in\mathbb Z$。

### 定理 33D.1（$R_n$ 整性与全指标对子式阶乘平方整除）【已证定理】

1. 对一切 $n\ge 0$，$R_n:=P_n-3H_nQ_n=\sum_{k=0}^n T_{n,k}\bigl[(H_{n+k}-H_n)+2(H_{n-k}-H_n)-2H_k\bigr]\in\mathbb Z$（三项各自逐项整除：$(n+1)\cdots(n+k)\mid T_{n,k}$，$n^{\underline k}=k!\binom nk\mid T_{n,k}$，$k!\mid T_{n,k}$）。
2. 对**一切** $0\le n<m$：
   $$
   D_{n,m}=n!m!\bigl(3(H_n-H_m)Q_nQ_m+R_nQ_m-R_mQ_n\bigr)\in(n!)^2\mathbb Z,
   $$
   $$
   S_{n,m}=q_m(q_nU_p-s_n)-q_n(q_mU_p-s_m)\in m!(n!)^2\mathbb Z,\qquad
   P_{n,m}=p_n(s_m-q_mU_p)-p_m(s_n-q_nU_p)+D_{n,m}U_p\in(n!)^2\mathbb Z,
   $$
   因而对**全部** $0\le n<m$ 成立 $(n!)^2\mid g_{n,m}$。
3. **Smith 规范型与 Casorati 上界：** 令 $M_n=\begin{pmatrix}p_n&q_n&s_n\\p_{n+1}&q_{n+1}&s_{n+1}\end{pmatrix}$，其 Smith 不变量 $\sigma_1\mid\sigma_2$ 满足 $\sigma_1=\gcd(p_n,q_n,s_n,p_{n+1},q_{n+1},s_{n+1})$、$\sigma_1\sigma_2=g_{n,n+1}$。对 Casorati 矩阵 $C_n$ 施行单模变换 $UM_nV=\operatorname{diag}(\sigma_1,\sigma_2)$ 时，第三行 $(p_{n+2},q_{n+2},s_{n+2})V$ 仍被 $h_{n+2}^{(3)}:=\gcd(p_{n+2},q_{n+2},s_{n+2})$ 整除（不需假设 $g,h$ 互素），结合 [30D](gamma30.md) 精确行列式 $|\det C_n|=((n+1)!)^2(n!)^2(16n+17)$ 立得
   $$
   g_{n,n+1}\cdot\gcd(p_{n+2},q_{n+2},s_{n+2})\,\Big|\,((n+1)!)^2(n!)^2(16n+17)\qquad(\forall n\ge 0).
   $$

**证明要点。** 在 (2) 中，因 $\frac{m!}{n!}(H_n-H_m)=-\sum_{j=n+1}^m\frac{m!/n!}{j}\in\mathbb Z$，故 $D_{n,m}\in(n!)^2\mathbb Z$；对任意素数 $p$，由定理 33A.1 得 $q_rU_p-s_r=(r!)^2R_{r,p}$，且 $m!\mid q_m$ 与 $m!(n!)^2\mid q_n(m!)^2$（商为 $(m!/n!)Q_n\in\mathbb Z$）给出 $S_{n,m}\in m!(n!)^2\mathbb Z_p$；同理 $P_{n,m}\in(n!)^2\mathbb Z_p$。对一切素数成立即回推至 $\mathbb Z$。$\square$

### 定理 33D.2（相邻子式的精确素数结构与周期 4 奇偶律）【已证定理】

记 $A_n:=D_{n,n+1}/(n!)^2=-3Q_nQ_{n+1}+(n+1)(R_nQ_{n+1}-R_{n+1}Q_n)\in\mathbb Z$。则对一切 $n\ge 0$：
1. **$\ell\mid(n+1)$ 且 $\ell\ne 3$：** 因 $Q_n\equiv Q_{\ell-1}\equiv 1\pmod\ell$ 且 $Q_{n+1}\equiv 1\pmod\ell$，故 $A_n\equiv -3\not\equiv 0\pmod\ell$，从而精确成立
   $$
   v_\ell(g_{n,n+1})=v_\ell(D_{n,n+1})=2v_\ell(n!).
   $$
2. **$3\mid(n+1)$（即 $n\equiv 2\pmod 3$）：** $3\mid A_n$；又 $m=n+1\ge 3$ 被 $3$ 整除，由 $p_r=3Q_r(r!H_r)+r!R_r$ 知 $3\mid p_m$ 且 $3\mid q_m$，代入 (33D.1) 的 $p=3$ 展开式立得 $3\mid P_{n,n+1}/(n!)^2$ 与 $3\mid S_{n,n+1}/(n!)^2$，故对一切 $n\equiv 2\pmod 3$ 均有 $3(n!)^2\mid g_{n,n+1}$。
3. **周期 4 奇偶律与偶数指标额外因子 $2$：** 对一切 $n\ge 0$ 成立
   $$
   R_n\equiv\binom{n+1}{2}\equiv\begin{cases}1\pmod 2,&n\equiv 1,2\pmod 4,\\0\pmod 2,&n\equiv 0,3\pmod 4,\end{cases}
   \qquad A_n\equiv n\pmod 2.
   $$
   因而对一切偶数 $n\ge 4$ 均有 $2(n!)^2\mid g_{n,n+1}$；而 $n=0$（$g_{0,1}=1$）与 $n=2$（$g_{2,3}/(2!)^2=3$，$P_{2,3}/4$ 为奇数）是**仅有的两个偶数例外**。

**证明要点。** 模 $2$ 约化 $R_n\equiv\sum_{k=1}^n\sum_{j=1}^k T_{n,k}/(n+j)\pmod 2$。若 $n$ 为偶：$k=1$ 给 $n^2\equiv 0$，$k=2$ 给 $\binom n2^2(2n+3)\equiv\binom n2$，$k=3$ 中 $j\ne 2$ 保留偶因子 $n+2$ 而 $j=2$ 保留偶因子 $\binom n3$（$v_2\binom n3=v_2(n)+v_2(n-2)-1\ge 1$），$k\ge 4$ 至少含两个偶因子，故 $R_n\equiv\binom n2\pmod 2$。若 $n$ 为奇：$k=1$ 给 $1$，$k=2$ 仅 $j=1$ 给 $\binom n2$，$k\ge 3$ 至少含两个偶因子，故 $R_n\equiv 1+\binom n2\equiv\binom{n+1}{2}\pmod 2$。合并得 $R_n+R_{n+1}\equiv 1\pmod 2$（偶 $n$），故 $A_n\equiv 1+(n+1)(R_n+R_{n+1})\equiv n\pmod 2$。当 $r\ge 4$ 时 $v_2(r!)=r-s_2(r)>\lfloor\log_2 r\rfloor$ 使 $2\mid r!H_r$，从而 $2\mid p_r$；再结合 $U_2\equiv 0\pmod 2$ 与 $2\mid q_n,q_{n+1}$（$n\ge 2$），在偶 $n\ge 4$ 时三子式归一化值全为偶。$\square$

**注记 33D.3（定向非平衡 32A 本原形式检验）【数值证据】。** 沿用 [32A](gamma32.md) 与 [30A](gamma30.md) 统一本原指标 $\mathcal L_n^{\mathrm{prim}}$，对 $u+v=12$（[check33.py](check33.py)）及 $u+v=14$（$u\in\{1,2,3,5,7,9,11,13\}$）的非平衡双点联合 Padé 逐项复算显示：尽管 $u<v$ 时 $|R_{\infty,n}(1)-R_{0,n}(1)|/(v!)^2$ 可小于 $1$，但这仅因 $A_n(1)$ 不共享 $(v!)^2$ 整除；真正的本原丢番图形式始终满足 $\log\mathcal L_n^{\mathrm{prim}}\in[55.2,322.4]$（$u+v=14$）及 $\mathcal L_n^{\mathrm{prim}}>10^{20}$（$u+v=12$），确认非平衡分配无法绕开 32A 高度障碍。

---

## 33B　消去 $e$、全局整数 $Z_{ij,N}$ 与精确高度–整除账本

固定有理数 $r=a/b$（$b\ge 1,\gcd(a,b)=1$）及递推指标 $0\le i<j$。引入第 30–31 轮的 Euler Padé 序列 $B_N=\sum_{k=0}^N k!\binom Nk^2\in\mathbb Z_{\ge 1}$ 与 $U_N\in\mathbb Z$（满足 $B_N\delta-U_N=N!\int_0^1 e^{1-1/t}\frac{(1-t)^N}{t}\,dt\sim\sqrt\pi N^{1/4}N!e^{-2\sqrt N}>0$ 与 $B_NU_p-U_N\in(N!)^2\mathbb Z_p$），构造共同全局整数
$$
Z_{ij,N}:=bD_{ij}U_N-B_N(bP_{ij}-aS_{ij})\in\mathbb Z.
$$

### 定理 33B.1（消去 $e$ 恒等式与三连指标对无条件严格非零）【已证定理】

1. 对任意 $r\in\mathbb Q$ 与 $0\le i<j$，消去 $e$ 精确成立
   $$
   D_{ij}\bigl(\delta+e(\gamma-r)\bigr)-(P_{ij}-rS_{ij})=(p_i-rq_i)I_j-(p_j-rq_j)I_i,
   $$
   从而在假设 $\gamma=r=a/b$ 下，$Z_{ij,N}$ 具有双端精确分解：
   $$
   Z_{ij,N}=bD_{ij}(U_N-B_N\delta)+B_N\bigl[(bp_i-aq_i)I_j-(bp_j-aq_j)I_i\bigr]\qquad(\text{于 }\mathbb R),
   $$
   $$
   Z_{ij,N}=bD_{ij}(U_N-B_NU_p)+B_N\bigl[(bp_i-aq_i)(q_jU_p-s_j)-(bp_j-aq_j)(q_iU_p-s_i)\bigr]\qquad(\text{于 }\mathbb Z_p,\ \forall p).
   $$
2. 对**一切** $n\ge 0$、**一切** $N\ge 0$ 与**一切** $r=a/b\in\mathbb Q$（不需假设 $\gamma=r$），三个整数
   $$
   Z_{n,n+1,N},\qquad Z_{n,n+2,N},\qquad Z_{n+1,n+2,N}
   $$
   **至少其一非零**（绝不同时为零；注意单个 $Z_{ij,N}$ 仍可为零，如 `33R-1` 所指 $n=0,N=0,r=0$ 时 $Z_{0,1,0}=0$）。

**证明。** 将 $I_k=(e\gamma+\delta)q_k-ep_k-s_k$ 代入 $(p_i-rq_i)I_j-(p_j-rq_j)I_i$ 直接展开即得 (1) 中实端式；$p$-进式由 $bP_{ij}-aS_{ij}=bD_{ij}U_p-[(bp_i-aq_i)(q_jU_p-s_j)-(bp_j-aq_j)(q_iU_p-s_i)]$ 恒等成立。对于 (2)，沿第三行展开 $3\times 3$ 行列式给出精确恒等式
$$
Z_{ij,N}=\det\begin{pmatrix}p_i&q_i&s_i\\p_j&q_j&s_j\\aB_N&bB_N&bU_N\end{pmatrix}.
$$
设 $v_k=(p_k,q_k,s_k)$、$w=(aB_N,bB_N,bU_N)$。因 [30D](gamma30.md) 证得 $\det[v_n;v_{n+1};v_{n+2}]=-((n+1)!)^2(n!)^2(16n+17)\ne 0$，三个叉积 $v_n\times v_{n+1},v_n\times v_{n+2},v_{n+1}\times v_{n+2}$ 为可逆 $3\times 3$ 矩阵的伴随列向量，从而在 $\mathbb Q^3$ 中线性无关。若三个 $Z_{ij,N}$ 全为零，则 $w$ 与三个线性无关向量全正交，迫使 $w=0$，与 $bB_N\ge 1$ 矛盾。$\square$

### 定理 33B.2（三类相邻子式的精确闭式渐近与纯子式形式指数衰减）【已证定理 / 条件性定理】

1. **Casorati–积分精确恒等式与三类子式精确渐近【已证定理】：** 将 Casorati 行列式第三列 $s_k$ 经初等列变换替换为 $-I_k=ep_k-(e\gamma+\delta)q_k+s_k$，沿第三列展开得对一切 $n\ge 0$ 恒成立
   $$
   I_nD_{n+1,n+2}-I_{n+1}D_{n,n+2}+I_{n+2}D_{n,n+1}=((n+1)!)^2(n!)^2(16n+17).
   $$
   同时恒有精确代数式 $S_{ij}=eD_{ij}+q_jI_i-q_iI_j$ 与 $P_{ij}=(e\gamma+\delta)D_{ij}+p_jI_i-p_iI_j$。**仅需**一阶上界 $|p_k-\gamma q_k|=O((2k)!k^{-1/4}e^{-\sqrt{2k}})$（Aptekarev 2009 定理 1，或推论 33A.2 二维正积分的 Laplace 展开）与 $q_k\sim e^{-3/8}\frac{(2k)!e^{\sqrt{2k}}}{\sqrt{2\pi}(2k)^{1/4}}$——完全无需差值相消的二阶展开——立得 $|D_{n,n+2}|=O((2n)!(2n+4)!n^{-1/2})$ 与 $|D_{n,n+1}|=O((2n)!(2n+2)!n^{-1/2})$；配合 [30D](gamma30.md) 精确渐近 $I_n=\frac{\pi e^{3/4}}{4}16^{-n}n^{-1}(1+O(n^{-1}))$，第二、三项相对右端分别为 $O(n^{-3/2})$ 与 $O(n^{-7/2})$，从而**无条件推出全部三类相邻子式的精确渐近**（含 $D_{n,n+1}>0$ 与无子式抵消保证）：
   $$
   D_{n,n+1}=\frac{4}{\pi e^{3/4}}16^n(n!)^4\bigl(1+O(n^{-1})\bigr),\quad
   S_{n,n+1}=\frac{4e^{1/4}}{\pi}16^n(n!)^4\bigl(1+O(n^{-1})\bigr),\quad
   P_{n,n+1}=\frac{4(e\gamma+\delta)}{\pi e^{3/4}}16^n(n!)^4\bigl(1+O(n^{-1})\bigr).
   $$
2. **纯子式形式（$N=0$）的条件性指数衰减与剩余整除反例【条件性定理 / 反例或障碍】：** 记 $Q_n^{\mathrm{new}}:=bD_{n,n+1}/g_{n,n+1}\in\mathbb Z$、$P_n^{\mathrm{new}}:=(bP_{n,n+1}-aS_{n,n+1})/g_{n,n+1}\in\mathbb Z$。若假设 $\gamma=a/b$，则由 $(n!)^2\mid g_{n,n+1}$ 与上述估计立得
   $$
   \bigl|Q_n^{\mathrm{new}}\delta-P_n^{\mathrm{new}}\bigr|=|E_n|:=\frac{\bigl|(bp_n-aq_n)I_{n+1}-(bp_{n+1}-aq_{n+1})I_n\bigr|}{g_{n,n+1}}
   \le\exp\bigl(-2n\log 2-\sqrt{2n}+O(\log n)\bigr)\longrightarrow 0.
   $$
   *(注：由此可再证“$\gamma,\delta$ 至少其一无理”；但 $\log|Q_n^{\mathrm{new}}|\le 2n\log n+O(n)$ 而 $-\log|E_n|\asymp n$，有理逼近质量仅 $O(1/\log n)\to 0$。此外，`33B`（Kimi）给出**剩余整除反例**：除以 $g_{n,n+1}$ 后并不普遍残留 $n!/L_n$ 整除——在 $n=4,r=0,p=2$ 处 $Q_4^{\mathrm{new}}=10777271$、$P_4^{\mathrm{new}}=23336911$ 均为奇数而 $2\mid U_2$，故 $v_2(Q_4^{\mathrm{new}}U_2-P_4^{\mathrm{new}})=0<1=v_2(4!/L_4)$，其成因正是定理 33D.2 证出的偶指标 $g_{4,5}/(4!)^2$ 额外因子 $2$ 消耗了该次估值。)*

### 定理 33B.3（同号无抵消与三层高度–整除账本障碍）【已证障碍 / 条件性定理】

设 $\gamma=a/b$。
1. **同号无抵消：** 由推论 33A.2 与定理 33B.2(1) 有 $p_n-\gamma q_n>0$、$D_{n,n+1}>0$ 且 $(p_n-\gamma q_n)/I_n$ 严格递增（对全部充分大 $n$ 严格成立，且 [check33.py](check33.py) 已逐项认证 $1\le n\le 25$），同时 $U_N-B_N\delta<0$ 对一切 $N\ge 0$ 成立。因此在定理 33B.1(1) 的实端分解 $Z_{ij,N}=T_1+T_2$ 中，两项**恒同为负号**（$T_1<0$ 且 $T_2<0$），对任意 $N\ge 0$ 均**不可能发生实端相消**，故 $|Z_{ij,N}|=|T_1|+|T_2|\ge\max(|T_1|,|T_2|)$。
2. **三层高度–整除净账本（严格区分无条件与条件性界）：**
   * **层一（已证 33A+33D 保证除子，无条件障碍）：** 利用已证整除 $(i!)^2\mid D_{ij}$、$(N!)^2\mid(U_N-B_NU_p)$、$(i!)^2\mid(q_iU_p-s_i)$、$(j!)^2\mid(q_jU_p-s_j)$ 及 $(k!/L_k)\mid\gcd(p_k,q_k)$，保证局部 $p$-进除子对数精确为 $\log\mathcal D_{\mathrm{guar}}(i,j,N)=2i\log i+\min(2N\log N,\,j\log j)+O(i+j+N)$。对相邻指标 $(n,n+1)$，由定理 33B.2(1) 有 $\log|T_1|=4n\log n+N\log N+O(n+N)$，从而保证净余量为
     $$
     \operatorname{NET}_{\mathrm{guar}}(n,n+1,N):=\log|Z_{n,n+1,N}|-\log\mathcal D_{\mathrm{guar}}(n,n+1,N)
     \ge 2n\log n+N\log N-\min(2N\log N,\,n\log n)+O(n+N).
     $$
     在此具体保证除子下，$N$ 从 $0$ 增至 **$N\approx n/2$** 时净余量由 $2n\log n$ 降至极小值 **$+\frac32 n\log n+O(n)\to+\infty$**（一般 $1\le i<j$ 下最优 $N\approx j/2$，净余量 $+\frac32 j\log j+O(i+j)$），随后随 $N\log N$ 攀升。
   * **层二（不依赖未证 $\gcd$ 上界的无条件 $\min(V_1,V_2)\le V_2$ 天花板）：** 若允许 $D_{ij}$ 意外共享任意额外素因子而仅用 $\min(V_{1,p},V_{2,p})\le V_{2,p}$，结合 [30D](gamma30.md) 已证上界 $\log\gcd(p_j,q_j)\le 2j\log j+O(j)$，仍有 $\log\min(V_1,V_2)\le 2i\log i+2j\log j+O(i+j)$，从而无条件留下 $\operatorname{NET}\ge N\log N+O(i+j+N)$（于 $N=O(1)$ 取最小）。
   * **层三（条件性 $\gcd$ 上界天花板，依赖 30D 开放问题 GAP G）：** 若进一步假设精确公因子渐近 $\log\gcd(p_j,q_j)=j\log j+O(j)$，则 $\min(V_1,V_2)\le V_2$ 给出更强障碍 $\operatorname{NET}\ge j\log j+N\log N+O(i+j+N)\to+\infty$（在 $N=0,1$ 处取最小 $j\log j$，在 $N\sim n/2$ 处恰为 $\frac32 n\log n+O(n)$；正的净余量表示无法触发 $<1$ 矛盾，而非逼近增益）。
3. **一般融合门槛（33B.4）【已证定理 / 条件性定理】：** 将 Euler Padé 替换为任意有理逼近 $U/B$（$B\ge 1$），记规一化整数 $\widetilde Z=Z_{n,n+1}/g_{n,n+1}=Q_n^{\mathrm{new}}U-BP_n^{\mathrm{new}}\ne 0$ 与局部除子 $H=\prod_p p^{b_p}\mid\widetilde Z$（$b_p\le\min(v_p(BU_p-U),v_p(Q_n^{\mathrm{new}}U_p-P_n^{\mathrm{new}}))$，故 $g_{n,n+1}H\mid Z_{n,n+1}$）。触发乘积公式矛盾 $0<|\widetilde Z|/H<1$ 的尖锐充分条件为
   $$
   |Q_n^{\mathrm{new}}|\left|\frac UB-\delta\right|+|E_n|<\frac HB.
   $$
   当 $|E_n|$ 可忽略且 $|\delta-U/B|=B^{-\mu+o(1)}$ 时，门槛写为 $\mu>1+\frac{\log|Q_n^{\mathrm{new}}|-\log H}{\log B}$（平衡情形 $B\sim|Q_n^{\mathrm{new}}|$、$H\sim|Q_n^{\mathrm{new}}|^\alpha$ 给出 **$\mu>2-\alpha$**，其中 $\alpha=0$ 精确还原 [30F](gamma30.md) 的 $\mu(\delta)>2$ 门槛）；同时联立 $B|E_n|<H$ 与 $B|Q_n^{\mathrm{new}}||\delta-U/B|<H$ 强制 $|\delta-U/B|<\frac{H^2}{B^2|Q_n^{\mathrm{new}}||E_n|}\approx\frac{4^{-n}}{B^2}$（当 $H\approx n!$ 且 $g_{n,n+1}=(n!)^2e^{O(n)}$）。除非在 $Q_n^{\mathrm{new}}U_p-P_n^{\mathrm{new}}$ 中发现超越 $n!$ 尺度的隐藏算术整除，否则仍须在实端突破 Dirichlet 指数 $2$。$\square$

---

## 33C　高阶 Stirling 塔跨地方镜像与 30E-I 统一理论

记实端全纯函数 $\mathscr A_\infty(x):=\int_0^\infty e^{-t}(1+t)^x\,dt=e\Gamma(x+1,1)$（对全部 $x\in\mathbb C$ 收敛）与 $p$-进函数 $\mathscr A_p(x):=\sum_{j=0}^\infty x^{\underline j}\ (x\in\mathbb Z_p)$，并沿用 [30E](gamma30.md) 的 Stirling 塔常数 $\mathcal G_r=\int_0^\infty e^{-t}\frac{(-\log(1+t))^r}{r!(1+t)}\,dt$ 与 $V_{p,r}=\sum_{\ell\ge 0}(-1)^\ell c(\ell+1,r+1)\in\mathbb Z_p$。

### 定理 33C.1（全阶 Stirling 塔参数镜像与共同一步递推）【已证定理】

1. **共同一步递推与残余分解：** $\mathscr A_\infty$（分部积分）与 $\mathscr A_p$（提取 $j=0$ 项）满足完全相同的一步递推 $\mathscr A(x)=1+x\mathscr A(x-1)$，从而对任意整数 $n\ge 0$ 与 $B_n(x)=\sum_{j=0}^n x^{\underline j}$ 恒有
   $$
   \mathscr A_\infty(x)-B_n(x)=x^{\underline{n+1}}\,\mathscr A_\infty(x-n-1)\quad(\forall x\in\mathbb C),\qquad
   \mathscr A_p(x)-B_n(x)=x^{\underline{n+1}}\,\mathscr A_p(x-n-1)\quad(\forall x\in\mathbb Z_p).
   $$
2. **全阶参数展开镜像：** 对任意整数 $k\ge 0$，在 $u=0$ 处精确成立
   $$
   \mathscr A_\infty(k+u)=\sum_{j=0}^k(k+u)^{\underline j}+u(1+u)_k\sum_{r=0}^\infty(-u)^r\mathcal G_r\quad(\text{全纯于 }u\in\mathbb C),
   $$
   $$
   \mathscr A_p(k+u)=\sum_{j=0}^k(k+u)^{\underline j}+u(1+u)_k\sum_{r=0}^\infty(-u)^r V_{p,r}\quad(\text{于 }\mathbb Z_p[[u]]\text{ 且对 }u\in p\mathbb Z_p\text{ 一致收敛}).
   $$
3. **全阶 $p$-进导数整性：** 对任意 $m\ge 0$ 与 $x\in\mathbb Z_p$，泰勒系数
   $$
   \frac{\mathscr A_p^{(m)}(x)}{m!}=\sum_{j=m}^\infty\sum_{\substack{S\subset\{0,\dots,j-1\}\\|S|=m}}\prod_{t\in\{0,\dots,j-1\}\setminus S}(x-t)\in\mathbb Z_p
   $$
   在 $\mathbb Z_p$ 上一致收敛：从 $\{0,\dots,j-1\}$ 删去 $m$ 个元素至多留下 $m+1$ 段连续整数，最长段长度 $\ge\lfloor(j-m)/(m+1)\rfloor$，故每项被 $\lfloor(j-m)/(m+1)\rfloor!$ 整除。$\square$

### 定理 33C.2（全阶生成函数精确消去与 Aptekarev–Stirling 镜像族 $L_n^{(m)}$）【已证定理】

对任意整数 $m\ge 0,n\ge 0$，将差商算子 $L_n^{(m)}[f]:=n!\sum_{k=0}^n p_{n,k}\sum_{r=0}^n(-1)^r\binom nr f[r,\underbrace{k,\dots,k}_{m+1}]$ 同时作用于 $\mathscr A_\infty$ 与 $\mathscr A_p$。记 $T_M(u):=\sum_{\ell=0}^{M-1}(-1)^\ell(1-u)_\ell\in\mathbb Z[u]$（$T_0=0$），则由 $g=\mathscr A-B_n$ 在 $0,\dots,n$ 处全零与部分分式恒等式
$$
\sum_{r=0}^n\frac{(-1)^r\binom nr}{k+u-r}=\frac{(-1)^n n!}{(k+u)^{\underline{n+1}}}=\frac{(-1)^k n!}{u(1+u)_k(1-u)_{n-k}},
$$
因子 $u(1+u)_k$ 与 $(k+u)^{\underline{n+1}}$ **对任意阶 $m\ge 0$ 逐项精确相消**，从而得到**同一组**有理线性形式
$$
L_n^{(m)}(X_0,\dots,X_m)=\sum_{k=0}^n\binom nk^2(n+k)!\,[u^m]\!\left(\frac{\sum_{j=0}^m(-u)^j X_j-T_{n-k}(u)}{\prod_{a=1}^{n-k}(1-u/a)}\right),
$$
具有以下四条无条件性质：
1. **最优分母界（省去一整个 $L_n$ 因子）：** 对一切 $m\ge 1,n\ge 0$，全部系数的公分母整除 $L_n^{m-1}$（因 $v_p((n+k)!)\ge v_p((n-k)!)\ge\lfloor\log_p(n-k)\rfloor=v_p(L_{n-k})$ 吸收一重 $L_{n-k}$）。特别地，**$m=0$ 与 $m=1$ 的全部系数均为纯整数**（$L_n^{(1)}(X_0,X_1)=\sum_{k=0}^n\binom nk^2(n+k)!\bigl(-X_1+H_{n-k}X_0-H_{n-k}T_{n-k}(0)-T'_{n-k}(0)\bigr)$，无任何 $L_n$ 分母）。
2. **下三角满秩：** $L_n^{(m)}$ 中 $X_m$ 的系数恰为 $(-1)^m q_n\ne 0$，故 $(L_n^{(0)},\dots,L_n^{(m)})$ 构成精确秩 $m+1$ 的下三角关系族。
3. **实端精确 Legendre–对数积分：**
   $$
   L_n^{(m)}(\mathcal G_0,\dots,\mathcal G_m)=(-1)^n(n!)^2\sum_{k=0}^n p_{n,k}\frac{\mathscr A_\infty^{(m)}(k-n-1)}{m!}
   =(n!)^2\int_0^\infty e^{-t}\frac{(\log(1+t))^m}{m!}\frac{P_n^*(1+t)}{(1+t)^{n+1}}\,dt.
   $$
4. **全素数 $p$-进阶乘平方整除：** 对一切素数 $p\ge 2$，
   $$
   L_n^{(m)}(V_{p,0},\dots,V_{p,m})=(-1)^n(n!)^2\sum_{k=0}^n p_{n,k}\frac{\mathscr A_p^{(m)}(k-n-1)}{m!}\in(n!)^2\mathbb Z_p.
   $$
   *(注：单重 $\Delta^n$ 族 $L_n^{(m)}$ 的高度与 $p$-进整除均为 $\sim 2n\log n$（比值 $1$），实端值仍按 $(2n)!e^{-\sqrt{2n}}$ 增长，单独不足以触发乘积公式矛盾，须升级至多重 $\Delta$ 构造。)* $\square$

### 定理 33C.3（多重 $\Delta$ 升级至 $(n!)^3\mathbb Z_p$ 及与 30E-I 的精确统一）【已证定理】

1. **与 [30E-I](gamma30.md) 的精确统一：** 对任意 $m\ge 0,N\ge 1$，将 $(m+2)$ 重前向差分作用于 $(m+1)$ 阶差商 $\mathscr A[r_0,\dots,r_{m+1}]$：
   $$
   \mathcal U_N^{(m)}[\mathscr A]:=\sum_{r_0=0}^N\cdots\sum_{r_{m+1}=0}^N(-1)^{r_0+\cdots+r_{m+1}}\binom N{r_0}\cdots\binom N{r_{m+1}}\mathscr A[r_0,\dots,r_{m+1}].
   $$
   * 由 Cauchy 积分表示 $\mathcal U_N^{(m)}[\mathscr A]=\frac{((-1)^N N!)^{m+2}}{2\pi i}\oint\frac{\mathscr A(s)-B_N(s)}{(s(s-1)\cdots(s-N))^{m+2}}\,ds$，在极点 $s=j+\varepsilon$ 处 $\varepsilon(1+\varepsilon)_j$ 精确消去一重因子，得到 $F_{N,m,j}(\varepsilon)=\prod_{a=1}^j(1+\varepsilon/a)^{-(m+1)}\prod_{u=1}^{N-j}(1-\varepsilon/u)^{-(m+2)}$——**精确恒等于**（按 `33R-1` 修正精确符号因子 $(-1)^{N(m+1)}$）
     $$
     \mathcal U_N^{(m)}[\mathscr A]=(-1)^{N(m+1)}\widetilde R_N^{(m)}(1),
     $$
     其中 $\widetilde R_N^{(m)}(1)$ 为第 30 轮定理 30E-I 的 Type-I Stirling 塔线性形式（当 $m$ 为奇数如 $m=1$ 时符号恒为 $+1$，当 $m=0,N=1$ 时 $\mathcal U_1^{(0)}=2\delta-1=-\widetilde R_1^{(0)}(1)$）。在 $m=1$ 即 Triple-$\Delta$ 处，高度 $\log H=N\log N+O(N)$，整除 $(N!)^3\mathbb Z_p$，实端为严格正卷积积分 $(-1)^N N!J_{N,1}$，达到最优比值 $\sum a_p\log p/\log H\to m+2=3$。
   * 同时，下降阶乘的多变量望远镜展开
     $$
     F_j[r_0,\dots,r_{m+1}]=\sum_{a_0+\cdots+a_{m+1}=j-(m+1)}\prod_{i=0}^{m+1}(r_i-s_i)^{\underline{a_i}},\qquad s_i:=i+\sum_{t=0}^{i-1}a_t,
     $$
     配合 $\sum_{r=0}^N(-1)^r\binom Nr(r-s)^{\underline a}=(-1)^N N!\binom aN(-s)^{\underline{a-N}}\in N!\mathbb Z$（$a\ge N$；$a<N$ 时为 $0$），给出了定理 30E-I 全部 $(N!)^{m+2}\mathbb Z_p$ 整除性的**纯初等有限差分证明**：记 $b_i=a_i-N\ge 0$ 与 $A=\sum b_i$，必有某个 $b_i\ge A/(m+2)$ 贡献至少 $b_i!$ 的因子，而合成数仅按多项式 $O(A^{m+1})$ 增长，故商级数在 $\mathbb Z_p$ 中一致收敛。
2. **$m=1$ 纯整数 Double-$\Delta$ 形式：** 将 Triple-$\Delta$ 中的一重 $\Delta^n$ 换为 Aptekarev 权 $n!p_{n,k}$，记 $\mathcal W_n^{(1)}[\mathscr A]:=n!\sum_{k=0}^n p_{n,k}\sum_{r,s=0}^n(-1)^{r+s}\binom nr\binom ns\mathscr A[r,s,k]$。在 Cauchy 留数展开中，因 $n!p_{n,k}$ 保留外部因子 $n!$ 且一切分母 $|j-k|\le n$ 均整除 $n!$，故全部三个系数**逐项均为纯整数**（无需乘 $L_n$），同时在一切素数 $p\ge 2$ 处满足 $\mathcal W_n^{(1)}[\mathscr A_p]\in(n!)^3\mathbb Z_p$，高度 $\log H=2n\log n+O(n)$（比值 $3/2$）。对照 [32B](gamma32.md) 有限精度秩不等式：以 $A_N$ 检验固定秩 $c$ 矩阵时，需 $\log\|M_n\|_{\wedge^c}=o(N\log N)$ 才能压缩 $(d-c)/d$ 权界，而上述递推族自身高度即与 $n!$ 同步增长（如同 32B.3 可达族），因此提供跨地方相容载体而非新的固定矩阵秩压制。$\square$

---

## 33E　零历史干净室独立探索：错排–Newton 级数与周期歧义障碍

在完全屏蔽前 32 轮上下文及 $\gamma$ 十进制数字的条件下，Open Math OS `Mistral 5 Flash`（`standard / high`）独立研究 $\Gamma(1+x)$ 在非负整数网格上的前向差分 Newton 插值，完整证明以下定理与精确障碍：

### 定理 33E.1（错排–Newton 插值、发散高度与精确 Borel 求和）【已证定理】

令 $F(x)=\Gamma(1+x)$，$D_k:=\Delta^k F(0)=\sum_{j=0}^k(-1)^{k-j}\binom kj j!$。
1. **错排数表示与收敛域：** $D_k=k!\sum_{i=0}^k\frac{(-1)^i}{i!}=!k$（第 $k$ 个错排数），满足 $\sum_{k=0}^n D_k\binom nk=n!$；Newton 级数 $\sum_{k\ge 0}D_k\binom xk$ **恰好**在 $x\in\mathbb Z_{\ge 0}$ 上收敛，对一切 $x\notin\mathbb Z_{\ge 0}$ 通项无界发散。
2. **形式导数部分和的精确高度与发散：** 因 $D_1=0$ 与 $\left.\frac{d}{dx}\binom xk\right|_{x=0}=\frac{(-1)^{k-1}}{k}$，形式导数 $-F'(0)\sim S:=\sum_{k=2}^\infty\frac{(-1)^k D_k}{k}$ 的有理部分和 $S_N=p_N/q_N$（既约）满足 $S_N=\frac{(-1)^N D_N}{N}(1+o(1))$，
   $$
   \log|S_N|=N\log N-N+O(\log N),\qquad \log q_N=O(N),\qquad \log|p_N|=N\log N+O(N)
   $$
   （由 $|S_N|\le|p_N|\le L_N|S_N|$ 无需假设无约分即定最简高度）。对任何固定 $\tau\in\mathbb C$ 均有 $|S_N-\tau|\to+\infty$。
3. **精确 Borel 求和：** 由 $\sum_{k\ge 0}\frac{D_k}{k!}z^k=\frac{e^{-z}}{1-z}$ 得 Borel 变换 $B(t)=\frac{e^t/(1+t)-1}{t}$，结合 Frullani 恒等式与分段 Tonelli 定理精确证得
   $$
   \int_0^\infty e^{-t}B(t)\,dt=\int_0^\infty\frac{1/(1+t)-e^{-t}}{t}\,dt=\gamma.
   $$

### 障碍 33E.2（周期歧义与三对照全通过）【反例或障碍】

对任意 $\tau\in\mathbb C$，令
$$
F_\tau(x):=\Gamma(1+x)+\frac{\gamma-\tau}{2\pi}\sin(2\pi x).
$$
则 $F_\tau$ 在 $0$ 及全体非负整数处解析，对全部 $n\in\mathbb Z_{\ge 0}$ 满足 $F_\tau(n)=n!$，因而与 $\Gamma(1+x)$ 拥有**完全相同**的整数表、错排系数 $D_k$、部分和 $S_N$ 与 Borel 变换 $B(t)$，但 $F_\tau'(0)=-\tau$。对三个强制对照 $\tau\in\{\frac12,\sqrt 2,2^{1/3}\}$，相应整数/代数范数 $2S_N-1$、$S_N^2-2$、$S_N^3-2$ 绝对值全趋于 $+\infty$：有理对照否决仅凭上述数据导出无理性的任何判据，三对照共同否决相应超越性判据（与第 07 轮整数样本非唯一性互补，并补充精确 Borel 求和与最简高度账本）。$\square$

---

## 强制四目标对照核验

| 目标常数 $\tau$ | 33A 跨地方桥接 | 33B 全局整数 $Z_{ij,N}$ | 33C Stirling 塔镜像 | 33D 子式公因子 | 33E 错排–Newton |
|---|---|---|---|---|---|
| $\gamma$ | $s_n/q_n\to\delta$、$p_n/q_n\to\gamma$，全素数 $q_nU_p-s_n\in(n!)^2\mathbb Z_p$ | $\gamma=r$ 下 $T_1,T_2<0$ 同号；保证净余量 $\ge+\frac32 n\log n$ 发散 | 仅涉 $(\mathcal G_r,V_{p,r})$，不含 $\gamma$；单 $\Delta$ 实端发散，多重 $\Delta$ 归入 30E-I | 精确刻画 $g_{n,m}$ 及 $p=2,3,\ell\mid n+1$，不含趋零线性型 | $S_N$ 发散（高度 $N\log N$），Borel 和 $=\gamma$ |
| $1/2$ | 局部 $(n!)^2\mathbb Z_p$ 整除与实端目标无关；$|p_n/q_n-\frac12|\not\to 0$ | $r=\frac12$ 仍满足三连非零（不依赖 $\gamma=r$），$Z_{ij,N}$ 增长同级 | 与实端 $\gamma$ 对照无关 | 与实端 $\gamma$ 对照无关 | $F_{1/2}$ 保留全部整数/Newton/Borel 数据，$|2S_N-1|\to\infty$ |
| $\sqrt 2$ | 同上，$|p_n/q_n-\sqrt 2|\not\to 0$ | $\sqrt 2\notin\mathbb Q$ 不构成有理假设 $r$；局部整除不变 | 同上 | 同上 | $F_{\sqrt 2}$ 保留全部数据，$|S_N^2-2|\to\infty$ |
| $2^{1/3}$ | 同上，$|p_n/q_n-2^{1/3}|\not\to 0$ | $2^{1/3}\notin\mathbb Q$ 不构成有理假设 $r$；局部整除不变 | 同上 | 同上 | $F_{2^{1/3}}$ 保留全部数据，$|S_N^3-2|\to\infty$ |

全部对照核验均未依赖 $\gamma$ 的十进制展开数字。

---

## 33R　Open Math OS 异构对抗审查、拦截修补与文献优先权初筛

### Open Math OS 审查与拦截修补日志

本轮严格执行永久子代理铁律（**全程仅使用 Open Math OS 异构模型，未使用任何闭源子代理或 Ultramath 群组**），共开展第一波 4 组会话（`33A+33D` `DeepSeek V4.1 Flash`、`33B` `Kimi K3.1 Pro`、`33C` `GLM 5.4`、`33E` `Mistral 5 Flash`，均为 `standard/high`）及第二波 2 组独立跨模型对抗审查（`33R-1` `DeepSeek V4.1 Flash`、`33R-2` `Kimi K3.1 Pro`，均为 `standard/high`）。其中 `33C`（`GLM 5.4`）运行 35 分钟并产生逾 4 万条 `reasoning_delta` 后仍在低阶手算中循环，依规则第 17 条长任务检查节点安全停机归档，不计为完成，其轨道完整证明由领导模型推进并经 `33R-1` 与 `33R-2` 双路异构对抗审查闭环。全部拦截与修补记录如下：

1. **`33A+33D`（DeepSeek V4.1 Flash，`standard/high`）：** 独立核验定理 33A.1 双路证明、推论 33A.2（含 $(3,4)$ 反例）、定理 33D.1–33D.2，**独立证出**周期 4 奇偶律 $R_n\equiv\binom{n+1}{2}\pmod 2$（并精确指出 $n=0$ 与 $n=2$ 两个偶数例外），以 Smith 规范型补齐 $g_{n,n+1}\gcd(p_{n+2},q_{n+2},s_{n+2})\mid((n+1)!)^2(n!)^2(16n+17)$ 在非互素情形的严格证明，并指出实端 $s_n/q_n\to\delta$ 原稿依赖 Aptekarev 的 $p_n/q_n\to\gamma$——本稿现以推论 33A.2(1) 的二维正积分将其**完全自包含封闭**。
2. **`33B`（Kimi K3.1 Pro，`standard/high`）：** 独立核验定理 33B.1 与 33B.4，拦截并修补四项核心问题：（a）给出精确剩余整除反例 $(n,r,p)=(4,0,2)$（$Q_4^{\mathrm{new}}=10777271,P_4^{\mathrm{new}}=23336911$ 均为奇数，故 $v_2=0<1=v_2(4!/L_4)$），证伪除以 $g_{n,n+1}$ 后普遍残留 $n!/L_n$ 整除；（b）建立尖锐规一化门槛 $gH\mid Z$ 与 $\mu>1+\frac{\log|Q|-\log H}{\log B}$（平衡情形 $\mu>2-\alpha$）；（c）指出若用 $\min(V_1,V_2)\le V_2$ 给出 $j\log j+N\log N$ 净余量须显式标注 30D 开放问题 GAP G（$\log\gcd(p_j,q_j)=j\log j+O(j)$）；（d）指出由一阶误差 $\varepsilon_n\sim 2\pi e^{-2\sqrt{2n}}$ 不能直接下界相邻差 $\varepsilon_n-\varepsilon_{n+1}$——本稿现以定理 33B.2(1) 的 Casorati–积分精确恒等式**无条件封闭全部三类相邻子式的精确渐近**，并已提交 `33R-2`（Kimi）独立复核。
3. **`33E`（Mistral 5 Flash，`standard/high`）：** 零历史完成错排–Newton 定理与周期歧义反例，且自查收紧了最简分子高度与有理/代数对照区分。
4. **`33R-1`（DeepSeek V4.1 Flash，`standard/high`，审查 `33B+33C`）：** 全面确认 33C.1–33C.2（含全阶生成函数消去、$L_n^{\max(m-1,0)}$ 最优分母界、共同一步递推实端积分修复及纯整数 Double-$\Delta$），同时**捕获三项精确修补**：（a）修正定理 33C.3(a) 遗漏的精确符号因子 $(-1)^{N(m+1)}$（如 $N=1,m=0$ 时 $\mathcal U_1^{(0)}=2\delta-1=-\widetilde R_1^{(0)}(1)$），并补齐多项式合成数控制的 $\mathbb Z_p$ 一致收敛论证；（b）补全 $q_n$ 渐近中遗漏的精确前因子 $e^{-3/8}$；（c）明确 33B.1(2) 为“三连至少其一非零”（并给出单个为零例 $Z_{0,1,0}=0$ at $r=0$），且与 `33B` 共同促成定理 33B.3 的三层无条件/条件性净账本拆分。
5. **`33R-2`（Kimi K3.1 Pro，`standard/high`，定向终审 Casorati–积分 + 二维正积分 + $(-1)^{N(m+1)}$ 符号）：** 逐项独立核验并通过全部三项新增定理/修补，无任何阻塞项——确认定理 33B.2(1) 的 Casorati–积分精确恒等式、$O(n^{-3/2})$ 与 $O(n^{-7/2})$ 误差比及 $D_{n,n+1}=\frac{4}{\pi e^{3/4}}16^n(n!)^4(1+O(n^{-1}))$ 无条件封闭了 `33B`/`33R-1` 指出的子式抵消阻塞；确认推论 33A.2(1) 的 Rodrigues 分部积分零边界、二维正积分与 $\frac14$ 下界（$n\ge 2$）无条件推出 $p_n-\gamma q_n>0$；并在全部 6 组 $(m,N)\in\{0,1,2\}\times\{1,2\}$ 上以精确线性型符号验证 $\mathcal U_N^{(m)}[\mathscr A]=(-1)^{N(m+1)}\widetilde R_N^{(m)}(1)$（含 $m=2,N=1$ 负号情形）。

### 文献优先权初筛（规则第 36 条）

* **已知文献基础：** Aptekarev (2009, `arXiv:0902.1768`) 与 Hessami Pilehrood (2010, `arXiv:1010.1420`) 的三阶递推与二重积分结构；Rivoal (2012) 的 $(\gamma,\delta)$ 联立逼近与超越性；Matala-aho–Zudilin (2017/2018, `arXiv:1703.02633`) 及 Ernvall-Hytönen–Matala-aho–Seppälä (2021) 对 Euler 阶乘级数对角 Padé 的全素数 $p$-进/实端比较；错排数与 $\Gamma(1+x)$ 的经典 Newton/Borel 恒等式。
* **本仓库内候选推进（未经外部同行评审与国际优先权确认）：** 对 Aptekarev 序列 $(q_n,s_n)$ 建立全素数 $(n!)^2\mathbb Z_p$ 桥接及纯有限整数和 $s_n=\sum\binom nk^2(n+k)!T_{n-k}$（33A.1）、归一化数位同余律与 $p=3$ 精确估值（33A.2）；三类相邻子式的无条件闭式渐近与 $Z_{ij,N}$ 严格非零/高度障碍账本（33B）；全阶生成函数精确消去族 $L_n^{(m)}$ 及 $(m+2)$ 重 $\Delta^N$ 与 30E-I 的逐项统一（33C）；以及子式 $(n!)^2\mid g_{n,m}$、$3\mid n+1$ 整除与周期 4 奇偶律 $R_n\equiv\binom{n+1}{2}\pmod 2$（33D）。

### 可复现有限检验

[check33.py](check33.py) 与 [check33.txt](check33.txt) 纳入 `python replay.py lifting`（全仓共 **60** 项复算入口），覆盖 33A 有限公式/全素数桥接/数位律/$(3,4)$ 反例、33D 全指标对 $(n!)^2\mid g_{n,m}$/周期 4 奇偶律/精确素数律/Smith 不变量/非平衡 32A 本原检验、33B 消去恒等式/$3\times 3$ 行列式非零/Casorati–积分精确恒等式/二维正积分/账本与四目标对照、33C 全阶 $m=0..4$ 生成函数镜像/Double-$\Delta$/Triple-$\Delta=$30E-I 恒等核验，以及 33E 错排–Newton 与 55 位 Borel 求和。有限检验不替代正文渐近证明；欧拉常数无理性与超越性仍未解决。
