> 中文 | [English](en/mahler20.md)

# 20B　\(q\)-Gamma、Lambert 级数 \(S(q)\) 与 Mahler–Baker–Padé 障碍

本篇对应第二十轮第二主线（20B，最高优先级），承接 [19C `d7`](blind19.md) 提出的 \(q\)-Gamma 中点加速形式
\[
D(q):=\log\frac{1-\sqrt q}{1+\sqrt q}+\bigl(S(q)-S(\sqrt q)\bigr)\log q,
\qquad
D(e^{-\varepsilon})=\gamma-\frac{5}{288}\varepsilon^2+\frac{217}{691200}\varepsilon^4+O(\varepsilon^6),
\]
其中 \(S(q)=\sum_{n\ge 1}\frac{q^n}{1-q^n}=\sum_{n\ge 1}d(n)q^n\)（\(|q|<1\)）。本篇通过三个独立专题（20B-1 素数幂扭曲与线性非-\(k\)-Mahler 证明、20B-2 精确 Gevrey-1 系数与 Baker–Richardson 障碍、20B-3 无条件 \(q\)-Padé 分母障碍与其他 \(q\)-形变对比）彻底检验能否将渐近展开升级为排除代数常数的定量定理。

**核心结论：本篇没有证明 \(\gamma\) 无理或超越，而是建立了三条无条件的方法论障碍定理。** 我们证明：（i）\(S(q)\)、\(T(q)=S(q)-S(q^2)\) 与 \(\gamma_q\) 对**一切整数 \(k\ge 2\)** 均不满足任何非平凡线性 \(k\)-Mahler 方程；（ii）沿 \(q_N=(1-1/N)^2\)，即使乐观假设 \(S(q_N^{2^{-j}})\) 为多项式高度代数数并假想非齐次 Baker 下界成立，无论单步还是任意阶 \(m=m(N)\) Richardson 外推，Baker 指数始终严格压过分析衰减，无法触及 \(\kappa<2\)；（iii）无条件 little-\(q\)-Legendre Padé 逼近在任意非整倒数 \(p=a/d>1\)（\(d\ge 2\)）处必然产生不可约分母 \(d^{(3n^2-n)/2}\)，在 \(q=(b-1)/b\)（\(b\ge 3\)）上彻底阻断 Liouville 衰减。

---

## 1　素数幂单位根恒等式与无条件线性非-\(k\)-Mahler 定理

### 命题 20B.1（精确素数幂单位根扭曲恒等式与两项径向渐近）【已证明定理】

1. **素数幂扭曲恒等式：** 对任意素数 \(p\)、整数 \(a\ge 1\) 与 \(|q|<1\)，定义根平均算子 \(\mathcal E_m f(q):=\frac1m\sum_{r=0}^{m-1}f(e^{2\pi ir/m}q)\)。由除数函数递推 \(d(p^a n)=(a+1)d(n)-a\,d(n/p)\)（\(p\nmid n\) 时 \(d(n/p)=0\)），得精确恒等式
   \[
   \boxed{\mathcal E_{p^a}S(q)=(a+1)S(q^{p^a})-a\,S(q^{p^{a+1}}).}
   \]
   特别地，\(p=2,a=1\) 给出 \(S(q)+S(-q)=4S(q^2)-2S(q^4)\)；对互素模可乘复合，例如 \(\mathcal E_6 S(q)=4S(q^6)-2S(q^{12})-2S(q^{18})+S(q^{36})\)。该恒等式引入更高幂次 \(q^{p^{a+1}}\)，不能化为仅含 \(S(q)\) 与 \(S(q^p)\) 的一步 Mahler 方程。
