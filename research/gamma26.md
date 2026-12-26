> 中文 | [English](en/gamma26.md)

# 第 26 轮　受限混合特化、Stirling 阶乘塔与独立算术探索

**没有证明 $\gamma$ 无理或超越。** 本轮按[研究协作规则（37 条正式版）](../COLLABORATION_RULES.md)与战略配比执行四大研究轨道及两路独立跨模型对抗审查：26A（25%）审查受限混合函数 $\Psi_r(z)=e^zE_{1,2}(-z)-re^z-f(1/z)$ 的整除性与精确微分算子，拦截原稿逆向整除漏洞并证得对 Euler 尾项的**无条件永非混合定理**以及 Fischler–Rivoal 猜想 2 与第 20–25 轮逆向提升的精确 Borel 等价字典；26B（20%）完整保留并深化第 25C 轮作为独立算术成果，完成文献优先权核查、推广至任意阶无符号 Stirling 阶乘塔 $(G_0,\dots,G_m)$、建立零根纯单项式 Shidlovskii 行列式与多项式级有效 BCY 常数，并给出实端 $e\Gamma(-u,1)$ 与 Morita $\Gamma_p$ 桥接障碍；26C（10%）对 25C 与第 20–25 轮六大支柱执行跨轮依赖审计与符号统一；26D（45%）运行 4 组严格零历史隔离的原创干净室探索（`26D-1`–`26D-4`，涵盖 digamma 差分域与 Borel 复苏、指数积分模与 Mahler 条件关系门、以及 Morita $p$-进 $\Gamma_p'(1)$ 同余障碍）。全轮复算脚本见 [check26.py](check26.py) 与输出证书 [check26.txt](check26.txt)。

**符号统一约定（采纳 `26C` 与 `26R-2` 建议）。** 全文严格区分：$\Lambda_N:=\operatorname{lcm}(1,\dots,N)$（与 Laguerre 多项式 $L_n$ 区分）；$\gamma$ 为欧拉–马歇罗尼常数，而 $\gamma_{\mathrm{inc}}(a,x):=\int_0^x t^{a-1}e^{-t}\,dt$ 为下不完全 Gamma 函数；形式级数 $G_k(z)=\sum_{n\ge0}(-1)^nc(n+1,k+1)z^n$、其 $p$-进值 $V_{p,k}:=G_k(1)_p\in\mathbb Z_p$ 与其实端 Borel–Laplace 和 $\mathcal G_k:=\int_0^\infty e^{-t}\mathcal B(G_k)(t)\,dt$ 互不混写；循环微分模秩记作 $M_P$（与塔高 $m$ 区分）。

**逻辑依赖图（第 32、35 条）。** 26A 依赖 Fischler–Rivoal（2024，`arXiv:2301.13518`）定义 1 与引理 1、Chudnovsky–André–Katz 正则性定理及第 20D/25C 轮 $G$-函数原函数理论；26B 依赖第 25C 轮与 Bertrand–Chirskii–Yebbou（2004，`DOI:10.5802/afst.1069`）§1 与 §3；26C 审计第 20–25 轮并独立支撑 26B 的连续 $x$ 转移；`26D-1`–`26D-4` 彼此及与前 25 轮完全逻辑隔离。

---

## 26A　受限混合函数除法性质、精确算子与逆向提升的 Borel 等价字典

### 26A.1 拦截 `26A` 原稿整除漏洞与无条件永非混合定理【已证定理】

先记录本轮最具实质性的交叉拦截：执行会话 `26A`（DeepSeek V4.1 Flash `max`）初稿曾声称对 $f(w)=\sum_{n\ge0}(-1)^nn!w^n$ 及 $E$-函数 $F(z)$，“$(F(z)-f(1/z))/(z-1)$ 为混合函数 $\iff F(1)=0$”，其第 1.2–1.3 节依据“$r!\mid(n-1)!$”误推出 $S_{n-1}:=\sum_{r=0}^{n-1}(-1)^rr!=(n-1)!s_n$（$s_n\in\mathbb Z$），从而误判 $c=0$ 时 $h_0(w)=-wf(w)/(1-w)$ 的 Borel 伴随级数分母整除 $\Lambda_N$。本地 [check26.py](check26.py) 断言与独立对抗审查 `26R-2`（Mistral 5 Flash）**双路独立证伪了该步骤**：$r!\mid(n-1)!$ 是反向整除关系；早在 $n=4$ 即有 $S_3=-4$、$S_3/3!=-2/3\notin\mathbb Z$，而在 $n=6$ 有 $-S_5/6!=5/36$（$36\nmid\Lambda_6=60$），至 $n=20$ 已见 $\frac{1}{20}\log d_{20}>1.83$【反例或障碍】。

彻底追踪该反例后，我们得到比原稿更强且完全无漏洞的结构定理，同时打通了 Fischler–Rivoal 猜想 2 与第 20–25 轮核心障碍之间的精确等价桥梁：

> **定理 26A.1（混合除法 Borel 原函数等价定理与 Euler 尾项永非混合定理【已证定理】）。**
> 设 $F(z)=\sum_{n\ge0}f_nz^n$ 为任意 $E$-函数，$\mathfrak f(w)=\sum_{m\ge0}b_m m!w^m$ 为任意 Э-函数（即其形式 Borel 变换 $B(t):=\mathcal B(\mathfrak f)(t)=\sum_{m\ge0}b_m t^m$ 为 $G$-函数），$\Psi(z):=F(z)-\mathfrak f(1/z)$ 为 Fischler–Rivoal（2024，Definition 1）意义下的混合函数。
> 1. **一般等价判据**：商 $\frac{\Psi(z)}{z-1}$ 为混合函数（即存在混合函数 $\Psi_1(z)=A(z)+\mathfrak h(1/z)$ 使 $(z-1)\Psi_1=\Psi$ 作为形式 Laurent 级数成立，或在公共非反 Stokes 方向 $\theta\in(-\pi/2,\pi/2)$ 上作为 1-求和相等）**当且仅当**
>    $$
>    c:=F(1)\in\overline{\mathbb Q}
>    \qquad\text{且}\qquad
>    G_c(t):=e^t\int_0^t e^{-u}\bigl(c-B(u)\bigr)\,du
>    =\sum_{n=1}^{\infty}\frac{c-\sum_{k=0}^{n-1}b_k k!}{n!}\,t^n
>    \text{ 为 }G\text{-函数。}
>    $$
> 2. **精确 Borel 字典（猜想 2 $\equiv$ 缺失引理 X）**：对 $F\equiv0$，Fischler–Rivoal（2024）的**猜想 2**（`\label{conjantie}`：$\mathfrak f_\theta(1)=0\implies\frac{\mathfrak f(1/z)}{z-1}=\frac{w\mathfrak f(w)}{1-w}$ 为 Э-函数）经 Borel 变换 $B=\mathcal B(\mathfrak f)$ **逐项等价于**第 20–25 轮的逆向提升猜想（缺失引理 X）：
>    $$
>    \mathcal S_{\infty,\theta}(B)=\int_0^{\infty e^{i\theta}}e^{-u}B(u)\,du=0
>    \quad\Longrightarrow\quad
>    g_0(t)=-e^t\int_0^t e^{-u}B(u)\,du\text{ 为 }G\text{-函数}
>    \quad(\Longleftrightarrow\ \mathcal S_p(B)=0\ \forall p\text{ 且全分支 Fuchsian})。
> 3. **单值留数障碍与 Euler 尾项永非混合定理**：若 $\mathfrak f$ 的 Borel $G$-函数 $B(t)$ 在其解析延拓面上存在某闭路 $\gamma$ 满足 Laplace 扭曲周期 $\oint_\gamma e^{-u}B(u)\,du\ne0$（或如第 24B 轮 $B_r=\log^2(1+t)+2r\log(1+t)$ 具有非零二阶单值差 $8\pi^2(e^{t+1}-1)$），则对**任意** $c\in\mathbb C$，$G_c(t)$ 在 $t=\infty$ 必有 Poincaré 秩 $1$ 的不规则奇点（$e^t$ 落入单值生成空间），从而永非 $G$-函数。特别地，对 Euler 尾项 $f(w)=\sum_{n\ge0}(-1)^nn!w^n$（$B(t)=\frac{1}{1+t}$，$\operatorname{Res}_{u=-1}\frac{e^{-u}}{1+u}=e\ne0$）及**一切 $E$-函数 $F(z)$（包括 $F\equiv0$ 或 $F(1)=0$）**，
>    $$
>    \boxed{\;\frac{F(z)-f(1/z)}{z-1}\ \text{永非混合函数。}\;}
>    $$

