> 中文 | [English](en/gamma32.md)

# 第 32 轮　联合 Hermite–Padé 构造与定量算术提升

**本轮未证明欧拉–马歇罗尼常数 $\gamma$ 的无理性或超越性。** 本轮围绕第 31 轮提出的六条主线展开：显式双点联合 Hermite–Padé 构造（`32A`）、有限精度 Stirling 塔关系秩与 Smith 饱和界（`32B`）、多点混合恒等式与 $p$-进收敛不交性（`32C`）、超线性 Padé 阶与无原像重数限制的本原分母下界（`32D`）、Aptekarev 序列的全素数普适基底数位同余律（`32E`）、双路历史隔离探索（`32F`），以及跨平台异构对抗审查与证明闭合（`32R`）。以下所有成果均按五类标准严格分级，不主张未经外部同行评审确认的国际优先权。

## 成果总览与五类分级

| 编号 | 核心结论 | 五类分级 | 内部/外部依赖 |
|---|---|---|---|
| **32A.1** | 平衡双点联合 Padé 的反对称 Lagrange 归约 $Ly=\mathbf 1$、$\det L>0$（$r<\log(9/4)$）与位移行列式闭式 | **已证定理** | 自包含 |
| **32A.2** | 上升阶乘正系数展开与对**全部** $v\ge 1$ 成立的定号正积分 $(-1)^v R_{\infty,n}(1)>0$（全奇数阶差严格非零） | **已证定理** | 32A.1 |
| **32A.3** | 零端全正阶乘衰减 $R_{0,n}(1)=\exp(-v\log v+O_r(v))$、无穷端鞍点渐近与缩放不变相对误差 $\exp(-4\sqrt{n/3}+O_r(\log n))$ | **已证定理** | 32A.1–32A.2 |
| **32A.4** | 无穷端 $(v!)^2$ 局部 $p$-进整除（Gauss 引理）与实端发散障碍 $|D_n(R_{\infty,n}(1)-R_{0,n}(1))|/(v!)^2\to\infty$；$r=19/12$ 变号反例 | **已证定理 / 反例或障碍** | 32A.1–32A.3 |
| **32A 数值** | 平衡 $v=1..12$（$\log\operatorname{scale}\approx 3.7v^2$、$\log\mathcal L_n^{\mathrm{prim}}$ 至 $592.5$）与非平衡 $u+v=12$ 诊断 | **数值证据** | [check32.py](check32.py) |
| **32B.1–32B.2** | 任意秩 $c$ 整矩阵的**无损有限精度秩不等式**与 Smith 规范型饱和精化（精确楔范数恒等式 $\|\widetilde M\|_{\wedge^c}=\|M\|_{\wedge^c}/g_M$） | **已证定理** | [31D](gamma31.md) 辅助方阵 $A_N$ |
| **32B.3** | 变动矩阵推论（$\log\|M_N\|_{\wedge^c}=o(N\log N)\Rightarrow\limsup\le(d-c)/d$）与 $A_N$ 任意 $c$ 行构成的可达族（$\log H(M_N)=\log N!+O_m(N)$） | **已证定理** | 32B.1, [31D](gamma31.md) |
| **32C.1** | $2e^2(F_r(2)-G_r(2))-(F_r(4)-G_r(4))=e^4(\gamma-r)$、全有理点 $p$-进收敛域不交及公分母构造缺口 | **已证定理 / 反例或障碍** | [31A–B](gamma31.md) |
| **32D.1–32D.2** | 超线性 $N(n)=O(n^\beta)\ (1\le\beta<4/3)$ 有界原像下界与**取消原像重数限制**的 $N(n)=o(n/\log n)$ 自然密度一障碍 | **已证定理 / 反例或障碍** | [31V](gamma31.md) 模零点与实端下界 |
| **32D.3** | 若 $\#\{s\bmod p:B_s\equiv 0\}=O_\delta(p^\delta)$ 则推广至全部 $\beta<2$（$p<300$ 实测零点数 $\le 4$） | **条件性定理 / 数值证据** | 32D.1, [31V](gamma31.md) |
| **32E.1–32E.2** | Aptekarev 序列**全素数 $p\ge 2$、全指标 $n\ge p$** 普适基底数位同余律及精确充要判据 $v_p(g_n)=v_p(n!)-a\iff 3H_k Q_{d_0}\not\equiv 0\pmod p$ | **已证定理** | [30D](gamma30.md) 显式和 |
| **32F** | 双路历史隔离探索：Vacca 级数（并入 31H）与 $K(x)=\frac{1}{1-x}+\frac{1}{\log x}$ 核受限于 $\mathbb Q+\log\mathbb Q_{>0}$（并入 29I-2） | **反例或障碍** | 独立重证 |

---

## 32A　双点联合 Hermite–Padé 构造：显式结构、全阶定号与实端障碍

固定 $r\in\mathbb Q$。沿用第 30–31 轮记号：
$$
F_r(z)=e^z\operatorname{Ein}(z)-r(e^z-1)=\sum_{k=1}^\infty\frac{H_k-r}{k!}z^k,\qquad
G_r(z)=r+e^z E_1(z)\sim r+\sum_{j=0}^\infty(-1)^j j!\,z^{-j-1}.
$$
对正整数 $u,v$ 令 $n=u+v$，寻找首一 $n$ 次多项式 $Q_n(z)=\sum_{i=0}^n q_i z^i$（$q_n=1$）及次数不超过 $n$ 的多项式 $A_n,B_n$，同时满足
$$
R_{0,n}(z):=Q_n(z)F_r(z)-A_n(z)=O(z^{n+1+u})\quad(z\to 0),\qquad
R_{\infty,n}(z):=Q_n(z)G_r(z)-B_n(z)=O(z^{-v-1})\quad(z\to\infty).
$$
因 $F_r(1)-G_r(1)=e(\gamma-r)$，若假设 $\gamma=r$，则有理数 $A_n(1)-B_n(1)=R_{\infty,n}(1)-R_{0,n}(1)$。本节集中研究平衡情形 $u=v$（$n=2v$，节点集 $K=\{2v+1,\dots,3v\}$），并附非平衡检验。

### 定理 32A.1（代数归约、满秩与位移行列式）【已证定理】

记下降阶乘多项式 $D(x):=\sum_{i=0}^n q_i x^{\underline i}$（首一 $2v$ 次）。

1. 无穷端正交条件 $R_{\infty,n}(z)=O(z^{-v-1})$ 等价于 $\int_0^\infty e^{-t}t^j Q_n(-t)\,dt=j!\,D(-1-j)=0\ (0\le j<v)$，亦即 $D(x)=(x+1)_v P(x)$，其中 $P$ 为首一 $v$ 次多项式。
2. 零端消没条件 $[z^k](Q_n F_r)=0\ (k\in K)$ 等价于 $(H_k-r)D(k)-D'(k)=0\ (k\in K)$。将 $P$ 写成节点 $K$ 上的 Lagrange 插值形式
   $$
   P(x)=T(x)+\sum_{i\in K} y_i\frac{T(x)}{x-i},\qquad T(x):=\prod_{j\in K}(x-j),
   $$
   则该条件等价于 $v\times v$ 线性方程组 $Ly=\mathbf 1$，其中 $L_{ij}=-1/(i-j)$（$i\ne j$，反对称）且
   $$
   L_{ii}=H_i-r-\sum_{a=1}^v\frac{1}{i+a}-\sum_{j\in K\setminus\{i\}}\frac{1}{i-j}
   =2H_i-H_{i+v}-H_{i-2v-1}+H_{3v-i}-r.
   $$
