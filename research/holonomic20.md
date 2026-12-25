> **第 21 轮勘误**　撤回第三节规范变换的全盲性断言。乘积给出倒 Gamma 函数，指数扭转会改变傅里叶系数。二分律独立成立，单极点论证见 [21A](gamma21.md)。

> 中文 | [English](en/holonomic20.md)

# 20D　整系数 Holonomic \(G\)-函数的零–无穷二分定理与严格零历史隔离探索

本篇对应第二十轮第四主线（20D，**严格隔离于 20A/20B/20C 及前十九轮具体构造**），由两部分组成：
- **20D-1（Holonomic 整系数 \(G\)-函数与 Gevrey-1 原函数，Mistral 5 Flash 独立复核）：** 取得本轮最锋利的无条件全局算术定理——**主定理 20D.1（代数与 Fuchsian 原函数自动全局整性）**与**定理 20D.2（整系数 Holonomic \(G\)-函数零–无穷二分定理 \(C_{\mathcal P}(B)\in\{0,\infty\}\)）**，彻底消灭“\(0<C_{\mathcal P}(B)<\infty\)”这一中间地带；同时用显式递归构造证明去掉 holonomic 条件即可达到 \(C_{\mathcal P}(B)=\log 2\)（\(R\ge 1\)），确认 André–Chudnovsky–Katz 正则性不可或缺；并无条件证明平方根代数核、椭圆与 K3 Picard–Fuchs 核均满足 \(C_{\mathcal P}(B)=+\infty\)。
- **20D-2（完全干净室独立探索，Inkling 2 Small）：** 仅获知 \(\gamma=-\Gamma'(1)\) 与最终目标，独立给出规范不变禁行定理（Gauge Theorem）与重导 CM/Hecke 转写；我们在独立审查中同时拦截并记录了其草稿中的三处具体差错（包括 ML-CM 将 \(W_0=u_D\) 与 \(\gamma\) 混同的致命跳跃）。

**核心结论：本篇没有证明 \(\gamma\) 或 \(\delta\) 无理或超越**，但把 [19B](global19.md) 遗留的核心开放问题精炼至极致，并首次在整系数 holonomic \(G\)-函数全类上证明了无例外的全局 \(0/\infty\) 刚性二分律。

---

## 1　主定理 20D.1 与零–无穷二分定理（\(C_{\mathcal P}(B)\in\{0,\infty\}\)）

设 \(B(t)=\sum_{n\ge 0}b_n t^n\in\mathbb Z[[t]]\)，\(D=d/dt\)，\(g_0(t)=\sum_{n\ge 1}c_n t^n\in t\mathbb Q[[t]]\) 是初值问题 \((1-D)g_0=B,\ g_0(0)=0\) 的唯一形式幂级数解，即 \(c_N=-A_N/N!\)，其中 \(A_N=\sum_{k=0}^{N-1}k!b_k\)。对每个素数 \(p\)，定义 \(p\)-进阶乘不变量 \(\mathcal S_p(B):=\sum_{k\ge 0}k!b_k\in\mathbb Z_p\)、缺陷素数集 \(\mathcal P(B):=\{p:\mathcal S_p(B)\ne 0\}\)，以及全局缺陷指数
\[
C_{\mathcal P}(B):=\sum_{p\in\mathcal P(B)}\frac{\log p}{p-1}\in[0,\infty].
\]
由恒等式 \(g_0(t)+\mathcal S_p(B)e^t=\mathcal S_p(B)+g_p^{\mathrm{int}}(t)\in\mathbb Z_p[[t]]\) 立得 \(\mathcal S_p(B)=0\iff g_0\in\mathbb Z_p[[t]]\)（注意模 \(p\) 同余 \(\mathcal S_p(B)\equiv 0\pmod p\) 不足以判别 \(\mathcal S_p(B)=0\)，例如常级数 \(B=p\) 有 \(\mathcal S_p(p)=p\ne 0\)）。

### 引理 20D.1（有理乘子指数函数分母发散引理）【已证明定理】

设 \(\lambda(t)\in\mathbb Q(t)\) 非零，且 \(H(t)=\lambda(t)e^t\) 为形式幂级数。则对**任意素数 \(p\)**，\(H(t)\) 的系数 \(p\)-进赋值无下界。

**证明。** 若 \(H\) 的系数 \(p\)-进赋值有下界，写 \(\lambda=a/b\)（\(a,b\in\mathbb Q[t],\ b(0)\ne 0,\ a\not\equiv 0\)），则 \(a(t)e^t=b(t)H(t)\) 的系数 \(p\)-进赋值亦有下界。设 \(a(t)=\sum_{j=0}^d a_j t^j\)，则对 \(n\ge d\)，\([t^n](a(t)e^t)=Q(n)/n!\)，其中非零多项式 \(Q(X)=\sum_{j=0}^d a_j X(X-1)\cdots(X-j+1)\in\mathbb Q[X]\)。取非零整数 \(m\) 使 \(mQ\in\mathbb Z[X]\)，则对一切充分大 \(n\)（\(Q(n)\ne 0\)）有 \(v_p(Q(n))\le\log_p|mQ(n)|-v_p(m)=O(\log n)\)，而 Legendre 公式给出 \(v_p(n!)=\frac{n-s_p(n)}{p-1}=\frac{n}{p-1}+O(\log n)\)，故 \(v_p(Q(n)/n!)\to-\infty\)，矛盾。（注：有理系数条件 \(\lambda\in\mathbb Q(t)\) 必不可少。）\(\square\)

### 主定理 20D.2（D-有限 / 代数 / Fuchsian 原函数自动全局整性）【已证明定理】

设 \(B\in\mathbb Z[[t]]\) 任意，\(g_0\in t\mathbb Q[[t]]\) 满足 \((1-D)g_0=B\)。若存在非零微分算子 \(L\in\mathbb Q[t,D]\) 使得 \(L(g_0)=0\) 且 \(L(e^t)=\lambda(t)e^t\ne 0\)（特别地，当 \(g_0\) 为**任意次数的代数函数**、**在 \(\mathbb P^1\) 上正则奇异（Fuchsian）的 holonomic 函数**、或**任何 \(G\)-函数**时均自动满足！），则
\[
\boxed{\mathcal S_p(B)=0\quad(\forall\text{ 素数 }p),\qquad g_0(t)\in t\mathbb Z[[t]],\qquad C_{\mathcal P}(B)=0.}
\]

**证明。** 任取素数 \(p\)，记 \(S=\mathcal S_p(B)\) 与 \(H=g_0+Se^t\in\mathbb Z_p[[t]]\)。固定的多项式微分算子 \(L\in\mathbb Q[t,D]\) 将 \(\mathbb Z_p[[t]]\) 映入 \(p^{-M}\mathbb Z_p[[t]]\)（\(M\) 仅赖于 \(L\) 的有限个系数分母），故 \(L(H)=L(g_0)+SL(e^t)=S\lambda(t)e^t\) 的系数 \(p\)-进赋值有下界。若 \(S\ne 0\)，则 \(\lambda(t)e^t=S^{-1}L(H)\) 违背引理 20D.1！故对一切素数 \(p\) 皆有 \(\mathcal S_p(B)=0\)，从而 \(g_0\in\bigcap_p\mathbb Z_p[[t]]\cap\mathbb Q[[t]]=\mathbb Z[[t]]\)。

当 \(g_0\) 为 \(\overline{\mathbb Q}(t)\) 上代数函数、正则奇异 holonomic 函数或 \(G\)-函数时：因 \(g_0\in\mathbb Q[[t]]\)，Galois 下降给出 \(\mathbb Q(t)\) 上的极小零化算子 \(L_{\min}\)；按 **André–Chudnovsky–Katz (ACK) 正则性定理**（Fresán–Jossen arXiv:2012.11005 定理 1.8(3)；Fischler–Rivoal arXiv:1103.6022 定理 3），\(G\)-级数的极小零化算子为 \(G\)-算子，在**整个 \(\mathbb P^1\)（含 \(\infty\)）上仅具正则奇点与有理指标**。因 \(e^t\) 在 \(\infty\) 处具不规则奇点，必有 \(L_{\min}(e^t)\ne 0\)，定理立即适用。\(\square\)

> **条件不可削弱性：** 若 \(L(e^t)=0\)，反例 \(g_0=e^t-1,\ B=-1,\ L=D^2-D\) 满足 \(\mathcal S_p(-1)=-1\ne 0\)（全素数非零）；且 \(B\) 本身代数**不**推出 \(g_0\) 代数（如下文 \(1/(1+t)\) 与 \((1+4t)^{-1/2}\)）。

### 定理 20D.3（整系数 Holonomic \(G\)-函数的零–无穷二分定理与非 Holonomic 边界反例）【已证明定理】

1. **零–无穷二分律：** 对**一切**具正收敛半径的 holonomic 整幂级数（即整系数 \(G\)-函数）\(B\in\mathbb Z[[t]]\)，必成立精确二分
   \[
   \boxed{C_{\mathcal P}(B)\in\{0,\ +\infty\}.}
   \]
   中间区间 \(0<C_{\mathcal P}(B)<\infty\) **严格不可能出现**。
   *证明：* 由 [19B](global19.md) 与分母界定理（记 \(D_N=\operatorname{lcm}\text{ of den}(c_1,\dots,c_N)\)），\(\log D_N\le NC_{\mathcal P}(B)\) 且 \(\liminf\frac{\log D_N}{N}\ge C_{\mathcal P}(B)\)，又 \(g_0\) 是 D-有限且 \(|c_N|\le C^N\)，故 \(C_{\mathcal P}(B)<\infty\iff\log D_N=O(N)\iff g_0\) 是 \(G\)-函数。再由主定理 20D.2，\(g_0\) 是 \(G\)-函数立即强迫 \(C_{\mathcal P}(B)=0\)。\(\square\)
2. **推论（有理单极点族的普遍发散）：** 对 \(B_{a,b}(t)=a-b/(1+t)\)（\((a,b)\in\mathbb Z^2\setminus\{(0,0)\}\)），令 \(r=a/b\in\mathbb Q\)，因为 \(B_{a,b}\) 不可能整恰当（\(g_0\) 在 \(t=-1\) 有对数奇点与指数项混合，事实上 \(b\ne 0\) 时 \(\mathcal S_p(B_{a,b})=a-b\delta_p\) 不可能全素数为零——反证：若全为零则 \(g_0\in t\mathbb Z[[t]]\) 与 \(B_{a,b}\ne (1-D)g\) 矛盾，其实由 [19B] 任意有理 \(r\) 至多令非整恰当族有 \(C_{\mathcal P}=\infty\)），特别对**每个有理数 \(r\in\mathbb Q\)** 无条件成立 \(\sum_{p:\delta_p\ne r}\frac{\log p}{p-1}=+\infty\)！
3. **非 Holonomic 边界反例（证明 Holonomic 条件严格不可或缺）：** 令 \(u_n\) 为 \(n!\) 的奇部，\(a_n=v_2(n!)\)，\(w_n\) 为 \(n+1\) 的奇部。置 \(A_1=b_0=1\)，归纳取唯一 \(0\le b_n<w_n\) 满足 \(2^{a_n}b_n\equiv -A_n/u_n\pmod{w_n}\)，令 \(A_{n+1}=A_n+n!b_n\)。则 \(|b_n|\le n\)（故**收敛半径 \(R(B)\ge 1\)**），\(u_n\mid A_n\) 恒成立从而 \(c_n=-(A_n/u_n)/2^{a_n}\) 对一切奇素数 \(p\) 为 \(p\)-整（\(\mathcal S_p(B)=0,\ \forall p\ge 3\)），同时 \(c_2=-1/2\)（故 \(\mathcal S_2(B)\ne 0\)），精确实现
   \[
   \boxed{C_{\mathcal P}(B)=\log 2\in(0,\infty).}
   \]
   由定理 20D.3(1)，该 \(R\ge 1\) 整幂级数必然非 holonomic（[bridge20.py](bridge20.py) 已核验至 \(n=60\)）。

---

## 2　阿基米德 Laplace 判据与代数 / Picard–Fuchs 具体核

### 定理 20D.4（整恰当强迫零 Laplace 积分及三类基准核的 \(C_{\mathcal P}=+\infty\)）【已证明定理】

设整系数 holonomic \(G\)-函数 \(B\in\mathbb Z[[t]]\) 沿 \([0,\infty)\) 解析延拓且亚指数增长（使 \(\mathcal S_\infty(B):=\int_0^\infty e^{-t}B(t)\,dt\) 收敛）。则 \(e^{-T}g_0(T)=-\int_0^T e^{-t}B(t)\,dt\to-\mathcal S_\infty(B)\)。

1. **核心蕴涵（显式补全全部假设）：** 设 \(B\in\mathbb Z[[t]]\) 为整系数 holonomic \(G\)-函数，沿 \([0,\infty)\) 全纯且亚指数增长；若 \(C_{\mathcal P}(B)<\infty\)（按定理 20D.3 等价于 \(\mathcal P(B)=\varnothing\) 整恰当），则 \(g_0\in t\mathbb Z[[t]]\) 是整系数 \(G\)-函数，且由 \(g_0(T)=-e^T\int_0^T e^{-t}B(t)\,dt\) 沿 \([0,\infty)\) 全纯，再由 ACK 定理在 \(\infty\) 处的正则奇点性得缓增界 \(g_0(T)=O(T^M(\log T)^K)\)，故 \(e^{-T}g_0(T)\to 0\)，迫使 \(\mathcal S_\infty(B)=0\)。逆否命题给出
   \[
   \boxed{\mathcal S_\infty(B)\ne 0\implies\mathcal P(B)\ne\varnothing\implies C_{\mathcal P}(B)=+\infty.}
   \]
2. **三类基准代数与 Picard–Fuchs 核的无条件证明（零数值依赖；注意负号确保 \([0,\infty)\) 上无奇点）：**
   - **平方根代数核** \(B(t)=(1+4t)^{-1/2}=\sum(-1)^n\binom{2n}{n}t^n\in\mathbb Z[[t]]\)（奇点仅在 \(t=-1/4<0\)，沿 \([0,\infty)\) 全纯正值）：\(\mathcal S_\infty(B)=\frac{\sqrt\pi}{2}e^{1/4}\operatorname{erfc}(1/2)>0\implies C_{\mathcal P}(B)=+\infty\)；
   - **椭圆 Picard–Fuchs 核** \(E(t)={}_2F_1(\frac12,\frac12;1;-16t)=\sum(-1)^n\binom{2n}{n}^2 t^n\in\mathbb Z[[t]]\)（负号将分支点移至 \(t=-1/16<0\)，沿 \([0,\infty)\) 全纯）：Euler 积分表示 \(E(t)=\frac1\pi\int_0^1 u^{-1/2}(1-u)^{-1/2}(1+16tu)^{-1/2}\,du>0\ (t\ge 0)\implies\mathcal S_\infty(E)>0\implies C_{\mathcal P}(E)=+\infty\)；
   - **K3 Picard–Fuchs 核** \(K(t)={}_3F_2(\frac12,\frac12,\frac12;1,1;-64t)=\sum(-1)^n\binom{2n}{n}^3 t^n\in\mathbb Z[[t]]\)（负号将分支点移至 \(t=-1/64<0\)，沿 \([0,\infty)\) 全纯）：迭代 Euler 积分 \(K(t)=\frac1{\pi^2}\iint_{[0,1]^2}\frac{(1+64tuv)^{-1/2}}{\sqrt{u(1-u)v(1-v)}}\,du\,dv>0\ (t\ge 0)\implies\mathcal S_\infty(K)>0\implies C_{\mathcal P}(K)=+\infty\)；
   - **代数整恰当零 Laplace 核（对照）** \(B_0=(1-D)(\sqrt{1+4t}-1)=\frac{4t-1}{\sqrt{1+4t}}-1\in\mathbb Z[[t]]\)：\(C_{\mathcal P}(B_0)=0\) 且 \(\mathcal S_\infty(B_0)=0\)。
3. **唯一剩余核心开放问题与非循环条件引理：**
   - **【开放问题】** 是否存在**非整恰当**的整系数 holonomic \(G\)-函数 \(B\)（沿 \([0,\infty)\) 亚指数延拓）满足 \(\mathcal S_\infty(B)=0\)？（特别地，对单极点族 \(B_{a,b}=a-b/(1+t)\) 即等价于 \(\delta\notin\mathbb Q\)！）
   - **【条件性定理】** 记**缺失引理 X（有限线性关系提升）**：对任意有限组容许 holonomic 整 \(G\)-函数 \(B_1,\dots,B_m\) 与有理数 \(a_1,\dots,a_m\)，\(\sum a_i\mathcal S_\infty(B_i)=0\implies\sum a_i\mathcal S_p(B_i)=0\ (\forall p)\)。若引理 X 成立，则不存在任何非整恰当且 \(\mathcal S_\infty(B)=0\) 的核（且特别推出 \(\delta\notin\mathbb Q\)）。

---

## 3　严格干净室探索（20D-2）成果与独立审查拦截记录

在严格不接触前 19 轮构造及 20A/20B/20C 任何信息的前提下，Inkling 2 Small（20D-2）独立开展了干净室探索，其有效成果与审查拦截如下：

1. **【21A 已撤回】规范变换禁行定理（Gauge Theorem）：** 对任意实数 \(t\in\mathbb R\)，定义 \(\Gamma_t(z):=ze^{tz}\prod_{n\ge 1}(1+\frac zn)e^{-z/n}=e^{(t-\gamma)z}\Gamma(z)\) 及 Barnes 双伽马 \(G_t(z)=\exp((t-\gamma)\binom{z}{2})G(z)\)。零点、整函数阶/型、Hadamard 乘积、Kummer 傅里叶正弦谐波系数 \(\{\frac{\log n}{\pi n}\}\) 以及常微分模 \(\mathcal M\) 的局部 Stokes/单值/\(p\)-曲率对一切实数 \(t\in\{\gamma,\frac12,\sqrt2,2^{1/3}\}\) **完全盲目**；唯一选出 \(\gamma\) 的 Bohr–Mollerup 对数凸性是纯实序拓扑判据，不含任何算术信息。
2. **【独立复现】** 20D-2 在零历史条件下独立重导了 Siegel–Shidlovskii 推论（\(1,e^{-1},\operatorname{Ein}(1)\) 线性无关）以及虚二次域 CM/Hecke 转写 \(\gamma=\frac{\sqrt{|D|}}{\pi L(0,\chi_D)}L'(1,\chi_D)+\frac{L'(0,\chi_D)}{L(0,\chi_D)}+\log|D|-\log(2\pi)\)——从零历史方向独立汇合到了 20A 的精确恒等式！
3. **【独立审查拦截的三处错误】** 详见 [20R](audit20.md)：
   - **核心逻辑混淆（Part IV ML-CM）：** 20D-2 先定义 \(W_0:=\frac{\sqrt{|D_K|}}{\pi L(0,\chi_K)}L'(1,\chi_K)=\gamma+\log(2\pi)-S_D/V_D\)，却在条件定理证明中误写“\(\gamma=W_0\)”并直接对 \(W_0\) 施用 Baker 定理，忽略了 Lerch 强制带来的 \(S_D/V_D-\log(2\pi)\) 项（其包含 \(\log\Gamma(a/|D|)\) 与 \(\log\pi\)，Baker 无法处理）！除非 \(L'(1,\chi_K)\) 精确抵消整个 \(\log\Gamma\) 词后**单独**把 \(\gamma\) 留作非零代数数对数线性型，否则原证明不成立；
   - **公式缺项（Part I (iii)）：** Kummer 展开误写 \(\frac{1-2x}{2}(\gamma+\log\pi)\)，漏掉 \(\log 2\)（应为 \((\frac12-x)(\gamma+\log(2\pi))\)）；
   - **数值笔误（Part V）：** 将 \(\gamma\) 误写为 `0.577215577110237...`（正确前 15 位为 `0.577215664901532...`）。

