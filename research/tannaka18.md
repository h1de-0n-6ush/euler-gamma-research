> 中文 | [English](en/tannaka18.md)

# 18D　欧拉指数动机 Galois 群、周期挠子泛性与 \((1,e^{-z},\operatorname{Ein}(z))\) 的显式线性型及联立测度

本文整合本轮的**超越性战略转向**（由 [18A](tensor18.md) 的对称幂轨道转向 Fresán–Jossen 指数动机框架）以及围绕 \(\operatorname{Ein}(1)=\gamma+\delta e^{-1}\) 的**显式 Hermite–Padé 逼近与有效联立测度**，严格厘清几何方法指向超越性的结构原因、现有 \(E\)-函数有效测度对 \((\gamma,\delta)\) 究竟能无条件推出什么，以及分离 \(\gamma\) 与 \(\delta\) 的确切障碍。全部数值与符号核验见 [tensor18.py](tensor18.py) 与 [tensor18.txt](tensor18.txt)。

## 1　欧拉指数动机 \(E_\gamma\) 的 Tannakian 群与周期挠子泛性

在 Fresán–Jossen 指数动机范畴 \(\mathbf{M}^{\exp}(\mathbb Q)\) 中，欧拉指数动机 \(E_\gamma\) 处于非分裂短正合列
$$
0\longrightarrow\mathbb Q(0)\longrightarrow E_\gamma\longrightarrow\mathbb Q(-1)\longrightarrow 0,
$$
其 Betti–de Rham 周期矩阵为 \(C=\bigl(\begin{smallmatrix}1&\gamma\\0&2\pi i\end{smallmatrix}\bigr)\)。记 \(\mathcal G:=\mathcal G^{\exp}(\langle E_\gamma,\mathbb Q(1)\rangle)\) 为其生成的 Tannakian 指数动机 Galois 群。

**命题 18D.1（Tannakian 群结构与张量表示）。**
1. 在与上述扩张相容的 de Rham 基 \((e_0,e_1)\) 下，\(\mathcal G\) 是二维半直积群
   $$
   \mathcal G=\mathbb G_m\ltimes\mathbb G_a,\qquad
   \rho_{E_\gamma}(t,u)=\begin{pmatrix}1&u\\0&t\end{pmatrix}\qquad(t\in\mathbb G_m,\ u\in\mathbb G_a),
   $$
   群律为 \((t,u)(s,v)=(ts,\,v+us)\)（由 \(\rho_{E_\gamma}(t,u)\rho_{E_\gamma}(s,v)=\bigl(\begin{smallmatrix}1&v+us\\0&ts\end{smallmatrix}\bigr)\) 直接验证）。原因：其在 \(\mathbb Q(-1)\) 上的商为整个 \(\mathbb G_m\)，若幂单根 \(\mathbb G_a\) 退化为零则群约化，扩张必分裂，与非分裂性矛盾。
2. 对偶表示 \(\rho_{E_\gamma^\vee}(t,u)=\rho_{E_\gamma}(t,u)^{-T}=\bigl(\begin{smallmatrix}1&0\\-u/t&t^{-1}\end{smallmatrix}\bigr)\) 在对偶基 \((f_0,f_1)\) 上的列作用为 \(f_0\mapsto f_0-\frac ut f_1\)、\(f_1\mapsto t^{-1}f_1\)，由此诱导的 \(d\) 次对称幂表示为
   $$
   \operatorname{Sym}^d(\rho_{E_\gamma^\vee})(f_0^{d-j}f_1^j)=t^{-j}f_1^j\left(f_0-\frac ut f_1\right)^{d-j}\qquad(0\le j\le d),
   $$
   而在 \(E_\gamma^{\otimes m}\) 上对 \(e_I=\bigotimes_{i=1}^m e_{I_i}\)（\(I\in\{0,1\}^m\)）有 \(e_I\mapsto\sum_{J\subseteq I}u^{|I|-|J|}t^{|J|}e_J\)。