*证明。* **（第 1 部分）** 若在公共非反 Stokes 方向 $\theta$ 的大扇区上成立 $(z-1)(A(z)+\mathfrak h_\theta(1/z))=F(z)-\mathfrak f_\theta(1/z)$（按约定归一化 $\mathfrak h(0)=0$，必要时将常数项并入 $A$），由 Fischler–Rivoal 引理 1（亦可直接用阶严格小于 $\frac{\pi}{\pi-\eta}$ 的 Phragmén–Lindelöf 与 Liouville 定理作用在整函数 $W(z)=(z-1)A(z)-F(z)$ 上，经 `26R-1` 审核通过）可得形式 Laurent 等式 $(z-1)(A(z)+\mathfrak h(1/z))=F(z)-\mathfrak f(1/z)$。令 $A(z)=\sum_{n\ge0}\alpha_n z^n$、$\mathfrak h(w)=\sum_{m\ge1}\beta_m w^m$，比较 $z^n$（$n\ge1$）系数得 $\alpha_{n-1}-\alpha_n=f_n$；对 $n=1,\dots,N$ 求和并令 $N\to\infty$（因 $A$ 为整函数，$\alpha_N\to0$）即得 $\alpha_0=\sum_{n\ge1}f_n=F(1)-f_0$，故 $c:=F(1)=f_0+\alpha_0\in\overline{\mathbb Q}$。再比较 $z^0$ 与 $z^{-m}$（$m\ge1$）系数得 $\beta_1=c-b_00!$ 及 $\beta_{m+1}-\beta_m=-b_m m!$，归纳即得 $\beta_m=c-\sum_{k=0}^{m-1}b_k k!$，即 $\mathfrak h(w)=\frac{w(c-\mathfrak f(w))}{1-w}$。对其逐项取形式 Borel 变换 $G_c(t):=\sum_{m\ge1}\frac{\beta_m}{m!}t^m$，直接求导得
$$
G_c'(t)=\beta_1+\sum_{m\ge2}\frac{\beta_{m-1}-b_{m-1}(m-1)!}{(m-1)!}t^{m-1}=c+G_c(t)-B(t),\qquad G_c(0)=0,
$$
解得 $G_c(t)=e^t\int_0^t e^{-u}(c-B(u))\,du$。反之，若 $c=F(1)\in\overline{\mathbb Q}$ 且 $G_c$ 为 $G$-函数，由 André–Beukers 定理（Beukers 2006 Corollary 2.2）$A(z)=(F(z)-c)/(z-1)$ 为 $E$-函数，且 $\mathfrak h(w)=\frac{w(c-\mathfrak f(w))}{1-w}$ 为 Э-函数，直接相乘恢复 $(z-1)(A+\mathfrak h(1/z))=F-\mathfrak f(1/z)$。

**（第 2 部分）** 取 $F\equiv0$（即 $c=0$）并改号，即见 $\frac{w\mathfrak f(w)}{1-w}$ 为 Э-函数 $\iff g_0(t)=-e^t\int_0^t e^{-u}B(u)\,du$ 为 $G$-函数；而 $\mathfrak f_\theta(1)=\int_0^{\infty e^{i\theta}}e^{-u}B(u)\,du=\mathcal S_{\infty,\theta}(B)$。结合[第 20 轮定理 20D.3](gamma20.md) 与[第 21 轮](gamma21.md)即得括号中刻画。

**（第 3 部分 — 两路独立证明）** *解析路（适用一切 $c\in\mathbb C$）*：因 $e^{-u}$ 整函数故 $\oint_\gamma e^{-u}c\,du=0$，绕闭路 $\gamma$ 解析延拓使 $G_c(t)$ 增量恰为 $-\left(\oint_\gamma e^{-u}B(u)\,du\right)e^t\ne0$。对 $B(t)=\frac{1}{1+t}$，绕 $u=-1$ 逆时针一圈的增量为 $-2\pi i e\cdot e^t\ne0$，且直接消元给出 $G_c$ 的极小微分方程：$c=0$ 时为 $(1+t)y''-ty'-y=0$，$c\ne0$ 时为 $(1+t)y'''+(1-t)y''-2y'=0$，两者的齐次核均含 $e^t$（[check26.py](check26.py) 已符号核验），故 $t=\infty$ 为 Poincaré 秩 $1$ 的不规则奇点。由 Chudnovsky–André–Katz 正则性定理（每个 $G$-函数的极小微分方程在 $\mathbb P^1(\mathbb C)$ 上必为 Fuchsian，仅具正则奇点），$G_c(t)$ 对一切 $c\in\mathbb C$ 均非 $G$-函数。*纯 $p$-进算术路（适用一切 $c\in\overline{\mathbb Q}$）*：对任意 $d$ 次代数数 $c\in\overline{\mathbb Q}$（极小多项式 $P_c\in\mathbb Z[X]$），$B_c(t)=\frac{1}{1+t}-c$ 的 $p$-进缺陷为 $U_p(1)-c$；由 Bertrand–Chirskii–Yebbou（2004）与[第 25C 轮](gamma25.md)（及下文定理 26B.1），满足 $P_c(U_p(1))\ne0$ 的素数具正 Mertens 密度 $\ge\frac{1}{d+1}$（特别 $c=0$ 时 $\ge\frac12$），故 $C_{\mathcal P}(B_c)=\infty$，由[第 20D 轮](gamma20.md) $G_c$ 分母呈超指数增长，永非 $G$-函数。$\square$

> **推论 26A.2（受限混合猜想 3 的直接推论【条件性定理】）。**
> 仅在 Euler 尾项 $f(w)=\sum_{n\ge0}(-1)^nn!w^n$ 上假定 Fischler–Rivoal（2024）**猜想 3**（`\label{conj1}`：$\Psi_\theta(1)=0\implies\frac{\Psi(z)}{z-1}$ 混合），立得对**一切 $E$-函数 $F(z)$** 有 $F(1)\ne f_0(1)=\delta$，即 $\delta=eE_1(1)\notin\mathbf E$；特取 $F_r(z)=e^zE_{1,2}(-z)-re^z$（若 $\gamma\in\overline{\mathbb Q}$ 则 $F_\gamma$ 为 $E$-函数且 $F_\gamma(1)=\delta$）即得 $\gamma\notin\overline{\mathbb Q}$，且此推导无需借助 Beukers 定理对 $F_r(1)$ 的超越性判定。*(另由 Beukers 2006，对一切 $r\in\overline{\mathbb Q}$ 无条件有 $F_r(1)=e(\operatorname{Ein}(1)-r)\notin\overline{\mathbb Q}$。)*

### 26A.2 $\Psi_r$ 与 $\widetilde\Psi_r$ 的精确微分算子与局部奇点【已证定理】

记 $D=\frac{d}{dz}$，$\psi_1(z)=e^zE_{1,1}(-z)=\frac{e^z-1}{z}$，$\psi_2(z)=e^zE_{1,2}(-z)=\frac{e^z\operatorname{Ein}(z)}{z}$（其中 $E_{a,s}(z)=\sum_{n\ge0}\frac{z^n}{n!(n+a)^s}$ 采 Fischler–Rivoal 2024 规范），$F_r=\psi_2-re^z=-r-rz\psi_1+\psi_2$，$g(z)=f(1/z)$（1-求和为 $ze^zE_1(z)$，在 $z=1$ 处 $\Psi_{r,0}(1)=e(\gamma-r)$）。向量 $(1,\psi_1,\psi_2,g)^T$ 构成闭合秩-4 $\mathbb Q(z)$-微分模：
$$
\psi_1'=\left(1-\frac1z\right)\psi_1+\frac1z,\qquad
\psi_2'=\left(1-\frac1z\right)\psi_2+\frac1z\psi_1,\qquad
g'=\left(1+\frac1z\right)g-1.
$$
经 `26A` 计算并由 [check26.py](check26.py) 与 `26R-2` 独立核验：
1. **$F_r$ 的极小零化算子（3 阶）**：$M_{F,r}=z^2Q_rD^3-z(2rz^2-2rz-5r-2z+5)D^2+(rz^3-5rz^2-6rz+4r-z^2+7z-4)D+(2rz^2+rz-4r-2z+3)$，其中 $Q_r(z)=rz+r-1$。
2. **$g(z)=f(1/z)$ 的极小零化算子（2 阶）**：$M_g=z^2D^2-(z^2+z)D+1$（解空间 $\operatorname{span}\{ze^z,g\}$）。
3. **混合差 $\Psi_r=F_r-g$ 的极小零化算子（精确 4 阶，对一切 $r\in\mathbb C$ 成立）**：在基 $(1,\psi_1,\psi_2,g)$ 中，坐标矩阵 $(\Psi_r,\Psi_r',\Psi_r'',\Psi_r''')$ 的精确行列式为
   $$
   \det(\Psi_r,\Psi_r',\Psi_r'',\Psi_r''')=\frac{2\bigl(rz^4-4rz^3+rz^2-2rz-2r-2z^3+10z^2-6z+2\bigr)}{z^6}\not\equiv0
   $$
   （关于 $r$ 线性且系数多项式不成比例，故对**每个固定 $r\in\mathbb C$** 恒非零）。按 `26R-2` 精确表述修订：**首一** 4 阶零化算子将 $F_r$ 与 $g$ 同送至同一非零有理函数 $h_r(z)=\frac{2\Delta_r(z)}{z^3(rz^4-4rz^3+rz^2-2rz-2r-2z^3+10z^2-6z+2)}$（其中 $\Delta_r=rz^4+rz^3-4rz^2-10rz+4r-2z^3+2z^2+10z-4$）；除以 $h_r(z)$ 后的有理算子 $\mathcal A_r/(2\Delta_r)$ 将 $F_r$ 与 $g$ 同时送至常数 $1$。