2. **单位根处两项径向奇点：** 设 \(\zeta\) 为本原 \(c\) 次单位根，令 \(q=\zeta e^{-\varepsilon}\)（\(\varepsilon\to 0^+\)）。将 Lambert 级数按 \(c\mid m\) 拆分为 \(S(e^{-c\varepsilon})\) 与 \(c\nmid m\) 余项（后者由 \(|\zeta^m-1|\ge\delta_c>0\) 一致受控为 \(O_c(1/\varepsilon)\)，更精细 Euler–Maclaurin 给出常项），精确导出
   \[
   \boxed{S(\zeta e^{-\varepsilon})=\frac{-\log\varepsilon+\gamma-2\log c}{c\varepsilon}+O_c(1)
   =\frac{1}{c\varepsilon}\log\frac1\varepsilon+O_c\!\left(\frac1\varepsilon\right).}
   \]
   对 \(T(q):=S(q)-S(q^2)\)，因 \(\zeta^2\) 在 \(c\) 为奇时阶仍为 \(c\)、在 \(c\) 为偶时阶降为 \(c/2\)，立得
   \[
   T(\zeta e^{-\varepsilon})=
   \begin{cases}
   \dfrac{1}{2c\varepsilon}\log\dfrac1\varepsilon+O_c\!\left(\dfrac1\varepsilon\right), & c\text{ 为奇数},\\[8pt]
   O_c\!\left(\dfrac1\varepsilon\right), & c\text{ 为偶数}.
   \end{cases}
   \]
   对 \(\gamma_q:=\log(1-q)-(\log q)S(q)\) 在万有覆盖上取定分支 \(\operatorname{Log}\zeta\ne 0\)，则 \(\gamma_{(\zeta e^{-\varepsilon})^{k^i}}=-\frac{\operatorname{Log}\zeta\,\gcd(c,k^i)}{c\,\varepsilon}\log\frac1\varepsilon+O_c(\frac1\varepsilon)\)。由于单位根在单位圆稠密，\(|q|=1\) 是 \(S,T,\gamma_q\) 共同的自然边界。

### 定理 20B.2（无条件线性非-\(k\)-Mahler 定理）【已证明定理】

对**任意整数 \(k\ge 2\)** 与 \(M\ge 0\)，函数 \(S(q)\)、\(T(q)=S(q)-S(q^2)\) 与 \(\gamma_q\)（连同 \(D(q)=2\gamma_{\sqrt q}-\gamma_q\)）均**不满足**任何非平凡线性 \(k\)-Mahler 方程
\[
\sum_{i=0}^{M}P_i(q)\,f(q^{k^i})=R(q),\qquad P_i,R\in\mathbb C[q],\quad \text{不全为零}.
\]

**证明。**

1. **\(S(q)\) 的情形：** 对每个 \(s\in\{0,\dots,M\}\) 与任意素数 \(q_0\nmid k\)，取本原 \(c_s=k^s q_0\) 次单位根 \(\zeta\)。因 \(\zeta^{k^i}\) 的阶为 \(c_s/\gcd(c_s,k^i)\)，故 \(S((\zeta e^{-\varepsilon})^{k^i})\) 的 \(\varepsilon^{-1}\log(1/\varepsilon)\) 主系数为 \(\frac{\gcd(k^s q_0,k^i)}{k^s q_0\,k^i}=\frac1{c_s}A_{s,i}\)，其中 \(A_{s,i}=1\)（\(i\le s\)）且 \(A_{s,i}=k^{s-i}\)（\(i>s\)）。因 \(R(\zeta)\) 有限，主奇点抵消要求 \(\sum_{i=0}^M A_{s,i}P_i(\zeta)=0\)。随素数 \(q_0\to\infty\)，本原 \(k^s q_0\) 次单位根在单位圆上无限（且稠密），故多项式 \(\sum_{i=0}^M A_{s,i}P_i(z)\equiv 0\) 对所有 \(s=0,\dots,M\) 恒成立。而矩阵 \(A=(A_{s,i})\) 逐行作差 \(R_s\leftarrow R_s-R_{s-1}\) 后化为上三角阵，精确行列式
   \[
   \det A=\left(1-\frac1k\right)^M\ne 0,
   \]
   从而强制 \(P_0\equiv\cdots\equiv P_M\equiv 0\)，进而 \(R\equiv 0\)。
