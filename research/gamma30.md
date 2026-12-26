> 中文 | [English](en/gamma30.md)

# Round 30 — Primitive Diophantine Forms, Arithmetic Orthogonality & Global Comparison

**未证明 $\gamma$ 无理或超越。** 本轮按三波渐进架构推进九条研究方向（`30A–30I`，计划投入比例 `16/16/16/12/12/10/6/6/6%`，不代表实际计费比例）：第一波并行运行 9 组探索（`30A–30G` 及双严格零历史干净室 `30H-1`、`30H-2`）；第二波集中算力于最具穿透力的两大引理集群（`30W2-1`、`30W2-2` 与领导模型联合推导）；第三波由两路异构跨模型对抗审查（`30I-1` Kimi K3.1 Pro、`30I-2` GLM 5.4）对全部候选定理与前 30 轮全局依赖账本做独立核查。每项结论严格标注五类分级（**【已证定理】/【条件性定理】/【研究猜想】/【数值证据】/【反例或障碍】**）；全部渐近结论均依赖正文数学证明，[check30.py](check30.py) 与 [check30.txt](check30.txt) 仅作有限证书与反例核验。未主张未经全文文献检索证实的国际优先权。

**依赖声明与第 29 轮透明勘误（规则 35）：**
- `30A–30B` 依赖 [第 27 轮](gamma27.md) 的 $R^{(p)}_{h,d}$ 定义、[第 28 轮](gamma28.md) 的素数区间归约及 [第 29 轮](gamma29.md) 的有效尺度与多底数级联；`30D` 与 `30W2-2` 依赖 [第 17 轮 17A](confluent17.md) 与 Hessami Pilehrood（2013）的 Aptekarev 显式和；`30E` 与 `30W2-1` 衔接 [第 26 轮 26B](gamma26.md) 的无符号 Stirling 阶乘塔与 Matala-aho–Zudilin（2017/2018，`arXiv:1703.02633`）；`30F` 承接 [第 26 轮定理 26A.1](gamma26.md) 与 [第 29 轮 29F](gamma29.md)；`30G` 承接 [第 28 轮 28D](gamma28.md) 与 [第 29 轮定理 29G.1](gamma29.md)；`30C` 与 `30H` 逻辑自包含。
- **已落地的三处第 29 轮勘误**（同步修补于 [gamma29.md](gamma29.md) 与 [en/gamma29.md](en/gamma29.md)）：（1）`29A.1` 明确区分一般有效尺度下界 $\log\operatorname{den}(T)\ge(1-o(1))X$ 与需保留 $H/|A|=O(\log M)$ 才得的 $\Omega(N)$；（2）`29C.1` 补回实端误差主项中的 $(1-p^{-2})$ 因子（精确比值 $\frac{(p-1)^2(p+1)}{(q-1)^2(q+1)}$）并限定仅由一阶分母渐近推出 $\log(\operatorname{den}T|T-A\gamma|)=M/p+o(M)$；（3）`29F` 按 `30F` 一手核验将 Fischler–Rivoal（`arXiv:2301.01158`）一般数域指数由 $3d+\varepsilon$ 订正为精确的 $d\cdot 3^d+\varepsilon$（$\sqrt2,2^{1/3}$ 对照分别为 $18+\varepsilon,81+\varepsilon$）。

---

## 一、30A：本原丢番图线性形式 $\mathcal L(T,A)$、素数余体积与通用权衡

设 $T=B/D\in\mathbb Q$（$\gcd(|B|,D)=1,D>0$），目标系数 $A\in\mathbb Z\setminus\{0\}$，令 $g=\gcd(|B|,|A|)$。定义**本原整数线性形式绝对值**
$$
\mathcal L(T,A):=\frac{D|T-A\gamma|}{g}.
$$

### 1.1 精确恒等式、缩放不变性与素数余体积【已证定理】

1. **既约等价与标量缩放不变性**：$T/A=\frac{B/g}{D(A/g)}$ 为既约分数，故
$$
\mathcal L(T,A)=\operatorname{den}(T/A)\left|\frac TA-\gamma\right|=\frac{D|A|}{g}\left|\frac TA-\gamma\right|\ge D\left|\frac TA-\gamma\right|,
$$
且对任意非零整数 $c$ 精确满足 $\mathcal L(cT,cA)=\mathcal L(T,A)$（由 $c=d_cc_1,\ d_c=\gcd(|c|,D)$ 立即验得）。弱指标 $D|T/A-\tau|$ 对有理对照 $\tau=1/2$ 失效，故本原因子 $|A|/g$ 不可省略。
2. **逐素数格余体积代价**：对 $T=\sum_{i=1}^k a_i H_{n_i-1}$、素数 $p>\sqrt M$ 且单素数本原调和行 $c_p^0\not\equiv0\pmod p$：
   - 仅消去分母素因子（$v_p(T)\ge0$）构成 $\bmod\,p$ 线性同余，格指标为 **$p$**；
   - 进一步要求分子被 $p$ 整除（$v_p(T)\ge1$）构成 $\bmod\,p^2$ 线性同余，格指标为 **$p^2$**；
   - 令 $p\mid g=\gcd(|B|,|A|)$（即 $v_p(T)\ge1$ 且 $p\mid A$）：当 $c_p^0\equiv\lambda(1,\dots,1)\pmod p$（线性相关退化）时指标为 **$p^2$**，一般情形下指标为 **$p^3$**。
3. **通用权衡上界与广义 Minkowski 坍塌【已证定理 / 反例或障碍】**：在满足 $s$ 阶实端误差的调和线性型中，$\mathcal L(T,A)\le C_d\frac{\mathcal H}{g}\frac{\mathcal L_M}{R(g)}N^{-s}$ 且恒有 $\mathcal H\ge|A|\ge g$，故公因子 $g$ 至多抵消系数高度 $\mathcal H$，最终退回第 29D 轮的同一临界条件 $\log R(g)+s\log N>\log\mathcal L_M$。经 `30I-1` 补严量词后的广义 Minkowski 坍塌定理为：若对目标系数施加 $Q\mid A$，则任一非零 $A$ 向量必满足 $\|a\|_\infty\ge Q/k$；因而凡满足完整半径不等式
$$
C_m(V_{\mathrm L}I)^{1/m}<\frac{Q}{k}
$$
的约束格（$I$ 为总格指标、$m$ 为有效秩、$V_{\mathrm L}$ 为基础余体积；忽略 $O_m(\log m)$ 常数时主导指数条件为 $I=Q^c$ 且 $m>c$），该 Minkowski 球内**一切非零格向量必落入 $A=0$**。

### 1.2 第 27–29 轮既有构造的 $\mathcal L$ 重审与 `30A` 草稿系数修复【已证定理 / 反例或障碍】

- **全族重审**：第 27–29 轮全部非格构造（单底数变深度 $R^{(p)}_{h,d}$、相邻消元 $T_h$、双底数与多底数级联、偶极族）的目标系数 $A$ 均至多为 $O(\operatorname{polylog} M)$，从而 $g\le|A|=O(\operatorname{polylog} M)$ 且 $D|T/A-\gamma|\to\infty$，故 $\mathcal L(T,A)\to\infty$ 无条件成立。只有第 29D 轮模格路线进入指数级 $|A|$ 区域，却受制于上述余体积与 Minkowski 坍塌障碍。
- **草稿系数修复（领导模型与 `30I-1` 双路核验）**：`30A` 原稿 §2.2 式 (2.9) 在 $R_{h,1}^{(3)}-\gamma$ 中漏乘 $(1-3^{-2})=8/9$（误作 $\frac14 h3^{-2h}$ 而非精确的 $(\frac29 h+\frac{13}{36})3^{-2h}$）。代入相邻组合 $T_h=(4h-2)R_h+(3-2h)R_{h-1}$（$A_h=2h+1,\ N=3^h,\ M=3^{h+1}$）得精确三项展开
$$
T_h-A_h\gamma=\left(-\frac{28}{9}h^2+\frac92 h+\frac{109}{36}\right)3^{-2h}+O(h3^{-4h})
\sim -\frac{28h^2}{9N^2}=-\frac{28h^2}{M^2},\qquad \left|\frac{T_h}{A_h}-\gamma\right|\sim\frac{14h}{M^2},
$$
在 $h=6$ 处数值比值达 `0.999966`（[check30.py](check30.py)），修正原稿的 $-63h^2/(2M^2)$。

---

## 二、30B：多底数同时增长与跨底数高阶 Binet 消元的算术代价

设不同奇素数底 $p_1<\cdots<p_k$ 与指数 $n_i=h_i+1\ge2$（$M_i=p_i^{n_i}$），组合深度 1 逼近 $T=\sum_{i=1}^k a_i R^{(p_i)}_{h_i,1}$，其精确 Binet 展开为 $R^{(p_i)}_{h_i,1}-\gamma=\sum_{m\ge1}\frac{B_{2m}}{2m}c_i(m)$，其中
$$
c_i(m)=\frac{p_i}{p_i-1}(p_i^{2m-1}-1)p_i^{2m}\left[1+\tau_i(1-p_i^{-2m})\right]M_i^{-2m},\qquad \tau_i=n_i-1+\frac{1}{p_i-1}.
$$