3. 对一切 $v\ge 1$ 与 $r<\log(9/4)\approx 0.8109$，$L_{ii}$ 关于 $i\in K$ 严格递减，且
   $$
   \min_{i\in K} L_{ii}=H_{3v}-H_{v-1}-(H_{4v}-H_{3v})-r>\log\frac94-r+\frac{1}{3v}=:c_0+\frac{1}{3v}>0.
   $$
   由于 $L$ 非对角部分反对称，其对称部分 $\operatorname{sym}(L)=\frac12(L+L^T)\succeq (c_0+\frac{1}{3v})I_v\succ 0$，故 $\det L>0$、$\|L^{-1}\|_2\le c_0^{-1}$，唯一确定首一联合 Padé 多项式 $Q_n$。
4. 令 $X=\operatorname{diag}(i)_{i\in K}$，由位移恒等式 $LX-XL=\mathbf 1\mathbf 1^T-I$ 得 $(xI-X)L+I=L(xI-X)+\mathbf 1\mathbf 1^T$，从而对全部 $x\in\mathbb C$（节点处按多项式延拓）成立
   $$
   P(x)=\frac{\det\bigl((xI-X)L+I\bigr)}{\det L}=T(x)\frac{\det\bigl(L+(xI-X)^{-1}\bigr)}{\det L}.
   $$

**证明要点。** 由 $\int_0^\infty e^{-t}t^j Q_n(-t)\,dt=\sum_i(-1)^i(i+j)!q_i=j!D(-1-j)$ 得 (1)。由 $\left.\frac{d}{dx}x^{\underline i}\right|_{x=k}=k^{\underline i}(H_k-H_{k-i})$ 代入卷积得 $k![z^k](Q_n F_r)=(H_k-r)D(k)-D'(k)$；对 Lagrange 式直接求导得 $P(i)=y_i T'(i)$ 及 $P'(i)/T'(i)=1+y_i\sum_{j\ne i}\frac1{i-j}+\sum_{j\ne i}\frac{y_j}{i-j}$，不需假定 $y_i\ne 0$，得 (2)。由 $L_{i+1,i+1}-L_{ii}=\frac{2}{i+1}-\frac{1}{i+v+1}-\frac{1}{i-2v}-\frac{1}{3v-i}<0$ 知最小值取在 $i=3v$，分离末项 $\frac{1}{3v}$ 后积分比较即得 (3)。(4) 由秩一矩阵行列式引理 $\det(A+uv^T)=\det A\cdot(1+v^TA^{-1}u)$ 应用于 $L(xI-X)+\mathbf 1\mathbf 1^T$ 立得。$\square$

### 引理 32A.2（全阶定号正积分与奇数阶严格非零）【已证定理】

设 $r<\log 2\approx 0.6931$。对**每一个**整数 $v\ge 1$，展开 $(-1)^v P(-u)=\sum_{j=0}^v c_j (u)_j$（其中 $(u)_j=u(u+1)\cdots(u+j-1)$），则全部系数 $c_j>0$（$0\le j\le v$），且
$$
(-1)^v R_{\infty,n}(1)=v!\sum_{j=0}^v c_j\int_0^\infty\frac{e^{-y}y^{v+j}}{(1+y)^{v+1}}\,dy>0.
$$
结合下文 $R_{0,n}(1)>0$，对**一切奇数** $v\ge 1$ 均有 $R_{\infty,n}(1)-R_{0,n}(1)<0$，严格非零。

**证明。** 由定理 32A.1(4) 令 $x=-u$ 得 $(-1)^v P(-u)=\det(uI+C)$，其中 $C:=X-L^{-1}$。因 $r<\log 2$，由 (3) 有 $\min_i L_{ii}>\log(9/8)+\frac{1}{3v}>\frac{1}{v+2}$（验证：$\log(9/8)>\frac19$ 且 $\frac{1}{v+2}-\frac{1}{3v}=\frac{2v-2}{3v(v+2)}\le\frac19\iff 3(v-2)^2+6\ge 0$ 对一切 $v\ge 1$ 成立）。于是 $\|L^{-1}\|_2<v+2$，从而 $C$ 的任意特征值 $\lambda$（取单位特征向量 $w$）满足 $\operatorname{Re}\lambda=\operatorname{Re}\langle w,Xw\rangle-\operatorname{Re}\langle w,L^{-1}w\rangle\ge 2v+1-\|L^{-1}\|_2>v-1$。将实首一多项式 $\det(uI+C)$ 分解为实一次因子 $(u+\lambda)$（$\lambda>v-1$）与共轭二次因子 $(u+\lambda)(u+\bar\lambda)$（$\operatorname{Re}\lambda>v-1$）。利用恒等式
$$
(u+\lambda)(u)_j=(u)_{j+1}+(\lambda-j)(u)_j,\qquad
(u+\lambda)(u+\bar\lambda)(u)_j=(u)_{j+2}+(2\operatorname{Re}\lambda-2j-1)(u)_{j+1}+|\lambda-j|^2(u)_j,
$$
因一次相乘时 $j\le v-1$（故 $\lambda-j>0$），二次相乘时 $j\le v-2$（故 $2\operatorname{Re}\lambda-2j-1>1>0$ 且 $|\lambda-j|^2>0$），归纳即得全部 $c_j>0$。另一方面，由 Mellin–Barnes 表示（见定理 32A.3 证明）在 $0<\operatorname{Re}u<1$ 令 $u=1-s$：
$$
(-1)^v R_{\infty,n}(1)=\sum_{j=0}^v c_j\frac{1}{2\pi i}\int_{c-i\infty}^{c+i\infty}\Gamma(v+1-u)\Gamma(u)\Gamma(u+j)\,du.
$$
由 Beta 积分的 Mellin 反演，$\frac{v!}{(1+1/y)^{v+1}}=\frac{1}{2\pi i}\int_{c-i\infty}^{c+i\infty}\Gamma(u)\Gamma(v+1-u)y^u\,du$（$0<c<1$）；两边同乘 $e^{-y}y^{j-1}$ 在 $(0,\infty)$ 积分即得上述正积分公式（绝对收敛由 Fubini 定理保证）。$\square$

### 定理 32A.3（零端与无穷端渐近及缩放不变相对误差）【已证定理】

固定 $r\in\mathbb Q$ 且 $r<\log 2$。记 $\|\cdot\|_1$ 为 Schatten 迹范数（奇异值之和），$\|\cdot\|_2$ 为谱范数。