**命题 18D.2（周期挠子泛性等价）。** 记周期挠子 \(\mathcal P:=\underline{\operatorname{Isom}}^\otimes(\omega_{\mathrm{dR}},\omega_{\mathrm B})\simeq\bigl\{\bigl(\begin{smallmatrix}1&X\\0&Y\end{smallmatrix}\bigr):Y\ne 0\bigr\}\simeq\mathbb A^1_{\mathbb Q}\times\mathbb G_{m,\mathbb Q}\)。则以下等价无条件成立：
1. \(\gamma\) 超越 \(\iff\) \(C\) 在 \(\mathbb A^1_{\mathbb Q}\) 上的投影 \(X(C)=\gamma\) 为泛点 \(\iff\) 对任意次数 \(d\ge 1\)，不存在非零 \(\widetilde P\in\operatorname{Sym}^d(H_{\mathrm{dR}}^\vee)\) 在第一 Betti 向量对应的周期向量 \((1,\gamma)\) 上的求值为零。
2. \(\gamma\) 与 \(\pi\) 在 \(\mathbb Q\) 上代数独立 \(\iff\) \(C\) 是二维挠子 \(\mathcal P\) 的泛点（即 Zariski 闭包维数为 \(2\)）。

**为何几何方法更适合超越性而非孤立无理性：** \(d=1\) 仅检验线性关系 \(\gamma-r=0\)，无法捕捉高次关系；而 Tannakian 框架通过**全部张量幂与对称幂 \(\operatorname{Sym}^d\)** 整体刻画周期点 \(C\) 的代数关系理想及其 Zariski 闭包维数。然而，普通动机的 Grothendieck/André/Bost–Charles 周期定理**不能直接套用于 \(E_\gamma\)**，因为 \(E_\gamma\) 含不规则奇点与快速衰减链。非分裂性只固定 \(\dim\mathcal G=2\)，不能自动推出数值点 \(C\) 为泛点；这正是指数周期猜想（数值周期代数关系提升为动机张量关系）在 \(E_\gamma\) 上的核心开放缺口。

## 2　\((1,e^{-z},\operatorname{Ein}(z))\) 的显式 Legendre 积分线性型与 Type-I Hermite–Padé

围绕 [17D](stokes17.md) 的恒等式 \(\operatorname{Ein}(1)=\gamma+\delta e^{-1}\)，我们构造并核验两类显式线性型。

### 2.1　显式移位 Legendre 积分线性型（正号且超指数衰减）

取移位 Legendre 多项式 \(P_n^*(u):=\frac{1}{n!}\frac{d^n}{du^n}\bigl(u^n(1-u)^n\bigr)\in\mathbb Z[u]\)（满足 \(P_n^*(0)=1\)），令 \(Q_n(u):=\frac{P_n^*(u)-1}{u}\in\mathbb Z[u]\)（次数 \(n-1\)）及 \(L_n:=\operatorname{lcm}(1,2,\ldots,n)\)。考虑
$$
I_n(z):=\int_0^1 P_n^*(u)\frac{1-e^{-zu}}{u}\,du.
$$

**定理 18D.3（显式正号线性型及其精确渐近式）。** 对一切 \(n\ge 1\)：
1. **整系数分解：** 令 \(B_n:=\sum_{j=0}^{n-1}Q_n^{(j)}(1)\in\mathbb Z\)、\(A_n:=\int_0^1 Q_n(u)\,du-\sum_{j=0}^{n-1}Q_n^{(j)}(0)\in\frac{1}{L_n}\mathbb Z\)，记 \(\widetilde A_n=L_n A_n,\widetilde B_n=L_n B_n\in\mathbb Z\)，则
   $$
   \boxed{L_n I_n(1)=L_n\operatorname{Ein}(1)+\widetilde A_n+\widetilde B_n e^{-1}\in\mathbb Z\cdot\operatorname{Ein}(1)+\mathbb Z+\mathbb Z\cdot e^{-1}.}
   $$
