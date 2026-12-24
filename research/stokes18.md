> 中文 | [English](en/stokes18.md)

# 18C　不规则欧拉微分模的精确 Stokes–中心连接矩阵与 \(1/2\) 有理对照的结构性排除边界

本文集中处理本轮高优先级的两个问题：（一）对三个不规则欧拉微分系统完整计算正规单值、Stokes 矩阵与中心连接矩阵，用**精确矩阵中心化子定理**解释为何纯 Stokes 数据对 \(\gamma\) 完全盲视而中心连接矩阵携带 \(\gamma\)；（二）在几何、解析与 Dwork 对称幂框架下，严格解剖排除 \(1/2\) 有理对照的三类判据，厘清哪一部分真正不读取 \(\gamma\) 数值、哪一部分此前表述有误，以及为何它们尚不能排除全部有理数或代数数。全部符号与区间认证见 [tensor18.py](tensor18.py) 与 [tensor18.txt](tensor18.txt)。

## 1　三维 \(E\)-函数系统 \((1,e^{-z},\operatorname{Ein}(z))\) 的精确单值–Stokes–连接恒等式

考虑 [17D](stokes17.md) 中的三维一阶有理微分方程组
$$
Y'(z)=A(z)Y(z),\qquad
A(z)=\begin{pmatrix}0&0&0\\0&-1&0\\1/z&-1/z&0\end{pmatrix}.
$$
方程组在 \(\mathbb P^1_{\mathbb C}\) 上仅有两个奇点：\(z=0\) 为正则奇点（幂零留数矩阵秩为 \(1\)），\(z=\infty\) 为斜率 \(1\) 的不规则奇点。直接求导验证下列三个零端基解 \(v_1,v_2,v_3\) 与无穷远替代解 \(w_2\) 均满足方程组：
$$
v_1(z)=\begin{pmatrix}0\\0\\1\end{pmatrix},\qquad
v_2(z)=\begin{pmatrix}1\\e^{-z}\\\operatorname{Ein}(z)\end{pmatrix},\qquad
v_3(z)=\begin{pmatrix}1\\0\\\log z\end{pmatrix},\qquad
w_2(z)=\begin{pmatrix}0\\e^{-z}\\E_1(z)\end{pmatrix},
$$
其中 \(E_1(z)=e^{-z}W(z)=\int_z^\infty\frac{e^{-t}}t\,dt\) 在正实轴 \(z>0\) 上定义，且恒有 \(\operatorname{Ein}(z)=\gamma+\log z+E_1(z)\)。取：
* **零端规范基本解阵** \(\Phi_0(z)=[v_1,v_2,v_3]\)（注意 \(v_1,v_2\) 均为**整函数**！平台 E 组误称 \(\operatorname{Ein}(z)\) 与 \(e^z\operatorname{Ein}(z)\) 在 \(z=0\) 处有非平凡单值，详见 [18E](audit18.md)）；
* **无穷远扇区基本解阵** \(\Phi_\infty(z)=[v_1,w_2,v_3]\)（对应形式解 \(w_2\sim(0,e^{-z},e^{-z}\sum_{k\ge 0}(-1)^k k!z^{-k-1})^T\)）。

