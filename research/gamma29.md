> 中文 | [English](en/gamma29.md)

# Round 29 — Overlapping Scales, Arithmetic Cancellation & Global Rigidity

**未证明 $\gamma$ 无理或超越。** 本轮沿“重叠尺度与算术消元”（`29A–29E`）与“算术微分方程及非线性全局刚性”（`29F–29G`）两条主线并行推进，辅以跨模型对抗审查（`29H`）与双干净室严格零历史隔离探索（`29I`）。计划投入比例 `29A/B/C/D/E/F/G/H/I = 16/14/12/12/10/12/8/8/8%`，不代表实际计费比例。文中每项结论严格标明五类分级（**已证定理 / 条件性定理 / 研究猜想 / 数值证据 / 反例或障碍**）；所有渐近定理均依赖正文证明（用到素数定理处明示），[check29.py](check29.py) 与 [check29.txt](check29.txt) 仅作有限验证。未主张未经文献穷尽核验的国际优先权。

**依赖声明（规则 35）：** `29B` 与 `29C` 使用 [第 27 轮](gamma27.md) 的 $R^{(p)}_{h,d}$ 定义与两层展开及 [第 28 轮](gamma28.md) 的素数区间判据；`29F` 的单实例反向提升等价依赖 [第 26 轮定理 26A.1](gamma26.md)（非混合商定理）；`29G` 使用 [第 28 轮 28D](gamma28.md) 关于 $G(z)=\sum_{h\ge1}S_{p^h}z^h$ 的全平面亚纯延拓与极点留数公式；`29A`、`29D`、`29E` 与 `29I` 逻辑自包含。外部引用包括 Binet 积分公式、Minkowski 凸体定理、Beukers（2006）精细 Siegel–Shidlovskii 定理、Fischler–Rivoal（2024，`arXiv:2301.13518` / `arXiv:2301.01158`）与 Van Assche–Wolfs（2025，`arXiv:2404.09799v3`）。

---

## 一、29A：非几何重叠尺度、次线性 $\log q=o(M)$ 与隐式有效尺度障碍

设 $2\le n_1=N<n_2<\cdots<n_k=M$ 为整数，$a_i\in\mathbb Z$ 满足
$$
A:=\sum_{i=1}^k a_i\ne0,\qquad \prod_{i=1}^k n_i^{a_i}=1\ \Bigl(\Longleftrightarrow \sum_{i=1}^k a_i\log n_i=0\Bigr),\qquad H:=\sum_{i=1}^k|a_i|,
$$
记 $T=\sum_{i=1}^k a_i H_{n_i-1}$、$q=\operatorname{den}(T)$（既约正分母）、$E=|T-A\gamma|$。定义阶梯函数 $W(x)=\sum_{i:n_i>x}a_i$（$W(0)=A,\ W(M)=0$）。

### 1.1 Abel 表示、短区间 LCM 上界与次线性 $\log q=o(M)$ 构造【已证定理】

由分部求和与 Binet 积分直接得精确恒等式
$$
T=\sum_{m=1}^{M-1}\frac{W(m)}{m},\qquad \int_1^M\frac{W(x)}{x}\,dx=0,\qquad
|T-A\gamma|\le\frac12\left|\sum_{i=1}^k\frac{a_i}{n_i}\right|+\frac{H}{12N^2}.
$$
对任意短区间 $[x-\ell+1,x]$（$1\le\ell\le x$），将素数分为 $p\le\ell$（贡献至多 $\pi(\ell)\log x$）与 $p>\ell$（整除 $\binom{x}{\ell}$，贡献至多 $\ell\log(ex/\ell)$），得统一上界
$$
\log\operatorname{lcm}(x-\ell+1,\ldots,x)\le \ell\log\frac{ex}{\ell}+\pi(\ell)\log x.
$$
由此构造出四类严格满足 $\prod n_i^{a_i}=1,\ A\ne0,\ T-A\gamma\to0$ 且 $\log q=o(M)$ 的非几何重叠尺度族（打破第 28 轮固定底几何尺度的 $2/3$ 下界）：

1. **光滑幂偶极 $(2^a,3^b)$**：取 $\log_2 3$ 的连分数渐近分数 $a/b$ 使 $\delta=|2^a-3^b|\ll M/\log M$，配低层 $2^u,3^v$（$u=\lfloor a/3\rfloor,\ v=\lfloor b/2\rfloor$）及清分母因子 $C=O((\log M)^2)$，令 $W$ 在 $[n_2,n_3)$ 恒为零。则 $N\gg M^{1/3}$、$E=O((\log M)^2 M^{-1/3})\to0$，由短区间 LCM 上界得 $\log q=O(M\log\log M/\log M)=o(M)$。
2. **Pell 偶极**：对 $x^2-2y^2=1$，原稿直接取底层 $n_1=2$ 会留下常数误差 $1-\log 2-\gamma\ne0$【反例或障碍】；将其替换为变参数 $D\to\infty$ 的 $x^2-Dy^2=1$（或将 $H_1$ 替换为 $hH_{2^h-1}-(h-1)H_{2^{h+1}-1}$，$2^h\sim x$），得 $A=1$、$E\to0$ 且由 Chebyshev $\psi(x)\sim x$ 得 $\log q=O(\sqrt M)$。同理，三次恒等式 $x^3-1=(x-1)(x^2+x+1)$ 给出 $A=-1,H=7,N=x-1,M=x^3$、$\log q=O(M^{2/3})$。
3. **平方偶极加低层组合（任意慢次线性）**：设 $T_\square=H_{x-2}-2H_{x-1}+H_x-H_{x^2-2}+H_{x^2-1}=-\frac{1}{x(x^2-1)}$，再加 $T_0=H_{t-1}+H_t-H_{w-1}$（$w=t(t+1),\ x>w+2$）。合并得 $A=1,\ H=9,\ N=t,\ M=x^2$，满足 $E=O(1/t)\to0$ 且 $q\mid\operatorname{lcm}(1,\dots,w-1)\cdot x(x^2-1)$，从而 $\log q\le\psi(w-1)+O(\log x)=O(t^2+\log x)$。取 $t=\lfloor(\log x)^2\rfloor$ 即得 $\log q=O((\log M)^4)=o(M^\varepsilon)$，可慢于 $M$ 的任意正幂。

### 1.2 隐式有效尺度障碍与普适下界【已证定理 / 反例或障碍】

上述构造揭示一个关键陷阱：**$\log q=o(M)$ 本身不等于真正的丢番图收益**。在平方偶极构造中，仅靠顶部偶极即可将最高尺度 $M=x^2$ 任意拉大，但误差与分母均受控于低层有效尺度 $N=t$（素数 $\ell\in(w/2,w)$ 除 $O(\log x)$ 例外外均整除 $q$，故 $\log q\ge c N^2$）。更一般地，我们对任意无对数调和线性型证明如下有效尺度下界（将原稿 $M<2N$ 的窄窗口推广至 $M=o(N^{3/2})$）：

