> 中文 | [English](en/gevrey18.md)

# 18B　多素数与全局阿代尔 Gevrey-1 关系提升：纯整数 \(\operatorname{Sym}^d\) 反例、有理约化与汇合障碍

本文推进本轮优先级极高的 **Gevrey-1 算术关系提升**问题，严格区分“任意有限素数集 \(S\) 处的同步反例”与“全局正收敛半径 \(G\)-函数/阿代尔极限”之间的本质鸿沟，并给出汇合极限破坏 Siegel–Shidlovskii 与 André \(E\)-算子关系提升的确切机制。全部精确分数、\(p\) 进估值与高精度积分认证见 [gevrey18.py](gevrey18.py) 与 [gevrey18.txt](gevrey18.txt)。

## 1　任意有限素数集 \(S\) 上的同步多素数核 \(Z_S(t)\)

[06B 第三节](stokes06.md) 对单个素数 \(p\) 构造了随 \(p\) 变化的反例序列。下面证明：对**任意**非空有限素数集 \(S=\{p_1,\ldots,p_r\}\)，令 \(M=\prod_{p\in S}p\)，可以构造**单一与 \(q\) 无关的整数序列**同时在 \(S\) 中所有素数处破坏实端零关系的传递。

定义（在 \([0,\infty)\) 上取正实分支）
$$
h_p(t):=\left(\frac{1+p^{p+1}t}{1+pt}\right)^{1/p},\qquad
h_S(t):=\prod_{p\in S}h_p(t),\qquad
G_S(t):=e^t h_S(t)=\sum_{n=0}^\infty a_n^{(S)}\frac{t^n}{n!},
$$
$$
Z_S(t):=(M-1)-e^t h_S'(t)=(M-1)+G_S(t)-G_S'(t)=\sum_{n=0}^\infty z_n^{(S)}\frac{t^n}{n!}.
$$

**定理 18B.1（多素数同步 Gevrey-1 核）。** 对任意非空有限素数集 \(S\)，均有：
1. **全体系数为精确整数：** \(a_n^{(S)},z_n^{(S)}\in\mathbb Z\)（\(\forall n\ge 0\)），其中 \(a_0^{(S)}=1\)，\(a_1^{(S)}=1+\sum_{p\in S}(p^p-1)\)，\(z_0^{(S)}=M-a_1^{(S)}\)，\(z_n^{(S)}=a_n^{(S)}-a_{n+1}^{(S)}\)（\(n\ge 1\)）。
2. **实端 Borel–Laplace 和恒为零：**
   $$
   \mathcal S_\infty(Z_S):=\int_0^\infty e^{-t}Z_S(t)\,dt=0.
   $$
3. **对 \(S\) 中全部素数同时收敛至 \(M\ne 0\)：** 对每个 \(q\in S\) 与一切 \(n\ge 0\)，
   $$
   v_q\bigl(a_n^{(S)}\bigr)\ge\min_{0\le m\le n}\!\left(\left\lceil\frac m2\right\rceil+v_q\bigl((n-m)!\bigr)\right)
   \ge\min\!\left(\frac12,\frac1{q-1}\right)n-O_q(\log(n+2))\longrightarrow+\infty.
   $$
   因部分和精确裂项 \(\sum_{n=0}^{N-1}z_n^{(S)}=M-a_N^{(S)}\)，故对**所有 \(q\in S\) 同时成立**
   $$
   \boxed{\mathcal S_q(Z_S):=\sum_{n=0}^\infty z_n^{(S)}=M\ne 0\quad\text{在 }\mathbb Q_q\text{ 中}.}
   $$

