> 中文 | [English](en/stokes17.md)

# 17D　Euler 指数动机的不规则奇点障碍、\(\gamma\) 与 \(\delta\) 的超越性及算术 Gevrey 边界

为衔接主线二（算术几何与不规则奇点比较），本篇首先给出 Rivoal（2012）关于 \(\gamma\) 与 Euler–Gompertz 常数 \(\delta=eE_1(1)\) 至少其一超越的完全自包含核验，再在 [05C](orbit05.md) 与 [14G](layers14.md) 的基础上精确定位算术 Gevrey 级数与指数动机路线所缺的核心比较引理。

## 1　\(\gamma\) 与 \(\delta\) 至少其一超越的自包含核验

沿用 [05C 第七节](orbit05.md) 记号：
$$
\operatorname{Ein}(z)=\sum_{k=1}^\infty\frac{(-1)^{k-1}z^k}{k\cdot k!},\qquad
E_1(x)=\int_x^\infty\frac{e^{-t}}t\,dt\quad(x>0),\qquad
\delta=eE_1(1).
$$
对所有 \(x>0\) 恒有 \(\operatorname{Ein}(x)=\gamma+\log x+E_1(x)\)，特别在 \(x=1\) 处得
$$
\operatorname{Ein}(1)=\gamma+E_1(1)=\gamma+\delta e^{-1}.
$$

**命题（Rivoal 2012 定理 1 核验）。** \(\gamma\) 与 \(\delta=eE_1(1)\) 中至少有一个是超越数。

**证明。** 三个函数 \(y_1(z)=1\)、\(y_2(z)=e^{-z}\)、\(y_3(z)=\operatorname{Ein}(z)\) 均为 \(E\)-函数（\(y_3\) 的第 \(k\) 项系数分母被 \(k!\cdot\operatorname{lcm}(1,\ldots,k)\) 整除），且满足一阶有理系数微分方程组
$$
\frac{d}{dz}\begin{pmatrix}1\\ e^{-z}\\ \operatorname{Ein}(z)\end{pmatrix}
=\begin{pmatrix}0&0&0\\0&-1&0\\1/z&-1/z&0\end{pmatrix}
\begin{pmatrix}1\\ e^{-z}\\ \operatorname{Ein}(z)\end{pmatrix}.
$$
下证 \(1,e^{-z},\operatorname{Ein}(z)\) 在 \(\mathbb C(z)\) 上**线性无关**（无需计算完整微分 Galois 群或代数无关性）：设 \(A(z)+B(z)e^{-z}+C(z)\operatorname{Ein}(z)=0\)（\(A,B,C\in\mathbb C(z)\)）。沿正实轴 \(x\to+\infty\)，利用 \(E_1(x)=O(e^{-x}/x)\) 得
$$
A(x)+C(x)(\gamma+\log x)+O(x^{O(1)}e^{-x})=0 .
$$
若 \(C\not\equiv0\)，则 \(\log x\) 项不能被有理函数 \(A(x)\) 抵消，矛盾；故 \(C\equiv0\)。继而 \(A(x)+B(x)e^{-x}=0\) 由 \(e^{-x}\) 非有理函数迫使 \(A\equiv B\equiv0\)。

点 \(z=1\) 是上述微分方程组的非零常点。由 Siegel–Shidlovskii 定理（或其线性无关特例，Shidlovskii 1959 / Beukers 2006），数值 \(1,e^{-1},\operatorname{Ein}(1)\) 在 \(\overline{\mathbb Q}\) 上线性无关。若 \(\gamma\) 与 \(\delta\) 同时为代数数，则 \(\operatorname{Ein}(1)-\delta e^{-1}-\gamma\cdot1=0\) 给出非平凡 \(\overline{\mathbb Q}\)-线性关系，矛盾。

**逻辑边界：** 由此推得若 \(\gamma\in\overline{\mathbb Q}\)，则 \(E_1(1)\) 与 \(\delta\) 必均超越；但单独证明 \(\delta\) 超越并不推出 \(\gamma\) 无理。

## 2　算术 Gevrey 级数与不规则奇点的精确障碍

[05C 第六节](orbit05.md) 已给出保留快速衰减边界条件的最小模型：\(u_r'-u_r=\log x+r\)（\(u_r(0^+)=0\)），其唯一解为
$$
u_r(x)=(r-\gamma)e^x-\log x-r-e^xE_1(x).
$$
为什么不能套用 Siegel–Shidlovskii 或 André 的 \(E\)-算子/\(G\)-函数理论直接排除有理数 \(r=\gamma\)？根本障碍有三层：

1. **发散级数的 Gevrey 阶次：** 在不规则奇点 \(z=\infty\)（记 \(w=1/z\)）处，
$$
e^zE_1(z)\sim\sum_{n=0}^\infty(-1)^n n!\,w^{n+1}
$$
是**算术 Gevrey 1 阶发散级数**（并非收敛半径为正的 \(G\)-函数，也不是在有限点展开的 \(E\)-函数）。其实端数值只能通过特定扇区上的 Borel–Laplace 求和定义。
2. **\(p\) 进收敛与实端 Borel 求和之间缺少现有规范比较：** 尽管 \(n!\) 在 \(p\) 进意义下趋零使上述形式级数在圆盘 \(|w|_p<1\) 上收敛，但在现有文献与理论框架中，该 \(p\) 进和与实端 Borel–Laplace 和之间尚无已建立的规范 Frobenius 比较同构，也尚未构造出同时以实端 \(\gamma\) 和 Morita 的 \(\Gamma_p'(0)\) 为坐标且兼容 Frobenius 作用的算术比较对象。
3. **仅凭 Stokes 乘子不足以固定 \(\gamma\)：** 在上述最小模型中，绕原点解析延拓使 \(\log x\mapsto\log x+2\pi i\)、\(E_1(x)\mapsto E_1(x)-2\pi i\)，从而跳跃 \(u_r\mapsto u_r+2\pi i(e^x-1)\) 与常数 \(r\) 无关；换言之，扇区解之间的纯跳跃数据并不固定含 \(\gamma\) 的常数归一化项。

因此，算术微分/动机路线缺少的**不是**某个可由现有 \(E\)-算子理论顺手补齐的技术引理，而是针对不规则指数动机的**周期关系提升定理**：

> **缺口定位（关系提升与指数周期猜想）。** 对 Fresán–Jossen 构造的非分裂 Euler 指数动机 \(E_\gamma\)，只要能建立“其数值周期矩阵之间的任意 \(\overline{\mathbb Q}\)-线性关系均提升为动机/de Rham 层面的结构关系”（这正是指数周期猜想在 \(E_\gamma\) 上的特例），则若 \(\gamma=r\in\overline{\mathbb Q}\)，提升 \(\gamma-r=0\) 即给出非分裂扩张 \(E_\gamma\) 的分裂截面，导出矛盾并证出 \(\gamma\) 超越。

须明确指出：上述推理实际只依赖**关系提升加非分裂性**；如何构造一个兼容 Stokes 滤链的 \(p\) 进 Frobenius 比较实现并由它推出关系提升，本身仍是完全未解决的纲领性问题，而不是已可检验的现成引理。故在当前工具下，仅靠非分裂性、局部 \(p\) 进展开相似性或 Stokes 跳跃均无法推出 \(\gamma\) 无理。