4. **分别零化 $F_r$ 与 $g$ 的极小公共算子（精确 5 阶）**：$\mathcal L_r^{\mathrm{sep}}=\operatorname{LCLM}(M_{F,r},M_g)$（首项系数 $z^3\Delta_r(z)$），因 $L_{F,r}$ 与 $L_g$ 公共核为零故阶恰为 $3+2=5$。
5. **全直线相容版本 $\widetilde\Psi_r(z)=e^z(\operatorname{Ein}(z)-r)-\frac1z f(1/z)$（秩-2 算子 $L_{\mathrm{mix}}$）**：其 1-求和在全体 $z>0$ 上精确为 $\widetilde\Psi_{r,0}(z)=e^z(\log z+\gamma-r)$，且 $L_{\mathrm{mix}}:=zD^2+(1-2z)D+(z-1)$ 精确满足 $L_{\mathrm{mix}}(e^z(\operatorname{Ein}(z)-r))=L_{\mathrm{mix}}(e^zE_1(z))=1$ 与 $L_{\mathrm{mix}}(\widetilde\Psi_{r,0})=0$。
6. **局部奇点与 Beukers 去奇异障碍【反例或障碍】**：一阶秩-4 系统仅在 $\{0,\infty\}$ 有极点，$z=1$ 对一切 $r$ 均为严格正则点；标量算子在 $z=1$ 处仅于孤立代数点 $r=\frac12$（$M_{F,r}$，表观指数 $0,1,3$）、$r=\frac23$（$\mathcal A_r$）及 $r=\frac34$（$\mathcal L_r^{\mathrm{sep}}$）出现表观奇点。因此混合除法失败并非 Beukers 去奇异所能处理的局部奇点问题，而是 Borel 平面上不可消除的全局不规则奇点（$e^t$ 单值）与超指数分母高度障碍。

---

## 26B　无符号 Stirling 阶乘塔、纯单项式 Shidlovskii 行列式与有效 BCY 常数

### 26B.1 第 25C 轮文献优先权核查（第 36 条）与 $F_3$ 符号更正【已证定理】

经核查 arXiv 与 Crossref/DOI 10 篇主要文献——Bertrand–Chirskii–Yebbou（2004，`DOI:10.5802/afst.1069`）、Matala-aho–Zudilin（2018，`arXiv:1703.02633`）、Väänänen（2018，`arXiv:1705.04183`，**显式排除 $\alpha_i-\alpha_j\in\mathbb Z$** 的汇合重参数情形）、Seppälä（2018，`arXiv:1809.10997`）、Ernvall-Hytönen–Matala-aho–Seppälä（2018/2021）、Palojärvi（2022）、Chirskii（2014/2015/2019）与 Sorokin（1986/1988）——均**未见**汇合参数导数 $F_2(z)=\left.\partial_\alpha{}_2F_0(\alpha,1\mid-z)\right|_{\alpha=1}=\sum_{n\ge0}n!H_n(-z)^n$、$V_p(1)$ 或下文完整 Stirling 阶乘塔 $(G_k)$ 的显式定理陈述（注：因 zbMATH 存在人机验证未作全库穷举，且一般三角微分 Galois 原理可隐含部分代数无关性，故严格按第 36 条标定为**已知 BCY 框架的新特化与推广**，不作“文献首见”绝对宣称）。

**对 $F_3$ 的符号纠偏【已证定理】**：记无符号第一类 Stirling 数 $c(n,k)=|s(n,k)|$（$\prod_{j=0}^{n-1}(x+j)=\sum c(n,k)x^k$），有恒等式 $c(n+1,k+1)=n!\,e_k(1,\frac12,\dots,\frac1n)$，特别 $c(n+1,1)=n!$、$c(n+1,2)=n!H_n$、$c(n+1,3)=\frac{n!}{2}(H_n^2-H_n^{(2)})$。定义完整无符号 Stirling 阶乘塔（为避免 `26R-2` 指出的带号/无号歧义，显式写出两种记号）：
$$
G_k(z):=\sum_{n\ge0}(-1)^n c(n+1,k+1)z^n,\qquad
Y_k(z):=zG_k(z)=\sum_{n\ge0}(-1)^n c(n+1,k+1)z^{n+1}=(-1)^k\sum_{N\ge k+1}s(N,k+1)z^N\qquad(k\ge0),
$$
其中 $G_0=F_1$、$G_1=F_2$。由指数生成函数 $(-\log(1-w))^{k+1}/(k+1)!=\sum_{N\ge k+1}c(N,k+1)w^N/N!$，立即有精确 Borel 变换：
$$
\mathcal B(Y_k)(s)=\frac{(-1)^k}{(k+1)!}\log^{k+1}(1+s),\qquad
\mathcal B(G_k)(s)=\frac{(-1)^k}{k!}\frac{\log^k(1+s)}{1+s},
$$
以及闭合 $\mathbb Q(z)$-耦合微分系统 $D_m$（记 $L:=z^2\frac{d}{dz}+(z+1)$）：
$$
LG_0=1,\qquad LG_k=-zG_{k-1}\quad(k\ge1).
$$
相反，若在 3 阶项取加号 $\widetilde F_3(z)=\sum_{n\ge0}\frac{n!}{2}(H_n^2+H_n^{(2)})(-z)^n$，则其 Borel 变换为 $\mathcal B(\widetilde F_3)(s)=\frac{2\operatorname{Li}_2(-s)+\log^2(1+s)}{2(1+s)}$，混入双对数 $\operatorname{Li}_2(-s)$ 而不属于纯对数塔（[check26.py](check26.py) 与 `26R-2` 已精确核验）。

### 26B.2 任意阶 Stirling 塔代数无关与自包含定量 $p$-进非消失【已证定理】

记 $V_{p,k}:=G_k(1)_p=\sum_{n\ge0}(-1)^n c(n+1,k+1)\in\mathbb Z_p$（由 $v_p(c(n+1,k+1))\ge v_p(n!)-k\lfloor\log_p n\rfloor\to\infty$ 绝对收敛；$V_{p,0}=U_p(1),V_{p,1}=V_p(1)$）。

> **定理 26B.1（Stirling 阶乘塔任意阶代数无关与联合 $p$-进定量非消失【已证定理】）。**
> 1. **（代数无关，`26R-1` 全票通过）** 对一切整数 $m\ge0$，形式级数 $G_0,\dots,G_m$ 在 $\mathbb C(z,e^{1/z},\log z)$ 上代数无关（特别在 $\mathbb C(z)$ 上代数无关）。
> 2. **（定量加权 $p$-进非消失）** 设 $P\in\mathbb Q[X_0,\dots,X_m]$ 为总次数 $d\ge1$ 的非零多项式，记 $M_P:=\dim_{\mathbb C(z)}\operatorname{span}_{\mathbb C(z)}\{(z^2\frac{d}{dz})^j P(G_0,\dots,G_m):j\ge0\}\le M:=\binom{d+m+1}{m+1}$。则
>    $$
>    \liminf_{x\to\infty}\frac{1}{\log x}\sum_{\substack{p\le x\\P(V_{p,0},\dots,V_{p,m})\ne0}}\frac{\log p}{p-1}
>    \ge\frac{1}{M_P}\ge\frac{1}{\binom{d+m+1}{m+1}}.
>    $$
>    特别地，对任意次数 $m+1$ 且 $Q(0)=0$ 的非零多项式 $Q\in\mathbb Q[T]$ 及 $a\in\mathbb Q$，$S_p(Q(\log(1+t)))\ne a$ 的素数加权密度下极限至少为 $\frac{1}{m+2}$。