**定理 29A.1（有效尺度普适分母下界）【已证定理】** 设 $T=\sum_{i=1}^k a_i H_{n_i-1}$ 满足 $\sum a_i\log n_i=0,\ A\ne0,\ N\ge2,\ M\ge32$（因 $e^{6\gamma}\approx31.92<32$）。定义有效尺度
$$
X:=\min\!\left(\frac{N}{2},\ \frac{|A|\log M}{6H}N\right).
$$
1. 对任意素数 $\ell\in(\sqrt M,X]$，令 $m_i=\lfloor(n_i-1)/\ell\rfloor$，由 $n_i/\ell-1\le m_i<n_i/\ell$ 及 $n_i/\ell\ge2$ 得 $|H_{m_i}-(\log n_i-\log\ell+\gamma)|<2\ell/N$，进而 $|F(\ell)-A(\gamma-\log\ell)|\le 2\ell H/N<\frac13|A|\log M<|A|(\log\ell-\gamma)$，故精确有理余数 $F(\ell)=\sum_{i=1}^k a_i H_{m_i}\ne0$ 且与 $-A$ 同号。
2. 任取固定 $\alpha\in(0,1/2)$，只要 $\alpha X>\sqrt M$，记 $J_\alpha:=\lfloor M/(\alpha X)\rfloor$，则对一切素数 $\ell\in(\alpha X,X]$ 均有 $\ell>\sqrt M$ 且 $\ell>J_\alpha$（故 $\gcd(\ell,\Lambda_{J_\alpha})=1$）。由于 $(m_1(\ell),\dots,m_k(\ell))$ 在 $(\alpha X,X]$ 上至多跳变 $kJ_\alpha$ 次，全部清分母后的非零整数 $B_r=\Lambda_{J_\alpha}F(\ell)$ 满足 $\log|B_r|\le\psi(J_\alpha)+\log H+\log(1+\log J_\alpha)$，从而该区间内不整除 $q$ 的例外素数总对数权重至多为 $(kJ_\alpha+1)(\psi(J_\alpha)+\log H+\log(1+\log J_\alpha))$。
3. 沿任意满足 $kM^2=o(X^3)$ 且 $kM\log H=o(X^2)$ 的族，先固定 $\alpha$ 令 $M\to\infty$ 再令 $\alpha\to0^+$，由素数定理得一般有效尺度下界
$$
\log\operatorname{den}(T)\ge (1-o(1))X.
$$
当进一步满足 $H/|A|=O(\log M)$（从而 $X\asymp N$；例如 $k$ 固定、$H/|A|=O(\log M)$、$M=o(N^{3/2})$ 且 $\log H=o(\sqrt N)$）时，方可推出 $\log\operatorname{den}(T)=\Omega(N)$（第 30 轮顺手订正表述：一般情形的直接下界是对 $X$ 而言，保留 $H/|A|=O(\log M)$ 才得 $\Omega(N)$）。
*高度假设不可或缺（`29H-2` 整倍缩放反例）【反例或障碍】：* 仅设 $H/|A|=O(\log M)$ 与 $M=o(N^{3/2})$ 不足以推出 $\Omega(N)$。取 $T_0=6H_{r^5-1}-5H_{r^6-1}$、$d=\operatorname{den}(T_0)$ 并置 $(a_1,a_2)=(6d,-5d)$，则 $k=2,A=d,H/|A|=11,M=N^{6/5}=o(N^{3/2}),X=\Omega(N)$ 全部成立，却有 $T=dT_0\in\mathbb Z$、$\log\operatorname{den}(T)=0$！此反例（已在 [check29.py](check29.py) 验证）表明显式高度控制 $kM\log H=o(X^2)$ 不可省略。在满足高度控制的 $M\asymp N$ 重叠尺度下，分母对数与解析尺度 $N$ 仍保持线性关系，无法仅凭重排尺度令 $q|T-A\gamma|\to0$。

---

## 二、29B：素数区间消元的 Möbius 算子理论、无条件 $C_3^{(3)}=163/180$ 与全维下界

### 2.1 连续极限、Möbius 反演与 Mellin 恒等式【已证定理】

记 $r_i=n_i/M\in(0,1]$，定义 $w(t)=\sum_{r_i>t}a_i$（$t\in(0,1]$）及区间算子 $(\mathcal M w)(x)=f(x)=\sum_{j=1}^{\lfloor 1/x\rfloor}w(jx)/j$。对一切 $x\in(0,1]$ 与 $\operatorname{Re}s>0$，精确成立
$$
w(x)=\sum_{d=1}^{\lfloor 1/x\rfloor}\frac{\mu(d)}{d}f(dx),\qquad
\int_0^1 x^{s-1}f(x)\,dx=\zeta(s+1)\int_0^1 u^{s-1}w(u)\,du.
$$
此外，对任意尺度配置，首跨原子带构成阶梯型下三角系统（对角元恒为 $1$），故任意 $k$ 个不同尺度至少对应 $k$ 个线性无关的原子消元向量。

### 2.2 几何族 $T_{h,k}=\sum_{j=0}^{k-1}a_j R^{(p)}_{h-j,1}$ 的全维一致下界与无条件 $C_3^{(3)}=163/180$【已证定理】

> **勘误拦截说明：** `29B` 初稿将第 27–28 轮的 $R^{(p)}_{h-j,1}$ 误替换为普通调和数 $H_{3^{h+1-j}-1}$（丢失对数消去与单位调和和 $U_p$），且将 $C_3=163/180$ 置于未证的非退化假设 `ND_3` 之下（无条件仅得 $29/36$）。下文针对真正的第 27–28 轮族给出**完全无条件**证明，并同时发现精确的**双胞胎区间碰撞**反例，否定了朴素的全局 `ND_k` 猜想。

固定奇素数 $p\ge3$ 与维数 $k\ge1$，考虑 $T_{h,k}=\sum_{j=0}^{k-1}a_j R^{(p)}_{h-j,1}$（$M=p^{h+1},\ a_0\ne0,\ A=\sum a_j\ne0,\ \log(2+\sum|a_j|)=o(M)$），令 $U_p(K)=\sum_{1\le i\le K,\,p\nmid i}1/i$、$K_r=\lfloor K/p^r\rfloor$。合并同层后，在 $K=\lfloor(M-1)/\ell\rfloor$ 处有
$$
\ell T_{h,k}\equiv \frac{p}{p-1}a_0 b\,F_K\pmod\ell,\qquad
F_K=-U_p(K)+\sum_{r=1}^k D_r U_p(K_r),
$$
其中 $b=h+\frac{1}{p-1}$，$y_j=a_j/a_0$，且满足精确总和恒等式 $\sum_{r=1}^k D_r=1+\frac{A/a_0}{b}$。按第 28 轮截断论证得 $\frac{\log\operatorname{den}T_{h,k}}{M}=1-\sum_{K\ge1:F_K=0}\frac{1}{K(K+1)}+o(1)$。定义最优渐近常数 $C_k^{(p)}:=\inf\liminf_{h\to\infty}\frac{\log\operatorname{den}T_{h,k}}{M}$。

**定理 29B.1（全维一致 $p$-元组下界与 $p=3$ 精确围捕）【已证定理】**
1. 对任意奇素数 $p\ge3$ 与任意固定 $k\ge1$：对每个 $J\ge1$，在 $p$-元组 $\{pJ,\dots,pJ+p-1\}$ 上所有 $K_r$（$r\ge1$）均恒定，而 $U_p(K)$ 严格递增，故每组至多消去一个 $K$（且 $1\le K<p$ 永不消去）。因此
$$
C_k^{(p)}\ge 1-\sum_{J=1}^{\infty}\frac{1}{pJ(pJ+1)}
=1-\frac{\psi(1+1/p)+\gamma}{p}=1-\frac{\pi^2}{6p^2}+O(p^{-3}).
$$
对 $p=3$ 立即将第 28 轮的 $2/3$ 下界无条件提升至 $1-\frac{\psi(4/3)+\gamma}{3}=\frac{\pi}{6\sqrt 3}+\frac{\log 3}{2}\approx0.851606$。
2. 对 $p=3$，精确有理穷举（[check29.py](check29.py)）验证以下**条件性**唯一消元性质：（a）$\{3..8\}$ 上 6 个比值 $U_3(K)/U_3(K_1)$ 两两互异；（b）**给定**任一首零点 $K_1\in\{3..8\}$ 后，$\{9..26\}$ 上 18 个 $D_2$ 值两两互异（且当 $K_1=3$ 时全非零）；（c）**给定** $K_1=3$ 与任一 $K_2\in\{9..26\}$ 后，$\{27..80\}$ 上 54 个 $D_3$ 值两两互异（因 $K_4=0$ 对一切 $k\ge1$ 统一成立）。记尾和 $T_j:=\sum_{J\ge j}\frac{1}{3J(3J+1)}$，按首零点与次零点作穷尽四分情况：
   - 情况 1（$\{3..8\}$ 无零点）：损失 $\le T_3\approx0.041251$；
   - 情况 2（首零点 $K_1\in\{4..8\}$）：损失 $\le\frac{1}{20}+T_3\approx0.091251$；
   - 情况 3（$K_1=3$ 且存在零点 $K_2\in\{9..26\}$）：由 (b)(c) 至多消去一个 $K_2$ 与一个 $K_3\in\{27..80\}$，损失 $\le\frac1{12}+\frac1{90}+\frac1{756}+T_{27}\approx0.09993343$；
   - 情况 4（$K_1=3$ 且 $\{9..26\}$ 无零点）：仅用 $J\ge9$ 逐三元组界即得损失 $\le\frac1{12}+T_9\approx0.096141<0.09993343$。
   四情况合并对一切 $k\ge1$ 无条件夹逼：