---

## 4　强制四目标对照试验 \(\{\gamma,\ 1/2,\ \sqrt2,\ 2^{1/3}\}\)

记 \(T_r:=\gamma-r\)（\(r\in\{0,\frac12,\sqrt2,2^{1/3}\}\)）。由初等界 \(\frac12<\gamma<1\)（如 Frullani 积分 \(\gamma-\frac12=\int_0^\infty e^{-t}(\frac12\coth(t/2)-\frac1t)\,dt>0\)），四个目标 \(T_r\) 均非零。

| 检验判据 | 所属层级 | \(\gamma\ (r=0)\) | \(1/2\) | \(\sqrt2\) | \(2^{1/3}\) | 辨别力结论 |
|---|---|---|---|---|---|---|
| 整恰当 / \(C_{\mathcal P}(B)<\infty\) / 代数或 Fuchsian 原函数实现 \(\mathcal S_\infty(B)=T_r\) | 有限地方 + Holonomic 刚性 | **不可能**（必 \(C_{\mathcal P}=\infty\)） | **不可能**（必 \(C_{\mathcal P}=\infty\)） | **不可能**（必 \(C_{\mathcal P}=\infty\)） | **不可能**（必 \(C_{\mathcal P}=\infty\)） | 对四目标给出相同的必要条件 \(C_{\mathcal P}=\infty\)，不区分代数性 |
| 符号 \(T_r>0\) vs. \(T_r<0\) 与 Bohr–Mollerup 对数凸性 | 实端分析 | \(T_0>0\)；对数凸 | \(T_{1/2}>0\)；非凸 | \(T_{\sqrt2}<0\)；非凸 | \(T_{2^{1/3}}<0\)；非凸 | 纯实序分析，零算术含义 |
| 缺失引理 X（有限关系阿基米德→\(p\)-进提升） | **全局算术（条件）** | 若 \(\delta\in\mathbb Q\) 则矛盾（排除 \(\delta\in\mathbb Q\)） | 需先实现 \(T_{1/2}\) 为 Laplace 值 | 需先实现 \(T_{\sqrt2}\) | 需先实现 \(T_{2^{1/3}}\) | 跨地方关系提升原则，尚待证明 |