**证明。**
（1）与（3）合并通过**局部到全局的素数分解**证明（注意 \(G_S=e^t\prod_{p\in S}h_p\ne\prod_{p\in S}(e^t h_p)\)；平台 C 组误用后者并错断言 \(v_q(a_n^{(S)})\ge\lceil n/2\rceil\)，详见 [18E](audit18.md)）。
* **对任意 \(q\in S\)：** 将 \(G_S(t)\) 拆成 \(G_S(t)=G_q(t)\cdot R_{S,q}(t)\)，其中 \(G_q(t)=e^t h_q(t)=\sum a_{m,q}t^m/m!\)，\(R_{S,q}(t)=\prod_{p\in S\setminus\{q\}}h_p(t)=\sum b_k t^k\)。由 [06B 第三节](stokes06.md)，\(a_{m,q}\in\mathbb Z\) 且 \(v_q(a_{m,q})\ge\lceil m/2\rceil\)。对每个 \(p\in S\setminus\{q\}\)，因 \(1/p\in\mathbb Z_q\)，广义二项式系数 \(\binom{\pm 1/p}{k}\in\mathbb Z_q\)，故 \(R_{S,q}(t)\in\mathbb Z_q[[t]]\)，即 \(b_k\in\mathbb Z_q\)。因此其指数系数 \(k!b_k\) 满足 \(v_q(k!b_k)\ge v_q(k!)\)。由指数卷积
  $$
  a_n^{(S)}=\sum_{m=0}^n\binom nm a_{m,q}\cdot\bigl((n-m)!\,b_{n-m}\bigr)
  $$
  立得 \(a_n^{(S)}\in\mathbb Z_q\) 且估值满足（3）中的精确极小下界。由 Legendre 公式 \(v_q(k!)=\frac{k-s_q(k)}{q-1}\)，该下界至少为 \(\min(\frac12,\frac1{q-1})n-O_q(\log(n+2))\)。
* **对任意 \(\ell\notin S\)：** 对每个 \(p\in S\) 均有 \(1/p\in\mathbb Z_\ell\)，故 \(h_S(t)\in\mathbb Z_\ell[[t]]\)；乘以 \(e^t\) 后 \(a_n^{(S)}=\sum_{k=0}^n\frac{n!}{(n-k)!}[t^k]h_S(t)\in\mathbb Z_\ell\)。
* 由 \(a_n^{(S)}\in\mathbb Q\cap\bigcap_{\text{all }p}\mathbb Z_p=\mathbb Z\) 证得全部 \(a_n^{(S)}\) 为整数。又 \(G_S'=e^t h_S+e^t h_S'=G_S+e^t h_S'\)，故 \(Z_S=(M-1)+G_S-G_S'\)，比较 \(t^n/n!\) 系数得 \(z_0^{(S)}=(M-1)+1-a_1^{(S)}=M-a_1^{(S)}\) 及 \(z_n^{(S)}=a_n^{(S)}-a_{n+1}^{(S)}\in\mathbb Z\)（\(n\ge 1\)），裂项部分和为 \(M-a_N^{(S)}\to M\)。

（2）沿 \([0,\infty)\)，\(h_S(0)=1\)、\(h_S(+\infty)=\prod_{p\in S}p=M\) 且 \(h_S'(t)=O(t^{-2})\)，故 \(\int_0^\infty e^{-t}Z_S(t)\,dt=(M-1)-\int_0^\infty h_S'(t)\,dt=0\)。\(\square\)

[gevrey18.py](gevrey18.py) 对 \(S=\{2,3\},\{3,5\},\{2,3,5\}\) 验证了全部整性、裂项、30 位实端积分及同步估值下界，并在 \(S=\{3,5\}\) 处给出 \(v_3(a_1)=0<1\)、\(v_5(a_{44})=10<22\)，直接否证了 \(v_q\ge\lceil n/2\rceil\)。

## 2　单列纯整数序列的任意次数 \(\operatorname{Sym}^d\) 多素数反例

结合 [18A](tensor18.md) 与定理 18B.1，我们进一步证明：**即使要求输入数据为单一不含任何无理数的纯整数序列，且对两个地方使用完全相同的统一矩阵公式，仍然可以对任意有理数或根式代数数在任意有限素数集 \(S\) 上同时复现 [18A](tensor18.md) 的 \(\operatorname{Sym}^d\) 秩差。**