2. **\(T(q)=S(q)-S(q^2)\) 的情形（含全部偶数 \(k=2^a h\)，修正初稿 \(k=2^a\) 漏洞）：**
   - 若 \(k\) 为奇数：仍取 \(c_s=k^s q_0\)（\(q_0\nmid 2k\) 奇素数），所有阶均为奇数，系数矩阵恰好为 \(\frac12 A\)，故 \(\det(\frac12 A)=2^{-(M+1)}(1-1/k)^M\ne 0\)，强制 \(P_i\equiv 0\)。
   - 若 \(k=2^a h\) 为偶数（\(a\ge 1\)，\(h\) 奇，含纯 2 次幂 \(k=2^a\)）：对每个 \(s\in\{0,\dots,M\}\) 与奇素数 \(q_0\nmid k\)，取本原 \(c_s=2^{as}q_0\) 次单位根 \(\zeta\)。对 \(i<s\)，\(\zeta^{k^i}\) 的阶含 2-进因子 \(2^{a(s-i)}\ge 2\)（偶数），故 \(T((\zeta e^{-\varepsilon})^{k^i})\) 的 \(\varepsilon^{-1}\log(1/\varepsilon)\) 系数**恒为零**；对 \(i\ge s\)，\(2^{as}\mid k^i\)，故 \(\zeta^{k^i}\) 的阶为奇数 \(q_0\)，主系数为 \(\frac{1}{2q_0 k^i}\)。乘以 \(2q_0\) 并利用 \(q_0\to\infty\) 时根的无限性，得多项式恒等式组
     \[
     \sum_{i=s}^{M}k^{-i}P_i(z)\equiv 0\qquad(s=0,1,\dots,M).
     \]
     该矩阵为非奇异上三角阵（对角元 \(k^{-s}\ne 0\)），逐一倒推即得 \(P_M\equiv P_{M-1}\equiv\cdots\equiv P_0\equiv 0\)。
3. **万有覆盖上的 \(\gamma_q\) 与 \(D(q)\) 的情形（显式分支约定，响应 20R-1 审查修正）：** 对含对数与平方根的 \(\gamma_q\) 与 \(D(q)\)，**切勿在带割线的单值主分支上隐式消去分支角**（主分支幅角 \(\operatorname{Arg}(\zeta^{2k^i})\) 及主平方根符号 \(\pm\zeta^{k^i}\) 均随 \(i\) 跳变）；精确表述必须在穿孔单位圆盘的**万有覆盖**（等价于右半平面对数坐标 \(x=-\operatorname{Log}q,\ \operatorname{Re}x>0\)，其中 \(q=e^{-x},\ \sqrt q=e^{-x/2},\ \operatorname{Log}(q^{k^i})=-k^i x\) 全局单值全纯）上进行，即令 \(F(x):=\gamma_{e^{-x}}=\log(1-e^{-x})+xS(e^{-x})\) 与 \(D(e^{-x})=2F(x/2)-F(x)\)。
   - 对 \(F(x)\)：取 \(x=\varepsilon-\operatorname{Log}\zeta\)（\(\zeta\) 为本原 \(c_s=k^s q_0\) 次单位根，\(\operatorname{Log}\zeta\in i(0,2\pi)\)），则 \(k^i x\to -k^i\operatorname{Log}\zeta\) 与径向尺度 \(k^i\varepsilon\) 中的因子 \(k^i\) 精确抵消，给出 \(F(k^i x)=-\frac{\operatorname{Log}\zeta}{\operatorname{ord}(\zeta^{k^i})\,\varepsilon}\log\frac1\varepsilon+O(\frac1\varepsilon)\)。除以 \(-\frac{\operatorname{Log}\zeta}{c_s}\) 并令素数 \(q_0\nmid k\) 变化，得多项式系统 \(\sum_{i=0}^M k^{\min(s,i)}P_i(z)\equiv 0\)（行列式 \(k^{M(M-1)/2}(k-1)^M\ne 0\)），强制 \(P_i\equiv 0\)。
   - 对 \(D(e^{-x})=2F(x/2)-F(x)\)：令 \(\zeta=e^{2\pi ir/c}\)（\(\operatorname{Log}\zeta=2\pi ir/c\ne 0\)）并记其覆盖平方根 \(\eta=e^{\pi ir/c}\)（满足 \(\eta^2=\zeta\)）。由 \(2F(k^i x/2)=-\frac{2\operatorname{Log}\zeta}{\operatorname{ord}(\eta^{k^i})\,\varepsilon}\log\frac1\varepsilon+O(\frac1\varepsilon)\)，得
     \[
     D(e^{-k^i x})=\left(\frac{1}{\operatorname{ord}(\zeta^{k^i})}-\frac{2}{\operatorname{ord}(\eta^{k^i})}\right)\frac{\operatorname{Log}\zeta}{\varepsilon}\log\frac1\varepsilon+O\!\left(\frac1\varepsilon\right).
     \]
     因 \(\eta^2=\zeta\)，上式括号在 \(\operatorname{ord}(\eta^{k^i})\) 为**偶数**时恒等于 \(0\)，在**奇数**时等于 \(-\frac{1}{\operatorname{ord}(\eta^{k^i})}\ne 0\)！由此严格分奇偶证毕：
     * 当 \(k\) 奇：取 \(c_s=k^s q_0\)（奇素数 \(q_0\nmid 2k\)）及**偶数** \(r=2m\)（\(\gcd(2m,c_s)=1\)），则 \(\operatorname{ord}(\eta)=c_s\) 恒为奇数，全部 \(\operatorname{ord}(\eta^{k^i})\) 皆奇，给出多项式系统 \(\sum_{i=0}^M k^{\min(s,i)}P_i(z)\equiv 0\)（\(\det\ne 0\)）；
     * 当 \(k=2^a h\) 偶（\(a\ge 1\)）：对 \(s=0\) 取奇素数 \(q_0\nmid k\) 与偶数 \(r=2m\)（\(\operatorname{ord}(\eta)=q_0\) 奇）；对 \(s\ge 1\) 取 \(\eta=e^{2\pi ir/(2^{as}q_0)}\)（\(\gcd(r,2q_0)=1\)，从而 \(\zeta=\eta^2\) 为本原 \(2^{as-1}q_0\) 次单位根且 \(\operatorname{Log}\zeta\ne 0\)）。于是 \(i<s\) 时 \(\operatorname{ord}(\eta^{k^i})\) 必为偶数（系数为 \(0\)），\(i\ge s\) 时 \(\operatorname{ord}(\eta^{k^i})=q_0\) 必为奇数（系数恒为 \(-\frac{\operatorname{Log}\zeta}{q_0}\)，因 \(k^i\) 已在 \(k^i x/(k^i\varepsilon)\) 中抵消！）。随 \(q_0\to\infty\) 得单位上三角多项式系统 \(\sum_{i=s}^M P_i(z)\equiv 0\)（\(s=0,\dots,M\)，\(\det=1\)），对**一切 \(k\ge 2\)** 强制 \(P_i\equiv 0\)。\(\square\)

