> 中文 | [English](en/global19.md)

# 19B　全局正收敛半径整系数 \(G\)-函数与 Gevrey-1 算术约束：精确 \(e^t\)-缺陷对偶、自动整性与全素数非 holonomic 反例

本篇对应第十九轮第二优先级主线，直接承接 [18B](gevrey18.md) 提出的开放问题：当禁止 [18B.2](gevrey18.md) 中极点趋近原点的有限素数构造、强制要求 Borel 核满足**整系数 \(B(t)\in\mathbb Z[[t]]\) + 严格正收敛半径 \(R>0\) + 正实轴解析亚指数增长 + Gevrey-1** 时，是否存在真正有效的全局算术约束，以及它能否通过 \(1/2\)-试纸检验？**本篇没有证明 \(\gamma\) 或 \(\delta=eE_1(1)\) 无理或超越。**

---

## 1　精确实端–\(p\) 进 \(e^t\)-缺陷对偶与 \(G\)-函数充要判据

设 \(B(t)=\sum_{n=0}^\infty b_n t^n\in\mathbb Z[[t]]\)，定义整数部分和 \(A_m:=\sum_{n=0}^m n!b_n\)（\(A_{-1}=0\)）以及对每个素数 \(p\) 的 \(p\)-进阶乘和
\[
\mathcal S_p(B):=\sum_{n=0}^\infty n!b_n=\lim_{m\to\infty}A_m\in\mathbb Z_p.
\]
方程 \((1-\partial_t)g=B\) 存在唯一满足 \(g_0(0)=0\) 的形式有理幂级数解
\[
g_0(t)=-\sum_{k=1}^\infty \frac{A_{k-1}}{k!}\,t^k\in t\mathbb Q[[t]].
\]
当 \(B\) 具正收敛半径 \(R(B)>0\) 且沿 \([0,\infty)\) 解析并呈亚指数增长时，记 \(\mathcal S_\infty(B):=\int_0^\infty e^{-t}B(t)\,dt\)。

### 定理 19B.1（精确 \(e^t\)-缺陷分解、有限估值证书与局部半径定理）

对任意 \(B\in\mathbb Z[[t]]\) 与任意素数 \(p\)：

1. **精确 \(e^t\)-缺陷分解（不依赖双重级数重排）：** 在 \(\mathbb Q_p[[t]]\) 中恒有
   \[
   g_0(t)=-\mathcal S_p(B)(e^t-1)+g_p^{\mathrm{int}}(t),
   \qquad
   g_p^{\mathrm{int}}(t):=\sum_{k=1}^\infty\Bigl(\sum_{n=k}^\infty\frac{n!}{k!}b_n\Bigr)t^k\in t\mathbb Z_p[[t]].
   \]
2. **有限估值证书：** 对一切 \(N\ge 1\)，\(v_p(\mathcal S_p(B)-A_{N-1})\ge v_p(N!)\)。故
   \[
   \mathcal S_p(B)\ne 0\iff \exists N\ge 1,\ v_p(A_{N-1})<v_p(N!),
   \]
   且此时 \(v_p(\mathcal S_p(B))=v_p(A_{N-1})\)。特别地 \(\mathcal S_p(B)\equiv A_{p-1}\pmod p\)。
3. **局部精确性与精确 \(p\)-进收敛半径：** 记 \(c_k=[t^k]g_0=-A_{k-1}/k!\)，以下三条件等价：
   - \(\mathcal S_p(B)=0\)；
   - \(B=(1-\partial_t)h\) 对某个 \(h\in t\mathbb Z_p[[t]]\) 成立（\(p\)-进整恰当）；
   - \(R_p(g_0)\ge 1\)（全部 \(c_k\in\mathbb Z_p\)）。

   反之，若 \(\mathcal S_p(B)\ne 0\)（记 \(r=v_p(\mathcal S_p(B))\)），则对一切满足 \(v_p(k!)>r\) 的 \(k\) 有严格超度量等式 \(v_p(c_k)=r-v_p(k!)\)，从而精确收敛半径恒为 \(R_p(g_0)=p^{-1/(p-1)}\)。
4. **全局整恰当性的纯算术刻画：** 记非零素数支集 \(\mathcal P(B):=\{p:\mathcal S_p(B)\ne 0\}\)。由于在每个素数处都 \(p\)-整的有理数必为整数，
   \[
   B\text{ 非整恰当（即 }B\notin(1-\partial_t)(t\mathbb Z[[t]])\text{）}
   \iff \mathcal P(B)\ne\varnothing.
   \]