**定理 18B.2（纯整数多素数 \(\operatorname{Sym}^d\) 反例族）。** 设 \(S\) 为任意非空有限素数集（\(M=\prod_{p\in S}p\)），目标 \(\alpha\) 为正有理数 \(a/b\)（\(a,b\in\mathbb Z_{>0},\gcd(a,b)=1\)，最小多项式 \(P(X)=bX-a\)，次数 \(d=1\)）或正代数根式 \(D^{1/d}\)（\(D\ge 2\) 为整数，且 \(P(X)=X^d-D\) 在 \(\mathbb Q\) 上不可约，次数 \(d\ge 2\)）。取整系数普通幂级数 \(u(t)\in\mathbb Z[[t]]\)：
* 对任意正有理数 \(a/b\)（特别地 \(r=1/2\) 时为 \(\frac{1+t}{1+2t}\)）：取 \(u(t)=\frac{1+at}{1+bt}\in\mathbb Z[[t]]\)，满足 \(u(0)=1\)、\(u(+\infty)=a/b\)；
* 对 \(\alpha=D^{1/d}\)：令 \(C_d:=d\prod_{p\mid d}p\)（故 \(C_2=4,C_3=9\)），取 \(u(t)=\left(\frac{1+D C_d t}{1+C_d t}\right)^{1/d}\)，由 \(\binom{\pm 1/d}{k}C_d^k\in\mathbb Z\)（对任意 \(p^e\parallel d\) 有 \(v_p(k!d^k)<k(e+1)=v_p(C_d^k)\)）知 \(u(t)\in\mathbb Z[[t]]\)，且 \(u(0)=1\)、\(u(+\infty)=D^{1/d}\)。