> **【审查拦截与开放说明】** 20B-1 初稿第 4 节曾试图证明 \(S(q)\) 亦无**非线性代数** \(k\)-Mahler 方程，但我们独立审查发现了两处致命错误（将某点 \(\zeta\) 处的展开向量错误代入另一边界点 \(\eta\ne\zeta\)，以及误称齐次多项式及其梯度在一组基上为零必恒为零——反例 \(Y_0Y_1\) 在 \((1,0),(0,1)\) 上）。因此**非线性代数 \(k\)-Mahler 无解性目前严格保留为【开放问题】**（详见 [20R](audit20.md)）。

---

## 2　精确 Gevrey-1 展开、\(k=7\) 变号律与 Baker–Richardson 障碍

记 \(F(x):=\gamma_{e^{-x}}=\log(1-e^{-x})+x S(e^{-x})\)，则 \(D(e^{-x})=2F(x/2)-F(x)\)。

### 定理 20B.3（精确 Gevrey-1 闭式系数、\(k=7\) 定号律与 Borel 奇点）【已证明定理】

1. **精确闭式系数：** 由 Mellin 变换 \(\int_0^\infty x^{s-1}S(e^{-x})\,dx=\Gamma(s)\zeta(s)^2\) 左移围道结合 \(\log(1-e^{-x})\) 的 Bernoulli 展开，得形式渐近级数
   \[
   F(x)\sim\gamma-\frac{x}{4}+\sum_{k=1}^{\infty}c_{2k}x^{2k},
   \qquad
   D(e^{-x})\sim\gamma+\sum_{k=1}^{\infty}d_{2k}x^{2k},
   \]
   其中对一切 \(k\ge 1\) 成立精确闭式公式
   \[
   \boxed{
   c_{2k}=\frac{B_{2k}(1-B_{2k})}{2k\,(2k)!},
   \qquad
   d_{2k}=(2^{1-2k}-1)\,c_{2k}.
   }
   \]
   特例 \(d_2=-\frac5{288},\ d_4=\frac{217}{691200}\) 精确复现 19C `d7`。
