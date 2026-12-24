> 中文 | [English](en/blind19.md)

# 19C　严格零历史隔离盲测实验：十条独立路线的全景发现与结构性体检

本篇对应第十九轮的独立实验任务（任务 3）。为打破前十八轮积累的研究惯性，我们启动了一个由 **10 名 Ultramath（Kimi K3.1 Pro）成员**组成的严格隔离盲测小组：

* **仅提供输入：** 定义 \(\gamma=-\Gamma'(1)\)、最终目标 \(\gamma\notin\mathbb Q\)（以及超越性探索），以及五个理论领域（1. \(\Gamma\) 函数微分代数性质；2. 周期与指数周期结构；3. 微分 Galois 理论；4. 算术 \(\mathcal D\)-模与 Tannakian 范畴；5. 不规则奇点与 Stokes 现象）。
* **严格隔离规则：** 完全不提供第 1–18 轮的任何研究文件、历史结论或逼近框架，禁止沿用既有调和对数表或 Sondow/汇合构造，强制每一路线自带“结构性检验 \(\gamma=1/2\)”的反模型审查。

全部 **10/10 条独立方向**均通过协调器同行审稿验收。**本实验同样没有证明 \(\gamma\) 无理或超越**，但产出了一批前十八轮从未涉足的精确恒等式、新条件路线与结构性反例，全部定量结果均已在本地 [blind19.py](blind19.py) 独立复算认证。

---

## 1　十条盲测路线的全景总览

| 方向 | 切入领域 | 核心已证明结果 | \(1/2\)-试纸结论 | 核心未决缺口 |
|---|---|---|---|---|
| **d1** | 指数周期与 \(p\)-进/Stokes 障碍 | 建立欧拉积分加性特征周期的一阶喷流框架；证明仅凭非分裂 \(\operatorname{Ext}\) 不能自动得出周期值无理 | 仅凭非分裂不排除 \(1/2\) | 缺失数值比较与主控定理 |
| **d2** | 差分–微分与参数化微分 Galois 理论 | 构造 \(F_\lambda(s)=e^{\lambda\sin(2\pi s)}\Gamma(s)\) 与欧拉周期 PV 反模型 \(\Phi_C=(C+\log z)/z\)；证伪“代数点处有理值 \(\implies\) PV 降维” | 差分–微分/PV/Hölder 均无法排除 \(1/2\) | 缺少积分常数的算术比较理论 |
| **d3** | 正号 Laplace/Borel 核与 Hankel 投影 | 无数值证明 \(\gamma-\frac12=\int_0^\infty e^{-t}(\frac12\coth\frac t2-\frac1t)dt>0\)；证得显式收敛的 Laguerre–Hankel–Schur \(\zeta\)-值下界（误差 \(\le\frac1{2(N+1)}\)） | 正核直接排除 \(\gamma=1/2\)（大小结果） | 缺少针对 \(\zeta\)-有理函数值的算术下界 |
| **d4** | 整函数除子几何、Hadamard 与奇 \(\zeta\) 周期 | 证出有限阶 Hadamard 刚性 \(F_n=\Gamma e^{-2\pi i n(s-1)}\) 及奇 \(\zeta\) 指数周期恒等式 \(\gamma=1-\frac12\log 2-T\) | 除子/反射/Hölder 放行 \(1/2\)；\(\gamma=1/2\iff 2T+\log 2=1\) | \(\{1,\log 2,T\}\) 线性无关性开放 |
| **d5** | 模几何、Kronecker 极限与 CM 点 \(\tau=i\) | 证明精确 CM 恒等式 \(G^4 X^4=4\pi^3 e^\gamma\)（\(G=\Gamma(1/4),X=e^{\beta'(1)/\pi}\)）及完备 \(\zeta\) 对数导数规范反例 \(\xi_a=e^{as(s-1)}\xi\) | \(\gamma=1/2\iff G^8X^8=16\pi^6 e\)；模变换差值消去 \(\gamma\) | \(L\)-函数导数 \(\beta'(1)\) 与 \(\{\pi,e,G\}\) 的代数无关性开放 |
| **d6** | Digamma 完整函数方程网的半群/上同调刚性 | 证明平移 + 反射 + 全体 Gauss 乘法网仅余规范 \(e^{4\pi i j s}\)，正实性迫使 \(j=0\)；证出全部函数方程网对常数加性平移的刚性与盲区 | 函数方程网唯一锁定 \(\Gamma\)，但无算术约束 | 函数唯一性不产生算术性 |
| **d7** | \(q\)-Gamma 变形、中点黎曼和与 Baker–Mahler | 证得 \(\gamma_{e^{-\varepsilon}}\) 的 Mellin 符号 \(\Gamma(s)\zeta(s)^2\) 与中点加速形式 \(D(e^{-\varepsilon})=\gamma-\frac{5}{288}\varepsilon^2+\frac{217}{691200}\varepsilon^4+O(\varepsilon^6)\) | 沿代数 \(q\to 1^-\) 若有 \(|D(q)-A|\ge c\varepsilon^\kappa\)（\(\kappa<2\)）即排除一切代数数 \(A\) | 缺少 \(S(q)\) 的 \(q\mapsto q^d\) Mahler 模；\(q\to 1\) 离开 \(p\)-进盘 |
| **d8** | Dwork 指数模一阶喷流（\(x^a e^{-x}\) 族） | 构造一阶喷流 \(1/2\)-反例 \(Q(a)=1-\frac a2\Gamma(a+1)\)；发现 \(p=2\) 处 \(\pi=-2\) 使 \(\pi(-1/2)=1\in\mathbb Z_2^\times\) 抹除 \(v_2\) 信号 | 固定周期 \(1\) 与非恰当喷流仍容许 \(Q'(0)=-1/2\) | 必须固定典范整格与跨地方周期配对 |
| **d9** | \(E\)-算子 \(\operatorname{Ein}(z)\) 与不规则边界关系提升 | 独立证得 \(1,e^{-1},\operatorname{Ein}(1)\) 在 \(\overline{\mathbb Q}\) 线性无关（若 \(\gamma=1/2\) 仅推出 \(E_1(1)\) 超越）；刻画不规则边界关系提升假设 | 不规则点处无自动矛盾 | 关系提升公理尚未证明 |
| **d10** | Hurwitz / Barnes 谱 \(\zeta\) 行列式与热核 | 证出 Barnes 混合喷流严格退化：\(J_1=-\gamma\) 而 \(\forall N\ge 2,\ J_N\in\mathbb Q\)；多项式谱 \(\zeta\) 给出 \(J_{x+1}=\frac12-\gamma<0\) | 全部局部热核系数为有理数，对 \(\gamma\) 盲视 | 缺少 \(P(0)\ne 0\) 处全局有限部 \(J_P\) 的算术定理 |

---

## 2　无数值正核排除与收敛的 Laguerre–Hankel–Schur \(\zeta\)-值逼近（`d3`）

### 定理 19C.1（无数值正核排除 \(\gamma=1/2\) 与显式收敛 Schur 逼近族）

定义正函数 \(f(t):=\frac{1}{e^t-1}-\frac1t+\frac12=\frac12\coth\frac t2-\frac1t\) 与正测度 \(d\mu(t):=e^{-t}f(t)\,dt\)（\(t\in(0,\infty)\)）。则：

1. **严格无数值排除 \(\gamma=1/2\)：** 因 \((x\cosh x-\sinh x)'=x\sinh x>0\)，恒有 \(0<f(t)<\frac12\)。由 Gauss 积分直接导出
   \[
   \mu_0=\int_0^\infty e^{-t}f(t)\,dt=\gamma-\frac12>0,
   \]
   无需任何十进制数值估算即证 \(\gamma>1/2\)。
2. **闭式 \(\zeta\)-值矩公式与正定 Hankel 投影：** 对一切整数 \(n\ge 1\)，
   \[
   \mu_n:=\int_0^\infty t^n\,d\mu(t)=(n-1)!\Bigl(n\zeta(n+1)-1-\frac n2\Bigr).
   \]
   记 \(N\times N\) Hankel 矩阵 \(A_N:=(\mu_{i+j+2})_{0\le i,j<N}\) 与向量 \(v_N:=(\mu_1,\dots,\mu_N)^T\)。则 \(A_N\) 正定，且对全部 \(N\ge 1\) 成立精确双边收敛界：
   \[
   0<\gamma-\frac12-v_N^T A_N^{-1}v_N\le\frac{1}{2(N+1)}\longrightarrow 0.
   \]

**证明要点：** \(\mu_0-v_N^T A_N^{-1}v_N\) 精确等于常数 \(1\) 到 \(\operatorname{span}\{t,\dots,t^N\}\) 在 \(L^2(\mu)\) 中的平方距离。取 \(e^{-t}dt\) 的标准正交 Laguerre 多项式 \(L_n(t)\)（满足 \(L_n(0)=1\)），令 \(p_N(t):=1-\frac{1}{N+1}\sum_{n=0}^N L_n(t)\)。则 \(p_N(0)=0\)、\(\deg p_N=N\)，从而 \(p_N\in\operatorname{span}\{t,\dots,t^N\}\)，且由 \(d\mu<\frac12 e^{-t}dt\) 得
\[
\|1-p_N\|_{L^2(\mu)}^2\le\frac12\|1-p_N\|_{L^2(e^{-t}dt)}^2=\frac{1}{2(N+1)^2}\sum_{n=0}^N\|L_n\|^2=\frac{1}{2(N+1)}.\qquad\square
\]
在 [blind19.py](blind19.py) 中，\(N=1,\dots,6\) 处的实测残差分别为 \(0.02524,\,0.01252,\,0.00749,\,0.00499,\,0.00357,\,0.00268\)，全部严格满足上界。**缺口定位：** 该族给出完全显式、不含对数的 \(\zeta\)-有理函数收敛下界，但仅凭正性无法阻止极限为有理数，真正需要的是 \(\zeta(2),\zeta(3),\dots,\zeta(2N+1)\) 上有理函数矩阵的算术下界。

---

## 3　Gamma 完整函数方程网、PV 反模型与奇 \(\zeta\) 指数周期（`d2, d4, d6`）

### 命题 19C.2（差分–微分、Hadamard 除子与欧拉 PV 的三类精确反模型）

1. **保 Hölder 与全部局部数据的 \(1/2\)-规范变形：** 令 \(F_a(s):=\Gamma(s)e^{a\sin(2\pi s)}\)。则 \(F_a\) 保持 \(F_a(s+1)=sF_a(s)\)、\(F_a(1)=1\)、全部正整数值、极点与留数、反射公式，且因 \(e^{a\sin(2\pi s)}\) 微分代数而继承 \(\Gamma\) 的 Hölder 微分超越性；但 \(-F_a'(1)=\gamma-2\pi a\)，取 \(a=(\gamma-\frac12)/(2\pi)\) 精确命中 \(1/2\)。
2. **有限阶 Hadamard 与全 Gauss 乘法网刚性：** 若对 \(1/F\) 附加有限阶整函数条件，Hadamard 分解与递推将规范压缩为 \(F_n(s)=\Gamma(s)e^{-2\pi i n(s-1)}\)（\(-F_n'(1)=\gamma+2\pi i n\)）；再附加全体 Gauss 乘法公式则缩减为 \(e^{4\pi i j s}\)，正实性迫使 \(j=0\)——证明函数唯一性，但仍不对 \(\gamma\) 施加任何算术约束。
3. **欧拉周期 Picard–Vessiot 反模型：** \(\Phi(z):=-\partial_s\Gamma(s,z)|_{s=1}=(\gamma+\log z)/z\) 满足 \(z^2\Phi'+z\Phi=1\)。一般解族 \(\Phi_C=(C+\log z)/z\) 对**一切 \(C\in\mathbb C\)**（含 \(C=1/2\)）生成同一 Picard–Vessiot 扩张 \(\mathbb C(z)(\log z)\)，具有完全相同的加性群 \(\mathbb G_a\) 与单值 \(2\pi i/z\)。因此“代数点 \(z=1\) 处取有理值 \(1/2\)”不会引发任何微分 Galois 可约或单值退化。

### 命题 19C.3（奇 \(\zeta\) 指数周期恒等式）

定义奇 \(\zeta\) 尾和 \(T:=\sum_{n=1}^\infty\frac{\zeta(2n+1)-1}{2n+1}\)。则有精确指数周期积分表示与恒等式
\[
T=\int_0^\infty\frac{e^{-t}}{e^t-1}\cdot\frac{\sinh t-t}{t}\,dt,
\qquad
\gamma=1-\frac12\log 2-T.
\]
从而 \(\gamma=1/2\iff 2T+\log 2=1\)，且 \(\{1,\log 2,T\}\) 在 \(\mathbb Q\)（或 \(\overline{\mathbb Q}\)）上的线性无关性将直接蕴含 \(\gamma\) 无理（或超越）。（已在 [blind19.py](blind19.py) 验证至 45 位精度。）

---

## 4　Kronecker 极限公式在 CM 点 \(\tau=i\) 的精确恒等式（`d5`）

### 定理 19C.4（CM 点 \(\tau=i\) 处的精确 Kronecker 恒等式）

记 \(G:=\Gamma(1/4)\)，Dirichlet Beta 函数 \(\beta(s):=L(s,\chi_4)=\sum_{n\ge 0}(-1)^n(2n+1)^{-s}\)，以及 \(X:=\exp(\beta'(1)/\pi)\)。由 \(\mathbb Z[i]\) 唯一分解 \(E(i,s)=4\zeta(s)\beta(s)\)、\(\beta(1)=\pi/4\)、Chowla–Selberg 赋值 \(\eta(i)=G/(2\pi^{3/4})\) 与 Kronecker 第一极限公式 \(E(\tau,s)=\frac{\pi}{s-1}+2\pi[\gamma-\log(2\sqrt y|\eta(\tau)|^2)]+O(s-1)\)，精确得到
\[
\boxed{G^4 X^4=4\pi^3 e^\gamma}
\qquad\Longleftrightarrow\qquad
\frac{4\beta'(1)}{\pi}=\gamma-2\log\!\bigl(2\eta(i)^2\bigr).
\]
特别地：
* 若 \(\gamma=1/2\)，则精确等价于 \(G^8 X^8=16\pi^6 e\)；
* 集合 \(\{\pi,e,G,X\}\) 的代数无关性将直接蕴含 \(\gamma\) 超越（更弱地，仅需 \(\gamma\notin\mathbb Q\) 即可避免 \(G^4X^4/(4\pi^3)\) 为 \(e\) 的有理幂）；
* **障碍定位：** 任取两个 CM 点 \(\tau_1,\tau_2\) 作模差会精确消去 \(\gamma\)；而完备 \(\zeta\) 函数的规范变形 \(\xi_a(s)=e^{as(s-1)}\xi(s)\) 保持整性、零点、函数方程与 \(\xi_a(1)=\frac12\) 却将 \(\gamma\) 平移 \(2a\)。真正缺失的是关于 \(L\)-函数一阶导数 \(\beta'(1)\)（即 \(X\)）与经典周期 \(\{\pi,e,G\}\) 之间关系的超越数理论。

在 [blind19.py](blind19.py) 中，以 50 位精度直接计算 `mp.dirichlet(1, [0,1,0,-1], derivative=1)`，核验 \(G^4X^4=4\pi^3 e^\gamma\) 达到相对误差 \(0.0\)。

---

## 5　Dwork 一阶喷流 \(1/2\)-反例与 Barnes 谱 \(\zeta\) 混合喷流退化（`d8, d10`）

### 命题 19C.5（Dwork 一阶喷流 \(1/2\)-反例与 \(p=2\) 缩放抹除）

考虑一参数指数积分族
\[
Q(a):=1+\frac12\int_0^\infty x^a(1-x)e^{-x}\,dx=1+\frac12\bigl(\Gamma(a+1)-\Gamma(a+2)\bigr)=1-\frac a2\Gamma(a+1).
\]
则 \(Q(0)=1\)（固定平凡周期，且在 \(a=0\) 处的被积一阶喷流在局部解析/过收敛芽环中非恰当），而一阶导数精确满足
\[
Q'(0)=-\frac12
\]
（\(\Gamma'(1)=-\gamma\) 在 \((1-x)\) 因子中被精确消去！）。进一步，在 \(p=2\) 处 Dwork 常数满足 \(\pi^{2-1}=-2\)，即 \(\pi=-2\)，从而 \(\pi Q'(0)=(-2)(-\frac12)=1\in\mathbb Z_2^\times\)——说明若不额外固定典范整格与跨地方周期配对，连 \(v_2(-1/2)=-1\) 这一最基本的 \(2\)-进分母信号都会被 Dwork 缩放因子抹除。

### 命题 19C.6（Barnes 谱 \(\zeta\) 混合喷流退化与多项式谱通用性）

1. 对 \(N\) 维 Barnes 谱 \(\zeta\) 函数 \(Z_N(s,a)=\sum_{m_1,\dots,m_N\ge 0}(m_1+\dots+m_N+a)^{-s}\)，定义混合喷流 \(J_N:=\left.\partial_s\partial_a Z_N(s,a)\right|_{(s,a)=(0,1)}\)。由 \(Z_N(s,1)=\sum_{r=0}^{N-1}c_{N,r}\zeta(s-r)\)（其中 \(\sum c_{N,r}j^r=\binom{j+N-2}{N-1}\)）精确得
   \[
   J_N=-c_{N,0}\gamma-\sum_{r=1}^{N-1}c_{N,r}\zeta(1-r).
   \]
   故 \(J_1=-\gamma\)，而对**一切 \(N\ge 2\)** 因 \(c_{N,0}=0\) 全部退化为精确有理数：
   \[
   J_2=\frac12,\qquad J_3=\frac{7}{24},\qquad J_4=\frac{5}{24},\qquad J_5=\frac{469}{2880}.
   \]
2. 对任意多项式 \(P(x)=\sum_{r=0}^d c_r x^r\in\mathbb Q[x]\)，谱 \(\zeta\) 函数 \(Z_P(s,a)=\sum_{n\ge 1}P(n)(n+a-1)^{-s}\) 的混合喷流为 \(J_P=-P(0)\gamma-\sum_{r=1}^d c_r\zeta(1-r)\)。取 \(P(x)=x+1\) 得 \(J_{x+1}=\frac12-\gamma<0\)（由正核定理直接为负）。但整个多项式谱网容许将 \(\gamma\) 替换为任意形式参数 \(r\)（含 \(r=1/2\)）而不改变任何局部热核展开系数。

---

## 6　\(q\)-Gamma 中点黎曼和与 Baker–Mahler 加速形式（`d7`）

这是盲测实验中唯一诞生于 \(q\)-差分世界、且直接给出针对**全体代数数 \(A\)** 的条件排除机制的全新路线。

### 定理 19C.7（\(q\)-Gamma 渐近展开与中点加速形式 \(D(q)\)）

对 \(0<q<1\)，令 \(q\)-Gamma 函数的对数导数在 \(x=1\) 处为
\[
\gamma_q:=-\psi_q(1)=\log(1-q)-(\log q)S(q),
\qquad
S(q):=\sum_{m=1}^\infty\frac{q^m}{1-q^m}=\sum_{n=1}^\infty d(n)q^n.
\]
记 \(q=e^{-\varepsilon}\)（\(\varepsilon>0\)）与正核 \(F(t)=\frac{1}{e^t-1}-\frac{e^{-t}}{t}\)。则：

1. **固定代数 \(q\) 的超越性（条件于 \(S(q)\in\overline{\mathbb Q}\)）：** 严格凸性给出 \(\gamma_q>0\)；若 \(q,S(q)\in\overline{\mathbb Q}\)，则由 Baker 对数线性型定理（及对数线性相关情形的 Lindemann 定理），\(\gamma_q\) 必超越（特别地 \(\gamma_q\ne 1/2\)）。
2. **精确黎曼和与 Mellin 渐近展开：** \(\gamma_{e^{-\varepsilon}}=\varepsilon\sum_{n\ge 1}F(n\varepsilon)\)，而 \(S(e^{-\varepsilon})\) 的 Mellin 变换为 \(\Gamma(s)\zeta(s)^2\)，留数推移给出精确全渐近展开
   \[
   \gamma_{e^{-\varepsilon}}\sim\gamma-\frac14\varepsilon+\frac{5}{144}\varepsilon^2-\frac{31}{86400}\varepsilon^4+\cdots
   \]
   全部非常数项系数皆为精确有理数（由 \(\zeta(1-2k)^2\) 与 \(\log\frac{1-e^{-\varepsilon}}{\varepsilon}\) 确定），\(\gamma\) 仅出现于常数项，故非零 Borel 奇点与外星导数对 \(\gamma\) 完全盲视。
3. **中点加速形式 \(D(q)\)：** 定义
   \[
   D(q):=2\gamma_{\sqrt q}-\gamma_q
   =\log\!\left(\frac{1-\sqrt q}{1+\sqrt q}\right)+\bigl(S(q)-S(\sqrt q)\bigr)\log q.
   \]
   几何上，\(D(e^{-\varepsilon})=\varepsilon\sum_{m=1}^\infty F\bigl((m-\tfrac12)\varepsilon\bigr)\) 恰为 \(\gamma=\int_0^\infty F(t)\,dt\) 的**中点黎曼和**，从而精确消去全部奇数次幂（含 \(-\frac14\varepsilon\)）：
   \[
   D(e^{-\varepsilon})=\gamma-\frac{5}{288}\varepsilon^2+\frac{217}{691200}\varepsilon^4+O(\varepsilon^6).
   \]
4. **条件超越性准则与三大缺口：** 若对某代数数 \(A\in\overline{\mathbb Q}\) 成立 \(\gamma=A\)，则 \(|D(e^{-\varepsilon})-A|=\frac{5}{288}\varepsilon^2+O(\varepsilon^4)\)。因此，若沿某代数序列 \(q_k\to 1^-\) 存在一致 Baker/\(q\)-Mahler 下界 \(|D(q_k)-A|\ge c\varepsilon_k^\kappa\)（其中 \(\kappa<2\)），即可排除一切代数数 \(A\)（更高阶根外推还可放宽 \(\kappa\)）。**三大未决障碍：** (i) 尚未建立 \(S(q)=\sum d(n)q^n\) 满足的 \(q\mapsto q^d\) Mahler 函数方程/模（\(x\)-平移方程并非 \(q\)-Mahler 模）；(ii) 代数 \(q\) 与代数 \(\varepsilon=-\log q\) 不能同时非平凡成立；(iii) 实端退化 \(q\to 1^-\) 离开 \(S(q)\) 的 \(p\)-进收敛盘 \(|q|_p<1\)。

在 [blind19.py](blind19.py) 中，已同时通过 SymPy 符号展开与 Clausen 加速 Lambert 级数 50 位高精度数值核验全部系数 \(-\frac14,\frac{5}{144},-\frac{31}{86400}\) 与 \(-\frac{5}{288},+\frac{217}{691200}\)。

---

## 7　与前十八轮交叉对比：打破研究惯性的真实收获

1. **跨体系独立共鸣（彻底夯实已知红线）：** 零历史信息的 10 名盲测者从完全不同的入口（PV 理论、Hadamard 除子、Barnes 谱热核、Dwork 一阶喷流、\(q\)-Gamma Mellin 符号）独立重证了与第 18–19A 轮完全一致的核心判别——**\(\gamma\) 永远不是局部微分 Galois 群、留数、热核系数或 Stokes 乘子的不变量，而是正则端与不规则端之间的全局连接常数 / Mellin 有限部。**
2. **四项真正跳出前 18 轮框架的新工具：**
   - **Laguerre–Hankel–Schur \(\zeta\)-值收敛下界**（`d3`）：把无对数逼近推进到纯 \(\zeta(k)\) 有理函数二次型，误差显式 \(\le \frac{1}{2(N+1)}\)；
   - **CM 点 Kronecker 恒等式 \(G^4X^4=4\pi^3 e^\gamma\)**（`d5`）：把 \(\gamma\) 的超越性与 \(L(s,\chi_4)'(1)\) 精确绑定；
   - **奇 \(\zeta\) 指数周期恒等式 \(\gamma=1-\frac12\log 2-T\)**（`d4`）：把 \(\gamma\) 归结为单个奇 \(\zeta\) 指数周期；
   - **\(q\)-Gamma 中点加速形式 \(D(q)\)**（`d7`）：开辟“代数 \(q\to 1^-\) 上一致 Baker/\(q\)-Mahler 测度”这一与第 1–18 轮完全正交的新战场。
3. **两条高价值反例警示：** `d8` 的 \(Q(a)=1-\frac a2\Gamma(a+1)\) 与 \(p=2\) 处 \(\pi(-1/2)=1\) 直接提醒我们在发展过收敛 Dwork 喷流时必须把典范整格与跨地方配对写死；`d10` 的 Barnes 混合喷流退化则避免我们在高维 Barnes 行列式上耗费无谓精力。
