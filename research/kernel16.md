> 中文 | [English](en/kernel16.md)

# 16C　固定核的 Saff–Varga 势论速度极限与显式八次加速核

[14F](kernel14.md) 第五节仅在两端点乘幂族 $t^a(1-t)^b$ 中求得每单位次数的误差基数下确界 $1/(1+\sqrt3)\approx0.366025$。本篇首先用初等次调和极大值原理给出**所有**在 $t=1$ 具指定消失阶比例的多项式核的精确势论下界，证明其在 $\mathbb Z[1/q][t]$ 中可达；其次构造一对显式八次有理核，严格突破 $1/(1+\sqrt3)$ 障碍并保留全部有限处同余。

## 1　初等次调和势论速度极限

沿用 14F 的有限处精度要求：若 $V_q(t)$ 在 $t=1$ 处至少消失 $\theta N$ 阶（$\deg V_q=N$），则 $p=2$ 处的差分精度 $\lfloor\theta N/2\rfloor\ge\lfloor N/4\rfloor=m_2$ 强制 $\theta\ge1/2$。

对任意 $\theta\in(0,1)$，置 $a=\theta^2$、$w_0=-\frac{1+\theta}{1-\theta}<-1$。令
$$
\psi_\theta(u)=\frac{2u-(1+a)+2\sqrt{(u-a)(u-1)}}{1-a}
$$
为 $\mathbb C\setminus[a,1]$ 到 $\{|w|>1\}$ 的保角映射（取 $|\psi_\theta|>1$ 的单值分支，使无穷远处 $\psi_\theta(u)\sim4u/(1-a)$，且 $\psi_\theta(0)=w_0$）。定义
$$
H_\theta(u)=\psi_\theta(u)\left(\frac{\psi_\theta(u)-w_0}{1-w_0\psi_\theta(u)}\right)^\theta.
$$

**定理 1（精确势论下界）。** 设 $V(t)\in\mathbb C[t]$ 次数至多 $N$，在 $t=1$ 至少消失 $\lceil\theta N\rceil$ 阶，且在 $z_0\in\mathbb C\setminus[0,1]$ 处满足 $V(z_0)=1$。则
$$
\boxed{
\left(\max_{t\in[0,1]}|V(t)|\right)^{1/N}\ge\frac{1}{|H_\theta(1-z_0)|}=:r_*(\theta;z_0).
}
$$
特别地，在 2 进精度强制的 $\theta=1/2$ 处（$a=1/4,w_0=-3$），
$$
r_*(1/2;\zeta_3)\approx0.2303114919,\qquad
r_*(1/2;-1)\approx0.2068810701 .
$$

**证明。** 令 $u=1-t$，在区域 $\Omega=\mathbb C\setminus[a,1]$ 上考察函数
$$
F(u)=\log|V(1-u)|-N\log|H_\theta(u)|.
$$
由于 $|\psi_\theta(u)|>1$ 且 Blaschke 因子仅在 $u=0$（即 $\psi_\theta(0)=w_0$）有一阶零点、在 $\Omega$ 内无极点，故 $\log|H_\theta(u)|$ 在 $\Omega\setminus\{0\}$ 上调和。在 $u=0$ 附近，$V(1-u)$ 至少消失 $\lceil\theta N\rceil\ge\theta N$ 阶，而 $|H_\theta(u)|\asymp|u|^\theta$，故 $F(u)$ 在 $0$ 附近上有界，可解析延拓为过 $0$ 点的次调和函数。在无穷远处 $|V(1-u)|=O(|u|^N)$ 而 $|H_\theta(u)|\asymp|u|$，故 $F$ 在 $\infty$ 附近亦上有界，从而在 $\widehat{\mathbb C}\setminus[a,1]$ 上处处次调和。

在边界 $[a,1]$ 上有 $|\psi_\theta(u)|=1$，又 $w_0\in\mathbb R$，故 $\left|\frac{\psi_\theta-w_0}{1-w_0\psi_\theta}\right|=\left|\frac{\psi_\theta-w_0}{\overline{\psi_\theta}-w_0}\right|=1$，即 $|H_\theta(u)|=1$。由次调和函数的极大值原理，对一切 $u\in\Omega$ 有
$$
F(u)\le\max_{u\in[a,1]}\log|V(1-u)|\le\max_{t\in[0,1]}\log|V(t)|.
$$
代入 $u=1-z_0$ 并利用 $V(z_0)=1$ 即证。

