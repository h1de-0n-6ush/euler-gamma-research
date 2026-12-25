> 中文 | [English](en/gamma25.md)

# 第 25 轮　算术连接常数、对数单值延拓与混合 $E/D$ 交点

**没有证明 $\gamma$ 无理或超越。** 本轮按[研究协作规则（37 条正式版）](../COLLABORATION_RULES.md)围绕五条主线展开并引入跨模型独立对抗审查：25A 核实并修复[第 24 轮](gamma24.md)两处公式勘误、追踪下游依赖并独立复审 `24B`/`24D`；25B 研究有限分支点 $t=-1$ 与无穷远 $t=+\infty$ 的双归一化及双点对数边值问题；25C 比较 $t=0$ 处三组跨地方初值，给出 $(F_1,F_2)$ 代数无关的纯代数自包含证明与 $(U_p(1),V_p(1))$ 的定量 $p$-进多项式非消失下界；25D 审计混合 $E$-函数与 $D$-级数理论，将 $e\operatorname{Ein}(1)-r(e-1)=r+\delta$ 精确接入 Fischler–Rivoal 交点猜想并证出双尺度鞍点分离障碍；25E 执行严格零历史隔离干净室探索。全轮复算脚本见 [check25.py](check25.py) 与输出证书 [check25.txt](check25.txt)。

**逻辑依赖图（第 32、35 条）。** 25A 与 25E 相互独立；25B 依赖 25A 修复后的 $H_r$ 定义及 [24A–24B](gamma24.md)、[23B–23C](gamma23.md)；25C 依赖 [24B](gamma24.md) 中 $S_p(B_r)$ 表达式与 Bertrand–Chirskii–Yebbou（2004）$F$-级数框架；25D 依赖 25A/25B 的 $H_r(0)=F_r(0)$ 恒等式、Siegel–Shidlovskii / Beukers（2006）以及 Fischler–Rivoal（2024，`arXiv:2301.13518`）。

---

## 25A　第 24 轮两处勘误核实、下游依赖追踪与 `24B`/`24D` 独立复核

### 25A.1 两处勘误核实与修复【已证定理】

1. **勘误 1（`24B 补充`归一化因子）。** 置 $y=1+t$，$\ell=\log y$（在 $t=0$ 取实支），$D=\frac{d}{dt}=\frac{d}{dy}$，$B_r(t)=\ell^2+2r\ell$（$r\in\mathbb Q$），$(1-D)g=B_r$ 且 $g(0)=0$。绕 $t=-1$ 逆时针与顺时针各一圈分别送 $\ell\mapsto\ell\pm2\pi i$，直接展开得
   $$
   B_r^{(+)}-B_r^{(-)}
   =\big[(\ell+2\pi i)^2+2r(\ell+2\pi i)\big]-\big[(\ell-2\pi i)^2+2r(\ell-2\pi i)\big]
   =8\pi i(\ell+r).
   $$
   因此 $(1-D)(g_1-g_{-1})=8\pi i(\ell+r)$，精确归一化必须为
   $$
   H_r(t):=\frac{g_1(t)-g_{-1}(t)}{8\pi i}
   $$
   （原第 24 轮误印为 $4\pi i$，已于 [gamma24.md](gamma24.md) 及[英文版](en/gamma24.md)更正）。
   由 $\int_1^\varepsilon$ 在 $g_1-g_{-1}$ 中抵消且半径 $\varepsilon$ 小圆弧贡献 $O(\varepsilon(1+|\log\varepsilon|^2))\to0$，立得
   $$
   (1-D)H_r=\ell+r,\qquad
   H_r(-1^+)=0,\qquad
   H_r(t)=-e^y\int_0^y e^{-v}(\log v+r)\,dv
   =e^y\operatorname{Ein}(y)-(e^y-1)(\log y+r),
   $$
   以及 $H_r(0)=e\operatorname{Ein}(1)-r(e-1)$ 与 $\lim_{t\to+\infty}e^{-t}H_r(t)=\frac{c_1-c_{-1}}{8\pi i}=e(\gamma-r)$，与 `24B 补充`其余全部等式完全自洽。

2. **勘误 2（`24D`逆向一次多项式符号）。** 对有理 $m>0$、非整数有理 $q>-1$、$W(t)=(1+mt)^q$、$b=-1/m<0$、$L_{q,m}=S_\infty(W)=e^{1/m}m^q\Gamma(q+1,1/m)>0$，由不完全 Gamma 递推 $\Gamma(q+2,a)=(q+1)\Gamma(q+1,a)+a^{q+1}e^{-a}$（$a=-b=1/m$）得
   $$
   S_\infty((t-b)W)=(q+1)L_{q,m}-b=(q+1)L_{q,m}+\frac1m,
   \qquad
   J:=S_\infty\!\big(W((t-b)-(q+1))\big)=\frac1m\ne0.
   $$
   当 $L_{q,m}=\lambda\in\mathbb Q$ 时，第 24 轮原印 $P_{\mathrm{old}}(t)=1+m\lambda((t-b)-(q+1))$ 给出 $S_\infty(WP_{\mathrm{old}})=2\lambda\ne0$【反例或障碍】；修正为
   $$
   P(t):=1-m\lambda\big((t-b)-(q+1)\big)
   $$
   后有 $S_\infty(WP)=L_{q,m}-m\lambda\cdot\frac1m=0$，而按 $v=t-b$ 展开 $P(b+v)=(1+m\lambda(q+1))-m\lambda v$ 的主矩系数为 $A=1+m\lambda(q+1)-m\lambda(q+1)=1\ne0$。

3. **下游依赖全面排查（第 35 条）【已证定理】。** 检索全仓确认两处笔误仅出现在 `research/gamma24.md` 与 `research/en/gamma24.md`；勘误 1 仅为非零常数倍 $2$，勘误 2 修复显式逆向见证多项式，**第 24 轮 `24A`–`24D` 全部核心定理均未受损**。[check25.py](check25.py) 已在 55 位精度下独立验证修正后的 $H_r$（覆盖全部四对照目标）及 $P(t)$（4 组 $(q,m)$ 参数）。

### 25A.2 `24B` 分母界与正规形独立复审【已证定理】

独立复核（Kimi K3.1 Pro `high` 与本地全量穷举验证）确认：对任意 $B=P(y)\ell^2+Q(y)\ell+R(y)$（$P,Q,R\in\mathbb Q[y]$）及 $a\in\mathbb Q$，固定清分母后令 $B-a=\sum b_n t^n$、$\beta_n=n!b_n$、$A_n=\sum_{j<n}\beta_j$：