1. **零端全正性与阶乘衰减。** 对一切整数 $k>3v$，矩阵 $A(k):=L+W_k$（$W_k:=\operatorname{diag}(1/(k-i))_{i\in K}\succ 0$）满足 $\operatorname{sym}(A(k))\succeq c_0 I_v\succ 0$，故 $D(k)>0$ 且 $(A(k)^{-1})_{ii}>0$。对数求导得
   $$
   \frac{(H_k-r)D(k)-D'(k)}{D(k)}=H_k-r-\sum_{a=1}^v\frac{1}{k+a}-\sum_{i\in K}\frac{1}{k-i}+\operatorname{tr}(A(k)^{-1}W_k^2)>0,
   $$
   因前四项关于 $k>3v$ 单增，在 $k=3v+1$ 处大于 $\log\frac{(3v+2)(3v+1)}{(v+1)(4v+1)}-r\ge\log 2-r>0$。故 $R_{0,n}(1)>0$。由 $|\det(I+X)|\le\exp(\|X\|_1)$ 与 $\|AB\|_1\le\|A\|_2\|B\|_1$ 得 $1\le\det(I+L^{-1}W_k)\le\exp((\log v+1)/c_0)=O(v^{1/c_0})$，首项与几何比界 $b_k=(k+v)^{2v}/k!$ 推出
   $$
   R_{0,n}(1)=\exp\bigl(-v\log v+O_r(v)\bigr)>0.
   $$
2. **无穷端 Mellin–Barnes 鞍点渐近。** 取 $a=\sqrt{2v/3}$。对 $v\to\infty$，
   $$
   (-1)^v R_{\infty,n}(1)=(1+o_r(1))\frac{\sqrt a}{2\sqrt\pi}\Gamma(v-a)\Gamma(1+a)^2|P(-1-a)|
   =\exp\!\left(2v\log v+\Bigl(\log\frac{27}{4}-2\Bigr)v-2\sqrt{\frac{2v}{3}}+O_r(\log v)\right).
   $$
   从而对所有充分大偶数 $v$ 及全部奇数 $v\ge 1$，均有 $R_{\infty,n}(1)-R_{0,n}(1)\ne 0$ 且符号为 $(-1)^v$。
3. **缩放不变相对误差。** $Q_n(1)=e^{-1}\sum_{k=0}^\infty D(k)/k!$ 具有相同首阶但相反亚指数项 $+2\sqrt{2v/3}$，因而
   $$
   \frac{|R_{\infty,n}(1)-R_{0,n}(1)|}{|Q_n(1)|}=\exp\!\left(-4\sqrt{\frac{2v}{3}}+O_r(\log v)\right)=\exp\!\left(-4\sqrt{\frac{n}{3}}+O_r(\log n)\right).
   $$

**证明要点。** (1) 见上。(2) 在 $0<\operatorname{Re}s<1$ 将 $(1+t)^{-1}=\frac{1}{2\pi i}\int\Gamma(s)\Gamma(1-s)t^{-s}\,ds$ 代入 $R_{\infty,n}(1)=\int_0^\infty\frac{e^{-t}}{1+t}Q_n(-t)\,dt$，利用 $\int_0^\infty e^{-t}t^{-s}Q_n(-t)\,dt=\Gamma(1-s)D(s-1)=\frac{\Gamma(s+v)}{\Gamma(s)}\Gamma(1-s)P(s-1)$ 消去 $\Gamma(s)$，得
$$
R_{\infty,n}(1)=\frac{1}{2\pi i}\int_{c-i\infty}^{c+i\infty}\Gamma(s+v)\Gamma(1-s)^2 P(s-1)\,ds\qquad(-v<c<1).
$$
平移路径至 $c=-a$（对一切 $v\ge 1$ 满足 $a<v$），记 $s=-a+it$、$x=-1-a+it$、$W(t)=\operatorname{diag}(1/(x-i))_{i\in K}$、$M(t)=L+W(t)$。对 $v\ge 3$，$c_1:=\log(9/4)-r-\frac{1}{2v+2+a}\ge\log(9/8)-\frac{1}{8+\sqrt 2}>0.011>0$，故 $\|M(0)^{-1}\|_2\le c_1^{-1}$；又对全体 $t\in\mathbb R$ 均有 $\|W(t)\|_1\le\sum_{k=2v+1}^{3v}\frac{1}{k+1+a}<\log(3/2)$，分别应用于 $L^{-1}W(t)$ 与 $-M(0)^{-1}W(0)$ 得一致界
$$
\exp\!\left(-\frac{\log(3/2)}{c_1}\right)\le\frac{\det M(0)}{\det L}\le\exp\!\left(\frac{\log(3/2)}{c_0}\right),\qquad
\left|\frac{\det M(t)}{\det L}\right|\le\exp\!\left(\frac{\log(3/2)}{c_0}\right)\quad(\forall t\in\mathbb R).
$$
局部变换 $t=\sqrt a\,u$：利用 $|\det(I+X)-1|\le\exp(\|X\|_1)-1$（Weyl 奇异值不等式 $\sum|\lambda_j|\le\|X\|_1$）与 $\|W(t)-W(0)\|_1\le|t|/(4v)$ 得 $\det M(t)/\det M(0)=1+O_r(|u|v^{-3/4})\to 1$；相位一阶导数 $\phi'(0)=\psi(v-a)-2\psi(1+a)+\operatorname{Re}(P'/P)(-1-a)=\log(v/a^2)-\log(3/2)+O_r(1/a)=O_r(1/a)$，故 $\phi'(0)t=O_r(a^{-1/2}|u|)\to 0$，三次余项 $O(|t|^3/a^2)=O(a^{-1/2}|u|^3)\to 0$，二阶项趋向 $-u^2$。全局控制包络：由递减函数积分比较，
$$
\left|\frac{\Gamma(1+a-it)}{\Gamma(1+a)}\right|^2\le\exp\!\left(-(a+1)\,g\!\left(\frac{|t|}{a+1}\right)\right),\qquad g(w):=2w\arctan w-\log(1+w^2).
$$
当 $0\le w\le 1$（$|t|\le a+1$）时 $g(w)\ge w^2/2$，给高斯衰减 $\exp(-t^2/(2(a+1)))$，压制多项式因子增长 $\le\exp(t^2/(12v))$；当 $w\ge 1$（$|t|\ge a+1$）时 $g(w)/w$ 单增故 $(a+1)g(w)\ge(\frac\pi 2-\log 2)|t|>0.877|t|$，而 $\log(1+y^2)\le y$（$\forall y\ge 0$）给出多项式因子增长 $\le\exp(\frac12\log(3/2)|t|)<\exp(0.203|t|)$，叠加 $|\Gamma(v-a+it)/\Gamma(v-a)|\le 1$ 与有界行列式比后留下净指数衰减 $\le C_r\exp(-0.674|t|)$。由控制收敛定理即得主项，Stirling 展开（$a\log v$ 与 $a\log(3/2)$ 精确抵消）得对数渐近。

(3) $e^z Q_n(z)=\sum_{k\ge 0}\frac{D(k)}{k!}z^k$ 给出 $Q_n(1)=e^{-1}\sum_{k\ge 0}D(k)/k!$。对 $0\le k<v/4$（充分大 $v$），$\operatorname{sym}(L+W(k))\succeq(c_0-\frac{4}{7v})I_v\succ 0$，全部项同号 $(-1)^v$ 且行列式比 $\Theta_r(1)$，峰值在 $k\sim\sqrt{2v/3}$，给出对数和 $2v\log v+(\log(27/4)-2)v+2a+O_r(\log v)$。对 $k\ge v/4$，由 $\|y\|_2\le\sqrt v/c_0$ 得 $|D(k)|/k!\le(1+v^{3/2}/c_0)(k+3v)^{2v}/k!$，几何衰减给出总和 $\le\exp(\frac74 v\log v+O_r(v))$，可忽略。相除即得 (3)。$\square$