$$
0.90006657<1-\frac1{12}-\frac1{90}-\frac1{756}-T_{27}
\le C_k^{(3)}\le 1-\sum_{j=1}^{k-1}\frac{1}{3^j(3^j+1)},
$$
特别地 $\lim_{k\to\infty}C_k^{(3)}\in[0.900066,\,0.904063]$，彻底排除同底相邻层随维数增加令常数趋于零的可能。*(注：`29H-2` 指出，若不以 $\{3..8\}$ 存在首零点为前提，孤立宣称“$\{9..26\}$ 至多一个零点”是**错误**的——显式反例 $D_1=42/55,\ D_2=3303/3080$ 可使 $F_9=F_{12}=0$ 同时成立且 $A/a_0=\frac{1233b}{3080(b-2)}\ne0$，已在 [check29.py](check29.py) 验证；上述条件四分情况严格绕开此反例。)*

**定理 29B.2（无条件精确值 $C_3^{(3)}=163/180$）【已证定理】**
当 $p=3,\ k=3$ 时，无须任何非退化假设，精确有
$$
C_3^{(3)}=1-\frac{1}{12}-\frac{1}{90}=\frac{163}{180}\approx0.905556.
$$
*证明要点：* 显式上界由 $D_1=3/2,\ D_2=-9/280$ 实现，给出 $y_1=\frac{2-b}{2(b-1)},\ y_2=\frac{b(271-131b)}{280(b-2)(b-1)}$ 及 $A/a_0=\frac{9b}{280(b-2)}\ne0$，清分母得整系数 $a_0,a_1,a_2$（对数高度 $O(\log h)=o(M)$），精确消去 $K=3,9$ 且 $D_3(b)$ 严格单射从而对充分大 $h$ 不再持续消去任何固定 $K\ge27$。下界分四种穷尽情形：（i）$\{3..8\}$ 无零点，总损失 $\le\sum_{J\ge3}\frac1{3J(3J+1)}<0.0413<\frac{17}{180}$；（ii）$K_1\in\{4..8\}$ 为零，总损失 $\le\frac1{20}+\sum_{J\ge3}\frac1{3J(3J+1)}<0.0913<\frac{17}{180}$；（iii）$K_1=3$ 且某 $K_2\in\{9..26\}$ 为零，则精确恒等式 $A/a_0=-bD_2/(b-2)$ 及 $A\ne0$ 强制 $D_2\ne0$，从而 $D_3(b)=\frac{1+D_2-b(D_2+1/2)}{b-2}$ 严格单射，任意固定 $K\ge27$ 不能持续为零，极限损失恰为 $\frac1{12}+\frac1{K_2(K_2+1)}\le\frac{17}{180}$；（iv）$K_1=3$ 且 $\{9..26\}$ 无零点，则 $\{27..35\}$ 上解出 $y_2=R_K(b)=-P_K(b)/Q_K(b)$，其中 $Q_K(b)=2-b/2\ne0$（$h\ge4$），9 个有理函数 $R_{27}(b),\dots,R_{35}(b)$ 两两互异，故充分大 $h$ 时 $\{27..35\}$ 至多消去 1 个，总损失 $\le\frac1{12}+\frac1{756}+\sum_{J\ge12}\frac1{3J(3J+1)}<\frac1{12}+\frac1{90}=\frac{17}{180}$。$\square$

**定理 29B.3（精确双胞胎区间碰撞）【反例或障碍】**
对 $U_p$ 与 $k$ 层几何族，凡 $p^{k+1}\mid K$，因 $p\mid K$ 有 $U_p(K-1)=U_p(K)$ 且对所有 $1\le r\le k$ 均有 $p\mid\lfloor K/p^r\rfloor$ 故 $U_p(\lfloor(K-1)/p^r\rfloor)=U_p(\lfloor K/p^r\rfloor)$，于是 $F_{K-1}\equiv F_K$ 恒等（例如 $p=3$ 时 $k=2$ 有 $F_{26}\equiv F_{27}$，$k=3$ 有 $F_{80}\equiv F_{81},\ F_{161}\equiv F_{162}$）。这说明两相邻三元组端点可在特定 $b$ 处同时消失，否证了全局非碰撞猜想，但因每个固定碰撞对仅对应有限个 $b$（或单射轨道），并不破坏 28C 的 $11/12$ 与上述无条件 $C_3^{(3)}=163/180$。

---

## 三、29C：不同素数底数的重叠逼近、精准限值 $1/p$ 与修正三底数级联

### 3.1 双底数精准限值 $1/p$ 与实端非抵消【已证定理】

固定奇素数 $3\le p<q$，取 $M_p=p^{h+1}\sim q^{k+1}=M_q$ 满足 $\delta=|M_p-M_q|=O(M/\log M)$（连分数逼近 $\log q/\log p$）。设 $T=a R^{(p)}_{h,1}+c R^{(q)}_{k,1}$，并施加精确顶层消元
$$
a\frac{p}{p-1}b_p+c\frac{q}{q-1}b_q=0\qquad\Bigl(b_p=h+\frac1{p-1},\ b_q=k+\frac1{q-1}\Bigr).
$$
1. **渐近自动目标非零与对齐边界说明**：因 $f(x)=\frac{x}{(x-1)\log x}$ 在 $x>1$ 严格递减，沿 $M_p\sim M_q\sim M\to\infty$ 有 $\frac{p}{p-1}b_p=(f(p)+o(1))\log M>\frac{q}{q-1}b_q$，故对充分大 $M$ 自动有 $A=a+c\ne0$（属渐近结论，不排除极小有限层偶合）。对 $\ell\in(M/p,\min(M_p,M_q))$，凡满足对齐条件 $\lfloor(M_p-1)/\ell\rfloor=\lfloor(M_q-1)/\ell\rfloor$ 的素数全部精确消去；非对齐窄带（如 $M_3=729,M_5=625$ 时的 $\ell=313$）按短区间 LCM 界总权重为 $O(\delta\log(M/\delta))=o(M)$。
2. **步进单调性完整证明与精确极限 $1/p$**：合并同层后，在 $K=\lfloor M/\ell\rfloor\ge p$ 处归一化极限余数为 $-B_K=\Phi_p(K)-\Phi_q(K)$，其中 $\Phi_r(K)=(1+\frac1r)H_{\lfloor K/r\rfloor}-\frac1r H_{\lfloor K/r^2\rfloor}$。对任意整数 $r\ge3$ 与 $K\ge r$，记 $m=\lfloor K/r\rfloor,n=\lfloor K/(r+1)\rfloor,c=\lfloor K/r^2\rfloor,d=\lfloor K/(r+1)^2\rfloor$，由精确恒等式
$$
r\bigl(\Phi_r(K)-\Phi_{r+1}(K)\bigr)=(r+1)(H_m-H_n)-(H_c-H_d)+\frac{H_n-H_d}{r+1}
$$
分情况完整证得 $\Phi_r(K)>\Phi_{r+1}(K)$（补全了 `29H-2` 对原稿草图 $d=0,1$ 情形的严格性要求）：
   - *情形 0（$c=d$）*：若 $m>n$ 立得 $>0$；若 $m=n\ge1$ 则 $n<r\implies d=0$，故末项 $H_m/(r+1)>0$。
   - *情形 1（$d=0,c\ge1$）*：因 $r\ge3\implies(r+1)^2<2r^2$，必有 $c=1$；若 $r^2\le K<r(r+1)$ 则 $(r+1)(H_m-H_n)=\frac{r+1}{r}>1$，若 $r(r+1)\le K<(r+1)^2$ 则 $(r+1)(H_m-H_n)=1$ 而末项 $H_r/(r+1)>0$。
   - *情形 2a（$d\ge1,c>d$ 且 $x:=K/(r+1)^2\ge7$）*：由凸性积分界 $H_b-H_a\in(\log\frac{b+1}{a+1},\log\frac{b+1/2}{a+1/2})$ 得 $(r+1)(H_m-H_n)>1-\frac1x$、$H_c-H_d<\frac2r+\frac{1}{x-1/2}$，差值 $\ge 1-\frac17-\frac23-\frac2{13}=\frac{10}{273}>0$。
   - *情形 2b（$1\le x<7$ 且 $r\ge15$）*：因 $(1+1/15)^2=256/225$ 且 $d\le6$ 强制 $c=d+1$；当 $2\le d\le6$ 时 $(r+1)(H_m-H_n)-(H_c-H_d)>1-\frac{256}{225(d+1)}-\frac{1}{d+1}\ge\frac{194}{675}>0$；当 $d=1,c=2$ 时 $m\le2r+4,n\ge2r-2,m\ge n+1$，故 $(r+1)(H_m-H_n)+\frac{H_n-H_1}{r+1}\ge\frac{r+1}{2r+4}+\frac{1}{r+1}>\frac12=H_2-H_1$。
   - *情形 2c（$3\le r\le14$ 且 $r\le K<7(r+1)^2\le1575$）*：全部有限情形由 [check29.py](check29.py) 以精确有理数穷举验证。
   由此按步进叠加得 $-B_K=\Phi_p(K)-\Phi_q(K)>0$ 对全部 $3\le p<q,\ K\ge p$ 一致成立，严格证得精确极限