### 2.1 同时增长底数下的 Dirichlet 认证阈值【已证定理（作用域按 `30I-1` 收紧）】

用齐次同时 Dirichlet 逼近对齐 $k$ 个不同素数幂的对数，其保证对数离散度为 $\eta\lesssim(\max_i\log p_i)(X/\log p_1)^{-1/(k-1)}$（$X=\log M_*$），由此**认证**的非对齐边界素数带权重为 $O(\eta(1+\log(1/\eta))M)$。该 Dirichlet 认证上界为 $o(M)$ 的充要条件为
$$
(k-1)\log\log p_k=o(\log\log M)\qquad\Bigl(p_k\asymp k\log k\text{ 时即 }k\log\log k=o(\log\log M)\Bigr).
$$
*作用域限定（采纳 `30I-1`）*：超过此增长率仅说明标准 Dirichlet 上界不再认证 $o(M)$ 边界带，不排除存在优于 Dirichlet 保证的特殊对齐子列。

### 2.2 跨底数精确 Binet 消元的自素数赋值下界与双角困境【已证定理 / 条件性定理】

1. **无条件自素数赋值地板【已证定理】**：若整数向量 $(a_1,\dots,a_k)\ne0$ 精确消去顶层调和行及前 $r$ 阶 Binet 系数（$\sum_{i=1}^k a_i c_i(m)=0,\ 1\le m\le r$），在 $m=r$ 行对每个 $p_i$ 比较唯一极小 $p_i$-进赋值，立得不可约的跨素数整除下界
$$
v_{p_i}(a_i)\ge 2r n_i - 5r - \log_{p_i}(4n_i) - 1 - 2\sum_{j\ne i}v_{p_i}(p_j-1)\qquad(1\le i\le k).
$$
各 $p_i$ 互异，无法被公共标量约去，故单靠此无条件地板已有 $\log|a_i|\ge 2r X-o(X)$，立即抵消消去 $r$ 阶 Binet 项带来的 $2r X$ 解析收益。
2. **极小维数 $k=r+2$ 的余子式高度【条件性定理（按 `30I-1` 明确补全前提）】**：当 $k=r+2$ 时，若进一步满足广义 Vandermonde 清分母余子式不发生指数级近抵消（即 $\log|\operatorname{num}\det C_{\widehat i}|=r(r+1)X+O_{r,\{p\}}(1)$ 且余子式公共 $\gcd$ 对数为 $O_{r,\{p\}}(1)$），则本原整数解满足
$$
\log\max_{1\le i\le k}|a_i|=r(r+3)X+O_{r,\{p\}}(1),
$$
其与总解析收益 $2(r+1)X$ 之差为 $(r^2+r-2)X$，对一切 $r\ge2$ 严格为正（高度增速反超解析收益！）。[check30.py](check30.py) 精确复算实测：$r=1$（$p=(3,5,7),n=(27,19,15)$）得自素数赋值 $(53,37,29)$、本原 $\gcd=1$、$\log\max|a_i|/X=4.3493$（理论主项 $4$）；$r=2$（$p=(3,5,7,11),n=(27,19,15,13)$）得赋值 $(110,76,59,49)$、本原 $\gcd=1$、$\log\max|a_i|/X=10.4695$（理论主项 $10$）【数值证据】。
3. **有序级联的本原残余叶障碍【条件性定理 / 反例或障碍】**：在多底数有序级联（第 29C 轮）中，若最低残余叶尺度为 $N_*$，在非退化与受控 $\gcd(B,A)$ 假设下，本原线性形式仍满足 $\log\mathcal L\ge (1-o(1))N_*-2\log N_*-O(\log\log N_*+\log s)\to+\infty$。单纯增加底数与同步高阶 Binet 消元未能突破有效尺度障碍。

---

## 三、30C 与 30W2-2（第二部分）：Mellin–Gamma 核、多重正交多项式与素数带融合

设 $P(t)=\sum_{j=0}^m c_j\frac{t^j}{j!}$（$c_j\in\mathbb Z$），$Q(s)=\sum_{j=0}^m c_j\frac{(s)_j}{j!}$，则 $\int_0^\infty e^{-t}P(t)t^{s-1}\,dt=\Gamma(s)Q(s)$，微分得 $I=\int_0^\infty e^{-t}P(t)\log t\,dt=B-\gamma A$（$A=Q(1)=\sum c_j,\ B=Q'(1)=\sum c_j H_j$）。

### 3.1 精确 Newton–Laguerre–尾和三元字典与顶带判据【已证定理】

定义整数 Newton/Laguerre 系数 $e_k:=\sum_{j=k}^m c_j\binom{j}{k}$ 与尾和 $S_r:=\sum_{j=r}^m c_j$（$0\le k,r\le m$），则精确成立：
$$
Q(s)=\sum_{k=0}^m e_k\binom{s-1}{k},\qquad P(t)=\sum_{k=0}^m(-1)^k e_k L_k(t),\qquad e^{-t}P(t)=S_0 e^{-t}-\frac{d}{dt}\!\left(e^{-t}\sum_{r=1}^m S_r\frac{t^r}{r!}\right),
$$
$$
A=e_0=S_0,\qquad B=\sum_{k=1}^m\frac{(-1)^{k-1}e_k}{k}=\sum_{j=1}^m c_j H_j=\sum_{r=1}^m\frac{S_r}{r}.
$$
对任意素数 $\ell>\sqrt m$ 有 $\ell B\equiv\sum_{j=1}^m c_j H_{\lfloor j/\ell\rfloor}\pmod\ell$；特别地，对顶素数带 $\ell\in(m/2,m]$：
$$
v_\ell(B)\ge0\iff \ell\mid S_\ell \iff \ell\mid e_\ell.
$$
同时，对任意 $\mathcal P\subset(\sqrt m,m]$ 的 CRT 消元仅能将通用分母上界压至 $\log D\le\log L_m-W_{\mathcal P}$，即便消去全部 $\ell>\sqrt m$ 仍留 $(2+o(1))\sqrt m$ 通用残余【反例或障碍】。

### 3.2 四项算术嫁接与融合障碍定理【已证定理 / 反例或障碍】