5. **复收敛半径与实端尾积分：** 当 \(R_\infty(B)>0\) 时，由 \(g_0(t)=-e^t\int_0^t e^{-s}B(s)\,ds\) 与 \(B=(1-\partial_t)g_0\) 得 \(R_\infty(g_0)=R_\infty(B)\)。若进一步 \(\mathcal S_\infty(B)=0\) 且 \(B\) 沿 \([0,\infty)\) 亚指数增长，则 \(g_0(x)=\int_0^\infty e^{-u}B(x+u)\,du\) 亦沿 \([0,\infty)\) 亚指数增长。

**证明要点：** 由 \(A_{k-1}=\mathcal S_p(B)-\sum_{n\ge k}n!b_n\) 逐项除以 \(-k!\) 即得第 (1) 项，因为 \(n!/k!\in\mathbb Z\) 在 \(n\to\infty\) 时 \(p\)-进趋零，避免了级数重排。其余各项由超度量三角不等式与 \(v_p(k!)=(k-s_p(k))/(p-1)\) 直接导出。\(\square\)

### 定理 19B.2（\(g_0\) 为 \(G\)-函数的精确充要判据与 Bombieri–André / Chudnovsky 无矛盾性）

设 \(d_n\) 为满足 \(d_n c_k\in\mathbb Z\)（\(1\le k\le n\)）的最小正整数，定义
\[
C_{\mathcal P}:=\sum_{p\in\mathcal P(B)}\frac{\log p}{p-1}\in[0,\infty].
\]
则对任意 \(B\in\mathbb Z[[t]]\) 有精确分母渐近式
\[
\lim_{n\to\infty}\frac{\log d_n}{n}=C_{\mathcal P}.
\]
特别地，若 \(B\in\mathbb Z[[t]]\) 是一个 \(G\)-函数（D-有限、\(R_\infty(B)>0\)），则 \(g_0\) 自动满足 D-有限方程 \(L(1-\partial_t)g_0=0\) 且 \(R_\infty(g_0)=R_\infty(B)>0\)，而**\(g_0\) 自身是 \(G\)-函数当且仅当 \(C_{\mathcal P}<\infty\)**。

* **全局算术障碍审计：** 这直接阻断了利用 Bombieri–André 或 Chudnovsky 局部半径乘积定理制造矛盾的企图：
  - 若 \(C_{\mathcal P}=\infty\)，则 \(g_0\) 的公共分母超指数增长，不满足 \(G\)-函数分母条件，上述定理的前提直接不成立；
  - 若 \(C_{\mathcal P}<\infty\)，则 \(g_0\) 虽是 \(G\)-函数，但全部小半径的乘积满足 \(\prod_{p\in\mathcal P}p^{-1/(p-1)}=e^{-C_{\mathcal P}}>0\)，同样不触发半径乘积矛盾。

**证明要点：** 上界由 \(D_n=\prod_{p\in\mathcal P,\ p\le n}p^{v_p(n!)}\) 与 \(v_p(n!)\le n/(p-1)\) 及控制收敛给出；下界对任意有限子集 \(F\subset\mathcal P\) 利用充分大 \(n\) 处的严格等式 \(v_p(c_n)=v_p(\mathcal S_p)-v_p(n!)\) 取上确界即得。\(\square\)

---

## 2　\(p\)-进整除引理与有理、代数原函数的自动整性

注意：任何 \(B\in\mathbb Z[[t]]\) 都有形式有理级数原函数 \(g_0\in t\mathbb Q[[t]]\)，因此“有理恰当”在形式级数意义下恒成立，必须严格理解为有理函数原函数 \(g\in\mathbb Q(t)\)（或指定的代数函数类）。

### 引理 19B.3（\(p\)-进整除传递引理）

设 \(h=\sum_{n\ge 1}h_nt^n\in t\mathbb Z_p[[t]]\) 满足 \((1-\partial_t)h\in p^a\mathbb Z_p[[t]]\)（\(a\ge 1\)）。则 \(h\in p^a\mathbb Z_p[[t]]\)。