**定理 2（边界行为与在 $\mathbb Z[1/q][t]$ 中的可达性）。** 对一切 $u\in[0,a)$ 有 $|H_\theta(u)|<1$。事实上令 $x=-\psi_\theta(u)\in(1,c)$（$c=-w_0=(1+\theta)/(1-\theta)$），则 $|H_\theta(u)|=x((c-x)/(cx-1))^\theta$，直接求导得
$$
\frac{d}{dx}\log|H_\theta(u)|=\frac{-c(x-1)^2}{x(c-x)(cx-1)}<0 .
$$
由 $|H_\theta(a)|=1$ 立即推出 $|H_\theta(u)|<1$（$u\in[0,a)$）。结合不完全多项式的经典 Saff–Varga / Saff–Totik 极值逼近结果（如加权 Jacobi 多项式 $(1-t)^{m+1}P_m^{(2m+1,0)}(2t-1)$ 在 $[0,1]$ 上渐近达到权衡势；[kernel16.py](kernel16.py) 在 $m=30,N=62$ 处直接给出 $0.245472<0.2495$，否证了 E 组由带符号测度推出的无效下界 $0.2495$），可知实多项式族上的下确界即为 $r_*(\theta;z_0)$。

进一步，对任意满足 $V(\zeta_3)=1$、$\operatorname{ord}_{t=1}V\ge\lceil\theta N\rceil$ 的实多项式 $V(t)=(1-t)^b(A+Bt-(t^2+t+1)R(t))$，无论 $b$ 奇偶都有 $A+B\zeta_3=(1-\zeta_3)^{-b}\in\mathbb Z[1/3]+\mathbb Z[1/3]\zeta_3$（因 $(1-\zeta_3)^{-1}=(1-\zeta_3^2)/3$），且由 $V(\overline{\zeta_3})=1$ 知 $A,B\in\mathbb Z[1/3]$。因为 $\mathbb Z[1/3]$ 在 $\mathbb R$ 中稠密，只需把 $R(t)$ 的实系数逼近为 $\mathbb Z[1/3]$ 系数即可严格保持 $V(\zeta_3)=1$ 与 $t=1$ 消失阶，而 $[0,1]$ 上的一致范数改变量任意小。对 $q=2$（用 $(1+t)R(t)$ 与 $\mathbb Z[1/2]$）同理。故在 Saff–Varga 实多项式可达性前提下，容许核在 $\mathbb Z[1/q][t]$ 中的误差基数下确界恰等于 $r_*(\theta;z_q)$。

## 2　严格突破 $1/(1+\sqrt3)$ 的显式八次加速核

取如下一对显式八次有理多项式：
$$
\boxed{
V_2(t)=-\frac{t^3(1-t)^5}{32}\in\mathbb Z[1/2][t],\qquad
V_3(t)=\frac{t^2(1-t)^4(8t^2-t-1)}{81}\in\mathbb Z[1/3][t].
}
$$

直接验证：

