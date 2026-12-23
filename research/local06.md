# 06A　一个共同的幂代换，实端与有限素数端的两条特征线

以下是显式的局部模型。未将其认定为 Euler 指数动机的全局 2 进 Galois 实现。尤其要区分普通微分方程、有限素数处的 Dwork 型算子和绝对 Galois 群的作用。

## 1　共同输入与实端

令 $T=\partial_x-1$，记 $L=\log x$。在多项式加一次对数的空间模掉 $T(x\mathcal V)$，原函数在零端取零。商的基为 $1,L$（按 $T(x^kL)$ 降次）。记 $D(f)$ 为列坐标，故
$$D(x^n)=(n!,0)^t,\qquad D(x^n L)=(n!H_n,n!)^t.$$
实积分为行 $(1,-\gamma)D(f)$。对每个素数 $p$ 取 $a=(p-1)/p>0$，
$$\phi(x)=ax^p,\quad\Theta_a(x)=e^{x-ax^p},\quad
\mathcal P_a f=\phi'(x)\Theta_a(x) f(\phi(x)).$$
对对数使用 $L\mapsto pL+\log a$。实端因 $e^{-x}\mathcal P_a f\,dx=e^{-\phi}f(\phi)d\phi$，积分保持不变。含对数一列的对数系数积分是 $p$。对这些非多项式输入，实端取第二坐标为对数系数的加权积分、第一坐标为总积分加 $\gamma$ 倍第二坐标。这是对多项式坐标的延拓。得到
$$F_{\infty,p}=\begin{pmatrix}1&(p-1)\gamma\\0&p\end{pmatrix}.$$
另一种直接核算令 $C_\infty(a)=\int_0^\infty(e^{-ax^p}-e^{-x})dx/x$，取 $s=0$ 的可去值
$$\frac1p a^{-s/p}\Gamma(s/p)-\Gamma(s)
\ \longrightarrow\ (1-1/p)\gamma-(\log a)/p.$$
于是右上角也等于 $\log a+p C_\infty(a)$。这里实端算子只是两个输入列的比较，不宣称把任意增长类商都变成同一个二维对象。

## 2　有限素数端的收敛

令 $a=b-1/p$，$b\in\mathbb Z_p$。写 $\Theta_a(x)=\sum_{n\ge0}d_n(a)x^n$。使用 $p$ 进对数 $\log_p p=0$，根单位的对数取零。定义
$$C_p(a)=\sum_{n\ge1}d_n(a)(n-1)!.$$
给出收敛理由以排除把实发散级数随意代入的风险。Artin–Hasse 级数
$$E(x)=\exp\Big(\sum_{j\ge0}x^{p^j}/p^j\Big)=\prod_{p\nmid n}(1-x^n)^{-\mu(n)/n}$$
系数在 $\mathbb Z_p$ 内。乘积取对数验证恒等式，整性由 $\mathbb Z_p$ 上的二项式系数整性推出。将 $\Theta_a$ 写成 $E(x)\exp(-b x^p)\prod_{j\ge2}\exp(-x^{p^j}/p^j)$，由 $v_p(k!)\le k/(p-1)$ 得
$$v_p(d_n)\ge -\lambda n,\quad
\lambda=\frac{2+1/(p-1)}{p^2}<\frac1{p-1}.$$
因为 $1/(p(p-1))\le\lambda$，而 $(j+1/(p-1))/p^j$ 在 $j\ge2$ 递减。于是 $v_p(d_n(n-1)!)\ge n(p-1)/p^2-O(\log_p(n+1)+1)$。对 $b$ 的多项式系数逐项也有同一界。

对具有上述线性余量的级数逐项施加 $D$，$H_n$ 只带来对数级损失。有限次微分、乘多项式及去掉常数后除以 $x$ 均合法。由于 $\phi'\Theta_a=1-T(\Theta_a-1)$，
$$D(\phi'\Theta_a)=(1,0)^t,\qquad D(\phi'\Theta_a L)=(C_p(a),1)^t.$$
这里使用 $T((\Theta_a-1)L)=T(\Theta_a-1)L+(\Theta_a-1)/x$ 和 $D(T(x\mathcal V))=0$ 的连续延拓。对多项式原函数 $g\in x\mathcal V$ 有 $\mathcal P_a(Tg)=T(\Theta_a\,g\circ\phi)$，故局部矩阵在该商上确实良定。
$$F_p=\begin{pmatrix}1&B_p\\0&p\end{pmatrix},\qquad B_p=\log_p a+pC_p(a).$$
逐项微分给出 $C_p'(a)=-\sum d_n(a)(n+p-1)!=-1/(pa)$，最后一步用 $D(\phi'\Theta_a)$。在整个 $b$ 闭单位盘上，$\log_p a=\log_p(1-pb)$ 是一个收敛幂级数。故 $B_p$ 作为单一幂级数导数恒零，从而为常数，特别地
$$B_p=p C_p(-1/p).$$
实端和有限端可同取 $b=1$；$b=0$ 只用于有限端，不能把负的 $a$ 直接代回正实积分。

## 3　从 Dwork 系数到单位阶乘

取 $d_n=d_n(-1/p)$。对 $z\in\mathbb Z_p$ 定义
$$f(z)=\sum_{n\ge0}(-1)^n n!d_n\binom zn.$$
$z$ 为非负整数时，取系数得
$$f(z)=z![x^z]e^x\Theta_{-1/p}(-x),\quad
f(pk)=(-1)^{pk}\frac{(pk)!}{p^kk!}.$$
对 $z\to0$，$\binom zn/z=\binom{z-1}{n-1}/n$，可一致控制差商，故 $f'(0)=-C_p(-1/p)$。令 $z=p^h$ 得
$$C_p(-1/p)=\lim_{h\to\infty}\frac{1-(-1)^{p^h}\prod_{1\le i\le p^h,\ p\nmid i} i}{p^h}.$$
符号由 $e^x\Theta_{-1/p}(-x)=\exp((-1)^p x^p/p)$ 给出。