选定 \(\xi\in\mathbb Z\) 使 \(P^{(m)}(\xi)\ne 0\)（\(0\le m\le d\)，如对 \(bX-a\) 取 \(\xi=0\)，对 \(X^d-D\) 取 \(\xi=1\)）。令
$$
U_S(t):=e^t u(t)h_S(t)=\sum_{n=0}^\infty d_n^{(S)}\frac{t^n}{n!},\qquad
K_S(t):=\bigl(1+U_S'(t)-U_S(t)\bigr)+\xi Z_S(t)=\sum_{n=0}^\infty k_n^{(S)}\frac{t^n}{n!}.
$$
则：
1. 全部 \(k_n^{(S)}\in\mathbb Z\) 构成单一纯整数序列（定义中不出现任何无理数），且
   $$
   \frac{1}{M}\mathcal S_\infty(K_S)=\alpha,\qquad
   \frac{1}{M}\mathcal S_q(K_S)=\xi\quad\text{同时在所有 }q\in S\text{ 的 }\mathbb Q_q\text{ 中成立}.
   $$
2. 对所有地方 \(v\in\{\infty\}\cup S\) 代入**同一统一矩阵公式**
   $$
   F_{v,q}^*:=\begin{pmatrix}1&(q-1)\frac{1}{M}\mathcal S_v(K_S)\\0&q\end{pmatrix},
   $$
   则在 \(v=\infty\) 处 \(\operatorname{rank}\mathcal O_d(\widetilde P;F_{\infty,q}^*)\le d\)，而在**每一个 \(q\in S\)** 处同步满秩 \(\operatorname{rank}\mathcal O_d(\widetilde P;F_q^*)=d+1\)。

**证明。** 对一切 \(q\in S\)，因 \(u(t)\in\mathbb Z[[t]]\subset\mathbb Z_q[[t]]\)，把 \(u(t)\) 并入 \(R_{S,q}(t)\) 仍保持 \(uR_{S,q}\in\mathbb Z_q[[t]]\)；对 \(\ell\notin S\) 亦有 \(uh_S\in\mathbb Z_\ell[[t]]\)。故与定理 18B.1 完全相同地得 \(d_n^{(S)}\in\mathbb Z\) 且对一切 \(q\in S\) 有 \(v_q(d_n^{(S)})\to+\infty\)。设 \(W_S=1+U_S'-U_S\)，则 \(w_0=d_1^{(S)}\)、\(w_n=d_{n+1}^{(S)}-d_n^{(S)}\)，部分和 \(\sum_{n<N}w_n=d_N^{(S)}\to 0\)（\(\forall q\in S\)），实端积分 \(\int_0^\infty e^{-t}W_S(t)\,dt=1+\int_0^\infty(uh_S)'=M\alpha\)。加上 \(\xi Z_S\) 即得（1）。由 [18A](tensor18.md) 特征基公式（\(c_\infty=\alpha\) 使 \(P(c_\infty)=0\)，而 \(c_q=\xi\) 使全部 \(P^{(m)}(\xi)\ne 0\)），立即推出（2）。\(\square\)

[gevrey18.py](gevrey18.py) 对 \(S=\{3,5\}\) 与 \(r=1/2\)（\(d=1\)）、\(\sqrt2\)（\(d=2\)）、\(2^{1/3}\)（\(d=3\)）精确验证了全部整性、同步 \(3,5\)-进收敛、28 位实端积分与 \(\operatorname{Sym}^d\) 秩差。

## 3　全局有理 Borel 约化与阿代尔收敛半径坍缩

多素数核 \(h_S(t)\) 的代数支点位于 \(t=-1/p\)（\(p\in S\)），其原点收敛半径为 \(\min_{p\in S}1/p\)。当 \(S\) 扩张至全体素数时，支点向 \(t=0\) 堆积，**收敛半径坍缩为 \(0\)**，不能产生全局正收敛半径的 \(G\)-函数核。

转向全局正收敛半径情形，首先对最简单的有理 Borel 变换给出精确商空间刻画。

**定理 18B.3（有理 Borel 核模恰当导数的唯一约化）。** 记 \(\mathcal R_+\) 为在 \([0,\infty)\) 上正则的有理函数空间 \(\{B\in\mathbb Q(t):B\text{ 在 }[0,\infty)\text{ 无极点}\}\)，记 \(\mathcal R_+^0:=\{g\in\mathcal R_+:g(0)=0\}\)。则：
1. 对任意 \(g\in\mathcal R_+^0\)，恰当导数 \(R=(1-\partial_t)g\) 同时满足 \(\int_0^\infty e^{-t}R(t)\,dt=g(0)=0\)，且对每个满足“\(g\) 的全部极点 \(\alpha_j\) 均有 \(v_p(\alpha_j)\le 0\)”的素数 \(p\)（特别地对除有限个以外的全体素数；若全部极点为 \(-1/m_j\) 形式则对**一切素数 \(p\)**），形式级数 \(\sum_{n\ge 0}n![t^n]R(t)\) 在 \(\mathbb Q_p\) 中精确裂项收敛至 \(g(0)=0\)。
2. 每个 \(B\in\mathcal R_+\) 模 \((1-\partial_t)\mathcal R_+^0\) 均存在**唯一**标准代表元
   $$
   B(t)\equiv c_0+\sum_j\frac{c_j}{t-\alpha_j}\pmod{(1-\partial_t)\mathcal R_+^0}\qquad(\alpha_j\in\mathbb C\setminus[0,\infty)\text{ 互异}).
   $$

**证明。**
（1）对有理函数 \(g\in\mathcal R_+^0\)，\(e^{-t}g(t)\to 0\)（\(t\to+\infty\)），故 \(\int_0^\infty e^{-t}(g-g')dt=-[e^{-t}g]_0^\infty=g(0)=0\)。在 \(t=0\) 展开 \(g(t)=\sum_{n\ge 0}g_n t^n\)，有 \(n![t^n](g-g')=n!g_n-(n+1)!g_{n+1}\)，前 \(N\) 项和精确等于 \(g(0)-N!g_N=-N!g_N\)。对极点 \(\alpha\) 的贡献 \((t-\alpha)^{-k}\)，\(v_p(n![t^n](t-\alpha)^{-k})=v_p(n!)-(n+k)v_p(\alpha)+O(\log n)\)；当且仅当全部极点满足 \(v_p(\alpha_j)\le 0\) 时该赋值趋于 \(+\infty\)（[gevrey18.py](gevrey18.py) 显式验证了极点 \(\alpha=-2\) 在 \(p=3,5,7\) 收敛至 \(0\) 而在 \(p=2\) 发散）。

（2）存在性：对多项式 \(P\)，令 \(Q=\sum_{k\ge 0}P^{(k)}\) 及 \(\widetilde Q=Q-Q(0)\in\mathcal R_+^0\)，则 \((1-\partial_t)\widetilde Q=P-Q(0)\)；对高阶极点 \((t-\alpha)^{-k}\)（\(k\ge 2\)），取 \(g=\frac{1}{k-1}((t-\alpha)^{-(k-1)}-(-\alpha)^{-(k-1)})\in\mathcal R_+^0\)，则 \((1-\partial_t)g=(t-\alpha)^{-k}+\frac{1}{k-1}(t-\alpha)^{-(k-1)}-\frac{1}{k-1}(-\alpha)^{-(k-1)}\)，逐次降阶至单极点与常数。唯一性：设 \(c_0+\sum c_j/(t-\alpha_j)=(1-\partial_t)g\)（\(g\in\mathcal R_+^0\)）。若 \(g\) 有 \(m\ge 1\) 阶极点，则 \((1-\partial_t)g\) 必有 \(m+1\ge 2\) 阶极点，矛盾；故 \(g\) 为多项式。从而所有 \(c_j=0\) 且 \((1-\partial_t)g=c_0\) 迫使 \(g\equiv c_0\) 为常数，再由 \(g(0)=0\) 得 \(c_0=0,g\equiv 0\)。\(\square\)

## 4　汇合极限与 André \(E\)-算子 / \(G\)-函数关系提升障碍

汇总算术 Gevrey 级数谱系（André 2000/2004、Beukers 2006、Fischler–Rivoal 2014/2023）：

| Gevrey 阶 | 典型对象 | 已知关系提升能力 | 在 \(\gamma\) 与 \(e^zE_1(z)\) 处的失效原因 |
|---|---|---|---|
| Gevrey \(-1\)（\(E\)-函数） | \(1,e^{-z},\operatorname{Ein}(z)\) | Siegel–Shidlovskii / André–Beukers：在常点处**全部**代数关系提升为函数关系 | \(e^zE_1(z)\sim\sum(-1)^n n!w^{n+1}\) 系数阶乘增长，非整函数，不是 \(E\)-函数 |
| Gevrey \(0\)（\(G\)-函数） | \(\sum b_n t^n\)（正半径） | Chudnovsky / André / Galochkin：仅在小代数点处有弱全局关系界，在 \(z=1\) 无完整提升 | 汇合后奇点碰撞为斜率 \(1\) 的不规则奇点，不再是 \(G\)-算子 |
| Gevrey \(+1\)（不规则发散级数） | \(e^zE_1(z)\)（\(G\)-函数的 Laplace 变换） | 仅知扇区 Borel–Laplace 多重可和性与部分 Padé 线性无关，**无一般关系提升定理** | 同一形式级数在不同扇区相差指数平坦项，形式微分模看不到零端连接归一化 |

**反例排除条件与核心开放问题：** 在 [06A](local06.md) 的 Dwork 规范化参数（\(a=b-1/p\)，\(b\in\mathbb Z_p\)）下，真正的 Dwork 算子核 \(\Theta_a(x)=e^{x-ax^p}\) 是阶为 \(p\) 的整函数且满足 Artin–Hasse 估值控制，完全不同于 \(Z_S(t)\) 的有限素数代数支点；但仅靠整函数正则性与系数估计仍不足以无条件导出跨地方比较同构。特别地，**是否存在非恰当的全局正收敛半径整系数 \(G\)-函数 \(B(t)=\sum b_n t^n\in\mathbb Z[[t]]\)，在 \([0,\infty)\) 上解析延拓且满足 \(\int_0^\infty e^{-t}B(t)\,dt=0\)，却在无穷多个素数 \(p\) 处有 \(\sum_{n\ge 0}n!b_n\ne 0\in\mathbb Q_p\)**，仍是完全开放的核心检验问题。