- **指数生成整性**：由 $n![t^n]\ell=(-1)^{n-1}(n-1)!$、$n![t^n]\ell^2=2(-1)^n(n-1)!H_{n-1}=2(-1)^n|s(n,2)|$ 及二项移位 $(1+t)^k$ 保整性，对一切 $n\ge0$ 有 $\beta_n\in\mathbb Z$，且对 $n\ge1$ 有 $v_p(\beta_n)\ge v_p(n!)-2\lfloor\log_p n\rfloor$。
- **尾项估值不等式**：记 $f_p(m):=v_p(m!)-2\lfloor\log_p m\rfloor$，增量 $f_p(m)-f_p(m-1)$ 仅在 $m=p$ 时为 $-1$（$m=p^k,k\ge2$ 时为 $k-2\ge0$），故对一切 $j\ge n\ge1$ 有 $f_p(j)\ge f_p(n)-1$（在 $p=2,n=1,j=2$ 取等）。
- **分母界 $L_N^3$**：零初值原函数 $g(t)=\sum c_n t^n$ 满足 $c_n=-A_n/n!$；当 $p>n$ 时由 $A_n\in\mathbb Z$ 得 $v_p(c_n)\ge0$；当 $S_p=0$ 且 $p\le n$ 时由 $-A_n/n!=\sum_{j\ge n}\beta_j/n!$ 得 $v_p(c_n)\ge -2\lfloor\log_p n\rfloor-1\ge -3\lfloor\log_p n\rfloor$。因而前 $N$ 项公共分母整除 $L_N^3\prod_{S_p\ne0}p^{v_p(N!)}$，例外权重可和即迫使 $g$ 为 $G$-函数。
- **正规形与 $S_p(B_r)$**：$B=(1-D)h+A\ell^2+C\ell$ 在 $h=F(y)\ell^2+G(y)\ell+K(y)$（$F(0)=G(0)=0$）类内唯一，且 $A=\sum j!P_j$、$C=\sum j!(Q_j+2H_jP_j)$；对 $B_r=\ell^2+2r\ell$ 精确有 $S_p(B_r)=2\sum_{j\ge0}(-1)^j j!(r-H_j)$。

---

## 25B　有限分支点与无穷远双归一化及双点对数边值问题

### 25B.1 双归一化分解与广义双点边值问题分类【已证定理】

