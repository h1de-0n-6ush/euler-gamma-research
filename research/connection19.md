> 中文 | [English](en/connection19.md)

# 19A　中心连接矩阵 \(C_{0\to\infty}(\gamma)\) 的跨地方高度比较与 \(1/2\)-试纸审查

本篇对应第十九轮第一优先级主线，承接 [18A](tensor18.md) 与 [18C](stokes18.md)，系统审查三维欧拉 \(E\)-函数系统在正则奇点 \(z=0\) 与不规则奇点 \(z=\infty\) 之间的**中心连接矩阵 \(C_{0\to\infty}(\gamma)\)** 能否借助跨地方高度比较、\(p\)-曲率或过收敛 Frobenius 结构排除有理参数 \(r=1/2\)。**本篇没有证明 \(\gamma\) 无理或超越。** 所有结论均严格区分**已证明**、**条件性**与**仍开放**，并逐项接受“不暗中引入 \(\gamma\) 定义即排除 \(1/2\)”的试纸检验。

---

## 1　精确矩阵族、无条件基切变对照与归一化加法禁行定理

沿用 [18C](stokes18.md) 的三维欧拉系统
\[
Y'(z)=A_0(z)Y(z),
\qquad
A_0(z)=\begin{pmatrix}0&0&0\\0&-1&0\\1/z&-1/z&0\end{pmatrix}\in M_3(\mathbb Q(z)),
\]
其在 \(0\) 端与 \(\infty\) 端的规范基本解矩阵分别为
\[
\Phi_0=\begin{pmatrix}1&1&0\\0&e^{-z}&0\\0&\operatorname{Ein}(z)&1\end{pmatrix},
\qquad
\Phi_\infty=\begin{pmatrix}1&0&0\\0&e^{-z}&0\\-\log z&E_1(z)&1\end{pmatrix},
\]
满足精确连接关系 \(\Phi_0=\Phi_\infty C(\gamma)\)，其中对任意复参数 \(r\in\mathbb C\) 记
\[
C(r)=\begin{pmatrix}1&r&0\\0&1&0\\0&1&1\end{pmatrix},
\qquad
U(\delta)=I+\delta E_{12}=\begin{pmatrix}1&\delta&0\\0&1&0\\0&0&1\end{pmatrix}.
\]
单值矩阵 \(M_0=I+2\pi i E_{13}\)、形式无穷单值 \(\widehat M_\infty=I+2\pi i E_{13}\) 与 Stokes 乘子 \(\operatorname{St}_\pi=I-2\pi i E_{12}\) 对一切 \(r\in\mathbb C\) 恒满足拓扑相容恒等式
\[
C(r)M_0C(r)^{-1}=\widehat M_\infty\operatorname{St}_\pi=M_0\operatorname{St}_\pi.
\]

### 命题 19A.1（无条件基切变对照）