2. **\(k=7\) 处由交错转为严格定号：** 对 \(1\le k\le 6\)，\(|B_{2k}|<1\)，故 \(c_{2k}\) 按 \((-1)^{k-1}\) 交错变号；自 \(k=7\) 起 \(B_{14}=7/6>1\) 且由 \(|B_{2k}|=\frac{2(2k)!\zeta(2k)}{(2\pi)^{2k}}>1\) 恒成立，从而对**一切 \(k\ge 7\)** 严格定号：
   \[
   c_{2k}<0,\qquad d_{2k}>0\qquad(\forall k\ge 7).
   \]
3. **Gevrey-1 增长与最优截断：** 由 \(|c_{2k}|=\frac{4(2k-1)!}{(4\pi^2)^{2k}}(1+O(4^{-k}))\)（[mahler20.py](mahler20.py) 在 \(k=20\) 核验比值为 \(1.00000000000\)），\(F\) 与 \(D\) 关于 \(x=\varepsilon\) 为严格 **Gevrey-1** 级数，Borel 变换在 \(t=\pm 4\pi^2\) 处有不可去对数奇点，单点最优截断误差尺度恒为
   \[
   \exp\!\left(-\frac{4\pi^2}{\varepsilon}+O\!\left(\log\frac1\varepsilon\right)\right).
   \]

### 定理 20B.4（定量 Baker–Richardson 障碍定理）【已证明方法论障碍】

考虑有理平方点列 \(q_N=(1-1/N)^2\)（\(\sqrt{q_N}=1-1/N\)，\(\varepsilon_N=-\log q_N=\frac2N+O(N^{-2})\)），此时
\[
D(q_N)=-\log(2N-1)+2\bigl(S(q_N)-S(\sqrt{q_N})\bigr)\log\frac{N-1}{N},
\qquad
D(q_N)-\gamma=-\frac{5}{72N^2}+O(N^{-3}).
\]
再定义迭代 \(m\)-阶平方根 Richardson 外推 \(D_m(e^{-x})=\sum_{j=0}^{m}w_{m,j}F(2^{-j}x)\)，权多项式 \(W_m(z)=2(z-\frac12)\prod_{r=1}^{m-1}\frac{z-4^{-r}}{1-4^{-r}}\) 消去直至 \(x^{2m-2}\) 的全部幂次，其常数权 \(|w_{m,0}|=\exp(-m(m-1)\log 2+O(1))\)，有理权对数高度 \(h(w_{m,j})=\Theta(m^2)\)。