*证明。* **（第 1 部分：Kolchin–Ostrowski 证明，取代 `26B` §2.4(ii) 不完整 Galois 草稿）** 置 $x=1/z$，定义 $u_k(x):=e^{-x}Y_k(1/x)$（$k=0,\dots,m$），直接由 $D_m$ 验得 $u_0'=-e^{-x}/x$、$u_k'=u_{k-1}/x$（$k\ge1$）。另在基域 $L_0:=\mathbb C(x,e^x,\log x)$ 上引入积分元 $w_j'=e^{-x}(\log x)^j/x$（$0\le j\le m$）。显式下三角变换
$$
u_k(x)=\sum_{j=0}^{k}(-1)^{j+1}\frac{(\log x)^{k-j}}{(k-j)!\,j!}\,w_j(x)\qquad(0\le k\le m)
$$
满足 $(u_k)'=u_{k-1}/x$（$k\ge1$）及 $(u_0)'=-w_0'=-e^{-x}/x$（[check26.py](check26.py) 已验至 $k=6$），且对角系数 $(-1)^{k+1}/k!\ne0$，因而在 $L_0$ 上可逆，故 $L_0(w_0,\dots,w_m)=L_0(u_0,\dots,u_m)=L_0(G_0,\dots,G_m)$。由 Kolchin–Ostrowski 定理，若 $w_0,\dots,w_m$ 在 $L_0$ 上代数相关，必存在非零多项式 $P(T)=\sum_{j=0}^d c_j T^j\in\mathbb C[T]$（$c_d\ne0$）与 $g\in L_0$ 使 $g'=e^{-x}P(\log x)/x$。以 $E:=e^x$ 为不定元（$e^x$ 在 $\mathbb C(x,\log x)$ 上超越）对 $g\in\mathbb C(x,\log x)(E)$ 在 $E=0$ 处作 Laurent 展开，提取 $E^{-1}$ 系数 $h\in\mathbb C(x,\log x)$，得 $h'-h=P(\log x)/x$。设 $h=A/B$ 为 $\mathbb C(x)[L]$（$L:=\log x$）中既约分式，若 $q\mid B$ 为首一不可约因子（$\deg_L q=e\ge1$），极点阶比较迫使 $q\mid D(q)$（$D=\frac{\partial}{\partial x}+\frac1x\frac{\partial}{\partial L}$），而 $\deg_L D(q)<\deg_L q$ 迫使 $D(q)=0$，从而 $L^{e-1}$ 系数满足 $c_{e-1}'=-e/x$，在 $\mathbb C(x)$ 中无解。故 $h\in\mathbb C(x)[L]$；比较最高 $L$-次项得 $h_d'-h_d=c_d/x$（$h_d\in\mathbb C(x)$），若 $h_d$ 在 $x=0$ 有极点则 $h_d'$ 极点阶至少为 $2$ 矛盾，若在 $x=0$ 正则则左端留数为 $0$ 而右端留数为 $c_d\ne0$，矛盾！因此 $w_0,\dots,w_m$ 从而 $G_0,\dots,G_m$ 在 $L_0$ 上代数无关。

**（第 2 部分：按 `26R-1` 要求补全自包含 Mertens 密度证明）** 将 $P$ 清分母为 $\widetilde P\in\mathbb Z[X_0,\dots,X_m]$（按 26C(a) 零点集不变），并取 $M_P$ 维循环微分模 $\mathcal M_P\subseteq\operatorname{Sym}^d D_m$（当 $M_P=\binom{d+m+1}{m+1}$ 即全部次数 $\le d$ 单项式 $\mathbf f=(1,f_1,\dots,f_{M_P-1})^T$，满足 $z^2\mathbf f'=B(z)\mathbf f$，$B\in M_{M_P}(\mathbb Z[z])$ 且 $\deg B\le1$，仅在 $\{0,\infty\}$ 有奇点）。
1. *Kummer 多项式分母界*：对任意单项式 $\prod_{k=0}^m G_k^{a_k}$（$\sum a_k\le d$），$z^n$ 系数除以 $n!$ 为 $\sum_{n_1+\dots}\binom{n}{n_1,\dots}^{-1}\prod (-1)^{n_i}e_{k_i}(1,\dots,1/n_i)$；由 Kummer 进位定理与 $e_{k_i}$ 的 $\Lambda_n^{k_i}$ 分母界，对一切 $p\le n$ 估值 $\ge -(d(m+1)-1)\lfloor\log_p n\rfloor$，对 $p>n$ 整，故公共分母整除 $\Lambda_N^{d(m+1)-1}=e^{O_{d,m}(N)}$（[check26.py](check26.py) 已验）。
2. *加权 Siegel 引理与 Shidlovskii 非退化*：任取 $\varepsilon\in(0,\frac12)$ 并置 $K_n:=\lfloor(M_P-\varepsilon)n\rfloor$。采用 BCY（2004）§2 Lemma 2.1 与[第 25C 轮](gamma25.md)的 $n!$-缩放 Type-I 规范（先以 $\Lambda_{K_n}^{d(m+1)-1}$ 清分母），由 Siegel 引理存在不全为零的整多项式行向量 $\mathbf P^{(0)}\in\mathbb Z[z]^{M_P}$（$\deg P_i^{(0)}\le n$）使 $\operatorname{ord}_0(\mathbf P^{(0)}\cdot\mathbf f)\ge K_n$ 且系数高度满足 $\log H(\mathbf P^{(0)})\le n\log n+O_\varepsilon(n\sqrt{\log n})$。以 $D_*=z^2\frac{d}{dz}$ 迭代生成 $\mathcal A(z)=(\mathbf P^{(0)},\dots,\mathbf P^{(M_P-1)})$；由 Shidlovskii 引理（下文定理 26B.2(b) 给出显式常数 $n_0(\operatorname{Sym}^d D_m)\le 2dM+4M^2$），存在与 $n$ 无关的移位 $s\le n_0$ 使 $\operatorname{rank}\mathcal A(1)=M_P$，取其中 $M_P-1$ 行与目标线性型 $\mathbf c_{\widetilde P}$ 在常点 $z=1$ 组成非零整行列式 $\Delta_n\in\mathbb Z\setminus\{0\}$，其高度满足 $\log|\Delta_n|\le (M_P-1)n\log n+O_\varepsilon(n\sqrt{\log n})$。
3. *伴随阵估计与 Mertens 转换*：设 $Z_P(x):=\{p\le x:\widetilde P(V_{p,0},\dots,V_{p,m})=0\}$。对每个 $p\in Z_P(K_n)$（$K_n:=\lfloor(M_P-\varepsilon)n\rfloor$），在 $\mathbb Q_p$ 中伴随展开 $\Delta_n=\widetilde P(V_p)\Delta_{n,1}+\sum_{j=2}^{M_P}R_j(1)_p\Delta_{n,j}$ 因首项为零，并结合第 1 步每素数分母估值界 $(d(m+1)-1)\lfloor\log_p K_n\rfloor$，给出 $v_p(\Delta_n)\ge\min_{j\ge2}v_p(R_j(1)_p)\ge v_p(K_n!)-O_{d,m}(\log_p K_n)$（第 29 轮 `29H-1` 勘误订正：原写 $O_{d,m}(\log K_n)$ 漏写底数 $p$；乘以 $\log p$ 后恰为每素数 $O_{d,m}(\log K_n)$，对至多 $\pi(K_n)$ 个素数求和精确为 $O_{d,m}(K_n)$）。对全体 $p\in Z_P(K_n)$ 求和（结合 $\log|\Delta_n|\ge\sum_{p\in Z_P(K_n)}v_p(\Delta_n)\log p$ 与 $v_p(K_n!)=\frac{K_n}{p-1}+O(\log_p K_n)$）：
   $$
   K_n\sum_{p\in Z_P(K_n)}\frac{\log p}{p-1}
   \le\log|\Delta_n|+O(K_n)
   \le (M_P-1)n\log n+O_\varepsilon(n\sqrt{\log n}).
   $$
   两边同除 $K_n\log K_n=(M_P-\varepsilon)n\log n+O(n)$ 并令 $n\to\infty$，得 $\limsup_{n\to\infty}\frac{1}{\log K_n}\sum_{p\in Z_P(K_n)}\frac{\log p}{p-1}\le\frac{M_P-1}{M_P-\varepsilon}$。由 Mertens 定理 $\sum_{p\le K_n}\frac{\log p}{p-1}=\log K_n+O(1)$ 取补集，再结合 26C(c) 精确连续 $x$ 转移（$K_n\le x<K_{n+1}$ 差 $O_{M_P}(1)$ 项，误差 $O_{M_P}(\frac{\log x}{x})$）并令 $\varepsilon\to0^+$，即证下界 $\ge\frac{1}{M_P}$。最后因 $S_p(\log^{k+1}(1+t))=(-1)^k(k+1)!V_{p,k}$，$S_p(Q(\log(1+t)))-a$ 为 $(V_{p,0},\dots,V_{p,m})$ 的非零一次多项式（$d=1$），故 $M_P\le m+2$，给出 $\ge\frac{1}{m+2}$。$\square$

### 26B.3 纯单项式 Shidlovskii 行列式与多项式级有效 BCY 常数【已证定理】