**定理 18C.1（精确矩阵恒等式与 Stokes 数据的 \(\gamma\)-平移盲视性）。** 沿正实轴 \(\arg z=0\) 连接 \(\Phi_0\) 与 \(\Phi_\infty\)，则：
1. **\(z=0\) 处单值矩阵、\(z=\infty\) 处形式单值矩阵、奇异方向 \(\arg z=\pi\) 处的 Stokes 矩阵以及中心连接矩阵分别为：**
   $$
   M_0=\widehat M_\infty=\begin{pmatrix}1&0&2\pi i\\0&1&0\\0&0&1\end{pmatrix},\qquad
   \operatorname{St}_\pi=\begin{pmatrix}1&-2\pi i&0\\0&1&0\\0&0&1\end{pmatrix},\qquad
   C_{0\to\infty}(\gamma)=\begin{pmatrix}1&\gamma&0\\0&1&0\\0&1&1\end{pmatrix},
   $$
   满足 \(\Phi_0(z)=\Phi_\infty(z)\,C_{0\to\infty}(\gamma)\)（在 \(\arg z=0\) 上）；在 \(z\) 平面沿逆时针环路定向（若改取无穷远局部坐标 \(w=1/z\) 的正向环路，则须将 \(\widehat M_\infty\) 取逆，而不改变 \(\gamma\)-消去机制）下，满足拓扑相容恒等式
   $$
   \boxed{\widehat M_\infty\,\operatorname{St}_\pi=C_{0\to\infty}(\gamma)\,M_0\,C_{0\to\infty}(\gamma)^{-1}.}
   $$
2. **中心化子不变性（\(\gamma\)-盲视定理）：** 对任意复平移 \(\delta\in\mathbb C\)，令 \(U(\delta):=I+\delta E_{12}=\bigl(\begin{smallmatrix}1&\delta&0\\0&1&0\\0&0&1\end{smallmatrix}\bigr)\)。则 \(U(\delta)\) 位于 \(M_0\) 的**中心化子**中（\(U(\delta)M_0=M_0 U(\delta)\)），故将中心连接矩阵替换为 \(C_{0\to\infty}(\gamma+\delta)=U(\delta)C_{0\to\infty}(\gamma)\) 时，\(M_0\)、\(\widehat M_\infty\) 与 \(\operatorname{St}_\pi\) **全部严格不变**。

**证明。**
（1）绕原点逆时针一周（\(\log z\mapsto\log z+2\pi i\)）时，整函数 \(v_1,v_2\) 保持不变，而 \(v_3\mapsto v_3+2\pi i v_1\)，故得 \(M_0\)；形式解 \(w_2^{\mathrm{formal}}\) 不含对数，故 \(\widehat M_\infty=M_0\)。在 \(z=-s\pm i0\)（\(s>0\)）处，由 \(\log(-s\pm i0)=\log s\pm i\pi\) 得 \(E_1(-s+i0)-E_1(-s-i0)=-2\pi i\)，即 \(w_2^+-w_2^-=-2\pi i\,v_1\)，得 \(\Phi_\infty^+=\Phi_\infty^-\operatorname{St}_\pi\)。再由 \(v_2=\gamma v_1+w_2+v_3\) 直接读出 \(C_{0\to\infty}(\gamma)\)。直接矩阵乘法给出
$$
C_{0\to\infty}(\gamma)\,M_0\,C_{0\to\infty}(\gamma)^{-1}
=\begin{pmatrix}1&-2\pi i&2\pi i\\0&1&0\\0&0&1\end{pmatrix}
=\widehat M_\infty\,\operatorname{St}_\pi,
$$
其中 \((1,2)\) 位置的 \(\gamma\cdot 1+2\pi i(-1)-\gamma\cdot 1=-2\pi i\) 对**任意自由变量 \(\gamma\)** 精确消去。
（2）因 \(E_{12}E_{13}=E_{13}E_{12}=0\)，故 \(U(\delta)M_0=M_0 U(\delta)\)，直接推出共轭不变性。\(\square\)

## 2　\(W\)-系统、最小模型 \(u_r\) 与微分 Galois 群分类

将同一分析并列推广至 [06B](stokes06.md) 与 [05C](orbit05.md) 的另外两个欧拉系统：