$$
\lim_{M\to\infty}\frac{\log\operatorname{den}\bigl(aR^{(p)}_{h,1}+cR^{(q)}_{k,1}\bigr)}{M}=\frac{1}{p}\qquad(3\le p<q).
$$
取 $p=3,q=5$ 即达 $1/3$，大幅突破同底的 $11/12$ 与 $2/3$ 下界。
3. **实端误差主项严格非零**：令 $A>0$（即 $a<0<c$），由第 27 轮展开 $R^{(p)}_{h,1}-\gamma\sim\frac{p^3(1-p^{-2})b_p}{12M_p^2}=\frac{p(p^2-1)b_p}{12M_p^2}$（第 30 轮补全原稿漏写的因子 $1-p^{-2}$）与顶层消元式 $|a|\frac{p}{p-1}b_p=|c|\frac{q}{q-1}b_q$ 得精确比值 $|a|E_p/(|c|E_q)\sim\frac{(p-1)^2(p+1)}{(q-1)^2(q+1)}<1$，故 $T-A\gamma\sim\frac{|a|b_p}{12M^2}\frac{p}{p-1}[(q-1)^2(q+1)-(p-1)^2(p+1)]>0$ 恒有确切非零主项 $\Theta((\log M)^2/M^2)$（对任意固定深度 $d,e$ 亦然）。仅由分母一阶渐近 $\log\operatorname{den}(T)=\frac Mp+o(M)$ 直接推出 $\log(\operatorname{den}(T)|T-A\gamma|)=\frac Mp+o(M)\to+\infty$（第 30 轮订正：更精细的 $-2\log M+O(\log\log M)$ 余项尚需分母二阶误差界）【反例或障碍】。

### 3.2 修正三底数级联与多底数树 $\inf=0$ 的算术障碍【已证定理 / 反例或障碍】

> **勘误拦截说明：** `29C` 初稿 §3.1 误写三底数消元式为 $a_p Q_p-a_r A_r=0$ 并给出残余尺 $1/\min(q,pr)$（声称 $(3,11,5)$ 可达 $1/11$）。事实上，因 $S^{(p)}_M=H_{M-1}-\frac1p H_{M/p-1}$，展开到普通调和数时 $R^{(p)}_{h,1}$ 在 $H_{M/p-1}$ 层的真实系数为 $Q_p+\frac1p A_p$（而非 $Q_p$），且自身仍留存 $M/p^2$ 层（系数 $-\frac{p}{p-1}\frac{1+b_p}{p}=-\frac{1+b_p}{p-1}\ne0$）。

修正后的三底数方程为 $a_p A_p+a_q A_q=0$、$a_p(Q_p+\frac1p A_p)-a_r A_r=0$，其真实最大残余层为 $\max(\frac1q,\frac1{p^2},\frac1{pr})=\frac{1}{\min(q,p^2,pr)}$，按清分母上界严格给出
$$
\limsup_{M\to\infty}\frac{\log\operatorname{den}(T)}{M}\le\frac{1}{\min(q,p^2,pr)}
$$
（对 $(3,7,5)$ 上界为 $1/7$，并在 [check29.py](check29.py) 对 $M_3=3^9,M_7=7^5,M_5=5^5$ 验证对齐素数全消；对 $(3,11,5)$ 仅能控至 $1/9$ 而非 $1/11$。按 `29H-2` 审定：精确下界等号尚需三底数低层区间非零剖面定理，此处不作无条件等号宣称）。进一步构造 $s$-底数二叉树级联并利用 Kronecker 定理（因 $\{\log p_i\}$ 在 $\mathbb Q$ 上线性无关）对齐各节点，虽可证
$$
\inf_{\text{有限多底数级联}}\limsup_{M\to\infty}\frac{\log\operatorname{den}(T)}{M}=0,
$$
但每棵树的残余叶尺度 $N_*$ 满足其父顶尺度 $N_i\le N_*^2$，导致误差下界 $|T-A\gamma|\gg N_*^{-4}$ 与深度权重清分母高度 $\prod_{i=1}^{d-1}(p^{2i}-1)\sim p^{d(d-1)}$ 共同阻断，全部严格受控机制下依然有 $\operatorname{den}(T)|T-A\gamma|\to+\infty$。

---

## 四、29D：整数格、Smith 正规形与模素数同余消元阈值

将所有精确线性约束（对数消去、矩消去、精确区间消去）合并为本原整行矩阵 $B\in\mathbb Z^{r_{\mathrm{lin}}\times k}$，其核格 $\mathcal L=\ker_{\mathbb Z}B$ 秩为 $m=k-r_{\mathrm{lin}}$，Smith 正规形给出精确欧氏余体积 $V_L=\sqrt{\det(BB^T)}$，$h_{\mathrm{lin}}=\log V_L$。对素数集 $P\subset(\sqrt M,M-1]$（按 `29H-2` 边界订正：须排除 $\ell=M$，因其不整除 $\operatorname{lcm}(1,\dots,M-1)$，如 $M=5,H_4=25/12$），模消元条件 $F_\ell(a)\equiv0\pmod\ell$（即 $v_\ell(T(a))\ge0$）严格弱于有理等式 $F_\ell(a)=0$。

