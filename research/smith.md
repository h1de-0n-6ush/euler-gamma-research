# 对角 CMF 的 Smith 标准形和单投影约分

承接 proof.md。记 $F=n!$，$H_n=\sum_{k=1}^n1/k$，$3H_n=a/d$ 取既约表示且 $d>0$，$H_0=0$。沿用 $P_n,Q_n,V_n,M(n),B(n)$ 的行向量约定。$P_n,Q_n$ 逐步右乘 $B(n)=(n+1)^4M(n)^{-T}$。本笔记仅讨论源点零、方向 $(0,0;1,1,1)$。脚本 smith_check.py 复核下述多项式恒等式及有限样本。

## 一、任意模数下的周期

对整数多项式 $h$，令 $\partial=d/dz$，$D=z(\partial-1)$。对每个整数 $m\ge1$，
$$R_m(D)h=(\partial-1)^m(z^m h)\equiv(-1)^m z^m h\pmod m.$$
因为 $\partial^m z^m=\prod_{j=1}^m(\theta+j)$（左侧是算子复合），共轭消去指数即第一式。对 $j\ge1$，$\partial^j$ 的系数含 $j!$，$\binom mj j!$ 含 $m$，故第二式成立。由于 $R_{n+m}\equiv R_m R_n$，平方后得 $h_{n+m}\equiv z^{3m}h_n$。$D$ 模 $m$ 与乘 $z^{3m}$ 交换，故
$$V_{n+m}\equiv V_n\pmod m.$$
这涵盖全部素数幂。它不声称 $m$ 是最小周期。

## 二、有限和的严格推导

在 $\mathbb Q[\epsilon]/(\epsilon^2)$ 内计算，置
$$c_{n,k}=(n!)^2\binom nk^2/k!\,[1+\epsilon(3H_k-2H_{n-k})],\quad x=k-n-\epsilon,$$
$$w_n(x)=(x^2+(3n-1)x+3n^2+1,\,1-3n-x,\,1)^T,\quad t(x)=(1-x,1,0)^T.$$
则
$$(Q_n+\epsilon P_n)^T=\sum_{k=0}^n c_{n,k} w_n(k-n-\epsilon).$$

证明如下。直接展开有
$$M(n)w_{n+1}(x)=x^2 w_n(x+1)+(x+n+1)^3t(x)-x^2 t(x+1).$$
在第 $n+1$ 层令 $x=k-n-1-\epsilon$。由阶乘比值和调和数差，
$$c_{n+1,k}(k-\epsilon)^3=c_{n+1,k-1}(x-1)^2\quad (1\le k\le n+1),$$
$$c_{n+1,k}x^2=(n+1)^4 c_{n,k}\quad (0\le k\le n).$$
于是后两项求和抵消，首尾边界分别含 $(-\epsilon)^3$ 和 $(-\epsilon)^2$。若 $S_n$ 表示所写有限和，则 $M(n)S_{n+1}=(n+1)^4 S_n$，即 $S_{n+1}=B(n)^T S_n$。初始值为 $(1+\epsilon,1+\epsilon,1)^T$，得证。

## 三、Smith 不变量