**证明：** 模 \(p^a\) 比较系数得 \(h_n\equiv(n+1)h_{n+1}\pmod{p^a}\)，迭代 \(m\) 次得 \(h_n\equiv\frac{(n+m)!}{n!}h_{n+m}\pmod{p^a}\)。因 \(v_p((n+m)!/n!)\to\infty\) 而 \(h_{n+m}\in\mathbb Z_p\)，立得 \(p^a\mid h_n\) 对一切 \(n\) 成立。\(\square\)

### 定理 19B.4（有理恰当自动整恰当；代数原函数几乎处处整）

1. **有理原函数自动整性：** 设 \(B\in\mathbb Q(t)\cap\mathbb Z[[t]]\) 且 \(B=(1-\partial_t)g\)，其中 \(g\in\mathbb Q(t)\) 且 \(g(0)=0\)。则必有 \(g\in\mathbb Z[[t]]\)，从而对**一切素数 \(p\)** 均有 \(\mathcal S_p(B)=0\)。故在整系数有理核中，**“非有理恰当”与“非整恰当”完全重合**。
2. **单二项式代数原函数刚性：** 若 \(g(t)=\lambda((1+at)^r-1)\)（\(\lambda,a,r\in\mathbb Q\)）满足 \(B=(1-\partial_t)g\in\mathbb Z[[t]]\)，则亦必有 \(g\in\mathbb Z[[t]]\)。
3. **一般代数原函数几乎处处整：** 若 \(g\in t\mathbb Q[[t]]\) 为任意代数幂级数且 \(B=(1-\partial_t)g\in\mathbb Z[[t]]\)，则由 Eisenstein 定理，对除有限多个素数外的一切素数 \(p\)，\(g\) 的系数具有一致有界的 \(p\)-进分母；对 \(p^A g\) 施用引理 19B.3 得 \(g\in\mathbb Z_p[[t]]\)，故 \(\mathcal S_p(B)=0\) 对几乎所有素数成立（特别地 \(C_{\mathcal P}<\infty\)）。

**证明要点：** 对第 (1) 项，若 \(g\) 在 \(\alpha\in\overline{\mathbb Q}\) 有 \(m\) 阶极点，则 \((1-\partial_t)g\) 在 \(\alpha\) 恰有 \(m+1\) 阶极点，故 \(g\) 的每个极点皆为 \(B\) 的极点。固定素数 \(p\)，\(B\in\mathbb Z_p[[t]]\) 在 \(|t|_p<1\) 收敛且系数有界，故 \(B\)（从而 \(g\)）无极点落入 \(|t|_p<1\)，即所有极点满足 \(|\alpha|_p\ge 1\)。部分分式展开给出 \(g\) 的系数仅有有限界 \(p\)-进分母，存在 \(A\ge 0\) 使 \(p^A g\in\mathbb Z_p[[t]]\)。对 \(h=p^A g\) 施用引理 19B.3 得 \(g\in\mathbb Z_p[[t]]\)，遍取所有素数即得 \(g\in\mathbb Z[[t]]\)。第 (2) 项由 \(b_n=g_n(1-ar+an)\) 推出 \(v_p(g_n)\ge -O(\log n)\) 并对比 \(\binom{r}{n}\) 的 \(p\)-进估值迫使 \(g\) 分母有界，再施用引理 19B.3 即得。\(\square\)

---

## 3　无条件全局正收敛半径非 holonomic 全素数反例

如果仅保留“整系数 + 正收敛半径 + 正实轴解析且亚指数增长 + Gevrey-1”而**不施加 holonomic（\(G\)-算子）条件**，全局算术约束是否成立？下面的构造给出彻底的**否定答案**——而且同时攻破**全部素数 \(p\ge 2\)**。

### 定理 19B.5（\(R=1/2\) 全素数单位非 holonomic 反例）

存在显式归纳构造的整系数幂级数 \(B(t)=\sum_{k=0}^\infty c_k\phi(t)^k\in\mathbb Z[[t]]\)（其中 \(\phi(t)=\frac{t}{1+t}\)，\(c_k\in\{-3,-2,-1,0,1,2,3\}\)），同时满足：