2. **严格正性与精确超指数衰减：**
   $$
   I_n(1)=\frac{1}{n!}\int_0^1\int_0^1 u^n(1-u)^n t^n e^{-ut}\,du\,dt>0,
   \qquad
   I_n(1)\sim\frac{\sqrt\pi\,e^{-1/2}}{2\,n^{3/2}\,4^n\,n!}\quad(n\to\infty).
   $$
   从而清分母后仍有 \(L_n I_n(1)=\exp\bigl(-n\log n+(2-\log 4+o(1))n\bigr)\to 0\)。

**证明。** 将 \(P_n^*(u)=1+uQ_n(u)\) 代入 \(I_n(1)\)，得 \(I_n(1)=\operatorname{Ein}(1)+\int_0^1 Q_n(u)(1-e^{-u})\,du\)；对 \(\int_0^1 Q_n(u)e^{-u}\,du\) 分部积分 \(n\) 次即得（1），且 \(\int_0^1 Q_n(u)\,du\) 的分母整除 \(L_n\)。对（2），因 \(u^n(1-u)^n\) 在 \(u=0,1\) 两端均至少 \(n\) 阶零点，分部积分 \(n\) 次并代入 \(\frac{d^n}{du^n}\frac{1-e^{-u}}u=(-1)^n\int_0^1 t^n e^{-ut}\,dt\) 即得严格正的二重积分表示。主项由 \(\int_0^1 u^n(1-u)^n\,du=\frac{(n!)^2}{(2n+1)!}\sim\frac{\sqrt\pi}{2\sqrt n\,4^n}\) 与 \(t^n e^{-t/2}\) 在 \(t=1\) 处的 Laplace 估计 \(\int_0^1 t^n e^{-t/2}\,dt\sim e^{-1/2}/n\) 给出。\(\square\)

**尺度局限：** 上述 \(I_n(z)=O(z^{n+1})\) 中 \(\operatorname{Ein}(z)\) 的系数仅是常数 \(1\)，而系数高度 \(H_n=\max(L_n,|\widetilde A_n|,|\widetilde B_n|)=\exp(n\log n+O(n))\)，故 \(\log(L_n I_n(1))/\log H_n\to -1\)，不足以单独导出三维线性无关测度（须突破指数 \(-1\)）。注意平台 H 组曾试图以非对称多项式 \(\frac1{n!}\frac{d^n}{dt^n}(t^{n+1}(1-t)^m)\)（\(m<n\)）强行达到指数 \(-2\)，但因 \((1-t)^m\) 在 \(t=1\) 仅 \(m<n\) 阶消失，\(n\) 次分部积分边界项不消失，命题不成立（见 [18E](audit18.md)）。

### 2.2　精确 Type-I Hermite–Padé 线性型

要求三个次数至多 \(n\) 的多项式 \(A_n,B_n,C_n\in\mathbb Z[z]\) 满足最大阶消失
$$
R_n(z)=A_n(z)+B_n(z)e^{-z}+C_n(z)\operatorname{Ein}(z)=O(z^{3n+2}).
$$
[tensor18.py](tensor18.py) 精确求出了 \(n=1,\ldots,7\) 的本原整数解并验证了全部相邻三组 \((n,n+1,n+2)\)（\(n=1,\ldots,5\)）在 \(z=1\) 处构成的 \(3\times 3\) 整数行列式均严格非零：

| \(n\) | Legendre 比值 \(I_n(1)/I_n^{\mathrm{asy}}\) | Type-I HP 高度 \(H_n\) | \(|R_n(1)|\) | \(\log|R_n(1)|/\log H_n\) |
|---:|---:|---:|---:|---:|
| 2 | \(0.652693\) | \(4020\) | \(1.14735\times 10^{-5}\) | \(-1.3707\) |
| 4 | \(0.805789\) | \(106850520\) | \(4.47157\times 10^{-11}\) | \(-1.2891\) |
| 6 | — | \(25510805119800\) | \(1.26584\times 10^{-16}\) | \(-1.1858\) |
| 7 | — | \(191223494593560\) | \(1.64709\times 10^{-21}\) | \(-1.4553\) |