对任意有理数 \(q\in\mathbb Q\)（特别地 \(q=1/2\) 或 \(q=0\)），定义基切变基本解
\[
\Phi_0^{(q)}:=\Phi_0 U(q-\gamma)
=\begin{pmatrix}1&1&0\\0&e^{-z}&0\\0&\operatorname{Ein}(z)+q-\gamma&1\end{pmatrix}.
\]
则 \(\Phi_0^{(q)}\) 是**同一个有理系数方程 \(Y'=A_0Y\)** 的精确基本解，且满足 \(\Phi_0^{(q)}=\Phi_\infty C(q)\)。由于 \(U(q-\gamma)\) 与 \(M_0,\operatorname{St}_\pi\) 均交换，\(\Phi_0^{(q)}\) 与原始解 \(\Phi_0\) 具有**完全相同**的奇点型、形式微分模、\(M_0\)、\(\operatorname{St}_\pi\)、全局微分 Galois 群 \(\mathbb G_a^2\rtimes\mathbb G_m\)、全部素数处的 \(p\)-曲率、以及整函数阶与指数型。

* **试纸含义：** 任何在右乘基切变 \(\Phi_0\mapsto \Phi_0 U(\delta)\) 下不变的不变量，都不可能区分 \(\gamma\) 与任意有理数 \(q\)。该对照唯一破坏的条件是零点归一化 \(F(0)=0\)，因为 \((\operatorname{Ein}+q-\gamma)(0)=q-\gamma\)。

### 定理 19A.2（常规范形族与归一化加法禁行定理）

对任意 \(c\in\mathbb C\)，定义常规范变换矩阵 \(T_c=I+cE_{32}\) 与共轭联络矩阵
\[
A_c(z):=T_c A_0(z) T_c^{-1}=A_0(z)-cE_{32}
=\begin{pmatrix}0&0&0\\0&-1&0\\1/z&-1/z-c&0\end{pmatrix}.
\]
置 \(F_c(z)=\operatorname{Ein}(z)+c(e^{-z}-1)\)、\(G_c(z)=E_1(z)+ce^{-z}\)。则：

1. **精确归一化与连接矩阵：** \(F_c(0)=0\)，基本解 \(\Phi_0^{(c)}=T_c\Phi_0\) 与 \(\Phi_\infty^{(c)}=T_c\Phi_\infty\) 满足 \(Y'=A_c Y\) 及 \(\Phi_0^{(c)}=\Phi_\infty^{(c)}C(\gamma-c)\)，且保持 \(0\) 处留数、\(\infty\) 处斜率 \(1\)、\(M_0\) 与 \(\operatorname{St}_\pi\) 不变。
2. **系数域障碍（循环性）：**
   \[
   A_c(z)\in M_3(\mathbb Q(z))\iff c\in\mathbb Q,
   \qquad
   F_c(z)\text{ 为 }E\text{-函数}\iff c\in\overline{\mathbb Q}.
   \]
   因此，欲令中心连接参数 \(\gamma-c=q\in\mathbb Q\)（如 \(q=1/2\) 或 \(0\)）且保持 \(A_c\in M_3(\mathbb Q(z))\)，**当且仅当 \(\gamma\in\mathbb Q\)**（同理，使 \(F_c\) 成为 \(E\)-函数当且仅当 \(\gamma\in\overline{\mathbb Q}\)）。
3. **一般归一化加法禁行定理：** 设 \(F=\operatorname{Ein}+H\)，其中 \(H\) 为整函数且 \(H(0)=0\)，满足形如 \(y_3'=z^{-1}y_1+b(z)y_2\)（\(b\in\mathbb Q(z)\)，\(y_1=1,y_2=e^{-z}\)）的加法方程，且在 \(z\to+\infty\) 时具有形式指数振幅展开。则 \(H'(z)e^z=b(z)+z^{-1}\) 既是整函数又是有理函数，必为多项式 \(s(z)\in\mathbb Q[z]\)。由此
   \[
   H_\infty:=\int_0^\infty s(t)e^{-t}\,dt\in\mathbb Q,
   \]
   且由无穷远渐近匹配得中心连接参数 \(r=\gamma+H_\infty\in\gamma+\mathbb Q\)。故在整个归一化加法 \(\mathbb Q(z)\)-框架下，\(r\in\mathbb Q\iff\gamma\in\mathbb Q\)。

**证明要点：** 第 (1)–(2) 项直接由矩阵乘法与泰勒系数 \([z^n]F_c=(-1)^{n-1}(\frac1n-c)/n!\) 验证。对第 (3) 项，因 \(H\) 整且 \(H'=b(z)e^{-z}+z^{-1}e^{-z}\)，\(s(z):=H'(z)e^z=b(z)+z^{-1}\) 既在 \(\mathbb C\) 全纯又属 \(\mathbb Q(z)\)，故为多项式 \(s\in\mathbb Q[z]\)。分部积分得 \(H(z)=\int_0^z s(t)e^{-t}\,dt=H_\infty-e^{-z}P(z)\)（\(P\in\mathbb Q[z]\)），从而 \(F(z)=\operatorname{Ein}(z)+H_\infty-e^{-z}P(z)=(\gamma+H_\infty)+\log z+E_1(z)-e^{-z}P(z)\)，中心常数精确为 \(r=\gamma+H_\infty\in\gamma+\mathbb Q\)。\(\square\)

> **边界说明：** 定理 19A.2 排除的是保持 \((1,e^{-z})\) 作为基底的归一化加法 \(\mathbb Q(z)\)-对照，并不排除跳出该框架的其他有理 ODE。

### 推论 19A.3（公共有理标量 ODE 与跳出加法框架的秩-3 有理对照）

1. **公共有理标量 ODE 藏匿初值：** 令 \(a=-c\)，则全部单参数族 \(F_a(z)=\operatorname{Ein}(z)+a(1-e^{-z})\) 均满足**同一**有理系数三阶标量方程
   \[
   zF'''+2(z+1)F''+(z+2)F'=1,
   \]
   其幂级数系数 \(F_a(z)=\sum_{n\ge 1}a_nz^n\) 对全部 \(n\ge 2\) 满足固定有理递推
   \[
   n(n+1)^2a_{n+1}+2n^2a_n+(n-1)a_{n-1}=0,
   \]
   参数 \(a\) 被完整藏入初值 \(a_1=F_a'(0)=1+a\) 之中。因此单看标量微分算子的有理系数同样无法排除 \(a=q-\gamma\)。
2. **跳出加法框架的显式秩-3 有理对照：** 若允许同时使用 \(e^z\) 与 \(e^{-z}\)，置
   \[
   H(z):=\frac12(1-e^{-z})+\frac12\bigl(\operatorname{Ein}(z)-\operatorname{Ein}(-z)\bigr).
   \]
   则 \(H(0)=0\)，向量 \(Y=(e^z,e^{-z},H(z))^T\) 在 \(\mathbb P^1\setminus\{0,\infty\}\) 上满足严格有理系数方程 \(Y'=B(z)Y\)，其中
   \[
   B(z)=\begin{pmatrix}1&0&0\\0&-1&0\\\frac{1}{2z}&\frac12-\frac{1}{2z}&0\end{pmatrix}\in M_3(\mathbb Q(z)).
   \]
   该系统在 \(0\) 处为正则奇点、\(\infty\) 处具斜率 \(1\) 与非平凡 Stokes 跃变，且在正实轴上 \(\operatorname{Ein}(x)-\operatorname{Re}\operatorname{Ein}(-x)=E_1(x)+\operatorname{Ei}(x)\) 精确消去 \(\gamma+\log x\)，使 \(H(x)-\frac12\operatorname{Ei}(x)=\frac12+O(e^{-x})\)——实端连接常数恰为有理数 \(1/2\)。

---

## 2　精确闭式 \(p\)-曲率、Kurepa 左阶乘 \(\delta_p\) 与微分 Galois 群

### 定理 19A.4（精确闭式 \(p\)-曲率公式）

设 \(p\) 为素数，参数 \(c\) 为 \(p\)-进整数。对联络 \(\nabla_c=\frac{d}{dz}-A_c(z)\)，其模 \(p\) 的 \(p\)-曲率 \(\psi_p(A_c)=(\frac{d}{dz}-A_c)^p\bmod p\in M_3(\mathbb F_p(z))\) 由以下精确闭式给出：
\[
\psi_p(A_c)\equiv
\begin{pmatrix}
0&0&0\\
0&1&0\\
z^{-p}&S_p(z)+c&0
\end{pmatrix}\pmod p,
\qquad
S_p(z):=\sum_{j=0}^{p-1}(-1)^j j!\,z^{-j-1}\in\mathbb F_p(z).
\]
进一步：
1. \(\psi_p(A_c)=T_c\psi_p(A_0)T_c^{-1}\pmod p\)；
2. 对一切 \(c,z\)，\(\psi_p(A_c)\) 的特征多项式恒为 \(\lambda^2(\lambda-1)\)，Jordan 标准型恒为 \(J_2(0)\oplus J_1(1)\)（秩恒为 \(2\)）；
3. 在非奇异点 \(z=1\) 处，原始系统的 \((3,2)\) 项精确等于 Kurepa 左阶乘（即 \(p\)-进 Euler–Gompertz 常数 \(\delta_p=\sum_{j\ge 0}(-1)^j j!\) 的模 \(p\) 约化）：
   \[
   \psi_p(A_0)_{32}(1)=S_p(1)\equiv\delta_p\pmod p.
   \]

**证明要点：** 记 \(M_0=I\)，\(M_{k+1}=M_k'-A_c M_k\)。因 \(A_c\) 严格下块三角且前两行常值，归纳即得 \((M_k)_{1,*}=(0,0,0)\)（\(k\ge 1\)）、\((M_k)_{22}=1\)（对 \(k=p\)，\((-1)^p\equiv -1\)，注意 \((\partial_z-(-1))^p=\partial_z^p+1\equiv 1\pmod p\)）、\((M_k)_{31}=(-1)^k(k-1)!z^{-k}\)，在 \(k=p\) 时由 Wilson 定理得 \((M_p)_{31}\equiv z^{-p}\pmod p\)。对 \((3,2)\) 项，递推为 \(u_{k+1}=u_k'+(z^{-1}+c)\)（配对 \(u_1=z^{-1}+c\) 与 \(1\) 乘次），展开并用 \((d/dz)^j(z^{-1})=(-1)^j j!z^{-j-1}\) 与 \(p\mid\binom{p}{j}\)（\(1\le j\le p-1\)）即得 \(u_p\equiv c+S_p(z)\pmod p\)。共轭与特征多项式直接验证。\(\square\)

在 [connection19.py](connection19.py) 中，已对 \(p\in\{2,3,5,7,11,13\}\) 逐项符号核验上述精确闭式 \(p\)-曲率与共轭恒等式，并扫描全部 \(25\) 个素数 \(p\le 97\)：\(1-2\delta_p\equiv 0\pmod p\) 恰在 \(p\in\{3,7,17\}\) 成立。

### 命题 19A.5（显式微分 Galois 群与不变性）

在欧拉基 \(\Phi_0\) 下，\(Y'=A_0Y\) 的全局微分 Galois 群精确为三维半直积 \(\mathbb G_a^2\rtimes\mathbb G_m\)：
\[
\mathcal G_{\mathrm{diff}}(A_0)=\left\{
\begin{pmatrix}1&\nu&\lambda\\0&\chi&0\\0&1-\chi&1\end{pmatrix}
:\chi\in\mathbb G_m,\ \lambda,\nu\in\mathbb G_a\right\}.
\]
由于 \(A_c=T_cA_0T_c^{-1}\)，全体族 \(A_c\) 的微分 Galois 群彼此共轭，维数恒为 \(3\)，对任意特殊 \(c\) 均不发生降维。

---

## 3　四大跨地方框架的逐项体检

我们系统检验了四个主流算术几何框架能否对 \(C_{0\to\infty}(\gamma)\) 施加排除 \(r=1/2\) 的跨地方高度或秩限制：

| 框架 | 核心机制检验结果 | 能否排除 \(1/2\)？ | 精确失效原因或缺失前提 |
|---|---|---|---|
| **Bost 代数叶判据** | **直接失效（无条件）** | 否 | 商方程 \(y_2'=-y_2\) 对应算子 \(D=\frac{d}{dz}+1\) 在**每一个素数 \(p\ge 2\)** 处均满足 \(D^p(1)=1\not\equiv 0\pmod p\)，违反 Bost 定理“几乎所有素数处 \(p\)-曲率为零”的基本前提 |
| **Arakelov 高度 / 斜率不等式** | **对实参数自由** | 否 | 仅在平凡线丛 \(\mathbb Z\) 上赋予实端度量 \(\|1\|_\infty=e^{-\rho}\)，即可无矛盾编码任意 \(\rho\in\{0,1/2,\gamma\}\) 而不改变任何代数或有限地方数据；目前缺少由同一全局截面同时决定实端度量与有限地方赋值的算术扩张 |
| **Dwork \(F_p\) / 过收敛 \(F\)-等晶** | **局部正确，跨地方独立** | 仅条件成立 | 见下方命题 19A.6：各素数处 \(F_p=U(c_p)\operatorname{diag}(1,p)U(-c_p)\) 自身 Smith 指数为 \((0,1)\)，且 \(\lim_{n\to\infty}F_p^n=\bigl(\begin{smallmatrix}1&-c_p\\0&0\end{smallmatrix}\bigr)\) 为幂等元；无公共全局有理矩阵绑定时，抽象反模型同时实现 \(r=1/2\) 降秩与全素数满秩 |
| **精炼 Siegel–Shidlovskii / 指数动机** | **仅给析取 / 条件超越** | 仅条件成立 | Beukers（2006）给出 \(1,e^{-\xi},\operatorname{Ein}(\xi)\) 在代数点 \(\xi\ne 0\) 线性无关，取 \(\xi=1\) 仅推出**\(\gamma\) 与 \(\delta=eE_1(1)\) 不可能同为代数数**；\(E_\gamma\) 非分裂不能自动推出周期挠子泛性（需完整指数周期猜想） |

### 命题 19A.6（跨地方秩比较的条件引理与抽象独立反模型）

对线性多项式 \(P(X)=2X-1\)，[18A](tensor18.md) 证明了各素数 \(p\) 处 Dwork 对偶轨道矩阵的行列式满足 \(\det\mathcal O_1(\widetilde P;F_p)=2(p-1)(2c_p-1)\)，从而 Smith 指数在奇素数处为 \((0,0)\)、在 \(p=2\) 处为 \((0,1)\)，而实端在 \(r=1/2\) 处发生降秩。

1. **条件排除（严格）：** 若存在**同一个有理矩阵 \(N\in M_2(\mathbb Q)\)** 同时以实端轨道矩阵和某有限素数 \(p\) 处的轨道矩阵为其基变换，则两者秩相等；因而任一有限素数处的满秩立即排除 \(r=1/2\)（事实上若 \(N\) 在全部素数处具有上述 Smith 指数，则必有 \(\det N=\pm 2\)）。同理，若存在同一有理数 \(\rho\in\mathbb Q\) 使对一切素数均有 \(c_p=\iota_p(\rho)\)，则结合 \(c_p\in p\mathbb Z_p\) 立即迫使 \(\rho\in\bigcap_p p\mathbb Z_p=\{0\}\)。
2. **无绑定时的抽象独立反模型（无条件）：** 令 \(N_p=\operatorname{diag}(1,2)\)（对全部素数 \(p\)）与 \(N_{\mathbb R}(r)=\operatorname{diag}(1,2r-1)\)。该族矩阵同时精确复现全部局部 Smith 指数与 \(r=1/2\) 处的实端降秩，却无任何矛盾。因此，**仅靠收集更多素数上的 Smith 指数永远无法自动触发跨地方矛盾**，真正的缺口是构造把实端类 \(r\) 与有限端 \(F_p\) 绑定到同一全局对象上的比较定理。

---

## 4　严格 \(1/2\)-试纸总判定与复算验证

| 判据 | 是否用到 \(\gamma\) 的数值或定义？ | 能否排除 \(r=1/2\)？ | 能否推广排除任意 \(q\in\mathbb Q\)？ | 状态 |
|---|---|---|---|---|
| 实端快速衰减 \(u_r(x)=O(\log x)\) | **是**（等价于 \(r=\gamma\)） | 仅以 \(\gamma\ne 1/2\) 为前提 | 等价于 \(\gamma\notin\mathbb Q\) | 重述原问题 |
| Stirling 指数型 \(-1+(r-\gamma)\) | **是**（等价于 \(r=\gamma\)） | 仅以 \(\gamma\ne 1/2\) 为前提 | 等价于 \(\gamma\notin\mathbb Q\) | 重述原问题 |
| \(M_0,\operatorname{St}_\pi\)、Galois 群、\(p\)-曲率 | 否 | **否**（对基切变盲视，对 \(A_c\) 共轭不变） | **否** | 已证失效 |
| 加法框架内要求 \(A_c\in M_3(\mathbb Q(z))\) | 隐含（\(c=q-\gamma\in\mathbb Q\iff\gamma\in\mathbb Q\)） | **循环** | 循环 | 已证循环（19A.2） |
| 局部 Dwork 满秩（无跨地方绑定） | 否 | **否**（存在抽象独立反模型） | **否** | 缺跨地方比较 |
| 公共全局矩阵 \(N\in M_2(\mathbb Q)\) + Dwork 满秩 | 否 | **是**（条件性） | 需对一切 \(bX-a\) 一致建立 | 条件定理（19A.6） |

全部有限符号与数值核验收录于 [connection19.py](connection19.py) 与输出证书 [connection19.txt](connection19.txt)（`python replay.py connection`），覆盖常规范共轭 \(T_c A_0 T_c^{-1}=A_c\)、\(p\in\{2,3,5,7,11,13\}\) 精确闭式 \(p\)-曲率、\(p\le 97\) 的 Kurepa 扫描、跳出加法框架的秩-3 有理对照 \(B(z)\)、公共标量 ODE 与递推、Bost \(p\)-曲率失效及 Dwork 幂等极限。

**结论与遗留缺口：** 单靠目前掌握的局部不变量（单值、Stokes、微分 Galois、\(p\)-曲率与彼此解耦的局部 Dwork Frobenius），无法在跨地方高度比较中排除 \(r=1/2\)。本线唯一真正缺失的数学对象，是一个同时携带归一化实端扩张类 \(r\) 与过收敛 Frobenius 族 \(F_p\) 的全局算术扩张，以及能够一致覆盖全部线性型 \(bX-a\)（而不仅仅是 \(2X-1\)）的全局比较/高度定理。