**定理 29D.1（CRT 指标、Minkowski 上界与精确收益阈值）【已证定理】**
1. 记活跃素数总对数权重 $W_{\mathrm{ind}}=\sum_{\ell\in P,\ \bar\phi_\ell\ne0}\log\ell$，则 $[\mathcal L:\mathcal L_P]=e^{W_{\mathrm{ind}}}$，Minkowski 凸体定理保证存在非零 $a\in\mathcal L_P$ 满足
$$
\log\|a\|_\infty\le\frac{W_{\mathrm{ind}}+h_{\mathrm{lin}}}{m}+\log C_m,\qquad C_m=2V_m^{-1/m}\sim\sqrt{\frac{2m}{\pi e}}.
$$
2. 记 $E_{\mathrm{analytic}}=(2d+2)\log N-\log(kC_d)$，当 $m\ge2$、全部 $\ell\in P$ 活跃（$W_P=W_{\mathrm{ind}}$）且 $A(a)\ne0$ 时，清分母产物上界 $\psi(M-1)-W_P+\frac{W_{\mathrm{ind}}+h_{\mathrm{lin}}}{m}+\log C_m-E_{\mathrm{analytic}}$ 为负当且仅当
$$
W_P>\frac{m}{m-1}\left(\psi(M-1)-E_{\mathrm{analytic}}+\frac{h_{\mathrm{lin}}}{m}+\log C_m\right)\qquad(m\ge2).
$$
当 $m=1$ 时，$W_P$ 项精确抵消（净收益为零）；存在非活跃素数时须保留分离形式 $W_{\mathrm{ind}}/m-W_P$。
3. **三类显式障碍【反例或障碍】**：
   - *普适清分母 LCM 上界中的 $2\sqrt M$ 素数幂残余*：即便消去 $(\sqrt M,M-1]$ 内全部一阶素数（$W_{\max}=\vartheta(M-1)-\vartheta(\sqrt M)$），素数幂贡献在通用上界 $\psi(M-1)$ 中仍留存 $\psi(M-1)-W_{\max}(M)\sim 2\sqrt M$（属通用 LCM 上界残余，非逐向量既约分母下界），故一切固定或慢增长 $k$（$E=O(\log M)$）在 Minkowski 上界下必败。
   - *稠密调和格 $\Lambda_M$ 的 Hadamard 矩惩罚*：当 $n_i=1,\dots,M$ 时 $m=M-\pi(M)-(d+1)$，但本原矩行 Hadamard 高度上界为 $\sigma_d\psi(M)\sim d^2M$，除以 $m$ 产生 $d^2$ 惩罚，远超解析收益 $O(d\log M)$（实际 Gram 行列式能否大幅低于 Hadamard 界列为【研究猜想 / 开放问题】）。
   - *模同余配短向量高度强制 $A=0$ 坍塌*：若 $n_i\in(U,M]$（$U>M/2$）且 $P\subset(M/2,U)$，则全部下取整为 $1$，故 $F_\ell(a)=A(a)\equiv0\pmod\ell$ 仅强制 $e^{W_P}\mid A(a)$；联立短向量高度条件 $\|a\|_\infty\le R:=C_m\exp((W_{\mathrm{ind}}+h_{\mathrm{lin}})/m)$ 与严格不等式 $kR<e^{W_P}$ 后，因 $|A(a)|\le kR<e^{W_P}$，方强制 Minkowski 向量坍塌至 $A(a)=0$。

小维实例均已在 [check29.py](check29.py) 验证：$n=(2,3,4,6)$ 上模 $P=\{3,5\}$ 避免精确消元零坍塌并给出 $T=-3/4$；$b=13$ 处模高度 $1$ 严格优于精确高度 $2$；在 $R_5,R_4$ 上对 $K=3,4$ 全部 19 个素数做 CRT + 二维 Gauss 约化实现 0/19 残留但系数按 $\sqrt{\prod\ell}$ 放大。

---

## 五、29E：解析消元与算术消元的兼容性与精确账本

对满足 $\sum a_i\log n_i=0$ 的调和线性型，记 $K(u)=\sum_i\frac{a_i}{u+n_i^2}$、$B=\sum_i\frac{a_i}{n_i}$、$\mu_r=\sum_i\frac{a_i}{n_i^{2r}}$，Binet 精确公式为 $T-A\gamma=-B/2-2\int_0^\infty K(t^2)\frac{t\,dt}{e^{2\pi t}-1}$。

**定理 29E.1（精确 $W$-字典、收益账本与兼容性反例）【已证定理 / 反例或障碍】**
1. **统一 $W$-字典**：同一阶梯函数 $W(m)$ 同时决定 $T=\sum\frac{W(m)}{m}$、$K(u)=\frac{A}{u+1}-\sum_{m=1}^{M-1}W(m)\frac{2m+1}{(u+m^2)(u+(m+1)^2)}$、$\mu_r$ 及素数带余数 $F(\ell)=\sum_{1\le s\le(M-1)/\ell}\frac{W(\ell s)}{s}$；三者之间不存在纯代数蕴涵。
2. **精确收益账本与标量缩放不变性**：记 $D=\operatorname{den}(T)$、$\Delta=\log L_M-\log D\ge0$，则 $G_D:=-\log|T-A\gamma|-\log D=G_{L_M}+\Delta$。对任意非零整数 $c$，标量倍乘满足
$$
\operatorname{den}(cT)\,|cT-cAx|=\frac{|c|}{\gcd(D,c)}\,D|T-Ax|\ge D|T-Ax|,
$$
故强行倍乘清分母不产生任何净丢番图收益。
3. **三性质共存显式反例**：取 $T=-7H_0+32H_1-16H_3=\frac83$（$n=(1,2,4),\ A=9,\ 32\log2-16\log4=0$），有 $K(u)=\frac{9u(u+36)}{(u+1)(u+4)(u+16)}>0$（$u>0$）、$\mu_1=0$ 且 $3T=8\in\mathbb Z$（完全整化），证伪“正核+矩消去+分母消去必然代数不相容”的朴素猜想。同时，若将两正核直接相加（$a,c>0,B_p=B_q=0$），解析指数满足 $|T-A\gamma|=\exp(-\min(E_p,E_q)+o(1))$，受制于较弱指数而非叠加。
4. **经典特殊核对照【反例或障碍】**：Aptekarev、Rivoal、Hessami Pilehrood 与 Van Assche–Wolfs 核的逼近质量均趋于 $0$；Sondow 双重积分虽有 $d_{2n}I_n\to0$，但含对数线性型，缺口在于小数部分比较而非 Binet 核估计。

---

## 六、29F：特定混合 $E/\text{Э}$ 交点 $F_r(1)=r+\delta$ 的精确归约与定量禁行

令 $F_r(z)=e^z\operatorname{Ein}(z)-r(e^z-1)=\sum_{n\ge1}\frac{H_n-r}{n!}z^n$、$G_r(z)=r+e^zE_1(z)$（$\delta=eE_1(1)$）、$L=zD^2+(1-2z)D+(z-1)$、$h_r(z)=1+r(z-1)$。

**定理 29F.1（精确交点差、极小 3 阶算子与逻辑等价）【已证定理】**
1. 对一切 $r\in\mathbb C$，$L(F_r)=L(G_r)=h_r$ 且 $F_r(z)-G_r(z)=e^z(\log z+\gamma-r)$，故 $F_r(1)-(r+\delta)=e(\gamma-r)$。
2. $F_r$ 在 $\mathbb C(z)$ 上的极小齐次微分算子阶数恰为 $3$：$\mathcal A_r=(h_rD-r)L$。点 $z=1$ 为 $\mathcal A_r$ 的常点，$h_r=0$ 的有限非零奇点均为表观奇点，故局部正则性本身不提供任何交点障碍【反例或障碍】。
3. 对任意 $r\in\overline{\mathbb Q}$，由 Beukers（2006）应用于 $(1,e^z,e^z\operatorname{Ein}(z))$ 得 $1,e,e\operatorname{Ein}(1)$ 在 $\overline{\mathbb Q}$ 上线性无关，故 $F_r(1)$ 必为超越数。结合 [定理 26A.1](gamma26.md)（对 $\Psi_r(z)=F_r(z)-r-z^{-1}f(1/z)$ 证 $\Psi_r/(z-1)$ 永非混合），对单个固定 $r\in\overline{\mathbb Q}$ 下列命题精确等价：
   $$\mathrm{NZ}_r:\ F_r(1)\ne r+\delta \iff \gamma\ne r \iff \text{单实例 FR 猜想 1} \iff \text{单实例 FR 猜想 3}.$$
   而仅靠 FR 猜想 2 无法直接归约（因待减系数 $F_r(1)-r$ 本身为超越数，不属于猜想 2 要求的代数系数范围）【反例或障碍】。