> **定理 26B.2（纯单项式 Shidlovskii 行列式与精确局部广义阶 / 有效 BCY 常数【已证定理】）。**
> 1. **（纯单项式 Shidlovskii 行列式，`26R-1` 全票通过）** 置 $d=1,M=m+2$，对系统 $D_m$ 的向量 $\mathbf F=(1,G_0,\dots,G_m)^T$ 与任意非零多项式行向量 $\mathbf P^{(0)}\in\mathbb Q[z]^M$（$\deg P_i^{(0)}\le n$）满足 $\operatorname{ord}_0(\mathbf P^{(0)}\cdot\mathbf F)\ge Mn+M-1-\sigma$（$\sigma\ge0$），经 $D_*=z^2\frac{d}{dz}$ 迭代形成的 $M\times M$ 矩阵 $\mathcal A(z)$ 满足
>    $$
>    \det\mathcal A(z)=z^{Mn+\binom{M}{2}-\sigma}Q(z),\qquad \deg Q\le\sigma.
>    $$
>    特别地，在极大 Padé 阶 $\sigma=0$（$K=Mn+M-1$）处，$\det\mathcal A(z)=C_{m,n}z^{Mn+\binom{M}{2}}$（$C_{m,n}\in\mathbb Q$）；只要指标 $(n,\dots,n)$ 正规（$C_{m,n}\ne0$，[check26.py](check26.py) 已对 $M=3,n=1,\dots,5$ 及 $M=4,n=1,2,3$ 全部核验），$\det\mathcal A(z)$ 在 $\mathbb C^*$ 上**无任何零点**（对一切 $\alpha\in\mathbb Q^\times$ 精确有 Shidlovskii 移位 $s=0$）。
> 2. **（精确广义阶与多项式级有效 Shidlovskii 常数，对照 BCY 2004 §3 pp. 251–252 核实）** 系统 $\operatorname{Sym}^d D_m$（秩 $M=\binom{d+m+1}{m+1}$）仅在 $\{0,\infty\}$ 有奇点，其次数 $q=2$，精确矩阵高度 $H(\operatorname{Sym}^d D_m)=d$，且 Bertrand–Beukers 广义阶为
>    $$
>    r_0(\operatorname{Sym}^d D_m)=-d,\qquad r_\infty(\operatorname{Sym}^d D_m)=0.
>    $$
>    由 Bertrand–Chirskii–Yebbou（2004，§3 pp. 251–252，引 Bertrand–Beukers 1985 定理 1 与引理 2bis，$r_0=C_1M+C_2M^2$、$n_0\le2r_0$、$C_1=-\sum r_a$、$C_2\le q$），立得
>    $$
>    \boxed{\;n_0(\operatorname{Sym}^d D_m)\le 2(dM+2M^2)=2dM+4M^2.\;}
>    $$
>    配合精确验证的 $F$-类参数 $c_1=d(m+1),c_2=1,c_3=d(m+1),D_0=1$ 及 $H(\operatorname{Sym}^d D_m)=d$ 代入 BCY 定理 1.1（p. 243–244，$K=\mathbb Q,\xi=1,h(1)=\ln2$），对一切非零整多项式 $P\in\mathbb Z[X_0,\dots,X_m]$（$\deg P\le d$、高度 $H$），令 $H^*=\max\{H,H_0\}$，均存在显式区间 $[P_{\mathrm{lower}}(\ln H^*),P_{\mathrm{upper}}(\ln H^*)]$ 内的素数 $p$ 使
>    $$
>    \bigl|P(V_{p,0},\dots,V_{p,m})\bigr|_p\ge (H^*)^{-M-\frac{M+3+2MC_5}{\sqrt{\ln\ln H^*}}}.
>    $$

*证明。* **（第 1 部分）** 每次应用 $D_*+(\cdot)A_0$ 使多项式次数至多增 $1$，故 $\deg\det\mathcal A(z)\le\sum_{k=0}^{M-1}(n+k)=Mn+\binom{M}{2}$。记第 $k$ 行尾向量（第 $1,\dots,M-1$ 列）为 $\mathbf a_k$，由 $A_0$ 的下双对角结构立得 $\mathbf a_{k+1}+\mathbf a_k=z\mathcal L(\mathbf a_k)$，其中 $\mathcal L(\mathbf a)_j:=za_j'-a_j-a_{j+1}$（$a_{m+1}:=0$）且 $\mathcal L$ 保零点阶（$\mathcal L(z^r\mathbf v)\in z^r\mathbb Q[z]^{m+1}$）。写 $\mathbf a_k=(z\mathcal L-I)^k\mathbf a_0=\sum_{r=0}^k(-1)^{k-r}\binom{k}{r}\mathbf b_r$，其中 $\mathbf b_r:=(z\mathcal L)^r\mathbf a_0$ 满足 $\operatorname{ord}_0\mathbf b_r\ge r$。按多重线性性，尾阵任意删去一行后的 $(M-1)\times(M-1)$ 子式为 $\mathbf b$-子式的整线性组合，任何非零子式必选取 $M-1$ 个互异指标 $r_1<\dots<r_{M-1}$（重行行列式为零），故其 $\operatorname{ord}_0\ge 0+1+\dots+(M-2)=\binom{M-1}{2}$。把 $\mathcal A$ 第 $0$ 列替换为 $\mathcal A\mathbf F=(R^{(0)},\dots,R^{(M-1)})^T$（因 $F_0=1$ 不改行列式），每项 $\operatorname{ord}_0 R^{(k)}\ge K=Mn+M-1-\sigma$。沿第 $0$ 列作 Laplace 展开即得
$$
\operatorname{ord}_0\det\mathcal A(z)\ge K+\binom{M-1}{2}=Mn+\binom{M}{2}-\sigma,
$$
与次数上界 $\le Mn+\binom{M}{2}$ 联立即证。

**（第 2 部分，按 `26R-1` 要求补全局部广义阶严格推导）** 在 $z=0$ 处，$D_m$ 的非齐次特解 $U=(1,G_0,\dots,G_m)^T\in\mathbb Q[[z]]^{m+2}$ 形式阶为 $0$；齐次 $(m+1)\times(m+1)$ 块 $z^2v'+(z+1)v=-zNv$（$N$ 为下移幂零阵）经 $v=e^{1/z}z^{-1}w$ 化为 $zw'=-Nw$，精确基础解系为 $v(z)=e^{1/z}z^{-1}\sum_{j=0}^m\frac{(-\log z)^j}{j!}N^j\mathbf c$，全部齐次解的广义阶均为 $-1$，故 $r_0(D_m)=-1$；取 $d$ 次对称幂后最小广义阶为 $r_0(\operatorname{Sym}^d D_m)=-d$。在 $z=\infty$（$w=1/z$）处，$Y'(w)=-w^{-2}A_m(1/w)Y(w)$ 在 $w=0$ 仅具简单极点（正则奇点），其留数矩阵对角元为 $0$ 与 $+1$（单一 $m+1$ 阶 Jordan 块），故 $\operatorname{Sym}^d D_m$ 留数特征值为 $0,1,\dots,d$，最小非正广义阶 $r_\infty(\operatorname{Sym}^d D_m)=0$。在单项式基 $e_{\mathbf a}=G_0^{a_0}\cdots G_m^{a_m}$（$\sum a_k\le d$）下，$z^2e_{\mathbf a}'=a_0e_{\mathbf a-\mathbf e_0}-(z+1)(\sum a_k)e_{\mathbf a}-z\sum_{k\ge1}a_k e_{\mathbf a-\mathbf e_k+\mathbf e_{k-1}}$，全部多项式系数均为整数且绝对值 $\le d$，故 $T(z)=z^2$、$q=2$、$H(\operatorname{Sym}^d D_m)=d$（见 BCY Remark 1.5 p. 246）。代入 BCY §3 pp. 251–252 与 Theorem 1.1 即得所证（注：如 `26R-2` 提示，多项式界 $2dM+4M^2$ 源自 BCY §3 局部指数公式而非 Theorem 1.1/1.2 通用双指数界）。$\square$

### 26B.4 实端 $e\Gamma(-u,1)$ 恒等式与 Morita $\Gamma_p$ 桥接障碍【已证定理 / 反例或障碍】

1. **实端 Borel–Laplace 生成恒等式【已证定理，`26R-2` 80 位核验通过】**：定义 $\mathcal G_k:=\int_0^\infty e^{-t}\mathcal B(G_k)(t)\,dt=\frac{(-1)^k}{k!}\int_0^\infty e^{-t}\frac{\log^k(1+t)}{1+t}\,dt$，则
   $$
   \sum_{k\ge0}\mathcal G_k u^k=\int_0^\infty e^{-t}(1+t)^{-1-u}\,dt=e\,\Gamma(-u,1)=e\bigl(\Gamma(-u)-\gamma_{\mathrm{inc}}(-u,1)\bigr),
   $$
   展开 $\Gamma(1-u)=1+\gamma u+\sum_{r\ge1}A_r u^{r+1}$（$A_1=\frac{\gamma^2}{2}+\frac{\pi^2}{12}$，$A_2=\frac{\gamma^3}{6}+\frac{\gamma\pi^2}{12}+\frac{\zeta(3)}{3}$）及 $\gamma_{\mathrm{inc}}(-u,1)=-\frac1u+\sum_{r\ge0}S_{r+1}u^r$（$S_r:=\sum_{n\ge1}\frac{(-1)^n}{n!\,n^r}$），精确得 $\mathcal G_0=e(-\gamma-S_1)=\delta$ 及 $\mathcal G_r=-e(A_r+S_{r+1})$（$r\ge1$，[check26.py](check26.py) 已 42 位认证）。
   - **障碍【反例或障碍】**：生成函数是**上不完全 Gamma** $e\Gamma(-u,1)$ 而非 $\Gamma(1+u)$，$\gamma$ 与 $\pi^2,\zeta(3)$ 及下不完全 Gamma 尾和 $S_{r+1}$ 不可分离地混合；任何有限线性组合均无法消去 $S_{r+1}$ 单独提取 $\gamma$ 或 $\Gamma^{(k)}(1)$。