（Legendre 比值至 \(n=16\) 收敛至 \(0.949072\to 1\)；而精确 Type-I Hermite–Padé 已将比值严格压到 \(-1\) 以下。）

## 3　由 \((1,e^{-z},\operatorname{Ein}(z))\) 无条件推出的 \((\gamma,\delta)\) 有效联立逼近测度与分离障碍

结合 [17D](stokes17.md) 中已证的 \(1,e^{-z},\operatorname{Ein}(z)\) 在 \(\mathbb Q(z)\) 上的线性无关性与 Shidlovskii（1959）/ Lang（1962）/ Galochkin（1974）/ Nesterenko–Shidlovskii（1996）的有效定量 \(E\)-函数定理，可得：对任意 \(\varepsilon>0\)，存在有效常数 \(c_\varepsilon>0\)，使对一切非零整向量 \((h_0,h_1,h_2)\in\mathbb Z^3\setminus\{0\}\)（\(H=\max|h_j|\)），
$$
\bigl|h_0+h_1 e^{-1}+h_2\operatorname{Ein}(1)\bigr|\ge c_\varepsilon H^{-2-\varepsilon}.
$$

**推论 18D.4（\((\gamma,\delta)\) 的无条件有效联立有理逼近测度）。** 由上述定量 Siegel–Shidlovskii 下界及 \(\operatorname{Ein}(1)=\gamma+\delta e^{-1}\) 立即推出：对任意 \(\varepsilon>0\)，存在有效常数 \(c_\varepsilon'>0\)，使对一切整数 \(p,r\in\mathbb Z\) 与正整数 \(q\ge 1\)，
$$
\boxed{\max\!\left(\left|\gamma-\frac pq\right|,\ \left|\delta-\frac rq\right|\right)\ge\frac{c_\varepsilon'}{q^{3+\varepsilon}}.}
$$
特别地，若 \(\delta\in\mathbb Q\)（或 \(\gamma\in\mathbb Q\)），则另一常数无条件具有有效无理指数上界 \(\mu\le 3\)。（此推论直接纠正了平台 H 组关于“不能推出 \((\gamma,\delta)\) 联立逼近测度”的误判，见 [18E](audit18.md)。）

**证明。** 令 \((h_0,h_1,h_2)=(-p,-r,q)\in\mathbb Z^3\setminus\{0\}\)。若 \(\max(|\gamma-p/q|,|\delta-r/q|)\ge 1\) 则结论显然；否则 \(H=\max(|p|,|r|,q)\le 2q\)，且
$$
c_\varepsilon (2q)^{-2-\varepsilon}\le\bigl|-p-r e^{-1}+q\operatorname{Ein}(1)\bigr|
=q\left|\left(\gamma-\frac pq\right)+e^{-1}\left(\delta-\frac rq\right)\right|
\le(1+e^{-1})q\max\!\left(\left|\gamma-\frac pq\right|,\ \left|\delta-\frac rq\right|\right),
$$
两边除以 \((1+e^{-1})q\) 即得证。\(\square\)

**精确分离障碍：** 推论 18D.4 仅控制**带权组合** \((\gamma-p/q)+e^{-1}(\delta-r/q)\)，并不能给出不含 \(e^{-1}\) 的三元线性无关测度 \(|u_0+u_1\gamma+u_2\delta|\)，也不能单独排除 \(\gamma\in\mathbb Q\)（或 \(\gamma\in\overline{\mathbb Q}\)）同时 \(\delta\) 超越的情形。要打破这一对称性，仍须引入超越当前 \(E\)-函数环的跨地方或指数周期比较定理。