1. **基本逻辑障碍（齐次 vs. 非齐次）：** 经典 Baker–Wüstholz / Matveev / Waldschmidt 下界仅适用于**齐次**对数线性型 \(\Lambda=\sum\beta_j\log\alpha_j\ne 0\)，**不适用于** \(|D_m(q_N)-A|\)（\(A\in\overline{\mathbb Q}^\times\)），因为若 \(A=\log\alpha\) 则 \(\alpha=e^A\) 违背 Lindemann–Weierstrass 定理。
2. **即便假想非齐次 Baker 定理亦无法跨过阈值 \(U_{m,N}>B_{m,N}\)：** 即使乐观假设全部 \(S(q_N^{2^{-j}})\) 均为多项式高度 \(h\le C_b\log N\) 的代数数，且存在具有标准高度律的非齐次 Baker 下界 \(|\Lambda|>e^{-B_{m,N}}\)：
   - 对单步 \(m=1\)，最乐观定次数界仍具 \(B_{1,N}\ge C_0(\log N)^3\)（至少双对数高度乘积 \((\log N)^2\)），而 \(e^{-C_0(\log N)^3}\ll N^{-\kappa}\) 对任何固定 \(\kappa>0\) 成立，**绝对不可能证得 \(\kappa<2\)**。
   - 对任意变阶 \(m=m(N)\ge 1\)，权分母强制系数对数高度 \(H_{\mathrm{coeff}}\ge c_5(m^2+\log N)\)，乘以至少一个对数变元高度 \(\ge c_6\log N\)（这甚至忽略了 \(m+2\) 个对数的指数常数与域次数 \(2^m\)），给出下界
     \[
     B_{m,N}\ge c_7(m^2+\log N)\log N.
     \]
     而分析误差上界指数 \(U_{m,N}\) 在前三个区段（\(1\le m\le\sqrt{\log N}\)、\(\sqrt{\log N}\le m\le\log N\)、\(\log N\le m\le c\sqrt N\)）满足 \(U_{m,N}\le C_4(m^2+m\log N)\)。在第四区段 \(m\ge c\sqrt N\)，**必须修正 20B-2 初稿将 \(|D_m-\gamma|\le C'/N\) 方向写反的笔误**：真分析衰减由 \(j\)-项权 \(|w_{m,j}|\) 与非微扰 Borel 余项 \(\exp(-2^j\cdot 2\pi^2 N)\) 的极小值控制，其尺度为 \(\exp(-\min_j\{(m-j)^2\log 2+2^j\cdot 2\pi^2 N\})\)，满足 \(U_{m,N}\le m^2\log 2+2\pi^2 N+O(m)=O(m^2)\)（因该区段 \(N=O(m^2)\)）。因此**在全部四个区段一致成立**
     \[
     \frac{B_{m,N}}{U_{m,N}}\ge c'\log N\longrightarrow+\infty,
     \]
     阈值 \(U_{m,N}>B_{m,N}\) 永不可达。\(\square\)

---

## 3　无条件 \(q\)-Padé 分母障碍与诸 \(q\)-形变统一归约

对于整数倒数 \(p\ge 2\)（\(q=1/p\)），Erdős (1948)、Borwein (1991–1992) 与 Van Assche (2001) 利用 little-\(q\)-Legendre 多项式 \(P_n(x\mid q)=\sum_{k=0}^n\binom{n}{k}_p\binom{n+k}{k}_p p^{-kn+k(k-1)/2}(-x)^k\) 构造出有理逼近 \(A_n(p)S(1/p)-B_n(p)\)，其高与误差满足 \(\log|A_n|\sim\frac{3(\pi^2+2)}{2\pi^2}n^2\log p\)、\(\log|A_nS(1/p)-B_n|\sim-\frac{3(\pi^2-2)}{2\pi^2}n^2\log p\)，给出无条件无理性及有理逼近指数 \(\mu=\frac{2\pi^2}{\pi^2+2}\approx 1.663<2\)（无理度上界 \(2.50828\dots\)）。然而向 \(q\to 1^-\) 推进时立即撞上精确分母障碍：

### 定理 20B.5（非整倒数 \(q\)-Padé 不可约分母障碍）【已证明定理】

设 \(p=a/d>1\) 为既约分数且 \(d\ge 2\)。则 \(F_n(p):=P_n(p^n\mid p^{-1})=\sum_{k=0}^n\binom{n}{k}_p\binom{n+k}{k}_p(-1)^k p^{k(k-1)/2}\in\mathbb Z[p]\) 为首项系数 \((-1)^n\)、精确次数 \(E(n)=\frac{3n^2-n}{2}\) 的整系数首一（差符号）多项式。从而对一切素因子 \(\ell\mid d\) 有 \(v_\ell(F_n(a/d))=-E(n)v_\ell(d)\)，即**精确不可约分母**
\[
\boxed{\operatorname{den}\bigl(P_n(p^n\mid p^{-1})\bigr)=d^{(3n^2-n)/2}.}
\]
因而任何使 \(M_n P_n(p^n\mid p^{-1})\in\mathbb Z\) 的整化乘子必满足 \(|M_n|\ge d^{(3n^2-n)/2}\)。另一方面，未乘分圆因子 \(d_n(p)\) 的**原始实误差** \(R_n(p):=P_n(p^n\mid p^{-1})S(1/p)-\mathcal B_n(p)\) 满足精确正交恒等式
\[
R_n(p)=\frac{1}{P_n(p^n\mid p^{-1})}\sum_{j=0}^{\infty}\frac{P_n(p^{-j}\mid p^{-1})^2 p^{-j}}{p^n-p^{-j}},
\]
其中由正交归一式 \(\sum_{j\ge 0}P_n(p^{-j}\mid p^{-1})^2 p^{-j}=\frac{p^{-n}}{1-p^{-2n-1}}\) 与 \(p^n-1\le p^n-p^{-j}\le p^n\) 知求和项恰为 \(p^{-2n}(1+O(p^{-n}))\)，而所有零点位于 \([0,1]\) 给出 \(|P_n(p^n\mid p^{-1})|=p^{\frac32 n^2+O(n)}\)，故对**一切实数 \(p>1\)**（包括有理数 \(p=b/(b-1)\)）均无条件成立 \(\log|R_n(p)|=-(\frac32+o(1))n^2\log p+O(n)\)（注：整数基处的 \(-1.196 n^2\log p\) 是额外乘入分圆分母 \(d_n(p)\approx p^{(3/\pi^2)n^2}\) 后的误差，而 \(d_n(p)\) 并不能抵消非整分母 \(d^{(3n^2-n)/2}\)）。结合两式，对目标族 \(q=(b-1)/b\)（\(p=b/(b-1),\ d=b-1,\ b\ge 3\)）恒有 \(d/p=(b-1)^2/b\ge 4/3\)，故整化线性型必发散：
\[
|M_n R_n(p)|\ge\exp\!\left(\frac32 n^2\log\frac{(b-1)^2}{b}+O(n)\right)\longrightarrow+\infty\qquad(n\to\infty).
\]
且当 \(b\to\infty\) 时，实误差衰减率 \(\frac{3}{2b}\to 0\)，而分母增长率 \(\frac32\log(b-1)\to\infty\)，鸿沟随 \(q\to 1^-\) 无限扩大。（\(S(2/3)\) 本身的无理性在现有审计文献中仍为【开放问题】。）

### 命题 20B.6（所有标准 \(q\)-形变的统一归约）【已证明定理】

所有常见 \(q\)-形变均精确归约为 \(S(q)\) 与超越对数项 \(\log q,\ \log(1-q)\) 的组合，无法继承整数基 \(S(1/p)\) 的无理性证明：

- **重整化 Lambert 级数：** \(\gamma_S(q)=(-\log q)S(q)+\log(-\log q)=\gamma+\frac x4-\frac{x^2}{144}+O(x^4)\)，加速版 \(\gamma_S^{[1]}(q)=\gamma+O((1-q)^2)\)，但有理 \(q\) 处系数 \(-\log q\) 超越。
- **Kurokawa–Wakayama \(q\)-欧拉常数：** \(\gamma_Q=(Q-1)S(1/Q)+\frac{Q-1}{\log Q}\log\frac{Q-1}{\sqrt Q}=\gamma+O(Q-1)\)，整数 \(Q=p\ge 2\) 处混入 \(\log((p-1)/\sqrt p)/\log p\)，\(\gamma_p\) 无理性仍【开放】。
- **Jackson \(q\)-digamma：** \(-\psi_q(1)=\log(1-q)-(\log q)S(q)=\gamma-\frac x4+\frac{5x^2}{144}+O(x^3)\)，同样被 \(\log q\) 阻断。
- **\(q\)-调和部分和：** \(H_n^{(e^{-x})}\) 引入双重极限 \((n,x)\) 耦合，固定 \(n\) 时分母高达 \(b^{n(n+1)/2}\) 而误差仍受 \(O(1/b)\) 支配。

---

## 4　强制四目标对照试验 \(\{\gamma,\ 1/2,\ \sqrt2,\ 2^{1/3}\}\)

令 \(q=e^{-\varepsilon}\)。对任意实数 \(r\in\{1/2,\sqrt2,2^{1/3}\}\)，显式初等 \(q\)-中点函数
\[
M_r(q):=r\,(-\log q)\frac{\sqrt q}{1-q}=r-\frac{r}{24}\varepsilon^2+\frac{7r}{5760}\varepsilon^4+O(\varepsilon^6)
\]
（以及纯代数形变 \(C_{1/2}=\frac12+(1-q)^2,\ C_{\sqrt2}=\sqrt{2+2(1-q)^2},\ C_{2^{1/3}}=\sqrt[3]{2+(1-q)^2}\)）均以完全相同的 \(O(\varepsilon^2)\) 速率收敛至 \(r\)。按三层严格分离检验：

| 检验判据 | 所属层级 | \(\gamma\) | \(1/2\) | \(\sqrt2\) | \(2^{1/3}\) | 辨别力结论 |
|---|---|---|---|---|---|---|
| Bernoulli / Richardson 权分母同余（von Staudt–Clausen 与 \(4^r-1\)） | 有限地方 | 依赖 \(k,m\)，无关目标 | 同左 | 同左 | 同左 | 零辨别力 |
| \(O(\varepsilon^2)\) 渐近收敛率与偶数幂展开 | 实端分析 | 满足（\(D(e^{-\varepsilon})\)） | 满足（\(M_{1/2},C_{1/2}\)） | 满足（\(M_{\sqrt2},C_{\sqrt2}\)） | 满足（\(M_{2^{1/3}},C_{2^{1/3}}\)） | 实端分析速率对四目标**完全盲目** |
| 线性 \(k\)-Mahler 无解性（定理 20B.2） | 实端函数方程 | \(S,T,\gamma_q,D\) 均无解 | 无关 | 无关 | 无关 | 排除 Mahler 机制本身，不区分常数 |
| Baker–Richardson 阈值 \(U_{m,N}>B_{m,N}\)（定理 20B.4） | **全局算术** | 失败（\(B\gg U\) 且非齐次缺席） | 失败（极限非零） | 失败（极限非零） | 失败（极限非零） | 无法产生任何矛盾 |
| 整数基 \(q\)-Padé 指数 \(\mu\approx 1.663<2\)；非整基 \(q=(b-1)/b\) | **全局算术** | 均不覆盖 \(\gamma\) | 仅整数基 \(S(1/p)\) 排有理；非整基发散 | \(\mu<2\) 允许二次代数数 | \(\mu<2\) 允许三次代数数 | 即使整数基亦不及 Roth 阈值 \(2\)；非整基彻底失效 |

---

## 5　结论状态分类与战略判词

- **【已证明定理】** 命题 20B.1（素数幂扭曲与单位根两项径向奇点）、定理 20B.2（\(S,T,\gamma_q,D\) 对全部 \(k\ge 2\) 无线性 \(k\)-Mahler 方程）、定理 20B.3（精确 Gevrey-1 系数 \(c_{2k},d_{2k}\)、\(k=7\) 定号律与 Borel 奇点 \(\pm 4\pi^2\)）、定理 20B.4（四区段 Baker–Richardson 障碍，含第 4 区段非微扰修正）、定理 20B.5（非整倒数 little-\(q\)-Legendre 精确不可约分母 \(d^{(3n^2-n)/2}\) 障碍）、命题 20B.6（所有标准 \(q\)-形变统一归约）。
- **【条件性定理】** 无自然非循环条件定理；通向反向突破需要同时具备 \(S(q)\) 在有理/代数点处的独立代数性控制与非齐次对数线性型下界，二者均远离现有理论且前者猜想为假。
- **【开放问题】** \(S(q)\) 的非线性代数 \(k\)-Mahler 独立性；\(S(2/3)\) 与 \(S((b-1)/b)\)（\(b\ge 3\)）的无理性；Kurokawa–Wakayama 常数 \(\gamma_p\) 与 \(-\psi_{1/p}(1)\) 的无理性；\(\gamma\) 的无理性与超越性。

**对 20B 核心问题的最终回答：** 19C `d7` 的 \(q\)-Gamma 中点展开 \(D(e^{-\varepsilon})\) **无法**通过线性 Mahler 理论、Baker–Wüstholz–Matveev 下界、任意阶 Richardson 外推或标准 little-\(q\)-Legendre \(q\)-Padé 升级为排除代数常数的定量定理。在二十轮路线淘汰会议 [20T](triage20.md) 中，本路线归入**根本性受阻组**。

复算脚本：[mahler20.py](mahler20.py)（40 位精度验证 \(\mathcal E_{p^a}S\) 与 \(\mathcal E_6S\)、符号行列式 \(\det A=\det\widetilde A=(1-1/k)^M\)、单位根两项渐近、\(c_{2k}/d_{2k}\) 闭式与 \(k=7\) 变号、四目标 \(q\)-中点对照、以及 \(p\in\{3/2,4/3,5/4\}\) 精确不可约分母 \(d^{(3n^2-n)/2}\)）。