2. **$p$-进解析生成函数与 Morita $\Gamma_p$ 冲突【反例或障碍】**：在 $\mathbb Z_p$ 上一致收敛的解析函数 $U_p(u):=\sum_{n\ge0}(-1)^n(1+u)_n$ 满足 $V_{p,k}=\frac{1}{k!}U_p^{(k)}(0)$。其收敛源自 $n!$ 中 $p$ 因子累积趋零，而 Morita $\Gamma_p(n)=(-1)^n\prod_{1\le j<n,p\nmid j}j$ 恰剔除 $p$ 的倍数、保留单位部，二者函数方程结构冲突，不存在将 $V_{p,k}$ 表为 $\Gamma_p^{(j)}(1)$ 有限多项式的恒等式。

---

## 26C　第 25C 轮压力复核与第 20–25 轮核心定理综合账本

`26C`（Kimi K3.1 Pro `high`）对第 25C 轮三处细节及第 20–25 轮六大核心支柱执行了系统审计：

### 26C.1 第 25C 轮三项严格核验【已证定理 / 反例或障碍】

1. **清分母无例外素数【已证定理】**：令 $\widetilde P=D_PP\in\mathbb Z[X,Y]$（$D_P\in\mathbb Z_{>0}$），因 $D_P\in\mathbb Q_p^\times$，对**每个素数 $p$（含 $p\mid D_P$）** 恒有 $P(U_p,V_p)=0\iff\widetilde P(U_p,V_p)=0$，且在行列式高度中仅引入 $O_{P,M}(1)$ 常数项。
2. **极小循环微分模秩【已证定理】**：由 $D(F_1-a)=-(z+1)(F_1-a)+1-(z+1)a$ 与 $D(F_2-a)=-(z+1)(F_2-a)-z(F_1-a)-(2z+1)a$，精确有 $M_{X-a}=2$、$M_{Y-a}=3$（对一切 $a\in\mathbb Q$ 成立），从而该行列式法的最优指数分别为 $U_p(1)\ne a$ 密度 $\ge\frac12$ 与 $V_p(1)\ne a$ 密度 $\ge\frac13$。
3. **连续 $x$ 转移与非零值测度边界【已证定理 / 反例或障碍】**：因 $K_n=\lfloor(M_P-\varepsilon)n\rfloor$ 满足 $K_{n+1}-K_n=O_{M_P}(1)$，区间 $(K_n,x]$ 贡献仅 $O_{M_P}(\frac{\log x}{x})$，无需任何素数间距定理即得 $\liminf_{x\to\infty}R_P(x)=\liminf_{n\to\infty}R_P(K_n)$。伴随估计 $v_p(\Delta_n)\ge\min\{v_p(q_p),n-C_P\}$ 虽给出弱最大值测度 $\max_{p\le K_n}|P(U_p,V_p)|_p\ge\exp(-\frac{1+o(1)}{M_P-\varepsilon}K_n\log K_n)$（注意存在有效下界本身**早见于 BCY 2004 定理 1.1**，不作原创宣称），但**不能推出乘积下界** $\prod_{p\le x}|q_p|_p$（单个零点即致乘积归零，且超阈值大估值不受约束）。

### 26C.2 第 20–25 轮核心定理依赖兼容总账【已证定理】

审计确认第 20–25 轮六大支柱完全自洽（特别澄清：支柱 4 的 $\Lambda_N^3$ 分母并非套用支柱 1 的纯整版本，而是通过支柱 2 算术 $G$-函数原函数理论中 $v_p(\Lambda_N^3)=O(\log N)\ll v_p(N!)$ 与 $\log\Lambda_N\sim N$ 合法衔接）：

| 核心支柱与成果 | 分级 | 关键依赖与文献定位 | 四目标对照行为 |
|---|---|---|---|
| **支柱 1（20D）**：整系数 holonomic $G$-函数零–无穷二分律 $C_{\mathcal P}(B)\in\{0,\infty\}$ | 已证定理 | Holonomic + ACK 正则性；背景见 Bombieri（1981）、André（2000） | 与目标无关 |
| **支柱 1 边界（20D）**：$R\ge1$ 非 holonomic $C_{\mathcal P}=\log2$ 反例 | 反例或障碍 | 显式构造，证明 holonomic 不可或缺 | 与目标无关 |
| **支柱 2（21A–22A）**：有限例外权重正向提升（含 $\Lambda_N^{O(1)}$ 类） | 已证定理 | 支柱 1 + $G$-函数原函数理论与分母界 | 与目标无关 |
| **支柱 3（23B–23C）**：全分支指数系数为零的逆向有限判据 | 已证定理 | 必须假设**全部**必需分支上 $c_w=0$（不能单凭原支多项式增长） | 仅见强加指数系数 |
| **支柱 4–5（24B/25A/25B）**：相反绕行 $c_1-c_{-1}=8\pi i e(\gamma-r)$、广义双点 BVP 与对数族逆向提升 $\Leftrightarrow\gamma\notin\mathbb Q$ | 已证定理（等价）/ 条件性定理（无理性） | `25A` 勘误后全量验证；依赖支柱 2 的 $\Lambda_N^3$ 扩展 | 数值上区分 $r=\gamma$ 与 $\frac12,\sqrt2,2^{1/3}$，但假若 $\gamma=q\in\mathbb Q$ 则在 $r=q$ 同归零，不能排除任意有理数 |
| **支柱 6（25C/26B）**：Stirling 塔 $(G_0,\dots,G_m)$ 代数无关、定量 $p$-进密度 $\ge1/M_P$、纯单项式 Shidlovskii 行列式与有效 BCY 常数 | 已证定理 | Kolchin–Ostrowski + Kummer 界 + BCY（2004）§1、§3；独立于支柱 1–5 | 无目标参数，四对照输出完全一致 |

---

## 26D　严格历史隔离的原创路线探索（45%，4 组干净室）

本轨道完全屏蔽前 25 轮一切构造与障碍记录，仅提供 $\gamma=\lim_{n\to\infty}(H_n-\log n)=-\Gamma'(1)$ 及目标 $\gamma\notin\mathbb Q$ / $\gamma\notin\overline{\mathbb Q}$，允许自由选用任何数学理论（执行 4 组独立会话，其中 `26D-4` 按第 16 条动态追加以绕开 $E_1/\operatorname{Ein}$ 路线汇聚）：

1. **`26D-1`（DeepSeek V4.1 Flash `max`）— Digamma 差分方程、Borel 零模盲视与差分域刚性【已证定理 / 反例或障碍】**：
   - 将 $\gamma$ 刻画为有理差分方程 $F(z+1)-F(z)=1/z$ 归一化初值 $F(1)=0$ 在 $+\infty$ 处的渐近常数 $F(x)=\psi(x)+\gamma\sim\log x+\gamma+S(1/x)$，其中 $S(u)=-\frac u2-\sum_{n\ge1}\frac{B_{2n}}{2n}u^{2n}$。
   - **精确 Borel 变换与零模盲视（`26R-2` 57 位认证）**：$\mathcal BS(t)=\frac1t-\frac{1}{1-e^{-t}}$ 在 $t=0$ 处**可去**（值 $-\frac12$），极点恰为 $t_k=2\pi ik$（$k\in\mathbb Z\setminus\{0\}$），全为简单极点且留数均为 $-1$；Laplace 积分给出 $\int_0^\infty e^{-zt}\mathcal BS(t)\,dt=\psi(z)-\log z$ 与 Binet 积分 $\gamma=\int_0^\infty e^{-t}(\frac{1}{1-e^{-t}}-\frac1t)\,dt$（[check26.py](check26.py) 已 48 位核验）。按 `26R-2` 精确修订：侧向 Borel 重求和、外星导数与 Stokes 现象所编码的全部非零极点 $t_k\ne0$ 对应全部非零周期 Fourier 模 $e^{-2\pi ikz}$，而对一切 $c\in\mathbb C$ 平移族 $F_c=\psi+c$ 仅改动 $k=0$ 常数模（原点 $\delta$-支承），故一切非零极点与复苏不变量对 $\{\gamma,\frac12,\sqrt2,2^{1/3}\}$ 完全相同。
   - **抽象差分域同构定理（`26R-2` 通过并附嵌入域限定）**：因 $\psi$ 有无穷多个有限极点 $0,-1,-2,\dots$，故 $F_c$ 在 $\mathbb C(z)$ 上超越，从而 $K_c:=\overline{\mathbb Q}(z,F_c)$ 作为带移位 $\sigma(F_c)=F_c+1/z$ 的**抽象** $\overline{\mathbb Q}(z)$-差分域对一切 $c,c'\in\mathbb C$ 均同构（$F_c\mapsto F_{c'}$；注意此为抽象 $\overline{\mathbb Q}(z)$-同构，并非固定 $\mathbb C$ 的嵌入子域同构）。评价泛函 $\operatorname{ev}_1(F_c)=c-\gamma$ 处于抽象差分域结构之外。