**定理 29F.2（$E$-函数测度与 Gompertz 逼近的定量不相交）【已证定理 / 反例或障碍】**
对 $K=\mathbb Q(r),\ d=[K:\mathbb Q]$，由 3 维闭合 $E$-系统 $(1,e^z,F_r)$（Fischler–Rivoal 2024 `arXiv:2301.01158` 定理 1，一般数域指数为 $dN^d$，第 30 轮 `30F` 核验订正原稿误写的 $3d+\varepsilon$）认证的逼近指数为 $d\cdot 3^d+\varepsilon$（对照组 $1/2,\sqrt2,2^{1/3}$ 分别对应 $3+\varepsilon,18+\varepsilon,81+\varepsilon$；且对有理 $r$ 第 30 轮 `30F` 由 `arXiv:2312.12043` 进一步将单值指数收紧至精确 $2+\varepsilon$）。而 Van Assche–Wolfs（2025，`arXiv:2404.09799v3` 定理 1.3）对 $\delta$ 的多正交多项式逼近满足 $U_n=\exp(-4n^{3/4}-\frac12n^{1/2}+\frac38n^{1/4})$、$\log Q_n\sim n\log n$，其逼近质量 $r^{(II)}(n)=\frac{4+o(1)}{n^{1/4}\log n}\to0$（Aptekarev 族为 $\frac{4+o(1)}{n^{1/2}\log n}\to0$），与固定正指数存在阶差 $\exp((d\cdot 3^d+\varepsilon+o(1))n\log n)\to\infty$，无法产生矛盾。指数周期写法 $I-J=r$（$I=\operatorname{Ein}(1),J=E_1(1)$）亦仅重述同一缺口。

---

## 七、29G：非线性全局算术刚性与 $\{G(p^{2j}z)\}_{j\in\mathbb Z}$ 的代数无关性

沿用 [第 28 轮 28D](gamma28.md) 记号：固定素数 $p\ge2$、$q=p^2$、$a_p=1-1/p$，$G(z)=\sum_{h\ge1}S_{p^h}z^h$ 在全平面亚纯，除 $z=1$ 处二阶极点外，在 $z=q^k$（$k\ge1$）处具有简单极点，主部 $\frac{A_k}{1-z/q^k}$（留数 $\rho_k=-q^k A_k$），其中
$$
A_k=\frac{(p^{2k-1}-1)B_{2k}}{2k}=(-1)^{k-1}\frac{p^{2k-1}-1}{(2\pi)^{2k}}(2k-1)!\,\zeta(2k).
$$

### 7.1 偶幂移位 $\{G(p^{2j}z)\}_{j\in\mathbb Z}$ 的代数无关性【已证定理】

> **研究突破说明：** `29G` 初稿发现单极点论证会被 $z=1$ 二阶极点及 $q$-Pochhammer 函数 $F(z)=\prod_{n\ge1}(1-z/q^n)^{-1}$（满足线性方程 $(1-qz)F(qz)-F(z)=0$）击穿并撤回原证。领导模型改用 Bernoulli 留数中的 **Dirichlet 级数因子分解**，给出完全自包含且绕开 $q$-Pochhammer 反例的代数无关证明（已通过 `29H-3` 独立对抗审查）。

**定理 29G.1（$\{G(p^{2j}z)\}_{j\in\mathbb Z}$ 的代数无关性）【已证定理】**
对任意固定素数 $p\ge2$，函数族 $\{G(p^{2j}z)\}_{j\in\mathbb Z}$ 在 $\mathbb C(z)$ 上代数无关；特别地，$G(z)$ 不满足任何非平凡代数 $q$-差分方程 $P(z,G(z),G(qz),\dots,G(q^r z))=0$（$q=p^2$）。

*完整证明：* 因 $z\mapsto q^m z$ 保持 $\mathbb C(z)$，只需对非负移位 $g_j(z)=G(q^j z)$（$0\le j\le r$）证之。反设存在非零多项式 $P(z,X_0,\dots,X_r)=\sum_{\mathbf e}c_{\mathbf e}(z)X^{\mathbf e}\in\mathbb C[z,X_0,\dots,X_r]$ 使 $P(z,g_0,\dots,g_r)\equiv0$，取总次最大值 $D=\max\{|\mathbf e|:c_{\mathbf e}\not\equiv0\}\ge1$。
1. 对任意 $k\ge1$，因 $q^{k+j}\ge q\ge4>1$，$z=1$ 的二阶极点永不介入，每个 $g_j(z)$ 在 $u=1-z/q^k=0$ 处仅具简单极点 $A_{k+j}/u+O(1)$。取 $u^{-D}$ 系数为零得 $\sum_{|\mathbf e|=D}c_{\mathbf e}(q^k)\prod_{j=0}^r A_{k+j}^{e_j}=0$（$\forall k\ge1$）。
2. 代入 Euler 恒等式并消去公共非零因子 $(-1)^{(k-1)D}(2\pi)^{-2kD}((2k-1)!)^D$，得
$$
\sum_{|\mathbf e|=D}\widetilde c_{\mathbf e}(q^k)\,F_{\mathbf e}(k)\prod_{j=0}^r \zeta(2k+2j)^{e_j}=0\qquad(\forall k\ge1),
$$
其中 $\widetilde c_{\mathbf e}(X)=(-1)^{\sum je_j}(2\pi)^{-2\sum je_j}c_{\mathbf e}(X)\prod_{j=0}^r(p^{2j-1}X-1)^{e_j}\in\mathbb C[X]$（与 $c_{\mathbf e}$ 同为零或非零），$F_{\mathbf e}(k)=\prod_{j=1}^r\prod_{t=0}^{2j-1}(2k+t)^{e_j}\in\mathbb Z[k]$ 满足 $F_{\mathbf e}(k)>0$（$\forall k\ge1$）且 $\deg F_{\mathbf e}\le 2rD$。
3. 设 $d_{\max}=\max_{|\mathbf e|=D}\deg\widetilde c_{\mathbf e}$，写 $\widetilde c_{\mathbf e}(X)=\sum_{s=0}^{d_{\max}}\beta_{\mathbf e,d_{\max}-s}X^{d_{\max}-s}$，则 $E_{\max}:=\{\mathbf e:|\mathbf e|=D,\ \beta_{\mathbf e,d_{\max}}\ne0\}\ne\emptyset$。同除 $q^{d_{\max}k}=p^{2d_{\max}k}$ 并展开绝对收敛 Dirichlet 级数 $\prod_{j=0}^r\zeta(2k+2j)^{e_j}=\sum_{m\ge1}a_{\mathbf e}(m)m^{-2k}$，合并得 $\sum_{n=1}^\infty R_n(k)n^{-2k}=0$（$\forall k\ge1$），其中 $R_n(k)=\sum_{|\mathbf e|=D}\sum_{0\le s\le d_{\max},\,p^s\mid n}\beta_{\mathbf e,d_{\max}-s}a_{\mathbf e}(n/p^s)F_{\mathbf e}(k)\in\mathbb C[k]$ 满足 $\deg R_n\le 2rD$ 及 $|R_n(k)|\le C(1+k)^{2rD}n^{D-1}$。
4. **离散尾项归纳**：设 $n\ge1$ 为最小使 $R_n(k)\not\equiv0$ 之整数。对 $2k\ge D+1$，
$$
\sum_{m=n+1}^\infty m^{D-1}\left(\frac nm\right)^{2k}\le \left(\frac{n}{n+1}\right)^{2k}(n+1)^{D-1}\left(1+\frac{n+1}{2k-D}\right),
$$
乘以 $(1+k)^{2rD}$ 后随 $k\to\infty$ 指数趋零，与非零多项式 $R_n(k)$ 矛盾。故对一切 $n\ge1$ 恒有 $R_n(k)\equiv0$。
5. **无平方因子提取与 Vandermonde 反演**：对任意 $p\nmid n$，仅 $s=0$ 贡献，取 $k=1$ 得 $\sum_{\mathbf e\in E_{\max}}\gamma_{\mathbf e}a_{\mathbf e}(n)=0$，其中 $\gamma_{\mathbf e}=\beta_{\mathbf e,d_{\max}}F_{\mathbf e}(1)\ne0$。对 $M$ 个两两不同素数 $\ell_1,\dots,\ell_M\ne p$，$a_{\mathbf e}(\ell_1\cdots\ell_M)=\prod_{b=1}^M P_{\mathbf e}(\ell_b^{-2})$，其中 $P_{\mathbf e}(x)=\sum_{j=0}^r e_j x^j$ 两两互异。由素数集无穷性对 $M$ 归纳立得多元多项式 $H_M(y_1,\dots,y_M):=\sum_{\mathbf e\in E_{\max}}\gamma_{\mathbf e}\prod_{b=1}^M P_{\mathbf e}(y_b)\equiv0$。选取 $x_0\in\mathbb C$ 使 $\{P_{\mathbf e}(x_0)\}_{\mathbf e\in E_{\max}}$ 两两互异，令 $y_1=\dots=y_M=x_0$（$0\le M<|E_{\max}|$），非奇异 Vandermonde 矩阵强制 $\gamma_{\mathbf e}=0$，矛盾。$\square$

