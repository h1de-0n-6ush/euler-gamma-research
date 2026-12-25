> 中文 | [English](en/rigidity20.md)

# 20C　中心连接矩阵 \(C_{0\to\infty}(\gamma)\) 的规范刚化与跨地方高度比较

本篇对应第二十轮第三主线（20C），承接 [18C](stokes18.md) 与 [19A](connection19.md)，直面本轮核心理论问题：**在不依赖人为基切变的前提下，是否存在一种规范的全局算术不变量（经由 Fresán–Jossen 指数动机、Bost–Charles 算术全纯性、Arakelov 高度、André \(E/G\)-函数或过收敛 \(F\)-等晶），能够排除强制对照组 \(\{\tfrac12,\ \sqrt2,\ 2^{1/3}\}\)？**

**核心结论：本篇没有证明 \(\gamma\) 无理或超越。** 我们取得了三项严格的无条件定理与两项精确的条件桥梁：
1. 在 Fresán–Jossen 指数动机框架中，\(C_{0\to\infty}(\gamma)\) 的非对角项 \(\gamma\) 是规范比较同构的内禀扩张坐标而非人为规范参数，但周期挠子 \(T_\gamma=\operatorname{Isom}^\otimes(\omega_{\mathrm{dR}},\omega_B)\) 本身不排除任何代数点；
2. 构造了一族定义在 \(\mathbb Q(z)\) 上、零点处具规范有理 Frobenius 基且无穷远处具**真非分裂 Stokes 跃迁**的秩-3 不规则微分模，将**全部三个代数对照数 \(\tfrac12,\ \sqrt2,\ 2^{1/3}\)** 实现为精确规范速降中心连接比（特别采用 \(a=\tfrac12,\ \lambda=1,\ \mu=4\) 避开 \(a=1\) 有理分裂陷阱）；
3. 证明固定欧拉连接 \(A_a\) 在无穷远不规则奇点的 Robba 环上满足通用收敛半径 \(R(\rho)=p^{-1/(p-1)}\rho^2\to p^{-1/(p-1)}<1\)，**在一切素数处均不可解且非拟幂幺**，从而按 Dwork 技巧与 Kedlaya \(p\)-进局部单值定理在任何素数处都不容许过收敛 \(F\)-等晶 Frobenius 结构；同时构造全实数族零 Arakelov 次数 Hermitian 解耦模型，并把缺失桥梁收窄为唯一隔离引理 \(BL_*\) 与 Fresán–Jossen 单动机周期猜想。

---

## 1　Fresán–Jossen 规范 \(\mathbb Q\)-结构与周期挠子障壁

对 \(\mathbb Q\) 上光滑簇 \(X\) 与势函数 \(f\in\mathbb Q[X]\)，扭曲 de Rham 上同调 \(H^i_{\mathrm{dR}}(X,f)=\mathbb H^i(X,(\Omega^\bullet_X,d+df))\) 与速降奇异同调 \(H_i^{\mathrm{rd}}(X(\mathbb C),f;\mathbb Q)\) 各自具有典范 \(\mathbb Q\)-向量空间结构；Fresán–Jossen 的 Nori 范畴 \(\mathbf M^{\exp}(\mathbb Q)\) 将二者延拓为张量纤维函子 \(\omega_{\mathrm{dR}},\omega_B:\mathbf M^{\exp}(\mathbb Q)\to\mathrm{Vec}_{\mathbb Q}\)，借由积分 \((\omega,\sigma)\mapsto\int_\sigma e^{-f}\omega\) 给出复系数比较同构。

### 命题 20C.1（规范坐标唯一性与周期挠子障壁）【已证明定理】