1. **乘法嫁接禁行定理（`30C` 定理 3.1）**：对 $\widetilde Q=QR$ 有 $\widetilde A=R(1)A,\ \widetilde B=R(1)B+R'(1)A,\ \widetilde I=R(1)I+R'(1)A$。在不假定 $\gamma$ 满足有理关系且 $A\ne0$ 的前提下，保持 $\widetilde I=I$ 强制 $R(1)=1,R'(1)=0$，从而 $\widetilde A=A,\widetilde B=B$ 纹丝不动；不存在免费的乘法算术嫁接。
2. **$t=0$ 处 $K$ 阶零点障碍（`30W2-2` 第二部分）**：若 $P(t)=O(t^K)$（即 $c_0=\cdots=c_{K-1}=0$），则尾和恒等 $S_0=S_1=\cdots=S_K=A$。因此强制完全消去 $[1,K]$ 分母（$r\mid S_r$）必强制 $L_K\mid A$，强制消去素数带 $\mathcal P\subset[1,K]$ 必强制 $(\prod_{\ell\in\mathcal P}\ell)\mid A$——全为标量清分母，对本原形式 $\mathcal L$ 净收益恒为零。任何非标量顶带消元必须保留非零低阶系数 $c_j$（如正交多项式核）。
3. **顶带典范同余不变性与投影精度障碍（`30W2-2` 第二部分）**：任意两个同次（次数 $m$）且实现相同 $(A,B)$ 的 Mellin–Laguerre 核，其顶带系数必满足 $\ell\mid(e'_\ell-e_\ell)$（$\forall\ell\in(m/2,m]$），故残差 $e_\ell\bmod\ell$ 为线性型本身的**典范不变量**；任何次数 $<m/2$ 的低次微扰无法改变任何顶带残差。固定 $\Delta e_0=0$，称顶带中残差改变的素数为激活素数，设至少有一个。由 $\Delta I=\sum_{k=1}^m(-1)^{k-1}\Delta e_k/k$，每个激活素数处赋值恰为 $-1$。若仅改变顶带素数坐标，分母恰为 $P$，绝对值至少 $1/P$。若允许其他坐标任意变化，则有
$$
P=\prod_{\ell\ {\rm active}}\ell,\qquad
Q_m=\prod_{p\le m/2,\ p\ {\rm prime}} p^{\lfloor\log_p m\rfloor},
\qquad |\Delta I|\ge (P Q_m)^{-1}.
$$
其余分母均整除 $Q_m$。相比 $L_{\lfloor m/2\rfloor}$，新增的只能是指数至少为二的素数幂，由 Chebyshev 界知两者对数差为 $O(\sqrt m)$。例如 $m=8$ 时 $1/7-1/8=1/56$ 的分母不整除 $7L_4$。当初始误差为适用下界的小 $o$ 时，投影破坏原精度。此证明不覆盖 $\Delta e_0\ne0$。
4. **四大经典核与反例核验（`30C`）**：
   - **高阶零点+满顶带消元反例**：$P_m(t)=(t-1)^m$ 具有 $m$ 阶零点且满足全部顶带同余，但 $I_m=e^{-1}m!(\log m+O(1))\to+\infty$。
   - **普通平方 Laguerre 负对照**：$P_n(t)=L_n(t)^2$ 满足 $Q_n(1)=1,Q_n'(1)=H_n$，故 $\int_0^\infty e^{-t}L_n(t)^2\log t\,dt=H_n-\gamma\sim\log n$，绝非逼近核。
   - **Aptekarev 单 Mellin 满消元反例**：Aptekarev 的 $4n$ 次 Jacobi–Laguerre 核满足 $B_n=\widetilde p_n\in\mathbb Z$（完全消去调和分母 $D=1$！），但原始误差仍阶乘增长 $\log|\widetilde p_n-\gamma\widetilde q_n|=2n\log n+O(n)$。
   - **Van Assche–Wolfs（2025，`arXiv:2404.09799v3`）与 Rivoal（2009）精确辨析**：Van Assche–Wolfs 对 $\gamma+\log x$（定理 1.2）与 $e^xE_1(x)$（定理 1.3，取 $x=1$ 即 $\delta$）经由对偶构造**同时**达到 $e^{-4n^{3/4}}$ 误差率，但逼近质量均趋于 $0$（$r_{VW}\sim\frac{4}{n^{1/4}\log n}$）；且其 Type-I 分子并非分母多项式的单一 Mellin 导数 $Q'(1)$（$n=2$ 精确反例：发表比值为 $13/22,37/64$，而单一 Mellin 导数给出 $11/12,21/19$）。

---

## 四、30D 与 30W2-2（第一部分）：无条件封闭 Aptekarev 条件 `[R]` 与三连 $\gcd$ 整除定理

回顾 Aptekarev 三阶递推（$n\ge2$）：
$$
(16n-15)u_{n+1}=(128n^3+40n^2-82n-45)u_n-n^2(256n^3-240n^2+64n-7)u_{n-1}+n^2(n-1)^2(16n+1)u_{n-2},
$$
其三组解为 $q_n=\sum_{k=0}^n\binom{n}{k}^2(n+k)!$（初值 $1,3,50$）、$p_n=\sum_{k=0}^n\binom{n}{k}^2(n+k)!(H_{n+k}+2H_{n-k}-2H_k)$（初值 $0,2,31$）以及第三解 $r_n$（初值 $-2,1,0$）。由 Abel 叠乘在 $\mathbb Q$ 上无条件有精确 Casorati 行列式（`30D`）：
$$
D_{n+2}:=\det\begin{pmatrix}p_n&p_{n+1}&p_{n+2}\\q_n&q_{n+1}&q_{n+2}\\r_n&r_{n+1}&r_{n+2}\end{pmatrix}=((n+1)!)^2(n!)^2(16n+17)\qquad(\forall n\ge0).
$$
`30D` 原稿仅验证 $r_n\in\mathbb Z$ 至 $n=1199$，从而不得不把核心整除定理置于未证条件 `[R]` 之下。领导模型与 `30W2-2` 联合**完全无条件地证明了 `[R]`**（并获 `30I-1` 独立审核确认）：

### 4.1 定理 30D.1（二重积分、散度证书与 $r_n\in\mathbb Z$ 无条件证明）【已证定理】

令 $s_n:=4p_n-2q_n-r_n$（初值 $0,1,24$），并定义光滑二重积分
$$
I_n:=\int_0^1\!\!\int_0^1 e^{1-xy}\bigl(x(1-x)y(1-y)\bigr)^n\,dx\,dy\qquad(n\ge0).
$$
1. **精确显式符号散度证书**：记 $X=x(1-x),\ Y=y(1-y),\ W=XY$，令 $\mathcal L_n$ 为上述 Aptekarev 递推算子。存在显式多项式 $P_{\mathrm{cert}}(x,y;n)\in\frac12\mathbb Z[x,y,n]$（含 22 个 $(x,y)$ 项，双次数 $(4,5)$，$n$-次数 $4$，完整系数内嵌于 [check30.py](check30.py)；`30W2-2` 亦给出等价的 44-单项式稀疏代表元），在 $\mathbb Q[x,y,n]$ 中恒等满足
$$
\mathcal L_n\bigl[e^{1-xy}W^n\bigr]=\frac{\partial}{\partial x}\Bigl(e^{1-xy}X^{n-1}Y^{n-2}P_{\mathrm{cert}}(x,y;n)\Bigr)+\frac{\partial}{\partial y}\Bigl(e^{1-xy}X^{n-2}Y^{n-1}P_{\mathrm{cert}}(y,x;n)\Bigr).
$$
当 $n\ge2$ 时，$X^{n-1}$ 在 $x\in\{0,1\}$ 恒为零，$Y^{n-1}$ 在 $y\in\{0,1\}$ 恒为零，故由散度定理全部边界项精确消失，立得 $\mathcal L_n[I]=0$（$\forall n\ge2$）。
2. **无奇点初等求值与 $s_n^{\mathrm{int}}\in n!\mathbb Z$**：对 $y$ 作 $n$ 次分部积分得 $\int_0^1 e^{-xy}y^n(1-y)^n\,dy=n!x^{-n}\sum_{k=0}^n p_k\int_0^1 e^{-xy}y^k\,dy$（$p_k=(-1)^k\binom nk\binom{n+k}{k}$），保持不完全 Gamma 函数 $\gamma(k+1,x)=\int_0^x e^{-t}t^k\,dt=O(x^{k+1})$ 完整而不拆奇异项，立得 $J_n=e^{-1}I_n=n!\sum_{k,r=0}^n p_k(-1)^r\binom nr J_{r,k}$，其中
$$
J_{r,k}:=\int_0^1 x^{r-k-1}\gamma(k+1,x)\,dx=
\begin{cases}
\dfrac{k!-r!+e^{-1}(A_r-A_k)}{r-k},&r\ne k,\\
k!\operatorname{Ein}(1)-k!H_k+e^{-1}D_k,&r=k,
\end{cases}
$$
这里 $A_m=m!\sum_{u=0}^m\frac1{u!}\in\mathbb Z$、$D_k=\sum_{l=1}^k\frac{k!A_{l-1}}{l!}\in\mathbb Z$（对 $x\to0^+$ 边界严格为零，无隐藏常数项）。乘以 $e$ 合并即得
$$
I_n=(e\gamma+\delta)q_n-e p_n-s_n^{\mathrm{int}},
$$

**第 31 轮补注（项目发起人提出）。** 对 $d\ge1$，$A_m=\sum_{j=0}^m m^{\underline j}\equiv\sum_{j<d}m^{\underline j}\pmod d$。长乘积含 $d$ 的倍数，超过 $m$ 的项为零。右端为整系数多项式，模 $d$ 仅依赖 $m\bmod d$。对不同非负指标取 $d=|r-k|$，即得 $(A_r-A_k)/(r-k)$ 为整数。

且由对 $x$ 先分部积分再对 $y$ 展开 $(1-y)^n$（领导模型 `lead_lab10`）或上述 $J_{r,k}$ 精确和均可验证 **$s_n^{\mathrm{int}}$ 的每一项均被 $n!$ 整除**，故 $s_n^{\mathrm{int}}\in n!\mathbb Z$（$\forall n\ge0$）。
3. **消除条件 `[R]`**：由 $\mathcal L_n[I]=\mathcal L_n[q]=\mathcal L_n[p]=0$（$n\ge2$）得 $\mathcal L_n[s^{\mathrm{int}}]=0$，核对初值 $(s_0^{\mathrm{int}},s_1^{\mathrm{int}},s_2^{\mathrm{int}})=(0,1,24)=(s_0,s_1,s_2)$，从而对一切 $n\ge0$ **无条件成立**
$$
s_n=s_n^{\mathrm{int}}\in n!\mathbb Z,\qquad r_n=4p_n-2q_n-s_n\in\mathbb Z. \qquad\square
$$
*(注：控制收敛给出精确渐近 $I_n\sim\frac{\pi e^{3/4}}{4}16^{-n}n^{-1}$【已证定理】，但因 $q_n\sim(2n)!e^{O(\sqrt n)}$，故 $q_n I_n\to+\infty$，不产生 $(1,e,e\gamma+\delta)$ 的联立丢番图矛盾【反例或障碍】。按规则 36，不对二重积分本身主张国际优先权，仅记录显式散度证书与无条件封闭 `[R]` 的本地严格推进。)*

### 4.2 定理 30D.2（无条件相邻及三连 $\gcd$ 整除定理与反例汇总）【已证定理 / 反例或障碍】

记 $g_n=\gcd(p_n,q_n)$、$G_n^{(2)}=\gcd(g_n,g_{n+1})$、$G_n^{(3,\mathrm{pair})}=\gcd(g_ng_{n+1},g_ng_{n+2},g_{n+1}g_{n+2})$。由 $r_n\in\mathbb Z$ 无条件成立及 Casorati 行列式沿第三行展开，立得对**一切 $n\ge0$ 无条件成立**：
1. **$G_n^{(2)}\mid D_{n+2}$ 且 $G_n^{(3,\mathrm{pair})}\mid D_{n+2}=((n+1)!)^2(n!)^2(16n+17)$**。
2. **精确大素数限制（综合 `30I-1` 与局部初等验算补严）**：
   - 对一切 $n\ge3$ 及素数 $\ell>n+1$，恒有 $v_\ell(16n+17)\le1$（$n\ge16$ 时 $16n+17<(n+1)^2<\ell^2$；$3\le n\le15$ 在 [check30.py](check30.py) 逐项认证；注意 $n=2$ 处 $16\cdot2+17=7^2$）。若 $\ell>n+1$ 同整除三连项 $g_n,g_{n+1},g_{n+2}$，则 $\ell^2\mid G_n^{(3,\mathrm{pair})}\mid D_{n+2}$，与 $v_\ell(D_{n+2})=v_\ell(16n+17)\le1$ 矛盾；加上 $g_0=g_1=g_2=1$，故**对一切 $n\ge0$，不存在任何素数 $\ell>n+1$ 同时整除连续三项 $g_n,g_{n+1},g_{n+2}$**！
   - 对一切 $n\ge4$，至多存在**一个**素数 $\ell>n+1$（必整除 $16n+17$ 且指数为 $1$）同时整除相邻两项 $g_n,g_{n+1}$（注意 $n=3$ 处 $16\cdot3+17=5\cdot13$ 含两个大于 $4$ 的素因子）。
3. **单步公因子下界与相邻消元障碍**：$(n!/L_n)\mid g_n$（[第 17 轮 17A](confluent17.md) 与 `30D`），故 $\log g_n\ge n\log n-2n+o(n)$，仅剥离 Aptekarev 人为引入的 $n!$ 缩放因子；相邻组合 $aL_n+bL_{n+1}$（$\gcd(a,b)=1$）在素数 $\ell$ 处发生真约分必有 $\ell\mid d_n=p_nq_{n+1}-p_{n+1}q_n$，且 $\ell>16n+17$ 时递推模 $\ell$ 非奇异，不存在 Lucas/Dwork 素数带整除。
4. **拦截修正两项 `30D` 初稿漏洞【反例或障碍】**：
   - **否决 `30D` 草稿 `GAP L`**：原稿误称“证明 $\mathcal L_n(\gamma)\to\infty$ 将推出 $\gamma\notin\mathbb Q$”。此推断**逻辑错误**（`30I-1` 与领导模型双路否决）：显式反例 $Q_n=2q_n,\ P_n=q_n+2n+1$（$q_n=\operatorname{nextprime}(n^2)$，$n\ge3$）满足 $P_n/Q_n\to1/2\in\mathbb Q$ 且 $\mathcal L_n(1/2)=(2n+1)/2\to+\infty$！
   - **否证 `30D` 草稿式 (7.5)“Hessami–Pilehrood 清分母 $\gcd$ 恒为 1”猜想**：[check30.py](check30.py) 精确复算验证了 Hessami–Pilehrood 订正分子 $B_n=\sum\binom nk^2k!(2H_{n-k}-H_k)$ 与 $A_n=n!L_n(-1)$ 的精确递推，但同时在 $n=5,7,15$ 检出 $\gcd(\operatorname{num}B_n,A_n)=2,2,11\ne1$（无系统大公因子，但绝非恒等于 $1$）。

---

## 五、30E、30W2-1 与领导模型：任意阶 Stirling 塔的初等 Type-I / Type-II 跨地方乘积公式定理

记无符号第一类 Stirling 阶乘塔 $G_r(z)=\sum_{n\ge0}(-1)^n c(n+1,r+1)z^n$（$r\ge0$），其生成函数满足 $\sum_{r\ge0}G_r(z)y^r=\sum_{n\ge0}(-1)^n(1+y)_n z^n$。在 $z=1$ 处：
- **$p$-进端**：$V_{p,r}:=G_r(1)_p=\sum_{n\ge0}(-1)^n c(n+1,r+1)\in\mathbb Z_p$；
- **实端 Borel–Laplace 和**：$\mathcal G_r:=\int_0^\infty e^{-t}\frac{(-\log(1+t))^r}{r!(1+t)}\,dt=[y^r]\bigl(e\Gamma(-y,1)\bigr)$，其中 $\mathcal G_0=\delta=eE_1(1)$，$\mathcal G_1=-e\bigl(\frac{\gamma^2}{2}+\frac{\pi^2}{12}+\sum_{n\ge1}\frac{(-1)^n}{n^2n!}\bigr)$。

对任意素数集 $S$ 与非零整数 $X$，记 $L_S(X):=\sum_{p\in S}v_p(X)\log p$。

### 5.1 基准 $m=0$（Matala-aho–Zudilin 2017/2018 桥接）与 Hadamard 次数抵消障碍【已证定理 / 反例或障碍】

Track `30E` 精确复核并归因 Matala-aho–Zudilin（`arXiv:1703.02633`）对 $G_0(z)$ 的对角 Padé 构造 $B_N(z)=\sum_{i=0}^N i!\binom Ni^2 z^i$（恰与 Hessami–Pilehrood 的 $A_N=N!L_N(-1)$ 同分母！）：精确 Casorati 行列式 $B_N(1)A_{N+1}(1)-B_{N+1}(1)A_N(1)=(N!)^2$（乘积公式平衡恒为零）；沿算术级数 $B_{pm}(1)\equiv1\pmod p$ 有 $A_{pm}/B_{pm}\to U_p$，而全列比值收敛不可轻率断言（反例 $N=2,p=7$：$B_2=7$ 且 $v_7(U_7-A_2/B_2)=-1$）。此外，任意 $d\times d$ 有理行列式 $D=\det(x_{ij})$（公分母 $q$、实端 $|x_{ij}|_\infty\le\varepsilon$）由 Hadamard 不等式仅给出 $D\ne0\implies q\varepsilon\ge d^{-1/2}$，次数 $d$ 在两翼精确抵消，单凭构造高阶 Hankel 行列式无法降低所需阈值。

### 5.2 定理 30E-I（任意阶 Stirling 塔的显式 Type-I 点态跨地方比较定理）【已证定理】

固定任意整数 $m\ge0$ 与 $N\ge1$，考虑有理函数
$$
\mathcal M_{N,k}^{(m)}(s):=\frac{(N!)^{m+2}(N+1-s)_{k-N}}{\bigl(s(s-1)\cdots(s-N)\bigr)^{m+1}}\qquad(k\ge N).
$$
在每个 $m+1$ 阶极点 $s=j+\varepsilon$（$0\le j\le N$）处展开，设 $F_{N,m,j}(\varepsilon):=\prod_{r=1}^j(1+\varepsilon/r)^{-(m+1)}\prod_{u=1}^{N-j}(1-\varepsilon/u)^{-(m+2)}$，定义有理多项式 $\widetilde P_1,\dots,\widetilde P_{m+1}$（次数 $N$）与 $\widetilde P_0$（次数 $\le N-1$）：
$$
[z^j]\widetilde P_{r+1}(z):=(-1)^{j+r+(m+1)(N-j)}j!\binom{N}{j}^{m+2}[\varepsilon^{m-r}]F_{N,m,j}(\varepsilon),\qquad \widetilde P_0:=-\Bigl[\sum_{r=0}^m\widetilde P_{r+1}G_r\Bigr]_{<N}.
$$
令 $P_r:=L_N^m\widetilde P_r$（$0\le r\le m+1$），$\widetilde R_N^{(m)}:=\widetilde P_0+\sum_{r=0}^m\widetilde P_{r+1}G_r$。则（由领导模型发现、`30W2-1` 独立完证并获 `30I-1` 全面确认）：
1. **整化与精确 $p$-进整除**：$P_0,\dots,P_{m+1}\in\mathbb Z[z]$（整性指缩放后，$m=1,N=2$ 时 $\widetilde P_0(0)=-9/2$）；$[z^k]\widetilde R_N^{(m)}=0$（$0\le k<(m+2)N+m$）；对一切 $k\ge(m+2)N+m$ 有 $[z^k]\widetilde R_N^{(m)}\in(N!)^{m+2}\mathbb Z$，首项系数恰为 $(-1)^N(N!)^{m+2}$（符号与 $m$ 无关）。因而对**一切素数 $p$**：
$$
v_p\!\left(P_0(1)+\sum_{r=0}^m P_{r+1}(1)V_{p,r}\right)\ge (m+2)v_p(N!)+m\,v_p(L_N).
$$
*(注：$m=1$ 时精确数值检查 $N\le80$ 显示极小清分母因子为 $\operatorname{den}(3H_N)\mid L_N$【数值证据 / 研究猜想】)。*
2. **严格正的 $(m+1)$-维立方体实端积分与锐利 Laplace 渐近**：由 Laplace 卷积定理将 $(e^x-1)^N$ 做 $(m+1)$ 重卷积，精确得
$$
\widetilde R_N^{(m)}(1)=(-1)^N N!\,J_{N,m},\qquad J_{N,m}:=\int_{[0,1]^{m+1}}\exp\!\left(1-\frac{1}{t_1\cdots t_{m+1}}\right)\prod_{i=1}^{m+1}\frac{(1-t_i)^N}{t_i}\,dt_1\cdots dt_{m+1}>0,
$$
且一行初等估计立得 $0<J_{N,m}<|\mathcal G_m|<1$（因 $\log(1+t)\le t$）；进一步 `30W2-1` 证明锐利 Laplace 渐近
$$
\log J_{N,m}=-(m+2)N^{(m+1)/(m+2)}+O_m\!\left(N^{m/(m+2)}+\log N\right).
$$
3. **无条件有限 $N$ 跨地方判据与 $\frac{1}{m+2}$ 阈值**：若存在公共有理元组 $(r_0,\dots,r_m)=(u_0/v,\dots,u_m/v)\in\mathbb Q^{m+1}$（$v\ge1$）及素数集 $S$，同时满足 $\mathcal G_r=r_r$（于 $\mathbb R$）与 $V_{p,r}=r_r$（于 $\mathbb Q_p,\ \forall p\in S$，$0\le r\le m$），则单一全局整数 $E_N^{(m)}=v(P_0(1)+\sum_{r=0}^m P_{r+1}(1)r_r)$ 对一切 $N\ge1$ **严格非零**（由 $J_{N,m}>0$），乘积公式立给
$$
\log v-L_S(v)+m\bigl(\log L_N-L_S(L_N)\bigr)+\log N!+\log J_{N,m}-(m+2)L_S(N!)\ge0,
$$
从而无条件推出
$$
\limsup_{N\to\infty}\frac{L_S(N!)}{\log N!}\le\frac{1}{m+2}.
$$
特别地，当 $m=0$ 退回 Matala-aho–Zudilin 的 $1/2$，当 $m\ge1$（例如 $m=1$ 联立 $(\mathcal G_0,\mathcal G_1)$）将点态公共有理值素数集密度严格压低至 $\le\frac{1}{m+2}$。

### 5.3 定理 30E-II（任意阶 Stirling 塔的显式 Type-II 有理超平面跨地方比较定理）【已证定理】

定理 30E-I 检验的是有理**点** $(r_0,\dots,r_m)\in\mathbb Q^{m+1}$。为检验**任意单条有理线性关系（超平面）** $\alpha_0+\sum_{r=0}^m\alpha_{r+1}\mathcal G_r=0$，领导模型构造步进 Mellin–Pochhammer Type-II 多项式（获 `30I-1` 全面审核确认）：固定 $m\ge0,N\ge1$，置 $D=(m+1)N$，对每个 $j\in\{0,1,\dots,m+1\}$ 展开首一整多项式
$$
R^{(j)}(s):=(s-(N+1))^j\prod_{a=1}^N(s-a)^{m+1}=\sum_{k=0}^{D+j}q_k^{(j)}(s)_k\qquad(q_k^{(j)}\in\mathbb Z,\ q_{D+j}^{(j)}=1),
$$
置 $B^{(j)}(z):=\sum_{i=0}^{D+j}(-1)^{D+j-i}q_{D+j-i}^{(j)}z^i\in\mathbb Z[z]$（注：$j=0$ 时 $t^D B^{(0)}(-1/t)$ **恰是 Track 30C 中关于权族 $(e^{-t},e^{-t}\log t,\dots,e^{-t}(\log t)^m)$ 的经典 Type-II 多重 Laguerre 正交多项式**，直接将 `30C` 与 `30E` 统一于同一对象！），并设 $A_r^{(j)}(z):=[B^{(j)}(z)G_r(z)]_{<D+j}\in\mathbb Z[z]$。则：
1. **精确纯单项式 Casorati 行列式（全程非零！）**：
$$
\Delta_N^{(m)}(z):=\det\!\left(B^{(j)}(z),\ A_0^{(j)}(z),\ \dots,\ A_m^{(j)}(z)\right)_{0\le j\le m+1}=(-1)^{m+1}(N!)^{(m+1)(m+2)}\,z^{(m+1)(m+2)N+\frac{m(m+1)}{2}}.
$$
在 $z=1$ 处 $\Delta_N^{(m)}(1)=(-1)^{m+1}(N!)^{(m+1)(m+2)}\ne0$ 对一切 $m\ge0,N\ge1$ 无条件成立。
2. **四行 Vandermonde $p$-进整除**：对 $k=D+j+N+u$（$u\ge0$），$[(-z)^k](B^{(j)}\sum G_r y^r)=(-1)^{D+j}(1+y)_u(u+y)^j\bigl((u+1+y)_N\bigr)^{m+2}$。由 Vandermonde 恒等式 $\frac{(u+1+y)_N}{N!}=\sum_{i=0}^N\binom ui\binom{N+y}{N-i}$ 且 $L_N^t[y^t]\binom{N+y}{N-i}\in\mathbb Z$（与 $u$ 无关！），立得对一切 $0\le j\le m+1,0\le r\le m$ 与一切素数 $p$：
$$
v_p\!\left(L_N^m\bigl(B^{(j)}(1)V_{p,r}-A_r^{(j)}(1)\bigr)\right)\ge (m+2)v_p(N!).
$$
3. **五行初等 $S_N$-归纳实端上界**：将实端余项写为迭代伴随算子 $S_N=(-1)^N e^t\frac{d^N}{dt^N}(e^{-t}t^N\cdot)$ 的 $(m+1)$ 次作用（$S_N(t^r/r!)=\sum_{i=0}^N(-1)^i\binom Ni N!\binom{r+N}{N}\frac{t^{r+N-i}}{(r+N-i)!}$），指数生成系数 $\ell^1$ 范数每步至多乘以 $2^{(k+2)N}N!$，对所有 $0\le j\le m+1,0\le r\le m$ 统一得
$$
\bigl|B^{(j)}(1)\mathcal G_r-A_r^{(j)}(1)\bigr|\le C_{m,r}(\log(N+2))^r C_m^N (N!)^{m+1}=\exp\bigl((m+1)\log N!+O_{m,r}(N)\bigr).
$$
4. **无条件任意阶超平面跨地方定理**：若存在非零整向量 $(\alpha_0,\dots,\alpha_{m+1})\in\mathbb Z^{m+2}\setminus\{0\}$ 及素数集 $S$，同时满足
$$
\alpha_0+\sum_{r=0}^m\alpha_{r+1}\mathcal G_r=0\quad(\text{于 }\mathbb R)\qquad\text{且}\qquad \alpha_0+\sum_{r=0}^m\alpha_{r+1}V_{p,r}=0\quad(\text{于 }\mathbb Q_p,\ \forall p\in S),
$$
则由 $\Delta_N^{(m)}(1)\ne0$，对每个 $N\ge1$ 必存在 $j\in\{0,\dots,m+1\}$ 使单一全局整数 $E_N^{(j)}=L_N^m(\alpha_0 B^{(j)}(1)+\sum_{r=0}^m\alpha_{r+1}A_r^{(j)}(1))\ne0$；应用乘积公式立得
$$
(m+2)L_S(N!)\le(m+1)\log N!+O_{\alpha,m}(N)\quad\Longrightarrow\quad \limsup_{N\to\infty}\frac{L_S(N!)}{\log N!}\le\frac{m+1}{m+2}.
$$
换言之，任何在实端成立的非平凡有理线性关系，必在 Mertens 下密度至少为 $\frac{1}{m+2}$ 的素数集上失效——全过程**完全初等、零 Siegel–Shidlovskii / BCY 黑箱**！
*诚实边界【反例或障碍】*：定理 30E-I 与 30E-II 均为跨地方公共值/公共关系障碍，**均不单独证明** $\delta,\mathcal G_r$ 或 $\gamma$ 在实端的无理性（且 $\mathcal G_1$ 含 $\gamma^2/2+\pi^2/12+\sum\frac{(-1)^n}{n^2n!}$ 而非线性 $\gamma$）。

---

### 5.4 证明补全与适用范围

**I.** 记 $b=m+1$，$D_N(s)=\prod_{j=0}^N(s-j)$。当 $k\ge N$，系数为 $(-1)^k$ 乘 $\mathcal M_{N,k}^{(m)}$ 的有限留数之和。在 $j+\varepsilon$ 处分子中的附加乘积为 $(1-\varepsilon)_{k-j}/(1-\varepsilon)_{N-j}$，恰得所列卷积。除去 $(N!)^{b+1}$ 后在无穷远展开，Laurent 系数为整数，首次出现 $s^{-1}$ 时 $k-N=b(N+1)-1$。实端用 $y=0$ 附近的 Stieltjes 核 $e^{-t}t^y/(\Gamma(1+y)(1+t))$ 对 $t$ 积分。减去前 $N-j$ 个几何项后余下因子 $(-t)^{N-j}$。代入 $y=-\varepsilon$，用 $1/(1+t)=\int_0^\infty e^{-x(1+t)}dx$，Gamma 比消去 $F$ 中多出的一重乘积，得到
$$
(-1)^N(N!)^{b+1}\int_0^\infty e^{-x}(1+x)^{-N-1}
\sum_{j=0}^N\operatorname{Res}_{s=j}\frac{(1+x)^s}{D_N(s)^b}\,dx .
$$
在 $|y|\le1/2$ 上由指数衰减和零附近 $t^{-1/2}$ 可积保证交换。部分分式给出留数和为 $(e^u-1)^N/N!$ 在 $u=\log(1+x)$ 处的 $b$ 重卷积，令 $t_i=e^{-u_i}$ 即得立方体。设 $X=N^{1/(b+1)}$，$v_i=Xt_i$。指数至多 $1-X^b f(v)$，其中 $f=\sum v_i+1/\prod v_i\ge b+1$。保留一份 $e^{-f}$ 保证在对数测度下可积（对数坐标中 $f$ 随范数至少指数增长）。在 $1\le v_i\le1+1/X$ 上 Taylor 展开给指数 $-(b+1)X^b+O_b(X^{b-1})$，盒子测度对数仅损失 $O_b(\log X)$。

**II.** 令 $l=D+j$。指标 $l+a$ 处按 $(-z)^{l+a}$ 取系数后，关于 $y$ 的生成式为 $(-1)^l(1+y)_a R^{(j)}(1+a+y)$。各余项至少从 $l+N$ 开始，该处初始向量为 $(-1)^N y^j((1+y)_N)^{m+2}$ 到 $m$ 次的系数。将 $A$ 列替换为余项的负值。最低次数必须选择前 $m+1$ 行的余项及末行 $B$ 的常数 $(-1)^{D+m+1}$。三角阵给出所列符号与幂次，原阵次数上界 $\sum_j(D+j)-(m+1)$ 恰等于此最低次数。

另给独立高度证明。在 $0,-1,\dots,-k$ 上作有限差分，得 $|q_k^{(j)}|\le 2^k(C_m N)^l/k!$。对 $B$ 的指标 $i$ 取 $k=l-i$，截断卷积中各 Stirling 数至多 $k!$，故两类多项式在 1 的绝对值均不超过 $(C'_m N)^l$，足以使用乘积公式。全文密度专指所列阶乘权重，由 Legendre 公式与 Chebyshev 界等价于 $\sum_{p\in S,p\le N}\log(p)/p$ 除以 $\log N$，不主张自然密度。按此较粗估计，Type II 甚至无需实端关系。


## 六、30F：固定有理 $r$ 下的混合 $E/\text{Э}$ 交点 $F_r(1)=r+\delta$

记 $F_r(z)=e^z\operatorname{Ein}(z)-r(e^z-1)$、$G_r(z)=r+e^zE_1(z)$、$\Xi_r=F_r(1)-(r+\delta)=e(\gamma-r)$、$h_r(z)=1+r(z-1)$。

### 6.1 固定有理 $r$ 的实质定量改进：精确无理指数 $\mu(F_r(1))=2$【已证定理】

对任意固定有理数 $r=a/b\in\mathbb Q$，$F_r(z)$ 是有理 Taylor 系数 $E$-函数（满足 3 阶算子 $\mathcal A_r=(h_rD-r)L$），且由 Beukers（2006）知 $F_r(1)$ 超越。直接应用 Fischler–Rivoal（`arXiv:2312.12043`，定理 1）的单 $E$-值精细定理，得精确无理指数 $\mu(F_r(1))=2$，从而对交点所需的平移与二元形式有
$$
\left|F_r(1)-\left(r+\frac PQ\right)\right|\ge c(r,\varepsilon)(bQ)^{-2-\varepsilon},\qquad |a_0+c_0 F_r(1)|\ge c'(r,\varepsilon)H^{-1-\varepsilon}.
$$
这较第 29F 轮的 $3+\varepsilon$ 是真正的定量收紧（且已达 Dirichlet 最优单值指数 $2$）；但对三元形式 $a+be+cF_r(1)$（$b\ne0$）仍维持 $H^{-2-\varepsilon}$，且对代数无理对照 $\sqrt2,2^{1/3}$ 须采用一般数域指数 $dN^d=18+\varepsilon,81+\varepsilon$（订正了第 29F 轮的 $6+\varepsilon,9+\varepsilon$）。

### 6.2 混合构造、伴随/Green 配对与不相交障碍【已证定理 / 反例或障碍】

1. **同点混合 Padé 奇点障碍**：若全纯系数满足 $A+Be^z+CF_r+DG_r$ 在 $z=0$ 全纯，由 $G_r=-e^z\log z+H_r$ 的对数奇点必强制 $D\equiv0$。
2. **精确伴随与双 Green 配对障碍**：形式伴随 $L^*(v)=zv''+(1+2z)v'+(z+1)v$ 的解空间为 $\operatorname{span}\{e^{-z},e^{-z}\log z\}$，Lagrange 恒等式 $\frac{d}{dz}\mathcal B(u,v)=vL(u)-uL^*(v)$（$\mathcal B=z(vu'-uv')-2zuv$）导出两项配对：
   - 第一配对 $B_0(y)=ze^{-z}(y'-y)$ 满足 $B_0(F_r)-B_0(G_r)=1$，对整个齐次族 $y_c=G_r+e^z(\log z+c)$ 恒不变，对目标 $\gamma-r$ **完全盲视**；
   - 对数配对 $B_1(y)=e^{-z}(z\log z(y'-y)-y)$ 满足 $B_1'(y)=e^{-z}h_r\log z$，精确给出 $F_r(1)=-e\int_0^1 e^{-z}h_r\log z\,dz$ 与 $G_r(1)=e\int_1^\infty e^{-z}h_r\log z\,dz$，但其差仅重新复原普适矩 $\Gamma'(1)=-\gamma,\ \Gamma'(2)=1-\gamma$，无新 $r$-敏感信息。
3. **非相交与非普适边界**：在 $\gamma=r$ 下，Van Assche–Wolfs 的 Gompertz 逼近满足 $Q_n^{2+\varepsilon}U_n=\exp((2+\varepsilon+o(1))n\log n)\to\infty$，即便在收紧后的 $2+\varepsilon$ 阈值下仍远不相交；同时 `30F` 诚实指出，鞍点渐近仅针对已发表清分母形式，不构成阻止所有未来广义 Padé/Borel 构造的普适 $n!$ 不可行定理。

---

## 七、30G：精确特值 $G(p)=-1/2$、奇次幂渐近与奇偶混合移位障碍

沿用 [第 28 轮 28D](gamma28.md) 与 [第 29 轮 29G](gamma29.md) 的层生成函数 $G(z)=\sum_{h\ge1}S_{p^h}z^h$：
1. **精确特值定理【已证定理】**：对**一切素数 $p\ge2$**，由 $z=p$ 处的 Binet 精确裂项（$\sum_{h\ge1}[p^{h-1}/(t^2+p^{2h-2})-p^h/(t^2+p^{2h})]=(t^2+1)^{-1}$）与有理部抵消为 $-\gamma$，结合 $2\int_0^\infty\frac{t\,dt}{(t^2+1)(e^{2\pi t}-1)}=\gamma-\frac12$，精确得到
$$
G(p)=-\frac12\quad(\forall p\ge2),\qquad G_\alpha(p)=\gamma-\alpha-\frac12.
$$
2. **奇次幂增长渐近【已证定理（按 `30I-1` 修复局域误差项为 $O(2^{-2m})$）】**：对 $z=p^{2m+1}$，由 $K=m$ 阶 Binet 余项与 $t_0=m/\pi$ 处 Laplace 局部化（及泊松求和核 $c_p(\theta)=\frac p\pi\sum_{k\in\mathbb Z}\frac{p^{k+\theta}}{p^{2\theta}+p^{2k}}>0$，$\theta_m=\{\log_p(m/\pi)\}$），精确有
$$
G(p^{2m+1})=-m\,c_p(\theta_m)\,A_m\bigl(1+O(m^{-1/2})\bigr)
$$
（[check30.py](check30.py) 在 $p=3,m=5,6$ 验得比值 `1.000702, 1.000199`；局部 $\zeta(2m)$ 误差按 `30I-1` 修为 $1+O(2^{-2m})$）。
3. **奇偶混合移位障碍与特值盲视【反例或障碍】**：由于 $G(p^{2m+1})$ 在极点间与主部 $A_m$ 同阶乘尺度（仅多出因子 $-mc_p(\theta_m)$），导致奇偶混合移位 $\{G(p^j z)\}_{j\in\mathbb Z}$ 出现同阶领项绑定（如 $H_1^2/(H_0H_2)\to1$），无法直接套用定理 29G.1 的单一奇点主部剥离，完整奇偶混合代数无关性仍条件归约于奇次点超渐近引理 O；且由平移不变性，一切移位代数无关定理在 $G$ 与 $G_{1/2},G_{\sqrt2},G_{2^{1/3}}$ 上完全等价，暂不构成 $\gamma$ 无理性入口。

---

## 八、30H：双严格零历史干净室独立探索

1. **30H-1（Mistral 5 Flash，二进三层外推与无 PNT 分母下界）【已证定理 / 路线去重】**：在完全隔离历史下独立构造二进（$p=2$）三层组合 $R_K=-(K+3)H_{2^K-1}+(3K+8)H_{2^{K+1}-1}-2(K+2)H_{2^{K+2}-1}$，满足 $R_K-\gamma=\frac{3K+10}{96}2^{-2K}+O(K2^{-4K})>0$，并仅用 Bertrand 公设的两素数 $p,q\in(2^{K+1},2^{K+2})$ 不依赖素数定理即证 $\operatorname{den}(R_K)\ge pq\ge 2^{2K+1}$ 及 $\operatorname{den}(R_K)|R_K-\gamma|\to\infty$（填补第 27–28 轮 $p=2$ 初等特例，同时拦截修正草稿 $\delta_n$ 中 $H_n,+1/(2n)$ 笔误为 $H_{n-1},-1/(2n)$；路线本质归入调和外推去重）。
2. **30H-2（Inkling 2 Small，Delannoy–Legendre 矩 $M_n$ 的精确求值与不可孤立障碍）【已证定理 / 条件性定理 / 反例或障碍】**：构造全新独立对象——移位 Legendre 多项式 $P_n(x)=\frac1{n!}\frac{d^n}{dx^n}[x^n(1-x)^n]$ 对 $\log\Gamma(1+x)$ 的矩 $M_n:=\int_0^1 P_n(x)\log\Gamma(1+x)\,dx$：
   - **精确求值与几何衰减【已证定理】**：$M_0=\frac{\log(2\pi)}{2}-1$、$M_1=\frac{\log(2\pi)}{6}-\frac{\zeta'(2)}{\pi^2}+\frac{\gamma}{6}-\frac12$、$M_2=\frac{3\zeta(3)}{2\pi^2}-\frac16$；由 Rodrigues 分部积分与 Cauchy 估计得一致几何衰减 $|M_n|\le\mathcal M(2-\sqrt3)^n$；引理 5 证得精确有理部分为 $-\frac{1}{n(n+1)}$（$\forall n\ge1$）。
   - **无条件 $n\ge2$ 脱耦【已证定理】**：由 $P_n\perp\{1,x\}$（$n\ge2$），$\gamma$ 与 $\log(2\pi)$ 从全部 $M_n$（$n\ge2$）中精确消失（偶数 $n$ 仅含 $\zeta(2k+1)/\pi^{2k}$，奇数 $n\ge3$ 仅含 $\zeta'(2k)/\pi^{2k}$；订正草稿 §3 笔误 $\pi^{2k-1}\to\pi^{2k}$）。
   - **不可孤立定理 D（按领导模型与 `30I-1` 精确区分形式空间与实数空间）**：在自由形式 Kummer 符号向量空间中，**无条件**不存在任何非平凡有限有理组合 $\sum c_n M_n=D\gamma+N$（$D\ne0$）【已证定理】；作为实数等式，同一不可孤立结论在集合 $\{1,\gamma,\log(2\pi),\zeta(2k+1)/\pi^{2k},\zeta'(2k)/\pi^{2k}\}_{k\ge1}$ 于 $\mathbb Q$ 上线性无关的条件下成立【条件性定理】。对照试验中 $1/2$ 受阻，$\sqrt2,\ 2^{1/3}$ 通过各自代数核 $(1+x)^{1/2},(1+x)^{1/3}$ 成功产出有效逼近。

---

## 九、30I：前 30 轮全局依赖总审计账本、对抗审查与三问回答

### 9.1 前 30 轮核心成果依赖总审计账本（规则 32 & 35）

| 战略类别 | 代表轮次与定理 | 核心逻辑依赖链 | 当前缺口 / 组合与发表价值 |
|---|---|---|---|
| **A 类：直指 $\gamma$ 无理/超越的活体桥梁（各缺 1 个明确核心引理）** | **A1.** Holonomic 整 $G$-函数零–无穷二分律（`20D.2–20D.3`）+ 非混合商定理（`26A.1`）<br>**A2.** 固定有理 $r$ 混合交点 $\mu(F_r(1))=2$（`29F`, `30F`）<br>**A3.** 任意阶 Stirling 塔 Type-I/II 跨地方比较（`26B`, `30E-I`, `30E-II`） | `19B`$\to$`20D`$\to$`21A–24D`$\to$`26A.1`（Fischler–Rivoal 猜想 2 $\equiv$ 引理 X）<br>Beukers（2006）+ `26A.1` + FR（`2312.12043`）<br>Stirling 塔生成函数 + 初等留数/Vandermonde/纯单项式 Casorati | **A1 所需输入**：缺失引理 X（实端 $\mathcal S_\infty(B)=0\Rightarrow\mathcal S_p(B)=0$ 反向提升）；<br>**A2 所需输入**：需逼近质量 $>2$ 的 Gompertz 逼近或真正混合非消失定理；<br>**A3 所需输入**：需实端到 $p$-进的算术桥梁及从 $\mathcal G_1$ 转向线性 $\gamma$。 |
| **B 类：可相互结合 / 已完成深度融合的定理群** | **B1.** 重叠尺度 + 素数带 + 多底数级联 + 本原形式 $\mathcal L$（`27`, `28`, `29A–29E`, `30A–30B`）<br>**B2.** Mellin–Gamma 字典 + MOP + 无条件 Aptekarev 三连 $\gcd$（`17A`, `30C`, `30D`, `30W2-2`）<br>**B3.** Stirling 塔初等乘积公式 vs. BCY/Shidlovskii（`26B`, `30E-I/II`） | `27`$\to$`28`$\to$`29B–29C`$\to$`30A–30B`<br>`30C` 字典 $\leftrightarrow$ `30E-II` Type-II 多重 Laguerre；`30D` + `30W2-2` 散度证书<br>`30E-II` 初等导出 `26B` 同一 $1/(m+2)$ 密度并首次耦合实端超平面 | **B1** 已完整刻画调和族分母消元与本原高度权衡；<br>**B2** 已打通 Mellin 字典、顶带不变量与 Aptekarev 整数递推；<br>**B3** 实现了第 26 轮与第 30 轮跨地方理论的零黑箱合流。 |
| **C 类：已严格排除 / 封闭的否定性路线（留档防重）** | 纯对数共同表（`11–16`）；有限素数 Gevrey-1 / 非 holonomic 正半径反例（`18B`, `19B`）；局部 Stokes/单值/$p$-曲率/Beurling/CM/线性 Mahler/$q$-Padé（`18C–20C`, `29I-2`）；固定底变深度 $R^{(p)}_{h,d}$ 与多底数级联（`27–29C`, `30B`）；乘法 Mellin 嫁接与 $K$ 阶零点（`30C`, `30W2-2`） | 均附带无条件反例或四目标对照盲视证明 | 严格作为过滤尺与高价值否定性定理留存（规则 20）；仅当引入打破原前提的新结构（如非线性/全素数刚性）方可按规则 37 复审。 |
| **D 类：具有独立成文与发表潜力的定理集群（待外部同行评审与全文核查）** | **集群 1**：变深度/多底数调和分母渐近、精确最优界 $11/12,\ 163/180,\ 1/p$、有效尺度下界与本原高度权衡（`27–30B`）<br>**集群 2**：Holonomic $G$-函数零–无穷二分律 + 非混合商 + 任意阶 Stirling 塔 Type-I/II 跨地方乘积公式定理（`20D`, `26A–26B`, `30E-I/II`）<br>**集群 3**：$\{G(p^{2j}z)\}$ Bernoulli–Dirichlet 代数无关、$G(p)=-1/2$ 与奇次幂渐近（`28D`, `29G.1`, `30G`）<br>**集群 4**：Aptekarev 无条件散度证书三连 $\gcd$ 整除与 Delannoy–Legendre 矩（`30D`, `30W2-2`, `30H-2`） | 全部已完成本地精确复算与跨模型对抗审查 | 集群 1 需对照 Wu–Chen（2018）与 Wu–Yan（2022）（二者仅研究单个 $H_n$）；集群 2 需精确界定相对 Matala-aho–Zudilin（2018）与 Seppälä 的多维新推广边界。 |

### 9.2 强制四目标对照组验证表（规则 24）

| 路线 / 判定结构 | $\gamma$ | $1/2$ | $\sqrt2$ | $2^{1/3}$ | 辨别力结论 |
|---|---|---|---|---|---|
| `30A–30C` 本原线性形式 $\mathcal L$ 与 Mellin 核 | 目标 $A\gamma$，既有构造均 $\mathcal L\to\infty$ | 任一非零本原形式 $\mathcal L\ge1/2$（直接排除） | Pell 渐近分数使 $\mathcal L\to0$ | 连分数渐近使 $\mathcal L\to0$ | 精确区分有理与无理，无假阳性；本原因子 $|A|/g$ 不可省 |
| `30D` Aptekarev 无条件三连 $\gcd$ 与 `GAP L` 纠偏 | $p_n/q_n\to\gamma$，$(n!/L_n)\mid g_n$ | 显式反例 $Q_n=2q_n,P_n=q_n+2n+1\implies\mathcal L_n(1/2)\to\infty$ | $\mathcal L_n(\sqrt2)$ 随 $Q_n$ 增长 | $\mathcal L_n(2^{1/3})$ 随 $Q_n$ 增长 | 彻底证伪“$\mathcal L_n\to\infty\Rightarrow$ 无理”；大素数整除受 $16n+17$ 严格约束 |
| `30E-I/II` Stirling 塔跨地方乘积公式 | 仅约束 $(\mathcal G_0,\dots,\mathcal G_m)$ 与 $(V_{p,0},\dots,V_{p,m})$ | $N=1$ 首行 $2A_1-B_1=0$，须用 $N=2$ 或满秩行列式保证非零 | 全范数 $A_N^2-2B_N^2=-7,-82$（含共轭因子 $\asymp B_N$） | 全范数 $A_N^3-2B_N^3=-15,-622$（含两共轭因子） | 严格要求全共轭范数；不产生伪矛盾，亦不单独推出实端无理 |
| `30F` 固定 $r$ 混合交点 $F_r(1)=r+\delta$ | $F_\gamma$ 非 $E$-函数；$B_0$ 对 $\gamma-r$ 盲视 | 有理系数 $E$-函数，$\mu(F_{1/2}(1))=2$（$2+\varepsilon$） | $d=2$，认证指数 $18+\varepsilon$（订正 `29F`） | $d=3$，认证指数 $81+\varepsilon$（订正 `29F`） | Gompertz 质量 $\to0$，不跨过 $2,18,81$ 任一阈值 |
| `30G` $G(p)=-1/2$ 与 `30H-2` Delannoy 矩 | $G(p)=-1/2$；$M_n$（$n\ge2$）脱耦 $\gamma$ | $G_{1/2}(p)=\gamma-1$；$1/2$ 受有理地板阻断 | $G_{\sqrt2}(p)=\gamma-\sqrt2-\frac12$；$(1+x)^{1/2}$ 产出有效逼近 | $G_{2^{1/3}}$ 平移不变；$(1+x)^{1/3}$ 产出有效逼近 | 高极点移位全盲；$M_n$ 在形式空间不可孤立 $\gamma$ |

### 9.3 30I 跨模型对抗审查与草稿漏洞拦截总表

本轮累计完成 13 组 Open Math OS 会话（第一波 9 组 + 第二波 2 组 + 第三波异构对抗审查 2 组），全部按标准模式回收停机（中途拦截并立即中止了 `30F` 与 `30C` 未授权自启的 Ultramath 群组，零采用其群组输出，严格遵守规则 6）：

| 审查源 | 异构模型 | 审查对象 | 核心裁决与已落地修复 |
|---|---|---|---|
| **`30I-1`** | Kimi K3.1 Pro (`high`) | `30A`, `30B`, `30D`+`[R]`封闭, `30E-I/II`, `30G`, `30H-2` | **`30E-I/II` 全部八项核心命题（含 168 项 Type-I、560 项 Type-II 及精确纯单项式行列式）、`30A` 恒等式/余体积、`30B` 自素数估值、`30D` 无条件 `[R]` 封闭、`30G` 两主公式、`30H-2` 求值/衰减/脱耦全部确认通过**；同时拦截 5 组精确修复/降级：（1）`30A` 补齐 Minkowski 完整半径不等式并订正 $T_h$ 系数为 $-28h^2/M^2$；（2）`30B` 将 $r(r+3)X$ 降级为显式非近抵消条件定理、限定 Dirichlet 阈值为认证上界；（3）`30D` 核实大素数条件（结合本地验算得 $n\ge0$ 三连无大素数、$n\ge4$ 两连至多 1 个）并明确确认否决 `GAP L`；（4）`30G` 修复局部误差为 $O(2^{-2m})$；（5）`30H-2` 明确区分形式空间无条件与实数空间条件定理 D 及 $\pi^{2k}$ 归一化。 |
| **`30I-2`** | GLM 5.4 (`high`) | `30C`, `30E`, `30F`, `30W2-1/2`, 30 轮总账本 | 确认 30C、30E 基准、鞍点估计及 30F。订正 $W(e^z,e^z\log z)=e^{2z}/z$、复合指标分母 $Q_m$ 和原稿计算上限 1199。一般 Type-II 由本文推导。 |
| **领导模型本地断言** | 本地精确符号/有理验证 | 全部初稿与 [check30.py](check30.py) | 额外拦截 4 项实质缺陷：（1）**否证 `30D` 式 (7.5)“Hessami–Pilehrood 清分母 $\gcd$ 恒为 1”**（实测 $n=5,7,15$ 给出 $\gcd=2,2,11$）；（2）修正 `30D`/`30I-1` 关于 $16n+17<(n+1)^2$ 的精确门槛（$n\ge16$ 普遍成立，$n=2$ 为 $7^2$，$n=3$ 为 $5\cdot13$，$n\ge4$ 逐项认证）；（3）补出 `30W2-1` 未发掘的 Type-II 跨地方超平面定理 30E-II（以 $(N!)^{m+1}$ vs $(N!)^{m+2}$ 突破）；（4）拦截 `30H-1` 的 $\delta_n$ 笔误及 `30C`/`30F` 未授权群组。 |

### 9.4 文献定位与第 30 轮三项总目标的诚实回答（规则 36）

- **文献核验定位**：已核对 Wu–Chen（2018，`C. R. Math. 356:129-132`, `arXiv:1711.00184`）与 Wu–Yan（2022，`C. R. Math. 360:53-57`），确认二者研究**单个**调和数 $H_n=u_n/v_n$ 的分母，而非无对数加权多层/多底数组合；核对 Matala-aho–Zudilin（2017/2018，`arXiv:1703.02633`）、Ernvall-Hytönen–Matala-aho–Seppälä（`arXiv:2111.13649`）与 Seppälä（`arXiv:1809.10997`），定理 30E-I/II 是对其 $m=0$ 理论向任意阶无符号 Stirling 塔 $(1,G_0,\dots,G_m)$ 的直接多维推广；核对 Fischler–Rivoal（`arXiv:2301.01158`、`arXiv:2312.12043`）、Van Assche–Wolfs（2025，`arXiv:2404.09799v3`）、Hessami Pilehrood（2013，`arXiv:1010.1420v3`）、Aptekarev（2009，`arXiv:0902.1768`）与 Rivoal（2009, 2012）。
- **对第 30 轮三大核心问题的最终回答**：
  1. *能否构造真正改善本原整数线性形式 $\mathcal L$ 的算术消元机制？* **尚未实现实质净突破，并已查明精确结构性原因**：`30A–30B` 与 `30W2-2` 证明，单纯利用目标公因子 $g=\gcd(|B|,|A|)$、多底数高阶 Binet 消元、或对 Mellin 核做乘法嫁接与顶带投影，在有效小误差区都会被余体积代价（$p^2/p^3$）、跨素数自赋值（$2rX$ / $r(r+3)X$）或顶带残差不变量（$\lvert\Delta I\rvert\ge1/(P Q_m)$）精确抵消。
  2. *能否将现代多重正交逼近与既有分母理论有效融合？* **已在理论结构上打通融合字典，但尚未产出 $\mathcal L\to0$ 序列**：`30C` 与 `30W2-2` 建立了精确 Newton–Laguerre–尾和素数带字典与顶带不变量理论，`30D`+`30W2-2` 无条件封闭了 Aptekarev 三连 $\gcd$ 整除定理，更通过 `30E-II` 将 Type-II 多重 Laguerre 正交多项式直接接入 Stirling 塔的跨地方乘积公式；但所有已知古典逼近族的实端误差仍受制于 $n\log n$ 分母增长。
  3. *能否建立一个特殊情形下的实端与有限地方比较定理？* **已明确取得无条件正面突破**：定理 **30E-I** 与 **30E-II** 以完全初等的构造，在任意阶 Stirling 塔 $(1,G_0,\dots,G_m)$ 上建立了同一全局整数在实端与全部有限地方之间的严格乘积公式比较定理（点态公共有理值素数集密度 $\le\frac{1}{m+2}$；任意有理超平面公共关系素数集密度 $\le\frac{m+1}{m+2}$），同时 `30F` 将固定有理 $r$ 的混合交点单值阈值推进至最优的 $2+\varepsilon$。

**欧拉–马歇罗尼常数 $\gamma$ 的无理性与超越性依然未解决。** 下一阶段的核心进攻点已清晰收束：或将定理 30E-II 的初等跨地方乘积框架从 $(\mathcal G_0,\dots,\mathcal G_m)$ 拓展至直接线性包含 $\gamma$ 的混合核，或在 `20D`/`26A`（引理 X）与 `30F`（质量 $>2$ 的 Gompertz / 混合双边构造）上寻找真正的结构性跃迁。