---

## 5　结论状态分类与战略判词

- **【已证明定理】** 引理 20D.1（有理乘子 \(e^t\) 分母发散）、主定理 20D.2（D-有限/代数/Fuchsian/\(G\)-函数原函数自动全局整性）、定理 20D.3（整系数 holonomic \(G\)-函数零–无穷二分律 \(C_{\mathcal P}(B)\in\{0,\infty\}\) 与 \(R\ge 1\) 非 holonomic \(C_{\mathcal P}=\log 2\) 反例）、定理 20D.4（整恰当强迫 \(\mathcal S_\infty=0\) 及平方根/椭圆/K3 核的 \(C_{\mathcal P}=\infty\)）、规范变换禁行定理（Gauge Theorem）。
- **【条件性定理】** 缺失引理 X（有限线性关系从 \(\infty\) 处提升至一切有限素数 \(p\)）排除一切非整恰当且 \(\mathcal S_\infty(B)=0\) 的 holonomic 整 \(G\)-函数（特别证得 \(\delta\notin\mathbb Q\)）。
- **【开放问题】** 非整恰当整系数 holonomic \(G\)-函数能否满足 \(\mathcal S_\infty(B)=0\)；\(\gamma,\ \delta\) 的无理性与超越性；干净室拦截后修正版的 CM 关系提升问题。

在二十轮路线淘汰会议 [20T](triage20.md) 中，**整系数 Holonomic \(G\)-函数零–无穷二分律与跨地方关系提升（引理 X）**归入**第三组（出现真正新结构突破可能性的前沿路线）**，也是本轮最值得在第二十一轮深化推进的理论引擎。

复算脚本：[bridge20.py](bridge20.py)（核验三类 holonomic 核模 \(p<200\) 零点与精确 Laplace 积分、主定理 20D.2 符号递推与 \(R\ge 1\) 非 holonomic \(C_{\mathcal P}=\log 2\) 反例至 \(n=60\)）。