1. **精确收敛半径与自然边界：** 复收敛半径精确为 \(R(B)=1/2\)，垂直直线 \(\operatorname{Re}t=-1/2\) 为其自然边界，因而 \(B(t)\) **严格非 holonomic**；
2. **正实轴解析与线性受控：** \(B(t)\) 在整个右半平面 \(\operatorname{Re}t>-1/2\)（包含全正实轴 \([0,\infty)\)）全纯，且对一切 \(t\ge 0\) 有 \(|B(t)|\le 3(1+t)\)；
3. **实端零积分：** \(\mathcal S_\infty(B)=\int_0^\infty e^{-t}B(t)\,dt=0\)；
4. **全素数同时为 \(p\)-进单位：** 对**每一个素数 \(p\ge 2\)**，同时成立 \(\mathcal S_p(B)\in\mathbb Z_p^\times\)（特别地 \(\mathcal S_p(B)\ne 0\)，\(C_{\mathcal P}=\infty\)，且 \(B\) 非整恰当）。

同样方法可构造目标 \(1/2\) 变体：使 \(\mathcal S_\infty(B)=1/2\) 且对一切奇素数 \(p\) 有 \(\mathcal S_p(B)\not\equiv 1/2\pmod p\)（\(p=2\) 处为奇数单位）。

**完整证明：**
1. **矩比严格小于 \(2\)：** 置 \(\mu_k:=\int_0^\infty e^{-t}\phi(t)^k\,dt>0\)。则 \(\mu_0=1\)，\(\mu_1=1-\delta\)，\(\mu_2=2-3\delta\)（\(\delta=eE_1(1)\)）。由 Arb 严格区间认证（见 [global19.py](global19.py)）\(\delta\in[0.596347362323\pm 1.95\times 10^{-13}]<\frac35\)，从而
   \[
   \frac{\mu_1}{\mu_2}=\frac{1-\delta}{2-3\delta}<2.
   \]
   由 Cauchy–Schwarz 不等式，\(\mu_k^2=\bigl(\int e^{-t}\phi^{k-1}\cdot\phi^{k+1}\,dt\bigr)^2\le \mu_{k-1}\mu_{k+1}\)（\(k\ge 1\)），故比值单调递减：对一切 \(k\ge 2\) 均有 \(\frac{\mu_{k-1}}{\mu_k}\le\frac{\mu_1}{\mu_2}<2\)。
2. **Wilson 素数步与合数周期对角化：** 对 \(k\ge 1\)，展开 \(\phi(t)^k=\sum_{n\ge k}(-1)^{n-k}\binom{n-1}{k-1}t^n\in\mathbb Z[[t]]\)，其模 \(p\) 贡献仅依赖于 \(k\le p-1\)，且当 \(k=p-1\) 时仅 \(n=p-1\) 一项非零，由 Wilson 定理得
   \[
   W_{p-1}^{(p)}:=\mathcal S_p(\phi^{p-1})\equiv (p-1)!\equiv -1\pmod p.
   \]
   置初值 \(c_0=1,c_1=-2\)，残差 \(r_1=c_0\mu_0+c_1\mu_1=2\delta-1\in(0,2\mu_1)\)（因 \(\frac12<\delta<\frac34\)），且 \(\mathcal S_2(B)\equiv 1\pmod 2\)。归纳假设 \(|r_{k-1}|\le 2\mu_{k-1}\)。则 \(x_k:=r_{k-1}/\mu_k\) 满足 \(|x_k|\le 2\frac{\mu_{k-1}}{\mu_k}<4\)。长度为 \(4\) 的开区间 \((-x_k-2,-x_k+2)\) 与 \(\{-3,\dots,3\}\) 的交集至少包含**两个**整数候选。
   - 若 \(k+1=p\) 为素数：因为 \(W_{p-1}^{(p)}\equiv -1\pmod p\)，至多有一个候选 \(v\) 使 \(\mathcal S_p\equiv 0\pmod p\)；从余下至少一个合法候选中选取 \(c_k\)，保证 \(|r_k|\le 2\mu_k\) 且 \(\mathcal S_p(B)\not\equiv 0\pmod p\)（后续 \(j\ge p\) 项满足 \(p\mid j!\)，永不改变 \(\mathcal S_p\bmod p\)）。
   - 若 \(k+1\) 为合数：按对角顺序枚举全体最终周期对 \((s_0,P)\in\mathbb Z_{\ge 0}\times\mathbb Z_{\ge 1}\)，弹出最早满足 \(s_0+P\le k\) 的一对并从候选集中删去单值 \(c_{k-P}\)（仍余至少一个候选），强制 \(c_k\ne c_{k-P}\)。