### 定理 32A.4（无穷端 $(v!)^2$ 局部整除与实端发散障碍）【已证定理 / 反例或障碍】

1. **$(v!)^2$ 局部 $p$-进整除（已证定理）。** 设正整数 $D_n$ 清去 $Q_n(z)$ 的系数分母（$D_n Q_n\in\mathbb Z[z]$）。则 $D_n D(x)=\sum_{i=0}^n(D_n q_i)x^{\underline i}\in\mathbb Z[x]$。因 $(x+1)_v\in\mathbb Z[x]$ 为首一整多项式且在 $\mathbb Q[x]$ 中整除 $D_n D(x)$，由 $\mathbb Z[x]$ 带余除法立即得 $D_n P(x)\in\mathbb Z[x]$。从而对一切整数 $j\ge v$，
   $$
   D_n\cdot j!D(-1-j)=(-1)^v(v!)^2\frac{j!}{v!}\binom{j}{v}\bigl(D_n P(-1-j)\bigr)\in(v!)^2\mathbb Z.
   $$
   若 $D_n$ 同时清去 $B_n(1)$ 的分母，则在每一素数 $p$ 的 $\mathbb Q_p$ 中于 $z=1$ 处求值（因 $(i+j)!\to 0$ 而收敛）得
   $$
   D_n\bigl(Q_n(1)(r+U_p)-B_n(1)\bigr)=\sum_{j=v}^\infty(-1)^j D_n j!D(-1-j)\in(v!)^2\mathbb Z_p.
   $$
2. **实端发散障碍（反例或障碍）。** 因 $Q_n$ 首一（$q_n=1$），任何使 $D_n Q_n\in\mathbb Z[z]$ 的非零整数缩放必满足 $|D_n|\ge 1$。即便假定整体整数形式能完全除以无穷端最大局部因子 $(v!)^2$（事实上零端 $A_n(1)$ 并无该整除性），仍由定理 32A.3 无条件成立
   $$
   \frac{|D_n(R_{\infty,n}(1)-R_{0,n}(1))|}{(v!)^2}\ge\frac{|R_{\infty,n}(1)|-R_{0,n}(1)}{(v!)^2}
   =\exp\!\left(v\log\frac{27}{4}-2\sqrt{\frac{2v}{3}}-O_r(\log v)\right)\longrightarrow+\infty.
   $$
   不仅如此，由 (3) 知其缩放不变相对误差 $\exp(-4\sqrt{n/3}+O_r(\log n))$ 严格慢于单点 Euler Padé 的 $\exp(-4\sqrt n)$。数值上（【数值证据】，见 [check32.py](check32.py)），清分母规模 $D_n=\operatorname{scale}(Q_n,A_n,B_n)$ 与本原线性形式 $\mathcal L_n^{\mathrm{prim}}$（30A 指标）在 $r=1/2, v=1..12$ 上均呈二次指数增长 $\log D_n\approx 3.7v^2$（$v=12$ 时 $\log D_{12}=537.2$，$\log\mathcal L_{12}^{\mathrm{prim}}=592.5$），源于 $v\times v$ 调和矩阵 $L$ 的行列式分子增长；非平衡 $u+v=12$（$u=1..11$）全线同样发散。
3. **参数越界变号反例（反例或障碍）。** 去掉 $r<\log(9/4)$ 限制后，平衡条件本身不能保证 $z=1$ 处的定号性：取 $n=2,u=v=1,r\in\mathbb Q\setminus\{19/12\}$，首一解为 $Q_r(z)=a_r+b_r z+z^2$，$a_r=b_r-2$，$b_r=\frac{12r-7}{19-12r}$，且（修正 `Round 32R` 原稿常数项笔误 $+1-s\to -s$）
   $$
   R_{\infty,2}(1)=(2s-1)b_r-s,\qquad s:=\int_0^\infty\frac{e^{-t}}{1+t}\,dt=\delta\approx 0.596347>\frac12.
   $$
   故 $r=0$ 时 $R_{\infty,2}(1)=(7-33s)/19<0$，而 $r\uparrow 19/12$ 时 $R_{\infty,2}(1)\to+\infty$，$r\downarrow 19/12$ 时 $R_{\infty,2}(1)\to-\infty$（在 $19/12$ 处首一线性系统无解）。

---

## 32B　有限精度 Stirling 塔关系秩界、Smith 饱和与可达族

沿用 [31D](gamma31.md)：固定 $m\ge 0$，$d=m+2$，$L_N=\operatorname{lcm}(1,\dots,N)$，记 $p$-进 Stirling 塔向量 $\mathbf V_p=(1,V_{p,0},\dots,V_{p,m})^t\in\mathbb Z_p^d$（注意第 0 个坐标恒为 $1$）。由 31D 已证：对每个 $N\ge 1$，存在显式整矩阵 $A_N:=L_N^m P_N(1)\in\mathbb Z^{d\times d}$ 满足：
(i) $\det A_N=\pm L_N^{md}(N!)^d\ne 0$；
(ii) $\|A_N\|_\infty\le N!\exp(O_m(N))$；
(iii) 对一切素数 $p$ 及 $A_N$ 的每一行 $\mathbf r_j$，均有 $\mathbf r_j\cdot\mathbf V_p\equiv 0\pmod{p^{d v_p(N!)}}$（因未缩放行余项系数在 $(N!)^d\mathbb Z$ 中，乘以 $L_N^m$ 只增不减 $p$-进赋值）。

### 定理 32B.1（无损有限精度秩不等式）【已证定理】

设 $M\in\mathbb Z^{c\times d}$（$1\le c<d$）为任意秩 $c$ 整矩阵，对每个素数 $p$ 满足 $M\mathbf V_p\equiv\mathbf 0\pmod{p^{a_p}}$（$a_p\in\mathbb Z_{\ge 0}$）。记 $\|M\|_{\wedge^c}:=\max_{|I|=c}|\det M_I|$，$H(M):=\max_{i,j}|M_{ij}|$。则对一切 $N\ge 1$，
$$
\sum_p\min\bigl(a_p,\,d v_p(N!)\bigr)\log p
\le (d-c)\log N!+\log\|M\|_{\wedge^c}+O_m(N)
\le (d-c)\log N!+c\log H(M)+O_m(N).
$$