*反例绕开检验与适用边界：* 对 $q$-Pochhammer 函数 $F(z)$，$|\operatorname{Res}(F;q^k)|\asymp q^{-k(k-3)/2}$ 迅速衰减而非含 $\zeta(2k)$ 的超多项式增长，故不与定理冲突。本定理目前限定于**偶幂移位** $q=p^2$；含奇幂移位 $G(p^{2j+1}z)$ 的联合代数无关性仍属开放问题。

### 7.2 ADE 极大极点判据、双指数留数反例、平移盲视与全局乘积障碍【已证定理 / 反例或障碍】

1. **极大简单极点形式判据【已证定理】**：对微分多项式 $P(z,y,\dots,y^{(r)})$，记单项式简单极点权重 $w(M)=\sum(j+1)m_j$、最大权重 $W$ 及极大形式 $F_P(z,R)=\sum_{w(M)=W}c_M(z)(-1)^{\sum jm_j}(\prod(j!)^{m_j})R^{d(M)}$。若 $F_P\not\equiv0$，因 $\log|\rho_k|=2k\log(2k)+O(k)\gg\log(q^k)$，必有 $P(z,G,\dots,G^{(r)})\not\equiv0$。
2. **反例排除朴素超超越推断【反例或障碍】**：（a）$P(y)=yy''-2(y')^2$ 具有等权抵消 $F_P\equiv0$；（b）`29G` 初稿所举 $\tan(e^{e^z})$ 实为留数趋零（倒数增长）；领导模型将其修正为
$$
h(z)=\frac{e^{e^z}}{\sin z},
$$
其满足显式有理系数三阶多项式 ADE（设 $L_1=h'/h,\ W=L_1'-L_1$，精确恒等式 $(W-2-W')^2+(W-2-W')(2W+1)+(1-W)(2W+1)^2=0$ 已由 [check29.py](check29.py) 符号认证），却在 $z_n=n\pi$ 具有双指数增长留数 $|\operatorname{Res}(h;n\pi)|=e^{e^{n\pi}}$！故留数超快增长本身无法推出超超越性；$G(z)$ 的完全超超越性仍开放。
3. **高极点平移盲视与平移敏感 Hankel 变换【已证定理 / 反例或障碍】**：对控制族 $G_\alpha(z)=G(z)+a_p(\alpha-\gamma)\frac{z}{1-z}$，所有 $q^k$（$k\ge1$）极点留数及微分代数性均与 $\alpha$ 无关，对 $\{1/2,\sqrt2,2^{1/3}\}$ 完全盲视。与之相对，非线性 Hankel 变换 $\mathcal A_h=\frac{(h+1)S_{p^h}-hS_{p^{h+1}}}{a_p}-\frac{\log p}{p-1}=\gamma+O(hp^{-2h})$ 真对平移敏感（$\mathcal A_h^{(\alpha)}\to\alpha$），但其分母达 $\exp(O(p^h))$ 仍被高度障碍阻断。
4. **全局有理行列式离散性与单素数高度反例【已证定理 / 反例或障碍】**：度 $d$ 整多项式作用于公分母 $B$ 的有理点仅给 $|D|_\infty\ge B^{-d}$；单素数反例 $D_\ell=\ell^{-d}$ 在全部 $p\ne\ell$ 处均为单位却有 $|D_\ell|_\infty=\ell^{-d}\to0$，说明第 26B 轮的正密度 $p$-进非消失不能替代共同全局有理对象与全素数高度界。

---

## 八、29I：双严格零历史干净室探索

在完全隔离前 28 轮历史的前提下，两独立模型给出如下成果：

1. **29I-1（路线去重）【已证定理 / 反例或障碍】**：独立重新导出 Euler–Maclaurin 配合有理 $\operatorname{atanh}$ 对数逼近族 $Q_{n,K,k}$，证明奇数 $K$ 的严格单侧性 $Q_{n,K,k}>\gamma$，同时证明最优平衡点仍有 $D_{n,K,k}E_{n,K,k}\sim\exp(c n\log n)\to+\infty$。该路线与古典单点调和逼近本质重合，归档去重。
2. **29I-2（两项结构成果）【已证定理 / 反例或障碍】**：
   - **Bernstein 认证无对数积分主恒等式与三行定号地板**：对任意整系数多项式 $P(t)=\sum_{k=0}^d c_k t^k$，恒等式 $\int_0^1 P(t)\bigl(\frac{1}{1-t}+\frac{1}{\log t}\bigr)\,dt=\gamma P(1)+\log M(P)-S(P)$（$M(P)=\prod(k+1)^{c_k},\ S(P)=\sum c_k H_k$）配核界 $\frac12<f(t)=\frac{1}{1-t}+\frac{1}{\log t}<1$（**注**：`29H-3` 拦截了原始备忘录引理 1 的单调性代数改写错误，修复为单行严格等价 $F'(u)>0\iff 2\sinh(u/2)>u$，$u>0$）立得三行定号地板：凡非零、$[0,1]$ 非负且无对数（$M(P)=1$）的整多项式 $P$，均有
   $$
   L_{d+1}\,|S(P)-P(1)\gamma|\ge\frac12
   $$
   （由 $P_5(t)=t^2+t^4+t^5-t^8-t^9$ 的 Bernstein 非负性亦得初等有理下界 $\gamma>79/140$）。
   - **Beurling 广义素数公理盲视障碍（新独立反例族）**：对 $t>-\log 2$，构造 Beurling 广义素数多重集（将素数 $2,3$ 替换为 $2e^t,3e^t$），其 Euler 乘积
   $$
   \Lambda_t(s)=\zeta(s)\frac{(1-2^{-s})(1-3^{-s})}{(1-(2e^t)^{-s})(1-(3e^t)^{-s})}
   $$
   具有非负 Dirichlet 系数与 $s=1$ 处正留数简单极点，其归一化 Euler–Kronecker 常数为 $\kappa(\Lambda_t)=\gamma+\phi_2(t)+\phi_3(t)$（$\phi_p(t)=\frac{\log p}{p-1}-\frac{v_p(t+\log p)}{1-v_p},\ v_p=e^{-t}/p$）。不依赖 $\gamma$ 任何十进制数字，仅由 $\frac12<\gamma<1$ 与初等对数界即可用介值定理严格证明 $\kappa(\Lambda_t)$ 连续覆盖 $(-\infty,\dots)$ 中的全部三对照值 $\{1/2,\ 2^{1/3},\ \sqrt2\}$。因此，任何仅依赖 Euler 乘积、非负 Dirichlet 系数与 $s=1$ 简单极点结构而不绑定整数素数全局算术性的谱/解析方法，原则上不可能排除 $\{1/2,\sqrt2,2^{1/3}\}$。

---

## 九、强制对照组汇总与 29H 跨模型对抗审查及文献定位

### 9.1 四目标强制对照组验证表（规则 24）

| 路线 / 判定结构 | $\gamma$ | $1/2$ | $\sqrt2$ | $2^{1/3}$ | 辨别力结论 |
|---|---|---|---|---|---|
| `29A–29E` 调和有理逼近族 | 构造逼近 $A\gamma$，但 $D|T-A\gamma|\to\infty$ | 分母不变，线性误差排除 $T/A=1/2$ | 分母不变，线性误差 | 分母不变，线性误差 | 不变分母；无任何族达到 $D|T-A\tau|\to0$，不推出 $\gamma\notin\mathbb Q$ |
| `29F` 混合 $E/\text{Э}$ 交点 $F_r(1)=r+\delta$ | 极小算子 3 阶，$F_\gamma$ 非 $E$-函数 | $d=1$，需 $3+\varepsilon$（`30F` 收紧至 $2+\varepsilon$）；$F_{1/2}(1)\approx1.306$ | $d=2$，需 $18+\varepsilon$（`30F` 订正原 $6+\varepsilon$）；$F_{\sqrt2}(1)\approx-0.265$ | $d=3$，需 $81+\varepsilon$（`30F` 订正原 $9+\varepsilon$）；$F_{2^{1/3}}(1)\approx4.8\times10^{-4}$ | 算子不退化；Gompertz 质量 $\to0$，三对照均不相交 |
| `29G` 高极点 $q$-差分 / ADE | $\{G(p^{2j}z)\}$ 代数无关；高极点盲视 | $G_{1/2}$ 高极点与留数完全相同 | $G_{\sqrt2}$ 完全相同 | $G_{2^{1/3}}$ 完全相同 | 高极点对 $\gamma\mapsto\alpha$ 完全盲视；仅 Hankel $\mathcal A_h\to\alpha$ 敏感但受制于高度 |
| `29I-2` Beurling 公理体系 | $\kappa(\Lambda_0)=\gamma$ | $\exists t_1:\ \kappa(\Lambda_{t_1})=1/2$ | $\exists t_3:\ \kappa(\Lambda_{t_3})=\sqrt2$ | $\exists t_2:\ \kappa(\Lambda_{t_2})=2^{1/3}$ | 纯 Euler 乘积与简单极点公理完全无法排除三对照 |

### 9.2 29H 跨模型对抗审查与草稿勘误拦截总表

本轮共完成 9 组第一波研究会话与 3 组第二波异构跨模型对抗审查会话（全部 12 组均已完整回收并按规则 35 执行下游修复）：

| 审查组 | 异构模型 | 审查对象 | 最终裁决与已落地修复 |
|---|---|---|---|
| `29H-1` | GLM 5.4 (`high`) | `28A–28D`、`26B` 与文献可发表性 | **`28A–28D` 全部通过**（独立精确算至 $h=11,M=531441$ 得 $0.9172\to11/12$，$2\le h<200,K\le400$ 唯一零点 $K=3$）；**`26B` 检出一处可修复书写漏洞**：[gamma26.md](gamma26.md) 定理 26B.1 第 2 部分每素数估值误差误漏底数 $p$（应为 $O_{d,m}(\log_p K_n)$ 而非 $O_{d,m}(\log K_n)$），已按规则 35 同步勘误修补 [gamma26.md](gamma26.md) 与 [en/gamma26.md](en/gamma26.md)（并补明 26B.2 互异行条件）。 |
| `29H-2` | Kimi K3.1 Pro (`max`) | `29A–29D` 与领导模型定理 | **`29A` 1a、`29B` 2a/2c/2d、`29C` 3c 全部通过**；同时检出 5 项关键边界并已全部修补：（1）`29A` 定理 29A.1 给出整倍缩放反例 $T=d(6H_{r^5-1}-5H_{r^6-1})\in\mathbb Z$ 并核定 $M\ge32$，已补全显式高度条件 $kM\log H=o(X^2)$（如 $\log H=o(\sqrt N)$）；（2）`29B` 2b 给出 $D_1=42/55,D_2=3303/3080$ 同时消去 $F_9=F_{12}=0$ 的反例，已将证明改写为完全无条件的四分情况；（3）`29C` 3b 指出原稿草图未覆 $d=0,1$，已由本文步进单调性完整证明（情形 0–2c + `check29.py` $3\le r\le14$ 精确底）闭环；（4）`29C` 3d 审定修正三底数率为 $\limsup\le1/\min(q,p^2,pr)$（非无条件精确极限）；（5）`29D` 排除 $\ell=M$（$P\subset(\sqrt M,M-1]$）、明示 $2\sqrt M$ 属通用 LCM 上界残余与 $kR<e^{W_P}$ 坍塌条件。 |
| `29H-3` | DeepSeek V4.1 Flash (`max`) | `29E–29G`、`29I-2` 与定理 29G.1 | **定理 29G.1、`29E`、`29F`（含 `arXiv:2404.09799v3` 定理 1.3 核对）、极大极点形式与 $h(z)=e^{e^z}/\sin z$ 全部通过**（补充了离散尾项估计并确认真实绕开 $q$-Pochhammer）；**`29I-2` 检出引理 1 单调性代数改写错误**，已用 $2\sinh(u/2)>u$ 单行修复。 |

- **汇总拦截的初稿缺陷**：`29A`（窄窗口 $M<2N$ 与缺 $\log H$ 约束）、`29B`（普通调和数误代与 `ND_3` 条件化、孤立 $\{9..26\}$ 断言）、`29C`（引理 1.1 草图、§3.1 漏计 $+\frac1pA_p$ 与 $M/p^2$ 层及 $\limsup$ 边界）、`29D`（$\ell=M$ 端点）、`29G`（单极点撤回与 $\tan(e^{e^z})$ 留数趋零）、`29I-2`（引理 1 单调性）、`26B.1`（$O_{d,m}(\log_p K_n)$ 漏底数 $p$）。所有缺陷均已逐项修复并在 [check29.py](check29.py) 中固化有限反例与证书。

### 9.3 文献定位与独立成文潜力评估（规则 36）

经 `29H-1` 与领导模型对照 Shiu（2016/2024，`arXiv:1607.02863`）、Hessami Pilehrood（2007，`arXiv:0708.2771`）、Fischler–Rivoal（2024，`arXiv:2301.13518` / `arXiv:2301.01158`）、Van Assche–Wolfs（2025，`arXiv:2404.09799v3`）与 Sondow（`math/0209070`），本轮成果定位如下：
- **已有结果推广强化 / 已知理论新应用**：`29D` 整数格与模同余阈值、`29E` 收益账本、`29F` 特定交点与 $E$-测度定量比较、`29I-1` 古典逼近去重。
- **具有独立研究与发表潜力的可能原创定理（待核验 Wu–Chen 2018 与 Wu–Yan 2022 全文并经外部同行评审）**：第 27–28 轮任意变深度精确分母渐近 $\log q_{h,d}=\vartheta(M)+O_p(M^{1-\eta})$ 及其第 29 轮延伸（无条件 $C_2^{(3)}=11/12,\ C_3^{(3)}=163/180$、全维一致下界 $C_k^{(3)}>0.900066$、双底数精准限值 $1/p$ 及级联 $\inf\limsup=0$、有效尺度下界定理 29A.1、以及基于 Bernoulli–Dirichlet 因子分解的 $\{G(p^{2j}z)\}_{j\in\mathbb Z}$ 代数无关定理 29G.1）。在完成 Wu–Chen（2018）与 Wu–Yan（2022）逐字全文核查前，不主张国际优先权。