1. **精确极点归一化与多项式整性：** $V_2(-1)=-(-1)^3 2^5/32=1$；在原始三次根 $\zeta_3$ 处，$(1-\zeta_3)^4=9\zeta_3^2$，$8\zeta_3^2-\zeta_3-1=9\zeta_3^2-(\zeta_3^2+\zeta_3+1)=9\zeta_3^2$，故
$$
V_3(\zeta_3)=\frac{\zeta_3^2\cdot 9\zeta_3^2\cdot 9\zeta_3^2}{81}=1 .
$$
因 $V_q\in\mathbb Z[1/q][t]$ 且 $f_q$ 首一，$B_{q,n}=R_q(1-V_q^n)$ 构成精确的多项式递推，次数至多 $N-1$（$N=8n$），系数均属于 $\mathbb Z[1/q]$。
2. **保留全部有限处精度：** $V_2^n$ 与 $V_3^n$ 在 $t=1$ 分别消失 $5n$ 阶与 $4n=N/2$ 阶。对一切素数 $p\ge2$ 均有 $\lfloor4n/p\rfloor=\lfloor N/(2p)\rfloor\ge\lfloor N/p^2\rfloor=m_p$。由 14F 第二节的差分引理，未取整表在每个素数 $p\le\sqrt N$ 的任意固定阶有限处矩与目标完全吻合至模 $p^{m_p}$（$p=2$ 附带 $2^k$ 因子）。
3. **唯一严格主峰与精确 Laplace 主项：** 求导得
$$
V_3'(t)=-\frac{t(1-t)^3(64t^3-39t^2-3t+2)}{81}.
$$
在 $(0,1)$ 内 $V_3'(t)=0$ 恰有两个根：$t_1\approx0.2323757309$（极小值 $V_3(t_1)<0$）与 $t_2\approx0.60083$（极大值 $V_3(t_2)>0$）。严格比较得
$$
|V_3(t_1)|^{1/8}\approx0.341565483
<\frac{1}{1+\sqrt3}\approx0.366025404,
$$
且 $|V_3(t_1)|^{1/8}$ 严格大于次峰 $|V_3(t_2)|^{1/8}\approx0.331443566$ 以及 $q=2$ 组的唯一峰值 $|V_2(3/8)|^{1/8}=(3^3 5^5/2^{29})^{1/8}\approx0.334613138$。又 $H_3(t_1)=\tfrac12\log3+\log(-\log t_1)>0$。因此由 14F 第三节同一 Mellin–Laplace 论证，未取整表的实端斜率 $Z_0$ 满足
$$
Z_0-\gamma\sim(-1)^{n+1}C_*\,n^{-1/2}|V_3(t_1)|^n,
\qquad
C_*=\frac{2(-R_3(t_1))H_3(t_1)}{\log18}\sqrt{\frac{2\pi}{-\phi''(t_1)}},
$$
其中 $\phi(t)=\log(-V_3(t))$。

## 3　等行数对比与高度代价界线

[程序](kernel16.py) 与[记录](kernel16.txt) 在 $N=72,144$ 逐阶核对了所有 $p\le\sqrt N$ 的第 0 至 5 阶局部同余与 14F 完全一致，并在 $N=72,144,288,432$（对应 $144,288,576,864$ 行）用 1400 位 Arb 区间比较了未取整表的实端误差：

| $N$（总行数 $2N$） | 14F 绝对误差 | 16C 绝对误差 | 与 Laplace 主项比值 |
|---:|---:|---:|---:|
| 72 (144) | $3.07\times10^{-33}$ | $1.87\times10^{-35}$ | $1.03441$ |
| 144 (288) | $9.75\times10^{-65}$ | $3.27\times10^{-69}$ | $0.995834$ |
| 288 (576) | $1.36\times10^{-127}$ | $1.53\times10^{-136}$ | $0.995007$ |
| 432 (864) | $2.18\times10^{-190}$ | $8.27\times10^{-204}$ | $0.996404$ |

在相同 576 行下比 14F 再快约 9 个十进制数量级（比 11B 快 65 个数量级）；在 864 行下再快 13.4 个数量级。

**高度障碍不变。** 无论将多项式核的误差率 $\tau=-\tfrac1N\log\|V_3\|_{[0,1]}$ 推进到多接近势论极限 $-\log r_*(1/2;\zeta_3)\approx1.46832$：

* 若直接按 14F 方式做 CRT 最近整数取整，为使取整误差小于 $e^{-\tau N}$ 必须取 $D\ge M e^{(\tau+o(1))N}$，故未约分乘积 $|A(Z_\infty-\gamma)|\asymp M\approx e^{\mu N}\to+\infty$ 恒以至少 $\mu N$ 发散；
* 若改为 [15D](dict15.md) 的预制二进字典转换（沿用 15D 的 $\mu=\sum_p\frac{\log p}{p^2}\approx0.4931$），线性输入版本的净衰减指数 $\tau-\mu-0.60\log2$ 可从 14F 的约 $0.094$（按上界 $0.501$ 计为 $0.086$）提升至本核的约 $0.165$（$\tau_{16C}=-\log(0.341565483)\approx1.07422$；势论上限约 $0.559$），但所得小量 $A\gamma-L$ 依然含普通实对数，不能推出无理性。
