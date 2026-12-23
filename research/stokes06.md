# 06B　连接系数、Stokes 跳跃与同一列整数的两种求和

## 1. 两个不同的常数

零端规范化的解为
$$u_r(x)=e^x\int_0^x e^{-t}(\log t+r)\,dt=(r-\gamma)e^x-\log x-r-W(x),$$
$$W(x)=e^xE_1(x)=\int_0^\infty e^{-xt}\frac{dt}{1+t},\quad x>0.$$
在无穷远 $W$ 的形式展开是 $\sum_{k\ge0}(-1)^k k!x^{-k-1}$。对 $1/(1+t)$ 作有限几何展开，截断到 $k=n-1$ 的余项为 $(-1)^n\int_0^\infty t^n e^{-xt}/(1+t)\,dt$，绝对值不超过 $n!x^{-n-1}$。Borel 核只有 $t=-1$ 一个简单极点。固定 $x=-s,\ s>0$，$W(-s+i0)-W(-s-i0)=-2\pi i e^{-s}$，可由 $E_1$ 在原点的 $-\log x$ 项或旋转 Laplace 积分路径求得。因此 $u_r$ 两个边值之差为 $2\pi i(e^{-s}-1)$。

跳跃与 $r$ 无关。改变 $r$ 使解增加 $(r'-r)(e^x-1)$，也不改变跳跃。非零 Stokes 乘子只标记两个侧和的差，不能推出连接系数 $r-\gamma$ 非零。

## 2. 一个共用系数的实数与 2 进模型

令 $X$ 为标准实高斯随机变量。定义 $G_n^\sigma=\mathbb E(1+\sigma X^2)^n$，$\sigma=\pm1$，均为整数。其指数生成函数
$$g_\sigma(t)=e^t(1-2\sigma t)^{-1/2}.$$
将 $\sum_{n\ge1} G_n^\sigma/n$ 作 Borel–Laplace 求和，采用核 $(g_\sigma(t)-1)/t$，实端积分是
$$\int_0^\infty\frac{(1-2\sigma t)^{-1/2}-e^{-t}}t\,dt.$$
负号时直接沿正轴，正号时从 $t=1/2$ 上下绕过，平方根在零点取 1。负号实和、正号两侧和的平均均为 $\gamma+\log2$。证明：从 $\epsilon$ 起，负号的代数部分积分到无穷，正号的实部积分到 $1/2$，分别代入 $y=\sqrt{1\pm2t}$，两者都等于 $\log(2/\epsilon)+o(1)$。减去 $E_1(\epsilon)=-\gamma-\log\epsilon+o(1)$ 得结论。正号上、下路径另有 $\pm i\int_{1/2}^\infty dt/(t\sqrt{2t-1})=\pm i\pi$。因此平均消除跳跃，留下实常数。这里“平均”只表示两个侧值的算术平均。

有递推
$$G_{n+1}^\sigma=(1+\sigma(2n+1))G_n^\sigma-2\sigma n G_{n-1}^\sigma,\quad G_0=1,\quad G_1=1+\sigma.$$
从生成函数求导即可。精确赋值为
$$v_2(G_n^+)=\lceil n/2\rceil,\qquad v_2(G_{2h}^-)=h,\quad v_2(G_{2h+1}^-)=h+2+v_2(h)\quad(h\ge1).$$
正号的偶数项递推中第二项严格占优，奇数项递推中第一项严格占优。负号为 $G_{n+1}^-=2n(G_{n-1}^--G_n^-)$，先从 $G_1^-=0,G_2^-=2$ 出发，交替求奇偶两步即得。这证明两级数均在 $\mathbb Q_2$ 收敛。

令 $f_a(z)=\sum_n(-1)^n n!d_n(a)\binom zn$，记号见 [06A](local06.md)。取 $a=1/2$，对整数 $k\ge0$，
$$f_a(2k)=(-1)^k(2k-1)!!=\sum_{n=0}^k(-1)^n\binom knG_n^+.$$
左式由系数提取，右式由高斯偶矩得到。换负号时右式为 $(2k-1)!!$，在偶数 $k$ 上仍相等。现在取 $k=2^h$，两边减 1 除以 $k$，再令 $h\to\infty$。用 $\binom kn/k=\binom{k-1}{n-1}/n$ 与上述赋值可逐项取极限。故
$$\boxed{\sum_{n\ge1}\frac{G_n^+}{n}=\sum_{n\ge1}\frac{G_n^-}{n}=2C_2(1/2)=B_2\quad\text{在 }\mathbb Q_2.}$$
注意 $B_2$ 是 06A 中矩阵的右上角。实端要减去 $\log2$ 才是 $\gamma$，而按本地对数约定 $\log_2(2)=0$。这给出共同的有理输入列，未证明两个和来自同一个有理数。

## 3. 任意素数处的反例

对每个素数 $p$ 令
$$h_p(t)=\left(\frac{1+p^{p+1}t}{1+pt}\right)^{1/p},\quad G(t)=e^t h_p(t)=\sum_{n\ge0}a_nt^n/n!,$$
$$Z_p(t)=\frac{p-1-e^t h_p'(t)}p=\sum_{n\ge0}z_nt^n/n!.$$
选正实分支。则全部 $z_n$ 为整数，且
$$\boxed{\int_0^\infty e^{-t} Z_p(t)\,dt=0,\qquad\sum_{n\ge0}z_n=1\ \text{在 }\mathbb Q_p.}$$

实端因为 $h_p(0)=1,h_p(+\infty)=p$，且导数在无穷端为 $O(t^{-2})$。有限端写 $G(t)=e^t(1+pt)^{-1/p}(1+p^{p+1}t)^{1/p}$。第一因子的指数生成系数 $b_n$ 满足 $b_0=1,b_1=0,b_{n+1}=pn(b_{n-1}-b_n)$，故 $p^{\lceil n/2\rceil}\mid b_n$。第二因子的指数生成系数为 $p^{pn}\prod_{j=0}^{n-1}(1-pj)$，由卷积得 $p^{\lceil n/2\rceil}\mid a_n$。因 $a_0=1,\ a_1=p^p$，$z_0=(p-a_1)/p$ 是整数，其余 $z_n=(a_n-a_{n+1})/p$ 也为整数，赋值至少 $\lceil n/2\rceil-1$。部分和精确为 $1-a_{N+1}/p$，结论成立。

这个反例只否定“共享整数、在两处收敛并具线性增长的局部赋值即传递实零关系”。它随 $p$ 改变，不是固定一列对全部素数的反例。核在负轴有额外代数分支，与 06A 的整函数 $\Theta_a$ 及第 1 节的单极点不同。因此仍可探索使用极点位置、快速衰减路径和跨素数相容性的更强比较。