3. **收敛性、实端零积分与自然边界：** 由 \(|r_k|\le 2\mu_k\to 0\) 与控制收敛，\(\mathcal S_\infty(B)=\lim r_k=0\)。因 \(|c_k|\le 3\) 且 \(|\phi(t)|<1\iff\operatorname{Re}t>-1/2\)，\(H(w)=\sum c_k w^k\) 在 \(|w|<1\) 收敛且 \(|B(t)|\le 3/(1-\phi(t))=3(1+t)\)（\(t\ge 0\)）。因每个 \((s_0,P)\) 均在某合数步被对角化排除，有界整序列 \((c_k)\) **绝不最终周期**。由 Fatou 引理，\(H(w)\) 非有理函数；再由 Pólya–Carlson 定理，单位圆 \(|w|=1\) 是 \(H(w)\) 的自然边界。经双全纯 Möbius 拉回 \(w=\phi(t)\)，\(\operatorname{Re}t=-1/2\) 为 \(B(t)\) 的自然边界，故 \(R(B)=1/2\) 且 \(B(t)\) 严格非 holonomic（holonomic 函数仅有有限个奇点）。\(\square\)

> **附：完全初等 Fredholm-gap \(R=1/3\) 反例与半径天花板（`U2 m1`）：** 若希望彻底避开 Pólya–Carlson，可取非 holonomic 种子 \(F(t)=f(\frac{t}{1+2t})\)（\(f(z)=\sum_{j\ge 0}z^{2^j}\) 直接由函数方程 \(f(z)=z+f(z^2)\) 在二进单位根处证出自然边界）配标定块 \(H_m(t)=t^m/(1+t)^{m+1}\)，可得完全初等构造 \(B\in\mathbb Z[[t]]\)，满足 \(R=1/3\)、\(O((1+t)^3)\) 增长、\(\mathcal S_\infty(B)=0\) 及无穷多素数 \(\mathcal S_{p_k}(B)\equiv 1\pmod{p_k}\)。另一方面，由 Pólya–Carlson 定理直接看出一个**半径天花板**：凡沿正实轴延拓越过 \(t=1\) 的非 holonomic 整幂级数，其收敛半径必严格满足 \(0<R<1\)（因为 \(R>1\) 必为多项式，\(R=1\) 且不以单位圆为自然边界必为有理函数）。

---

## 4　单极点循环性、\(1/2\)-试纸与 \((\delta^{(1)},\delta^{(2)},\delta^{(4)})\) 超越性析取

### 命题 19B.6（单极点族的精确循环性与 \(B_{1/2}\) 体检）

对整数 \(c,m\)（\(m\ne 0\)），考虑单极点有理整系数 \(G\)-函数 \(B_{c,m}(t)=c+\frac{m}{1+t}\in\mathbb Z[[t]]\)（\(R=1\)，在 \([0,\infty)\) 有界）。

1. 因存在单极点而 \((1-\partial_t)g\) 将极点阶数严格加 \(1\)，\(B_{c,m}\) 无条件非有理恰当（亦由定理 19B.4 非整恰当，故至少存在一个素数 \(p\) 使 \(\mathcal S_p(B_{c,m})\ne 0\)）。
2. \(\mathcal S_\infty(B_{c,m})=c+m\delta\)，\(\mathcal S_p(B_{c,m})=c+m\delta_p\)。故在该最简单单极点族中存在满足 \(\mathcal S_\infty=0\) 的成员，**当且仅当 \(\delta=eE_1(1)\in\mathbb Q\)（著名开放问题）**。任何仅靠通用全局约束就能排除单极点族零积分成员的定理，都将直接证明 \(\delta\notin\mathbb Q\)。
3. 对试纸样本 \(B_{1/2}=1-\frac{2}{1+t}\)：由初等不等式 \(e^t>1+t\)（\(t>0\)）得 \(\delta>\int_0^\infty e^{-2t}\,dt=\frac12\)，故 \(\mathcal S_\infty(B_{1/2})=1-2\delta<0\)（并非零点）。在 \(2\)-进处，由 \(v_2(n!)\ge 3\)（\(n\ge 4\)）直接算出
   \[
   \delta_2\equiv 1-1+2-6=-4\equiv 4\pmod 8\quad(v_2(\delta_2)=2),
   \qquad
   \mathcal S_2(B_{1/2})=1-2\delta_2\equiv 1\pmod 8.
   \]
   反事实地，若假设 \(\delta=1/2\)，\(B_{1/2}\) 将立即给出一个满足 \(\mathcal S_\infty=0\) 且 \(\mathcal S_2\equiv 1\pmod 8\) 的容许有理整系数 \(G\)-函数，从而否证“\(\mathcal S_\infty=0\implies\forall p,\ \mathcal S_p=0\)”（但不足以否证“几乎所有素数 \(\mathcal S_p=0\)”或 \(C_{\mathcal P}<\infty\)）。