由经典恒等式 $\operatorname{Ein}(y)-E_1(y)=\gamma+\log y$（[DLMF 6.2.4](https://dlmf.nist.gov/6.2)），对任意 $r\in\mathbb Q$ 有精确双归一化分解
$$
H_r(t)
=e^y\operatorname{Ein}(y)-(e^y-1)(\log y+r)
=\underbrace{\log y+r+e^yE_1(y)}_{F_r(t)}+(\gamma-r)e^y,
$$
其中 $F_r(t)$ 是 $(1-D)F=\log y+r$ 满足 $\lim_{t\to+\infty}e^{-t}F(t)=0$ 的唯一解，而 $H_r(t)$ 是满足 $\lim_{t\to-1^+}H(t)=0$ 的唯一解。因而 $\gamma=r$ 精确等价于双点边值问题 $(\mathrm{BVP}_r)$ 可解：
$$
(\mathrm{BVP}_r):\quad
(1-D)F=\log(1+t)+r,\qquad
\lim_{t\to-1^+}F(t)=0,\qquad
\lim_{t\to+\infty}e^{-t}F(t)=0.
$$

将 $(\mathrm{BVP}_r)$ 推广至完整有理多项式–对数空间 $\mathcal V:=\mathbb Q[y]\log y\oplus\mathbb Q[y]$（记 $R(y)=A(y)\log y+B(y)$，$A(y)=\sum a_j y^j, B(y)=\sum b_k y^k$），并定义边界恰当子空间
$$
\mathcal E_0:=(1-D)\big(y\mathbb Q[y]\log y\oplus y\mathbb Q[y]\big).
$$

> **定理 25B.1（广义双点对数 BVP 精确分类【已证定理】）。**
> 1. 在 $\mathcal V$ 上定义两个 $\mathbb Q$-线性泛函
>    $$
>    \alpha(R):=\sum_{j\ge0}j!\,a_j,\qquad
>    \beta(R):=\sum_{j\ge0}j!H_j\,a_j+\sum_{k\ge0}k!\,b_k.
>    $$
>    则 $\mathcal E_0=\ker\alpha\cap\ker\beta$，$\dim_{\mathbb Q}(\mathcal V/\mathcal E_0)=2$，且每个 $R\in\mathcal V$ 存在唯一分解 $R=(1-D)h_0+\alpha(R)\log y+\beta(R)$（$h_0\in y\mathcal V$）。
> 2. 方程 $(1-D)F=R$ 的唯一无穷远次指数解 $F_R(y)=e^y\int_y^\infty e^{-v}R(v)\,dv$ 与唯一有限端零解 $H_R(y)=-e^y\int_0^y e^{-v}R(v)\,dv$ 满足
>    $$
>    H_R(y)-F_R(y)=-M(R)e^y=\big(\alpha(R)\gamma-\beta(R)\big)e^y,
>    \qquad
>    M(R):=\int_0^\infty e^{-v}R(v)\,dv=\beta(R)-\alpha(R)\gamma.
>    $$
>    从而双点边值问题在 $R\in\mathcal V$ 处可解当且仅当 $\alpha(R)\gamma=\beta(R)$。

*证明。* 设 $h_0=y\,u(y)\log y+y\,v(y)$，直接求导得 $(1-D)h_0=(Tu)\log y+(Tv-u)$，其中 $T(y^n)=y^{n+1}-(n+1)y^n$ 单射、$\ker(\sum n!c_n)=\operatorname{im}T$，且 $\sum_n (Ty^n)_n n!H_n=(n+1)!H_{n+1}-(n+1)n!H_n=n!$。由此 $\alpha((1-D)h_0)=0$、$\beta((1-D)h_0)=0$，反之由 $\alpha(R)=0$ 唯一解出 $u$ 后 $\beta(R)=0$ 唯一解出 $v$。积分泛函 $M(R)$ 由 $\int_0^\infty e^{-v}v^n\,dv=n!$ 与 $\int_0^\infty e^{-v}v^n\log v\,dv=\Gamma'(n+1)=n!(H_n-\gamma)$ 即得。$\square$

### 25B.2 绕行单值盲视性与全绕行支指数爆发【已证定理】

> **定理 25B.2（广义绕行单值公式与绕行支指数爆发【已证定理】）。**
> 置 $Q_A(y):=(1-D)^{-1}A(y)=\sum_{r\ge0}D^r A(y)\in\mathbb Q[y]$（有限和，满足 $Q_A(0)=\alpha(R)$）。将原始解 $H_R$ 与 $F_R$ 绕 $y=0$ 逆时针**解析延拓** $m\in\mathbb Z$ 圈后（记作 $H_R^{(m)},F_R^{(m)}$，注意不是对 $R+2\pi imA$ 重新施加无穷远衰减归一化得到的另一解），有
> $$
> H_R^{(m)}(y)-H_R(y)=F_R^{(m)}(y)-F_R(y)=2\pi i m\big(Q_A(y)-\alpha(R)e^y\big).
> $$
> 特别地，对 $(\mathrm{BVP}_r)$（$A\equiv1, Q_A\equiv1, \alpha=1$），$H_r^{(m)}-H_r=F_r^{(m)}-F_r=2\pi i m(1-e^y)$ 与 $r,\gamma$ 均无关。即使假设 $\gamma=r\in\mathbb Q$ 使主支满足双点边值条件（$H_r=F_r$）：
> 1. 每一条非平凡绕行延拓支（$m\ne0$）在 $y\to+\infty$ 仍满足 $\lim_{t\to+\infty}e^{-t}F_r^{(m)}(t)=-2\pi i m e\ne0$（指数爆发）；
> 2. 在 $t=0$（即 $y=1$）处，$F_r(t=0)=H_r(t=0)=e\operatorname{Ein}(1)-r(e-1)\notin\overline{\mathbb Q}$（由 Siegel–Shidlovskii 定理对 $E$-函数 $(1,e^z,e^z\operatorname{Ein}(z))$ 无条件成立）。
>
> 因此即便 $\gamma=r\in\mathbb Q$，$F_r$ 在 $t=0$ 处也绝非 $G$-函数（与[第 23 轮](gamma23.md)有限分支判据完全一致，且不产生任何矛盾）。

### 25B.3 逻辑等价性、秩-3 有理规范盲视与双原点 Padé 障碍【反例或障碍】

1. **逻辑等强声明（防循环红线）。** 在 $\mathcal V$ 上，断言“一切 BVP 可解的 $R\in\mathcal V$ 必属于 $\mathcal E_0$”（或“其在 $t=0$ 即 $y=1$ 处取值 $F_R(t=0)\in\overline{\mathbb Q}$”，或“$F_R$ 在 $t=0$ 处为 $G$-函数”）与 $\gamma\notin\mathbb Q$ 精确逻辑等价，本身不构成独立算术约束（注意在 $y=0$ 处任何 BVP 可解的 $R$ 恒有 $F_R(y=0)=M(R)=0$，故取值点必须明写为 $t=0$ 即 $y=1$）。
2. **秩-3 联络的有理规范等价（25B 证出）。** 令 $(X,L_0,C)^T$ 满足 $\frac{d}{dy}(X,L_0,C)^T=\begin{pmatrix}1&-1&-r\\0&0&1/y\\0&0&0\end{pmatrix}(X,L_0,C)^T$。对任意 $r,s\in\mathbb Q$，常矩阵切变 $G=I+(s-r)E_{13}$（$X\mapsto X+(s-r)C$）在 $\mathbb Q(y)$ 上将参数 $r$ 联络精确共轭为参数 $s$ 联络（仅当 $s-r\in\mathbb Q$ 时为有理规范）。因此在固定规范基下，绕零单值阵、无穷远形式正规形、Stokes 阵（在 $G$-共轭与基归一化下）及指数动机的 de Rham / Betti 实现存在性对一切有理参数 $r\in\mathbb Q$ 等价，若假设 $\gamma\in\mathbb Q$ 均不能被任何 $\mathbb Q(y)$-规范不变量排除。
3. **双原点 Padé–Taylor 障碍与直接四函数 Hermite–Padé 退化。**
   - 对 $S(y)=e^yE_1(y)=\int_0^\infty\frac{e^{-u}}{y+u}\,du$，取 Laguerre $[n-1/n]$ Padé 逼近 $Q_n(y)=L_n(-y)$、$P_n(y)=\int_0^\infty e^{-u}\frac{Q_n(y)-Q_n(-u)}{y+u}\,du$，精确有 $n!Q_n,n!P_n\in\mathbb Z[y]$ 与 $S(y)-P_n(y)/Q_n(y)\sim 2\pi e^y e^{-4\sqrt{ny}}$。在 $y=1$ 处与 $y=0$ 的截断 Taylor 和 $E_n(1)=\sum_{j=1}^n\frac{(-1)^{j+1}}{j\cdot j!}$、$e_n^{-1}=\sum_{k=0}^n\frac{(-1)^k}{k!}$ 耦合，定义双原点有理逼近 $\gamma_n:=E_n(1)-e_n^{-1}\frac{P_n(1)}{Q_n(1)}\in\mathbb Q$，则
     $$
     |\gamma-\gamma_n|=O(e^{-4\sqrt n}),\qquad
     H_n^{\mathrm{Pad}}\le L_n\cdot n!\cdot|n!Q_n(1)|=\exp\big((2+o(1))n\log n\big)
     $$
     （其中 $L_n=e^{(1+o(1))n}$ 仅吸收于 $o(n\log n)$ 项中）。[check25.py](check25.py) 精确复算 $n=5,10,15,20,25$ 的最简分母 $q_n$ 显示几乎无约分：在 $n=25$ 处 $\log q_{25}=145.08$、$-\log|\gamma-\gamma_{25}|=18.42$，比值 $-\log|\gamma-\gamma_n|/\log q_n$ 由 $0.4234$ 单调降至 $0.1270\to0$。欲据此推出无理性需极端**上界** $\log q_n<4\sqrt n$（约去 $\exp(2n\log n-4\sqrt n)$ 因子），这与已知一切素数约分障碍相反。
   - 对 $(1,e^y,\operatorname{Ein}(y),\log y)$ 的直接四函数 Hermite–Padé 在两端退化：$y=0$ 处任意正阶 Taylor 消失迫使 $\log y$ 系数恒零；$y\to+\infty$ 处 $e^y$ 压倒一切多项式–对数项。

---

## 25C　$t=0$ 处跨地方初值比较与 $(U_p(1),V_p(1))$ 的定量 $p$-进非消失定理

### 25C.1 $t=0$ 处三组特征初值与 Borel 桥梁【已证定理】

对方程 $(1-D)H=\log(1+t)+r$（$r\in\mathbb Q$），三个自然归一化在 $t=0$（$y=1$）处给出三个特征初值：
$$
H_r(0)=e\operatorname{Ein}(1)-r(e-1)\in\mathbb R\setminus\overline{\mathbb Q},\qquad
F_r(0)=r+\delta\in\mathbb R,\qquad
H_{r,p}(0)=r+U_p(1)\in\mathbb Q_p,
$$
其中 $\delta=eE_1(1)=\int_0^\infty\frac{e^{-t}}{1+t}\,dt$，$U_p(1)=\sum_{j\ge0}(-1)^j j!\in\mathbb Z_p$。实端两值之差为 $H_r(0)-F_r(0)=e(\gamma-r)$。对第 24 轮核 $B_r=\ell^2+2r\ell$，进一步出现第二个 $p$-进阶乘和
$$
S_p(B_r)=2rU_p(1)-2V_p(1),\qquad
V_p(1):=\sum_{j\ge0}(-1)^j j!H_j\in\mathbb Z_p\quad\big(j!H_j=|s(j+1,2)|\in\mathbb Z\big).
$$
置形式幂级数 $F_1(z):=\sum_{n\ge0}n!(-z)^n$、$F_2(z):=\sum_{n\ge0}n!H_n(-z)^n$ 及 $Y_i(z):=zF_i(z)$。其形式 Borel 变换精确为 $\mathcal B(Y_1)(s)=\log(1+s)$ 与 $\mathcal B(Y_2)(s)=-\frac12\log^2(1+s)$，从而
$$
\mathcal B(2rY_1-2Y_2)(s)=\log^2(1+s)+2r\log(1+s)=B_r(s),
$$
直接揭示了 $S_p(B_r)=2rU_p(1)-2V_p(1)$ 的生成函数来源。

### 25C.2 耦合微分系统与 $(F_1,F_2)$ 在 $\mathbb C(z)$ 上代数无关的纯代数自包含证明【已证定理】

由 $H_{n+1}=H_n+\frac1{n+1}$ 逐项对比系数，$(Y_1,Y_2)$ 与 $(F_1,F_2)$ 满足精确耦合 $\mathbb Z[z]$-一阶微分系统
$$
Y_1'+\frac{1}{z^2}Y_1=\frac{1}{z},\qquad
Y_2'+\frac{1}{z^2}Y_2=-\frac{1}{z}Y_1
\quad\Longleftrightarrow\quad
z^2F_1'+(z+1)F_1=1,\qquad
z^2F_2'+(z+1)F_2=-zF_1.
$$

> **定理 25C.1（纯代数自包含证明【已证定理】）。** 形式幂级数 $F_1(z),F_2(z)$（等价地 $Y_1(z),Y_2(z)$）在 $\mathbb C(z)$ 上代数无关。

*完整证明（完全在 $\mathbb C((z))$ 内完成，不依赖任何解析延拓或 Picard–Vessiot 黑箱）。*
1. **齐次唯一性**：若 $g=\sum_{n\ge k}c_nz^n\in\mathbb C((z))\setminus\{0\}$（$c_k\ne0$），则 $v_0(g')\ge k-1>k-2=v_0(z^{-2}g)$，故 $g'+z^{-2}g=0$ 在 $\mathbb C((z))$ 中仅有零解。
2. **$Y_1\notin\mathbb C(z)$**：若 $r\in\mathbb C(z)$ 满足 $r'+z^{-2}r=z^{-1}$，则由步骤 1 必有 $r=Y_1$，与 $Y_1$ 收敛半径为 $0$ 矛盾（亦可纯代数证：在任意 $z_0\in\mathbb C^*$ 极点阶冲突，$z=0$ 处迫使 $v_0(r)=1$ 即 $r\in\mathbb C[z]$，$z=\infty$ 处次数冲突）。
3. **$Y_1$ 在 $\mathbb C(z)$ 上超越**：若 $P(Y_1)=Y_1^m+a_{m-1}Y_1^{m-1}+\cdots+a_0=0$ 是 $Y_1$ 在 $\mathbb C(z)$ 上的首一极小多项式，求导代入 $Y_1'=-z^{-2}Y_1+z^{-1}$ 并减去 $-mz^{-2}P(Y_1)=0$ 消去 $Y_1^m$，剩余 $\le m-1$ 次多项式的 $Y_1^{m-1}$ 系数必为零，给出 $(-a_{m-1}/m)'+z^{-2}(-a_{m-1}/m)=z^{-1}$。由步骤 1 得 $Y_1=-a_{m-1}/m\in\mathbb C(z)$，与步骤 2 矛盾。
4. **若 $Y_2$ 在 $K_1:=\mathbb C(z,Y_1)$ 上代数，则 $Y_2\in K_1$**：因 $Y_1'\in K_1$，$K_1$ 对 $\frac{d}{dz}$ 封闭。对 $Y_2$ 在 $K_1$ 上的首一极小多项式 $Y_2^m+b_{m-1}Y_2^{m-1}+\cdots+b_0=0$ 求导代入 $Y_2'=-z^{-2}Y_2-z^{-1}Y_1$ 并减去 $-mz^{-2}(\cdots)=0$，其 $Y_2^{m-1}$ 系数归零给出 $R'+z^{-2}R=-z^{-1}Y_1$（$R:=-b_{m-1}/m\in K_1\subset\mathbb C((z))$）。由步骤 1 对 $R-Y_2$ 立即得 $Y_2=R\in K_1$。
5. **消除 $T$-分母**：因 $Y_1$ 在 $\mathbb C(z)$ 上超越，可将 $K_1$ 视作 $\mathbb C(z)(T)$（$T\mapsto Y_1$）并赋予导子 $\mathcal D=\partial_z+(-z^{-2}T+z^{-1})\partial_T$，使 $R=P/Q$（$P,Q\in\mathbb C(z)[T]$ 互素，$Q$ 关于 $T$ 首一）满足 $\mathcal D(R)+z^{-2}R=-z^{-1}T$。若 $\deg_TQ\ge1$，取 $Q$ 的任一首一不可约因子 $q$（重数 $e\ge1$），则 $q\mid\mathcal D(q)$；因 $\deg_T\mathcal D(q)\le d:=\deg_Tq$，比较 $T^d$ 项得 $\mathcal D(q)=-dz^{-2}q$，再比较 $T^{d-1}$ 项得 $(-c_{d-1}/d)'+z^{-2}(-c_{d-1}/d)=z^{-1}$，与步骤 2 矛盾。故 $Q=1$，$R=\sum_{k=0}^d r_k(z)T^k\in\mathbb C(z)[T]$（$r_d\ne0$）。
6. **逐次排除 $d$**：$d=0$ 时左端无 $T^1$ 项，与右端 $-z^{-1}T$ 矛盾；$d=1$ 时 $T^1$ 项给出 $r_1'(z)=-1/z$，但任何有理函数导数在 $z=0$ 处留数为 $0\ne-1$，矛盾；$d\ge2$ 时 $T^d$ 项给出 $r_d'/r_d=(d-1)/z^2$，但任何非零有理函数的对数导数仅有简单极点，不可能有二阶极点，矛盾。$\square$

*(审查拦截记录：25C 会话另尝试经 Borel 卷积证明定理 25C.1，并在引理 (1.6) 中断言 $\mathcal B(Y_1^aY_2^b)(s)$ 在 $s=-N$ 处具主奇点 $c_{a,b}\log^{a+2b}(s+N)$。本地闭式验算与 `25R-2`（Mistral 5 Flash）独立否证了该引理（奇点位置与对数次数均误）：一方面 $\mathcal B(Y_1^2)(s)$ 的主支主导奇点实际位于端点碰撞 $s=-1$（行为 $2(1+s)\log(1+s)$），而非 $s=-2$；另一方面在精确闭式 $\mathcal B(Y_1^2)(s)=\log(2+s)\log(1+s)-\operatorname{Li}_2(\frac{1+s}{2+s})+\operatorname{Li}_2(\frac{1}{2+s})$ 中，绕过 $s=-1$ 延拓至 $s=-2$ 时两个 $\pm\frac12\log^2(s+2)$ 项精确抵消，实际奇点为 $2\pi i\log(s+2)+O(1)$（对数次数 $1$ 而非 $2$），已记入 [check25.py](check25.py)。采用上述纯代数证明彻底规避了该解析卷积陷阱，并获 `25R-1` 全票通过。)*

### 25C.3 $(U_p(1),V_p(1))$ 的定量联合 $p$-进多项式非消失定理【已证定理】

> **定理 25C.2（定量联合 $p$-进多项式非消失【已证定理】——Bertrand–Chirskii–Yebbou 方法对调和 Euler 对的新应用）。**
> 对任意总次数 $d\ge1$ 的非零多项式 $P(X,Y)\in\mathbb Q[X,Y]$，置 $M:=\binom{d+2}{2}$，均有
> $$
> \liminf_{x\to\infty}\frac{1}{\log x}
> \sum_{\substack{p\le x\\ P(U_p(1),V_p(1))\ne0}}\frac{\log p}{p-1}
> \ge\frac{1}{M}=\frac{1}{\binom{d+2}{2}}.
> $$
> **推论（强化第 24 轮 `24B` 的定性发散）。** 对一切 $r,a\in\mathbb Q$，$S_p(B_r)-a=-a+2rU_p(1)-2V_p(1)$ 为 $(U_p(1),V_p(1))$ 的非零一次多项式（$d=1,M=3$），故
> $$
> \liminf_{x\to\infty}\frac{1}{\log x}
> \sum_{\substack{p\le x\\ S_p(B_r)\ne a}}\frac{\log p}{p-1}\ge\frac13.
> $$

*证明要点（完整核对 $L_n$ 清除、Siegel 引理、$D_*=z^2\frac{d}{dz}$ 下的 Shidlovskii 引理与 $p$-进尾界）。*
1. **闭微分系统与多项式整性**：取全体 $M$ 个单项式 $\mathbf f=(f_1,\ldots,f_M)^T=(F_1^aF_2^b)_{a+b\le d}$（$f_1\equiv1$）。由定理 25C.1 它们在 $\mathbb C(z)$ 上线性无关，且由 $z^2(F_1^aF_2^b)'=aF_1^{a-1}F_2^b-bzF_1^{a+1}F_2^{b-1}-(a+b)(z+1)F_1^aF_2^b$ 满足封闭系统 $z^2\mathbf f'=\mathcal M(z)\mathbf f$，其中 $\mathcal M(z)\in M_M(\mathbb Z[z])$ 各项次数 $\le1$，仅在 $z=0$ 奇异，**$z=1$ 为常点**。对任意 $m\ge1$，由多项式系数 Kummer 进位界 $v_p\binom{m}{k_1,\ldots,k_s}\le(s-1)\lfloor\log_p m\rfloor$ 与 $\operatorname{den}(H_k)\mid L_k$，商 $[z^m](F_1^aF_2^b)/m!$ 的分母整除 $L_m^{a+2b-1}\mid L_m^{2d}$，且绝对值不超过 $(m+1)^d(1+\log(m+1))^d$。
2. **加权 Siegel 引理**：设 $A_i(z)=\sum_{j=0}^n j!b_{i,j}z^j$（$b_{i,j}\in\mathbb Z$），则 $[z^r](\sum A_if_i)=r!\sum_{i,j}b_{i,j}\frac{[z^{r-j}]f_i/(r-j)!}{\binom{r}{j}}$。每行乘以 $L_r^{2d+1}/r!$ 后化为系数绝对值 $\le C_d^r$ 的整线性方程组。取 $M(n+1)$ 个未知数与 $K=\lfloor(M-\varepsilon)n\rfloor$ 个方程（$0<\varepsilon<1/2$），Siegel 引理给出非零整数解满足 $|b_{i,j}|\le\exp(O_{d,\varepsilon}(n))$，从而 $R_0(z)=\mathbf A_0(z)\cdot\mathbf f(z)$ 满足 $\operatorname{ord}_0R_0\ge K$ 且 $\|\mathbf A_0\|_1\le n!\exp(O_{d,\varepsilon}(n))=\exp((1+o(1))n\log n)$。
3. **$D_*=z^2\frac{d}{dz}$ 迭代与常点有限喷流 Wronskian 满秩引理**：递推定义 $\mathbf A_{k+1}:=z^2\mathbf A_k'+\mathbf A_k\mathcal M(z)$，使 $L_k(z):=D_*^kR_0(z)=\mathbf A_k(z)\cdot\mathbf f(z)$。由 Shidlovskii 引理（Shidlovskii 第 3 章引理 8；在 Bertrand–Chirskii–Yebbou 2004 中完全有效化），因 $f_1,\ldots,f_M$ 在 $\mathbb C(z)$ 上线性无关，存在仅依赖 $(\mathcal M,\mathbf f)$ 的常数 $c_0$，使得对一切满足 $K>(M-1)n+c_0$ 的大 $n$，前 $M$ 行矩阵 $\mathcal A(z)=(\mathbf A_0;\ldots;\mathbf A_{M-1})$ 满足 $\det\mathcal A(z)\not\equiv0$。因 $f_1\equiv1$，$\operatorname{ord}_0\det\mathcal A\ge K$；又每步次数至多增 $1$，$\deg\det\mathcal A\le Mn+\binom{M}{2}$，故 $s:=\operatorname{ord}_{z=1}\det\mathcal A(z)\le\varepsilon n+\binom{M}{2}$。**常点有限喷流 Wronskian 引理**：因 $z=1$ 为常点（存在全纯可逆基本解阵 $\Phi(z)$，$\Phi(1)=I_M$），且在 $z=1$ 处 $D_*^k=z^{2k}\frac{d^k}{dz^k}+\sum_{j<k}p_{k,j}(z)\frac{d^j}{dz^j}$ 与普通导数喷流呈首项为 $1$ 的下三角等价，若 $\mathbf A_0(1),\ldots,\mathbf A_{M-1+s}(1)$ 秩不足 $M$，则存在非零 $\mathbf c$ 使 $g(z)=\mathbf A_0(z)\Phi(z)\mathbf c$ 满足 $(D_*^k g)(1)=0$（$0\le k\le M-1+s$），即 $\operatorname{ord}_{z=1}g\ge M+s$，从而 $\mathcal A(z)\Phi(z)\mathbf c$ 各分量在 $z=1$ 处至少 $s+1$ 阶消失，迫使 $\operatorname{ord}_{z=1}\det(\mathcal A\Phi)\ge s+1$，矛盾。故必存在 $M$ 个下标 $k_1<\cdots<k_M\le M-1+s$ 使 $\mathbf A_{k_j}(1)$ 线性无关。
4. **实端上界、$p$-进尾界与补集密度转换**：由 1-范数递推 $\|\mathbf A_{k+1}\|_1\le(n+k+3d)\|\mathbf A_k\|_1$，对 $k\le\varepsilon n+O_d(1)$ 有 $\log\|\mathbf A_k\|_1\le(1+\varepsilon+o(1))n\log n$。将上述 $M\times M$ 非奇异整阵中恰当一行替换为 $P$ 的清分母整数系数向量，得非零整数行列式 $\Delta$，满足 $\log|\Delta|\le(M-1)(1+\varepsilon+o(1))n\log n$。在 $p$-进端，由 $a_{i,j}=j!b_{i,j}$ 与 Kummer 进位界，对一切 $r\ge K$ 有 $v_p([z^r]R_0)\ge v_p(r!)-(2d+1)\lfloor\log_p r\rfloor$，且 $D_*^k(z^r)=r(r+1)\cdots(r+k-1)z^{r+k}$ 保持整性。记 $\phi_p(r):=v_p(r!)-(2d+1)\lfloor\log_p r\rfloor$，其仅在 $r=p^\ell$（$1\le\ell\le 2d$）处下降，总降幅至多 $d(2d+1)$（与 $p,K$ 均无关，对包括 $p=2,3$ 及 $p\le2d+1$ 在内的一切素数均成立）。利用伴随矩阵与 $f_1(1)_p=1$，记零点集权重 $Z_P(x):=\sum_{p\le x,\,P(U_p(1),V_p(1))=0}\frac{\log p}{p-1}$。对每个 $p\le K$ 满足 $P(U_p(1),V_p(1))=0$ 有 $v_p(\Delta)\ge\frac{K}{p-1}-O_d(\log_p K)-O_d(1)$；对 $p\le x:=K$ 求和 $v_p(\Delta)\log p\le\log|\Delta|$ 得 $K Z_P(K)\le(M-1)(1+\varepsilon+o(1))n\log n+O_d(K)$。令 $x\to\infty$ 再令 $\varepsilon\to0^+$，得 $\limsup_{x\to\infty}\frac{Z_P(x)}{\log x}\le\frac{M-1}{M}$。结合 Mertens 定理 $\sum_{p\le x}\frac{\log p}{p-1}=\log x+O(1)$ 取补集，立得
   $$
   \liminf_{x\to\infty}\frac{1}{\log x}\sum_{\substack{p\le x\\P(U_p(1),V_p(1))\ne0}}\frac{\log p}{p-1}
   =\liminf_{x\to\infty}\left(1-\frac{Z_P(x)}{\log x}\right)
   \ge 1-\frac{M-1}{M}=\frac{1}{M}. \qquad\square
   $$

### 25C.4 创新性文献核验与跨地方乘积公式障碍（第 36 条）

- **文献定位【已证定理】**：Bertrand–Chirskii–Yebbou（*Ann. Fac. Sci. Toulouse* 13, 2004, 241–260）建立一般 $F$-级数有效全局关系与 Shidlovskii 常数；Matala-aho–Zudilin（*J. Number Theory* 186, 2018）研究单一 $F_1$ 与 $U_p(1)$；Väänänen（*Int. J. Number Theory* 14, 2018，`arXiv:1705.04183`）研究互异有理参数 ${}_2F_0(\alpha_j,1\mid z)$ 而非合流导数 $\left.\partial_a(a)_n\right|_{a=1}=n!H_n$。因此定理 25C.2 严格归类为**已知 BCY/Chirskii 理论对新合流调和 Euler 对 $(F_1,F_2)$ 的新应用与定量特化**，并配有全新纯代数无关证明与完整 $L_n$ 清除验证。
- **跨地方乘积公式障碍【反例或障碍】**：$(U_p(1))_p,(V_p(1))_p\in\prod_p\mathbb Z_p$ 为同一发散级数在不同 $p$-进拓扑下的极限，不是任何全局有理/代数数的主阿代尔（principal adèle），不满足乘积公式 $|x|_\infty\prod_p|x|_p=1$。定理 25C.2 的证明仅用有理截断与 $p$-进估值分布，完全不涉及实端连接常数 $e(\gamma-r)$，不能排除 $r=\gamma\in\mathbb Q$。

---

## 25D　混合 $E$-函数与 $D$-级数交点及双尺度鞍点障碍

### 25D.1 精确归一化与 Fischler–Rivoal 定理 2（$a=1,s=1$）的直接初等重证【条件性定理 — 已知定理特例】

记 [Fischler–Rivoal（`arXiv:2301.13518`，*J. Number Theory* 261, 2024, 36–54）](https://arxiv.org/abs/2301.13518) 中三类算术 Gevrey 级数值环（注：`arXiv:2006.10373` 系无关控制工程论文，本轮审计已剔除）：
- $\mathbf E$：所有 $E$-函数（Gevrey 阶 $-1$）在代数点取值构成的环；
- $\mathbf G$：收敛 $G$-函数（Gevrey 阶 $0$）解析延拓在代数点取值构成的环；
- $\mathbf D$：发散算术 Gevrey-1 级数（Э-函数）经 1-求和在代数点取值构成的环（原文 Remark 1 明确记出 Gompertz 常数 $\delta\in\mathbf D$）。

精确恒等式 $\operatorname{Ein}(y)-E_1(y)=\gamma+\log y$ 在 $y=1$ 处给出 $e\operatorname{Ein}(1)-\delta=e\gamma$（其中 $\operatorname{Ein}(z)=zE_{1,2}(-z)$，$E_{1,2}(z)=\sum_{n\ge0}\frac{z^n}{n!(n+1)^2}$），从而对任意 $r\in\overline{\mathbb Q}$：
$$
H_r(t=0)=e\operatorname{Ein}(1)-r(e-1)\in\mathbf E,\qquad
F_r(t=0)=r+\delta\in\mathbf D,\qquad
H_r(t=0)=F_r(t=0)\iff\gamma=r.
$$

> **命题 25D.1（Fischler–Rivoal 2024 定理 2 在 $(a,s)=(1,1)$ 处的直接交点重证【条件性定理 — 已知定理独立重证】）。**
> 结合 Fischler–Rivoal（2024）的**猜想 1**（$\mathbf E\cap\mathbf D=\overline{\mathbb Q}$）与无条件的 Siegel–Shidlovskii / Beukers（2006）$E$-函数定理，**无需**猜想 2（与猜想 1 相互独立）、猜想 3（蕴含猜想 1 与 2）或 $\delta$ 超越性，即推出 $\gamma\notin\overline{\mathbb Q}$。

*证明。* 考虑 $E$-函数向量 $(1,e^z,e^{-z},\operatorname{Ein}(z))$，其在 $\overline{\mathbb Q}(z)$ 上超越次数为 $2$ 且 $z=1$ 为常点。由 Siegel–Shidlovskii / Beukers（2006），**无条件**有 $\operatorname{tr.deg}_{\overline{\mathbb Q}}\overline{\mathbb Q}(e,\operatorname{Ein}(1))=2$，从而 $1,e,e\operatorname{Ein}(1)$ 在 $\overline{\mathbb Q}$ 上线性无关，于是对一切 $r\in\overline{\mathbb Q}$，$H_r(t=0)=e\operatorname{Ein}(1)-r(e-1)\in\mathbf E\setminus\overline{\mathbb Q}$ **无条件超越**。另一方面 $\delta\in\mathbf D$ 给出 $F_r(t=0)=r+\delta\in\mathbf D$。若 $\gamma=r\in\overline{\mathbb Q}$，则 $H_r(t=0)=F_r(t=0)\in(\mathbf E\cap\mathbf D)\setminus\overline{\mathbb Q}$，与猜想 1 矛盾。$\square$

*(第 36 条创新性核验与 `25R-1`/`25R-2` 文献审查修正：经对照 `arXiv:2301.13518` 全文确认，Fischler–Rivoal 定理 2 在仅假定猜想 1 下已覆盖 $\Gamma^{(s)}(a)$（$a\in\mathbb Q_{>0},s\ge0$，除 $\Gamma(n)$ 外），取 $(a,s)=(1,1)$ 即得 $\Gamma'(1)=-\gamma\notin\overline{\mathbb Q}$；其命题 1 则另需猜想 2 推出更强的 $\gamma\notin\mathbf E$（猜想 1 与 2 相互独立，猜想 3 蕴含两者）。因此命题 25D.1 严格归类为**已知定理的初等交点重证与逻辑清晰化**，**不作任何原创新颖性或强度收窄宣称**。现有无条件文献——André 2000 算子对偶、Rivoal 2012 的 $\operatorname{tr.deg}_{\mathbb Q}\mathbb Q(e,\gamma,\delta)\ge2$ 与 Fischler–Rivoal 2021 收敛 $G$-函数定理——均不能无条件约束 $e\operatorname{Ein}(1)\in\mathbf E$ 与 $\delta\in\mathbf D$ 之间的线性关系。)*

### 25D.2 混合 Hermite–Padé 的双尺度鞍点分离障碍【已证定理 / 反例或障碍】

在 $z=0$ 与 $z=\infty$ 之间构造混合四函数 $(1,e^z,e^zE_{1,2}(-z),\mathfrak f(1/z))$（$\mathfrak f(w)=\sum_{N\ge0}(-1)^NN!w^N$）的混合 Hermite–Padé 线性型 $R(z)=P_0(z)+P_1(z)e^z+P_2(z)e^zE_{1,2}(-z)+P_3(z)\mathfrak f(1/z)$（$\deg P_i\le n$），匹配 $k=-1,\ldots,-n$ 及 $k=0,\ldots,3n+O(1)$。经 `25R-2` 精确指数审查修正后，两类控制尺度呈现如下严格分离：

- **整函数端（$E$-侧，鞍点 $R\sim3n$）**：$F_E(z)=P_0+P_1e^z+P_2e^zE_{1,2}(-z)$ 在 $0$ 处有 $\sim3n$ 阶零点，Cauchy 估计在半径 $R\sim3n$ 处优化给出 $\log|F_E(1)|\le -3n\log n+\log H_n+O(n)$。
- **发散级数端（$D$-侧，鞍点 $t\sim\sqrt n$）**：$k=-1,\ldots,-n$ 仅涉及 $P_3$，落入 Laguerre–Stieltjes 正交多项式族。以标准 Laguerre 逼近 $Q_n(1)=L_n(-1)$ 为精确基准（[check25.py](check25.py) 已核验），未清分母余项为 $|I_n(1)|=|Q_n(1)\delta-P_n(1)|\sim\sqrt\pi e^{1/2}n^{-1/4}e^{-2\sqrt n}$（相对误差 $|\delta-P_n/Q_n|\sim2\pi e\cdot e^{-4\sqrt n}$）；而乘以 $n!$ 清分母后，整系数高度 $H_n=n!Q_n(1)\sim\frac{e^{-1/2}}{2\sqrt\pi}n^{-1/4}n!e^{+2\sqrt n}$，整线性型余项本身即膨胀为
  $$
  |n!I_n|=\big|H_n\delta-n!P_n(1)\big|
  \sim\sqrt\pi e^{1/2}n^{-1/4}n!e^{-2\sqrt n}
  =\exp\big(n\log n-n-2\sqrt n+O(\log n)\big)\longrightarrow+\infty,
  $$
  且乘积 $H_n|n!I_n|\sim\frac{1}{2\sqrt n}(n!)^2=\exp(2n\log n-2n+O(\log n))$（其中 $e^{\pm2\sqrt n}$ 精确抵消）。

由于 $E$-侧鞍点 $R\sim n$ 与 $D$-侧鞍点 $t\sim\sqrt n$ 尺度分离，清分母后的 $D$-侧阶乘余项 $\exp(n\log n-O(n))$ 远远压倒 $E$-侧衰减并直接超过无理性阈值 $1$，与 Aptekarev（2009，`arXiv:0902.1768`）显式四项递推障碍一致（[check25.py](check25.py) 已验证 $n=10,20,30$ 的 $|n!I_n|$ 升至 $5.1\times10^{27}$）。

---

## 25E　严格历史隔离干净室探索：固定不规则方程与有理规范群障碍

本轨道完全屏蔽前 24 轮一切研究记录，仅提供 $\gamma=-\Gamma'(1)$ 与目标 $\gamma\notin\mathbb Q$（Mistral 5 Flash `high`）。探索者独立收敛到同一不规则奇点连接系统 $L=zD^3+(z+2)D^2+D$ 与矩阵系统
$$
Y_c'=AY_c,\qquad
A=\begin{pmatrix}0&-z^{-1}&z^{-1}\\0&-1&0\\0&0&0\end{pmatrix},\qquad
Y_c=\begin{pmatrix}F_c&E_1&1\\e^{-z}&e^{-z}&0\\1&0&0\end{pmatrix},\qquad
F_c(z)=c+\log z+E_1(z)=c-\gamma+\operatorname{Ein}(z),
$$
并证明两项清晰障碍：

1. **固定方程全参数盲视定理【反例或障碍】**：对一切 $c\in\mathbb C$（特别包含 $\gamma,\frac12,\sqrt2,2^{1/3}$），解矩阵仅差右乘幂幺常阵 $Y_c=Y_0(I+cE_{31})$，因此系数域、局部指数、形式正规形、绕零单值阵 $M=I-2\pi i E_{32}$、固定扇区 Stokes 阵、$p$-曲率与微分 Galois 群完全与 $c$ 无关。
2. **有理规范平移【已证定理 / 领导模型精炼】**：取 $p_a(z)=\frac{az}{1+z}$ 与 $P_a=I+p_aE_{13}$（$a\in\mathbb Q$），规范变换 $A_a=P_aAP_a^{-1}+P_a'P_a^{-1}$ 仅改动 $(A_a)_{13}=\frac1z+p_a'(z)$，保持 $F(0)=0$、对数系数 $1$、$0$ 处留数、单值阵 $M$ 与无穷远主不规则部分不变，却将无穷远有限部平移为 $\gamma+a$。领导模型进一步补注：$p_a$ 之所以能平移 $\gamma$，代价是在 $z=-1$ 引入新的有限极点；若严格固定奇点集为 $\{0,\infty\}$（禁止 $\mathbb C^*$ 内新极点），由 Liouville 定理有理函数在 $\mathbb C$ 正则且在 $\infty$ 有界必为常数，加 $p_a(0)=0$ 即迫使 $p_a\equiv0$。但即便奇点集锁死为 $\{0,\infty\}$，上述第一条定理仍说明同一固定方程 $A$ 的全部局部/Tannaka 不变量对 $c\in\{\gamma,\frac12,\sqrt2,2^{1/3}\}$ 完全盲视。

---

## 强制四目标对照检验（第 26 条）与五类成果总分级（第 23 条）

| 判据 / 结构 | $\gamma$ | $\frac12$ | $\sqrt2$ | $2^{1/3}$ | 能否非循环区分？ |
|---|---|---|---|---|---|
| 25A/25B 双点 BVP $M(\log y+r)=r-s=0$ | 仅 $r=\gamma$（定义） | $r=\frac12$ 形式可解 | 无有理 $r$（即无理性定义） | 同左 | **否**（把 $s=\gamma$ 写入泛函） |
| 25B 绕行支爆炸 $-2\pi im e^y$ & 秩-3 规范 | 相同 | 相同 | 相同 | 相同 | **否**（与目标无关） |
| 25C 素数集 $P(U_p(1),V_p(1))\ne0$ 密度 $\ge1/M$ | 无目标参数 | 相同 | 相同 | 相同 | **否**（有限处性质不控制实端） |
| 25D 条件交点判据 $\mathbf E\cap\mathbf D=\overline{\mathbb Q}$ | 条件推出 $\gamma\notin\overline{\mathbb Q}$ | 排除 $s=\frac12$ 满足 $H_s(0)=F_s(0)$ | 排除 $s=\sqrt2$ 满足 $H_s(0)=F_s(0)$ | 排除 $s=2^{1/3}$ 满足 $H_s(0)=F_s(0)$ | **仅在猜想 1 条件下非循环排除一切代数数** |
| 25E 局部 / Stokes / $p$-曲率 / Galois 群 | 相同 | 相同 | 相同 | 相同 | **否**（固定方程 $A$ 含全部 $F_c$） |

**五类成果总分级：**

- **已证定理**：25A 两处勘误修复与下游无损核验、`24B` $L_N^3$ 分母界与 $(A,C)$ 正规形独立复证；25B 广义 BVP 二维商空间分类（定理 25B.1）、广义绕行单值公式与绕行支指数爆发（定理 25B.2）；25C 耦合 $(F_1,F_2)$ 微分系统与纯代数自包含代数无关证明（定理 25C.1）、定量联合 $p$-进非消失下界 $\ge1/\binom{d+2}{2}$ 与 $S_p(B_r)\ne a$ 密度 $\ge1/3$（定理 25C.2）；25D 混合 Hermite–Padé 双尺度鞍点障碍与精确归一化；25E 固定不规则方程与有理规范平移。
- **条件性定理**：命题 25D.1（Fischler–Rivoal 定理 2 在 $(a,s)=(1,1)$ 的直接交点重证：猜想 1 $\mathbf E\cap\mathbf D=\overline{\mathbb Q}$ + 无条件 Siegel–Shidlovskii $\implies\gamma\notin\overline{\mathbb Q}$，不作原创新颖性宣称）；25B 在 $\gamma\notin\mathbb Q$ 下 $\mathcal V$ 中 BVP 可解空间恰为 $\mathcal E_0$。
- **研究猜想**：$\gamma\notin\mathbb Q$、$\gamma\notin\overline{\mathbb Q}$、$\delta\notin\overline{\mathbb Q}$、$\mathbf E\cap\mathbf D=\overline{\mathbb Q}$、单个 $U_p(1),V_p(1)$ 的无理性、以及双原点多正交 Padé 是否普遍受限于 $e^{-c\sqrt n}$ 衰减。
- **数值证据**：[check25.py](check25.py) 中 $p\le500$ 上 $S_p(B_{1/2})$ 模 $p$ 仅 4 个零点 $\{2,3,7,11\}$ 且模 $p^2$ 全部非零（100% 在 $\mathbb Z_p$ 中非零）、双原点 Padé 族 $n\le25$ 最简分母无显著约分、55 位高精度积分校验。
- **反例或障碍**：`24D` 原印 $+m\lambda$ 给出 $2\lambda\ne0$；25C 会话 Borel 引理 (1.6) 对数次数断言被 $\mathcal B(Y_1^2)(s)\sim2\pi i\log(s+2)$ 证伪；25B 秩-3 规范等价与直接四函数 Hermite–Padé 端点退化；25C 非主阿代尔乘积公式障碍；25D $R\sim n$ vs. $t\sim\sqrt n$ 双尺度鞍点分离障碍；25E 局部/Stokes/$p$-曲率/Galois 群全盲视障碍。

---

## 跨模型对抗审查记录（25R）与第 26 轮关键开放引理

本轮使用 Open Math OS Platform 共完成第一波 5 组探索/核验会话（`25A` Kimi K3.1 Pro `high`；`25B`、`25C` DeepSeek V4.1 Flash `max`；`25D` DeepSeek V4.1 Flash `high`；`25E` Mistral 5 Flash `high` 严格干净室）及第二波 2 组独立跨模型对抗审查（`25R-1` Kimi K3.1 Pro `high`；`25R-2` Mistral 5 Flash `high`），全部 **7/7** 返回完整正文与 `turn_complete` 事件。所有平台会话标识与私有记录均不入库。

**两路独立对抗审查（`25R-1` / `25R-2`）终审结果与采纳修订：**

| 审查对象 | 审查者 | 裁定 | 采纳的关键修订与拦截 |
|---|---|---|---|
| **25B 广义 BVP 与绕行支** | `25R-1`（Kimi） | 修订后通过 | 明确取值点为 $t=0$（即 $y=1$，而非 $y=0$ 处 $F_R(y=0)=0$）；明确 $F_R^{\mathrm{loop}}$ 为原始解的解析延拓而非重归一化解。 |
| **25B 双原点 Padé & 规范** | `25R-2`（Mistral） | 修订后通过 | 核实 $2\pi e^y$ 常数与 $D_n\mid n!L_n$；修正 `25B` 原稿分母方向措辞（无理性需极端**上界** $\log q_n<4\sqrt n$）；限定 Stokes 阵在 $G$-共轭下保持且 $G$ 仅对 $s-r\in\mathbb Q$ 有理。 |
| **25C.1 纯代数无关证明** | `25R-1`（Kimi） | **全票通过** | 逐行核查步骤 1–6，确认无实质漏洞。 |
| **25C Borel 卷积替代稿** | 本地 + `25R-2` | **否决拦截** | 证伪引理 (1.6)：主导奇点在端点碰撞 $s=-1$（$2(1+s)\log(1+s)$），且延拓至 $s=-2$ 后为 $2\pi i\log(s+2)$（对数次数 $1$ 非 $2$）；已彻底改用 25C.1 纯代数证明。 |
| **25C.2 定量 $p$-进非消失** | `25R-1`（Kimi） | 修订后通过 | Siegel 引理、$D_*$ 常点满秩、$(n+k)^k$ 实端增长及 $p=2,3,\le2d+1$ 全素数尾界全部过关；已按要求补明常点有限喷流 Wronskian 引理及 $Z_P(x)$ 补集转 Mertens 密度步骤。 |
| **25D.1 猜想 1 交点推导** | `25R-1` + `25R-2` | 修订后通过（撤回新颖性宣称） | 核对 `arXiv:2301.13518` 原文确认定理 2 已覆盖 $\Gamma'(1)=-\gamma$ 且猜想 1 与 2 相互独立；已按第 36 条撤回新颖性/收窄宣称，改标为已知定理的直接初等交点重证。 |
| **25D.2 双尺度混合 Padé** | `25R-2`（Mistral） | 否决原指数表述并重写 | 拦截 `25D` 初稿中 $H_n$ 与 $3n\log n$ 基准混用及 $2n\log n-2\sqrt n$ 指数失配，已重写为经 [check25.py](check25.py) 精确核验的 Laguerre–Stieltjes 线性型余项 $\exp(n\log n-n-2\sqrt n)$ 与乘积 $\exp(2n\log n-2n)$。 |

**第 26 轮战略建议（核心开放引理）：** 本轮把障碍彻底收拢到单一核心缺口——**跨环比较 $\mathbf E$（全体 $E$-函数值）与 $\mathbf D$（发散算术 Gevrey-1 级数 1-求和值）**。局部单值、Stokes 乘子、$p$-曲率、固定方程规范群、纯有限处 $F$-级数密度（$U_p,V_p$）以及传统双尺度混合 Padé 均已证明不足以跨越该缺口。第 26 轮建议集中于：
1. **单条交点猜想 $\mathbf E\cap\mathbf D=\overline{\mathbb Q}$ 的受限特例**：不求一般证明，先研究 $e\operatorname{Ein}(1)-r(e-1)=r+\delta$ 对应的最小秩-3 混合微分模，考察是否存在利用**指数动机单值滤过 + Beukers 下降 + $p$-进 Frobenius 结构**的局部-全局混合零点估计；
2. **多正交混合 Padé（Angelesco / Nikishin 型）与非对数重整化**：检验是否能通过把 $e^y$ 与 $E_1(y)$ 映射到同一积分测度或 Mellin–Barnes 轮廓来克服 $R\sim n$ 与 $t\sim\sqrt n$ 的双尺度分离，或严格证明此类双尺度分离在任意有限维混合微分系统上不可避免；
3. **继续保留每轮 1 组严格零历史隔离探索**（第 19 条），重点面向 $p$-进 Morita $\Gamma_p'(1)$ 比较（Coleman 积分 / Washington–Diamond $p$-进对数 Gamma）或 Arakelov / Bost 斜率法新构造。
