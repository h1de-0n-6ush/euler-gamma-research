# 11A　固定圆分函数、Coleman 范数与 Iwasawa 权重

参考 [Rodrigues Jacinto 与 Williams 讲义 §6](https://warwick.ac.uk/fac/sci/maths/people/staff/cwilliams/lecturenotes/lecture_notes_part_i.pdf#page=38) 的 Coleman 映射。以下对本模型直接构造测度，避免以一般理论代替归一化检验。$q=2,3$，$p\ne q$。记 $D=X\partial_X$，
$$f_q(X)=\frac{X^q-1}{X-1},\quad A_q(X)=-D\log f_q(X)
=\frac{qX^q}{1-X^q}-\frac X{1-X}.$$
两函数 $f_q$ 都是固定曲线 $\mathbb P^1\setminus(\{0,\infty\}\cup\mu_6)$ 上的可逆正则函数。在 $X=1$ 也正则且非零。$q=p$ 时不使用这一条局部范数链。

## 1　范数、测度和删项

乘积恒等式
$$\prod_{\xi^p=1} f_q(\xi X)=f_q(X^p)$$
来自 $\xi\mapsto\xi^q$ 置换 $p$ 次根。取相容原始 $p^m$ 次根，$m\ge1$，则 $f_q(\zeta_{p^m})$ 是范数相容的圆分单位。这里范数从 $m+1$ 层到 $m$ 层，不能把从第一层到有理数的次数也写成 $p$。

令 $T=p^h$，在 $1\le a\le T$ 定义
$$\mu_{q,p}(a+T\mathbb Z_p)=\sum_{z^q=1,z\ne1}\frac{z^a}{1-z^T}.$$
分母全为单位，几何求和证明细分相容。取遍非平凡根使值在 $\mathbb Z_p$，因此是有界测度。对 $|X-1|_p<1$，先对每个 $z$ 求和：
$$\sum_{a=1}^T\frac{(zX)^a}{1-z^T}
=\frac{zX}{1-zX}\frac{1-z^TX^T}{1-z^T}.$$
最后因子趋一，故 $\int X^x d\mu=A_q(X)$。并且 $\mu(pB)=\mu(B)$，因 $z^p$ 是同一组根的置换。所以
$$\int_{\mathbb Z_p^\times}X^x\,d\mu=A_q(X)-A_q(X^p).$$
设 $d\nu=\mathbf1_{\mathbb Z_p^\times}x^{-1}d\mu$。积分一次得
$$\boxed{\int X^x\,d\nu=-\log_p f_q(X)+p^{-1}\log_p f_q(X^p).}$$
这里的对数按单位值和局部幂级数定义。积分常数为零，因为两边对 $X\mapsto\xi X,\ \xi^p=1$ 的平均均为零，右边用范数式。这也在 $p=2,q=3$ 有效。

## 2　共同常数是 Iwasawa 变换的对数导数

在零点附近令
$$M_{p,q}(s)=\int\exp_p(s(\tfrac12\log_p q-\log_p x))\,d\nu(x).$$
把 $\mu$ 的圆柱集定义代入，正好得到 [10A](trace10.md) 中 $q$ 阶单位根的加权和。其结果为
$$M_{p,q}(s)=-u_p G_p(-s)\frac{\exp_p(s\log_p q/2)-\exp_p(-s\log_p q/2)}s,$$
其中 $u_p=1-1/p$，$G_p(0)=1,\ G_p'(0)=\Gamma_p'(0)/u_p$。于是
$$M_{p,q}(0)=-u_p\log_p q\ne0,\qquad
\frac{M_{p,q}'(0)}{M_{p,q}(0)}=c_p=-\Gamma_p'(0)/u_p.$$
这不依赖 $q$，但 $M$ 本身依赖 $q$。在二进情形并不要求 $\sqrt q$ 为有理数或二进单位平方，只在充分小盘内用指数。

在 $\mathbb Z_p^\times$ 去掉扭部分后，取生成元 $g=1+p$（奇素数）或 $5$（二进），令 $a(x)=\log_p x/\log_p g\in\mathbb Z_p$。定义
$$\mathcal I(T)=\int(1+T)^{a(x)}d\nu(x)\in\mathbb Z_p[[T]].$$
以 $T=\exp_p(-s\log_p g)-1$ 代入，得到无需除以群环中非单位元的数值公式
$$\boxed{c_p=\tfrac12\log_p q-\log_p g\,\frac{\mathcal I'(0)}{\mathcal I(0)}.}$$
因为 $\mathcal I(0)=-u_p\log_p q$ 只知非零，商在 $\mathbb Q_p$ 取。换生成元时两个尺度因子相消。它描述了固定 Coleman 单位的连续权重导数。

## 3　实端为何还要 Gamma 因子

实端定义 $M_{\infty,q}(s)=q^{s/2}\sum_{j\ge1}C_q(j)j^{-1-s}$，$C_q(j)=q\mathbf1_{q\mid j}-1$。周期部分和有界，零点附近解析。由 Dirichlet 级数
$$M_{\infty,q}(s)=q^{s/2}(q^{-s}-1)\zeta(1+s),\quad
M_{\infty,q}'(0)/M_{\infty,q}(0)=\gamma.$$
直接对同一有理函数作实 Mellin 积分，先对 $\Re s>0$ 逐项积分，再延拓至零附近，
$$J_q(s)=q^{s/2}\int_0^\infty A_q(e^{-t}) t^s dt
=\Gamma(1+s) M_{\infty,q}(s).$$
$A_q(e^{-t})$ 在零端有界、无穷端指数衰减。故
$$J_q(0)=-\log q,\qquad J_q'(0)=0.$$
这给出一个准确的抵消机制。直接积分的一阶信息被 $\Gamma'(1)=-\gamma$ 抵消，恢复 $M_{\infty,q}$ 的一阶导数时要除掉整个 Gamma 因子。不能从固定曲线上的函数已经找到，跳到 $\gamma$ 的普通几何周期实现已经找到。

## 4　张量归一化

令 $v=\infty$ 或有限处。对任意在该处容许的两条链 $q,r$，
$$M_{v,q}'(0)M_{v,r}(0)-M_{v,r}'(0)M_{v,q}(0)=0.$$
这证明了一类真正的同处张量关系。它对任意共同斜率都成立。跨地方结论还要检验含有斜率本身的关系。