2. **`26D-2`（Kimi K3.1 Pro `high`）与 `26D-3`（Mistral 5 Flash `high`）— 独立收敛至 $E_1/\operatorname{Ein}$ 模盲视与 Mahler 条件关系门【已证定理 / 条件性定理 / 反例或障碍】**：
   - 两组独立干净室探索者再次不约而同收敛至 $E_1(z)=\operatorname{Ein}(z)-\log z-\gamma$ 及其固定有理算子 $\mathcal L=zD^3+(z+2)D^2+D$（`26D-2`）与 $L=zD^2+(z+1)D$（`26D-3`），独立复证全部局部指数、单值、Stokes、$p$-曲率与微分 Galois 群对 $c\in\{\gamma,\frac12,\sqrt2,2^{1/3}\}$ 全盲（交叉印证[第 25E 轮](gamma25.md)）。
   - `26D-3` 另显式整理了 $G(z)=e^z\operatorname{Ein}(z)=\sum_{n\ge1}\frac{H_n}{n!}z^n$ 的 $E$-函数系统，并梳理主要文献链：Mahler（1968，`DOI:10.1098/rspa.1968.0111`）经 Aptekarev（2009，`arXiv:0902.1768` Remark 1）与 Rivoal（2012）记录的无条件代数无关定理 $\operatorname{tr.deg}_{\overline{\mathbb Q}}\overline{\mathbb Q}(e,\operatorname{Ein}(1))=2$（及 Wolfs–Van Assche 2025，`arXiv:2404.09799` 的多 Laguerre 逼近进展）。由此记 $\Delta_r:=e(\operatorname{Ein}(1)-r)$，对一切 $r\in\overline{\mathbb Q}$ 无条件有 $\operatorname{tr.deg}_{\overline{\mathbb Q}}\overline{\mathbb Q}(e,\Delta_r)=2$，进而给出逻辑锐利的**条件性关系门【条件性定理】**：若存在非零 $P\in\overline{\mathbb Q}[X,Y]$ 使 $P(e,\delta)=0$，则必有 $\gamma\notin\overline{\mathbb Q}$。*(诚实声明：该条件性推论逻辑无误，但在常规超越数预期下 $e$ 与 $\delta$ 本身被猜想代数无关，故假设 $P(e,\delta)=0$ 预期为假，不视为现实突破路径。)*

3. **`26D-4`（Kimi K3.1 Pro `high`，动态追加正交非-$E_1$/非-$\operatorname{Ein}$ 路线）— Morita $p$-进 $\Gamma_p'(1)$ 的 Wilson 同余与 CRT 障碍【已证定理 / 反例或障碍】**：
   - **第 27 轮勘误。** 记 $\gamma_p=-\Gamma_p'(1)$，$W_p=((p-1)!+1)/p$。$\gamma_p\equiv-W_p\bmod p$ 的适用范围限于 $p\ge5$，在 3 处须保留 Bernoulli 修正。证明见 [27C](gamma27.md)。
   - **精确低素数与 $p$-进赋值**：在 $p=3,5,7,11,13$ 处 $\gamma_p\bmod p$ 依次为 $0,0,2,10,0$（$p\ge5$ 与 $-W_p\bmod p$ 完全一致）；进一步有 $\gamma_3\equiv3\pmod9$（$v_3(\gamma_3)=1$）及 $\Gamma_5(26)+1=41363226782215962625\equiv125\pmod{625}$ 给出 $\gamma_5\equiv20\pmod{25}$ 与 $v_5(\gamma_5)=1$（[check26.py](check26.py) 已核验 $-W_p\bmod p$ 与 $p=5$ 模 $25$ 稳定性）。
   - **CRT 有限阴影障碍与算例纠偏【反例或障碍】**：对任意有限奇素数集 $S$，中国剩余定理总给出有理整数 $A\in\mathbb Z$ 同步满足一切 $p\in S$ 的模 $p$ 同余及给定有限赋值。*纠偏记录*：`26D-4` 原稿以 $-W_p\bmod p$ 所举 $A=65$（以及第 26 轮针对 $-W_p$ 与模 $25$ 补出的 $A=30095$）在 $p\ge5$ 有效；纳入 $p=3$ 精确勘误后，同步匹配 $p\in\{3,5,7,11,13\}$ 全部真实模 $p$ 同余**且**同时匹配 $\gamma_3\equiv3\pmod9$ 与 $\gamma_5\equiv20\pmod{25}$ 的最小正整数为 $A=5070=2\cdot3\cdot5\cdot13^2$。再加之 $\mathbb R$ 不存在连续域嵌入到 $\mathbb C_p$（缺少实端 $\gamma$ 与 $\gamma_p$ 的跨地方比较定理），$v_5(\gamma_5)=1$ 虽将 $\gamma_5$ 与 $1/2,\sqrt2,2^{1/3}$（均具 $v_5=0$）分开，却完全不能约束实端 $\gamma$。

---

## 强制四目标对照检验（第 26 条）与五类成果总分级（第 23 条）