### 命题 19B.7（无条件超越性析取：\(\delta^{(1)},\delta^{(2)},\delta^{(4)}\) 至少其一超越）

对 \(m\in\{1,2,4\}\) 记 \(\delta^{(m)}:=e^{1/m}E_1(1/m)=\int_0^\infty\frac{e^{-t}}{1+mt}\,dt\)。七个 \(E\)-函数
\[
1,\quad e^{-z},\quad e^{-z/2},\quad e^{-z/4},\quad \operatorname{Ein}(z),\quad \operatorname{Ein}(z/2),\quad \operatorname{Ein}(z/4)
\]
构成关于 \(z\) 的一阶有理微分系统且在 \(\mathbb C(z)\) 上线性无关（由指数增长与 \(\log z\) 项的无理分解及渐近对比）。由精炼 Siegel–Shidlovskii 定理（Beukers 2006），它们在非奇异点 \(z=1\) 处的取值在 \(\overline{\mathbb Q}\) 上线性无关。另一方面，由 \(\operatorname{Ein}(x)=\gamma+\log x+E_1(x)\) 与 \(\log 1-2\log\frac12+\log\frac14=0\) 得精确恒等式（消去了 \(\gamma\) 与 \(\log 2\)！）
\[
\operatorname{Ein}(1)-2\operatorname{Ein}(1/2)+\operatorname{Ein}(1/4)
=\delta^{(1)}e^{-1}-2\delta^{(2)}e^{-1/2}+\delta^{(4)}e^{-1/4}.
\]
若 \(\delta^{(1)},\delta^{(2)},\delta^{(4)}\) 全为代数数，上式将给出这七个 \(E\)-函数在 \(z=1\) 处的非平凡 \(\overline{\mathbb Q}\)-线性关系，矛盾。因此**\(\delta^{(1)},\delta^{(2)},\delta^{(4)}\) 中至少有一个是超越数**（独立于 \(\gamma\)，但同样不能单独分离 \(\delta=\delta^{(1)}\)）。

### 关于 \(\gamma-1/2\) 的核表示边界

函数
\[
H(t):=\frac{1}{1-e^{-t}}-\frac1t-\frac12=\frac{1}{e^t-1}-\frac1t+\frac12=\frac12\coth\frac t2-\frac1t=\sum_{m\ge 1}\frac{B_{2m}}{(2m)!}t^{2m-1}
\]
具有收敛半径 \(R=2\pi\)、在 \([0,\infty)\) 有界且严格为正，并精确满足 \(\mathcal S_\infty(H)=\gamma-\frac12>0\)（从而不依赖数值即证 \(\gamma>1/2\)）。然而 \(H(t)\) 既非整系数（\([t]H=1/12\)）亦非 holonomic（极点遍布 \(2\pi i\mathbb Z\setminus\{0\}\)）。**核心开放问题：** 是否存在任何满足正收敛半径、正实轴亚指数增长的整系数 \(G\)-函数（holonomic）\(B\in\mathbb Z[[t]]\)，其非整恰当且满足 \(\mathcal S_\infty(B)=0\)，或满足 \(\mathcal S_\infty(B)=\gamma-1/2\)？

全部计算与构造检验见 [global19.py](global19.py) 及证书 [global19.txt](global19.txt)（`python replay.py connection`），覆盖精确 \(e^t\)-缺陷分解（恰当、有理 \(B_{1/2}\)、代数 \(1/\sqrt{1+4t}\)）、\(B_{1/2}\) 的模 8 证书、Fredholm 矩递推 \(\mu_m=A^{(m)}+C^{(m)}\delta\)（\(m\le 8\)，45 位精度）、7 维 \(E\)-函数恒等式（48 位精度）、Arb 认证 \(\delta<3/5\)，以及 \(N=100\) 阶（全部 25 个素数 \(p\le 97\) 与 74 对周期对角化）的零积分与目标 \(1/2\) 全素数单位非 holonomic 构造。