对于奇素数，单位群元素的乘积模 $p^h$ 等于 $-1$，对于 $p=2,h\ge3$ 等于 $1$（逆元配对）。因此 $C_p(-1/p)\in\mathbb Z_p$，从而 $B_p\in p\mathbb Z_p$。按 Morita 约定 $\Gamma_p(n)=(-1)^n\prod_{1\le j<n,p\nmid j}j$，同一差商也表明 $C_p(-1/p)=-\Gamma_p'(0)$。可参照 [Shapiro，Frobenius map and the p-adic Gamma function](https://arxiv.org/abs/1006.0382) 的 Dwork–Mahler 变换。这里不依赖名称来断言复数与局部常数相等。

## 4　对有理直线的无条件结论

对 $v_r=(r,1)^t$，$F_{\infty,p}v_r=pv_r$ 当且仅当 $r=\gamma$。而
$$\det[v_r,F_pv_r]=(p-1)r-B_p\equiv-r\pmod p$$
对 $p$ 不整除 $r$ 的分母成立。于是每个非零有理 $r$ 至多在整除其分子的有限个素数处有可能满足局部特征线条件。分母含 $p$ 时，右侧两项赋值不同，更不可能抵消。$r=0$ 由 $\gamma>0$ 排除。

**缺少的命题**是实端特征线若有理，会在无穷多个 $p$ 处保持，甚至只须行列式为零模 $p$。这个命题在本模型中结合上式，已与原问题等价，不能假设它成立。所有 $F_p$ 属于各自的局部系数域；这些矩阵不是同一个已知有理矩阵的不同嵌入。


## 5　Wilson 商及数值证书

对 $p\ge5$，
$$\frac{B_p}p\equiv\frac{(p-1)!+1}p\pmod p.$$
令 $U_h=-\prod_{1\le i\le p^h,p\nmid i}i$。将下一层分成 $p$ 个长度 $p^h$ 的块，每块对上一层的比为 $\prod_i(1+jp^h/i)$，其中 $j=0,\dots,p-1$。线性项的倒数和模 $p^h$ 为零，因为取倒数置换单位群。故 $h\ge2$ 时该比模 $p^{h+2}$ 为 1。$h=1$ 时，配对 $i,p-i$ 给出 $2\sum i^{-1}\equiv -p\sum i^{-2}\equiv0\pmod{p^2}$，而二阶对称和也模 $p$ 为零（单位平方和模 $p$ 为零）。所以 $U_{h+1}\equiv U_h^p\bmod p^{h+2}$。代入 $U_h=1-p^h c_h$，得 $c_{h+1}\equiv c_h\bmod p$。第 3 节的极限即得断言。$p=3$ 不套用此步。

程序 local06.py 用 $c_n=n!d_n$ 计算有限和，递推为 $c_n=c_{n-1}+(1-pb)(n-1)\cdots(n-p+1)c_{n-p}$，负下标项视为零。对 $2^j\le n<2^{j+1}$，第 2 节与阶乘赋值给出 $v_p(c_n/n)\ge 2^j(p-1)/p^2-2j-3$。脚本选取右侧超过目标精度且以后递增的首个安全区间，使用额外保护位处理除以 $n$。另一路用 06B 的两列整数矩计算 $B_2$，三者给出 $3883981006\bmod 2^{32}$。

## 6　能无条件传递的部分与对数障碍

对真实核 $a=(p-1)/p$ 和整数 $j\ge0$，有
$$D_1(x^j\Theta_a)=\sum_{n\ge0}d_n(a)(n+j)!=j! f_a(-j-1),$$
这里 $D_1$ 是 06A 第一坐标，$f_a$ 由第 3 节将 $d_n$ 换成 $d_n(a)$ 定义。因为 $e^x\Theta_a(-x)$ 仅含 $x^p$ 的幂，连续性说明 $f_a$ 在 $\mathbb Z_p\setminus p\mathbb Z_p$ 上恒零。故 $p\nmid j+1$ 时上式为零。若 $j+1=p(k+1)$，将 $x^j=\phi'\phi^k/(p a^{k+1})$ 代入，则两端都给出 $k!/(p a^{k+1})$。

特别地，$p=2$ 时对任意有理多项式 $P$，实端积分
$$\int_0^\infty P(x)e^{-x^2/2}dx=A+B\sqrt{\pi/2},\quad A,B\in\mathbb Q$$
的有理部分 $A$ 精确等于有限端 $D_1(P\Theta_{1/2})$。这是因为奇次矩为 $2^k k!$，偶次矩为 $(2k-1)!!\sqrt{\pi/2}$。由 $\pi$ 超越，实端为零必推出 2 进端为零。此为固定真实核、无对数多项式空间上的无条件传递定理。06C 的反例不在这个空间。

但插入 $\log\phi$ 就出现新常数。在 $p=2$，取有理多项式 $P,Q$，令
$$L(P)=\sum P_k k!,\qquad H(Q)=\sum Q_k k! H_k,\qquad f=P+Q\log x.$$
真实拉回 $\mathcal P_a f$ 的实端积分为 $L(P)+H(Q)-\gamma L(Q)$，2 进第一坐标为 $L(P)+H(Q)+B_2L(Q)$。这两个零条件当 $L(Q)=0$ 时完全一致。唯一未控制的方向是 $L(Q)\ne0$，等价于减去恰当导数后仍有对数。注意实端积分与有限端第一坐标采用不同的行，不能把实端积分当成 $F_{\infty,p}$ 的第一行。