**证明。** 因 $\operatorname{rank}(M)=c$ 且 $\det A_N\ne 0$，由 Steinitz 替换引理可选取 $A_N$ 的 $d-c$ 行与 $M$ 的 $c$ 行拼成非奇异整矩阵 $B\in\mathbb Z^{d\times d}$，记 $\Delta:=\det B\in\mathbb Z\setminus\{0\}$。
* **局部下界：** 对任意素数 $p\le N$ 令 $b_p:=\min(a_p,d v_p(N!))$。因 $\mathbf V_p\in\mathbb Z_p^d$ 的第 0 坐标恒为 $1$，将 $B$ 的第 0 列替换为 $B\mathbf V_p=\operatorname{col}_0(B)+\sum_{r=0}^m V_{p,r}\operatorname{col}_{r+1}(B)$ 保持 $\det B$ 在 $\mathbb Z_p$ 中严格不变。新第 0 列前 $c$ 项被 $p^{a_p}$ 整除、后 $d-c$ 项被 $p^{d v_p(N!)}$ 整除，故整体被 $p^{b_p}$ 整除，即 $p^{b_p}\mid\Delta$。对所有 $p\le N$ 求和得 $\log|\Delta|\ge\sum_p b_p\log p$。此步骤不依赖 $M$ 的本原性，彻底绕开模 $p$ 降秩漏洞。
* **实端上界：** 沿 $M$ 的 $c$ 行作 Laplace 展开并对 $A_N$ 的 $(d-c)\times(d-c)$ 子式用 Hadamard 界，得 $|\Delta|\le\binom dc\|M\|_{\wedge^c}(d-c)^{(d-c)/2}(N!\exp(O_m(N)))^{d-c}$，再由 $\|M\|_{\wedge^c}\le c^{c/2}H(M)^c$ 取对数即证。$\square$

### 定理 32B.2（Smith 规范型饱和精化）【已证定理】

设 $M=U[S\mid 0]W$ 为 $\mathbb Z$ 上 Smith 规范型（$U\in\mathrm{GL}_c(\mathbb Z),W\in\mathrm{GL}_d(\mathbb Z),S=\operatorname{diag}(s_1,\dots,s_c)$，$1\le s_1\mid\cdots\mid s_c$），则最大 $c\times c$ 子式公因子为 $g_M=\prod_{i=1}^c s_i=\det S$。令饱和本原阵 $\widetilde M:=[I_c\mid 0]W\in\mathbb Z^{c\times d}$，则 $M=US\widetilde M$、$g_{\widetilde M}=1$，且由 Cauchy–Binet 恒等式有精确等式 $\|\widetilde M\|_{\wedge^c}=\|M\|_{\wedge^c}/g_M$。由 $S(\widetilde M\mathbf V_p)=U^{-1}(M\mathbf V_p)\equiv\mathbf 0\pmod{p^{a_p}}$ 及 $s_i\mid s_c$ 得 $\widetilde M\mathbf V_p\equiv\mathbf 0\pmod{p^{\max(0,a_p-v_p(s_c))}}$。对 $\widetilde M$ 应用定理 32B.1 得
$$
\sum_p\min\bigl(\max(0,\,a_p-v_p(s_c)),\,d v_p(N!)\bigr)\log p
\le (d-c)\log N!+\log\|M\|_{\wedge^c}-\log g_M+O_m(N).
$$
此式正面回应了 `Round 32J` 指出的奇异阵/公因子退化反例（如 $[[1,1],[1,1]]$ 秩 1 而 $g=1$）：不能无损地除以 $g_M$，饱和后左端恰扣减最大不变因子赋值 $v_p(s_c)$，右端扣减 $\log g_M$。

### 命题 32B.3（变动矩阵推论与可达族）【已证定理】

1. 若秩 $c$ 矩阵列 $M_N\in\mathbb Z^{c\times d}$ 满足 $\log\|M_N\|_{\wedge^c}=o(N\log N)$，则
   $$
   \limsup_{N\to\infty}\frac{\sum_p\min(a_p(N),d v_p(N!))\log p}{d\log N!}\le\frac{d-c}{d}.
   $$
2. **可达族与常数紧致性：** 取 $M_N$ 为 $A_N=L_N^m P_N(1)$ 的任意 $c$ 行，则 $\operatorname{rank}(M_N)=c$，对全部素数 $p$ 有 $a_p(N)=d v_p(N!)$，左端精确等于 $d\log N!$。将其自身代回定理 32B.1 立即得到双侧渐近
   $$
   c\log N!-O_m(N)\le\log\|M_N\|_{\wedge^c}\le c\log H(M_N)+O_m(1)\le c\log N!+O_m(N),
   $$
   故 $\log H(M_N)=\log N!+O_m(N)$，右端恰为 $(d-c)\log N!+c\log N!+O_m(N)=d\log N!+O_m(N)$。因此定理 32B.1 的主项在 $o(\log N!)$ 精度内可达，且任意形如 $\alpha\log N!+\beta\log H(M)+O_m(N)$ 的普适上界必满足 $\alpha+\beta\ge d$（固定其一即不能再压低另一系数）。

**开放缺口：** 仍无任何已知机制可由 $\gamma=r\in\mathbb Q$ 推导出满足 $\log H(M_N)=o(N\log N)$ 且突破 $(d-c)/d$ 密度的有限精度同余（特别地，32A 的 $(v!)^2$ 整除仅为无穷端 Padé 性质，不依赖 $\gamma=r$ 且矩阵高度达 $e^{\Theta(v^2)}$）。

---

## 32C　多点混合恒等式与 $p$-进收敛域不交性

### 命题 32C.1【已证定理 / 反例或障碍】

1. **多点消对数恒等式（已证定理）。** 对实数 $z>0$，由 $\operatorname{Ein}(z)-E_1(z)=\gamma+\log z$ 得 $F_r(z)-G_r(z)=e^z(\gamma+\log z-r)$。在 $z=2,4$ 处消去 $\log 2$ 得
   $$
   2e^2\bigl(F_r(2)-G_r(2)\bigr)-\bigl(F_r(4)-G_r(4)\bigr)=e^4(\gamma-r).
   $$
2. **逐点 $p$-进收敛域严格不交（反例或障碍，承接 31A–B）。** 对任意素数 $p$，普通幂级数 $F_r(z)$ 在 $\mathbb C_p$ 收敛当且仅当 $|z|_p<\rho_p:=p^{-1/(p-1)}$，反演级数 $f(1/z)=\sum_{n\ge 0}(-1)^n n!z^{-n}$ 收敛当且仅当 $|z|_p>\rho_p$，边界 $|z|_p=\rho_p$ 上两者均发散。因此对任何有理点 $z\in\mathbb Q^\times$ 及任何素数 $p$，两普通级数永不同时收敛。特别对 $z\in\{2,4\}$：
   * $p=2$ 时 $\rho_2=1/2$，$|2|_2=1/2$ 落在边界（两者均发散），$|4|_2=1/4<1/2$ 仅 $F_r(4)$ 收敛而 $f(1/4)$ 发散；
   * 奇素数 $p\ge 3$ 时 $|2|_p=|4|_p=1>\rho_p$，仅 $f(1/2),f(1/4)$ 收敛而 $F_r(2),F_r(4)$ 发散。
3. **公分母构造与双重缺口（反例或障碍，综合 `Round 32C`）。** 取联合 Padé 多项式 $Q_n$ 并令 $C_z:=(A_n(z)-B_n(z))/Q_n(z)$（当 $Q_n(2)Q_n(4)\ne 0$），可将 $2e^2 C_2-C_4-e^4(\gamma-r)$ 写成 $2e^2(R_\infty(2)-R_0(2))/Q_n(2)-(R_\infty(4)-R_0(4))/Q_n(4)$ 并由单一整数清分母。但该构造既未提供相对于清分母高度的 $o(q^{-1})$ 小量界，又残留超越因子 $e^2,e^4$ 需另行有理逼近，无法直接导出矛盾。

---

## 32D　超线性 Padé 阶与无原像重数限制的本原分母下界