| 判据 / 结构 | $\gamma$ | $\frac12$ | $\sqrt2$ | $2^{1/3}$ | 能否非循环区分？ |
|---|---|---|---|---|---|
| 26A.1 商 $(F(z)-f(1/z))/(z-1)$ 混合性 | 永非混合（一切 $E$-函数 $F$） | 永非混合 | 永非混合 | 永非混合 | **否**（对所有目标恒假；仅在猜想 3 下排除 $\delta\in\mathbf E$） |
| 26A.2 算子阶（4 阶 / LCLM 5 阶）与局部奇点 | 4 / 5，正则 | 4 / 5（$r=\frac12$ 表观） | 4 / 5，正则 | 4 / 5，正则 | **否**（$\det(\Psi_r,\dots,\Psi_r''')\not\equiv0$ 对一切 $r$ 成立） |
| 26B.1–26B.2 Stirling 塔密度 $\ge1/M_P$、纯单项式 $\det$ 与有效 BCY | 无目标参数（代数规范不适用 $\gamma$） | $L_{1/2}$ 密度 $\ge\frac13$ | 范数 $d=2$ 密度 $\ge\frac16$ | 范数 $d=3$ 密度 $\ge\frac1{10}$ | **否**（仅反映系数字段代数次数，无实端比较） |
| 26D-1 Digamma Borel 极点 $2\pi ik$ 与抽象差分域 $K_c$ | 相同极点与抽象域 | 完全相同 | 完全相同 | 完全相同 | **否**（仅评价 $\operatorname{ev}_1(F_c)=c-\gamma$ 区分，等价于原问题） |
| 26D-2 / 26D-3 固定 $E_1/\operatorname{Ein}$ 模不变量 | 相同 | 相同 | 相同 | 相同 | **否**（26D-3 条件门 $P(e,\delta)=0$ 预期假设不成立） |
| 26D-4 Morita $v_5(\gamma_5)=1$ 与 Wilson 同余 | **未定**（缺 $\mathbb R\leftrightarrow\mathbb Q_5$ 比较） | $v_5=0$（排除等于 $\gamma_5$） | $v_5=0$（同左） | $v_5=0$（同左） | **否**（仅区分 $\gamma_5$，且整数 $A=30095$ 复现全部有限同余） |

**五类成果总分级：**

- **已证定理**：定理 26A.1（混合除法 Borel 原函数充要等价、Fischler–Rivoal 猜想 2 $\equiv$ 缺失引理 X 字典、单值留数障碍与 Euler 尾项永非混合定理）；26A.2 精确 3/2/4/5 阶算子与 $L_{\mathrm{mix}}$；26B.1 $F_3$ 符号更正与 Stirling 塔 Borel 恒等式；定理 26B.1（Stirling 塔任意阶 Kolchin–Ostrowski 代数无关与自包含 Mertens 密度 $\ge1/M_P$）；定理 26B.2（纯单项式 Shidlovskii 行列式 $\det\mathcal A=z^{Mn+\binom{M}{2}-\sigma}Q(z)$ 与多项式级有效 BCY 常数 $n_0\le2dM+4M^2$、精确矩阵高度 $H(\operatorname{Sym}^d D_m)=d$）；26B.4 实端生成恒等式 $\sum\mathcal G_ku^k=e\Gamma(-u,1)$；26C 第 25C 轮清分母零例外、极小秩 $M_{X-a}=2,M_{Y-a}=3$、连续 $x$ 转移与第 20–25 轮支柱兼容账本；26D-1 digamma Borel 变换与抽象差分域同构；26D-4 Wilson 商同余与 $\gamma_5\equiv20\pmod{25}$。
- **条件性定理**：推论 26A.2（受限猜想 3 于 Euler 尾项 $\implies\delta\notin\mathbf E$ 且 $\gamma\notin\overline{\mathbb Q}$）；26D-3 条件关系门（$P(e,\delta)=0\implies\gamma\notin\overline{\mathbb Q}$，预期前提为假）。
- **研究猜想**：$\gamma\notin\mathbb Q$、$\gamma\notin\overline{\mathbb Q}$、$\delta\notin\mathbf E$、Fischler–Rivoal 猜想 1–3（即缺失引理 X）、以及任意阶 Stirling 塔 $(1,G_0,\dots,G_m)$ 在所有 $n\ge1$ 处的 Padé 正规性 $C_{m,n}\ne0$。
- **数值证据**：[check26.py](check26.py) 中 $p\le300$ 上 $U_p(1)$ 模 $p$ 仅 4 零点 $\{2,5,13,37\}$（$v_2(U_2(1))=2$，其余模 $p^2$ 非零）及 $V_{p,2}$ 模 $p$ 仅 1 零点 $\{19\}$（模 $19^2$ 非零，100% 在 $\mathbb Z_p$ 非零）；$M=3,n\le5$ 与 $M=4,n\le3$ 的纯单项式系数非零验证；42–80 位高精度积分核验。
- **反例或障碍**：**拦截并证伪 `26A` §1.2–1.3 的 $S_{n-1}=(n-1)!s_n$ 漏洞**（$n=4$ 时 $-2/3\notin\mathbb Z$，$n=6$ 时 $5/36$ 且 $36\nmid60$）；`26A` 局部 Beukers 去奇异失效与 Euler 尾项永非混合障碍；`26B` 实端 $e\Gamma(-u,1)$ 中 $S_{r+1}$ 尾和混合障碍与 Morita $\Gamma_p$ 单位部/阶乘部冲突障碍；`26C` 非零值乘积下界失效障碍；`26D-1` Borel 零模盲视与抽象差分域障碍；`26D-2`/`26D-3` 固定 $E_1/\operatorname{Ein}$ 模盲视障碍；`26D-4` 有限同余 CRT 整数阴影（$A=65$ 与纠偏后 $A=30095$）及缺失 $\mathbb R\leftrightarrow\mathbb Q_p$ 比较障碍。

---

## 跨模型对抗审查总录（26R）与第 27 轮战略建议

本轮使用 Open Math OS Platform 共完成第一波 7 组会话（`26A`、`26B`、`26D-1` DeepSeek V4.1 Flash `max`；`26C`、`26D-2`、`26D-4` Kimi K3.1 Pro `high`；`26D-3` Mistral 5 Flash `high`）及第二波 2 组独立跨模型对抗审查（`26R-1` Kimi K3.1 Pro `high`；`26R-2` Mistral 5 Flash `high`），全部 **9/9** 返回完整正文与 `turn_complete` 事件，均已停机回收。所有平台会话标识、凭证与私有记录均不入库。

| 审查对象 | 审查者 | 裁定 | 采纳的关键修订与拦截 |
|---|---|---|---|
| **26A 原稿 $F(1)=0$ 判据与 $S_{n-1}=(n-1)!s_n$** | 本地 [check26.py](check26.py) + `26R-2`（Mistral） | **彻底否决并重写** | 双路拦截 $n=4$（$-2/3\notin\mathbb Z$）与 $n=6$（$5/36,36\nmid60$）致命整除错漏（`26R-1` 未查具体 $n$ 而漏检，凸显跨模型审查与程序断言的互补价值）；已彻底改写为无漏洞的定理 26A.1（永非混合 + 猜想 2 $\equiv$ 缺失引理 X）。 |
| **26A 4 阶 / 5 阶算子** | `26R-2`（Mistral） | 修订后通过 | 独立验得 $\det(\Psi_r,\dots,\Psi_r''')\not\equiv0$ 对一切固定 $r$ 成立；按建议明区分首一 4 阶算子送至公共有理函数 $h_r(z)$ 与除以 $h_r(z)$ 后送至 $1$。 |
| **26B.1(a) Kolchin–Ostrowski 证明** | `26R-1`（Kimi） | **全票通过** | 逐行核查无漏洞；同步确认并废弃 `26B` §2.4(ii) 未限制到固定 $e^x,\log x$ 子群的 Galois 草稿。 |
| **26B.1(b) 任意阶 $p$-进 Mertens 密度** | `26R-1`（Kimi） | 补全完整证明后通过 | 确认指数 $\binom{d+m+1}{m+1}$ 与 $1/(m+2)$ 无误；按要求在本报告补写自包含加权 Siegel 引理 + Kummer 分母 + 伴随阵 + 连续 $x$ 转移完整证明。 |
| **26B.2(a) 纯单项式 Shidlovskii 行列式** | `26R-1`（Kimi） | **全票通过** | 次数、零点阶、$(z\mathcal L-I)^k$ 展开与 Laplace 展开全数过关；按建议细化行/列措辞并显式标明 $\sigma\ge0$ 通用形式与正规性条件 $C_{m,n}\ne0$。 |
| **26B.2(b) 有效 BCY 常数 $n_0\le2dM+4M^2$** | `26R-1` + `26R-2` + 本地对照 BCY 原文 | 修订归属与补证后通过 | 直接核查 NUMDAM 扫描件确认该多项式界来自 **BCY 2004 §3 pp. 251–252**（非 `26B` 误引的 Theorem 1.1/1.2，且 `26R-2` 扫描 OCR 误读了 p. 244 指数）；已补全 $r_0=-d,r_\infty=0,H(D)=d$ 完整证明。 |
| **26B $F_3$ 纠偏与实端 $e\Gamma(-u,1)$** | `26R-2`（Mistral） | **通过（微调记号）** | 80 位验证全部符号与系数；按建议显式定义 $Y_k=zG_k$ 并区分 $\gamma$ 与下不完全 Gamma $\gamma_{\mathrm{inc}}(-u,1)$。 |
| **26D-1 Digamma Borel 与差分域** | `26R-2`（Mistral） | 修订后通过 | 57 位认证 Laplace 恒等式；采纳“抽象 $\overline{\mathbb Q}(z)$-同构”限定及侧向重求和/外星导数精确表述。 |
| **26D-4 Morita $\Gamma_5'(1)$ 与 CRT** | 本地 [check26.py](check26.py) | 纠偏后通过 | 确认 $\gamma_5\equiv20\pmod{25},v_5(\gamma_5)=1$；纠偏 `26D-4` §3 算例 $A=65\equiv15\not\equiv20\pmod{25}$，补出精确模 25 解 $A=30095$。 |

**第 27 轮战略建议。** 本轮通过定理 26A.1 将两大看似独立的障碍彻底合一：**Fischler–Rivoal 猜想 2（Э-函数商封闭性）在 Borel 变换下就是第 20–25 轮的逆向提升（缺失引理 X）**，且单值留数非零的尾项（包括 Euler 尾项 $f(w)$）对一切 $E$-函数永不产生混合商。与此同时，四组干净室探索表明，凡依赖单一固定方程、差分域、局部复苏或纯 $p$-进有限同余（不含跨地方比较）的路线均已系统性封死。第 27 轮建议：
1. **将 26B（Stirling 阶乘塔 + 纯单项式 Shidlovskii 行列式 + 有效 BCY 常数）提炼为独立可发表短文草稿**，重点检验任意 $m,n$ 下 Padé 正规性 $C_{m,n}\ne0$（完全消除通用 $n_0$ 依赖）并探索其与多对数 $p$-进值 $V_{p,k}$ 线性无关测度的最优指数；
2. **正面刻画“零 Laplace 扭曲单值周期”子空间**（定理 26A.1 的正向遗留问题）：在所有 Borel $G$-函数 $B(t)$ 中，哪些满足一切闭路 $\oint_\gamma e^{-u}B(u)\,du=0$ 且 $\mathcal S_\infty(B)=0$？这直接对应寻找真正允许非平凡混合除法（满足 Fischler–Rivoal 猜想 2/3）的受限 $G$-函数类；
3. **转向尚未触及的全局算术几何 / 高度框架的干净室探索**（如指数周期的 Bost–Charles 算术斜率理论、Fresán–Jossen 指数混合 Hodge 结构的实端/Betti 周期比较，或线性无关测度与多个欧拉–Stieltjes 常数 $\gamma_k$ 的联立 Diophantine 约束，而非孤立单方程）。
