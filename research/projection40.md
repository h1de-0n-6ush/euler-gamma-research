# 40B　主控证明稿四：固定参数半阶上界无需有理性假设（内部审查修订版）

固定任意既约 $r=a/b,b>0$，$h=\gcd(aA_0+bB_0,aA_1+bB_1)$，使用本原行。沿用 [30F](gamma30.md) 的结果
$$\xi_r=e\gamma+\delta-re=e\operatorname{Ein}(1)-re,\qquad \mu(\xi_r)=2.$$
这里 $1,e,e\operatorname{Ein}(1)$ 的有理线性无关性及 [Fischler–Rivoal](https://arxiv.org/abs/2312.12043) 的 E 值定理按 30F 使用。仅将**有理** r 代入。

对 $f=-(a\Delta+bZ)/(bR)$，直接展开有
$$R(\xi_r-f)=\eta+(r-\gamma)(\Delta-eR).$$
因 $\Delta-eR=A_0J_1-A_1J_0$，由本原行高及积分界其绝对值至多 $e^{-S_m+O(m)}$。所以 $0<|\xi_r-f|\le e^{-3S_m+O_r(m)}$；严格非零由无理性。由[39B](gamma39.md) 或直接取 $w=aA+bB$，$h$ 同时整除 $w_0 A_1-w_1 A_0=bR$ 和 $w_0 C_1-w_1 C_0=a\Delta+bZ$。于是既约分母 $Q\le bR/h$，且趋于无穷。对任意 $\epsilon>0$ 最终 $Q^{-2-\epsilon}\le|\xi_r-f|$，所以
$$\limsup\frac{\log h}{S_m}\le 2-\frac3{2+\epsilon}\quad\Longrightarrow\quad\limsup\frac{\log h}{S_m}\le\tfrac12.$$
甚至分子分母的实际约分因子也满足同一界。此论证仅用固定参数，不能对变动 r 取一致下界。用户的条件性推论成立，但严格超过半阶不可能成为区分固定有理参数的机制。

**局部字典。** 对任一素数幂 $p^t$，若某 $A_i$ 为单位，投影公共整除等价于 $p\nmid b$、$a/b\equiv-B_i/A_i$ 及 $R\equiv0$ 模 $p^t$；某 $B_i$ 为单位时对偶。若四项均非单位，先除其公共 p 幂，再应用上述检验并补回公共赋值。这给逐素数精确算法，不是平均阶结论。

这里 $J_i=J(P_i)/g_i$，由本原行高度上界与本原积分上界即可，无需高度下界。设四项共同赋值为 j，若 $t\le j$ 则自动成立，否则改用 $A_i/p^j,B_i/p^j,R/p^{2j}$ 在模 $p^{t-j}$ 下检测。30F 用的是满足线性微分方程的有理系数 E 函数在有理点 1 的无理值，不能换成任意稀疏整函数。