沿用 [31V](gamma31.md) 记号 $Y_{n,N}=(E_n(0)-U_N/B_N)/(A_n/n!)=H_n-(C_n+n!U_N/B_N)/A_n$。本节结论均显式依赖 31V 已证的三项输入：（i）对奇素数 $p$，$A_s,B_s\bmod p$ 周期整除 $p$ 且每周期至多 $O(p^{2/3})$ 个零点；（ii）对 $\sqrt n<p\le n$，除 $p\mid A_n B_N\operatorname{num}(H_{\lfloor n/p\rfloor})$ 外有 $v_p(Y_{n,N})=-1$；（iii）实端下界 $|Y_{n,N}-\gamma|\ge\exp(-4\sqrt N-O(\log N))$（当 $4\sqrt N\le\frac12 n\log n$）。

### 定理 32D.1（超线性阶 $1\le\beta<4/3$ 推广）【已证障碍，依赖 31V】

设 $N=N(n)\to\infty$ 满足 $N(n)\le C_1 n^\beta$（$1\le\beta<4/3$），且每个值的原像个数一致有界（$\#\{n:N(n)=m\}\le M_0$）。则在自然密度为 $1$ 的指标集上，
$$
\log\operatorname{den}(Y_{n,N})\ge(1-o(1))n,\qquad
\operatorname{den}(Y_{n,N})|Y_{n,N}-\gamma|\ge\exp\bigl((1-o(1))n\bigr).
$$
具体地，对任意固定 $\varepsilon>0$，在 $[X,2X)$ 中至多有 $O_\varepsilon(X^{\beta-1/3})$ 个指标不满足 $\log\operatorname{den}(Y_{n,N})\ge(1-\varepsilon)n$。

**证明。** 对 $n\in[X,2X)$，有 $N(n)\le C_1(2X)^\beta$。按 31V 对 $p\in(X^{2/3},n]$ 汇总例外素数权重：$A_n$、$p\le X^{2/3}$ 截断与 $\operatorname{num}(H_{\lfloor n/p\rfloor})$（$\lfloor n/p\rfloor\le 2X^{1/3}$）三项总权重仍为 $O(X^{5/3})$；$B_{N(n)}$ 项由有界原像重数与周期性贡献至多
$$
\ll M_0\sum_{p\le 2X}\left(1+\frac{X^\beta}{p}\right)p^{2/3}\log p=O(X^{5/3}+X^{\beta+2/3})=O(X^{\beta+2/3}).
$$
于是损失权重 $\ge\varepsilon X/2$ 的指标数至多 $O_\varepsilon(X^{\beta-1/3})$。因 $\beta-1/3<1$，对二进块求和得 $[1,T]$ 中例外数 $O_\varepsilon(T^{\beta-1/3})=o(T)$；对 $\varepsilon=1/k$ 对角化得自然密度 $1$ 集合。因 $\beta/2<2/3<1$，实端指数 $4\sqrt{N(n)}=O(n^{\beta/2})=o(n)\ll n\log n$，与分母下界相乘即证。$\square$

### 定理 32D.2（无原像重数限制的 $N(n)=o(n/\log n)$ 定理）【已证障碍，依赖 31V】

**完全去掉有界原像假设。** 对**任意**满足 $N(n)\to\infty$ 且 $N(n)=o(n/\log n)$ 的序列，定理 32D.1 的两个自然密度 $1$ 下界均成立，且对固定 $\varepsilon>0$ 在 $[X,2X)$ 中至多有 $O_\varepsilon(X^{2/3})$ 个例外指标。

**证明。** 由 $B_N=N!\sum_{j=0}^N\binom Nj/j!\le N!e^{2\sqrt N}$ 得逐点不等式
$$
\sum_{p\mid B_{N(n)}}\log p\le\log B_{N(n)}\le N(n)\log N(n)+2\sqrt{N(n)}=o(n).
$$
于是对任意固定 $\varepsilon>0$，当 $X$ 充分大时，对**全部** $n\in[X,2X)$ 一致地有 $B_{N(n)}$ 项素数权重损失小于 $\varepsilon X/4$。从而凡总损失达 $\varepsilon X/2$ 的指标，必在 $A_n$、$p\le X^{2/3}$ 与 $H_{\lfloor n/p\rfloor}$ 三项上损失至少 $\varepsilon X/4$；而该三项在 $[X,2X)$ 上的总权重为 $O(X^{5/3})$（与 $N(n)$ 无关），故例外指标数至多 $O_\varepsilon(X^{2/3})$。二进求和、对角化与实端比较同前。$\square$

**注记 32D.3（条件性阈值与数值观察）【条件性定理 / 数值证据】。** 当前 $\beta<4/3$ 瓶颈源自 31V 的 $O(p^{2/3})$ 模零点界。若对任意 $\delta>0$ 成立 $\#\{s\bmod p:B_s\equiv 0\pmod p\}=O_\delta(p^\delta)$，则同法把 $B_{N(n)}$ 权重降至 $O(X^{1+\delta}+X^{\beta+\delta})$，推广至**全部** $\beta<2$，恰好匹配实端临界阶 $4\sqrt N\ll n\iff N=o(n^2)$。[check32.py](check32.py) 与实验扫描显示，在 $5\le p<300$ 内 $A_s,B_s\bmod p$ 的零点数均不超过 $4$（极大例 $p=109,211,223,233$），但仍不能由此导出渐近零点界，也不能排除稀疏例外子列。

---

## 32E　Aptekarev 序列的全素数普适基底数位同余律

沿用 [30D](gamma30.md) 与 [31C](gamma31.md)：对 $n\ge 0$，令
$$
w_{n,i}:=\binom{n}{i}^2\frac{(n+i)!}{n!}=\binom{n}{i}^2\prod_{j=1}^i(n+j),\qquad
h_{n,i}:=H_{n+i}+2H_{n-i}-2H_i,
$$
$$
Q_n:=\frac{q_n}{n!}=\sum_{i=0}^n w_{n,i}\in\mathbb Z,\qquad
P_n:=\frac{p_n}{n!}=\sum_{i=0}^n w_{n,i}h_{n,i}\in\mathbb Q,\qquad
g_n:=\gcd(p_n,q_n).
$$

### 定理 32E.1（全素数普适基底数位同余律）【已证定理】

对**任意素数 $p\ge 2$** 与**任意整数 $n\ge p$**，记 $a:=\lfloor\log_p n\rfloor\ge 1$，最高 $p$-进位数字 $k:=\lfloor n/p^a\rfloor\in\{1,\dots,p-1\}$，最低 $p$-进位数字 $d_0:=n\bmod p\in\{0,\dots,p-1\}$。则在局部环 $\mathbb Z_{(p)}$ 中成立
$$
Q_n\equiv Q_{d_0}\pmod p,\qquad
p^a P_n\in\mathbb Z_{(p)},\qquad
p^a P_n\equiv 3H_k Q_{d_0}\pmod p.
$$