| 微分系统 | 零端单值 \(M_0\) | 无穷远 Stokes（\(\arg z=\pi\)） | 中心连接与 \(z=1\) 求值 | 微分 Galois 群（\(0\) 处 / \(\infty\) 处 / 全局） |
|---|---|---|---|---|
| \(W'-W=-1/z\) 的解空间（Picard–Vessiot 域 \(\mathbb C(z)(e^z,W)\)） | \(W\mapsto W-2\pi i e^z\)（\(F=e^z\operatorname{Ein}\) 整函数无单值） | \(W^+-W^-=-2\pi i e^z\)（对应形式级数 \(S\)） | \(W=F-e^z(\gamma+\log z)\)；\(W(1)=\delta\) | \(\mathbb G_a\) / \(\mathbb G_a\rtimes\mathbb G_m\) / \(\mathbb G_a\rtimes\mathbb G_m\)（维数 \(2\)） |
| 最小模型 \(u_r'-u_r=\log z+r\) 四维齐次化（域 \(\mathbb C(z)(\log z,e^z,W)\)） | \(L\mapsto L+2\pi i\)，\(u_r\mapsto u_r+2\pi i(e^z-1)\)（与 \(r\) 无关） | \(W^+-W^-=-2\pi i e^z\)；\(u_r^+-u_r^-=2\pi i(e^z-1)\)（与 \(r\) 无关） | \(u_r=(r-\gamma)e^z-L-r-W\)；含指数连接系数 \(r-\gamma\) | \(\mathbb G_a\) / \(\mathbb G_a^2\rtimes\mathbb G_m\) / \(\mathbb G_a^2\rtimes\mathbb G_m\)（维数 \(3\)） |
| \(E\)-函数系统 \((1,e^{-z},\operatorname{Ein}(z))\)（域 \(\mathbb C(z)(\log z,e^{-z},\operatorname{Ein})\)） | \(M_0=I+2\pi i E_{13}\)（\(v_2\) 整函数无单值） | \(\operatorname{St}_\pi=I-2\pi i E_{12}\) | \(C_{0\to\infty}(\gamma)=I+\gamma E_{12}+E_{32}\)；\(v_2(1)=(1,e^{-1},\gamma+\delta e^{-1})^T\) | \(\mathbb G_a\) / \(\mathbb G_a^2\rtimes\mathbb G_m\) / \(\mathbb G_a^2\rtimes\mathbb G_m\)（维数 \(3\)） |

（注：纯 \(W\)-系统的 Picard–Vessiot 域为 \(\mathbb C(z)(e^z,W)\)，不含 \(\log z\)，故其全局微分 Galois 群维数至多为 \(2\)，即 \(\mathbb G_a\rtimes\mathbb G_m\)；只有扩充至含 \(\log z\) 的 \(u_r\) 或 \(E\)-函数系统时全局群才升至三维 \(\mathbb G_a^2\rtimes\mathbb G_m\)，见 [18E](audit18.md)。）

**算术结论：** 在上述三个规范化微分系统中，Stokes 乘子只记录 Borel 核 \(1/(1+t)\) 在极点 \(t=-1\) 的留数（纯 \(2\pi i\mathbb Q\)），并因定理 18C.1(2) 的中心化子机制对 \(\gamma\) 完全盲视；因此**仅靠这些系统的纯 Stokes 矩阵数据不能推出 \(\gamma\) 无理或超越**。真正承载 \(\gamma\) 的是连接正则奇点 \(z=0\) 与不规则奇点 \(z=\infty\) 的**中心连接矩阵 \(C_{0\to\infty}(\gamma)\)**。

## 3　排除 \(1/2\) 有理对照的三类判据及其严格逻辑边界

第十二至十六轮证明，所有有限阶 \(p\) 进对数导数同余（即使同时达到最小分母）都允许一阶目标为 \(1/2\) 的平移对照 \(G_{1/2}(s)=e^{(1/2-\gamma)s}\Gamma(1+s)\)。下面对三类候选几何/解析排除判据做严格体检：

### 判据一：快速衰减边界条件（有效解析刻画，但不能自动外推至一般有理数）
在 [05C 第六节](orbit05.md) 的零端规范化模型 \(u_r'-u_r=\log x+r\)（\(u_r(0^+)=0\)）中，唯一解为
$$
u_r(x)=(r-\gamma)e^x-\log x-r-e^xE_1(x),\qquad 0<e^xE_1(x)<\frac1x.
$$
因此 \(u_r(x)=O(\log x)\iff r=\gamma\)。该增长判据**定义本身不读取 \(\gamma\) 的数值**，能从结构上把唯一真参数与其他一切实数分离。对具体候选 \(r=1/2\)，[tensor18.py](tensor18.py) 用 Arb 严格认证
$$
\gamma-\frac12\in[0.0772156649015\pm 3.29\times 10^{-14}]>0.07721566,
$$
并核对 \(u_{1/2}(x)\) 在 \(x=1,2,5\) 的幂级数与渐近式一致至 35 位，确认 \(u_{1/2}(x)\sim(1/2-\gamma)e^x\) 指数爆炸。**边界：** 证明“对一切 \(r\in\mathbb Q\) 皆有指数增长”在逻辑上与“\(\gamma\notin\mathbb Q\)”完全等价，并未降低难度。

### 判据二：\(e^{\delta s}\Gamma(1+s)\) 的“Borel 极点平移”谬误修正与 Stirling 指数型刻画
**明确更正：** 此前研究设想中曾提及“乘以 \(e^{\delta s}\) 将 Borel 奇点平移出整数格”。平台 F 组正确指出这一表述**不成立**：\(e^{\delta s}\) 为无零点整函数，\(e^{\delta s}\Gamma(1+s)\) 在 \(s\) 平面的极点仍在 \(s=-1,-2,\ldots\)；其 Stirling 渐近余项 \(\int_0^\infty(\frac1{e^t-1}-\frac1t+\frac12)\frac{e^{-st}}t\,dt\) 的 Borel 极点仍在 \(2\pi i\mathbb Z\setminus\{0\}\)；不规则核 \(W(x)\) 的 Borel 极点也仍在 \(t=-1\)，全部不动。

\(e^{\delta s}\) 真正改变的全局解析不变量是 **Stirling 指数型**（即 Mellin 测度 \(e^{-t}dt\) 的尺度因子 \(t\mapsto e^{-\delta}t\)）：
$$
\lim_{s\to+\infty}\frac{\log\bigl(e^{\delta s}\Gamma(1+s)\bigr)-s\log s}{s}=-1+\delta.
$$
仅当 \(\delta=0\)（即在该单参数平移族中不作平移）时指数型取经典值 \(-1\)（等价于 \(\int_0^\infty e^{-t}t^s\,dt\) 的指数衰减率恰为 \(1\)）。同样，这一规范化判据可从解析上排除 \(G_{1/2}(s)\)（\(\delta=1/2-\gamma\ne 0\)），却不提供关于真值 \(\gamma\) 算术性质的信息。

### 判据三：Dwork Frobenius \(p\) 进满秩判据（纯结构性、完全不读取 \(\gamma\)，但仍是条件性的）
由 [18A](tensor18.md) 注记，对 \(P(X)=2X-1\)，在**每一个奇素数 \(p\ge 3\)** 处均有 \(P(c_p)=2c_p-1\equiv -1\pmod p\in\mathbb Z_p^\times\)，在 \(p=2\) 处亦有 \(P(c_2)\equiv 1\pmod 2\)，从而 \(\mathcal O_1(\widetilde{2X-1};F_p)\) 在**全部素数 \(p\ge 2\)** 上无例外满秩。这一检验**完全不读取 \(\gamma\) 的实数值**，纯属 \(p\) 进结构性质。**边界：** 正如 [18B 定理 18B.2](gevrey18.md) 用单一纯整数序列对 \(r=1/2\) 构造的反例所示，在缺少把实端 \(F_{\infty,p}\) 与 \(p\) 进 \(F_p\) 绑定为同一全局对象的跨地方比较定理之前，\(p\) 进满秩本身不能自动排除实端取 \(r=1/2\)，更不能排除一般有理数或代数数。