对于秩-3 欧拉系统 \(Y'=A_0Y\)（\(A_0=z^{-1}(E_{31}-E_{32})-E_{22}\)），四个解
\[
F=(1,e^{-z},\operatorname{Ein}(z)),\qquad
L=(1,0,\log z),\qquad
R=(0,e^{-z},E_1(z)),\qquad
K=(0,0,1)
\]
由（i）\(F\) 在 \(0\) 处全纯且 \(F_3(0)=0\)、（ii）\(L\) 为归一化对数 Frobenius 解、（iii）\(R\) 在 \(+\infty\) 处速降、（iv）\(K\) 为常解唯一固定，从而经典关系 \(E_1(z)=-\gamma-\log z+\operatorname{Ein}(z)\) 精确等价于 \(F=L+R+\gamma K\)，对应中心连接矩阵 \(C_{0\to\infty}(\gamma)=I+\gamma E_{12}+E_{32}\)。[19A](connection19.md) 中的基切变 \(\Phi_0\mapsto\Phi_0 U(q-\gamma)\) 仅是无归一化解析基的自由度，一旦固定零点与无穷远规范即不再自由。

在动机层，秩-2 欧拉–马歇罗尼指数动机 \(M(\gamma)\) 位于非分裂扩张 \(0\to\mathbb Q(1)\to M(\gamma)\to\mathbb Q\to 0\) 中，其指数动机 Galois 群为 \(G_{M(\gamma)}\simeq\mathbb G_m\ltimes\mathbb G_a\)（区别于秩-3 系统的微分 Picard–Vessiot 群 \(G_{E_\gamma}^{\mathrm{diff}}\simeq\mathbb G_m\ltimes\mathbb G_a^2\)），周期挠子为
\[
T_\gamma=\operatorname{Isom}^\otimes\bigl(\omega_{\mathrm{dR}}|_{\langle M(\gamma)\rangle},\omega_B|_{\langle M(\gamma)\rangle}\bigr)
\simeq\left\{\begin{pmatrix}1&X\\0&Y\end{pmatrix}:Y\ne 0\right\}\simeq\mathbb A^1_X\times\mathbb G_{m,Y},
\]
比较点为 \(p_\gamma=(\gamma,2\pi i)\in T_\gamma(\mathbb C)\)。

* **挠子障壁：** \(T_\gamma\) 作为 \(\mathbb Q\)-概形仅无条件给出上界 \(\operatorname{trdeg}_{\mathbb Q}\mathbb Q(\gamma,2\pi i)\le 2\)；复点 \((\tfrac12,2\pi i),\ (\sqrt2,2\pi i),\ (2^{1/3},2\pi i)\) 同属 \(T_\gamma(\mathbb C)\)，挠子群结构本身不排除任何代数坐标。

---

## 2　\(\mathbb Q(z)\)-定义真非分裂不规则动机对三代数对照数的精确实现

### 定理 20C.2（三代数对照数的规范速降连接比实现）【已证明定理】

对任意正有理数 \(a,\lambda,\mu\in\mathbb Q_{>0}\)（\(\lambda\ne\mu\)），考虑定义在 \(\mathbb P^1\setminus\{0,\infty\}\) 上的 \(\mathbb Q(z)\)-系数秩-3 不规则微分系统
\[
Y'=A_{a;\lambda,\mu}(z)Y,\qquad
A_{a;\lambda,\mu}(z)=\begin{pmatrix}a/z-\lambda&0&0\\0&a/z-\mu&0\\1/z&1/z&0\end{pmatrix}\in M_3(\mathbb Q(z)).
\]
令 \(L_{a,\nu}(z)=\int_0^z t^{a-1}e^{-\nu t}\,dt=z^a\sum_{n\ge 0}\frac{(-\nu)^n z^n}{n!(n+a)}\) 与 \(U_{a,\nu}(z)=\int_z^\infty t^{a-1}e^{-\nu t}\,dt\)。则：

1. **规范有理 Frobenius 基与速降中心连接矩阵：** \(0\) 端归一化 Frobenius 基 \(F_\lambda=(z^a e^{-\lambda z},0,L_{a,\lambda}),\ F_\mu=(0,z^a e^{-\mu z},L_{a,\mu}),\ K=(0,0,1)\) 全部具有有理展开系数；\(\infty\) 端速降解 \(R_\nu\) 满足 \(F_\nu=R_\nu+c_{a,\nu}K\)，其中 \(c_{a,\nu}=\int_0^\infty t^{a-1}e^{-\nu t}\,dt=\Gamma(a)\nu^{-a}\)，给出规范中心连接比
   \[
   \frac{c_{a,\lambda}}{c_{a,\mu}}=\left(\frac{\mu}{\lambda}\right)^a,
   \qquad
   \frac{c_{a,\mu}}{c_{a,\lambda}}=\left(\frac{\lambda}{\mu}\right)^a.
   \]
2. **真非分裂性与非平凡 Stokes 跃迁（完整刻画分裂轨迹 \(a\in\mathbb Z_{>0}\)）：** 秩-2 子块有理分裂等价于不完全伽马积分 \(\int z^{a-1}e^{-\nu z}\,dz\) 初等（或等价于存在规范变量 \(r_\nu\) 满足 \(r_\nu'+(a/z-\nu)r_\nu=-1/z\)），递推 \(c_j=\frac{a-j}{\nu}c_{j-1}\) 有限终止**当且仅当 \(a\in\mathbb Z_{>0}\)**（特别地 \(a=1\) 时给出显式规范有理分裂，无 Stokes 跃迁，对应连接常数 \(\Gamma(a)\nu^{-a}\in\mathbb Q\)）。反之对一切非正整数 \(a\in\mathbb Q_{>0}\setminus\mathbb Z_{>0}\)，两个子块均**真非分裂且在 \(\infty\) 处具有非平凡幂幺 Stokes 矩阵**。
3. **三代数对照数全覆盖实现：**
   - **目标 \(1/2\)：** 取 \(a=\frac12,\ \lambda=1,\ \mu=4\)，得 \(c_{1/2,4}/c_{1/2,1}=4^{-1/2}=\frac12\)（非分裂！）；
   - **目标 \(\sqrt2\)：** 取 \(a=\frac12,\ \lambda=1,\ \mu=2\)，得 \(c_{1/2,1}/c_{1/2,2}=2^{1/2}=\sqrt2\)；
   - **目标 \(2^{1/3}\)：** 取 \(a=\frac13,\ \lambda=1,\ \mu=2\)，得 \(c_{1/3,1}/c_{1/3,2}=2^{1/3}\)。为得完整 \(\mathbb Q\)-Betti 结构，须取诱导秩-6 对象 \(M_{1/3}\oplus M_{2/3}\)（局部指标 \(\{\frac13,\frac13,0\}\oplus\{\frac23,\frac23,0\}\)），对应换元 \(t=u^3\) 后 \((\mathbb A^1_u,\nu u^3)\) 的相对上同调（\(\dim H^1_{\mathrm{dR}}(\mathbb A^1_u,e^{-\nu u^3})=2\)，相对 \(\{0\}\) 秩 3），实特征分量及其比值 \(2^{1/3}\) 保持不变。
   * **有理基缩放注记：** 若对两个独立 Frobenius 解分别做有理缩放 \(F_\lambda\mapsto\alpha F_\lambda,\ F_\mu\mapsto\beta F_\mu\)（\(\alpha,\beta\in\mathbb Q^\times\)），则比值乘以 \(\alpha/\beta\in\mathbb Q^\times\)。因此对 \(\sqrt2\) 与 \(2^{1/3}\)，其非有理陪集 \((\mu/\lambda)^a\mathbb Q^\times\) 完全独立于有理基选取；对 \(1/2\)，陪集本身即 \(\mathbb Q^\times\)，具体数值 \(1/2\) 由首一归一化 \(y_1,y_2=z^a(1+O(z))\)（对应方程底行 \((1/z,1/z,0)\) 与势函数形式 \(d\,du\)）唯一固定。
4. **与 \(E_\gamma\) 的结构对比：** 上述 Kummer 系统在 \(\mu/\lambda\in\mathbb Q_{>0}\) 下因 \(e^{-\mu z}=(e^{-\lambda z})^{\mu/\lambda}\) 其环面部分仍为一维 \(\mathbb G_m\)（而非 \(\mathbb G_m^2\)），故其 Picard–Vessiot 群连通分支同构于 \(\mathbb G_a^2\rtimes\mathbb G_m\)（平移权 \((1,\mu/\lambda)\) 伴随有限 Kummer 分量 \(\boldsymbol\mu_d\)，总维数 3，区别于 Fresán–Jossen 秩-2 动机 \(M(\gamma)\) 的二维群 \(\mathbb G_m\ltimes\mathbb G_a\)）。二者在 \(0\) 端本质不同：\(E_\gamma\) 源于 \(0\) 端零环面权的非分裂幂幺对数扩张，而 Kummer 系统在 \(0\) 端仅有有限单值 \(\boldsymbol\mu_d\)，其代数连接比源于两个非零指数标度 \(\lambda,\mu\) 的几何伸缩 \(t\mapsto(\mu/\lambda)t\)。仅靠“\(\mathbb Q(z)\)-不规则微分模 + 有理 Frobenius + 非平凡 Stokes”无法排除任何代数连接比。

---

## 3　跨地方算术审查：Robba 环非可解障碍、Arakelov 解耦与孤立桥梁引理 \(BL_*\)

### 定理 20C.3（固定欧拉连接的 \(p\)-曲率与 Robba 环过收敛障碍）【已证明定理】

对规范化的连接族 \(A_a=z^{-1}(E_{31}-E_{32})-E_{22}+aE_{32}\)（\(a=r-\gamma\)，故仅当 \(a\in\overline{\mathbb Q}\iff\gamma\in\overline{\mathbb Q}\) 时为代数模型）：

1. **全素数非幂零 \(p\)-曲率与 Bost 失效（专指欧拉连接族 \(A_a=A_0+aE_{32}\)）：** 对有理参数 \(a\in\mathbb Q\) 且好素数 \(p\nmid\operatorname{den}(a)\)，模 \(p\) 归约后 \(D=d/dz-A_a\) 的 \(p\)-曲率为
   \[
   \psi_p(A_a)=\begin{pmatrix}0&0&0\\0&1&0\\z^{-p}&-a+\sum_{k=0}^{p-1}(-1)^k k!\,z^{-k-1}&0\end{pmatrix},
   \]
   其 Jordan 型为 \(J_2(0)\oplus J_1(1)\)，满足 \(\psi_p^3=\psi_p^2\ne 0\)（其中 \(\psi_p^2\) 为非零幂等阵，像为 \(\langle e_2+\psi_{32}e_3\rangle\)、核为 \(\langle e_1,e_3\rangle\)，而 \(\psi_p e_1=z^{-p}e_3\ne 0,\ \psi_p^2 e_1=0\)，全素数非幂零；注：上节 Kummer 族 \(A_{a;\lambda,\mu}\) 的对角块为 \(\operatorname{diag}(\lambda,\mu,0)\bmod p\)，同样在全部好素数处非幂零）。故 Bost 代数叶判据与全局 \(G\)-算子理论对 \(A_a\) 均直接失效；同时 Bost–Charles 算术全纯性（arXiv:2206.14242 定理 8.3.4）亦因 \(F_a(z)=\sum_{n\ge 1}(-1)^{n+1}(a+\frac1n)\frac{z^n}{n!}\) 的阶乘分母破坏 \(\mathbb Z[[T]]\) 整性而不可直接套用。
2. **无穷远 Robba 环非可解性与直算 Frobenius 障碍（精确修正基点表述）：** 考察秩-1 商连接 \(y'=-y\) 在**无穷远不规则奇点 \(w=1/z\) 处的 Robba 环 \(\mathcal R_\infty\)**（收敛于某环域 \(1-\varepsilon<|w|_p<1\) 的 Laurent 级数环）。在局部坐标 \(w=1/z\) 下方程为 \(\frac{dy}{dw}=w^{-2}y\)：
   - **直接秩-1 Frobenius 障碍：** 任何 Frobenius 结构要求存在 \(h\in\mathcal R_\infty^\times\) 满足 \(h'/h=\sigma(f)\sigma'-f\)，即 \(h=\exp(w^{-1}-w^{-p})=\exp(z-z^p)\)（或其任意 \(p^f\) 次幂类似物），但在任意素数 \(p\) 下该级数在每一环域 \(1-\varepsilon<|w|_p<1\) 上均发散；
   - **通用收敛半径与 Kedlaya 定理：** 水平解 \(e^{-1/w}\) 在 \(|w|_p=\rho\in(1-\varepsilon,1)\) 上的精确收敛半径为 \(R(\rho)=p^{-1/(p-1)}\rho^2\to p^{-1/(p-1)}<1\)（\(\rho\to 1^-\)），不满足边界可解性且非拟幂幺，按 Dwork 技巧与 Kedlaya \(p\)-进局部单值定理（*p-adic Differential Equations*, 定理 17.2.1 与 18.1.8）同样得出：**对一切素数 \(p\)，固定连接 \(A_a\) 在 \(\mathbb P^1\setminus\{0,\infty\}\) 上均不容许过收敛 \(F\)-等晶 Frobenius 结构**（亦不容许带 Frobenius 结构的 Berthelot–Caro 算术 \(D\)-模）。
   * **与 Dwork 指数模 \(L_\pi\) 的本质区别：** Dwork 的 \(L_\pi\) 对应的是不同连接 \(y'=-\pi y\)（\(\pi^{p-1}=-p\)），其 Frobenius 交织子 \(\theta_\pi(z)=\exp(\pi(z-z^p))\) 在闭单位圆盘的严格邻域 \(|z|_p<p^{(p-1)/p^2}>1\) 上过收敛（在 \(0\) 端边界环域收敛）；将该代换搬回阿基米德端会彻底改变原微分方程。
3. **André \(E/G\)-理论与 \(p\)-进常数脱耦：** \(F_a\) 为 \(E\)-函数当且仅当 \(a\in\overline{\mathbb Q}\)，其 \(G\)-伴随 \(G_a(z)=\frac{az}{1+z}+\log(1+z)\) 在 \(z=-1\) 处 Fuchsian；Beukers 精炼 Siegel–Shidlovskii 在 \(z=1\) 处仅给出 \(1,e^{-1},F_a(1)\) 的 \(\overline{\mathbb Q}\)-线性无关（在 \(a=0\) 即已知析取“\(\gamma\) 与 \(\delta=eE_1(1)\) 不同时为代数数”）。此外，即便假定抽象 Frobenius 矩阵 \(F_p=U(c_p)\operatorname{diag}(1,p)U(-c_p)=\begin{pmatrix}1&(p-1)c_p\\0&p\end{pmatrix}\)，其迹 \(1+p\)、行列式 \(p\)、特征多项式 \((X-1)(X-p)\) 与 Newton 斜率对 \(c_p\) 全盲，且 Abe 伴随与刚性–de Rham 比较亦不把 \(r\) 等同于 \(c_p\)；Kurepa 左阶乘 \(\xi_p=\sum k!\in\mathbb Z_p\) 与 Morita/Diamond \(p\)-进欧拉常数均与阿基米德 \(\gamma\) 脱耦。

### 定理 20C.4（零 Arakelov 次数解耦模型与精确条件刚性桥梁）【已证明定理 / 条件性定理】

1. **零 Arakelov 次数 Hermitian 解耦【已证明定理】：** 对任意实数 \(r\in\{\gamma,\frac12,\sqrt2,2^{1/3}\}\)，令 \(H_r:=C(r)^{\mathsf T}C(r)\)（正定且 \(\det C(r)=\det H_r=1\)），配以全部有限素数处的标准 \(\mathbb Z_p^3\) 范数与 \(c_p=0\)（\(F_p=\operatorname{diag}(1,p)\)），在固定 \(A_0\) 的基切变下构成完全合法的阿代尔向量丛，其 Arakelov 次数恒为 \(0\)，与 \(r\) 无关。
2. **两条初等全局算术判据【已证明定理】：** 对任意 \(r\in\overline{\mathbb Q}\)：
   - *局域有理判据（Chebotarev）：* 若对几乎所有素数 \(p\) 存在嵌入 \(\iota_p\) 使 \(\iota_p(r)\in\mathbb Q_p\)，则 \(r\in\mathbb Q\)（排除 \(\sqrt2,2^{1/3}\)，允许 \(1/2\)）。
   - *范数障碍：* 若对几乎所有素数 \(p\) 存在嵌入 \(\iota_p\) 使 \(v_p(\iota_p(r))>0\)，则 \(r=0\)（否则取整数 \(D>0\) 使 \(\beta=Dr\) 为代数整数，\(p\nmid D\) 时 \(p\mid N_{\mathbb Q(\beta)/\mathbb Q}(\beta)\)，仅能有有限个素数）。
3. **两条精确隔离的缺失桥梁引理【条件性定理】：**
   - **桥梁 A（Fresán–Jossen 单动机指数周期猜想）：** 若 \(\operatorname{trdeg}_{\mathbb Q}\mathbb Q(\gamma,2\pi i)=2\)（因 Hermite–Lindemann 已给出 \(\operatorname{trdeg}\mathbb Q(2\pi i)=1\)，故该等式直接蕴涵 \(\gamma\notin\overline{\mathbb Q}\)，进而排除 \(1/2,\sqrt2,2^{1/3}\)；其中 \(\gamma\ne 1/2\) 本已由 \(\gamma>1/2\) 无条件排除）。
   - **桥梁 B（规范跨地方扩张引理 \(BL_*\)）：** 完整包含三款显式前提：（a）存在不依赖 \(\gamma\) 数值构造的归一化全局算术扩张类 \(\rho\)，其阿基米德分量为 \(\gamma\)；（b）**关系提升**：若 \(\gamma=\alpha\in\overline{\mathbb Q}\)，则对几乎所有好素数 \(p\) 有 \(c_p=\iota_p(\alpha)\)；（c）**正赋值界**：对几乎所有 \(p\) 有 \(v_p(c_p)>0\)（严格强于仅 \(c_p\in\mathbb Z_p\)，因 \(1/2,\sqrt2,2^{1/3}\) 在几乎所有素数处均 \(p\)-整但 \(v_p=0\)）。由范数障碍立即得 \(\alpha=0\)，与无条件界 \(\gamma>1/2>0\) 矛盾，从而排除 \(\gamma\in\overline{\mathbb Q}\) 及全部代数对照。

---

## 4　强制四目标对照试验 \(\{\gamma,\ 1/2,\ \sqrt2,\ 2^{1/3}\}\)

| 检验判据 | 所属层级 | \(\gamma\) | \(1/2\) | \(\sqrt2\) | \(2^{1/3}\) | 辨别力结论 |
|---|---|---|---|---|---|---|
| \(\psi_p(A_a)\) 非幂零、\(\mathcal R_\infty\) 不可解、Kurepa \(\xi_p\) | 有限地方 | 全素数同构障碍 | 同左 | 同左 | 同左 | 与参数 \(r\) 无关，零辨别力 |
| 存在 \(\mathbb Q(z)\) 不规则模 + 有理 Frobenius + 非分裂 Stokes | 实端分析 + 代数 ODE | \(E_\gamma\) 实现 | \(a=\frac12,\mu=4\) 实现 | \(a=\frac12,\mu=2\) 实现 | \(a=\frac13,\mu=2\) 实现 | **四目标全部通过**，排除该判据本身 |
| 零 Arakelov 次数解耦丛 \(H_r=C(r)^{\mathsf T}C(r)\) 与挠子点 \((r,2\pi i)\) | 解耦阿代尔/挠子 | 允许 | 允许 | 允许 | 允许 | 缺少跨地方耦合，四目标全部通过 |
| 精炼 Siegel–Shidlovskii（\(1,e^{-1},F_a(1)\) 线性无关） | **全局算术** | 仅得 \(\gamma,\delta\) 不同时代数 | 若 \(\gamma\in\overline{\mathbb Q}\) 则 \(\delta\) 超越（相容） | 同左 | 同左 | 无法排除任意三对照数 |
| 条件桥梁：\(c_p=\iota_p(r)\in\mathbb Q_p\)（a.e. \(p\)） | **全局算术（条件）** | 若代数则必有理 | 允许 | **排除** | **排除** | 排除代数无理，仍不排除 \(1/2\) |
| 条件桥梁：\(BL_*\)（含 \(v_p(c_p)>0\)）或 Fresán–Jossen \(\operatorname{trdeg}=2\) | **全局算术（条件）** | **证得 \(\gamma\notin\overline{\mathbb Q}\)** | **排除** | **排除** | **排除** | 唯一真正四目标全分离的缺失桥梁 |

---

## 5　结论状态分类与战略判词

- **【已证明定理】** 命题 20C.1（规范基与周期挠子障壁）、定理 20C.2（三代数对照数的 \(\mathbb Q(z)\) 真非分裂不规则动机实现，含 \(a=\frac12,\mu=4\) 避开 \(a=1\) 分裂陷阱）、定理 20C.3（\(\psi_p^3=\psi_p^2\ne 0\) 全素数非幂零与无穷远 Robba 环 \(\mathcal R_\infty\) 不可解障碍）、定理 20C.4 第 1–2 款（零 Arakelov 次数解耦丛、Chebotarev 局域有理判据与范数障碍）。
- **【条件性定理】** 仅凭单动机 Fresán–Jossen 周期猜想 \(\operatorname{trdeg}_{\mathbb Q}\mathbb Q(\gamma,2\pi i)=2\) 或规范跨地方引理 \(BL_*\)，即排除 \(1/2,\sqrt2,2^{1/3}\) 并证明 \(\gamma\) 超越。
- **【开放问题】** 构造绕开固定连接 \(\mathcal R_\infty\) 非可解障碍的规范全局算术扩张（如经由不规则算术 \(D\)-模/指数动机比较定理），以及证明单动机 Fresán–Jossen 周期猜想或 \(BL_*\)。

在二十轮路线淘汰会议 [20T](triage20.md) 中，单纯局部不变量（\(p\)-曲率、解耦 \(F_p\)、未耦 Arakelov 度量）归入**第一组（已淘汰）**，而**指数动机周期挠子与规范跨地方扩张比较（Fresán–Jossen / 不规则算术比较）**归入**第二组（仍有核心研究价值、缺单一清晰主引理）**。

复算脚本：[bridge20.py](bridge20.py)（42 位精度验证三代数对照非分裂 \(\mathbb Q(z)\)-动机及 \(a=1\) 分裂检验、\(\psi_p^3=\psi_p^2\ne 0\) 符号验证与 \(\det(H_r)=1\) 正定性）。