**证明。**
1. **$Q_n\equiv Q_{d_0}\pmod p$：** 当 $i\ge p$ 时，$\prod_{j=1}^i(n+j)$ 含 $p$ 的倍数，故 $p\mid w_{n,i}$；当 $d_0<i<p$ 时，Lucas 定理给出 $p\mid\binom ni$，故 $p^2\mid w_{n,i}$；当 $0\le i\le d_0$ 时，Lucas 定理与 $n+j\equiv d_0+j\pmod p$ 给出 $w_{n,i}\equiv w_{d_0,i}\pmod p$。求和即得第一式。
2. **$p^a P_n\equiv 3H_k Q_{d_0}\pmod p$：** 对任意 $0\le i\le n$，有 $n-i\le n<p^{a+1}$ 与 $i\le n<p^{a+1}$，故 $v_p(H_{n-i}),v_p(H_i)\ge -a$。又 $n+i\le 2n\le 2p^{a+1}-2<2p^{a+1}\le p^{a+2}$（对全部 $p\ge 2$ 成立）：若 $n+i<p^{a+1}$，则 $v_p(p^a h_{n,i})\ge 0$；若 $n+i\ge p^{a+1}$，则 $[1,n+i]$ 中恰有唯一 $p^{a+1}$ 倍数 $p^{a+1}$，故 $v_p(H_{n+i})=-(a+1)$ 且 $v_p(p^a h_{n,i})=-1$（$p=2$ 时 $2H_{n-i},2H_i$ 的赋值更高，不抵消）。将 $0\le i\le n$ 划分为四个互斥情形（写 $n=mp+d_0$，$m\le p^a-1$）：
   * **情形 1（$n+i\ge p^{a+1}$）：** $p^{a+1}\in\{n+1,\dots,n+i\}$ 故 $v_p(w_{n,i})\ge a+1\ge 2$，得 $v_p(p^a w_{n,i}h_{n,i})\ge(a+1)-1=a\ge 1$（属于 $p\mathbb Z_{(p)}$）。若同时有 $0\le i\le d_0$，则 $mp+d_0+i\ge p^{a+1}$ 迫使 $d_0+i\ge p$，故 $p\in\{d_0+1,\dots,d_0+i\}$ 亦使 $p\mid w_{d_0,i}$。
   * **情形 2（$i\ge p$ 且 $n+i<p^{a+1}$）：** $v_p(w_{n,i})\ge 1$ 且 $v_p(p^a h_{n,i})\ge 0$，故项估值 $\ge 1$。
   * **情形 3（$d_0<i<p$ 且 $n+i<p^{a+1}$）：** Lucas 给出 $v_p(w_{n,i})\ge 2$ 且 $v_p(p^a h_{n,i})\ge 0$，故项估值 $\ge 2$。
   * **情形 4（$0\le i\le d_0$ 且 $n+i<p^{a+1}$）：** 若 $d_0+i\ge p$，则 $(m+1)p\in\{n+1,\dots,n+i\}$ 且 $p\in\{d_0+1,\dots,d_0+i\}$，故 $p\mid w_{n,i}$ 与 $p\mid w_{d_0,i}$ 同时成立。若 $d_0+i<p$，因 $a\ge 1$ 故 $p\mid kp^a$，从而 $mp\ge kp^a$ 且 $m\le(k+1)p^{a-1}-1$，于是
     $$
     kp^a\le mp\le n-i\le n\le n+i=mp+(d_0+i)\le(k+1)p^a-1<(k+1)p^a,
     $$
     且 $0\le i<p\le p^a$。利用对 $0\le N<p^{a+1}$ 恒成立的 $p^a H_N\equiv H_{\lfloor N/p^a\rfloor}\pmod p$，得 $p^a H_{n+i}\equiv H_k$、$p^a H_{n-i}\equiv H_k$、$p^a H_i\equiv 0\pmod p$，故 $p^a h_{n,i}\equiv 3H_k\pmod p$，且 $w_{n,i}\equiv w_{d_0,i}\pmod p$。

   对全部 $0\le i\le n$ 求和（凡漏掉的 $0\le i\le d_0$ 均满足 $p\mid w_{d_0,i}$），即得 $p^a P_n\equiv\sum_{i=0}^{d_0}3H_k w_{d_0,i}=3H_k Q_{d_0}\pmod p$。$\square$

### 推论 32E.2（精确公因子赋值充要判据与 $p=2,3$ 推论）【已证定理】

由 $v_p(g_n)=v_p(n!)+\min\{v_p(P_n),v_p(Q_n)\}$ 与 $Q_n\in\mathbb Z$、$a\ge 1$，定理 32E.1 立即导出对**全部素数 $p\ge 2$ 与全部整数 $n\ge p$** 的精确充要判据：
$$
v_p(g_n)=v_p(n!)-a\iff 3H_k Q_{d_0}\not\equiv 0\pmod p.
$$
特别地：
1. **$p=2$（无例外精确公式）：** $k=1$（$H_1=1$），$d_0\in\{0,1\}$（$Q_0=1,Q_1=3\equiv 1\pmod 2$），故对**一切整数 $n\ge 2$** 精确成立 $v_2(g_n)=v_2(n!)-\lfloor\log_2 n\rfloor$。
2. **$p=3$：** 右端恒为 $0\pmod 3$，故对一切 $n\ge 3$ 均有 $v_3(P_n)\ge 1-a$ 及 $v_3(g_n)\ge v_3(n!)-a+1$（与 31C 的 $n=3^a$ 精确值 $+1$ 一致）。
3. **$p\ge 5$ 与 $n=kp^a$ 推广：** 当 $n=kp^a$（$1\le k\le p-1$，**彻底去掉 $k<p/2$ 限制**）时 $Q_0=1$，故 $v_p(g_n)=v_p(n!)-a\iff p\nmid H_k$。

**必要性反例与等号见证：** $(p,n)=(11,33)$（$k=3,11\mid H_3=11/6$）给出 $v_{11}(g_{33})=3>2=v_{11}(33!)-1$；$(p,n)=(5,7)$（$d_0=2,5\mid Q_2=25$）给出 $v_5(g_7)=2>0=v_5(7!)-1$，证明两个非零条件均不可或缺。等号见证如 $(11,22)$（$v_{11}(g_{22})=1$）、$(5,6)$（$v_5(g_6)=0$）及无穷族 $n=p^a\ (p\ne 3)$。

---

## 32F　双路历史隔离探索【反例或障碍】

两路在完全隔离前 31 轮上下文的条件下各自产出具体构造与障碍分析，经去重核对归档如下：
* **32F1（Vacca 二进级数）：** 构造 $S_M=\sum_{n=1}^{2^M-1}(-1)^n\lfloor\log_2 n\rfloor/n$，用望远镜和证出 $\frac{M}{2^{M+1}}\le\gamma-S_M\le\frac{M+1}{2^M}$，以 Chebyshev 界 $\log\operatorname{lcm}(1,\dots,2^M-1)\asymp 2^M$ 证出直接清分母发散（与 [31H](gamma31.md) 一致，31H 更进一步给出了既约分母下界）。
* **32F2（经典核 $K(x)=\frac{1}{1-x}+\frac{1}{\log x}$）：** 对任意 $P\in\mathbb Z[x]$ 且 $P(1)=0$，积分 $J(P)=\int_0^1 P(x)K(x)\,dx$ 必落入 $\mathbb Q+\log\mathbb Q_{>0}$（对 $P(x)=1-x^n$ 还原 $H_n-\log(n+1)$，误差 $1/(2n)$ 对抗分母 $e^{(1+o(1))n}$）；由 Lindemann–Weierstrass 定理，$A+\log R=0$ 强制 $A=0,R=1$，而 $\gamma$ 对应 $P\equiv 1$ 位于 $P(1)=0$ 子空间之外，证明该类积分核无法直接导出无理性矛盾（与 [29I-2](gamma29.md) 互补归档）。