令 $A=Q_n/F$，$C=(P_n-3H_nQ_n)/F$，$r=n-k$，$b_r=r!\binom nr^3$。上式等价于
$$A^T=\sum_{r=0}^n b_rw_n(-r),$$
$$C^T=\sum_{r=0}^n b_r\{[3(H_{n-r}-H_n)-2H_r]w_n(-r)-w_n'(-r)\}.$$
两者都是整数向量。$r!H_r$ 为整数，而 $r!\binom nr$ 含 $n-r+1$ 至 $n$ 每一个因子。又 $A_{n+m}\equiv A_n\pmod m$，因为把求和补零后，$r!(\binom{n+m}r-\binom nr)$ 是整系数降阶乘的差，立方差可分解。

由 proof.md 的叉积恒等式，$C\times A=V_n$ 本原。选整数行 $T$ 使 $V_n\cdot T=1$，则 $C,A,T$ 构成整幺模基。故原矩阵在整可逆列变换下化为
$$\frac Fd\begin{pmatrix}d&a&0\\0&d&0\end{pmatrix}.$$
因 $d\mid F$ 且 $(a,d)=1$，两个 Smith 不变量精确为
$$\boxed{s_1=F/d,\qquad s_2=Fd.}$$

## 四、单个投影

对整数列 $u$，令 $g=\gcd(Au,Cu)$。由上述整基或三重积公式，
$$g=\gcd(V_n\times u).$$
确切地，$V_n\times u=A(Cu)-C(Au)$，在整基中取坐标不改变各分量的最大公因子。因而 $m\mid g_n(u)$ 等价于 $V_{n\bmod m}\times u\equiv0\pmod m$。此处 $g$ 仅为归一化后的公因子。

若 $Au\ne0$，设 $b=Au/g,\ r=Cu/g,\ e=\gcd(d,b),\ j=\gcd(e,a(b/e)+r(d/e))$。则
$$\boxed{\gcd(P_nu,Q_nu)=\frac Fd\,g e j,\qquad \operatorname{den}\frac{P_nu}{Q_nu}=\frac{d|b|}{e j}.}$$
因为 $P_nu/Q_nu=a/d+r/b$，约去 $e$ 后的分子与 $b/e,d/e$ 都互素，剩余约分恰为 $j$。若 $Au=0$，原分母为零，不构成有理逼近。

特别地，固定素数 $\ell$ 不可能同时整除三个坐标投影中两个不同的 $g$，否则 $V_n$ 模 $\ell$ 为零。对一般的两个投影，若模 $\ell$ 线性无关也有同样结论。这里尚未排除单个 $g$ 极大。

## 五、精确最小周期

对向量序列 $V_n$ 模 $m$，记首项起的最小正周期为 $T(m)$。对素数幂有
$$T(p^k)=\begin{cases}
1,&p=2,\ k=1,\\
3^{\max(1,k-1)},&p=3,\\
p^k,&\text{其他情形}.
\end{cases}$$
一般模数取各素数幂周期的最小公倍数，$T(1)=1$。以下证明也说明为何模 3 的提升特殊。

由于 $p^k$ 是周期，最小周期整除它（对两个周期作带余除法）。模 2 时 $V_1\equiv V_0$，故周期为 1。其余素数模 $p$ 时 $V_1=(-1,-1,2)$ 与 $V_0$ 不同，最小周期为 $p$。若 $t$ 是任意周期，则
$V_0(M(t)-M(0))\equiv0$。其第三分量为
$$t(3+9t+11t^2+3t^3).$$
对 $p\ne3$ 且 $p\mid t$，括号为单位，从而 $p^k\mid t$。这排除了 $k\ge2$ 时 $p^{k-1}$ 作为周期的可能（含 $p=2$）。对 $p=3$ 且 $3\mid t$，括号的 3 进赋值恰为 1，故 $3^{k-1}\mid t$。

余证 $t=3^a$、$a\ge1$ 是模 $3t$ 的周期。$M$ 的所有条目的导数系数均被 3 整除，且 $3t\mid t^2$，所以 $M(x+t)\equiv M(x)\pmod{3t}$。为处理初值，对 $b=0,t$ 展开
$$R_t(D)z^b=(\partial-1)^t z^{b+t}
=\sum_{j=0}^t(-1)^{t-j}\binom tj(b+t)^{\underline j}z^{b+t-j},$$
下划线为降阶乘。$1\le j<t$ 时，二项式系数被 3 整除（模 3 下 $(1+X)^t=1+X^t$），降阶乘含 $t$ 的倍数。$j=t$ 时，若 $a\ge2$，降阶乘除首项外还含一个 3 的倍数。故 $a\ge2$ 时 $h_t=z^t R_t(D)^2 1\equiv z^{3t}\pmod{3t}$。因 $D$ 在此模数下与乘 $z^{3t}$ 交换，$V_t\equiv V_0$。对 $a=1$ 须单独代入 $V_3=(73,287,522)\equiv(1,-1,0)\pmod9$。结合矩阵的周期即得结论。