---

## 强制四目标对照核验

| 目标常数 $\tau$ | 32A 联合 Padé（固定 $r\in\mathbb Q,r<\log 2$） | 32B 有限精度秩界 | 32D 本原分母（$Y_{n,N}$） | 32E Aptekarev 基底同余 |
|---|---|---|---|---|
| $\gamma$ | 相对误差 $\exp(-4\sqrt{n/3}+O(\log n))$，但整化后 $|D_n(R_\infty-R_0)|/(v!)^2\to\infty$ | 仅约束有限地方关系，未由 $\gamma=r$ 导出 | $\operatorname{den}(Y)|Y-\gamma|\ge e^{(1-o(1))n}$（密度 1） | 精确刻画 $v_p(g_n)$，未给出趋零线性形式 |
| $1/2$ | 多项式 $Q_n,A_n,B_n,D_n$ 不变；替换目标后相对误差趋于 $e|\gamma-\frac12|>0$，障碍持续 | 与实端目标无关 | 分母不变，误差不趋零 | 与实端目标无关 |
| $\sqrt 2$ | 同上，相对误差趋于 $e|\gamma-\sqrt 2|>0$，障碍持续（且 $\sqrt 2\notin\mathbb Q$ 不可作参数 $r$） | 与实端目标无关 | 分母不变，误差不趋零 | 与实端目标无关 |
| $2^{1/3}$ | 同上，相对误差趋于 $e|\gamma-2^{1/3}|>0$，障碍持续（且 $2^{1/3}\notin\mathbb Q$ 不可作参数 $r$） | 与实端目标无关 | 分母不变，误差不趋零 | 与实端目标无关 |

上述四目标核验均不依赖 $\gamma$ 的十进制展开数字；对 32A 特别注明：当比较目标换为 $\alpha\ne\gamma$ 时，真实恒等式给出 $|A_n(1)-B_n(1)+eQ_n(1)(r-\alpha)|/|Q_n(1)|\to e|\gamma-\alpha|$，故指数级相对衰减专属于 $\gamma$，而发散障碍对全部对照一致成立。

---

## 32R　多模型对抗审查、勘误记录与文献优先权初筛

### 审查与修补日志

本轮共完成 Open Math OS 并行探索/审查（`32C`, `32I`, `32J`, `32R`, `32F1`, `32F2`）及两路跨平台独立对抗审查（`32R-1` Codex `gpt-6.3-astra` `high` 审查 `32A+32E`；`32R-2` Claude `claude-opus-5-6` `high` 审查 `32B+32C+32D`）。全部拦截与修补记录如下：

1. **拦截 `Round 32R` 笔记常数项笔误：** 原笔记在 $n=2,u=v=1$ 反例中将 $R_{\infty,2}(1)$ 误写为 $(2s-1)b_r+1-s$（导致误判 $r=0$ 为正）；本地复算与 `32R-1` 独立核实确认为 $(2s-1)b_r-s$，在 $r=0$ 处为 $(7-33s)/19<0$，在 $r=19/12$ 两侧由 $+\infty$ 跳变为 $-\infty$，定性变号结论不变。
2. **吸收 `Round 32J` 两项关键批评：** （a）32A 鞍点行列式比界改由 Schatten 迹范数给出与 $t$ 无关的 $O_r(1)$ 界，并由 $\log(1+y^2)\le y$ 与 $(a+1)g(w)$ 将尾部净衰减裕度扩大至 $<-0.674|t|$；（b）32B 放弃无损除以 $g_M$ 的粗略设想，改立无损定理 32B.1 与精确 Smith 饱和定理 32B.2，并用奇异阵 $[[1,1],[1,1]]$ 验证。
3. **吸收 `32R-1`（Codex）四项实质修补与两项升级：** （a）采纳其独立证明的全阶定号正积分引理 32A.2，补齐有限奇数阶非零缺口（原稿仅证充分大 $v$）；（b）鞍点局部展开改用 $t=\sqrt a\,u$ 控制收敛定理，消除 $|t|\le v^{1/3}$ 处三次项 $O(1)$ 的一致展开漏洞；（c）修正尾部量纲笔误 $(a+1)g(w)\ge(\frac\pi2-\log 2)|t|$ 与 32A 对照精确表述；（d）将 32E 升级为全素数精确充要判据 32E.2，并将 $(11,33),(5,7)$ 准确归类为“必要性反例”，补充等号见证 $(11,22),(5,6)$。
4. **吸收 `32R-2`（Claude）两项精确化修补：** （a）32B.3 补充由定理 32B.1 本身推出的双侧高度估计 $\log H(M_N)=\log N!+O_m(N)$，使紧致性表述精确落到 $\alpha+\beta\ge d$；（b）32D.2 明确写出 $B_{N(n)}$ 逐点次线性亏损一致小于 $\varepsilon X/4$，再由 $A_n,H_{\lfloor n/p\rfloor}$ 总权重 $O(X^{5/3})$ 得出 $O_\varepsilon(X^{2/3})$ 例外计数。

### 文献优先权初筛（规则第 36 条）

* **已知理论/基础框架：** 双点 Hermite–Padé 与多重正交多项式逼近 $\gamma,\delta$（Aptekarev 2009、Rivoal 2012、Van Assche–Wolfs 2025）、Euler 阶乘级数 $p$-进非消失与标量/多点界（BCY 2004、Matala-aho–Zudilin 2017/2018、Seppälä 2018、Ernvall-Hytönen 等 2021）、调和数 $p$-进同余（Wolstenholme、Eswarathasan–Levine）。
* **本仓库内候选原创结果（未经外部同行评审与国际优先权确认）：** 定理 32A.1–32A.4（平衡双点混合 $E/\text{Э}$ Padé 的反对称 Lagrange 归约、上升阶乘正积分全阶定号与实端发散障碍）、定理 32B.1–32B.3（无损有限精度秩不等式、Smith 饱和精化与 $A_N$ 任意 $c$ 行可达族）、定理 32D.1–32D.2（超线性 $1\le\beta<4/3$ 与无原像重数限制的 $o(n/\log n)$ 障碍），以及定理 32E.1–32E.2（Aptekarev 序列全素数普适基底数位同余律及精确充要判据）。

### 可复现有限检验

[check32.py](check32.py) 与 [check32.txt](check32.txt) 已纳入 `python replay.py lifting`（全仓共 **59** 项复算入口），覆盖 32A 平衡（$v\le 10$，含正积分引理 32A.2 35 位核验与 $(v!)^2$ 整除）、非平衡（$u+v=10$）、四目标对照与 $r=19/12$ 变号；32B $m=1,2$ 辅助阵、可达族与 Smith 饱和；32C 50 位多点恒等式与 $p$-进半径；32D 模零点、逐点 $B_N$ 界与 $N=\lfloor n^{5/4}\rfloor$；32E 全部素数 $2\le p\le n\le 120$ 普适同余、充要判据、必要性反例与等号见证；及 32F 核检验。有限验证仅检验指定样例，不替代正文渐近证明；所有内容均为内部研究草稿，欧拉常数无理性与超越性仍未解决。
